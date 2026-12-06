# Bounded Deformation

Area `PaperLib.Analysis.BoundedDeformation` of DeepMind's PaperLib: 6 modules, 371 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 128 | Spaces of Functions of Bounded Deformation (`LD` and `BD`) |
| `CylindricalExtension` | 29 | Cylindrical Extension of Functions of Bounded Deformation |
| `LebesgueDecomposition` | 70 | Riesz–Radon Equivalence, Lebesgue Strain Decomposition, and Symmetric-Matrix Functionals |
| `NullProjection` | 9 | Vanishing of Distributional Derivatives on Sets with Null Orthogonal Projections |
| `Operations` | 39 | Structural Operations on Functions of Bounded Deformation |
| `StrainMeasure` | 96 | Vector-Valued Functions of Bounded Variation and Bounded Deformation |

### Spaces of Functions of Bounded Deformation (`LD` and `BD`)

`PaperLib.Analysis.BoundedDeformation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/Basic.lean) · 128 public theorems · 14 definitions · 1,468 lines

Let `E` be a finite-dimensional real inner product space, `Ω : Opens E` an open subset, and `μ : Measure E` a measure on `E`. This module develops the linear-algebraic and distributional foundations of Temam–Strang–Suquet spaces of functions of bounded deformation:

1. **Hilbert–Schmidt geometry and symmetric tensors**: the Hilbert–Schmidt inner product `TauCeti.hsInner`, Hilbert–Schmidt norm `TauCeti.hsNorm`, symmetric tensor product `TauCeti.symmTensorProd`, and deviatoric (trace-free symmetric) strain `TauCeti.traceFreeSymmPartOp`, built directly on `TauCeti.PDE.symmPartOp` and `TauCeti.PDE.hsNormSq`.
2. **Test-tensor divergence, weak symmetric gradients, and `LD(Ω)` / `LD₀(Ω)`**: the row-wise divergence `TauCeti.tensorDiv` of smooth compactly supported operator-valued test fields, the distributional symmetric gradient predicate `TauCeti.HasWeakSymmGradOn` (with almost-everywhere uniqueness and consistency with weak and classical Fréchet derivatives), the space `TauCeti.MemLD` with its graph seminorm `TauCeti.ldNorm`, and the compactly-supported closure predicate `TauCeti.MemLD0`.
3. **Total symmetric deformation and `BD(Ω)`**: the variational total symmetric deformation `TauCeti.totalDeformationOn`, the space `TauCeti.MemBD`, lower semicontinuity under strong `L¹(Ω)` convergence, and bridges from `HasWeakSymmGradOn`, `LD(Ω)`, and componentwise `BV(Ω)`.
4. **Planar non-vacuity and sharpness witnesses**: on the open unit ball in `ℝ²`, the rigid infinitesimal rotation has zero weak symmetric gradient and zero total deformation despite a nowhere-vanishing classical derivative, the identity dilation has strictly positive finite total deformation, and a nonzero constant on `ℝ²` fails `MemBD` and `MemLD`.

**Main declarations**

- `TauCeti.hsInner`, `TauCeti.hsNorm`, `TauCeti.symmTensorProd`, `TauCeti.traceFreeSymmPartOp`.
- `TauCeti.tensorDiv`, `TauCeti.HasWeakSymmGradOn`, `TauCeti.HasWeakSymmGradOn.ae_eq`, `TauCeti.HasWeakFDerivOn.hasWeakSymmGradOn`, `TauCeti.hasWeakSymmGradOn_of_contDiffOn`.
- `TauCeti.MemLD`, `TauCeti.ldNorm`, `TauCeti.MemLD0`.
- `TauCeti.totalDeformationOn`, `TauCeti.totalDeformationOn_le_liminf_of_tendsto_L1`, `TauCeti.totalDeformationOn_le_of_tendsto_L1`, `TauCeti.HasWeakSymmGradOn.totalDeformationOn_le_setLIntegral`, `TauCeti.MemLD.memBD`, `TauCeti.totalDeformationOn_le_sum_totalVariationOn`, `TauCeti.memBD_of_forall_memBV`, `TauCeti.MemBD`.
- `TauCeti.planarRotationCLM`, `TauCeti.hasWeakSymmGradOn_planarRotationCLM`, `TauCeti.totalDeformationOn_planarRotationCLM_eq_zero`, `TauCeti.memBD_id_unitBall`, `TauCeti.totalDeformationOn_id_unitBall_pos`, `TauCeti.not_memBD_const_top`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Temam-Strang-Suquet spaces LD and BD, weak symmetric gradients, and total symmetric deformation. (128 declarations; Témam & Strang 1980; Ambrosio, Coscia & Dal Maso 1997; Brenner 2003; Nitsche 1981)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Témam & Strang 1980](https://doi.org/10.1007/bf00284617), *Functions of bounded deformation*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Brenner 2003](https://doi.org/10.1090/s0025-5718-03-01579-5), *Korn's inequalities for piecewise H^1 vector fields*; [Nitsche 1981](https://doi.org/10.1051/m2an/1981150302371), *On Korn's second inequality*


### Cylindrical Extension of Functions of Bounded Deformation

`PaperLib.Analysis.BoundedDeformation.CylindricalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/CylindricalExtension.lean) · 29 public theorems · 10 definitions · 831 lines

