# Equiangular Tight Frame

Area `PaperLib.Analysis.EquiangularTightFrame` of DeepMind's PaperLib: 16 modules, 586 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 60 | Equiangular Tight Frames and Infinite-Dimensional 2-Homogeneous Tight Frames |
| `Bender` | 43 | Binder, Welch–Spark Saturation, and Bender Block Designs |
| `BukhCox` | 4 | Base Cases and Sharpness for the Bukh–Cox Coherence Bound |
| `BukhCoxBound` | 1 | General Bukh–Cox Coherence Lower Bound |
| `CoherenceBounds` | 17 | Worst-Case Coherence Lower Bounds in Finite-Dimensional Inner Product Spaces |
| `Fourier` | 75 | Abelian Fourier Matrices, Difference-Set ETFs, Paley ETFs, and Chebotarëv's Theorem |
| `GerzonBound` | 27 | Unified Gerzon Cardinality Bound and Maximal Equiangular Tight Frames |
| `HyperbolicPaired` | 52 | Mutually Unbiased Equiangular Tight Frames and Hyperbolic-Symplectic Paired Difference Sets |
| `MutuallyUnbiasedBases` | 56 | Mutually Unbiased Bases, Wootters--Fields Constructions, and Sparse Recovery |
| `NeumannIntegrality` | 24 | Neumann Integrality Theorem and Seidel Matrices of Equiangular Systems |
| `RelativeBound` | 24 | Van Lint–Seidel Relative Bounds and Symmetric Outer-Product Gerzon Bounds |
| `SkewConference` | 34 | Skew-Conference Matrices, Paley ETFs, and Möbius / `PSL(2, F)` Rigidity |
| `Spark` | 62 | Spark, Full Spark, and Welch–Spark Bound |
| `Switching` | 50 | Switching Equivalence, Naimark Complements, and Symmetry Groups of ETFs |
| `Welch` | 23 | The General Welch Coherence Bound for Unit-Norm Dictionaries |
| `WelchBound` | 34 | Mutual Coherence, the Welch Bound, and Strohmer–Heath Equality |

### Equiangular Tight Frames and Infinite-Dimensional 2-Homogeneous Tight Frames

`PaperLib.Analysis.EquiangularTightFrame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Basic.lean) · 60 public theorems · 9 definitions · 979 lines

Matrix and Hilbert-space foundations for finite equiangular tight frames (ETFs), Welch and Gerzon bounds, simplex and regular simplex ETFs via phase alignment, and the orthogonality and Hilbert-basis rigidity of infinite-dimensional 2-homogeneous tight frames over any `RCLike` scalar field `𝕜`.

**Main declarations**

- Matrix column-frame bridge (`Matrix`): `Matrix.frameCol`, `Matrix.gram_frameCol_eq_conjTranspose_mul`, `Matrix.inner_frameCol_eq_conjTranspose_mul`, `Matrix.IsTightFrameMatrix`, `Matrix.isTightFrame_frameCol_iff_isTightFrameMatrix`, `Matrix.IsEquiangular`, `Matrix.IsEquiangular.coherence_le_sq_norm`, `Matrix.isEquiangular_iff_norm_inner_eq_ite`, `Matrix.IsETF`.
- Welch identities and orthogonal characterization (`Matrix`): `Matrix.IsETF.card_mul_bound_eq_card_mul_sq_norm`, `Matrix.IsTightFrameMatrix.gram_mul_self`, `Matrix.IsETF.card_mul_sub_one_mul_coherence_sq`, `Matrix.IsETF.coherence_sq_eq`, `Matrix.IsETF.card_le_card`, `Matrix.IsETF.card_eq_card_iff_coherence_eq_zero`, `Matrix.isETF_iff_orthogonal_of_card_eq`, `Matrix.IsETF.linearIndependent_frameCol_of_card_eq`.
- Gerzon bound (`Matrix`): `Matrix.IsEquiangular.card_le_sq_of_lt`, `Matrix.IsETF.card_le_sq`, `Matrix.IsETF.not_card_two_five`.
- Simplex ETFs and witnesses (`Matrix`): `Matrix.IsSimplexETF`, `Matrix.IsRegularSimplexETF`, `Matrix.IsRegularSimplexETF.sum_frameCol_eq_zero`, `Matrix.IsSimplexETF.exists_phase_isRegularSimplexETF`, `Matrix.allOnesMatrix`, `Matrix.isETF_allOnesMatrix_fin_one_four`, `Matrix.isETF_one_fin_two`, `Matrix.not_isETF_zero_fin_two`, `Matrix.isETF_fin_one_coherence_one`.
- Infinite-dimensional 2-homogeneous tight frames (`InnerProductSpace`): `InnerProductSpace.HasConstantCoherence`, `InnerProductSpace.IsTightFrame.infinite_index_of_not_finiteDimensional`, `InnerProductSpace.IsTightFrame.coherence_eq_zero_of_not_finiteDimensional`, `InnerProductSpace.IsTightFrame.inner_eq_zero_of_not_finiteDimensional`, `InnerProductSpace.IsTightFrame.norm_sq_eq_of_ne_zero_of_not_finiteDimensional`, `InnerProductSpace.IsTightFrame.orthonormal_smul_of_not_finiteDimensional`, `InnerProductSpace.IsTightFrame.hilbertBasisOfNotFiniteDimensional`, `InnerProductSpace.not_finiteDimensional_lp_nat_complex`, `InnerProductSpace.isTightFrame_lp_nat_complex_witness`, `InnerProductSpace.not_hasConstantCoherence_one_of_isTightFrame_lp_nat_complex`.

**Literature-linked results**

- *theorem, exact match* — Proves Welch-Gerzon identities, simplex phase alignment, and infinite-dimensional 2-homogeneous tight frame rigidity. (60 declarations; Strohmer & Heath 2003; Sustik, Tropp, Dhillon & Heath 2007; Welch 1974)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Strohmer & Heath 2003](https://doi.org/10.1016/s1063-5203(03)00023-x), *Grassmannian frames with applications to coding and communication*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*


### Binder, Welch–Spark Saturation, and Bender Block Designs

`PaperLib.Analysis.EquiangularTightFrame.Bender` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Bender.lean) · 43 public theorems · 6 definitions · 1,021 lines

Simplex subfamilies (`Matrix.IsSimplexSubfamily`), the binder (`Matrix.binder`) and Welch–spark saturation theorem, the bender (`Matrix.bender` and `Matrix.benderFinset`) of short circuits and its `t`-design / BIBD theorem under homogeneous symmetry groups, together with concrete positive and negative ETF witness constructions.

**Main declarations**

- Binder and saturation (`Matrix`): `Matrix.IsSimplexSubfamily`, `Matrix.isSimplexSubfamily_def`, `Matrix.isSimplexSubfamily_iff`, `Matrix.isSimplexSubfamily_iff_isTightFrame`, `Matrix.IsSimplexSubfamily.two_le_card`, `Matrix.IsSimplexSubfamily.isLinearlyDependentSubfamily`, `Matrix.binder`, `Matrix.binder_def`, `Matrix.mem_binder_iff`, `Matrix.IsEquiangular.card_eq_sparkNat_of_mem_binder`, `Matrix.IsEquiangular.sparkNat_eq_one_add_div_iff_binder_nonempty`, `Matrix.IsETF.sparkNat_eq_one_add_sqrt_iff_binder_nonempty`.
- Bender and block designs (`Matrix`): `Matrix.bender`, `Matrix.bender_def`, `Matrix.mem_bender_iff`, `Matrix.bender_nonempty_of_card_lt`, `Matrix.benderFinset`, `Matrix.benderFinset_def`, `Matrix.mem_benderFinset_iff`, `Matrix.coe_benderFinset`, `Matrix.benderFinset_nonempty_of_card_lt`, `Matrix.IsEquiangular.binder_subset_bender`, `Matrix.IsEquiangular.bender_eq_binder_of_binder_nonempty`, `Matrix.IsETF.bender_eq_binder_of_binder_nonempty`, `Matrix.IsFullSpark.mem_bender_iff`, `Matrix.IsFullSpark.benderFinset_eq`, `Matrix.IsFullSpark.isTDesign_benderFinset`, `Matrix.IsFullSpark.isBIBD_benderFinset`, `Matrix.isTDesign_benderFinset_of_isPretransitive_powersetCard`, `Matrix.isBIBD_benderFinset_of_isPretransitive_powersetCard_two`, `Matrix.IsEquiangular.isBIBD_benderFinset_of_isPretransitive_powersetCard_two`, `Matrix.isLinearlyDependentSubfamily_image_iff_mem_lineSymmetryGroup`, `Matrix.mem_benderFinset_image_iff_mem_lineSymmetryGroup`, `Matrix.isTDesign_benderFinset_of_lineSymmetryGroup`, `Matrix.IsETF.isBIBD_benderFinset_of_two_homogeneous_lineSymmetryGroup`.
- Concrete ETF witnesses (`Matrix`): `Matrix.tetrahedronETFMatrix`, `Matrix.tetrahedronETFMatrix_def`, `Matrix.tetrahedronETFMatrix_apply`, `Matrix.isRegularSimplexETF_tetrahedronETFMatrix`, `Matrix.univ_mem_binder_tetrahedronETFMatrix`, `Matrix.icosahedronETFMatrix`, `Matrix.icosahedronETFMatrix_def`, `Matrix.icosahedronETFMatrix_apply`, `Matrix.isETF_icosahedronETFMatrix`, `Matrix.binder_icosahedronETFMatrix_eq_empty`, `Matrix.exists_nontrivial_binder_nonempty`, `Matrix.exists_nontrivial_binder_empty`, `Matrix.exists_nontrivial_benderFinset_nonempty`, `Matrix.exists_nontrivial_benderFinset_empty`.

**Literature-linked results**

- *theorem, exact match* — Proves Welch-spark saturation and block-design/BIBD properties of symmetric ETF benders. (43 declarations; Fickus, Jasper, King & Mixon 2018; Fickus, Mixon & Tremain 2011; Sustik, Tropp, Dhillon & Heath 2007)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Fickus, Jasper, King & Mixon 2018](https://doi.org/10.1016/j.laa.2018.06.004), *Equiangular tight frames that contain regular simplices*; [Fickus, Mixon & Tremain 2011](https://doi.org/10.1016/j.laa.2011.06.027), *Steiner equiangular tight frames*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*


### Base Cases and Sharpness for the Bukh–Cox Coherence Bound

`PaperLib.Analysis.EquiangularTightFrame.BukhCox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/BukhCox.lean) · 4 public theorems · 0 definitions · 226 lines

