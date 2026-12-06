# Matrix Weight

Area `PaperLib.Analysis.MatrixWeight` of DeepMind's PaperLib: 8 modules, 414 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 135 | Matrix Weights, Unit-Interval Dyadic Lattice, Matrix-Weighted $L^2_W$, and Convex-Body Averages |
| `CarlesonEmbedding` | 34 | Culiuc--Treil Matrix-Weighted Carleson Embedding Theorem |
| `CarlesonTree` | 15 | Finite Matrix Carleson Inequality via Dyadic Tree Telescoping and Cofactor Polynomials |
| `DyadicInterval` | 76 | Full-Line Dyadic Intervals $\mathcal{D}(\mathbb{R})$ and Matrix Series Testing Helpers |
| `FullMaximal` | 37 | Full-Line Matrix-Weighted Dyadic Maximal Operators on $\mathcal{D}(\mathbb{R})$ |
| `Maximal` | 60 | Matrix-Weighted Dyadic Maximal Operators, Linearization, and Transplant Gluing |
| `MuckenhouptA2` | 50 | Matrix Muckenhoupt $A_2$, Dyadic $A_2$, Strong Dyadic $A_2$, and Matrix Jensen Inequalities |
| `PetermichlPottReguera` | 7 | Petermichl--Pott--Reguera Matrix-Weighted Dyadic Maximal Theorem |

### Matrix Weights, Unit-Interval Dyadic Lattice, Matrix-Weighted $L^2_W$, and Convex-Body Averages

`PaperLib.Analysis.MatrixWeight.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/Basic.lean) · 135 public theorems · 30 definitions · 1,482 lines

Flags: 3 formalization caveats

Layer 3 infrastructure for matrix-weighted harmonic analysis on $\mathbb{R}$ and $[0, 1)$, reusing `Matrix.weightedNorm` (`PaperLib.Analysis.Matrix.WeightedNorm`) and `PaperLib.MeasureTheory.dyadicInterval1D` (`PaperLib.Analysis.HarmonicAnalysis.DyadicHaar.Basic`).

**Public declarations** (extracted from source; the module docstring lists none)

`weightedNorm_zero_matrix`, `weightedNorm_eq_norm_sqrt`, `weightedNorm_mono`, `weightedNorm_smul_matrix`, `weightedNorm_sq_smul_matrix`, `weightedNorm_conjTranspose_mul_mul`, `weightedNorm_mul_mul_of_isHermitian`, `weightedNorm_sq_mul_mul_of_isHermitian`, `weightedNorm_mul_mul_inv`, `weightedNorm_sq_mul_mul_inv`, `measurable_weightedNorm`, `setIntegral_toEuclideanLin`, `inner_setIntegral_toEuclideanLin`, `setAverage_toEuclideanLin`, `inner_setAverage_toEuclideanLin`, `posSemidef_setIntegral`, `posSemidef_setAverage`, `posDef_setIntegral`, `posDef_setAverage`, `UnitDyadic`, `root`, `root_level`, `root_idx`, `length`, `length_def`, `length_root`, `length_pos`, `leftEndpoint`, `leftEndpoint_def`, `rightEndpoint`, `rightEndpoint_def`, `leftEndpoint_lt_rightEndpoint`, `toSet`, `toSet_def`, `toSet_eq_Ico`, `mem_toSet`, `toSet_root`, `toSet_subset_Ico`, `measurableSet_toSet`, `volume_toSet` …

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Treil & Volberg 1997](https://doi.org/10.1006/jfan.1996.2986), *Wavelets and the Angle between Past and Future*; [Nazarov, Petermichl, Treil & Volberg 2017](https://doi.org/10.1016/j.aim.2017.08.001), *Convex body domination and weighted estimates with matrix weights*; [Goldberg 2003](https://doi.org/10.2140/pjm.2003.211.201), *Matrix A p weights via maximal functions*


### Culiuc--Treil Matrix-Weighted Carleson Embedding Theorem

`PaperLib.Analysis.MatrixWeight.CarlesonEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/CarlesonEmbedding.lean) · 34 public theorems · 14 definitions · 1,186 lines

