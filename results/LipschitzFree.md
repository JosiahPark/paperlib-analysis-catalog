# Lipschitz Free

Area `PaperLib.Analysis.LipschitzFree` of DeepMind's PaperLib: 11 modules, 346 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 32 | Lipschitz-Free Spaces and Universal Linearization |
| `CompactMap` | 31 | Nonlinear Lipschitz Compact Mappings and Linearization |
| `Duality` | 30 | Molecules, Basepoint Invariance, and Separable Obstructions for Lipschitz-Free Spaces |
| `GroupAction` | 44 | Isometric Group Actions on Lipschitz-Free and Pointed Lipschitz Spaces |
| `Length` | 3 | Length Metric Spaces Imply the Daugavet Property in Lipschitz-Free Spaces |
| `LipZero` | 37 | Pointed Vector-Valued Lipschitz Spaces |
| `Plichko` | 16 | Norming Criteria and Kubiś's Canonical Projectional Skeleton |
| `Pointed` | 62 | Pointed Lipschitz Spaces and Lipschitz-Free Space Operations |
| `PropertyZ` | 11 | Metric Property `(Z)` and Length-Space Characterizations via `LD2P` |
| `RetractionalSkeleton` | 10 | Skeleton Lifting, Descent, and the Hájek--Quilis Theorem |
| `Skeleton` | 70 | Norming Subspaces, Plichko Spaces, Projectional Skeletons, and Retractional Skeletons |

### Lipschitz-Free Spaces and Universal Linearization

`PaperLib.Analysis.LipschitzFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Basic.lean) · 32 public theorems · 12 definitions · 487 lines

This module defines the real Banach space `LipschitzFree M o` ($\mathcal{F}(M)$) associated with a pointed pseudometric space $(M, o)$, realized as the norm closure of the linear span of the Dirac evaluation functionals inside the strong dual `StrongDual ℝ (LipZeroMap M o ℝ)`.

**Main declarations**

- `LipschitzFree.diracInDual`, `LipschitzFree.diracSpan`, `LipschitzFree`: Dirac evaluation in `StrongDual ℝ (LipZeroMap M o ℝ)`, its linear span, and its norm closure $\mathcal{F}(M)$.
- `LipschitzFree.dirac`, `LipschitzFree.dirac_basepoint`, `LipschitzFree.norm_dirac`, `LipschitzFree.dist_dirac`, `LipschitzFree.isometry_dirac`, `LipschitzFree.dirac_injective`: the isometric Dirac map $\delta : M \to \mathcal{F}(M)$.
- `LipschitzFree.denseRange_finsuppDirac`, `LipschitzFree.ext_dirac`: density of finite linear combinations of Dirac masses and extensionality of continuous linear operators on `LipschitzFree M o`.
- `LipschitzFree.lift`, `LipschitzFree.lift_dirac`, `LipschitzFree.norm_lift`, `LipschitzFree.liftEquiv`: universal linearization `T_f : LipschitzFree M o →L[ℝ] X` and the surjective linear isometry `LipZeroMap M o X ≃ₗᵢ[ℝ] (LipschitzFree M o →L[ℝ] X)`.
- `LipschitzFree.dualEquiv`: canonical isometric duality `StrongDual ℝ (LipschitzFree M o) ≃ₗᵢ[ℝ] LipZeroMap M o ℝ`.
- `LipschitzFree.map`, `LipschitzFree.mapSubtype`: functoriality of `LipschitzFree` and isometric embedding $\mathcal{F}(N) \hookrightarrow \mathcal{F}(M)$ for subsets $N \subseteq M$ containing the basepoint.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Arens & Eells 1956](https://doi.org/10.2140/pjm.1956.6.397), *On embedding uniform and topological spaces*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*; [Kaufmann 2015](https://doi.org/10.4064/sm226-3-2), *Products of Lipschitz-free spaces and applications*


### Nonlinear Lipschitz Compact Mappings and Linearization

`PaperLib.Analysis.LipschitzFree.CompactMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/CompactMap.lean) · 31 public theorems · 5 definitions · 528 lines