Base cases and hypothesis-sharpness results for the Bukh–Cox worst-case pairwise coherence lower bound (Boris Bukh and Christopher Cox, *Israel Journal of Mathematics* 238(1):359–388, 2020, Theorem 2) for `n > d` unit vectors in a `d`-dimensional inner product space over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`): the simplex excess specialization `n = d + 1`, the one-dimensional specialization `d = 1`, zero coherence for orthonormal families, and a sharpness counterexample at `n = d = 2`.

**Main declarations**

- `InnerProductSpace.bukh_cox_bound_succ_finrank`: proof for `n = Module.finrank 𝕜 H + 1`, reducing the Bukh–Cox ratio to `1 / d` via `welch_first_order_bound`.
- `InnerProductSpace.bukh_cox_bound_finrank_eq_one`: proof when `Module.finrank 𝕜 H = 1` and `1 < n`, showing `maxCoherence 𝕜 _ τ = 1` and verifying that the Bukh–Cox ratio is at most `1`.
- `InnerProductSpace.maxCoherence_eq_zero_of_orthonormal`: any orthonormal family of `n > 1` vectors has `maxCoherence = 0`.
- `InnerProductSpace.bukh_cox_sharpness_le_finrank`: sharpness witness on `EuclideanSpace ℝ (Fin 2)` (`n = d = 2`) with `maxCoherence ℝ _ τ = 0`, refuting any positive coherence lower bound when the strict excess hypothesis `d < n` is relaxed to `d ≤ n`.

**Literature-linked results**

- *theorem, exact match* — Proves the simplex-excess (n = d + 1) and one-dimensional base cases plus orthonormal sharpness of the Bukh-Cox bound. (3 declarations; Bukh & Cox 2020; Welch 1974)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Bukh & Cox 2020](https://doi.org/10.1007/s11856-020-2027-7), *Nearly orthogonal vectors and small antipodal spherical codes*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*


### General Bukh–Cox Coherence Lower Bound

`PaperLib.Analysis.EquiangularTightFrame.BukhCoxBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/BukhCoxBound.lean) · 1 public theorems · 1 definitions · 1,268 lines

Full unconditional proof under standard Lean axioms of the Bukh–Cox worst-case pairwise coherence lower bound (Boris Bukh and Christopher Cox, *Israel Journal of Mathematics* 238(1):359–388, 2020, Theorem 2) for any `n > d > 0` unit vectors in a `d`-dimensional inner product space `H` over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`).

**Main declarations**

- `InnerProductSpace.bukh_cox_bound`: full general Bukh–Cox coherence lower bound for all `0 < Module.finrank 𝕜 H < n` under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves the general Bukh-Cox worst-case pairwise coherence lower bound for n exceeding d above 0 unit vectors over R or C. (1 declaration; Bukh & Cox 2020; Conway, Hardin & Sloane 1996)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Bukh & Cox 2020](https://doi.org/10.1007/s11856-020-2027-7), *Nearly orthogonal vectors and small antipodal spherical codes*; [Conway, Hardin & Sloane 1996](https://doi.org/10.1080/10586458.1996.10504585), *Packing Lines, Planes, etc.: Packings in Grassmannian Spaces*


### Worst-Case Coherence Lower Bounds in Finite-Dimensional Inner Product Spaces

`PaperLib.Analysis.EquiangularTightFrame.CoherenceBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/CoherenceBounds.lean) · 17 public theorems · 7 definitions · 939 lines