Flags: 5 formalization caveats

Proves the Culiuc--Treil matrix-weighted Carleson embedding theorem over both the full-line dyadic lattice `MeasureTheory.DyadicInterval` ($\mathcal{D}(\mathbb{R})$) and the unit-interval dyadic lattice `MeasureTheory.UnitDyadic` ($\mathcal{D}([0, 1))$):

**Main declarations**

- `MeasureTheory.HasMatrixCarlesonTestingFull`, `MeasureTheory.IsMatrixCarlesonTestingFull`, `MeasureTheory.HasMatrixCarlesonEmbeddingFull`, `MeasureTheory.IsMatrixCarlesonEmbeddingFull`, `MeasureTheory.matrixCarlesonTestingConstFull`, `MeasureTheory.matrixCarlesonEmbeddingConstFull`: full-line matrix Carleson testing/embedding predicates and guarded best constants.
- `MeasureTheory.HasMatrixCarlesonTestingOn`, `MeasureTheory.IsMatrixCarlesonTestingOn`, `MeasureTheory.HasMatrixCarlesonEmbeddingOn`, `MeasureTheory.IsMatrixCarlesonEmbeddingOn`, `MeasureTheory.matrixCarlesonTestingConstOn`, `MeasureTheory.matrixCarlesonEmbeddingConstOn`: unit-interval `[0, 1)` counterparts.
- `MeasureTheory.matrixCarlesonEmbeddingFull_iff_testing`, `MeasureTheory.matrixCarlesonFull_bestConst_bounds`, `MeasureTheory.matrixCarlesonEmbeddingOn_iff_testing`, `MeasureTheory.matrixCarlesonOn_bestConst_bounds`: Culiuc--Treil equivalence and best-constant estimates on $\mathcal{D}(\mathbb{R})$ and $\mathcal{D}([0, 1))$.
- `MeasureTheory.csInf_pos_eq_matrixCarlesonTestingConstFull`, `MeasureTheory.csInf_pos_eq_matrixCarlesonEmbeddingConstFull`, `MeasureTheory.csInf_pos_eq_matrixCarlesonTestingConstOn`, `MeasureTheory.csInf_pos_eq_matrixCarlesonEmbeddingConstOn`: agreement of `sInf {c > 0 | ...}` and `sInf {c ≥ 0 | ...}` whenever a positive constant exists.
- `MeasureTheory.matrixCarlesonEmbedding_fin_two_witness`, `MeasureTheory.matrixCarlesonEmbedding_noncommuting_fin_two_witness`: nontrivial `Fin 2` positive-definite witnesses (including a genuinely non-commuting $2 \times 2$ matrix weight and non-scalar Carleson sequence) and sharpness checks.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Culiuc & Treil 2017](https://doi.org/10.1093/imrn/rnx222), *The Carleson Embedding Theorem with Matrix Weights*; [Nazarov, Treil & Volberg 1999](https://doi.org/10.1090/s0894-0347-99-00310-0), *The Bellman functions and two-weight inequalities for Haar multipliers*; [Bickel & Wick 2016](https://doi.org/10.1016/j.jmaa.2015.10.023), *A study of the matrix Carleson Embedding Theorem with applications to sparse operators*


### Finite Matrix Carleson Inequality via Dyadic Tree Telescoping and Cofactor Polynomials

`PaperLib.Analysis.MatrixWeight.CarlesonTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/CarlesonTree.lean) · 15 public theorems · 6 definitions · 1,135 lines

Establishes the finite-`Finset` Culiuc--Treil matrix Carleson inequality over `MeasureTheory.DyadicInterval` ($\mathcal{D}(\mathbb{R})$) in arbitrary dimension $d \in \mathbb{N}$ with explicit constant $4 e^2 d^2$: if $W$ is a global matrix weight, $F \subseteq \mathcal{D}(\mathbb{R})$ is finite, each $A_I$ ($I \in F$) is positive semidefinite, and \[ \frac{1}{|K|} \sum_{I \in F,\, I \subseteq K} \langle W \rangle_I A_I \langle W \rangle_I \le c_1 \langle W \rangle_K \] holds for all $K \in \mathcal{D}(\mathbb{R})$ (`c_1 ≥ 0`), then for every $f \in L^2_W(\mathbb{R}^d)$, \[ \sum_{I \in F} \|A_I^{1/2} \langle W f \rangle_I\|^2 \le 4 e^2 d^2 c_1 \|f\|_{L^2_W}^2. \]

**Main declarations**

- `MeasureTheory.matrixCarlesonDimConst`: explicit dimensional constant $C(d) = \max(1, 4 e^2 d^2) > 0$.
- `Matrix.PosDef.inv_add_mul_inv_le_sub_inv`: Bellman inverse-defect Loewner inequality $(B + D)^{-1} D (B + D)^{-1} \le B^{-1} - (B + D)^{-1}$.
- `Matrix.PosDef.inner_avg_inv_le`: Kiefer's midpoint joint convexity of $(M, v) \mapsto \langle v, M^{-1} v \rangle$.
- `MeasureTheory.dyadic_step_defect_le`: one-step dyadic Bellman supermartingale inequality.
- `MeasureTheory.volume_real_mul_inner_setAverage_inv_le`, `MeasureTheory.length_mul_inner_setAverage_inv_le`: matrix-weighted Jensen / $L^2_W$ projection inequalities.
- `MeasureTheory.DyadicInterval.forestRoots`, `MeasureTheory.DyadicInterval.forestRoots_decomposition`: finite dyadic forest root decomposition.
- `MeasureTheory.DyadicInterval.stoppingChildren`, `MeasureTheory.DyadicInterval.stoppingChildren_decomposition`: inclusion-maximal stopping-time children decomposition.
- `MeasureTheory.finset_carleson_embedding_le`: finite-`Finset` matrix Carleson inequality.
- `MeasureTheory.finset_carleson_embedding_fin_two_witness`: nontrivial `Fin 2` witness and sharpness check.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Culiuc & Treil 2017](https://doi.org/10.1093/imrn/rnx222), *The Carleson Embedding Theorem with Matrix Weights*; [Bickel & Wick 2016](https://doi.org/10.1016/j.jmaa.2015.10.023), *A study of the matrix Carleson Embedding Theorem with applications to sparse operators*


### Full-Line Dyadic Intervals $\mathcal{D}(\mathbb{R})$ and Matrix Series Testing Helpers

`PaperLib.Analysis.MatrixWeight.DyadicInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/DyadicInterval.lean) · 76 public theorems · 17 definitions · 715 lines

