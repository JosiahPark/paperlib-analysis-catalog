# Mumford Shah

Area `PaperLib.Analysis.MumfordShah` of DeepMind's PaperLib: 11 modules, 320 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 22 | Planar Mumford–Shah Functional: Minimizer Symmetries and Basic Properties |
| `BlowUp` | 30 | Blow-Up Limits and Symmetry Equivalence for Planar Mumford–Shah Pairs |
| `CompactNetwork` | 3 | Compact $C^1$ Trichotomy Sets Are Finite $C^1$ Curve Networks |
| `Cracktip` | 27 | The Planar Mumford–Shah Cracktip Pair |
| `CurveNetwork` | 26 | Planar $C^1$ Curve Networks, Local Singularities, and Loose Ends |
| `Defs` | 92 | Planar Mumford–Shah Functional: Core Definitions and Energy API |
| `Dirichlet` | 24 | Dirichlet Mumford–Shah Estimates, Truncation, and Gap-Opening Comparisons |
| `HalfLineRigidity` | 32 | Boundary $C^{1,\alpha}$ Regularity, Generalized Global Minimizers, and Half-Line Rigidity |
| `LocalGeometry` | 43 | Local Planar Geometry for Free-Discontinuity Problems |
| `MaximalArcs` | 7 | Maximal Unit-Speed Arcs, Local Half-Arc Germs, and Periodic Jordan Loops |
| `UnitSpeedCurves` | 14 | Unit-Speed $C^1$ Curves, Arc-Length Reparameterization, and Transition Rigidity |

### Planar Mumford–Shah Functional: Minimizer Symmetries and Basic Properties

`PaperLib.Analysis.MumfordShah.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/Basic.lean) · 22 public theorems · 2 definitions · 528 lines

Symmetry and invariance properties of absolute global minimizers, topological and geometric properties of normalized crack sets, almost-everywhere congruence for Dirichlet minimizers, and nontrivial positive and negative witnesses for the planar Mumford–Shah problem.

**Main declarations**

- `MeasureTheory.IsAbsoluteGlobalMinimizer.congr_ae`, `MeasureTheory.IsAbsoluteGlobalMinimizer.add_const`, `MeasureTheory.IsAbsoluteGlobalMinimizer.neg`, `MeasureTheory.IsAbsoluteGlobalMinimizer.smul_sign`, `MeasureTheory.IsAbsoluteGlobalMinimizer.comp_affineIsometryEquiv`, `MeasureTheory.IsAbsoluteGlobalMinimizer.comp_unitMul`, `MeasureTheory.IsAbsoluteGlobalMinimizer.rescale`: invariance of absolute global minimizers under a.e. modification, vertical shifts, sign flips, planar affine isometries, unit complex rotations, and Mumford–Shah blow-up rescalings.
- `MeasureTheory.IsNormalizedSet.closure_eq`, `MeasureTheory.IsNormalizedSet.accPt`, `MeasureTheory.IsNormalizedSet.comp_affineIsometryEquiv`, `MeasureTheory.IsNormalizedSet.rescale`: basic topological and geometric properties of normalized crack sets.
- `MeasureTheory.msDirichletEnergy_const_empty`, `MeasureTheory.msDirichletEnergy_congr_ae`, `MeasureTheory.IsMSDirichletAdmissible.volume_eq_zero`, `MeasureTheory.IsMSDirichletAdmissible.congr_ae`, `MeasureTheory.IsMSDirichletMinimizer.congr_ae`, `MeasureTheory.IsNormalizedMSDirichletMinimizer.congr_ae`: basic properties of the Dirichlet Mumford–Shah problem.
- `MeasureTheory.isNormalizedSet_unitSegment`, `MeasureTheory.not_isNormalizedSet_singleton`, `MeasureTheory.not_isAbsoluteGlobalMinimizer_zero_unitSegment`, `MeasureTheory.isNormalizedMSDirichletMinimizer_const_empty`, `MeasureTheory.not_isMSDirichletMinimizer_zero_unitSegment`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Euclidean and rescaling symmetries of planar Mumford-Shah global minimizers, topological properties of normalized crack sets, and Dirichlet energy witnesses. (22 declarations; Mumford & Shah 1989; Bonnet 1996; De Giorgi, Carriero & Leaci 1989)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*; [De Giorgi, Carriero & Leaci 1989](https://doi.org/10.1007/bf01052971), *Existence theorem for a minimum problem with free discontinuity set*


### Blow-Up Limits and Symmetry Equivalence for Planar Mumford–Shah Pairs

`PaperLib.Analysis.MumfordShah.BlowUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/BlowUp.lean) · 30 public theorems · 4 definitions · 470 lines