Worst-case pairwise coherence lower bounds for finite families of unit vectors in a finite-dimensional inner product space `H` over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`): `gerzonBound`, `maxCoherence`, `welch_first_order_bound`, `orthoplex_bound`, `levenshtein_bound`, `exponential_coherence_bound`, and sharpness witness `maxCoherence_basisFun_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`gerzonBound`, `gerzonBound_def`, `gerzonBound_complex`, `gerzonBound_real`, `gerzonBound_zero`, `gerzonBound_one`, `self_le_gerzonBound`, `cast_gerzonBound`, `maxCoherence`, `maxCoherence_def`, `norm_inner_le_maxCoherence`, `maxCoherence_le_iff`, `le_maxCoherence_iff`, `maxCoherence_nonneg`, `welch_first_order_bound`, `orthoplex_bound`, `levenshtein_bound`, `exponential_coherence_bound`, `maxCoherence_basisFun_fin_two`

**Literature-linked results**

- *theorem, exact match* — Proves Welch, orthoplex, Levenshtein, and exponential coherence lower bounds for finite unit-vector families. (17 declarations; Conway, Hardin & Sloane 1996; Levenshtein 1995; Welch 1974)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Conway, Hardin & Sloane 1996](https://doi.org/10.1080/10586458.1996.10504585), *Packing Lines, Planes, etc.: Packings in Grassmannian Spaces*; [Levenshtein 1995](https://doi.org/10.1109/18.412678), *Krawtchouk polynomials and universal bounds for codes and designs in Hamming spaces*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*


### Abelian Fourier Matrices, Difference-Set ETFs, Paley ETFs, and Chebotarëv's Theorem

`PaperLib.Analysis.EquiangularTightFrame.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Fourier.lean) · 75 public theorems · 12 definitions · 1,082 lines

Character tables of finite abelian groups, cyclic/product/vector-space/finite-field Fourier matrices, the equivalence between ETF row-submatrices and abelian difference sets, unitary modulation orbits and indicator spans, the Paley quadratic-residue ETF with Gauss-sum Gram entries, and Chebotarëv's theorem for prime-order cyclic Fourier matrices.

**Main declarations**

- `Matrix.cyclicFourierMatrix`, `Matrix.piCyclicFourierMatrix`, `Matrix.vecSpaceFourierMatrix`, `Matrix.finiteFieldTraceFourierMatrix`, `Matrix.IsAbelianFourierMatrix` (and instances).
- `Matrix.fourierSubmatrix`, `IsAbelianFourierMatrix.isETF_fourierSubmatrix_iff_isDifferenceSet`, `IsAbelianFourierMatrix.isETF_params_iff_isDifferenceSet`, `Matrix.fourierModulation`, `IsAbelianFourierMatrix.fourierModulationHom`, `Matrix.indicatorFourierMatrix`, `IsAbelianFourierMatrix.isTightFrame_indicatorFourierMatrix_span`, `IsAbelianFourierMatrix.hasConstantCoherence_indicatorFourierMatrix_span_iff`.
- `Matrix.paleyETF`, `Matrix.paleyTraceSum`, `Matrix.isETF_paleyETF`, `Matrix.paleyETF_gram_apply`, `Matrix.det_submatrix_cyclicFourierMatrix_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between Fourier ETFs and abelian difference sets, Gauss-sum Paley ETFs, and prime-order minor invertibility. (75 declarations; Xia, Zhou & Giannakis 2005; Renes 2007; Fickus, Mixon & Jasper 2016)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Xia, Zhou & Giannakis 2005](https://doi.org/10.1109/tit.2005.846411), *Achieving the Welch Bound With Difference Sets*; [Renes 2007](https://doi.org/10.1016/j.laa.2007.05.029), *Equiangular tight frames from Paley tournaments*; [Fickus, Mixon & Jasper 2016](https://doi.org/10.1109/tit.2016.2587865), *Equiangular Tight Frames From Hyperovals*


### Unified Gerzon Cardinality Bound and Maximal Equiangular Tight Frames

`PaperLib.Analysis.EquiangularTightFrame.GerzonBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/GerzonBound.lean) · 27 public theorems · 6 definitions · 705 lines

Unified dimension-counting upper bounds and maximal-cardinality tightness characterizations for equiangular vector families and equiangular tight frames (ETFs) over any `RCLike` scalar field `𝕜`. Over a real-like scalar field (`(RCLike.I : 𝕜) = 0`, such as `ℝ`), the rank-one projectors onto the columns of an equiangular matrix lie in the space of symmetric `d × d` matrices of dimension `d * (d + 1) / 2`, yielding the real Gerzon bound `n ≤ d * (d + 1) / 2`; over a complex-like scalar field (`(RCLike.I : 𝕜) ≠ 0`, such as `ℂ`), they lie in the `d ^ 2`-dimensional matrix space, yielding `n ≤ d ^ 2`. Conversely, any equiangular system with `a < b` attaining `gerzonBound 𝕜 d` for `d > 1` spans the ambient matrix space (symmetric or full), forcing the identity matrix to be an equal-weight combination of the rank-one column projectors so that the system is automatically a tight frame attaining the maximal Welch coherence `b * welchMaxCoherence 𝕜 d`.

**Main declarations**

- Gerzon bound and maximal Welch coherence (`Matrix`): `Matrix.gerzonBound`, `Matrix.gerzonBound_def`, `Matrix.gerzonBound_of_I_eq_zero`, `Matrix.gerzonBound_of_I_ne_zero`, `Matrix.gerzonBound_real`, `Matrix.gerzonBound_complex`, `Matrix.self_le_gerzonBound`, `Matrix.lt_gerzonBound`, `Matrix.one_lt_gerzonBound`, `Matrix.welchMaxCoherence`, `Matrix.welchMaxCoherence_def`, `Matrix.welchMaxCoherence_of_I_eq_zero`, `Matrix.welchMaxCoherence_of_I_ne_zero`, `Matrix.welchMaxCoherence_real`, `Matrix.welchMaxCoherence_complex`, `Matrix.welchMaxCoherence_pos`, `Matrix.welchMaxCoherence_lt_one`, `Matrix.welchMaxCoherence_sq`.
- Real and unified Gerzon upper bounds (`Matrix`): `Matrix.IsEquiangular.linearIndependent_rankOne_of_lt`, `Matrix.IsEquiangular.card_le_choose_of_I_eq_zero`, `Matrix.IsEquiangular.card_le_gerzonBound_of_lt`, `Matrix.IsETF.card_le_gerzonBound`.
- Maximal equiangular systems and Welch saturation (`Matrix`): `Matrix.IsETF.coherence_eq_mul_welchMaxCoherence`, `Matrix.IsEquiangular.isETF_of_card_eq_gerzonBound`.
- Concrete maximal ETF and sharpness witnesses (`Matrix`): `Matrix.planarEquilateralETF`, `Matrix.planarEquilateralETF_def`, `Matrix.isETF_planarEquilateralETF`, `Matrix.complexTetrahedralETF`, `Matrix.complexTetrahedralETF_def`, `Matrix.isETF_complexTetrahedralETF`, `Matrix.not_isEquiangular_real_two_four`.

**Literature-linked results**

- *theorem, exact match* — Proves real and complex Gerzon cardinality bounds and automatic tight-frame saturation at maximal cardinality. (27 declarations; Lemmens & Seidel 1973; Sustik, Tropp, Dhillon & Heath 2007; Delsarte, Goethals & Seidel 1977)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Lemmens & Seidel 1973](https://doi.org/10.1016/0021-8693(73)90123-3), *Equiangular lines*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*


### Mutually Unbiased Equiangular Tight Frames and Hyperbolic-Symplectic Paired Difference Sets

`PaperLib.Analysis.EquiangularTightFrame.HyperbolicPaired` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/HyperbolicPaired.lean) · 52 public theorems · 9 definitions · 1,293 lines

Cross-coherence rigidity for mutually unbiased frame matrices over `RCLike` scalar fields, the spectral equivalence between real unit-norm mutually unbiased equiangular tight frames (MUETFs) and paired bi-equiangular `±1` sign matrices together with parameter integrality conditions, and the infinite family of real MUETFs constructed from the hyperbolic quadratic form and its symplectic polar form on `Fin (2 * s) → ZMod 2`.

**Main declarations**

- Mutually unbiased frame matrices (`Matrix`): `Matrix.IsMutuallyUnbiased`, `Matrix.isMutuallyUnbiased_iff_norm_conjTranspose_mul_apply`, `Matrix.IsMutuallyUnbiased.card_mul_coherence_sq_eq`, `Matrix.IsMutuallyUnbiased.coherence_sq_eq_of_isETF`, `Matrix.IsMutuallyUnbiased.coherence_eq_inv_sqrt_of_unit`, `Matrix.isMutuallyUnbiased_one_hadamard_fin_two`, `Matrix.not_exists_isMutuallyUnbiased_one_self_fin_two`.
- Paired bi-equiangular sign matrices and MUETF equivalence (`Matrix`): `Matrix.IsPairedBiEquiangularSignMatrix`, `Matrix.IsPairedBiEquiangularSignMatrix.reindex`, `Matrix.unit_muetf_signMatrix_mul_transpose`, `Matrix.transpose_mul_unit_muetf_signMatrix`, `Matrix.isPairedBiEquiangularSignMatrix_of_unit_muetf`, `Matrix.exists_unit_muetf_of_isPairedBiEquiangularSignMatrix`, `Matrix.exists_unit_muetf_iff_exists_isPairedBiEquiangularSignMatrix`, `Matrix.IsPairedBiEquiangularSignMatrix.integrality`, `Matrix.isPairedBiEquiangularSignMatrix_hadamard_fin_two`, `Matrix.not_isPairedBiEquiangularSignMatrix_one_fin_two`.
- Hyperbolic-symplectic infinite family (`Matrix`): `Matrix.hyperbolicQuadForm`, `Matrix.hyperbolicSymplecticForm`, `Matrix.hyperbolicQuadForm_add`, `Matrix.zmodTwoSign`, `Matrix.one_add_zmodTwoSign_div_two`, `Matrix.one_sub_zmodTwoSign_div_two`, `Matrix.sum_zmodTwoSign_hyperbolicSymplecticForm`, `Matrix.sum_zmodTwoSign_hyperbolicQuadForm_add_symplectic`, `Matrix.HyperbolicOneSet`, `Matrix.HyperbolicZeroSet`, `Matrix.card_hyperbolicOneSet`, `Matrix.card_hyperbolicZeroSet`, `Matrix.hyperbolicPairedMatrix`, `Matrix.hyperbolicPairedMatrix_mul_transpose`, `Matrix.transpose_mul_hyperbolicPairedMatrix`, `Matrix.hyperbolicPairedMatrix_mul_transpose_mul_self`, `Matrix.three_dvd_two_pow_two_mul_sub_one`, `Matrix.rank_hyperbolicPairedMatrix`, `Matrix.isPairedBiEquiangularSignMatrix_hyperbolicPairedMatrix`, `Matrix.exists_hyperbolic_unit_muetf`.

**Literature-linked results**

- *theorem, exact match* — Proves cross-coherence rigidity, sign-matrix equivalence, and hyperbolic-symplectic paired MUETF constructions. (52 declarations; Fickus & Mayo 2020; Cameron & Seidel 1973; Durt, Englert, Bengtsson & Życzkowski 2010)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Fickus & Mayo 2020](https://doi.org/10.1109/tit.2020.3042735), *Mutually Unbiased Equiangular Tight Frames*; [Cameron & Seidel 1973](https://doi.org/10.1016/1385-7258(73)90014-0), *Quadratic forms over GF(2)*; [Durt, Englert, Bengtsson & Życzkowski 2010](https://doi.org/10.1142/s0219749910006502), *On mutually unbiased bases*


### Mutually Unbiased Bases, Wootters--Fields Constructions, and Sparse Recovery

`PaperLib.Analysis.EquiangularTightFrame.MutuallyUnbiasedBases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/MutuallyUnbiasedBases.lean) · 56 public theorems · 9 definitions · 1,485 lines