Flags: 1 formalization caveat

Canonical combinatorial lattice `MeasureTheory.DyadicInterval` of all half-open 1D dyadic intervals $[a 2^{-\ell}, (a + 1) 2^{-\ell}) \subset \mathbb{R}$ (`\ell, a \in \mathbb{Z}`), together with:

- explicit bijection `DyadicInterval.equivNat : DyadicInterval ≃ ℕ` and monotone finite exhaustions `DyadicInterval.finiteSet`,
- dyadic child/parent operations, level disjointness, and nesting trichotomy `subset_or_disjoint`,
- canonical embedding `DyadicInterval.ofUnitDyadic` of `[0, 1)` dyadic intervals `UnitDyadic` and the `[0, 1)` containment trichotomy,
- finite-subinterval level partitions `DyadicInterval.subLevelFinset` inside any `K ∈ D(ℝ)`,
- geometric scale-sum bound `∑' ℓ : ℤ, (2 : ℝ) ^ (-|ℓ| - 2) ≤ 1`,
- positive-semidefinite matrix series summation helper `DyadicInterval.posSemidef_testing_of_finset`.

**Public declarations** (extracted from source; the module docstring lists none)

`DyadicInterval`, `equivIntProd`, `equivIntProd_apply`, `equivIntProd_symm_apply`, `equivNat`, `equivNat_def`, `unit`, `unit_level`, `unit_idx`, `finiteSet`, `mem_finiteSet`, `finiteSet_mono`, `mem_finiteSet_equivNat`, `length`, `length_def`, `length_unit`, `length_pos`, `leftEndpoint`, `leftEndpoint_def`, `rightEndpoint`, `rightEndpoint_def`, `leftEndpoint_lt_rightEndpoint`, `toSet`, `toSet_def`, `toSet_eq_Ico`, `mem_toSet`, `toSet_unit`, `measurableSet_toSet`, `volume_toSet`, `volume_real_toSet`, `volume_toSet_pos`, `volume_toSet_ne_top`, `nonempty_toSet`, `toSet_injective`, `leftChild`, `rightChild`, `parent`, `leftChild_level`, `leftChild_idx`, `rightChild_level` …

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Treil & Volberg 1997](https://doi.org/10.1006/jfan.1996.2986), *Wavelets and the Angle between Past and Future*; [Nazarov, Treil & Volberg 1999](https://doi.org/10.1090/s0894-0347-99-00310-0), *The Bellman functions and two-weight inequalities for Haar multipliers*; [Culiuc & Treil 2017](https://doi.org/10.1093/imrn/rnx222), *The Carleson Embedding Theorem with Matrix Weights*


### Full-Line Matrix-Weighted Dyadic Maximal Operators on $\mathcal{D}(\mathbb{R})$

`PaperLib.Analysis.MatrixWeight.FullMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/FullMaximal.lean) · 37 public theorems · 12 definitions · 751 lines

Layer 3 theory of matrix-weighted dyadic maximal operators over the full-line dyadic lattice `MeasureTheory.DyadicInterval` ($\mathcal{D}(\mathbb{R})$):

- `MeasureTheory.matrixDyadicMaximalFull` ($M_W$ over $\mathcal{D}(\mathbb{R})$) and its finite exhaustion `MeasureTheory.matrixDyadicMaximalFullTrunc`,
- `MeasureTheory.matrixConvexBodyMaximalFull` ($M_W^c$ over $\mathcal{D}(\mathbb{R})$) and its finite exhaustion `MeasureTheory.matrixConvexBodyMaximalFullTrunc`,
- Borel measurability for arbitrary measurable matrix fields `W`,
- pointwise domination `matrixDyadicMaximal ≤ matrixDyadicMaximalFull` and `matrixConvexBodyMaximal ≤ matrixConvexBodyMaximalFull`,
- global $L^2_W(\mathbb{R}) \to L^2(\mathbb{R})$ boundedness predicates `HasMatrixDyadicMaximalBoundFull`, `IsMatrixDyadicMaximalBoundedFull`, `HasMatrixConvexBodyMaximalBoundFull`, `IsMatrixConvexBodyMaximalBoundedFull`, and unit-interval counterpart `HasMatrixDyadicMaximalBoundOn`, `IsMatrixDyadicMaximalBounded`,
- global Doob's $L^2(\mathbb{R})$ bound with squared constant `4` for the identity weight $W \equiv I_d$, together with `Fin 2` non-vacuity and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixDyadicMaximalFull`, `matrixDyadicMaximalFull_def`, `matrixDyadicMaximalFullTrunc`, `matrixDyadicMaximalFullTrunc_def`, `matrixConvexBodyMaximalFull`, `matrixConvexBodyMaximalFull_def`, `matrixConvexBodyMaximalFullTrunc`, `matrixConvexBodyMaximalFullTrunc_def`, `matrixDyadicMaximalFull_zero_fun`, `matrixConvexBodyMaximalFull_zero_fun`, `le_matrixDyadicMaximalFull`, `le_matrixConvexBodyMaximalFull`, `matrixDyadicMaximalFull_le_matrixConvexBodyMaximalFull`, `matrixDyadicMaximal_le_full`, `matrixConvexBodyMaximal_le_full`, `matrixDyadicMaximalFullTrunc_mono`, `iSup_matrixDyadicMaximalFullTrunc`, `matrixConvexBodyMaximalFullTrunc_mono`, `iSup_matrixConvexBodyMaximalFullTrunc`, `matrixConvexBodyMaximalFull_eq_iSup_convexBodyAvg`, `matrixConvexBodyMaximalFull_eq_iSup_weightedSetNorm`, `measurable_matrixDyadicMaximalFullTrunc`, `measurable_matrixDyadicMaximalFull`, `measurable_matrixConvexBodyMaximalFullTrunc`, `measurable_matrixConvexBodyMaximalFull`, `HasMatrixDyadicMaximalBoundOn`, `hasMatrixDyadicMaximalBoundOn_iff`, `IsMatrixDyadicMaximalBounded`, `isMatrixDyadicMaximalBounded_iff`, `HasMatrixDyadicMaximalBoundFull`, `hasMatrixDyadicMaximalBoundFull_iff`, `IsMatrixDyadicMaximalBoundedFull`, `isMatrixDyadicMaximalBoundedFull_iff`, `HasMatrixConvexBodyMaximalBoundFull`, `hasMatrixConvexBodyMaximalBoundFull_iff`, `IsMatrixConvexBodyMaximalBoundedFull`, `isMatrixConvexBodyMaximalBoundedFull_iff`, `HasMatrixDyadicMaximalBoundFull.on_unit`, `HasMatrixConvexBodyMaximalBoundFull.on_unit`, `IsMatrixConvexBodyMaximalBoundedFull.on_unit` …

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Goldberg 2003](https://doi.org/10.2140/pjm.2003.211.201), *Matrix A p weights via maximal functions*; [Nazarov, Petermichl, Treil & Volberg 2017](https://doi.org/10.1016/j.aim.2017.08.001), *Convex body domination and weighted estimates with matrix weights*; [Bickel, Petermichl & Wick 2016](https://doi.org/10.1016/j.jfa.2015.12.006), *Bounds for the Hilbert transform with matrix A2 weights*


### Matrix-Weighted Dyadic Maximal Operators, Linearization, and Transplant Gluing

`PaperLib.Analysis.MatrixWeight.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/Maximal.lean) · 60 public theorems · 13 definitions · 1,233 lines

Flags: 1 formalization caveat

Layer 3 theory of matrix-weighted dyadic maximal operators on $[0, 1)$, developing the simple matrix-weighted dyadic maximal function $M_W$ and the Nazarov–Petermichl–Treil–Volberg convex-body maximal operator $M_W^c$, their measurability for arbitrary measurable matrix fields, Doob's $L^2$ boundedness for the identity weight, the disjoint-set linearization lower bound, scaling and affine shell-transplant invariance, and the infinite shell-gluing principle.

**Main declarations**

- `MeasureTheory.matrixDyadicMaximal`, `MeasureTheory.matrixConvexBodyMaximal`, `MeasureTheory.matrixConvexBodyMaximalTrunc`, `MeasureTheory.matrixDyadicMaximal_le_matrixConvexBodyMaximal`, `MeasureTheory.matrixConvexBodyMaximal_eq_iSup_weightedSetNorm`, `MeasureTheory.measurable_matrixDyadicMaximal`, `MeasureTheory.measurable_matrixConvexBodyMaximal`.
- `MeasureTheory.HasMatrixConvexBodyMaximalBoundOn`, `MeasureTheory.IsMatrixConvexBodyMaximalBounded`, `MeasureTheory.hasMatrixConvexBodyMaximalBoundOn_const_one`, `MeasureTheory.matrixConvexBodyMaximalBounded_fin_two_witness`.
- `MeasureTheory.sum_le_lintegral_sq_matrixConvexBodyMaximal_finset`, `MeasureTheory.tsum_le_lintegral_sq_matrixConvexBodyMaximal`, `MeasureTheory.sum_le_lintegral_sq_matrixDyadicMaximal_finset`.
- `MeasureTheory.shellAffine`, `MeasureTheory.transplantWeight`, `MeasureTheory.transplantFun`, `MeasureTheory.shellPiecewise`, `MeasureTheory.gluedShellWeight`, `MeasureTheory.gluedShellFun`, `MeasureTheory.exists_isMatrixWeight_unbounded_of_sequence`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Nazarov, Petermichl, Treil & Volberg 2017](https://doi.org/10.1016/j.aim.2017.08.001), *Convex body domination and weighted estimates with matrix weights*; [Goldberg 2003](https://doi.org/10.2140/pjm.2003.211.201), *Matrix A p weights via maximal functions*; [Bownik 2001](https://doi.org/10.1512/iumj.2001.50.1672), *Inverse volume inequalities for matrix weights*


### Matrix Muckenhoupt $A_2$, Dyadic $A_2$, Strong Dyadic $A_2$, and Matrix Jensen Inequalities

`PaperLib.Analysis.MatrixWeight.MuckenhouptA2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/MuckenhouptA2.lean) · 50 public theorems · 15 definitions · 1,259 lines

