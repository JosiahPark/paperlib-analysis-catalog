# Operator Algebras — StereotypeVonNeumann – WoronowiczPeterWeyl

Area `PaperLib.Analysis.OperatorAlgebras` of DeepMind's PaperLib: 93 modules, 3,980 public theorems, 1,203 definitions. This file is part 2 of 2 (5 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StereotypeVonNeumann` | 22 | Bi-Compact Seminorms and Strong-Star Locally Convex Operator Spaces on Hilbert Spaces |
| `UniformTopology` | 6 | Schmüdgen's Characterization of the Uniform Topology on $O^*$-Algebras |
| `WoronowiczAlgebra` | 54 | Unital Spatial Tensor Slices, Woronowicz Algebras, and Dense Coordinate Hopf `*`-Algebras |
| `WoronowiczHaar` | 53 | Woronowicz Corepresentations, Contraction Ergodicity, and Haar Integration |
| `WoronowiczPeterWeyl` | 57 | Woronowicz Peter–Weyl Representation Theory and Kac–Schur Orthogonality |

### Bi-Compact Seminorms and Strong-Star Locally Convex Operator Spaces on Hilbert Spaces

`PaperLib.Analysis.OperatorAlgebras.StereotypeVonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAlgebras/StereotypeVonNeumann.lean) · 22 public theorems · 7 definitions · 396 lines

Flags: 1 formalization caveat

For a complex Hilbert space `H` and every compact subset `K : TopologicalSpace.Compacts H`, the **bi-compact operator seminorm** `‖φ‖_K = max (sup_{x ∈ K} ‖φ x‖) (sup_{x ∈ K} ‖φ† x‖)` measures uniform convergence of both `φ` and its Hilbert-space adjoint `φ†` on `K`. Varying `K` over all compact subsets of `H` equips `H →L[ℂ] H` with a Hausdorff locally convex `⋆`-compatible topology (`OperatorTheory.BiCompactOperatorSpace H`).

**Main declarations**

- `OperatorTheory.compactOrbitSup`, `OperatorTheory.compactOrbitSeminorm`, `OperatorTheory.adjointCompactOrbitSeminorm`, `OperatorTheory.biCompactSeminorm`: compact-orbit supremum and the bi-compact seminorm `‖φ‖_K` on `H →L[ℂ] H`.
- `OperatorTheory.biCompactSeminorm_adjoint`, `OperatorTheory.biCompactSeminorm_singleton`, `OperatorTheory.forall_biCompactSeminorm_eq_zero_iff`, `OperatorTheory.biCompactSeminorm_le_opNorm_mul`: adjoint symmetry, singleton evaluation, point separation, and operator-norm bound `‖φ‖_K ≤ ‖φ‖ * R`.
- `OperatorTheory.BiCompactOperatorSpace`, `OperatorTheory.BiCompactOperatorSpace.withSeminorms`, `OperatorTheory.BiCompactOperatorSpace.instLocallyConvexSpace`, `OperatorTheory.BiCompactOperatorSpace.instT2Space`, `OperatorTheory.BiCompactOperatorSpace.instContinuousStar`: the space `W(H)` of bounded operators under the bi-compact seminorm family, proved locally convex, Hausdorff, and `⋆`-continuous.

**Literature-linked results**

- *theorem, close match* — Proves separating locally convex *-algebra seminorm properties and the explicit seminorm family characterization on BiCompactOperatorSpace. (19 declarations; Akbarov 2003; Conway 1999)

**Sources**: [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Akbarov 2003](https://doi.org/10.1023/a:1020929201133), *Pontryagin Duality in the Theory of Topological Vector Spaces and in Topological Algebra*; [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Conway 1999](https://doi.org/10.1090/gsm/021), *A Course in Operator Theory*


### Schmüdgen's Characterization of the Uniform Topology on $O^*$-Algebras

`PaperLib.Analysis.OperatorAlgebras.UniformTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAlgebras/UniformTopology.lean) · 6 public theorems · 9 definitions · 976 lines

This module proves Schmüdgen's theorem characterizing when the uniform topology $\tau_\mathcal{D}$ on a countably $*$-generated $O^*$-algebra $\mathcal{A}$ coincides with the finest locally convex vector space topology $\tau_{st}$ (Schmüdgen, *Acta Math. Acad. Sci. Hungar.* **35** (1980), 139–150, Theorem 1; *Unbounded Operator Algebras and Representation Theory*, 1990, Theorem 4.5.4):