This module develops nonlinear *Lipschitz compact* mappings $f : M \to X$ from a pseudometric space $M$ into a real normed space $X$, defined following Jiménez-Vargas, Sepulcre, and Villegas-Vallecillos (2014) by relative compactness of the difference-quotient set \[ \mathcal{Q}(f) = \left\{\frac{f(x) - f(y)}{d(x, y)} : x, y \in M,\; d(x, y) \neq 0\right\}. \]

**Main declarations**

- `Metric.differenceQuotients`, `Metric.IsLipschitzCompact`, `Metric.isLipschitzCompact_iff_totallyBounded`: difference quotients and the Lipschitz compact predicate on maps into normed spaces.
- `LipschitzFree.molecules`, `LipschitzFree.closedBall_unit_eq_closure_convexHull_molecules`: elementary molecules in `LipschitzFree M o` and the Hahn--Banach identification of the closed unit ball as $\overline{\mathrm{conv}}(\mathcal{M}(M))$.
- `LipschitzFree.isLipschitzCompact_iff_isCompactOperator_lift`: Jiménez-Vargas--Sepulcre-- Villegas-Vallecillos linearization equivalence for `f : LipZeroMap M o X`.
- `Metric.IsLipschitzCompact.add_const`, `Metric.isLipschitzCompact_add_const_iff`, `Metric.isLipschitzCompact_sub_const_iff`, `Metric.IsLipschitzCompact.add`, `Metric.IsLipschitzCompact.smul`, `Metric.IsLipschitzCompact.restrict`, `Metric.IsLipschitzCompact.comp_continuousLinearMap`: algebraic, translation, restriction, and post-composition closure properties.
- `Metric.isLipschitzCompact_of_finite`, `Metric.IsLipschitz.isLipschitzCompact_of_finiteDimensional`: automatic Lipschitz compactness from finite domains or into finite-dimensional targets.
- `LipschitzFree.DiscreteNat`, `LipschitzFree.unitBasisMap`, `LipschitzFree.not_isLipschitzCompact_unitBasisMap`: concrete `1`-Lipschitz basepoint-preserving map from a discrete countable metric space into `ℓ^∞(ℕ, ℝ)` that is not Lipschitz compact.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Jiménez-Vargas, Sepulcre & Villegas-Vallecillos 2014](https://doi.org/10.1016/j.jmaa.2014.02.012), *Lipschitz compact operators*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*


### Molecules, Basepoint Invariance, and Separable Obstructions for Lipschitz-Free Spaces

`PaperLib.Analysis.LipschitzFree.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Duality.lean) · 30 public theorems · 4 definitions · 751 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Analysis.LipschitzFree` with elementary molecules `LipschitzFree.molecule`, canonical basepoint-change linear isometric equivalences, the finite molecular convex-hull theorem on finite Dirac spans, and the separable obstruction showing that Lipschitz-free spaces over nontrivial separable metric spaces fail both `HasADLD2P` and the perfect Daugavet property.

**Main declarations**

- `LipZeroMap.le_norm_of_mul_dist_le`, `LipZeroMap.norm_distSubSMul_one_eq_one`, `LipZeroMap.nontrivial_iff`, `LipZeroMap.shiftEquiv`: pointed Lipschitz lower bounds, distance-functional unit norm, nontriviality characterization, and basepoint-shift isometry.
- `LipschitzFree.molecule`, `LipschitzFree.molecule_def`, `LipschitzFree.coe_molecule_apply`, `LipschitzFree.dualEquiv_symm_molecule`, `LipschitzFree.molecule_self`, `LipschitzFree.molecule_symm`, `LipschitzFree.norm_molecule_le_one`, `LipschitzFree.norm_molecule_eq_one`, `LipschitzFree.sub_dirac_eq_dist_smul_molecule`, `LipschitzFree.dense_span_range_dirac`, `LipschitzFree.nontrivial_lipschitzFree_iff`: elementary molecules and Dirac-span density in `LipschitzFree M o`.
- `LipschitzFree.basepointEquiv`, `LipschitzFree.basepointEquiv_apply`, `LipschitzFree.basepointEquiv_symm_eq`, `LipschitzFree.basepointEquiv_dirac`, `LipschitzFree.basepointEquiv_molecule`: basepoint-change linear isometric equivalences.
- `LipschitzFree.mem_convexHull_molecules_of_mem_span_norm_le_one`: unit-ball elements in the linear span of Dirac functionals lie in the convex hull of elementary molecules.
- `LipschitzFree.exists_unique_norming_of_separableSpace`, `NormedSpace.not_hasADLD2P_lipschitzFree_of_separableSpace`, `NormedSpace.not_hasPerfectDaugavetProperty_lipschitzFree_of_separableSpace`, `NormedSpace.not_hasADLD2P_lipschitzFree_real`, `NormedSpace.not_hasPerfectDaugavetProperty_lipschitzFree_real`, `NormedSpace.hasPerfectDaugavetProperty_lipschitzFree_punit`: separable obstruction to attaining diametral local diameter-two and perfect Daugavet properties, concrete witness on `ℝ`, and subsingleton base case on `PUnit`.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*; [Ivakhno, Kadets & Werner 2007](https://doi.org/10.7146/math.scand.a-15044), *The Daugavet property for spaces of Lipschitz functions*; [Guerrero, López-Pérez & Rueda Zoca 2018](https://doi.org/10.1017/s0308210517000373), *Octahedrality in Lipschitz-free Banach spaces*


### Isometric Group Actions on Lipschitz-Free and Pointed Lipschitz Spaces

`PaperLib.Analysis.LipschitzFree.GroupAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/GroupAction.lean) · 44 public theorems · 7 definitions · 770 lines

This module develops isometric group actions and contragredient dual representations for pointed Lipschitz spaces `LipZeroMap M o X` ($\mathrm{Lip}_0(M, X)$) and Lipschitz-free spaces `LipschitzFree M o` ($\mathcal{F}(M)$).

**Main declarations**

- `StrongDual.contragredientAct`, `StrongDual.IsContragredientInvariant`, `StrongDual.IsContragredientAlmostInvariant`, `StrongDual.IsContragredientAlmostInvariant.nonneg`, `StrongDual.isContragredientAlmostInvariant_zero_iff`, `StrongDual.isContragredientAlmostInvariant_two_mul_norm`: contragredient linear isometric dual action, invariance, and `δ`-almost-invariance on `StrongDual ℝ E`.
- `LipschitzFree.linearIndependent_dirac_ne`: linear independence over `ℝ` of `fun x : {x : M // x ≠ o} ↦ LipschitzFree.dirac o x.1` on any separated metric space `M`.
- `LipschitzFree.isomAct`, `LipschitzFree.eq_isomAct_of_forall_dirac`, `LipschitzFree.instDistribMulAction`, `LipschitzFree.instSMulCommClass`, `LipschitzFree.instIsIsometricSMul`, `LipschitzFree.smul_dirac`: unique action of `G` by surjective linear isometries on `LipschitzFree M o` satisfying `g • dirac o x = dirac o (g • x) - dirac o (g • o)`.
- `LipZeroMap.isomAct`, `LipZeroMap.instDistribMulAction`, `LipZeroMap.instSMulCommClass`, `LipZeroMap.instIsIsometricSMul`, `LipZeroMap.isomSMul_apply`: pointed cocycle action of `G` by surjective linear isometries on `LipZeroMap M o X`.
- `LipschitzFree.dualEquiv_contragredientAct`, `LipschitzFree.dualEquiv_symm_smul`, `LipschitzFree.isContragredientInvariant_dualEquiv_symm_iff`, `LipschitzFree.isContragredientAlmostInvariant_dualEquiv_symm_iff`: `G`-equivariance of `LipschitzFree.dualEquiv` and transfer of invariance and `δ`-almost-invariance.
- `LipZeroMap.absReal`, `LipZeroMap.norm_absReal`, `LipZeroMap.zpowers_addRight_smul_idReal`, `LipZeroMap.addRight_one_smul_absReal_ne`, `LipZeroMap.norm_addRight_one_smul_absReal_sub`, `LipschitzFree.isContragredientInvariant_dualEquiv_symm_idReal`, `LipschitzFree.not_isContragredientInvariant_dualEquiv_symm_absReal`, `LipschitzFree.isContragredientAlmostInvariant_dualEquiv_symm_absReal`: concrete integer translation witnesses on `(ℝ, 0)`.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*; [Kaufmann 2015](https://doi.org/10.4064/sm226-3-2), *Products of Lipschitz-free spaces and applications*; [Lancien & Pernecká 2013](https://doi.org/10.1016/j.jfa.2013.02.012), *Approximation properties and Schauder decompositions in Lipschitz-free spaces*


### Length Metric Spaces Imply the Daugavet Property in Lipschitz-Free Spaces

`PaperLib.Analysis.LipschitzFree.Length` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Length.lean) · 3 public theorems · 0 definitions · 624 lines

This module proves that for every metric length space `M` (`TauCeti.IsLengthSpace M`) and every basepoint `p₀ : M`, the Lipschitz-free Banach space `LipschitzFree M p₀` satisfies the Daugavet property (`PaperLib.NormedSpace.HasDaugavetProperty`).

**Main declarations**

- `TauCeti.IsLengthSpace.hasDaugavetProperty_lipschitzFree`: for every metric length space `M` and basepoint `p₀ : M`, `LipschitzFree M p₀` satisfies `PaperLib.NormedSpace.HasDaugavetProperty`.
- `NormedSpace.hasDaugavetProperty_lipschitzFree_real`: concrete witness showing that `LipschitzFree ℝ (0 : ℝ)` satisfies `PaperLib.NormedSpace.HasDaugavetProperty`.
- `NormedSpace.hasDaugavetProperty_lipschitzFree_punit`: subsingleton witness showing that `LipschitzFree PUnit PUnit.unit` satisfies `PaperLib.NormedSpace.HasDaugavetProperty`.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Ivakhno, Kadets & Werner 2007](https://doi.org/10.7146/math.scand.a-15044), *The Daugavet property for spaces of Lipschitz functions*; [Guerrero, López-Pérez & Rueda Zoca 2018](https://doi.org/10.1017/s0308210517000373), *Octahedrality in Lipschitz-free Banach spaces*


### Pointed Vector-Valued Lipschitz Spaces

`PaperLib.Analysis.LipschitzFree.LipZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/LipZero.lean) · 37 public theorems · 9 definitions · 487 lines

This module formalizes the real Banach space `LipZeroMap M o X` ($\mathrm{Lip}_0(M, X)$) of Lipschitz mappings $f : M \to X$ from a pointed pseudometric space $(M, o)$ into a real seminormed space $X$ satisfying $f(o) = 0$, equipped with the optimal Lipschitz seminorm `Metric.lipschitzSeminorm`.

**Main declarations**

- `LipZeroMap`, `LipZeroMap.mkOfIsLipschitz`, `LipZeroMap.isLipschitz`, `LipZeroMap.map_basepoint`: pointed vector-valued Lipschitz mappings and their `FunLike` coercion API.
- `LipZeroMap.instSeminormedAddCommGroup`, `LipZeroMap.instNormedAddCommGroup`, `LipZeroMap.instNormedSpace`, `LipZeroMap.instCompleteSpace`: seminormed, normed, and Banach space structures under the optimal Lipschitz norm `‖f‖ = Metric.lipschitzSeminorm f`.
- `LipZeroMap.norm_sub_apply_le`, `LipZeroMap.norm_apply_le`, `LipZeroMap.norm_le_iff`, `LipZeroMap.norm_le_one_iff_lipschitzWith`: attainment and order characterizations of the pointed Lipschitz norm.
- `LipZeroMap.eval`, `LipZeroMap.norm_eval_le`, `LipZeroMap.norm_eval_eq`: bounded point evaluation `f ↦ f x` and its exact operator norm `dist x o`.
- `LipZeroMap.compLeft`, `LipZeroMap.compLeftIsometry`, `LipZeroMap.compRight`: functorial post-composition with continuous linear operators / isometries and pre-composition with basepoint-preserving Lipschitz maps.
- `LipZeroMap.idReal`, `LipZeroMap.norm_idReal`: concrete non-vacuity witness on `ℝ`.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Arens & Eells 1956](https://doi.org/10.2140/pjm.1956.6.397), *On embedding uniform and topological spaces*; [Kaufmann 2015](https://doi.org/10.4064/sm226-3-2), *Products of Lipschitz-free spaces and applications*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*


### Norming Criteria and Kubiś's Canonical Projectional Skeleton

`PaperLib.Analysis.LipschitzFree.Plichko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Plichko.lean) · 16 public theorems · 3 definitions · 760 lines

This module develops Kalton's norming extension criteria on `LipZero M` (`LipZero.dualSubmodule`, `LipZero.isNormingWith_dualSubmodule_of_approx`, `LipZero.isNormingWith_dualSubmodule_of_exact`, `LipZero.dist_le_normingSup_of_isNormingWith`, `LipZero.exists_mem_sub_eq_of_isNormingWith`, `LipZero.exists_mem_eq_of_isNormingWith`), the closure characterization `LipschitzFree.delta_mem_subspace_iff`, and Kubiś's canonical commutative projectional skeleton `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness` together with Dirac permanence `LipschitzFree.ofPlichkoWitness_proj_delta_mem_zero_or_self`.

**Main declarations**

- `LipZero.dualSubmodule`, `LipZero.dualSubmodule_def`, `LipZero.mem_dualSubmodule_iff`, `LipZero.dualSubmodule_top`, `LipZero.isNormingWith_dualSubmodule_of_approx`, `LipZero.isNormingWith_dualSubmodule_of_exact`, `LipZero.dist_le_normingSup_of_isNormingWith`, `LipZero.exists_mem_sub_eq_of_isNormingWith`, `LipZero.exists_mem_eq_of_isNormingWith`, `LipZero.isNormingWith_dualSubmodule_top_real`.
- `LipschitzFree.delta_mem_subspace_iff`.
- `NormedSpace.PlichkoSkeletonIndex`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness_isBoundedBy`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness_isCommutative`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness_proj_mem`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness_proj_notMem`, `NormedSpace.ProjectionalSkeleton.ofPlichkoWitness_range`, `LipschitzFree.ofPlichkoWitness_proj_delta_mem_zero_or_self`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Kubiś 2009](https://doi.org/10.1016/j.jmaa.2008.07.006), *Banach spaces with projectional skeletons*; [Lancien & Pernecká 2013](https://doi.org/10.1016/j.jfa.2013.02.012), *Approximation properties and Schauder decompositions in Lipschitz-free spaces*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*


### Pointed Lipschitz Spaces and Lipschitz-Free Space Operations

`PaperLib.Analysis.LipschitzFree.Pointed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Pointed.lean) · 62 public theorems · 10 definitions · 526 lines

This module specializes the pointed Lipschitz space `LipZeroMap M o ℝ` and the Lipschitz-free Banach space `LipschitzFree M o` to metric spaces equipped with a distinguished basepoint `0 : M` (`[Zero M]`), providing:

- `LipZero M` (`abbrev LipZeroMap M (0 : M) ℝ`), pointed distance functionals `LipZero.distSubPoint`, point evaluations `LipZero.eval`, and norm-preserving pointed McShane--Whitney extension `LipZero.exists_extension_of_isLipschitz`.
- Canonical Dirac evaluation `LipschitzFree.delta`, bilinear duality pairing `LipschitzFree.pairing`, closed subspaces `LipschitzFree.subspace`, universal linearization `LipschitzFree.linearize`, functorial lifts `LipschitzFree.pointedMap`, isometric subset embeddings `LipschitzFree.pointedMapInclusion`, and the barycenter quotient map `LipschitzFree.barycenter` on real Banach spaces.

**Main declarations**

- `LipZero`, `LipZero.norm_def`, `LipZero.dist_le_norm_mul_dist`, `LipZero.abs_apply_le`, `LipZero.norm_le_iff`, `LipZero.lipschitzWith_norm`, `LipZero.distSubPoint`, `LipZero.distSubPoint_apply`, `LipZero.norm_distSubPoint_le_one`, `LipZero.eval`, `LipZero.eval_apply`, `LipZero.eval_zero`, `LipZero.norm_eval_sub`, `LipZero.norm_eval`, `LipZero.exists_extension_of_lipschitzOnWith`, `LipZero.exists_extension_of_isLipschitz`.
- `LipschitzFree.delta`, `LipschitzFree.delta_zero`, `LipschitzFree.norm_delta`, `LipschitzFree.dist_delta`, `LipschitzFree.norm_delta_sub`, `LipschitzFree.isometry_delta`, `LipschitzFree.closure_span_range_delta`.
- `LipschitzFree.pairing`, `LipschitzFree.pairing_def`, `LipschitzFree.abs_pairing_le`, `LipschitzFree.norm_le_iff`, `LipschitzFree.pairing_delta`, `LipschitzFree.pairing_molecule`, `LipschitzFree.smul_molecule_add_delta`.
- `LipschitzFree.subspace`, `LipschitzFree.subspace_def`, `LipschitzFree.isClosed_subspace`, `LipschitzFree.delta_mem_subspace`, `LipschitzFree.isSeparable_subspace_of_isSeparable`.
- `LipschitzFree.ext_delta`, `LipschitzFree.linearize`, `LipschitzFree.linearize_delta`, `LipschitzFree.norm_linearize`, `LipschitzFree.linearize_unique`.
- `LipschitzFree.pointedMap`, `LipschitzFree.pointedMap_delta`, `LipschitzFree.norm_pointedMap`, `LipschitzFree.pointedMap_id`, `LipschitzFree.pointedMap_comp`, `LipschitzFree.pointedMap_range_eq_subspace`, `LipschitzFree.pointedMapInclusion`, `LipschitzFree.pointedMapInclusion_delta`, `LipschitzFree.range_pointedMapInclusion`.
- `LipschitzFree.barycenter`, `LipschitzFree.barycenter_delta`, `LipschitzFree.norm_barycenter_le`, `LipschitzFree.barycenter_mem_of_mem_subspace`, `LipschitzFree.norm_delta_one_real`, `LipschitzFree.delta_one_ne_zero_real`.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Arens & Eells 1956](https://doi.org/10.2140/pjm.1956.6.397), *On embedding uniform and topological spaces*; [Cúth, Doucha & Wojtaszczyk 2016](https://doi.org/10.1090/proc/13019), *On the structure of Lipschitz-free spaces*; [Kaufmann 2015](https://doi.org/10.4064/sm226-3-2), *Products of Lipschitz-free spaces and applications*


### Metric Property `(Z)` and Length-Space Characterizations via `LD2P`

`PaperLib.Analysis.LipschitzFree.PropertyZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/PropertyZ.lean) · 11 public theorems · 1 definitions · 931 lines

This module introduces **Property `(Z)`** (`Metric.HasPropertyZ`) of Ivakhno--Kadets--Werner on pseudometric and metric spaces, proves its equivalence with the length-space property (`TauCeti.IsLengthSpace`) on complete metric spaces via Ekeland's variational principle and the Menger--Aronszajn approximate-midpoint criterion, and proves that the local diameter-two property (`PaperLib.NormedSpace.HasLD2P`) of a Lipschitz-free Banach space `LipschitzFree M p₀` forces the underlying metric space to satisfy Property `(Z)`.

**Main declarations**

- `Metric.HasPropertyZ`, `Metric.hasPropertyZ_def`, `Metric.hasPropertyZ_iff`, `Metric.hasPropertyZ_of_subsingleton`: Property `(Z)` on pseudometric spaces.
- `TauCeti.IsLengthSpace.hasPropertyZ`: every metric length space satisfies `Metric.HasPropertyZ`.
- `TauCeti.isLengthSpace_of_hasPropertyZ`: every complete metric space satisfying `Metric.HasPropertyZ` is a length space.
- `NormedSpace.hasPropertyZ_of_hasLD2P_lipschitzFree`: if `LipschitzFree M p₀` has `PaperLib.NormedSpace.HasLD2P`, then `M` satisfies `Metric.HasPropertyZ`.
- `TauCeti.isLengthSpace_of_hasLD2P_lipschitzFree`: on a complete metric space `M`, `PaperLib.NormedSpace.HasLD2P (LipschitzFree M p₀)` implies `TauCeti.IsLengthSpace M`.
- `Metric.hasPropertyZ_real`, `Metric.not_hasPropertyZ_int`, `Metric.hasPropertyZ_punit`, `NormedSpace.not_hasLD2P_lipschitzFree_int`: positive, negative, and subsingleton witnesses.

**Sources**: [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*; [Ivakhno, Kadets & Werner 2007](https://doi.org/10.7146/math.scand.a-15044), *The Daugavet property for spaces of Lipschitz functions*; [Guerrero, López-Pérez & Rueda Zoca 2018](https://doi.org/10.1017/s0308210517000373), *Octahedrality in Lipschitz-free Banach spaces*


### Skeleton Lifting, Descent, and the Hájek--Quilis Theorem

`PaperLib.Analysis.LipschitzFree.RetractionalSkeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/RetractionalSkeleton.lean) · 10 public theorems · 3 definitions · 772 lines

This module develops the functorial correspondence between pointed Lipschitz retractional skeletons on a metric space `M` and projectional skeletons on `LipschitzFree M (0 : M)` preserving `Set.range delta`, barycenter-induced Lipschitz retractions onto closed subspaces of a Banach space `X`, and the Hájek--Quilis theorem showing that if `LipschitzFree X (0 : X)` is `r`-Plichko (`0 < r`), then `X` satisfies the linear and metric `r`-Lipschitz Separable Retractional Property (`r`-LSRP).

**Main declarations**

- `LipschitzFree.eq_pointedMap_retraction_iff`.
- `Metric.LipschitzRetractionalSkeleton.toProjectionalSkeleton`, `Metric.LipschitzRetractionalSkeleton.toProjectionalSkeleton_isBoundedBy`, `Metric.LipschitzRetractionalSkeleton.toProjectionalSkeleton_isCommutative`.
- `NormedSpace.ProjectionalSkeleton.toLipschitzRetractionalSkeleton`, `NormedSpace.ProjectionalSkeleton.toLipschitzRetractionalSkeleton_zero`, `NormedSpace.ProjectionalSkeleton.toLipschitzRetractionalSkeleton_isBoundedBy`, `NormedSpace.ProjectionalSkeleton.toLipschitzRetractionalSkeleton_isCommutative`.
- `LipschitzFree.retraction_of_proj_subspace`, `NormedSpace.hasLipschitzSeparableRetractionWith_linear_of_isPlichkoWith_lipschitzFree`, `NormedSpace.hasLipschitzSeparableRetractionWith_of_isPlichkoWith_lipschitzFree`, `NormedSpace.hasLipschitzSeparableRetractionWith_one_of_lipschitzFree_real`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Guirao, Montesinos & Quilis 2023](https://doi.org/10.1007/s00009-023-02505-z), *On Projectional Skeletons and the Plichko Property in Lipschitz-Free Banach Spaces*; [Kubiś 2009](https://doi.org/10.1016/j.jmaa.2008.07.006), *Banach spaces with projectional skeletons*


### Norming Subspaces, Plichko Spaces, Projectional Skeletons, and Retractional Skeletons

`PaperLib.Analysis.LipschitzFree.Skeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LipschitzFree/Skeleton.lean) · 70 public theorems · 16 definitions · 997 lines

Foundational Banach-space and metric-space infrastructure for $r$-norming dual subspaces, $r$-Plichko Banach spaces, Kubiś's projectional skeletons, Lipschitz retractional skeletons, the Separable Complementation Property (SCP), the Lipschitz Separable Retractional Property (LSRP), and a parametric Plichko back-and-forth engine for bounded separable projections.

**Main declarations**

- `Submodule.IsNormingWith`, `Submodule.IsNormingWith.one_le_of_nontrivial`, `Submodule.IsNormingWith.mono_const`, `Submodule.IsNormingWith.mono_submodule`, `Submodule.isNormingWith_iff_forall_exists`, `Submodule.isNormingWith_iff_forall_exists_le`, `Submodule.isNormingWith_top`, `Submodule.IsNormingWith.topologicalClosure`.
- `NormedSpace.IsPlichkoWitness`, `NormedSpace.IsPlichkoWith`, `NormedSpace.IsPlichkoWitness.topologicalClosure`, `NormedSpace.IsPlichkoWith.one_le_of_nontrivial`, `NormedSpace.isPlichkoWith_one_of_separableSpace`.
- `NormedSpace.ProjectionalSkeleton`, `NormedSpace.ProjectionalSkeleton.IsBoundedBy`, `NormedSpace.ProjectionalSkeleton.IsCommutative`, `NormedSpace.ProjectionalSkeleton.sigma_complete_of_totallyOrdered`, `NormedSpace.ProjectionalSkeleton.exists_mem_range_of_isSeparable`.
- `Metric.LipschitzRetractionalSkeleton`, `Metric.LipschitzRetractionalSkeleton.IsBoundedBy`, `Metric.LipschitzRetractionalSkeleton.IsCommutative`, `Metric.LipschitzRetractionalSkeleton.sigma_complete_of_totallyOrdered`, `Metric.LipschitzRetractionalSkeleton.exists_mem_range_of_isSeparable`.
- `NormedSpace.HasSeparableComplementationWith`, `NormedSpace.HasSeparableComplementation`, `Metric.HasLipschitzSeparableRetractionWith`, `Metric.HasLipschitzSeparableRetraction`.
- `NormedSpace.exists_proj_of_plichko_closed_pair`, `NormedSpace.exists_plichko_closed_pair_of_finStep`, `NormedSpace.hasSeparableComplementationWith_of_isPlichkoWith`, `NormedSpace.isPlichkoWith_one_real`, `NormedSpace.projectionalSkeletonReal`, `Metric.lipschitzRetractionalSkeletonReal`, `NormedSpace.hasSeparableComplementationWith_one_real`.

**Sources**: [Hájek, Montesinos Santalucía, Vanderwerff & Zizler 2007](https://doi.org/10.1007/978-0-387-68915-9), *Biorthogonal Systems in Banach Spaces*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Weaver 1999](https://doi.org/10.1142/4100), *Lipschitz Algebras*; [Kubiś 2009](https://doi.org/10.1016/j.jmaa.2008.07.006), *Banach spaces with projectional skeletons*; [Lancien & Pernecká 2013](https://doi.org/10.1016/j.jfa.2013.02.012), *Approximation properties and Schauder decompositions in Lipschitz-free spaces*