Flags: 4 formalization caveats

Paper-independent reusable theory of matrix Muckenhoupt $A_2$ weights on $\mathbb{R}$ and $[0, 1)$, extending `PaperLib.Analysis.MatrixWeight.Basic` (`UnitDyadic`, `IsMatrixWeight`, `posDef_setAverage`) and `PaperLib.Analysis.Matrix.Loewner.Basic` (`PosDef.inv_le_inv`):

1. **LMI Equivalence & Congruence Invariance** (`Matrix.l2_opNorm_le_iff_le_smul_one`, `Matrix.l2_opNorm_sqrt_mul_sqrt_sq_le_iff`, `Matrix.l2_opNorm_sqrt_mul_sqrt_conj_eq`): equivalence between `‖CFC.sqrt v * CFC.sqrt w‖ ^ 2 ≤ Q`, `v ≤ Q • w⁻¹`, and `w ≤ Q • v⁻¹`, together with invariance under invertible Hermitian congruence `A * · * A`.
2. **Matrix Set-Integral Loewner Order & Jensen Inequality** (`Matrix.setIntegral_mono_loewner`, `Matrix.setAverage_le_mul_of_subset`, `Matrix.posDef_setAverage_inv_le`): monotonicity of PSD matrix integrals and the averaged matrix Jensen bound `⟨W⟩_s⁻¹ ≤ ⟨W⁻¹⟩_s`.
3. **Continuous, Dyadic, and Strong Dyadic Matrix $A_2$ Classes** (`MeasureTheory.matrixA2PairTerm`, `MeasureTheory.eMatrixMuckenhouptA2Char`, `MeasureTheory.matrixMuckenhouptA2Char`, `MeasureTheory.IsMatrixMuckenhouptA2`, `MeasureTheory.eDyadicMatrixMuckenhouptA2Char`, `MeasureTheory.dyadicMatrixMuckenhouptA2Char`, `MeasureTheory.IsDyadicMatrixMuckenhouptA2`, `MeasureTheory.adjacentDyadicUnion`, `MeasureTheory.eStrongDyadicMatrixPairA2Char`, `MeasureTheory.strongDyadicMatrixPairA2Char`, `MeasureTheory.eStrongDyadicMatrixMuckenhouptA2Char`, `MeasureTheory.strongDyadicMatrixMuckenhouptA2Char`, `MeasureTheory.IsStrongDyadicMatrixA2Pair`): ENNReal-backed characteristics, congruence and inverse invariances, unit lower bounds, the inequality `[W]_{A_2} ≤ 16 [W]_{A_2}^{sd}`, and concrete positive and negative `Fin 2` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`l2_opNorm_le_iff_le_smul_one`, `l2_opNorm_sqrt_mul_sqrt_sq_le_iff`, `l2_opNorm_sqrt_mul_sqrt_comm`, `l2_opNorm_sqrt_mul_sqrt_sq_le_iff_right`, `l2_opNorm_sqrt_mul_sqrt_conj_eq`, `l2_opNorm_sqrt_mul_sqrt_smul_eq`, `setIntegral_mono_loewner`, `setAverage_le_mul_of_subset`, `posDef_setAverage_inv_le`, `adjacentDyadicUnion`, `adjacentDyadicUnion_def`, `adjacentDyadicUnion_eq_Ico`, `measurableSet_adjacentDyadicUnion`, `volume_adjacentDyadicUnion`, `volume_real_adjacentDyadicUnion`, `volume_adjacentDyadicUnion_pos`, `volume_adjacentDyadicUnion_ne_top`, `dyadicInterval1D_eq_adjacentDyadicUnion`, `unitDyadic_toSet_eq_adjacentDyadicUnion`, `exists_adjacentDyadicUnion_superset_and_length_lt`, `matrixA2PairTerm`, `matrixA2PairTerm_def`, `matrixA2PairTerm_nonneg`, `matrixA2PairTerm_comm`, `matrixA2PairTerm_le_iff`, `matrixA2PairTerm_le_iff_right`, `matrixA2PairTerm_conj`, `matrixA2PairTerm_smul`, `one_le_matrixA2PairTerm_setAverage`, `eMatrixMuckenhouptA2Char`, `matrixMuckenhouptA2Char`, `IsMatrixMuckenhouptA2`, `eDyadicMatrixMuckenhouptA2Char`, `dyadicMatrixMuckenhouptA2Char`, `IsDyadicMatrixMuckenhouptA2`, `eStrongDyadicMatrixPairA2Char`, `strongDyadicMatrixPairA2Char`, `eStrongDyadicMatrixMuckenhouptA2Char`, `strongDyadicMatrixMuckenhouptA2Char`, `IsStrongDyadicMatrixA2Pair` …

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Treil & Volberg 1997](https://doi.org/10.1006/jfan.1996.2986), *Wavelets and the Angle between Past and Future*; [Goldberg 2003](https://doi.org/10.2140/pjm.2003.211.201), *Matrix A p weights via maximal functions*; [Bickel, Petermichl & Wick 2016](https://doi.org/10.1016/j.jfa.2015.12.006), *Bounds for the Hilbert transform with matrix A2 weights*; [Bownik 2001](https://doi.org/10.1512/iumj.2001.50.1672), *Inverse volume inequalities for matrix weights*


### Petermichl--Pott--Reguera Matrix-Weighted Dyadic Maximal Theorem

`PaperLib.Analysis.MatrixWeight.PetermichlPottReguera` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MatrixWeight/PetermichlPottReguera.lean) · 7 public theorems · 3 definitions · 661 lines