**Main declarations**

- `OperatorAlgebra.OStarAlgebra.uniformQuadSeminorm_mono`: monotonicity of `uniformQuadSeminorm` with respect to inclusion of $t_{\mathcal{A}}$-bounded sets.
- `OperatorAlgebra.OStarAlgebra.finite_boundedFormSubspace_of_uniformTopology_eq_finest`: the forward implication $\tau_{\mathcal{D}} = \tau_{st} \implies \forall a,\, \dim \mathcal{M}_a < \infty$ (without requiring countable $*$-generation).
- `OperatorAlgebra.OStarAlgebra.uniformTopology_eq_finest_of_finite_boundedFormSubspace`: the converse implication for countably $*$-generated $O^*$-algebras.
- `OperatorAlgebra.OStarAlgebra.uniformTopology_eq_finestLocallyConvexTopology_iff`: Schmüdgen's 1980 characterization theorem.
- `OperatorAlgebra.OStarAlgebra.fullComplex_uniformTopology_eq_finest` and `OperatorAlgebra.OStarAlgebra.exists_countablyStarGenerated_uniformTopology_ne_finest`: non-vacuity witness on $\mathbb{C}$ and sharpness witness on $\ell^2(\mathbb{N})$ generated by rank-one diagonal projections.

**Literature-linked results**

- *theorem, exact match* — Proves Schmüdgen's theorem equating the uniform topology on countably *-generated O*-algebras with the finest locally convex topology iff bounded-form spaces are finite-dimensional. (6 declarations; Schmüdgen 1975; Lassner 1972)

**Sources**: [Schmüdgen 1990](https://doi.org/10.1007/978-3-0348-7469-4), *Unbounded Operator Algebras and Representation Theory*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Schmüdgen 1975](https://doi.org/10.1016/0034-4877(75)90028-2), *The order structure of topological *-algebras of unbounded operators I*; [Lassner 1972](https://doi.org/10.1016/0034-4877(72)90012-2), *Topological algebras of operators*


### Unital Spatial Tensor Slices, Woronowicz Algebras, and Dense Coordinate Hopf `*`-Algebras

`PaperLib.Analysis.OperatorAlgebras.WoronowiczAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAlgebras/WoronowiczAlgebra.lean) · 54 public theorems · 27 definitions · 1,478 lines

This module equips the minimal (spatial) C*-tensor product `SpatialTensorProduct A B` of unital complex C*-algebras with its canonical unital C*-algebra structure, norm-contractive left and right Fubini slice maps, point-separating product functionals, injectivity of the algebraic tensor map, and the classical compact product isomorphism `C(X, ℂ) ⊗_min C(Y, ℂ) ≃⋆ₐ[ℂ] C(X × Y, ℂ)`. Building on this analytic tensor calculus, it develops Woronowicz's compact matrix quantum group axioms (`WoronowiczAlgebra N`), proves automatic biunitarity, involutivity of the C*-antipode, and the dense coordinate Kac-type Hopf `*`-algebra theorem (`HopfAlgebra ℂ W.coordAlgebra`, `TauCeti.StarCoalgebra ℂ W.coordAlgebra`, and `HopfAlgebra.IsKacAntipode ℂ W.coordAlgebra`).

**Main declarations**

- `CStarAlgebra.SpatialTensorProduct.instCStarAlgebra`, `CStarAlgebra.SpatialTensorProduct.includeLeft`, `CStarAlgebra.SpatialTensorProduct.includeRight`, `CStarAlgebra.SpatialTensorProduct.algHom`, `CStarAlgebra.SpatialTensorProduct.swapEquiv`: unital C*-algebra structure, factor inclusions, algebraic tensor `*`-homomorphism, and flip isomorphism on `SpatialTensorProduct A B`.
- `CStarAlgebra.SpatialTensorProduct.sliceRight`, `CStarAlgebra.SpatialTensorProduct.sliceLeft`, `CStarAlgebra.SpatialTensorProduct.eq_of_forall_slice`, `CStarAlgebra.SpatialTensorProduct.algHom_injective`, `CStarAlgebra.SpatialTensorProduct.continuousMapProdEquiv`: contractive Fubini slice maps, point separation by product functionals, algebraic tensor injectivity, and classical compact product isomorphism.
- `CStarAlgebra.IsBiunitaryMatrix`, `CStarAlgebra.WoronowiczAlgebra`, `CStarAlgebra.WoronowiczAlgebra.coordAlgebra`, `CStarAlgebra.WoronowiczAlgebra.instHopfAlgebraCoordAlgebra`, `CStarAlgebra.WoronowiczAlgebra.instStarCoalgebraCoordAlgebra`, `CStarAlgebra.WoronowiczAlgebra.isKacAntipode_coordAlgebra`: Woronowicz compact matrix quantum group C*-algebras and their dense coordinate Kac-type Hopf `*`-algebras.

**Literature-linked results**

- *theorem, exact match* — Proves slice-map extensionality, coordinate Hopf *-algebra denseness, antipode involution, and Kac-type algebraic properties. (12 declarations; Woronowicz 1987; Woronowicz 1988; Woronowicz 1987)

**Sources**: [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Woronowicz 1987](https://doi.org/10.2977/prims/1195176848), *Twisted SU(2) Group. An Example of a Non-Commutative Differential Calculus*


### Woronowicz Corepresentations, Contraction Ergodicity, and Haar Integration

`PaperLib.Analysis.OperatorAlgebras.WoronowiczHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAlgebras/WoronowiczHaar.lean) · 53 public theorems · 20 definitions · 1,414 lines