Flags: 1 formalization caveat

Develops column mutual coherence (`Matrix.colMutualCoherence`) over `[RCLike 𝕜]` and sparse recovery, MUB families (`Matrix.IsMUBFamily`) and `Matrix.stackMUB` bridged to `OrthonormalBasis.mutualCoherence`, the Wootters--Fields upper bound `d + 1` (`d ≥ 2`, sharp at `d = 1`), explicit prime-power and power-of-two four-sign MUB constructions, the Gaussian-integer `2 ^ n` root-of-unity theorem, and `[Nontrivial]` witnesses in dimensions `2` and `4`.

**Main declarations**

- **Coherence & spark**: `Matrix.colMutualCoherence`, `Matrix.colMutualCoherence_le_iff`, `Matrix.colMutualCoherence_eq_mutualCoherence`, `Matrix.one_add_inv_colMutualCoherence_le_spark_ennreal`, `Matrix.injOn_sparse_of_two_mul_lt_one_add_inv_colMutualCoherence`.
- **MUB families & bases**: `Matrix.IsMUBFamily`, `Matrix.stackMUB`, `Matrix.colMutualCoherence_stackMUB`, `Matrix.IsMUBFamily.injOn_sparse_stackMUB`, `Matrix.IsMUBFamily.orthonormalBasis`, `OrthonormalBasis.isMUBFamily_transitionMatrix_iff`.
- **Bounds & prime powers**: `Matrix.card_le_add_one_of_isMUBFamily`, `Matrix.woottersFieldsOddMUB`, `Matrix.woottersFieldsTraceFormZModFour`, `Matrix.woottersFieldsEvenMUB`, `Matrix.exists_mubFamily_card_add_one_of_isPrimePow`, `Matrix.exists_fourSign_mubFamily_of_two_pow`.
- **Quantization & witnesses**: `Matrix.gaussianInt_div_sqrt_two_pow_mem_rootOfUnity`, `Matrix.inner_mem_rootOfUnity_of_fourSign_two_pow`, `Matrix.mubFinTwo`, `Matrix.exists_mubFamily_fin_two_three`, `Matrix.exists_fourSign_mubFamily_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Proves the d + 1 MUB upper bound, sparse-recovery coherence-spark inequalities, and explicit dimension 2 and 4 MUBs. (55 declarations; Durt, Englert, Bengtsson & Życzkowski 2010; Bandyopadhyay, Boykin, Roychowdhury & Vatan 2002; Donoho & Elad 2003)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Durt, Englert, Bengtsson & Życzkowski 2010](https://doi.org/10.1142/s0219749910006502), *On mutually unbiased bases*; [Bandyopadhyay, Boykin, Roychowdhury & Vatan 2002](https://doi.org/10.1007/s00453-002-0980-7), *A New Proof for the Existence of Mutually Unbiased Bases*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via ℓ 1 minimization*


### Neumann Integrality Theorem and Seidel Matrices of Equiangular Systems

`PaperLib.Analysis.EquiangularTightFrame.NeumannIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/NeumannIntegrality.lean) · 24 public theorems · 5 definitions · 1,044 lines

