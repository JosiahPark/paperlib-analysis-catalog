# Banach Holomorphic

Area `PaperLib.Analysis.BanachHolomorphic` of DeepMind's PaperLib: 7 modules, 142 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Analyticity` | 17 | Holomorphicity Implies Analyticity on Complex Banach Spaces |
| `CarathFinsler` | 15 | The Carathéodory--Reiffen Infinitesimal Finsler Metric |
| `CoefficientBounds` | 8 | Coefficient Bounds for Bounded Holomorphic Functions on the Unit Disc |
| `EarleHamilton` | 30 | Carathéodory--Reiffen Integrated Distance and the Earle--Hamilton Fixed-Point Theorem |
| `Gateaux` | 30 | Gâteaux Holomorphy, Cauchy--Taylor Estimates, and the Vitali Holomorphy Criterion |
| `RankOneSchwarz` | 19 | Homogeneous Taylor Functoriality, Rescaled Schwarz Estimates, and Rank-One Extremals |
| `Schwarz` | 23 | Banach-Space Schwarz Mappings, Schwarz--Pick Bounds, and Higher-Order Estimates |

### Holomorphicity Implies Analyticity on Complex Banach Spaces

`PaperLib.Analysis.BanachHolomorphic.Analyticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/Analyticity.lean) · 17 public theorems · 8 definitions · 958 lines

This module proves that complex differentiability on an open subset of an arbitrary complex normed space `E` (with NO `[FiniteDimensional]` and NO `[CompleteSpace E]` assumption on the domain) into a complex Banach space `F` implies analyticity and `C^ω` smoothness. It also provides the global open-unit-ball Taylor expansion, slice-to-Fréchet iterated derivative bridges, Taylor homogeneous polynomial API via `PaperLib.ContinuousHomogeneousPoly`, vanishing-order predicate `Complex.HasZeroOrderAt`, and unit-ball boundary-modulus rigidity.

**Main declarations**

- `DifferentiableOn.analyticAt_of_completeSpace`, `DifferentiableOn.analyticOnNhd_of_completeSpace`, `DifferentiableOn.contDiffOn_of_completeSpace`: Banach-space holomorphicity implies analyticity and `C^n` (`n : WithTop ℕ∞`) regularity without finite-dimensionality or domain completeness.
- `DifferentiableOn.iteratedDeriv_comp_smul_eq_iteratedFDeriv`, `DifferentiableOn.iteratedDeriv_smul_eq_iteratedFDeriv`, `DifferentiableOn.hasSum_iteratedFDeriv_ball`: slice-to-Fréchet iterated derivative formulas and global Taylor convergence on `Metric.ball (0 : E) 1`.
- `Complex.taylorHomogPoly`, `Complex.taylorHomogPoly_def`, `Complex.taylorHomogPoly_apply`, `Complex.taylorHomogPoly_smul`: the `k`-th Taylor homogeneous polynomial of `f` at `0` bundled as a `PaperLib.ContinuousHomogeneousPoly ℂ k E F`.
- `Complex.HasZeroOrderAt`, `Complex.hasZeroOrderAt_def`, `Complex.hasZeroOrderAt_iff`, `Complex.hasZeroOrderAt_id_one`, `Complex.not_hasZeroOrderAt_zero`, `Complex.exists_hasZeroOrderAt_of_nontrivial`: vanishing order `k` at `0` and witnesses.
- `Complex.eq_const_of_norm_eq_one_on_ball`, `Complex.iteratedFDeriv_eq_zero_of_norm_zero_eq_one`, `Complex.taylorHomogPoly_eq_zero_of_norm_zero_eq_one`: maximum-modulus constancy and vanishing of higher Taylor terms on `Metric.ball (0 : E) 1` when `‖f 0‖ = 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for equivalence of complex Fréchet differentiability and analyticity (power-series expansion) on complex normed and Banach spaces. (17 declarations; Lang 1993; Mujica 1991)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Lang 1993](https://doi.org/10.1007/978-1-4612-0897-6), *Real and Functional Analysis*; [Mujica 1991](https://doi.org/10.1090/s0002-9947-1991-1000146-2), *Linearization of Bounded Holomorphic Mappings on Banach Spaces*


### The Carathéodory--Reiffen Infinitesimal Finsler Metric

`PaperLib.Analysis.BanachHolomorphic.CarathFinsler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/CarathFinsler.lean) · 15 public theorems · 1 definitions · 543 lines

Flags: 1 formalization caveat

This module develops the Carathéodory--Reiffen infinitesimal Finsler seminorm `Complex.carathFinsler` on open subsets $D$ of a complex normed space $E$: \[ \alpha_D(x, v) = \sup \bigl\{ \|Dg(x) v\| \;\big|\; g \colon D \to \mathbb{B}_{\mathbb{C}}(0, 1) \text{ complex differentiable on } D \bigr\}. \]

**Main declarations**

- `Complex.carathFinsler`, `Complex.carathFinsler_def`, `Complex.carathFinsler_nonneg`, `Complex.carathFinsler_zero`, `Complex.carathFinsler_bddAbove`.
- `Complex.carathFinsler_le_of_ball_subset`, `Complex.carathFinsler_le_of_isOpen`, `Complex.le_carathFinsler_of_isBounded`: upper and lower Euclidean equivalence bounds.
- `Complex.carathFinsler_smul`, `Complex.carathFinsler_neg`, `Complex.carathFinsler_add_le`, `Complex.abs_carathFinsler_sub_le_right`: seminorm axioms in the tangent vector.
- `Complex.abs_carathFinsler_sub_le_of_ball`, `Complex.continuousOn_carathFinsler`: local Lipschitz continuity in the base point and joint continuity on $D \times E$.
- `Complex.carathFinsler_comp_le`: Schwarz--Pick non-expansiveness under holomorphic maps.
- `Complex.carathFinsler_fderiv_le_of_ball_subset`: Earle--Hamilton infinitesimal contraction when $B_E(f(x), \delta) \subseteq D$ for all $x \in D$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Carathéodory–Reiffen infinitesimal Finsler seminorm on open subsets of complex normed spaces. (15 declarations; Jarnicki & Pflug 2013; Earle & Hamilton 1970)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Jarnicki & Pflug 2013](https://doi.org/10.1515/9783110253863), *Invariant Distances and Metrics in Complex Analysis*; [Earle & Hamilton 1970](https://doi.org/10.1090/pspum/016/0266009), *A fixed point theorem for holomorphic mappings*


### Coefficient Bounds for Bounded Holomorphic Functions on the Unit Disc

`PaperLib.Analysis.BanachHolomorphic.CoefficientBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/CoefficientBounds.lean) · 8 public theorems · 3 definitions · 1,389 lines