This module develops cylindrical extensions from the open unit square `(0, 1)²` to the open unit cube `(0, 1)ⁿ` (`n ≥ 2`) for vector fields with symmetric distributional derivatives (`MeasureTheory.HasSymmDeriv`):

- `MeasureTheory.openUnitCube`: the open unit cube `(0, 1)ⁿ` as `Opens (EuclideanSpace ℝ (Fin n))`, with membership and unit-volume lemmas.
- `MeasureTheory.embedTwo`, `MeasureTheory.projTwo`, `MeasureTheory.embedMatrixTwo`: isometric embedding `ℝ² → ℝⁿ`, first-two-coordinates projection `ℝⁿ → ℝ²`, and Frobenius-norm-preserving top-left `2 × 2` block matrix embedding.
- `MeasureTheory.cylMeasure`: cylindrical product measure `μ ⊗ (ℒ^{n-2} ↾ (0, 1)^{n-2})` on `openUnitCube n`.
- `MeasureTheory.hasSymmDeriv_cylExtend`: if `u` on `(0, 1)²` has symmetric derivative `H · ℒ² + P · μ`, then `x ↦ embedTwo n hn (u (projTwo n hn x))` on `(0, 1)ⁿ` has symmetric derivative `(embedMatrixTwo ∘ H ∘ projTwo) · ℒⁿ + embedMatrixTwo P · cylMeasure n hn μ`.

**Main declarations**