Symmetry equivalence of planar Mumford–Shah pairs under complex rotations, sign flips, vertical shifts, and almost-everywhere modifications, together with Kuratowski convergence of closed planar sets and blow-up limits of admissible Mumford–Shah pairs.

**Main declarations**

- `MeasureTheory.IsMSPairSymmEquiv`: equivalence of planar pairs `(u₁, K₁)` and `(u₂, K₂)` up to planar rotation `ζ` (`‖ζ‖ = 1`), sign flip `σ` (`|σ| = 1`), additive constant `c`, and almost-everywhere modification on `K₂ᶜ`, with reflexivity, symmetry, transitivity, and preservation of `IsMSAdmissible` and `IsAbsoluteGlobalMinimizer`.
- `MeasureTheory.isAbsoluteGlobalMinimizer_cracktip_of_symmEquiv` and `MeasureTheory.isAbsoluteGlobalMinimizer_cracktip_of_exists_symm`: transferring absolute global minimality from any symmetry-equivalent pair to `(cracktipFun, cracktipSet)`.
- `MeasureTheory.KuratowskiLim`: Kuratowski convergence of sequences of planar sets via `TopologicalSpace.seqSetLiminf` and `TopologicalSpace.seqSetLimsup`, proving the sequential characterization (`kuratowskiLim_iff_exists_tendsto`), closedness (`KuratowskiLim.isClosed`), eventual avoidance of compact subsets of its complement (`KuratowskiLim.eventually_subset_compl_of_isCompact`), eventual congruence (`KuratowskiLim.congr_eventually`), and preservation of constant closed sets and rescaled cracktip sets (`kuratowskiLim_const`, `kuratowskiLim_cracktipSet_rescale`).
- `MeasureTheory.IsMSBlowUp`: blow-up limit of a planar Mumford–Shah pair `(u, K)` at center `p` via Kuratowski convergence of rescaled crack sets and `L²_loc` convergence modulo connected-open constants on compact subsets of the complementary open domain.
- Positive and negative witnesses: `isMSBlowUp_cracktip_zero`, `isMSBlowUp_const_empty`, `isMSPairSymmEquiv_cracktip_neg`, `not_isMSPairSymmEquiv_empty_unitSegment`, `not_kuratowskiLim_empty_cracktipSet`, `not_isMSBlowUp_const_empty_cracktip`.

**Literature-linked results**

- *theorem, close match* — Equivalence-relation properties, invariance of admissibility and global minimality under planar symmetries, and blow-up limit stability. (30 declarations; Bonnet 1996; Bonnet & David 2018)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*; [Bonnet & David 2018](https://doi.org/10.24033/ast.512), *Cracktip is a global Mumford-Shah minimizer*


### Compact $C^1$ Trichotomy Sets Are Finite $C^1$ Curve Networks

`PaperLib.Analysis.MumfordShah.CompactNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/CompactNetwork.lean) · 3 public theorems · 3 definitions · 1,086 lines

Standard Lean axioms topological and differential-geometric proof that every compact planar set `K ⊆ ℂ` whose points satisfy the local $C^1$ trichotomy (every `x ∈ K` is a $C^1$ regular arc point, a $C^1$ loose end, or a $C^1$ triple junction) decomposes as a finite $C^1$ curve network (`MeasureTheory.IsMSC1Network K`).

**Main declarations**

- `MeasureTheory.isMSC1Network_of_isCompact_c1_trichotomy`: main compactness theorem deriving `MeasureTheory.IsMSC1Network K` from `IsCompact K` and pointwise $C^1$ trichotomy.
- `MeasureTheory.isMSC1Network_unitSegment_via_compact_trichotomy`, `MeasureTheory.isMSC1Network_unitSphere_via_compact_trichotomy`: standard Lean axioms positive witnesses on the unit segment and unit circle.

**Literature-linked results**

- *theorem, close match* — Compactness theorem showing that any compact planar set satisfying the local C1 arc, loose-end, and triple-junction trichotomy forms a finite C1 curve network. (3 declarations; Mumford & Shah 1989; Bonnet 1996)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


### The Planar Mumford–Shah Cracktip Pair

`PaperLib.Analysis.MumfordShah.Cracktip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/Cracktip.lean) · 27 public theorems · 2 definitions · 457 lines