Develops finite Toeplitz adjoint Parseval bounds and sharp Taylor coefficient inequalities for holomorphic maps from the open unit disc `Metric.ball (0 : ℂ) 1` into `Metric.closedBall (0 : ℂ) 1`.

**Main declarations**

- `Complex.sum_norm_sq_toeplitzAdjoint_le`: finite Toeplitz adjoint Parseval inequality `∑ r, ‖∑ c ∈ Finset.Ici r, starRingEnd ℂ (a (c - r)) * w c‖^2 ≤ ∑ c, ‖w c‖^2` for bounded holomorphic functions on `Metric.ball (0 : ℂ) 1`.
- `Complex.norm_taylorCoeff_odd_add_sum_sq_le_one`, `Complex.norm_taylorCoeff_even_add_sum_sq_le_one`: Ponnusamy–Vijayakumar–Wirths (`[PVW]`) odd and even Taylor coefficient inequalities.
- `Complex.norm_taylorCoeff_le_one_sub_sq`: Wiener's sharp coefficient inequality `‖a_n‖ ≤ 1 - ‖f 0‖^2` (`1 ≤ n`).
- `Complex.summable_norm_taylorCoeff_mul_pow`, `Complex.summable_norm_taylorCoeff_sq_mul_pow`, `Complex.tsum_norm_taylorCoeff_mul_pow_add_le`: Liu–Liu–Ponnusamy (`[LLP2021]`) weighted tail inequality and series summability on `0 ≤ r < 1`.
- `Complex.tsum_norm_taylorCoeff_moebius_eq`: concrete sharpness witness attaining equality at `N = 1` for the Möbius automorphism `z ↦ (b + z) / (1 + b * z)` (`0 ≤ b < 1`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for finite Toeplitz adjoint Parseval bounds and sharp Taylor coefficient inequalities for bounded holomorphic functions on the unit disc. (8 declarations; Liu, Liu & Ponnusamy 2021; Anderson, Dritschel & Rovnyak 2007)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Liu, Liu & Ponnusamy 2021](https://doi.org/10.1016/j.bulsci.2021.103054), *Refined Bohr inequality for bounded analytic functions*; [Anderson, Dritschel & Rovnyak 2007](https://doi.org/10.1007/bf03321692), *Schwarz-Pick Inequalities for the Schur-Agler Class on the Polydisk and Unit Ball*


### Carathéodory--Reiffen Integrated Distance and the Earle--Hamilton Fixed-Point Theorem

`PaperLib.Analysis.BanachHolomorphic.EarleHamilton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/EarleHamilton.lean) · 30 public theorems · 6 definitions · 1,160 lines

Flags: 2 formalization caveats

This module develops the Carathéodory--Reiffen integrated pseudometric and metric on open bounded connected subsets of a complex Banach space, and proves the Earle--Hamilton holomorphic fixed-point theorem:

1. **Smooth cubic-plateau concatenation and Carathéodory--Reiffen distance (`Complex.carathLength`, `Complex.carathEDist`, `Complex.carathDist`)**: integrating `Complex.carathFinsler` along $C^1$ curves in $D$ on $[0, 1]$ yields an invariant metric `Complex.carathDist D` on $D$ via cubic-plateau smooth concatenation (`Complex.cubicPlateau`), equivalent to the Euclidean metric from below (`dist x y ≤ (Metric.diam D + 1) * carathDist D x y`) and controlled locally from above (`carathDist D x y ≤ (2 / r) * dist x y`).
2. **Earle--Hamilton fixed-point theorem (`Complex.existsUnique_fixedPoint_earleHamilton`, `Complex.tendsto_iterate_earleHamilton`, `Complex.dist_iterate_fixedPoint_le_earleHamilton`)**: if $D$ is a nonempty open bounded connected subset of a complex Banach space $E$ and $f : E \to E$ is holomorphic on $D$ with $\exists \delta > 0,\; \forall x \in D,\; B_E(f(x), \delta) \subseteq D$, then $f$ has a unique fixed point $x_* \in D$, and $f^n(y_0) \to x_*$ geometrically from every $y_0 \in D$.
3. **Active examples and sharpness witnesses**: an explicit nonlinear holomorphic strict self-map of the unit ball on any nontrivial complex Banach space with fixed point $(2 - \sqrt{3}) u$, a counterexample showing necessity of the strict-inclusion radius $\delta > 0$ (`id`), and a unit-disc Möbius witness showing that `MapsTo f D D` alone need not have a fixed point.

**Main declarations**

- `Complex.carathLength`, `Complex.carathEDist`, `Complex.carathDist`, `Complex.intervalIntegrable_carathFinsler_deriv`, `Complex.carathEDist_lt_top`, `Complex.carathDist_triangle`, `Complex.dist_le_diam_add_one_mul_carathDist`, `Complex.carathDist_le_two_div_mul_dist_of_ball_subset`, `Complex.carathDist_comp_le`, `Complex.carathDist_le_of_ball_subset`.
- `Complex.existsUnique_fixedPoint_earleHamilton`, `Complex.tendsto_iterate_earleHamilton`, `Complex.existsUnique_fixedPoint_and_tendsto_earleHamilton`, `Complex.dist_iterate_fixedPoint_le_earleHamilton`.
- `Complex.exists_earleHamilton_quadratic_ball_witness`, `Complex.not_existsUnique_fixedPoint_id_unitBall`, `Complex.moebiusUnitDiscShift_mapsTo_and_no_fixedPoint`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Carathéodory–Reiffen integrated distance and the Earle–Hamilton holomorphic fixed-point theorem on complex Banach spaces. (30 declarations; Earle & Hamilton 1970; Jarnicki & Pflug 2013; Kapeluszny, Kuczumow & Reich 1999)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Earle & Hamilton 1970](https://doi.org/10.1090/pspum/016/0266009), *A fixed point theorem for holomorphic mappings*; [Jarnicki & Pflug 2013](https://doi.org/10.1515/9783110253863), *Invariant Distances and Metrics in Complex Analysis*; [Kapeluszny, Kuczumow & Reich 1999](https://doi.org/10.1006/aima.1998.1786), *The Denjoy–Wolff Theorem in the Open Unit Ball of a Strictly Convex Banach Space*


### Gâteaux Holomorphy, Cauchy--Taylor Estimates, and the Vitali Holomorphy Criterion

`PaperLib.Analysis.BanachHolomorphic.Gateaux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/Gateaux.lean) · 30 public theorems · 3 definitions · 809 lines