- `MeasureTheory.openUnitCube`, `MeasureTheory.mem_openUnitCube_iff`, `MeasureTheory.nonempty_openUnitCube`, `MeasureTheory.volume_openUnitCube`, `MeasureTheory.closure_openUnitCube`, `MeasureTheory.isCompact_closure_openUnitCube`
- `MeasureTheory.embedTwo`, `MeasureTheory.projTwo`, `MeasureTheory.continuous_cylExtend`
- `MeasureTheory.embedMatrixTwo`, `MeasureTheory.norm_embedMatrixTwo`
- `MeasureTheory.cylMeasure`, `MeasureTheory.cylMeasure_preimage_projTwo`, `MeasureTheory.cylMeasure_volume_comap`
- `MeasureTheory.hasSymmDeriv_cylExtend`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Cylindrical measure extensions and symmetric distributional derivatives on higher-dimensional cubes. (29 declarations; Ambrosio, Coscia & Dal Maso 1997; Témam & Strang 1980; Chambolle 2004)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Témam & Strang 1980](https://doi.org/10.1007/bf00284617), *Functions of bounded deformation*; [Chambolle 2004](https://doi.org/10.1016/j.matpur.2004.11.001), *Addendum to An approximation result for special functions with bounded deformation: the N-dimensional case*


### Riesz–Radon Equivalence, Lebesgue Strain Decomposition, and Symmetric-Matrix Functionals

`PaperLib.Analysis.BoundedDeformation.LebesgueDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/LebesgueDecomposition.lean) · 70 public theorems · 24 definitions · 1,443 lines

Flags: 1 formalization caveat

Let `Ω ⊆ ℝⁿ` (`Ω : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin n))`) be an open set. This module bridges the variational test-tensor formulation (`TauCeti.MemBD`) and the matrix-valued Radon strain-measure formulation (`MeasureTheory.MemBD`), proves the canonical Lebesgue–Radon–Nikodym strain decomposition, and develops symmetric-matrix variational relaxation and Jensen optimality.

**Main declarations**

- `TauCeti.SymmMat`, `TauCeti.symmPartToSymmMat`, `TauCeti.symmMatToCLM`, `TauCeti.symmMatToMatrix`, `TauCeti.matrixSymmToSymmMat`, `TauCeti.weakSymmGrad`, `TauCeti.integral_weakSymmGrad_eq_zero_of_memLD0`.
- `TauCeti.memBD_volume_iff_memBD`.
- `MeasureTheory.volumeΩ`, `MeasureTheory.symmDerivDensity`, `MeasureTheory.symmDerivSingular`, `MeasureTheory.symmDerivSingularVar`, `MeasureTheory.integrableOn_symmDerivDensity`, `MeasureTheory.locallyIntegrableOn_symmDerivDensity`, `MeasureTheory.mutuallySingular_symmDerivSingularVar`, `MeasureTheory.symmDeriv_eq_symmDerivSingular_add_withDensityᵥ`, `MeasureTheory.hasSymmDeriv_of_memLD`, `MeasureTheory.symmDerivSingular_eq_zero_of_memLD`, `MeasureTheory.symmDerivSingularVar_eq_zero_of_memLD`, `MeasureTheory.symmDerivDensity_ae_eq_of_memLD`.
- `TauCeti.dirichletSymmClass`, `TauCeti.symmMatFunctional`, `TauCeti.relaxedSymmMatFunctional`, `TauCeti.IsBDSymmMinimizer`, `TauCeti.generalizedSymmMinima`, `TauCeti.isBDSymmMinimizer_iff_mem_generalizedSymmMinima`, `TauCeti.symmMatFunctional_linear_le_of_mem_dirichletSymmClass`, `TauCeti.linear_mem_generalizedSymmMinima`, `TauCeti.isBDSymmMinimizer_linear`.
- `TauCeti.IsPosDefSymmHessianAt`, `TauCeti.HasZeroBDExcessAt`, `TauCeti.ae_hasZeroBDExcessAt`, `TauCeti.bmoOnSeminorm`, `TauCeti.MemBMOLoc`, `TauCeti.MemW1pLoc`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Riesz-Radon strain equivalence, Lebesgue-Radon-Nikodym decomposition, and symmetric-matrix relaxation. (70 declarations; Ambrosio, Coscia & Dal Maso 1997; Témam & Strang 1980; Rindler 2011; Dal Maso 2013)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Témam & Strang 1980](https://doi.org/10.1007/bf00284617), *Functions of bounded deformation*; [Rindler 2011](https://doi.org/10.1007/s00205-011-0408-0), *Lower Semicontinuity for Integral Functionals in the Space of Functions of Bounded Deformation Via Rigidity and Young Measures*; [Dal Maso 2013](https://doi.org/10.4171/jems/410), *Generalised functions of bounded deformation*


### Vanishing of Distributional Derivatives on Sets with Null Orthogonal Projections

`PaperLib.Analysis.BoundedDeformation.NullProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/NullProjection.lean) · 9 public theorems · 0 definitions · 514 lines

This module proves that if a signed Radon measure `μ` on an open subset `Ω ⊆ ℝⁿ` represents the distributional directional derivative `∂_e f` of an integrable function `f ∈ L¹(Ω)` along a unit vector `e`, then `|μ|(E) = 0` on every measurable set `E ⊆ Ω` whose orthogonal projection onto the hyperplane `(ℝ ∙ e)ᗮ` has `(n - 1)`-dimensional Lebesgue measure zero.

**Main declarations**