Formalization of the Bonnet–David / De Giorgi cracktip pair `(u_*, K_*)` in the complex plane `ℂ`, given by the nonpositive real half-line `K_* = (-∞, 0] × {0}` and the harmonic square-root function `u_*(r cos θ, r sin θ) = √(2 / π) √r sin(θ / 2)` for `r > 0`, `-π < θ < π`.

**Main declarations**

- `MeasureTheory.cracktipSet`: the crack set `Complex.slitPlaneᶜ = {z : ℂ | z.im = 0 ∧ z.re ≤ 0}`, together with `cracktipSet_eq_nonpos_real` and `isClosed_cracktipSet`.
- `MeasureTheory.cracktipFun`: the cracktip function `z ↦ Real.sqrt (2 / Real.pi) * (z ^ (1 / 2 : ℂ)).im`, together with polar formulas `cracktipFun_eq_polar` and `cracktipFun_polar_cos_sin`.
- `MeasureTheory.contDiffOn_cracktipFun`, `MeasureTheory.hasFDerivAt_cracktipFun`, `MeasureTheory.norm_fderiv_cracktipFun_sq`: smoothness on `cracktipSetᶜ`, explicit real Fréchet derivative, and exact gradient identity `‖∇u_*(z)‖² = (2π‖z‖)⁻¹`.
- `MeasureTheory.isNormalizedSet_cracktipSet`, `MeasureTheory.hausdorffMeasure_cracktipSet_inter_ball`, `MeasureTheory.dirichletEnergyOn_cracktipFun_ball`, `MeasureTheory.mumfordShahEnergy_cracktip_ball`, `MeasureTheory.isMSAdmissible_cracktip`: normalization, exact ball energy calculations `∫_{B_R \ K_*} ‖∇u_*‖² = R` and `μH[1] (K_* ∩ B_R) = R`, and Mumford–Shah admissibility.
- `MeasureTheory.cracktip_selfSimilar`: invariance of `(u_*, K_*)` under Mumford–Shah rescaling centered at `0` at any scale `r > 0`.
- Positive and negative witnesses: `cracktipFun_one`, `cracktipFun_I`, `zero_mem_cracktipSet`, `neg_one_mem_cracktipSet`, `one_notMem_cracktipSet`, `I_notMem_cracktipSet`.

**Literature-linked results**