This module develops Gâteaux holomorphy for mappings $f : E \to F$ between complex normed spaces:

1. **Gâteaux holomorphy and directional derivatives (`Complex.IsGateauxHolomorphicOn`, `Complex.gateauxDeriv`)**: complex differentiability along every affine line $z \mapsto x + z h$ at $z = 0$ on an open domain $U \subseteq E$, together with homogeneity $D_G f(x)(c h) = c\,D_G f(x)(h)$ and slice differentiation formulas.
2. **Cauchy and Taylor estimates (`Complex.IsGateauxHolomorphicOn.norm_gateauxDeriv_le`, `Complex.IsGateauxHolomorphicOn.norm_sub_sub_gateauxDeriv_le`)**: reducing to $1$-dimensional scalar slices via Hahn--Banach duality yields the sharp estimates $\|D_G f(x_0)(h)\| \le (M / r) \|h\|$ and $\|f(x_0 + h) - f(x_0) - D_G f(x_0)(h)\| \le \frac{M}{r(r - \|h\|)} \|h\|^2$ whenever $\|f\| \le M$ on $B_E(x_0, r) \subseteq U$ (with no completeness assumption on $F$).
3. **Local norm-boundedness upgrades Gâteaux holomorphy to Fréchet holomorphy (`Complex.IsLocallyNormBoundedOn`, `Complex.IsGateauxHolomorphicOn.differentiableOn_of_locallyNormBounded`, `Complex.gateauxDeriv_eq_fderiv`)**: local norm-boundedness and the Taylor estimate imply continuity of $f$ on $U$; Osgood's lemma on $2$-dimensional polydiscs composed with dual functionals yields additivity of $D_G f(x_0)$, and the Cauchy--Taylor estimates produce Fréchet differentiability on $U$.
4. **Vitali holomorphy criterion (`Complex.differentiableOn_of_tendsto_isGateauxHolomorphicOn`)**: a pointwise convergent, locally uniformly bounded sequence of Gâteaux holomorphic maps into a complex Banach space converges to a Fréchet holomorphic map on $U$.

