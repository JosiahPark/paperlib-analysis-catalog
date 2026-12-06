# Star Cone

Area `PaperLib.Analysis.StarCone` of DeepMind's PaperLib: 1 modules, 61 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StarCone` | 61 | $\ell^1$ Star-Shaped Domains, Uniform Inward Cone Coverings, and Monomial Monotonicity |

### $\ell^1$ Star-Shaped Domains, Uniform Inward Cone Coverings, and Monomial Monotonicity

`PaperLib.Analysis.StarCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarCone.lean) · 61 public theorems · 4 definitions · 940 lines

Topic umbrella re-exporting `PaperLib.Analysis.Convex.StarCone.Basic` and developing the core geometry of $\ell^1$-star-shaped domains in $\mathbb{R}^\iota$ and $\mathbb{R}_+^\iota$:

1. **Star-convexity from an $\ell^1$ ball and uniform inward cone coverings**: `StarCone.IsStarConvexFromBall`, inward open-ball inclusion `StarCone.IsStarConvexFromBall.inward_l1Ball_subset_of_mem_closure`, quantitative shrinkage distance bounds `StarCone.IsStarConvexFromBall.exists_inward_shrink_dist_le`, local constant-direction cone bounds `StarCone.IsStarConvexFromBall.local_cone_l1Ball_subset`, finite uniform inward cone coverings `StarCone.IsStarConvexFromBall.exists_finite_cone_cover`, preservation under expansions and ambient shrinkages, and contraction of $\delta$-expansions into the interior.
2. **Inward monomial positivity, superadditivity, and monotonicity**: `StarCone.monomial`, superadditivity `StarCone.monomial_add_ge`, inward convex-combination lower bounds `StarCone.monomial_inward_ge`, strict positive lower bounds `StarCone.monomial_inward_pos_lower_bound`, and monotonicity along inward segments.
3. **Sharpness counterexamples and non-vacuity witnesses**: `StarCone.unitCube`, the planar unit-square corner sharpness bound `StarCone.two_mul_le_l1Dist_ones_of_mem_l1Shrink_unitSquare`, and the non-star-convex union of two disjoint balls `StarCone.not_isStarConvexFromBall_twoDisjointBalls`.

**Main declarations**

- `StarCone.IsStarConvexFromBall`, `StarCone.isStarConvexFromBall_def`, `StarCone.isStarConvexFromBall_iff`, `StarCone.IsStarConvexFromBall.of_convex`, `StarCone.IsStarConvexFromBall.inward_l1Ball_subset`, `StarCone.IsStarConvexFromBall.inward_l1Ball_subset_of_mem_closure`, `StarCone.IsStarConvexFromBall.inward_mem_l1InteriorShrink`, `StarCone.IsStarConvexFromBall.exists_inward_shrink_dist_le`, `StarCone.IsStarConvexFromBall.exists_inward_l1Shrink_dist_le`, `StarCone.IsStarConvexFromBall.local_cone_l1Ball_subset`, `StarCone.IsStarConvexFromBall.local_cone_dist_ge`, `StarCone.IsStarConvexFromBall.exists_finite_cone_cover`, `StarCone.IsStarConvexFromBall.l1NbhdIn`, `StarCone.IsStarConvexFromBall.l1Nbhd`, `StarCone.IsStarConvexFromBall.l1NbhdIn_radius_add`, `StarCone.IsStarConvexFromBall.inward_l1Ball_subset_of_mem_l1NbhdIn`, `StarCone.IsStarConvexFromBall.inward_mem_interior_of_mem_l1NbhdIn`, `StarCone.IsStarConvexFromBall.exists_inward_from_l1Nbhd_dist_le`, `StarCone.IsStarConvexFromBall.l1InteriorShrink`, `StarCone.IsStarConvexFromBall.starConvex_l1InteriorShrink`, `StarCone.IsStarConvexFromBall.add_smul_mem_l1InteriorShrink`.
- `StarCone.monomial`, `StarCone.inward_coord_ge`, `StarCone.inward_mem_posOrthant`, `StarCone.monomial_add_ge`, `StarCone.monomial_inward_ge_left`, `StarCone.monomial_inward_ge`, `StarCone.monomial_inward_pos_lower_bound`, `StarCone.monomial_le_monomial_inward_of_le`, `StarCone.monomial_le_monomial_inward_of_small`.
- `StarCone.unitCube`, `StarCone.isStarConvexFromBall_unitCube`, `StarCone.half_mem_l1InteriorShrink_unitCube`, `StarCone.coord_le_one_sub_of_mem_l1Shrink_unitCube`, `StarCone.card_mul_le_l1Dist_ones_of_mem_l1Shrink_unitCube`, `StarCone.two_mul_le_l1Dist_ones_of_mem_l1Shrink_unitSquare`, `StarCone.two_mul_le_l1Dist_ones_of_mem_l1InteriorShrink_unitSquare`, `StarCone.twoDisjointBalls`, `StarCone.not_isStarConvexFromBall_twoDisjointBalls`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in StarCone. (25 declarations; Adams & Fournier 1977; Nazarov 2006)
- *theorem, close match* — Formalized theorems in StarCone. (25 declarations; Adams & Fournier 1977; Nazarov 2006)
- *theorem, close match* — Formalized theorems in StarCone. (11 declarations; Adams & Fournier 1977; Nazarov 2006)

**Sources**: [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Adams & Fournier 1977](https://doi.org/10.1016/0022-247x(77)90173-1), *Cone conditions and properties of Sobolev spaces*; [Nazarov 2006](https://doi.org/10.1007/s10958-005-0508-1), *Hardy-Sobolev Inequalities in a Cone*