Theory of symmetric Seidel matrices (`Matrix.IsSeidelMatrix`), Seidel matrices associated with real equiangular line configurations (`Matrix.seidelOfEquiangular`), modulo-2 characteristic polynomial parity obstruction forcing repeated integer eigenvalues to be odd, the conference-boundary dichotomy at `card J = 2 * card I`, and Neumann's odd-integer integrality theorem (`b / a` is a positive odd integer whenever `2 * card I < card J`).

**Main declarations**

- `Matrix.IsSeidelMatrix`, `Matrix.isSeidelMatrix_def`, `Matrix.isSeidelMatrix_iff`, `Matrix.IsSeidelMatrix.isSymm`, `Matrix.IsSeidelMatrix.diag`, `Matrix.IsSeidelMatrix.off_diag`, `Matrix.IsSeidelMatrix.trace_eq_zero`, `Matrix.IsSeidelMatrix.diag_mul_self`, `Matrix.IsSeidelMatrix.trace_mul_self`.
- `Matrix.seidelOfEquiangular`, `Matrix.seidelOfEquiangular_def`, `Matrix.seidelOfEquiangular_apply`, `Matrix.isSeidelMatrix_seidelOfEquiangular`, `Matrix.transpose_mul_eq_smul_add_seidelOfEquiangular`.
- `Matrix.charpoly_allOnes_fin_succ`, `Matrix.IsSeidelMatrix.odd_of_sq_dvd_charpoly`, `Matrix.IsSeidelMatrix.odd_int_of_pow_dvd_charpoly`, `Matrix.IsSeidelMatrix.int_or_sq_eq_of_half_card_pow_dvd_charpoly`.
- `Matrix.IsEquiangular.neumann_integrality`, `Matrix.IsEquiangular.div_coherence_int_or_sq_eq_of_card_eq_two_mul`.
- `Matrix.evenWeightCodeEquiangularMatrix`, `Matrix.isEquiangular_evenWeightCodeEquiangularMatrix`, `Matrix.icosahedronEquiangularMatrix`, `Matrix.isEquiangular_icosahedronEquiangularMatrix`.

**Literature-linked results**

- *theorem, exact match* — Proves modulo-2 spectral parity obstructions, conference boundaries, and Neumann odd-integer integrality. (24 declarations; Lemmens & Seidel 1973; Lint & Seidel 1966; Neumaier 1989)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Lemmens & Seidel 1973](https://doi.org/10.1016/0021-8693(73)90123-3), *Equiangular lines*; [Lint & Seidel 1966](https://doi.org/10.1016/s1385-7258(66)50038-5), *Equilateral point sets in elliptic geometry*; [Neumaier 1989](https://doi.org/10.1016/0024-3795(89)90456-4), *Graph representations, two-distance sets, and equiangular lines*


### Van Lint–Seidel Relative Bounds and Symmetric Outer-Product Gerzon Bounds

`PaperLib.Analysis.EquiangularTightFrame.RelativeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/RelativeBound.lean) · 24 public theorems · 3 definitions · 442 lines

Hermitian trace and Welch inner-product inequalities, the van Lint–Seidel relative coherence bound for equiangular systems, the characteristic-free `R`-linear equivalence between symmetric `n × n` matrices (`selfAdjointMatricesSubmodule (1 : Matrix n n R)`) and functions on unordered pairs (`Sym2 n → R`), characteristic-free rank-1 outer-product linear independence, and the sharp real Gerzon bound `card J ≤ card I * (card I + 1) / 2`.

**Main declarations**

- Symmetric matrix submodule and characteristic-free outer-product Gerzon bound (`Matrix`): `Matrix.mem_selfAdjointMatricesSubmodule_one`, `Matrix.selfAdjointMatricesSubmoduleOneEquivSym2`, `Matrix.selfAdjointMatricesSubmoduleOneEquivSym2_apply_mk`, `Matrix.coe_selfAdjointMatricesSubmoduleOneEquivSym2_symm_apply`, `Matrix.finrank_selfAdjointMatricesSubmodule_one`, `Matrix.vecMulVec_self_isSymm`, `Matrix.vecMulVec_self_mem_selfAdjointMatricesSubmodule_one`, `Matrix.trace_vecMulVec_self`, `Matrix.trace_vecMulVec_self_mul`, `Matrix.linearIndependent_vecMulVec_self_of_dotProduct`, `Matrix.card_le_choose_of_dotProduct_sq_eq`.
- Sharp real Gerzon bound (`Matrix`): `Matrix.IsEquiangular.card_le_choose_of_lt`, `Matrix.IsETF.card_le_choose_real`, `Matrix.IsETF.not_real_card_two_four`.
- Hermitian Welch inequality and van Lint–Seidel relative bounds (`Matrix`): `Matrix.IsHermitian.re_trace_sq_le_card_mul_re_trace_mul_self`, `Matrix.welch_sum_norm_inner_sq`, `Matrix.IsEquiangular.vanLintSeidel_bound_of_nonempty`, `Matrix.IsEquiangular.vanLintSeidel_bound`, `Matrix.IsEquiangular.card_le_div_of_lt`.
- Concrete saturation and sharpness witnesses (`Matrix`): `Matrix.regularTetrahedronMatrix`, `Matrix.regularTetrahedronMatrix_def`, `Matrix.regularTetrahedronMatrix_apply`, `Matrix.isETF_regularTetrahedronMatrix`, `Matrix.antipodalFinOneTwoMatrix`, `Matrix.antipodalFinOneTwoMatrix_def`, `Matrix.antipodalFinOneTwoMatrix_apply`, `Matrix.isEquiangular_antipodalFinOneTwoMatrix`.

**Literature-linked results**

- *theorem, exact match* — Proves Hermitian Welch trace inequalities, van Lint-Seidel relative coherence bounds, and rank-1 symmetric Gerzon bounds. (24 declarations; Lint & Seidel 1966; Lemmens & Seidel 1973; Neumaier 1989)

**Sources**: [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Lint & Seidel 1966](https://doi.org/10.1016/s1385-7258(66)50038-5), *Equilateral point sets in elliptic geometry*; [Lemmens & Seidel 1973](https://doi.org/10.1016/0021-8693(73)90123-3), *Equiangular lines*; [Neumaier 1989](https://doi.org/10.1016/0024-3795(89)90456-4), *Graph representations, two-distance sets, and equiangular lines*


### Skew-Conference Matrices, Paley ETFs, and Möbius / `PSL(2, F)` Rigidity

`PaperLib.Analysis.EquiangularTightFrame.SkewConference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/SkewConference.lean) · 34 public theorems · 8 definitions · 1,472 lines