**Main declarations**

- `Complex.IsGateauxHolomorphicOn`, `Complex.isGateauxHolomorphicOn_def`, `Complex.isGateauxHolomorphicOn_iff`, `Complex.IsGateauxHolomorphicOn.isOpen`, `Complex.IsGateauxHolomorphicOn.differentiableAt_slice`, `Complex.IsGateauxHolomorphicOn.differentiableOn_slice`, `Complex.IsGateauxHolomorphicOn.mono`, `Complex.IsGateauxHolomorphicOn.congr`, `DifferentiableOn.isGateauxHolomorphicOn`, `LinearMap.isGateauxHolomorphicOn`.
- `Complex.gateauxDeriv`, `Complex.gateauxDeriv_def`, `Complex.gateauxDeriv_zero`, `Complex.IsGateauxHolomorphicOn.hasDerivAt_slice`, `Complex.IsGateauxHolomorphicOn.hasDerivAt_slice_of_mem`, `Complex.IsGateauxHolomorphicOn.gateauxDeriv_smul`, `Complex.gateauxDeriv_eq_fderiv`.
- `Complex.IsGateauxHolomorphicOn.norm_gateauxDeriv_le`, `Complex.IsGateauxHolomorphicOn.norm_sub_sub_gateauxDeriv_le`.
- `Complex.IsLocallyNormBoundedOn`, `Complex.isLocallyNormBoundedOn_def`, `Complex.isLocallyNormBoundedOn_iff`, `Complex.IsLocallyNormBoundedOn.mono`, `Complex.IsLocallyNormBoundedOn.of_forall_norm_le`, `ContinuousOn.isLocallyNormBoundedOn`, `Complex.IsGateauxHolomorphicOn.continuousOn_of_locallyNormBounded`, `Complex.IsGateauxHolomorphicOn.gateauxDeriv_add_of_locallyNormBounded`, `Complex.IsGateauxHolomorphicOn.differentiableOn_of_locallyNormBounded`, `Complex.IsGateauxHolomorphicOn.gateauxDeriv_eq_fderiv_of_locallyNormBounded`, `Complex.differentiableOn_iff_isGateauxHolomorphicOn_and_isLocallyNormBoundedOn`.
- `Complex.differentiableOn_of_tendsto_isGateauxHolomorphicOn`, `Complex.isGateauxHolomorphicOn_of_tendsto_isGateauxHolomorphicOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Gâteaux holomorphy, directional derivatives, Cauchy–Taylor estimates, and Vitali-type holomorphy criteria on complex normed spaces. (30 declarations; Yosida 1965; Mujica 1991)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Mujica 1991](https://doi.org/10.1090/s0002-9947-1991-1000146-2), *Linearization of Bounded Holomorphic Mappings on Banach Spaces*


### Homogeneous Taylor Functoriality, Rescaled Schwarz Estimates, and Rank-One Extremals

`PaperLib.Analysis.BanachHolomorphic.RankOneSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/RankOneSchwarz.lean) · 19 public theorems · 1 definitions · 406 lines