- *theorem, exact match* — Polar representation, harmonicity off the slit, scaling homogeneity, local Dirichlet energy, and Mumford-Shah admissibility of the planar cracktip pair. (27 declarations; Bonnet & David 2018; Bonnet 1996)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bonnet & David 2018](https://doi.org/10.24033/ast.512), *Cracktip is a global Mumford-Shah minimizer*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


### Planar $C^1$ Curve Networks, Local Singularities, and Loose Ends

`PaperLib.Analysis.MumfordShah.CurveNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/CurveNetwork.lean) · 26 public theorems · 5 definitions · 839 lines

Local $C^1$ geometric point classifications (`MeasureTheory.IsC1RegularArcPoint`, `MeasureTheory.IsC1LooseEnd`, `MeasureTheory.IsC1TripleJunction`) and finite $C^1$ curve-network decompositions (`MeasureTheory.IsMSC1Network`) for planar sets $K \subset \mathbb{C}$, aimed at the regularity theory of planar Mumford–Shah minimizers.

**Main declarations**

- **Local $C^1$ classifications & disjointness**: `MeasureTheory.IsC1RegularArcPoint`, `MeasureTheory.isC1RegularArcPoint_def`, `MeasureTheory.IsC1RegularArcPoint.mem`, `MeasureTheory.IsC1LooseEnd`, `MeasureTheory.isC1LooseEnd_def`, `MeasureTheory.IsC1LooseEnd.mem`, `MeasureTheory.IsC1TripleJunction`, `MeasureTheory.isC1TripleJunction_def`, `MeasureTheory.IsC1TripleJunction.mem`, and `MeasureTheory.IsC1RegularArcPoint.not_isC1LooseEnd`.
- **Similarity invariance**: `isC1RegularArcPoint_translate_iff`, `isC1LooseEnd_translate_iff`, `isC1TripleJunction_translate_iff`, `isC1RegularArcPoint_mul_left_iff`, `isC1LooseEnd_mul_left_iff`, `isC1TripleJunction_mul_left_iff`, `isC1RegularArcPoint_rotate_iff`, `isC1LooseEnd_rotate_iff`, `isC1TripleJunction_rotate_iff`.
- **Finite $C^1$ curve networks**: `MeasureTheory.IsMSC1Network`, `MeasureTheory.isMSC1Network_def`, and `MeasureTheory.IsMSC1Network.exists_isC1LooseEnd_of_no_jordanCurve`.
- **Witnesses**: `isC1LooseEnd_unitSegment_zero`, `isC1LooseEnd_unitSegment_one`, `isMSC1Network_unitSegment`, `not_exists_isJordanCurve_subset_unitSegment`, `isC1RegularArcPoint_unitSphere`, `isMSC1Network_unitSphere`, `not_isC1LooseEnd_unitSphere`, and `not_isMSC1Network_singleton`.

**Literature-linked results**

- *theorem, close match* — Translation and rotation invariance, mutual exclusivity of singular point types, and loose-end existence for Jordan-loop-free finite C1 curve networks. (26 declarations; Mumford & Shah 1989; Bonnet 1996)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


### Planar Mumford–Shah Functional: Core Definitions and Energy API

`PaperLib.Analysis.MumfordShah.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/Defs.lean) · 92 public theorems · 13 definitions · 962 lines

Flags: 1 formalization caveat

Foundational analytic framework for the two-dimensional Mumford–Shah functional on `ℂ`, built on `TauCeti.HasWeakFDerivOn`, `TauCeti.MemWkpLoc`, and Mathlib's Hausdorff measure `μH[1]`.

**Main declarations**

- `MeasureTheory.volume_eq_zero_of_hausdorffMeasure_one_ne_top`: sets of finite `μH[1]` have zero planar Lebesgue measure.
- `MeasureTheory.dirichletEnergyOn`: weak planar Dirichlet energy on `Ω : Opens ℂ`, with witness independence, `C¹` agreement, monotonicity, a.e. congruence, additivity, zero-energy constancy on preconnected open subdomains, affine isometry invariance, and Mumford–Shah rescaling (`msRescaleFun`, `msRescaleSet`, `dirichletEnergyOn_rescale`).
- `MeasureTheory.mumfordShahEnergy`, `MeasureTheory.IsMSAdmissible`, `MeasureTheory.AgreesOutsideCompactIn`, `MeasureTheory.IsAbsoluteGlobalMinimizer`: planar Mumford–Shah functional, local `W^{1,2}` admissibility, compact-perturbation relation, and absolute global minimizers, with energy and admissibility invariance lemmas.
- `MeasureTheory.IsNormalizedSet`, `MeasureTheory.msDirichletEnergy`, `MeasureTheory.IsMSDirichletAdmissible`, `MeasureTheory.IsMSDirichletMinimizer`, `MeasureTheory.IsNormalizedMSDirichletMinimizer`: normalized crack sets and Dirichlet minimizers.

**Literature-linked results**