- `MeasureTheory.SignedMeasure.variation_eq_zero_of_null_projection`: directional null-projection vanishing theorem for signed measures representing `∂_e f` with `f ∈ L¹(Ω)`.
- `MeasureTheory.HasDistributionalDeriv.variation_matrixEntry_eq_zero_of_null_projection`: vanishing of the `(k, j)` entry of `Du` on sets with null projection onto `(ℝ ∙ e_j)ᗮ`.
- `MeasureTheory.HasDistributionalDeriv.variation_eq_zero_of_forall_null_projection`: vanishing of the Frobenius variation `|Du|` when all coordinate projections are null.
- `MeasureTheory.MemBVVec.distributionalDeriv_variation_eq_zero_of_forall_null_projection` and `MeasureTheory.MemBVVec.symmDeriv_variation_eq_zero_of_forall_null_projection`: corresponding vanishing theorems for `distributionalDeriv Ω u` and `symmDeriv Ω u`.
- `MeasureTheory.volume_orthogonalProjection_image_eq_zero_of_coord_null`: if a set in `ℝⁿ` has its `i`-th coordinate in a Lebesgue-null set `A ⊆ ℝ`, then its orthogonal projection onto `(ℝ ∙ e_j)ᗮ` has zero volume for every `j ≠ i`.
- `MeasureTheory.HasDistributionalDeriv.variation_eq_zero_of_two_null_coords`, `MeasureTheory.MemBVVec.distributionalDeriv_variation_eq_zero_of_two_null_coords`, and `MeasureTheory.MemBVVec.symmDeriv_variation_eq_zero_of_two_null_coords`: vanishing of `|Du|` and `|Eu|` on measurable sets constrained to null sets in two distinct coordinates.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Vanishing of BV and BD strain variation on sets with Lebesgue-null orthogonal hyperplane projections. (9 declarations; Ambrosio, Coscia & Dal Maso 1997; Bellettini, Coscia & Dal Maso 1998; Chambolle 2004)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Bellettini, Coscia & Dal Maso 1998](https://doi.org/10.1007/pl00004617), *Compactness and lower semicontinuity properties in SBD(Omega)*; [Chambolle 2004](https://doi.org/10.1016/j.matpur.2004.02.004), *An approximation result for special functions with bounded deformation*


### Structural Operations on Functions of Bounded Deformation

`PaperLib.Analysis.BoundedDeformation.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/Operations.lean) · 39 public theorems · 8 definitions · 916 lines

Flags: 1 formalization caveat

This module develops cutoff and affine operations on symmetric distributional derivatives (`MeasureTheory.HasSymmDeriv`) and functions of bounded deformation (`MeasureTheory.MemBD`):

1. **Symmetric tensor product (`MeasureTheory.symmTensor`)**: `(a ⊙ b)_{jk} = (a_j b_k + a_k b_j)/2` with Frobenius norm bound `‖a ⊙ b‖ ≤ ‖a‖ * ‖b‖`.
2. **Smooth cutoff product rule and extension by zero**: scalar multiplication of matrix-valued vector measures (`MeasureTheory.VectorMeasure.mulScalar`), `MeasureTheory.HasSymmDeriv.smul_testFunction`, `MeasureTheory.HasSymmDeriv.extendByZero`, and `MeasureTheory.HasSymmDeriv.smul_testFunction_extend`.
3. **Affine change of variables**: `MeasureTheory.affineHomeo` (`z ↦ x₀ + r • z`, `r > 0`), `MeasureTheory.HasSymmDeriv.comp_affine`, and `MeasureTheory.variation_smul_map_affine`.

**Main declarations**

- `MeasureTheory.symmTensor`, `MeasureTheory.norm_symmTensor_le`
- `MeasureTheory.VectorMeasure.matrixEntryCLM`, `MeasureTheory.VectorMeasure.singleMatrixCLM`, `MeasureTheory.VectorMeasure.mulScalar`, `MeasureTheory.VectorMeasure.withDensityᵥ_mulScalar`, `MeasureTheory.VectorMeasure.variation_mulScalar_eq_of_eq_one`
- `MeasureTheory.lineDeriv_testFunction_comp_eq`, `MeasureTheory.integrable_testFunction_signed`, `MeasureTheory.integrableOn_coord_mul_lineDeriv`
- `MeasureTheory.HasSymmDeriv.smul_testFunction`, `MeasureTheory.HasSymmDeriv.extendByZero`, `MeasureTheory.HasSymmDeriv.smul_testFunction_extend`
- `MeasureTheory.affineHomeo`, `MeasureTheory.HasSymmDeriv.comp_affine`, `MeasureTheory.variation_smul_map_affine`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Symmetric tensor products, cutoff product rules, zero extension, and affine invariance in BD. (39 declarations; Témam & Strang 1980; Ambrosio, Coscia & Dal Maso 1997; Chambolle 2004)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Témam & Strang 1980](https://doi.org/10.1007/bf00284617), *Functions of bounded deformation*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Chambolle 2004](https://doi.org/10.1016/j.matpur.2004.02.004), *An approximation result for special functions with bounded deformation*


### Vector-Valued Functions of Bounded Variation and Bounded Deformation

`PaperLib.Analysis.BoundedDeformation.StrainMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoundedDeformation/StrainMeasure.lean) · 96 public theorems · 14 definitions · 1,217 lines