This module develops finite-dimensional unitary corepresentations of Woronowicz compact matrix quantum group C*-algebras, proves existence of faithful states on separable unital C*-algebras and the finite-dimensional Hilbert-space contraction Mean Ergodic Theorem, and constructs Woronowicz's unique two-sided invariant Haar state `W.haarState : StrongDual ℂ W.A` via Cesàro convolution limits, establishing fixed-point orthogonal projection formulas, faithfulness on the dense coordinate Hopf `*`-algebra `W.coordAlgebra`, and global Kac traciality on `W.A`.

**Main declarations**

- `CStarAlgebra.IsCStarState`, `CStarAlgebra.IsFaithfulCStarState`, `CStarAlgebra.exists_faithful_cstarState`: C*-states on `StrongDual ℂ A` and faithful state existence on separable nontrivial unital C*-algebras.
- `CStarAlgebra.tendsto_cesaro_contraction_starProjection`: finite-dimensional contraction Mean Ergodic Theorem converging to `Submodule.starProjection (ker (T - id))`.
- `CStarAlgebra.WoronowiczAlgebra.IsCorepresentation`, `CStarAlgebra.WoronowiczAlgebra.conjCorep`, `CStarAlgebra.WoronowiczAlgebra.sumCorep`, `CStarAlgebra.WoronowiczAlgebra.tensorCorep`, `CStarAlgebra.WoronowiczAlgebra.coloredProd`, `CStarAlgebra.WoronowiczAlgebra.coloredTensorCorep`, `CStarAlgebra.WoronowiczAlgebra.span_coloredProd_eq_coordAlgebra`: Woronowicz corepresentations, operations, colored Peter–Weyl tensor powers `u^{⊗ c}`, and coordinate spanning.
- `CStarAlgebra.WoronowiczAlgebra.conv`, `CStarAlgebra.WoronowiczAlgebra.convPow`, `CStarAlgebra.WoronowiczAlgebra.cesaroConv`, `CStarAlgebra.WoronowiczAlgebra.haarState`, `CStarAlgebra.WoronowiczAlgebra.tendsto_cesaroConv_haarState`, `CStarAlgebra.WoronowiczAlgebra.sliceRight_haarState_comul`, `CStarAlgebra.WoronowiczAlgebra.sliceLeft_haarState_comul`, `CStarAlgebra.WoronowiczAlgebra.haarState_unique_of_sliceRight`, `CStarAlgebra.WoronowiczAlgebra.haarState_unique_of_sliceLeft`, `CStarAlgebra.WoronowiczAlgebra.haarState_corep_eq_inner_starProjection`, `CStarAlgebra.WoronowiczAlgebra.coordHaarState`, `CStarAlgebra.WoronowiczAlgebra.isHaarState_coordHaarState`, `CStarAlgebra.WoronowiczAlgebra.haarState_star_mul_self_eq_zero_iff`, `CStarAlgebra.WoronowiczAlgebra.haarState_mul_comm`: Woronowicz Haar integration theorem, uniqueness, fixed-space projection identity, strict positivity on `W.coordAlgebra`, and global traciality.