Skew-conference matrices over general rings, the Paley skew-conference construction on `Option F` for finite fields `F` with `Fintype.card F % 4 = 3`, purely imaginary skew-conference Gram matrices, Möbius / `SL(2, F)` / `PSL(2, F)` actions and invariance, odd point-stabilizer parity, the elementary-abelian-2 translation obstruction in dimension `d ≥ 3`, and `PSL(2, F)` rigidity for purely imaginary skew-conference equiangular tight frames.

**Main declarations**

- Skew-conference matrices and Paley construction (`Matrix`): `Matrix.IsSkewConferenceMatrix`, `Matrix.isSkewConferenceMatrix_def`, `Matrix.isSkewConferenceMatrix_iff`, `Matrix.purelyImagGramMatrix`, `Matrix.purelyImagGramMatrix_def`, `Matrix.purelyImagGramMatrix_apply`, `Matrix.paleySkewConferenceMatrix`, `Matrix.paleySkewConferenceMatrix_def`, `Matrix.paleySkewConferenceMatrix_none_none`, `Matrix.paleySkewConferenceMatrix_none_some`, `Matrix.paleySkewConferenceMatrix_some_none`, `Matrix.paleySkewConferenceMatrix_some_some`, `Matrix.isSkewConferenceMatrix_paleySkewConferenceMatrix`, `Matrix.IsSkewConferenceMatrix.exists_etf_purely_imaginary`.
- Möbius action and `SL(2, F)` / `PSL(2, F)` invariance (`Matrix`): `Matrix.paleyMobiusFun`, `Matrix.paleyMobiusFun_def`, `Matrix.paleyMobiusFun_none`, `Matrix.paleyMobiusFun_some`, `Matrix.paleyMobiusPerm`, `Matrix.paleyMobiusPerm_def`, `Matrix.paleyMobiusPerm_apply`, `Matrix.paleyMobiusGauge`, `Matrix.paleyMobiusGauge_def`, `Matrix.paleyMobiusGauge_none`, `Matrix.paleyMobiusGauge_some`, `Matrix.paleyMobiusGauge_sq_one`, `Matrix.paleySkewConferenceMatrix_mobius`, `Matrix.slTwoMobiusHom`, `Matrix.slTwoMobiusHom_def`, `Matrix.slTwoMobiusHom_apply`, `Matrix.ker_slTwoMobiusHom`, `Matrix.pslTwoMobiusHom`, `Matrix.pslTwoMobiusHom_def`, `Matrix.pslTwoMobiusHom_mk`, `Matrix.pslTwoMobiusHom_injective`.
- Odd stabilizer and elementary-abelian-2 obstruction (`Matrix`): `Matrix.IsETF.odd_natCard_stabilizer_of_purelyImagGramMatrix`, `Matrix.IsETF.not_two_mul_card_dvd_of_purelyImagGramMatrix`, `Matrix.not_forall_addLeft_tripleSign_invariant_zmod_two`, `Matrix.IsETF.not_isTranslationInvariant_zmod_two_of_purelyImagGramMatrix`.
- `PSL(2, F)` skew-conference rigidity (`Matrix`): `Matrix.IsETF.exists_paleySkewConference_of_pslTwo_le_lineSymmetryGroup`.
- Concrete `[Nontrivial]` witnesses (`Matrix`): `Matrix.isSkewConferenceMatrix_paley_zmod_three`, `Matrix.not_isSkewConferenceMatrix_one_fin_four`.

**Literature-linked results**

- *theorem, exact match* — Proves Paley skew-conference ETF existence, Mobius invariance, and PSL(2, F) symmetry rigidity. (34 declarations; Paley 1933; Renes 2007; Koukouvinos & Stylianou 2007)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Renes 2007](https://doi.org/10.1016/j.laa.2007.05.029), *Equiangular tight frames from Paley tournaments*; [Koukouvinos & Stylianou 2007](https://doi.org/10.1016/j.disc.2006.06.037), *On skew-Hadamard matrices*


### Spark, Full Spark, and Welch–Spark Bound

`PaperLib.Analysis.EquiangularTightFrame.Spark` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Spark.lean) · 62 public theorems · 8 definitions · 895 lines

Flags: 1 formalization caveat

Matroid-theoretic linear dependence of finite column subfamilies (`Matrix.IsLinearlyDependentSubfamily`), the natural-number spark (girth) of a matrix (`Matrix.sparkNat`, bridged to the canonical `ℕ∞`-valued `Matrix.spark` from `PaperLib.LinearAlgebra.Matrix.Spark` via `Matrix.sparkNat_eq_toNat_spark` and `Matrix.natCast_sparkNat_eq_spark`), full-spark matrices (`Matrix.IsFullSpark`) and their determinant characterization, concrete rank-`d` spark witnesses, and the Welch–spark lower bound (`Matrix.IsEquiangular.one_add_div_le_sparkNat`, `Matrix.IsETF.one_add_sqrt_le_sparkNat`), together with `[Nontrivial]` positive and negative full-spark witnesses.

**Main declarations**

- Dependent subfamilies (`Matrix`): `Matrix.IsLinearlyDependentSubfamily`, `Matrix.isLinearlyDependentSubfamily_def`, `Matrix.isLinearlyDependentSubfamily_iff`, `Matrix.isLinearlyDependentSubfamily_iff_exists_sum_eq_zero`, `Matrix.IsLinearlyDependentSubfamily.mono`, `Matrix.not_isLinearlyDependentSubfamily_empty`, `Matrix.IsLinearlyDependentSubfamily.nonempty`, `Matrix.IsLinearlyDependentSubfamily.card_pos`, `Matrix.isLinearlyDependentSubfamily_singleton`, `Matrix.isLinearlyDependentSubfamily_of_card_lt`, `Matrix.exists_isLinearlyDependentSubfamily_of_card_lt`, `Matrix.isLinearlyDependentSubfamily_unitary_mul_diagonal_iff`, `Matrix.isLinearlyDependentSubfamily_submatrix_equiv_iff`, `Matrix.isLinearlyDependentSubfamily_submatrix_equiv_image_iff`.
- Natural-number spark and bridge to `Matrix.spark` (`Matrix`): `Matrix.sparkNat`, `Matrix.sparkNat_def`, `Matrix.sparkNat_eq_toNat_spark`, `Matrix.natCast_sparkNat_eq_spark`, `Matrix.sparkNat_le_card`, `Matrix.exists_isLinearlyDependentSubfamily_card_eq_sparkNat_of_exists`, `Matrix.exists_isLinearlyDependentSubfamily_card_eq_sparkNat`, `Matrix.linearIndependent_of_card_lt_sparkNat`, `Matrix.sparkNat_le_card_add_one`, `Matrix.one_le_sparkNat_of_card_lt`, `Matrix.IsEquiangular.two_le_sparkNat_of_card_lt`, `Matrix.IsEquiangular.coherence_pos_of_card_lt`, `Matrix.sparkNat_eq_one_of_frameCol_eq_zero`, `Matrix.sparkNat_eq_two_of_frameCol_eq`, `Matrix.sparkNat_unitary_mul_diagonal`, `Matrix.sparkNat_submatrix_equiv`.
- Full spark (`Matrix`): `Matrix.IsFullSpark`, `Matrix.isFullSpark_def`, `Matrix.isFullSpark_iff`, `Matrix.isFullSpark_iff_inGeneralLinearPosition`, `Matrix.isFullSpark_iff_forall_card_le`, `Matrix.isFullSpark_of_forall_det_submatrix_ne_zero`, `Matrix.isFullSpark_iff_forall_det_submatrix_ne_zero`, `Matrix.isFullSpark_unitary_mul_diagonal_iff`, `Matrix.isFullSpark_submatrix_equiv_iff`.
- Rank-`d` spark witnesses (`Matrix`): `Matrix.stdBasisAllOnesMatrix`, `Matrix.sparkNat_stdBasisAllOnesMatrix`, `Matrix.isFullSpark_stdBasisAllOnesMatrix`, `Matrix.finrank_span_range_stdBasisAllOnesMatrix`, `Matrix.stdBasisDupMatrix`, `Matrix.sparkNat_stdBasisDupMatrix`, `Matrix.not_isFullSpark_stdBasisDupMatrix`, `Matrix.finrank_span_range_stdBasisDupMatrix`, `Matrix.stdBasisZeroColMatrix`, `Matrix.sparkNat_stdBasisZeroColMatrix`, `Matrix.not_isFullSpark_stdBasisZeroColMatrix`, `Matrix.finrank_span_range_stdBasisZeroColMatrix`, `Matrix.exists_nontrivial_isFullSpark`, `Matrix.exists_nontrivial_not_isFullSpark`.
- Welch–spark bound (`Matrix`): `Matrix.IsEquiangular.one_add_div_le_card_of_dependent`, `Matrix.IsEquiangular.one_add_div_le_sparkNat`, `Matrix.IsETF.div_coherence_eq_sqrt`, `Matrix.IsETF.one_add_sqrt_le_sparkNat`.