- *theorem, close match* — Measure-zero crack-set lemmas, Dirichlet energy additivity and scaling laws, and basic properties of planar Mumford-Shah admissible pairs and minimizers. (92 declarations; Mumford & Shah 1989; De Giorgi, Carriero & Leaci 1989; Bonnet 1996)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [De Giorgi, Carriero & Leaci 1989](https://doi.org/10.1007/bf01052971), *Existence theorem for a minimum problem with free discontinuity set*; [Carriero & Leaci 1990](https://doi.org/10.1016/0362-546x(90)90006-3), *Existence theorem for a Dirichlet problem with free discontinuity set*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


### Dirichlet Mumford–Shah Estimates, Truncation, and Gap-Opening Comparisons

`PaperLib.Analysis.MumfordShah.Dirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/Dirichlet.lean) · 24 public theorems · 2 definitions · 1,094 lines

Analytical tools for the planar Dirichlet Mumford–Shah problem on `ℂ`:

1. **Truncation energy inequality**: clamping a real-valued function to `[-M, M]` via `MeasureTheory.msTruncate M u` preserves local `W^{1,2}` regularity and does not increase the weak Dirichlet energy or the Dirichlet Mumford–Shah energy when `|g| ≤ M` outside the domain.
2. **Disk and circle energy computations**: the `1`-dimensional Hausdorff measure of `Metric.sphere c r`, the admissibility and energy of constant functions paired with a boundary circle, and the Dirichlet lower bound on a disk for affine boundary data (in particular `4 * π` for `z ↦ 2 * z.re` on the unit disk).
3. **Non-minimality of the boundary circle (`[B24, Proposition A.2]`)**: for any `C¹` boundary datum `g` and `0 < r`, `(u, Metric.sphere c r)` is never a Dirichlet Mumford–Shah minimizer on `Metric.ball c r`.
4. **Local gap-opening comparison (`[DLF, Lemma 4.3.1]`)**: if a closed crack set `K` contains a nontrivial connected component `S` through `x ∈ B` and locally bounds an open region `D` where `u` is a.e. constant `f x` while `u` agrees a.e. with a `C¹` function `f` outside `D ∪ K`, then opening a small gap of radius `δ` in `K` strictly lowers the Dirichlet Mumford–Shah energy.

**Main declarations**

- `MeasureTheory.msTruncate`, `MeasureTheory.msTruncate_def`, `MeasureTheory.msTruncate_apply`, `MeasureTheory.abs_msTruncate_le`, `MeasureTheory.memWkpLoc_msTruncate`, `MeasureTheory.dirichletEnergyOn_msTruncate_le`, `MeasureTheory.isMSDirichletAdmissible_msTruncate`, `MeasureTheory.msDirichletEnergy_msTruncate_le`, `MeasureTheory.IsMSDirichletMinimizer.msTruncate`, `MeasureTheory.IsNormalizedMSDirichletMinimizer.msTruncate`: truncation in `W^{1,2}_loc` and Dirichlet energy monotonicity.
- `MeasureTheory.hausdorffMeasure_one_sphere`, `MeasureTheory.isMSDirichletAdmissible_const_sphere`, `MeasureTheory.msDirichletEnergy_const_sphere`, `MeasureTheory.msDirichletEnergy_ball_affine_ge`, `MeasureTheory.four_pi_le_msDirichletEnergy_unitBall_two_re`: circle Hausdorff measure and disk Dirichlet energy bounds.
- `MeasureTheory.not_isMSDirichletMinimizer_sphere`, `MeasureTheory.ne_sphere_of_isNormalizedMSDirichletMinimizer`: non-minimality of boundary circles.
- `MeasureTheory.not_isMSDirichletMinimizer_of_gapOpening`: local gap-opening comparison theorem.

**Literature-linked results**

- *theorem, close match* — Truncation energy non-increase, L-infinity bounds for Dirichlet Mumford-Shah minimizers, and gap-opening competitor exclusion. (24 declarations; Carriero & Leaci 1990; De Giorgi, Carriero & Leaci 1989; Dal Maso, Morel & Solimini 1992)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Carriero & Leaci 1990](https://doi.org/10.1016/0362-546x(90)90006-3), *Existence theorem for a Dirichlet problem with free discontinuity set*; [De Giorgi, Carriero & Leaci 1989](https://doi.org/10.1007/bf01052971), *Existence theorem for a minimum problem with free discontinuity set*; [Dal Maso, Morel & Solimini 1992](https://doi.org/10.1007/bf02392977), *A variational method in image segmentation: Existence and approximation results*


### Boundary $C^{1,\alpha}$ Regularity, Generalized Global Minimizers, and Half-Line Rigidity

`PaperLib.Analysis.MumfordShah.HalfLineRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/HalfLineRigidity.lean) · 32 public theorems · 3 definitions · 855 lines

Boundary $C^{1,\alpha}$ graph regularity on circles, disjointness of $C^1$ regular arc points from $C^1$ triple junctions, generalized global minimizers of the planar Mumford–Shah functional, and symmetry transport and equivalence with absolute global minimizers when `Kᶜ` is preconnected (in particular for `MeasureTheory.cracktipSet`).