**Literature-linked results**

- *theorem, exact match* — Proves existence, bi-invariance, uniqueness, and coordinate positivity properties of the Haar state on Woronowicz algebras. (20 declarations; Woronowicz 1987; Dijkhuizen & Koornwinder 1994)

**Sources**: [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*


### Woronowicz Peter–Weyl Representation Theory and Kac–Schur Orthogonality

`PaperLib.Analysis.OperatorAlgebras.WoronowiczPeterWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAlgebras/WoronowiczPeterWeyl.lean) · 57 public theorems · 16 definitions · 1,438 lines

This module establishes Woronowicz's Peter–Weyl representation theory for compact matrix quantum group C*-algebras `(A, u)`:

1. **Adjoint slice symmetry, Schur's lemma, and complete reducibility (Peter–Weyl Part 1)**: proves `(corepSliceOp φ v)† = corepSliceOp (antipodeConjDual φ) v`, deduces orthogonal-complement stability of corepresentation-invariant subspaces, establishes Schur's lemma over `ℂ`, and proves that every finite-dimensional unitary corepresentation is unitarily conjugate over `ℂ` to a block direct sum of irreducible unitary corepresentations (`exists_unitary_blockDiag_irreducible`).
2. **Kac–Schur orthogonality and Peter–Weyl Parts 2–4**: constructs the Haar intertwiners `M^{(p,q)}_{a,r} = ∫_G v_{ap} w_{rq}^*`, proves Kac–Schur matrix-coefficient orthogonality `∫_G v_{ij} v_{kl}^* = δ_{ik} δ_{jl} / dim(v)` and `dim_ℂ 𝒞(v) = dim(v)^2`, embeds every irreducible corepresentation into a colored tensor power `u^{⊗ c}` (`exists_coloredTensor_embedding_of_irreducible`), deduces automatic algebraic regularity `v_{ij} ∈ W.coordAlgebra` (`corep_mem_coordAlgebra`), establishes the decomposition of `W.coordAlgebra` into irreducible coefficient spaces, and proves character orthonormality.

**Main declarations**

- `CStarAlgebra.WoronowiczAlgebra.IsCorepInvariant`, `CStarAlgebra.WoronowiczAlgebra.IsIrreducibleCorep`, `CStarAlgebra.WoronowiczAlgebra.Intertwines`, `CStarAlgebra.WoronowiczAlgebra.AreEquivalentCoreps`, `CStarAlgebra.WoronowiczAlgebra.intertwines_eq_zero_or_bijective`, `CStarAlgebra.WoronowiczAlgebra.intertwines_self_eq_smul_id`, `CStarAlgebra.WoronowiczAlgebra.exists_unitary_blockDiag_irreducible`: Schur's lemma and complete reducibility of finite-dimensional corepresentations.
- `CStarAlgebra.WoronowiczAlgebra.haarState_irreducible_mul_star_of_not_equiv`, `CStarAlgebra.WoronowiczAlgebra.haarState_irreducible_mul_star_self`, `CStarAlgebra.WoronowiczAlgebra.finrank_coeffSubmodule_eq_sq`, `CStarAlgebra.WoronowiczAlgebra.exists_coloredTensor_embedding_of_irreducible`, `CStarAlgebra.WoronowiczAlgebra.corep_mem_coordAlgebra`, `CStarAlgebra.WoronowiczAlgebra.span_irreducible_coeffSubmodule_eq_coordAlgebra`, `CStarAlgebra.WoronowiczAlgebra.haarState_corepChar_mul_star_self`, `CStarAlgebra.WoronowiczAlgebra.haarState_corepChar_mul_star_of_not_equiv`: Kac–Schur orthogonality and Peter–Weyl Parts 2–4.

**Literature-linked results**

- *theorem, exact match* — Proves Schur's lemma, block-diagonal reduction into irreducibles, Kac Schur orthogonality relations, and coordinate algebra decomposition. (21 declarations; Woronowicz 1987; Woronowicz 1988; Dijkhuizen & Koornwinder 1994)

**Sources**: [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*