**Literature-linked results**

- *theorem, exact match* — Proves determinant characterizations of full spark and the Welch-spark lower bound for equiangular frames. (62 declarations; Donoho & Elad 2003; Alexeev, Cahill & Mixon 2012; Fickus, Mixon & Tremain 2011)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Donoho & Elad 2003](https://doi.org/10.1073/pnas.0437847100), *Optimally sparse representation in general (nonorthogonal) dictionaries via ℓ 1 minimization*; [Alexeev, Cahill & Mixon 2012](https://doi.org/10.1007/s00041-012-9235-4), *Full Spark Frames*; [Fickus, Mixon & Tremain 2011](https://doi.org/10.1016/j.laa.2011.06.027), *Steiner equiangular tight frames*


### Switching Equivalence, Naimark Complements, and Symmetry Groups of ETFs

`PaperLib.Analysis.EquiangularTightFrame.Switching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Switching.lean) · 50 public theorems · 7 definitions · 1,411 lines

Switching equivalence, triple products, Gram-matrix unitary rigidity, Naimark complements, vector and line symmetry groups (Chien–Waldron characterization), and `2`-transitive / `3`-transitive / `3`-homogeneous ETF rigidity over `RCLike` fields.

**Main declarations**

- Triple products and switching equivalence (`Matrix`): `Matrix.tripleProduct`, `Matrix.tripleProduct_def`, `Matrix.tripleProduct_cyclic`, `Matrix.star_tripleProduct`, `Matrix.IsSwitchingEquivalent`, `Matrix.isSwitchingEquivalent_def`, `Matrix.isSwitchingEquivalent_iff`, `Matrix.frameCol_unitary_mul_diagonal`, `Matrix.inner_frameCol_unitary_mul_diagonal`, `Matrix.isSwitchingEquivalent_refl`, `Matrix.IsSwitchingEquivalent.symm`, `Matrix.IsSwitchingEquivalent.trans`, `Matrix.IsSwitchingEquivalent.isTightFrameMatrix`, `Matrix.IsSwitchingEquivalent.isEquiangular`, `Matrix.IsSwitchingEquivalent.isETF`, `Matrix.IsSwitchingEquivalent.isSimplexETF`, `Matrix.IsSwitchingEquivalent.tripleProduct_eq`, `Matrix.exists_unitaryGroup_mul_eq_of_gram_eq`, `Matrix.isSwitchingEquivalent_iff_tripleProduct_eq`, `Matrix.IsETF.isSwitchingEquivalent_iff_tripleProduct_eq`.
- Naimark complements (`Matrix`): `Matrix.IsNaimarkComplement`, `Matrix.isNaimarkComplement_def`, `Matrix.isNaimarkComplement_iff`, `Matrix.IsNaimarkComplement.symm`, `Matrix.IsNaimarkComplement.inner_frameCol_of_ne`, `Matrix.IsNaimarkComplement.norm_frameCol_sq`, `Matrix.IsNaimarkComplement.tripleProduct_eq_neg`, `Matrix.IsETF.isETF_of_isNaimarkComplement`, `Matrix.IsETF.exists_isNaimarkComplement`.
- Symmetry groups and Chien–Waldron characterization (`Matrix`): `Matrix.IsVectorAutomorphism`, `Matrix.isVectorAutomorphism_def`, `Matrix.isVectorAutomorphism_iff`, `Matrix.isVectorAutomorphism_iff_mul_eq_submatrix`, `Matrix.IsLineAutomorphism`, `Matrix.isLineAutomorphism_def`, `Matrix.isLineAutomorphism_iff`, `Matrix.isLineAutomorphism_iff_outerProduct`, `Matrix.vectorSymmetryGroup`, `Matrix.vectorSymmetryGroup_def`, `Matrix.mem_vectorSymmetryGroup`, `Matrix.lineSymmetryGroup`, `Matrix.lineSymmetryGroup_def`, `Matrix.mem_lineSymmetryGroup`, `Matrix.vectorSymmetryGroup_le_lineSymmetryGroup`, `Matrix.mem_vectorSymmetryGroup_iff`, `Matrix.IsETF.mem_lineSymmetryGroup_iff`, `Matrix.IsNaimarkComplement.vectorSymmetryGroup_eq`, `Matrix.IsNaimarkComplement.lineSymmetryGroup_eq`, `Matrix.IsETF.vectorSymmetryGroup_eq_top_of_card_eq`, `Matrix.IsETF.lineSymmetryGroup_eq_top_of_card_eq`, `Matrix.IsRegularSimplexETF.vectorSymmetryGroup_eq_top`, `Matrix.IsSimplexETF.lineSymmetryGroup_eq_top`.
- Transitivity and `3`-homogeneity rigidity (`Matrix`): `Matrix.IsETF.card_eq_or_isRegularSimplexETF_of_two_pretransitive`, `Matrix.IsETF.card_eq_or_isSimplexETF_of_three_pretransitive`, `Matrix.IsETF.three_homogeneous_trichotomy`.
- Concrete `[Nontrivial]` witnesses (`Matrix`): `Matrix.exists_isSwitchingEquivalent_fin_two`, `Matrix.not_isSwitchingEquivalent_fin_two_scale`.

**Literature-linked results**

- *theorem, exact match* — Proves Gram unitary rigidity, Chien-Waldron symmetry characterization, and 2-/3-transitive ETF rigidity. (50 declarations; Chien & Waldron 2016; Bodmann, Paulsen & Tomforde 2008; Lemmens & Seidel 1973)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Chien & Waldron 2016](https://doi.org/10.1137/15m1042140), *A Characterization of Projective Unitary Equivalence of Finite Frames and Applications*; [Bodmann, Paulsen & Tomforde 2008](https://doi.org/10.1016/j.laa.2008.08.002), *Equiangular tight frames from complex Seidel matrices containing cube roots of unity*; [Lemmens & Seidel 1973](https://doi.org/10.1016/0021-8693(73)90123-3), *Equiangular lines*


### The General Welch Coherence Bound for Unit-Norm Dictionaries

`PaperLib.Analysis.EquiangularTightFrame.Welch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/Welch.lean) · 23 public theorems · 2 definitions · 388 lines