**Main declarations**

- **Boundary $C^{1,\alpha}$ regularity & $C^1$ disjointness**: `IsBoundaryC1AlphaGraphPoint`, `isBoundaryC1AlphaGraphPoint_def`, `IsBoundaryC1AlphaGraphPoint.mem`, `IsBoundaryC1AlphaGraphPoint.isC1RegularArcPoint`, `IsC1RegularArcPoint.not_isC1TripleJunction`, `IsBoundaryC1AlphaGraphPoint.not_isC1LooseEnd`, `IsBoundaryC1AlphaGraphPoint.not_isC1TripleJunction`, `IsC1LooseEnd.exists_punctured_ball_isC1RegularArcPoint`, `IsC1TripleJunction.exists_punctured_ball_isC1RegularArcPoint`, `IsC1LooseEnd.exists_isC1RegularArcPoint_mem_ball`.
- **Generalized global minimizers & connectedness rigidity**: `IsGeneralizedGlobalMinimizer`, `isGeneralizedGlobalMinimizer_def`, `isGeneralizedGlobalMinimizer_iff`, `IsGeneralizedGlobalMinimizer.isMSAdmissible`, `IsGeneralizedGlobalMinimizer.congr_ae`, `IsGeneralizedGlobalMinimizer.add_const`, `IsGeneralizedGlobalMinimizer.neg`, `IsGeneralizedGlobalMinimizer.smul_sign`, `IsGeneralizedGlobalMinimizer.comp_affineIsometryEquiv`, `IsGeneralizedGlobalMinimizer.comp_unitMul`, `IsAbsoluteGlobalMinimizer.isGeneralizedGlobalMinimizer`, `IsGeneralizedGlobalMinimizer.isAbsoluteGlobalMinimizer_of_isPreconnected_compl`, `isPreconnected_cracktipSet_compl`, `IsGeneralizedGlobalMinimizer.isAbsoluteGlobalMinimizer_cracktip`, `isAbsoluteGlobalMinimizer_cracktip_of_generalized_symm`.
- **Witnesses**: `isBoundaryC1AlphaGraphPoint_unitSphere_one`, `not_isBoundaryC1AlphaGraphPoint_origin_unitSegment`, `not_isBoundaryC1AlphaGraphPoint_unitSegment_one`, `not_isC1TripleJunction_unitSphere_one`, `not_isGeneralizedGlobalMinimizer_zero_unitSegment`.

**Literature-linked results**