Proves the unconditional $L^2_W(\mathbb{R}^d) \to L^2(\mathbb{R})$ boundedness of the matrix-weighted dyadic maximal operator $M_W$ (Petermichl--Pott--Reguera, with no $A_2$ assumption on $W$) over both the full-line dyadic lattice `MeasureTheory.DyadicInterval` ($\mathcal{D}(\mathbb{R})$) and the unit-interval dyadic lattice `MeasureTheory.UnitDyadic` ($\mathcal{D}([0, 1))$), with operator norm bounded solely in terms of the dimension $d$.

**Main declarations**

- `MeasureTheory.matrixDyadicMaximalDimConstSq`: explicit `ℝ≥0` squared-norm constant `max(1, 4 e^2 d^2)`.
- `MeasureTheory.hasMatrixDyadicMaximalBoundFull_of_isMatrixWeight`: `IsMatrixWeight W → HasMatrixDyadicMaximalBoundFull W (matrixDyadicMaximalDimConstSq d)`.
- `MeasureTheory.isMatrixDyadicMaximalBoundedFull_of_isMatrixWeight`: `IsMatrixWeight W → IsMatrixDyadicMaximalBoundedFull W`.
- `MeasureTheory.hasMatrixDyadicMaximalBoundOn_of_isMatrixWeightOn`: `IsMatrixWeightOn (Set.Ico 0 1) W → HasMatrixDyadicMaximalBoundOn W (matrixDyadicMaximalDimConstSq d)`.
- `MeasureTheory.isMatrixDyadicMaximalBounded_of_isMatrixWeightOn`: `IsMatrixWeightOn (Set.Ico 0 1) W → IsMatrixDyadicMaximalBounded W`.
- `MeasureTheory.matrixDyadicMaximal_ppr_fin_two_witness`: nontrivial `Fin 2` witness and sharpness counterexamples.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Culiuc & Treil 2017](https://doi.org/10.1093/imrn/rnx222), *The Carleson Embedding Theorem with Matrix Weights*; [Goldberg 2003](https://doi.org/10.2140/pjm.2003.211.201), *Matrix A p weights via maximal functions*; [Nazarov, Petermichl, Treil & Volberg 2017](https://doi.org/10.1016/j.aim.2017.08.001), *Convex body domination and weighted estimates with matrix weights*