Bounded column coherence (`Matrix.IsFrameCoherenceBounded`) for finite-dimensional column families over any `RCLike` scalar field `𝕜`, the general Welch coherence lower bound `((card J : ℝ) - card I) / ((card I : ℝ) * ((card J : ℝ) - 1)) ≤ μ ^ 2` (`Matrix.IsFrameCoherenceBounded.welch_bound`, `Matrix.welch_bound_real`), the half-dimension corollary `1 / (2 * (card I : ℝ)) ≤ μ ^ 2` for `2 * card I ≤ card J` (`Matrix.IsFrameCoherenceBounded.inv_two_mul_card_le_sq`, `Matrix.welch_bound_half_dim_real`), and concrete positive, equality-attaining, and negative witnesses.

**Main declarations**

- Bounded coherence predicate and API (`Matrix`): `Matrix.IsFrameCoherenceBounded`, `Matrix.isFrameCoherenceBounded_def`, `Matrix.isFrameCoherenceBounded_iff`, `Matrix.IsFrameCoherenceBounded.nonneg`, `Matrix.IsFrameCoherenceBounded.norm_frameCol`, `Matrix.IsFrameCoherenceBounded.norm_frameCol_sq`, `Matrix.IsFrameCoherenceBounded.norm_inner_frameCol_le`, `Matrix.IsFrameCoherenceBounded.mono`, `Matrix.IsEquiangular.isFrameCoherenceBounded`, `Matrix.isFrameCoherenceBounded_real_iff`.
- General Welch bound and half-dimension corollary (`Matrix`): `Matrix.IsFrameCoherenceBounded.welch_bound`, `Matrix.welch_bound_real`, `Matrix.IsFrameCoherenceBounded.inv_two_mul_card_le_sq`, `Matrix.welch_bound_half_dim_real`.
- Sharpness and non-vacuity witnesses (`Matrix`): `Matrix.isFrameCoherenceBounded_one_fin_two`, `Matrix.welch_bound_eq_one_fin_two`, `Matrix.isFrameCoherenceBounded_allOnes_fin_one_two`, `Matrix.welch_bound_eq_allOnes_fin_one_two`, `Matrix.signedBasisFour`, `Matrix.isFrameCoherenceBounded_signedBasisFour`, `Matrix.not_isFrameCoherenceBounded_fin_two_four`, `Matrix.not_isFrameCoherenceBounded_zero_fin_two`, `Matrix.not_isFrameCoherenceBounded_allOnes_fin_one_two_half`.

**Literature-linked results**

- *theorem, exact match* — Proves the general Welch coherence lower bound and half-dimension corollary for unit-norm dictionaries. (23 declarations; Welch 1974; Strohmer & Heath 2003)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Strohmer & Heath 2003](https://doi.org/10.1016/s1063-5203(03)00023-x), *Grassmannian frames with applications to coding and communication*


### Mutual Coherence, the Welch Bound, and Strohmer–Heath Equality

`PaperLib.Analysis.EquiangularTightFrame.WelchBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EquiangularTightFrame/WelchBound.lean) · 34 public theorems · 9 definitions · 712 lines

Flags: 1 formalization caveat

Mutual coherence (`FiniteFrame.maxCoherence`) of finite vector families over `[RCLike 𝕜]`, its cosine bridge to projective angular minimum pairwise distance on `ℙ 𝕜 E`, the Welch lower bound (`FiniteFrame.welch_bound_sq`, `FiniteFrame.welch_bound`), the Strohmer–Heath equality characterization (`FiniteFrame.maxCoherence_sq_eq_welch_iff`, `FiniteFrame.maxCoherence_eq_welch_iff`), the regular simplex ETF (`FiniteFrame.simplexETF`), and an icosahedral four-vector equiangular non-tight frame witness (`FiniteFrame.icosahedralEquiangularFrame`), proved under standard Lean axioms.

**Main declarations & source correspondence**

- `def:etf-welch-coherence` / `prop:etf-welch-coherence-angular`: `maxCoherence`, `maxCoherence_def`, `maxCoherence_eq_zero_of_card_le_one`, `isGreatest_norm_inner_maxCoherence`, `exists_ne_norm_inner_eq_maxCoherence`, `norm_inner_le_maxCoherence`, `maxCoherence_nonneg`, `maxCoherence_le_iff`, `maxCoherence_eq_of_hasConstantCoherence`, `cos_minPairwiseDist_eq_maxCoherence`.
- `thm:etf-welch-strohmer-heath`: `IsTight.bound_eq_card_div_finrank`, `welch_bound_sq`, `welch_bound`, `maxCoherence_sq_eq_welch_iff`, `maxCoherence_eq_welch_iff`, `maxCoherence_sq_eq_welch_iff_exists`, `maxCoherence_eq_welch_iff_exists`, `inv_finrank_le_maxCoherence`, `maxCoherence_eq_inv_finrank_iff`.
- `thm:etf-welch-simplex-icosahedral`: `simplexETF`, `norm_simplexETF`, `inner_simplexETF_of_ne`, `hasConstantCoherence_simplexETF`, `maxCoherence_simplexETF`, `isTight_simplexETF`, `isFrame_simplexETF`, `inGeneralLinearPosition_simplexETF`, `icosahedralEquiangularFrame`, `icosahedralEquiangularFrame_def`, `norm_icosahedralEquiangularFrame`, `hasConstantCoherence_icosahedralEquiangularFrame`, `maxCoherence_icosahedralEquiangularFrame`, `inv_three_lt_maxCoherence_icosahedralEquiangularFrame`, `maxCoherence_icosahedralEquiangularFrame_ne_inv_three`, `inGeneralLinearPosition_icosahedralEquiangularFrame`, `isFrame_icosahedralEquiangularFrame`, `not_isTight_icosahedralEquiangularFrame`.

**Literature-linked results**

- *theorem, exact match* — Proves the Welch lower bound, Strohmer-Heath equality characterization, and simplex and icosahedral witnesses. (34 declarations; Welch 1974; Strohmer & Heath 2003; Sustik, Tropp, Dhillon & Heath 2007)

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Strohmer & Heath 2003](https://doi.org/10.1016/s1063-5203(03)00023-x), *Grassmannian frames with applications to coding and communication*; [Sustik, Tropp, Dhillon & Heath 2007](https://doi.org/10.1016/j.laa.2007.05.043), *On the existence of equiangular tight frames*