- *theorem, close match* — Exclusion of loose ends and triple junctions at C1,alpha boundary points, symmetry invariance of generalized global minimizers, and equivalence with absolute global minimizers when the complement is connected. (32 declarations; Bonnet 1996; Bonnet & David 2018)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*; [Bonnet & David 2018](https://doi.org/10.24033/ast.512), *Cracktip is a global Mumford-Shah minimizer*


### Local Planar Geometry for Free-Discontinuity Problems

`PaperLib.Analysis.MumfordShah.LocalGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/LocalGeometry.lean) · 43 public theorems · 3 definitions · 548 lines

This module collects reusable planar geometric, analytic, and geometric measure-theoretic tools used in local competitor constructions for free-discontinuity variational problems such as the Mumford--Shah functional:

1. **Jordan pocket topology on `ℂ`**: given a Jordan curve `Γ ⊆ ℂ`, its bounded complementary component `MeasureTheory.jordanInterior Γ = TauCeti.filledHull Γ \ Γ` is a nonempty, open, bounded, connected set with frontier `Γ` and closure `TauCeti.filledHull Γ`. If `Γ` lies in a closed ball, then its interior lies in the open ball and the closure meets the boundary sphere only inside `Γ`; if `Γ` lies on a sphere, then `Γ` is the entire sphere and its interior is the open ball.
2. **Smooth radial bump cutoff and quadratic Dirichlet energy bound**: rescaling Mathlib's `ContDiffBump` produces smooth cutoffs supported in `Metric.ball x (2 * δ)`, equal to `1` on `Metric.closedBall x δ`, with gradient bounded by `C / δ`. For any `C¹` function `f` on `Metric.ball x R`, cutting off `f - f x` yields a `C¹` competitor agreeing with `f` on `Metric.ball x δ` and with the constant `f x` outside `Metric.ball x (2 * δ)`, whose Dirichlet energy on `Metric.ball x (2 * δ)` is bounded by `C * δ ^ 2` uniformly in `0 < δ < R / 2`.
3. **1-Lipschitz radial Hausdorff length lower bound**: projecting a connected set `S` onto the radial distance from `x ∈ S` shows that if `S` reaches distance at least `δ` from `x`, then `ENNReal.ofReal δ ≤ μH[1] (S ∩ Metric.ball x δ)`.

**Main declarations**

- `MeasureTheory.jordanInterior`: the bounded complementary component `TauCeti.filledHull Γ \ Γ`.
- `MeasureTheory.isOpen_jordanInterior`, `MeasureTheory.isBounded_jordanInterior`, `MeasureTheory.isConnected_jordanInterior`, `MeasureTheory.nonempty_jordanInterior`, `MeasureTheory.frontier_jordanInterior`, `MeasureTheory.closure_jordanInterior`: basic Jordan curve theorem API for `MeasureTheory.jordanInterior`.
- `MeasureTheory.jordanInterior_subset_ball_of_subset_closedBall`: a Jordan curve contained in a closed ball encloses a pocket inside the open ball whose closure meets the boundary sphere only along the curve.
- `MeasureTheory.eq_sphere_of_isJordanCurve_subset_sphere`: a Jordan curve contained in a circle equals that circle and encloses the open disk.
- `MeasureTheory.rescaledBump`, `MeasureTheory.planarRadialBump`: smooth rescaled bump cutoffs with inverse-radius gradient bounds (`MeasureTheory.exists_norm_fderiv_rescaledBump_le`, `MeasureTheory.exists_norm_fderiv_planarRadialBump_le`).
- `MeasureTheory.exists_contDiffOn_gapCutoff_dirichlet_le`: quadratic Dirichlet energy estimate for local `C¹` radial cutoffs in the plane.
- `MeasureTheory.hausdorffMeasure_one_inter_ball_ge_of_isConnected`: radial projection lower bound for `1`-dimensional Hausdorff measure of connected sets.
- `MeasureTheory.jordanInterior_sphere_eq_ball`, `MeasureTheory.zero_mem_jordanInterior_unitSphere`, `MeasureTheory.not_isJordanCurve_unitSegment`, `MeasureTheory.jordanInterior_unitSegment_eq_empty`, `MeasureTheory.hausdorffMeasure_one_unitSegment_inter_ball_ge`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Jordan pocket connectedness and frontier identities, rescaled cutoff gradient bounds, and one-dimensional Hausdorff measure estimates. (43 declarations; Bonnet 1996; Dal Maso, Morel & Solimini 1992; Ambrosio, Fusco & Hutchinson 2003)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Maggi 2012](https://doi.org/10.1017/cbo9781139108133), *Sets of Finite Perimeter and Geometric Variational Problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*; [Dal Maso, Morel & Solimini 1992](https://doi.org/10.1007/bf02392977), *A variational method in image segmentation: Existence and approximation results*; [Ambrosio, Fusco & Hutchinson 2003](https://doi.org/10.1007/s005260100148), *Higher integrability of the gradient and dimension of the singular set for minimisers of the Mumford-Shah functional*


### Maximal Unit-Speed Arcs, Local Half-Arc Germs, and Periodic Jordan Loops

`PaperLib.Analysis.MumfordShah.MaximalArcs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/MaximalArcs.lean) · 7 public theorems · 1 definitions · 964 lines

Standard Lean axioms geometric infrastructure supporting the compactness decomposition of planar $C^1$ trichotomy sets (`MeasureTheory.isMSC1Network_of_isCompact_c1_trichotomy`).

**Main declarations**