Extends `PaperLib.Analysis.BanachHolomorphic.Analyticity` and `PaperLib.Analysis.BanachHolomorphic.Schwarz` with:

1. Linear pre- and post-composition functoriality (`taylorHomogPoly_comp_clm`, `clm_comp_taylorHomogPoly`, `taylorHomogPoly_compCLM`, `taylorHomogPoly_apply_pi`), slice differentiation (`taylorHomogPoly_eq_iteratedDeriv_slice`), and global Taylor convergence on open balls of arbitrary radius `R > 0` (`hasSum_taylorHomogPoly_ball`) for `Complex.taylorHomogPoly`.
2. Closed-unit-ball Schwarz–Pick sharpness across `[0, 1]` without assuming domain nontriviality (`exists_mapsTo_closedBall_norm_zero_eq_and_norm_eq`), and general-bound `M ≥ 0` Graham–Kohr higher-order Schwarz estimates (`norm_le_mul_norm_pow_of_iteratedFDeriv_eq_zero`).
3. Constructive rank-one higher-order Schwarz self-maps `Complex.rankOneSchwarzMap l k` (`z ↦ (l z) ^ (k - 1) • z`), bridging to `Complex.IsBanachSchwarzMap`, `Complex.HasZeroOrderAt`, and radial sharpness `exists_rankOneSchwarzMap_eq_norm_pow`.

**Main declarations**