Flags: 2 formalization caveats

Let `Ω ⊆ ℝⁿ` be an open subset (`Ω : TopologicalSpace.Opens (EuclideanSpace ℝ (Fin n))`). This module develops the foundational theory of matrix-valued Radon measures with respect to the Frobenius norm (`Matrix.Norms.Frobenius`), vector-valued functions of bounded variation `BV(Ω; ℝᴺ)`, and functions of bounded deformation `BD(Ω)`.

**Main declarations**

- `Matrix.frobeniusENormedAddCommMonoid`: scoped `ENormedAddCommMonoid` instance in `Matrix.Norms.Frobenius` aligned with the product topology on `Matrix m n E`, enabling `VectorMeasure.variation` on matrix-valued vector measures.
- `MeasureTheory.VectorMeasure.matrixEntry`, `MeasureTheory.VectorMeasure.matrixTranspose`, `MeasureTheory.VectorMeasure.matrixSymmPart`: coordinate signed measures, transposition, and symmetric part of a matrix-valued vector measure, with Frobenius variation bounds `MeasureTheory.VectorMeasure.variation_matrixTranspose`, `MeasureTheory.VectorMeasure.variation_matrixSymmPart_le`, and `MeasureTheory.VectorMeasure.isFiniteMeasure_variation_matrix`.
- `MeasureTheory.VectorMeasure.variation_withDensityᵥ_const`, `MeasureTheory.VectorMeasure.variation_withDensityᵥ_le`, `MeasureTheory.VectorMeasure.matrixEntry_withDensityᵥ`, `MeasureTheory.VectorMeasure.withDensityᵥ_restrict`, `MeasureTheory.VectorMeasure.restrict_withDensityᵥ`: variation, entry extraction, and restriction identities for vector measures with densities.
- `MeasureTheory.VectorMeasure.eq_zero_of_forall_testFunction_integral_eq_zero`, `MeasureTheory.VectorMeasure.ext_of_forall_testFunction_integral_eq`: uniqueness of signed Borel measures on an open subset of `ℝⁿ` tested against smooth compactly supported test functions `𝓓(Ω, ℝ)`.
- `MeasureTheory.HasDistributionalDeriv`, `MeasureTheory.hasDistributionalDeriv_iff_testFunction`, `MeasureTheory.MemBVVec`, `MeasureTheory.distributionalDeriv`: vector-valued `BV(Ω; ℝᴺ)` with uniqueness and vector-space closure.
- `MeasureTheory.HasSymmDeriv`, `MeasureTheory.hasSymmDeriv_iff_testFunction`, `MeasureTheory.MemBD`, `MeasureTheory.symmDeriv`, `MeasureTheory.bdNorm`: functions of bounded deformation `BD(Ω)`, seminorm properties, inclusion `BV(Ω; ℝⁿ) ⊆ BD(Ω)` (`MeasureTheory.HasDistributionalDeriv.hasSymmDeriv`, `MeasureTheory.MemBVVec.memBD`, `MeasureTheory.symmDeriv_variation_le_distributionalDeriv_variation`), and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and analytical estimates for Matrix-valued Radon measures, Frobenius variation bounds, and distributional symmetric strain derivatives. (96 declarations; Témam & Strang 1980; Ambrosio, Coscia & Dal Maso 1997; Dal Maso 2013; Rindler 2011)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Fuchs & Seregin 2000](https://doi.org/10.1007/bfb0103751), *Variational Methods for Problems from Plasticity Theory and for Generalized Newtonian Fluids*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Témam & Strang 1980](https://doi.org/10.1007/bf00284617), *Functions of bounded deformation*; [Ambrosio, Coscia & Dal Maso 1997](https://doi.org/10.1007/s002050050051), *Fine Properties of Functions with Bounded Deformation*; [Dal Maso 2013](https://doi.org/10.4171/jems/410), *Generalised functions of bounded deformation*; [Rindler 2011](https://doi.org/10.1007/s00205-011-0408-0), *Lower Semicontinuity for Integral Functionals in the Space of Functions of Bounded Deformation Via Rigidity and Young Measures*