- `MeasureTheory.LocalHalfArc`: an embedded unit-speed $C^1$ half-arc leaving a singular vertex `v` into the regular locus `M`.
- `MeasureTheory.exists_localHalfArc_of_looseEnd`, `MeasureTheory.exists_localHalfArc_of_tripleJunction`: extraction of 1 (resp. 3 pairwise disjoint) unit-speed half-arcs at a $C^1$ loose end (resp. triple junction).
- `MeasureTheory.local_extension_limit_hits_V`: endpoint limit and local continuation across regular points for a unit-speed $C^1$ curve in `M` inside a compact set `K`.
- `MeasureTheory.exists_maximal_unitSpeed`: existence and uniqueness of the maximal unit-speed $C^1$ extension `(D, Φ)` in `M` with given initial point and unit tangent, tending to `K \ M` at any finite endpoint.
- `MeasureTheory.open_in_K_of_unitSpeed_image`: open-in-`K` chart around any interior image point of a unit-speed $C^1$ curve in `M`.
- `MeasureTheory.periodic_jordanCurve_of_noninj`: a non-injective maximal unit-speed $C^1$ curve is globally periodic on `ℝ` and traces an open-in-`K` $C^1$ Jordan curve.
- `MeasureTheory.exists_unitSpeed_compact_length_bound`: global finite arc-length bound for all injective unit-speed $C^1$ curves in the regular locus `M = K \ V` of a compact $C^1$ trichotomy set `K`.

**Literature-linked results**

- *theorem, close match* — Existence of maximal unit-speed extensions, singular-vertex endpoint limits, and periodic Jordan-loop closure for non-injective regular arcs. (7 declarations; Mumford & Shah 1989; Bonnet 1996)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


### Unit-Speed $C^1$ Curves, Arc-Length Reparameterization, and Transition Rigidity

`PaperLib.Analysis.MumfordShah.UnitSpeedCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MumfordShah/UnitSpeedCurves.lean) · 14 public theorems · 1 definitions · 985 lines

Reusable 1-dimensional $C^1$ differential-geometric machinery for planar sets `K ⊆ ℂ` with local $C^1$ arc structure:

- Openness of $C^1$ regular arc points in `K` (`MeasureTheory.IsC1RegularArcPoint.exists_ball_isC1RegularArcPoint`).
- Global $C^1$ extension and unit-speed arc-length reparameterization of regular $C^1$ arcs (`MeasureTheory.exists_unitSpeed_reparam`).
- Affine transition rigidity between overlapping unit-speed $C^1$ curves (`MeasureTheory.unitSpeed_transition_on_Ioo`, `MeasureTheory.unitSpeed_transition_on_Ioo_symm`).
- Uniqueness of unit-speed $C^1$ curves from a point and unit tangent (`MeasureTheory.unitSpeed_unique`), exclusion of reversing self-intersections (`MeasureTheory.unitSpeed_no_reverse_self_inter`), and global finite arc-length upper bounds for injective unit-speed curves covered by finitely many unit-speed arcs (`MeasureTheory.unitSpeed_length_bound`).

**Main declarations**

- `MeasureTheory.IsC1RegularArcPoint.exists_ball_isC1RegularArcPoint`
- `MeasureTheory.exists_unitSpeed_reparam`
- `MeasureTheory.UnitSpeedIn`, `MeasureTheory.unitSpeedIn_def`, `MeasureTheory.UnitSpeedIn.hasDerivAt`, `MeasureTheory.UnitSpeedIn.continuousOn_deriv`, `MeasureTheory.UnitSpeedIn.dist_le`
- `MeasureTheory.unitSpeed_transition_on_Ioo`, `MeasureTheory.unitSpeed_transition_on_Ioo_symm`, `MeasureTheory.exists_unitSpeed_chart_of_regular`, `MeasureTheory.unitSpeed_local_match_at`
- `MeasureTheory.unitSpeed_unique`, `MeasureTheory.unitSpeed_no_reverse_self_inter`, `MeasureTheory.unitSpeed_length_bound`
- `MeasureTheory.unitSpeedIn_ofReal_unitSegment`: witness on `[0, 1] ⊂ ℂ`.

**Literature-linked results**

- *theorem, close match* — Openness of C1 regular arc points, unit-speed arc-length reparameterization, and affine sign-shift transition rigidity. (14 declarations; Mumford & Shah 1989; Bonnet 1996)

**Sources**: [David 2005](https://doi.org/10.1007/b137039), *Singular Sets of Minimizers for the Mumford-Shah Functional*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Mumford & Shah 1989](https://doi.org/10.1002/cpa.3160420503), *Optimal approximations by piecewise smooth functions and associated variational problems*; [Bonnet 1996](https://doi.org/10.1016/s0294-1449(16)30111-1), *On the regularity of edges in image segmentation*