- `Complex.taylorHomogPoly_zero_degree`, `Complex.taylorHomogPoly_comp_clm`, `Complex.clm_comp_taylorHomogPoly`, `Complex.taylorHomogPoly_compCLM`, `Complex.taylorHomogPoly_apply_pi`, `Complex.taylorHomogPoly_eq_iteratedDeriv_slice`, `Complex.hasSum_taylorHomogPoly_ball`.
- `Complex.exists_mapsTo_closedBall_norm_zero_eq_and_norm_eq`, `Complex.norm_le_mul_norm_pow_of_iteratedFDeriv_eq_zero`.
- `Complex.rankOneSchwarzMap`, `Complex.rankOneSchwarzMap_def`, `Complex.rankOneSchwarzMap_apply`, `Complex.rankOneSchwarzMap_zero`, `Complex.differentiable_rankOneSchwarzMap`, `Complex.mapsTo_ball_rankOneSchwarzMap`, `Complex.isBanachSchwarzMap_rankOneSchwarzMap`, `Complex.iteratedFDeriv_rankOneSchwarzMap_zero_eq_zero`, `Complex.hasZeroOrderAt_rankOneSchwarzMap`, `Complex.rankOneSchwarzMap_real_smul`, `Complex.exists_rankOneSchwarzMap_eq_norm_pow`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for homogeneous Taylor polynomial functoriality, rescaled Schwarz estimates, and rank-one extremals on complex Banach spaces. (19 declarations; Chen & Liu 2010; Anderson, Dritschel & Rovnyak 2007; Liu & Chen 2010)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Chen & Liu 2010](https://doi.org/10.1007/s10114-010-7487-y), *Schwarz-Pick estimates for bounded holomorphic functions in the unit ball of C^n*; [Anderson, Dritschel & Rovnyak 2007](https://doi.org/10.1007/bf03321692), *Schwarz-Pick Inequalities for the Schur-Agler Class on the Polydisk and Unit Ball*; [Liu & Chen 2010](https://doi.org/10.1007/s11425-009-0205-5), *Schwarz-Pick estimates for positive real part holomorphic functions on unit ball and polydisc*


### Banach-Space Schwarz Mappings, Schwarz--Pick Bounds, and Higher-Order Estimates

`PaperLib.Analysis.BanachHolomorphic.Schwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachHolomorphic/Schwarz.lean) · 23 public theorems · 1 definitions · 876 lines

This module develops Schwarz-type inequalities on the open unit ball `Metric.ball (0 : E) 1` of arbitrary complex normed and Banach spaces: the Banach Schwarz class `Complex.IsBanachSchwarzMap`, the sharp Banach Schwarz--Pick inequality (`[CHPV]`), the higher-order Banach Schwarz lemma for mappings vanishing to order `k` at the origin (`[GK2003]`), Ruscheweyh's higher-order Schwarz--Pick inequality (`[R1985]`, `[DP2008]`) on the unit disc, and its diagonal Fréchet derivative corollaries on complex normed spaces.

**Main declarations**

- `Complex.IsBanachSchwarzMap`, `Complex.isBanachSchwarzMap_def`, `Complex.isBanachSchwarzMap_iff`, `Complex.IsBanachSchwarzMap.differentiableOn`, `Complex.IsBanachSchwarzMap.mapsTo`, `Complex.IsBanachSchwarzMap.map_zero`, `Complex.IsBanachSchwarzMap.congr`, `Complex.IsBanachSchwarzMap.comp`, `Complex.isBanachSchwarzMap_id`, `Complex.isBanachSchwarzMap_zero`, `Complex.isBanachSchwarzMap_iff_isSchwarzMap`: holomorphic unit-ball self-maps fixing the origin between complex normed spaces.
- `Complex.add_div_one_add_mul_le_of_le_left`, `Complex.add_div_one_add_mul_le_of_le_right`, `Complex.norm_le_add_norm_zero_div_one_add_mul`, `Complex.exists_mapsTo_ball_norm_zero_eq_and_norm_eq`: monotonicity of `(a + r) / (1 + a * r)` and the sharp Banach Schwarz--Pick estimate.
- `Complex.norm_le_norm_pow_of_iteratedFDeriv_eq_zero`, `Complex.IsBanachSchwarzMap.norm_le_pow_of_hasZeroOrderAt`, `Complex.isBanachSchwarzMap_and_hasZeroOrderAt_id`, `Complex.exists_isBanachSchwarzMap_and_hasZeroOrderAt`: higher-order Banach Schwarz inequality `‖μ z‖ ≤ ‖z‖ ^ k` and nontrivial-space witnesses.
- `Complex.norm_iteratedDeriv_div_factorial_le_of_mapsTo_ball`, `Complex.norm_iteratedDeriv_le_of_mapsTo_ball`, `Complex.norm_iteratedFDeriv_diag_le_of_mapsTo_ball`, `Complex.norm_fderiv_diag_le_of_mapsTo_ball`, `Complex.norm_iteratedFDeriv_two_diag_le_of_mapsTo_ball`: Ruscheweyh higher-order Schwarz--Pick inequality and Banach slice Fréchet bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Banach-space Schwarz mappings, Schwarz–Pick inequalities, and higher-order derivative bounds on the open unit ball. (23 declarations; Chen & Liu 2010; Anderson, Dritschel & Rovnyak 2007; Liu & Chen 2010)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Chen & Liu 2010](https://doi.org/10.1007/s10114-010-7487-y), *Schwarz-Pick estimates for bounded holomorphic functions in the unit ball of C^n*; [Anderson, Dritschel & Rovnyak 2007](https://doi.org/10.1007/bf03321692), *Schwarz-Pick Inequalities for the Schur-Agler Class on the Polydisk and Unit Ball*; [Liu & Chen 2010](https://doi.org/10.1007/s11425-009-0205-5), *Schwarz-Pick estimates for positive real part holomorphic functions on unit ball and polydisc*


