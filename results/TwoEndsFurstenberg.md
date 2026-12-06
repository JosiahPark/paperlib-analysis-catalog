# Two Ends Furstenberg

Area `PaperLib.Analysis.TwoEndsFurstenberg` of DeepMind's PaperLib: 11 modules, 342 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BushIncidence` | 31 | Discretized Two-Ends and Córdoba $L^2$ Furstenberg Incidence Bounds |
| `Frostman` | 26 | Frostman Measures, Mass Distribution Principle, and Riesz Energy Bounds |
| `FuRenGaussian` | 34 | Planar Slope-Rotated Gaussian Integrals and Katz–Tao Shell Summation |
| `FuRenIncidence` | 8 | Fu–Ren Dual Line Corollaries, Base Case, and Sharpness Witnesses |
| `FurstenbergSet` | 38 | Continuum $(s, t)$-Furstenberg Sets and Bush Dimension Bounds |
| `HighLow` | 1 | High-Low Gaussian Fourier Proof of Fu–Ren Planar Point–Tube Incidence |
| `PlanarSlopeProjection` | 59 | Planar Slope Projections, Frostman--Ahlfors Bridges, and Projection Sharpness Witnesses |
| `SlopeLineIncidence` | 29 | Planar Slope-Intercept Lines, Tube Incidences, and Katz–Tao Stability Bridges |
| `TubeGeometry` | 49 | Tube Geometry, Projective Sine Pseudometric, and Spherical Cap Packing |
| `TwoEnds` | 56 | Discretized Non-Concentration and the Two-Ends Condition |
| `WavePackets` | 11 | Fourier Wave Packets and Annulus $L^2$ Bounds for Fu–Ren Incidence |

### Discretized Two-Ends and Córdoba $L^2$ Furstenberg Incidence Bounds

`PaperLib.Analysis.TwoEndsFurstenberg.BushIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/BushIncidence.lean) · 31 public theorems · 1 definitions · 972 lines

This module develops discretized incidence bounds for families of $(\rho, \eta)$-two-ends and Katz–Tao tube shadings in real inner product spaces. Given a finite point set $P \subseteq E$, a finite index set $I$, unit directions $v_i$, basepoints $p_i$, and shadings $S_i \subseteq P \cap T_\delta(p_i, v_i)$ of cardinality at least $M$, the bush `Metric.tubeBush I S x` records the active indices whose shading contains $x$.

**Main declarations**

- `Metric.tubeBush`: the bush $\{i \in I : x \in S_i\}$ of active indices whose shading contains $x$.
- `Metric.sum_ncard_eq_sum_ncard_tubeBush`, `Metric.sum_sq_ncard_tubeBush_eq_sum_ncard_inter`, `Metric.sq_sum_ncard_le_ncard_mul_sum_inter`, `Metric.sq_card_mul_le_ncard_mul_sum_inter`: first- and second-moment bush incidence identities and Cauchy–Schwarz $L^2$ multiplicity bounds.
- `Metric.bush_ncard_mul_le_of_cone_cap`, `Metric.bush_ncard_mul_le_ncard`, `Metric.pairwiseDisjoint_diff_closedBall_of_lt_dirSine`, `Metric.bush_ncard_mul_le_of_lt_dirSine`, `Metric.bush_ncard_mul_le_ncard_of_lt_dirSine`: single-point bush multiplicity bounds and exterior arm disjointness under two-ends shading.
- `Metric.twoEnds_furstenberg_master_bound`, `Metric.bush_cone_cap_ncard_le_of_pairwise_le_dist`, `Metric.bush_cone_cap_ncard_le`, `Metric.twoEnds_furstenberg_euclidean_bound_of_pairwise_le_dist`, `Metric.twoEnds_furstenberg_euclidean_bound`, `Metric.twoEnds_furstenberg_planar_bound_of_pairwise_le_dist`, `Metric.twoEnds_furstenberg_planar_bound`, `Metric.twoEnds_furstenberg_katzTao_directions`: discretized two-ends Furstenberg incidence bounds in general Hilbert spaces, finite-dimensional Euclidean spaces, the plane, and Katz–Tao direction families.
- `Metric.isBounded_inter_closedTube`, `Metric.diam_inter_closedTube_le`, `Metric.diam_le_of_subset_inter_closedTube`, `Metric.ncard_le_of_isKatzTaoSet_subset_inter_closedTube_of_nonempty`, `Metric.ncard_le_of_isKatzTaoSet_subset_inter_closedTube`, `Metric.ncard_inter_le_of_isKatzTaoSet_closedTube`: diameter and Katz–Tao cardinality bounds for transverse intersections of closed $\delta$-tubes.
- `Metric.exists_planar_twoEnds_furstenberg_configuration`, `Metric.counterexample_without_twoEnds_of_lt`, `Metric.exists_counterexample_without_twoEnds`: nontrivial planar two-ends configuration and counterexample family failing without the two-ends hypothesis.

**Literature-linked results**

- *theorem, exact match* — Discretized two-ends bush lower bounds and Córdoba L² point-tube incidence estimates for Katz-Tao tube shadings. (31 declarations; Wolff 1995; Córdoba 1977; Molter & Rela 2011)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Molter & Rela 2011](https://doi.org/10.1090/s0002-9939-2011-11111-0), *Furstenberg sets for a fractal set of directions*


### Frostman Measures, Mass Distribution Principle, and Riesz Energy Bounds

`PaperLib.Analysis.TwoEndsFurstenberg.Frostman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/Frostman.lean) · 26 public theorems · 1 definitions · 544 lines

A measure `μ` on an extended pseudo-metric measurable space `X` is an `(s, C, r₀)`-Frostman measure (`MeasureTheory.IsFrostmanMeasure`) if `0 < r₀`, `C ≠ ⊤`, and every metric closed ball `Metric.closedEBall x r` of radius `r ≤ r₀` satisfies `μ (Metric.closedEBall x r) ≤ C * r ^ s`.

**Main declarations**

- `MeasureTheory.IsFrostmanMeasure`: predicate asserting that `μ` satisfies the `(s, C, r₀)` ball-growth bound `μ (Metric.closedEBall x r) ≤ C * r ^ s` for all `x : X` and `r ≤ r₀` with `0 < r₀` and `C ≠ ⊤`.
- `MeasureTheory.isFrostmanMeasure_zero`, `MeasureTheory.IsFrostmanMeasure.mono_const`, `MeasureTheory.IsFrostmanMeasure.anti_radius`, `MeasureTheory.IsFrostmanMeasure.restrict`, `MeasureTheory.IsFrostmanMeasure.smul`, `MeasureTheory.isFrostmanMeasure_of_closedBall_le`: closure properties and metric-space `Metric.closedBall` constructor for Frostman measures.
- `MeasureTheory.IsFrostmanMeasure.ediam_bound`, `MeasureTheory.IsFrostmanMeasure.measure_le_mul_hausdorffMeasure`, `MeasureTheory.IsFrostmanMeasure.measure_le_mul_hausdorffMeasure_of_secondCountable`, `MeasureTheory.IsFrostmanMeasure.hausdorffMeasure_ne_zero`, `MeasureTheory.IsFrostmanMeasure.ofReal_le_dimH`: diameter bound, mass distribution inequalities, and resulting Hausdorff measure non-vanishing and Hausdorff dimension lower bounds.
- `MeasureTheory.IsFrostmanMeasure.measure_le_externalCoveringNumber_mul`, `MeasureTheory.IsFrostmanMeasure.measure_le_coveringNumber_mul`: covering-number lower bounds for sets carrying Frostman mass.
- `MeasureTheory.hausdorffMeasure_ne_zero_of_lintegral_edist_rpow_lt_top`, `MeasureTheory.ofReal_le_dimH_of_lintegral_edist_rpow_lt_top`: Riesz `s`-energy criteria ensuring positive `s`-dimensional Hausdorff measure and `ENNReal.ofReal s ≤ dimH F` on general Borel extended metric spaces.
- `MeasureTheory.isFrostmanMeasure_volume_restrict_Icc`, `MeasureTheory.volume_restrict_Icc_ne_zero`, `MeasureTheory.not_isFrostmanMeasure_dirac_one`, `MeasureTheory.exists_isFrostmanMeasure_real`, `MeasureTheory.exists_not_isFrostmanMeasure_real`: nontrivial positive and negative Frostman measure witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, scaling, mass distribution Hausdorff-dimension lower bounds, and Riesz s-energy bounds for Frostman measures. (26 declarations; Howroyd 1995; Marstrand 1954)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Howroyd 1995](https://doi.org/10.1112/plms/s3-70.3.581), *On Dimension and on the Existence of Sets of Finite Positive Hausdorff Measure*; [Marstrand 1954](https://doi.org/10.1112/plms/s3-4.1.257), *Some Fundamental Geometrical Properties of Plane Sets of Fractional Dimensions*


### Planar Slope-Rotated Gaussian Integrals and Katz–Tao Shell Summation

`PaperLib.Analysis.TwoEndsFurstenberg.FuRenGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/FuRenGaussian.lean) · 34 public theorems · 6 definitions · 798 lines

This module collects the planar Euclidean coordinate rotations, exact 2D positive-definite Gaussian Fourier integral formulas, Katz–Tao Gaussian shell-summation estimates, and angular Gaussian weight bounds used in the standard Lean axioms high-low $L^2$ proof of the Fu–Ren planar point–tube incidence theorem.

**Main declarations**

- `Metric.planePairEquiv`, `Metric.slopeRot`, `Metric.slopeU`, `Metric.slopeV`, `Metric.slopeBase`: planar volume-preserving coordinate identification and slope-aligned orthonormal frames.
- `Metric.integrable_cexp_quad2d`, `Metric.integral_cexp_quad2d`: integrability and exact value of the 2D positive-definite real-quadratic Gaussian integral with purely imaginary linear phase.
- `Metric.sum_exp_neg_div_sq_le_of_isKatzTaoSet`: shell summation of a Gaussian kernel over a Katz–Tao $(\eta, d, K)$-set in $\mathbb{R}^2$ for $d \le 2$.
- `Metric.sum_exp_slopeBin_weight_le`: uniform $O(1)$ bound on the sum of angular Gaussian weights over $2\lceil \rho \rceil$ slope bins on $\{\|\xi\| \ge \rho\}$.

**Literature-linked results**

- *theorem, exact match* — Exact 2D positive-definite Gaussian Fourier integral formulas, Katz-Tao Gaussian shell summation, and angular weight bounds for the high-low proof of Fu-Ren incidence. (34 declarations; Fu & Ren 2024; Guth, Solomon & Wang 2019)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Fu & Ren 2024](https://doi.org/10.4171/jfg/143), *Incidence estimates for α-dimensional tubes and β-dimensional balls in ℝ²*; [Guth, Solomon & Wang 2019](https://doi.org/10.1007/s00039-019-00519-y), *Incidence Estimates for Well Spaced Tubes*


### Fu–Ren Dual Line Corollaries, Base Case, and Sharpness Witnesses

`PaperLib.Analysis.TwoEndsFurstenberg.FuRenIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/FuRenIncidence.lean) · 8 public theorems · 2 definitions · 854 lines

This module re-exports the unconditional under standard Lean axioms Fu–Ren (2024, Theorem 1.5) planar point–tube incidence theorem `Metric.fuRen_planar_tube_incidence` from `PaperLib.Analysis.TwoEndsFurstenberg.HighLow`, derives its rescaled ball and dual inner-product line incidence corollaries for $0 \le d \le 2$, and records base-case and sharpness witnesses ($d = 0$ incidence bound, necessity of the Katz–Tao condition, and sharpness of `Metric.fuRenExp 2 = 1 / 3` on a planar $\eta$-grid).

**Main declarations**

- `Metric.fuRen_planar_tube_incidence_ball`, `Metric.fuRen_dual_line_incidence`, `Metric.fuRen_dual_line_incidence_self`: rescaling and dual inner-product $\eta$-neighborhood incidence corollaries for $0 \le d \le 2$.
- `Metric.fuRen_planar_tube_incidence_zero`: $d = 0$ base case showing that the Fu–Ren incidence bound holds at $d = 0$ with constant $C = 1$ for every $\varepsilon > 0$.
- `Metric.not_fuRen_planar_tube_incidence_two_of_neg`: negative witness refuting the Fu–Ren bound at $d = 2$ for every $\varepsilon < 0$.
- `Metric.not_fuRen_bound_without_katzTao`, `Metric.fuRenExp_two_sharp`, `Metric.fuRenExp_two_joint_sharp`: necessity of the Katz–Tao hypothesis and sharpness of `Metric.fuRenExp 2 = 1 / 3` on a planar $\eta$-grid.

**Literature-linked results**

- *theorem, close match* — Rescaled closed-ball and dual inner-product line incidence corollaries, base cases, and sharpness witnesses for planar point-tube incidence bounds. (8 declarations; Guth, Solomon & Wang 2019; Córdoba 1977; Wolff 1995)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Guth, Solomon & Wang 2019](https://doi.org/10.1007/s00039-019-00519-y), *Incidence Estimates for Well Spaced Tubes*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*


### Continuum $(s, t)$-Furstenberg Sets and Bush Dimension Bounds

`PaperLib.Analysis.TwoEndsFurstenberg.FurstenbergSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/FurstenbergSet.lean) · 38 public theorems · 2 definitions · 918 lines

This module develops the continuum theory of directional $(s, t)$-Furstenberg sets and centered bush $(s, t)$-Furstenberg sets in real inner product spaces $E$ (`s, t : ℝ≥0∞`), establishing parameter monotonicity, affine-isometric invariances, sharp line and sphere Hausdorff dimension formulas, the continuum radial bush dimension lower bound $\max(s, t) \le \dim_{\mathrm{H}}(F)$ for $s > 0$ (together with sharpness at $s = 0$), and domain-authentic positive and negative witnesses in finite-dimensional Euclidean spaces.

**Main declarations**

- `MeasureTheory.IsFurstenbergSet`: subset $F \subseteq E$ admitting a nonempty direction set $\Omega \subseteq S(0, 1)$ with $t \le \dim_{\mathrm{H}}(\Omega)$ such that every $v \in \Omega$ has a line $\ell(p, v)$ satisfying $s \le \dim_{\mathrm{H}}(F \cap \ell(p, v))$.
- `MeasureTheory.IsBushFurstenbergSet`: bush $(s, t)$-Furstenberg set centered at $z \in E$, where every line $\ell(z, v)$ ($v \in \Omega$) passes through the common center $z$.
- `MeasureTheory.IsBushFurstenbergSet.isFurstenbergSet`, `MeasureTheory.IsFurstenbergSet.mono`, `MeasureTheory.IsBushFurstenbergSet.mono`, `MeasureTheory.isFurstenbergSet_image_add_right_iff`, `MeasureTheory.isBushFurstenbergSet_image_add_right_iff`, `MeasureTheory.isFurstenbergSet_image_smul_iff`, `MeasureTheory.isBushFurstenbergSet_image_smul_iff`, `LinearIsometryEquiv.isFurstenbergSet_image_iff`, `LinearIsometryEquiv.isBushFurstenbergSet_image_iff`: bush-to-directional implication, monotonicity in $F$ and antitonicity in $(s, t)$, and invariance under translations, nonzero scalar dilations, and linear isometric equivalences.
- `MeasureTheory.dimH_lineThrough`, `MeasureTheory.IsFurstenbergSet.le_dimH`, `MeasureTheory.IsFurstenbergSet.le_one`, `MeasureTheory.dimH_unitSphere_le`, `MeasureTheory.dimH_sphere_eq`, `MeasureTheory.IsFurstenbergSet.one_le_finrank`, `MeasureTheory.IsFurstenbergSet.le_finrank_sub_one`: Hausdorff dimension of affine lines and Euclidean spheres, and sharp parameter range bounds $s \le \min(\dim_{\mathrm{H}}(F), 1)$ and $t \le \mathrm{finrank}_{\mathbb{R}} E - 1$.
- `MeasureTheory.IsBushFurstenbergSet.max_le_dimH`, `MeasureTheory.isBushFurstenbergSet_singleton_zero_left`, `MeasureTheory.isBushFurstenbergSet_singleton_and_dimH_lt`: continuum radial bush bound $\max(s, t) \le \dim_{\mathrm{H}}(F)$ for $s > 0$ in arbitrary real inner product spaces, and singleton counterexample at $s = 0$.
- `MeasureTheory.isBushFurstenbergSet_closedBall`, `MeasureTheory.isFurstenbergSet_closedBall`, `MeasureTheory.isBushFurstenbergSet_lineThrough`, `MeasureTheory.isFurstenbergSet_lineThrough_zero`, `MeasureTheory.not_isFurstenbergSet_lineThrough_of_pos`, `MeasureTheory.not_isBushFurstenbergSet_lineThrough_of_pos`, `MeasureTheory.exists_isBushFurstenbergSet_euclideanSpace`, `MeasureTheory.exists_not_isFurstenbergSet_euclideanSpace`, `MeasureTheory.exists_not_isBushFurstenbergSet_euclideanSpace`: closed unit ball positive witness, single-line negative witnesses for $s > 0, t > 0$, and nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Parameter monotonicity, affine-isometric invariances, bush Hausdorff-dimension bounds, and sharp line/sphere examples for (s, t)-Furstenberg sets. (38 declarations; Wolff 1995; Molter & Rela 2011; Orponen & Shmerkin 2023)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Molter & Rela 2011](https://doi.org/10.1090/s0002-9939-2011-11111-0), *Furstenberg sets for a fractal set of directions*; [Orponen & Shmerkin 2023](https://doi.org/10.1215/00127094-2022-0103), *On the Hausdorff dimension of Furstenberg sets and orthogonal projections in the plane*


### High-Low Gaussian Fourier Proof of Fu–Ren Planar Point–Tube Incidence

`PaperLib.Analysis.TwoEndsFurstenberg.HighLow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/HighLow.lean) · 1 public theorems · 0 definitions · 1,043 lines

This module combines the wave-packet incidence lower bound, low-frequency bound, and dyadic annulus $L^2$ bounds from `PaperLib.Analysis.TwoEndsFurstenberg.WavePackets` with a dyadic frequency decomposition and threshold optimization to prove the Fu–Ren (2024, Theorem 1.5) planar point–tube incidence inequality for Katz–Tao $(\eta, d, K)$-sets in `EuclideanSpace ℝ (Fin 2)` with $d \le 2$ (in particular $1 < d \le 2$).

**Main declarations**

- `Metric.fuRen_planar_tube_incidence`: the Fu–Ren (2024, Theorem 1.5) planar point–tube incidence inequality on `Metric.closedBall 0 1` for $d \le 2$ and $\varepsilon > 0$.

**Literature-linked results**

- *theorem, exact match* — Unconditional high-low Gaussian Fourier proof of the Fu-Ren planar point-tube incidence estimate. (1 declaration; Fu & Ren 2024; Guth, Solomon & Wang 2019)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Fu & Ren 2024](https://doi.org/10.4171/jfg/143), *Incidence estimates for α-dimensional tubes and β-dimensional balls in ℝ²*; [Guth, Solomon & Wang 2019](https://doi.org/10.1007/s00039-019-00519-y), *Incidence Estimates for Well Spaced Tubes*


### Planar Slope Projections, Frostman--Ahlfors Bridges, and Projection Sharpness Witnesses

`PaperLib.Analysis.TwoEndsFurstenberg.PlanarSlopeProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/PlanarSlopeProjection.lean) · 59 public theorems · 7 definitions · 1,459 lines

Standard Lean axioms for discretized planar projection theorems in `EuclideanSpace ℝ (Fin 2)`:

- **Planar slope projections and the Kaufman exponent**:
- `Metric.planarSlopeProj`: the planar slope-projection functional $\pi_\theta(x_0, x_1) = x_0 + \theta x_1$ on `EuclideanSpace ℝ (Fin 2)`, with continuity, measurability, $\sqrt{1 + \theta^2}$-Lipschitz continuity, and anisotropic scaling `Metric.planarAnisotropicScale` / `Metric.planarAnisotropicScaleHomeomorph`.
- `Metric.kaufmanProjDim`: the sharp Kaufman--Marstrand--Ren--Wang projection exponent $d_{\mathrm{K}}(s, \tau) = \min((s + \tau) / 2, \min(s, 1))$ with positivity and regime identities.
- `Metric.externalCoveringNumber_smul_eq` and `Metric.coveringNumber_smul_eq`: exact dilation invariance of external and internal covering numbers on real seminormed spaces.
- **Frostman and Ahlfors regularity bridges**:
- `MeasureTheory.measure_closedBall_le_of_measure_ball_le`, `MeasureTheory.isFrostmanMeasure_of_closedBall_le_on`, `MeasureTheory.isFrostmanMeasure_of_support_subset`, and `MeasureTheory.IsFrostmanMeasure.mono_exp_unit`: open-to-closed and support-to-ambient Frostman extension and unit-scale exponent monotonicity.
- `MeasureTheory.one_le_mul_diam_support_rpow`, `MeasureTheory.inv_rpow_le_diam_support`, `MeasureTheory.isAhlforsRegularUpTo_of_diam_support_pos`, and `MeasureTheory.isFrostmanMeasure_of_diam_support_pos`: uniform positive scale horizon $R_0 = c_2^{-1/s}$ and global $(s, 2^s c_2, 1)$-Frostman upgrade for probability measures with bounded positive-diameter support satisfying Ahlfors bounds up to $\mathrm{diam}(K)$.
- `MeasureTheory.IsFrostmanMeasure.map_planarAnisotropicScale`, `MeasureTheory.IsFrostmanMeasure.map_div_const_real`, and `MeasureTheory.IsAhlforsRegularUpTo.map_planarAnisotropicScale`: anisotropic bi-Lipschitz rescaling bridges from $\overline{B}(0, R)$ to $\overline{B}(0, 1)$.
- **Endpoint base case, joint witness, and hypothesis-sharpness counterexamples (under standard Lean axioms)**:
- `MeasureTheory.exists_le_externalCoveringNumber_planarSlopeProj_of_min_le`: unconditional endpoint base case for $\eta \ge \min(s, 1)$ and $\delta \in (0, 1]$.
- `MeasureTheory.planarRayMeasure`: isometric pushforward of normalized Lebesgue measure on $[0, 1/2]$ along any unit vector $u \in \mathbb{R}^2$, yielding the horizontal-segment joint intended-domain witness (`MeasureTheory.horizSegmentMeasure`), Dirac atom non-atomicity sharpness (`MeasureTheory.coveringNumber_planarSlopeProj_dirac`, `MeasureTheory.not_isAhlforsRegularUpTo_dirac_of_pos`), vertical-segment $\tau > 0$ sharpness (`MeasureTheory.vertSegment_direction_sharpness`), and tilted-segment bounded-slope sharpness (`MeasureTheory.tiltedSegment_unbounded_slope_sharpness`).

**Main declarations**

- `Metric.planarSlopeProj`, `Metric.planarAnisotropicScale`, `Metric.planarAnisotropicScaleHomeomorph`, `Metric.kaufmanProjDim`
- `Metric.externalCoveringNumber_smul_eq`, `Metric.coveringNumber_smul_eq`
- `MeasureTheory.measure_closedBall_le_of_measure_ball_le`, `MeasureTheory.isFrostmanMeasure_of_closedBall_le_on`, `MeasureTheory.isFrostmanMeasure_of_support_subset`, `MeasureTheory.IsFrostmanMeasure.mono_exp_unit`
- `MeasureTheory.one_le_mul_diam_support_rpow`, `MeasureTheory.inv_rpow_le_diam_support`, `MeasureTheory.isAhlforsRegularUpTo_of_diam_support_pos`, `MeasureTheory.isFrostmanMeasure_of_diam_support_pos`
- `MeasureTheory.IsFrostmanMeasure.map_planarAnisotropicScale`, `MeasureTheory.IsFrostmanMeasure.map_div_const_real`, `MeasureTheory.IsAhlforsRegularUpTo.map_planarAnisotropicScale`
- `MeasureTheory.exists_le_externalCoveringNumber_planarSlopeProj_of_min_le`, `MeasureTheory.planarRayMeasure`, `MeasureTheory.horizSegmentMeasure`, `MeasureTheory.horizSegment_joint_witness`, `MeasureTheory.coveringNumber_planarSlopeProj_dirac`, `MeasureTheory.not_isAhlforsRegularUpTo_dirac_of_pos`, `MeasureTheory.vertSegment_direction_sharpness`, `MeasureTheory.tiltedSegment_unbounded_slope_sharpness`

**Literature-linked results**

- *theorem, exact match* — Lipschitz/linearity laws for slope projections, Frostman-Ahlfors bridges, and projection sharpness witnesses. (59 declarations; Kaufman 1968; Marstrand 1954; Bourgain 2010; Orponen & Shmerkin 2023)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Kaufman 1968](https://doi.org/10.1112/s0025579300002503), *On Hausdorff dimension of projections*; [Marstrand 1954](https://doi.org/10.1112/plms/s3-4.1.257), *Some Fundamental Geometrical Properties of Plane Sets of Fractional Dimensions*; [Bourgain 2010](https://doi.org/10.1007/s11854-010-0028-x), *The discretized sum-product and projection theorems*; [Orponen & Shmerkin 2023](https://doi.org/10.1215/00127094-2022-0103), *On the Hausdorff dimension of Furstenberg sets and orthogonal projections in the plane*


### Planar Slope-Intercept Lines, Tube Incidences, and Katz–Tao Stability Bridges

`PaperLib.Analysis.TwoEndsFurstenberg.SlopeLineIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/SlopeLineIncidence.lean) · 29 public theorems · 4 definitions · 570 lines

This module develops the (under standard Lean axioms) planar slope-intercept line and closed $\eta$-tube incidence API in `EuclideanSpace ℝ (Fin 2)` together with metric-space Katz–Tao bounded-radius, open-ball, scale-up, and co-Lipschitz pushforward stability bridges used for planar point–tube and dual line incidence estimates.

**Main declarations**

- `Metric.fuRenExp`: the Fu–Ren planar incidence exponent $(\max(2 d - 1, 2))^{-1}$ with positivity, piecewise closed forms on $d \le 3 / 2$ and $3 / 2 \le d$, and unit-interval bounds for $d \le 2$.
- `Metric.slopeLine`: the planar affine line $\{(x_0, x_1) \in \mathbb{R}^2 : x_1 = \ell_0 x_0 + \ell_1\}$ parametrized by slope-intercept coordinates $\ell = (\ell_0, \ell_1) \in \mathbb{R}^2$, with exact point-to-line distance `Metric.infDist_slopeLine_eq` and closed-thickening characterization `Metric.mem_cthickening_slopeLine_iff`.
- `Metric.slopeTubeIncidences`: the cardinality of incident point–line pairs $\{(p, \ell) \in P \times L : p \in \overline{N}_\eta(\ell)\}$, with basic cardinality, monotonicity, all-incident exactness, and singleton origin witness `Metric.slopeTubeIncidences_singleton_origin_eq_one`.
- `Metric.isKatzTaoSet_of_closedBall_le_of_subset_closedBall`, `Metric.isKatzTaoSet_of_ball_le_of_subset_closedBall`, `Metric.IsKatzTaoSet.image_of_antiLipschitz`, `Metric.IsKatzTaoSet.scale_up`, `Metric.IsKatzTaoSet.image_of_antiLipschitz_same_scale`: proved under standard Lean axioms, Katz–Tao bounded-radius, open-ball, scale-up, and co-Lipschitz pushforward bridges.
- `Metric.exists_planar_grid_isKatzTaoSet_and_slopeTubeIncidences`: planar $\eta$-grid construction inside $\overline{B}(0, 1)$ witnessing a Katz–Tao $(\eta, 2, 9)$-set with $I_\eta(G, G) \ge 4 m^3$.

**Literature-linked results**

- *theorem, close match* — Monotonicity and range bounds for the incidence exponent and metric-space Katz-Tao stability under scaling and co-Lipschitz maps. (29 declarations; Guth, Solomon & Wang 2019; Córdoba 1977; Wolff 1995)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Guth, Solomon & Wang 2019](https://doi.org/10.1007/s00039-019-00519-y), *Incidence Estimates for Well Spaced Tubes*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*


### Tube Geometry, Projective Sine Pseudometric, and Spherical Cap Packing

`PaperLib.Analysis.TwoEndsFurstenberg.TubeGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/TubeGeometry.lean) · 49 public theorems · 4 definitions · 740 lines

This module develops the metric and Hilbert-space geometry of closed $\delta$-tubes around affine lines in real inner product spaces, the projective sine pseudometric on unit directions, sharp transverse tube-intersection bounds, and codimension-one spherical and projective cap packing bounds in finite-dimensional Euclidean spaces.

**Main declarations**

- `Metric.orthReject`: rank-one orthogonal rejection $x \mapsto x - \langle x, v \rangle v$.
- `Metric.lineThrough`: affine line $\{p + t v : t \in \mathbb{R}\}$ through $p$ along $v$.
- `Metric.closedTube`: closed $\delta$-tube $\mathrm{cthickening}_\delta(\ell(p, v))$.
- `Metric.dirSine`, `Metric.dirSine_eq_sqrt_of_abs_inner_le_one`, `Metric.dirSine_of_norm_eq_one`: projective sine $\sqrt{\max(0, 1 - \langle v_1, v_2 \rangle^2)}$ between directions and its reduction to $\sqrt{1 - \langle v_1, v_2 \rangle^2}$ when $|\langle v_1, v_2 \rangle| \le 1$ or on unit vectors.
- `Metric.infDist_lineThrough_eq_norm_orthReject`, `Metric.mem_closedTube_iff_norm_orthReject_le`: exact tube distance formula and membership characterization for unit directions $v$ and $\delta \ge 0$.
- `Metric.norm_orthReject_unit_eq_dirSine`, `Metric.dirSine_le_min_norm_sub_norm_add`, `Metric.min_norm_sub_norm_add_le_sqrt_two_mul_dirSine`, `Metric.dirSine_triangle`: antipodal chord comparison and triangle inequality for `Metric.dirSine` on the unit sphere.
- `Metric.one_sub_abs_inner_mul_norm_sq_le`, `Metric.dirSine_sq_mul_norm_sq_le`, `Metric.dirSine_mul_dist_le_four_mul`, `Metric.dirSine_unitChord_mul_dist_le_two_mul`: sharp transverse tube-intersection bounds and unit-chord angle bound in a closed $\delta$-tube.
- `Metric.norm_sub_le_sqrt_two_mul_norm_orthReject_sub`, `Metric.card_le_of_pairwise_le_dist_sphere_inter_closedBall`, `Metric.card_le_of_isSeparated_sphere_inter_closedBall`, `Metric.card_le_of_pairwise_le_dist_sphere_dirSine_le`, `Metric.card_le_of_isSeparated_sphere_dirSine_le`: $\sqrt{2}$-co-Lipschitz projection on spherical caps of radius $1 / 2$ and codimension-one spherical and projective cap packing bounds.
- `Metric.exists_unit_orthogonal_and_collinear_dirSine_euclideanSpace`: witness in `EuclideanSpace ℝ (Fin 2)` realizing both extremal values $\mathrm{dirSine} = 1$ and $0$.

**Literature-linked results**

- *theorem, exact match* — Metric properties of the projective sine pseudometric, transverse δ-tube intersection diameter bounds, and spherical cap packing estimates. (49 declarations; Córdoba 1977; Wolff 1995)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Córdoba 1977](https://doi.org/10.2307/2374006), *The Kakeya Maximal Function and the Spherical Summation Multipliers*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*


### Discretized Non-Concentration and the Two-Ends Condition

`PaperLib.Analysis.TwoEndsFurstenberg.TwoEnds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/TwoEnds.lean) · 56 public theorems · 3 definitions · 812 lines

Discretized incidence problems in geometric measure theory—including the Kakeya, Nikodym, and Furstenberg problems—translate Hausdorff dimension lower bounds into cardinality estimates for finite point sets and $\delta$-tubes satisfying quantitative non-concentration bounds across scales. Three scale-controlled conditions govern finite subsets $P$ of a pseudo-metric space $(X, \mathrm{dist})$: the *Katz–Tao condition*, bounding ball populations relative to a bottom scale $\delta$; the *discretized Frostman condition*, bounding ball populations as a power-law fraction of $\# P$; and Wolff's single-scale *two-ends condition*, ensuring that no closed $\rho$-ball captures more than an $\eta$-fraction of $P$.

**Main declarations**

- `Metric.IsKatzTaoSet`: finite sets $P \subseteq X$ satisfying $\#(P \cap \overline{B}(x, r)) \le C (r / \delta)^s$ for all $x \in X$ and $r \ge \delta$.
- `Metric.IsFrostmanFiniteSet`: finite sets $P \subseteq X$ satisfying $\#(P \cap \overline{B}(x, r)) \le C r^s (\# P)$ for all $x \in X$ and $r \ge \delta$.
- `Metric.IsTwoEndsSet`: nonempty finite sets $P \subseteq X$ satisfying $\#(P \cap \overline{B}(x, \rho)) \le \eta (\# P)$ for all $x \in X$.
- `Metric.IsKatzTaoSet.mono_subset`, `Metric.IsKatzTaoSet.mono_const`, `Metric.IsKatzTaoSet.mono`, `Metric.IsFrostmanFiniteSet.mono`, `Metric.IsTwoEndsSet.mono_eta`, `Metric.IsTwoEndsSet.anti_rho`, `Isometry.isKatzTaoSet_image`, `Isometry.isFrostmanFiniteSet_image`, `Isometry.isTwoEndsSet_image`: hereditary subset closure, parameter monotonicity, and bijective isometry invariance.
- `Metric.IsFrostmanFiniteSet.isKatzTaoSet`, `Metric.IsKatzTaoSet.isFrostmanFiniteSet`, `Metric.IsFrostmanFiniteSet.isTwoEndsSet`, `Metric.IsKatzTaoSet.isTwoEndsSet`: bidirectional rescaling bridge between Katz–Tao and discretized Frostman sets, and single-scale reduction to two-ends sets.
- `Metric.IsTwoEndsSet.one_le_eta_mul_ncard`, `Metric.IsTwoEndsSet.eta_pos`, `Metric.IsTwoEndsSet.le_ncard_diff_closedBall`, `Metric.IsTwoEndsSet.exists_lt_dist`, `Metric.IsTwoEndsSet.two_le_ncard`, `Metric.IsTwoEndsSet.lt_diam`, `Metric.IsTwoEndsSet.le_ncard_separated_pairs`: quantitative exterior concentration, pairwise separation, diameter lower bound, and quadratic separated-pair lower bound for two-ends sets.
- `Metric.exists_twoEnds_subset_or_lt_ncard_inter_closedBall`, `Metric.exists_twoEnds_subset_of_ncard_inter_closedBall_le`, `Metric.IsKatzTaoSet.exists_twoEnds_subset`: multiscale stopping-time dichotomy and unconditional two-ends subset extraction.
- `Metric.isTwoEndsSet_pair_zero_one`, `Metric.not_isTwoEndsSet_singleton`, `Metric.not_isTwoEndsSet_clustered_triple`, `Metric.exists_isTwoEndsSet_real`, `Metric.exists_not_isTwoEndsSet_real`, `Metric.isKatzTaoSet_pair_zero_one`, `Metric.isFrostmanFiniteSet_pair_zero_one`, `Metric.not_isKatzTaoSet_clustered_triple`, `Metric.not_isFrostmanFiniteSet_clustered_triple`, `Metric.exists_isKatzTaoSet_real`, `Metric.exists_not_isKatzTaoSet_real`, `Metric.exists_isFrostmanFiniteSet_real`, `Metric.exists_not_isFrostmanFiniteSet_real`: explicit positive and negative witnesses for two-ends, Katz–Tao, and discretized Frostman sets.

**Literature-linked results**

- *theorem, exact match* — Finiteness, subset/scaling stability, cardinality bounds, and two-ends non-concentration reduction lemmas. (56 declarations; Wolff 1995; Bourgain 2003; Bourgain 2010)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Wolff 2003](https://doi.org/10.1090/ulect/029), *Lectures on Harmonic Analysis*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Wolff 1995](https://doi.org/10.4171/rmi/188), *An improved bound for Kakeya type maximal functions*; [Bourgain 2003](https://doi.org/10.1007/s000390300008), *On the Erdős-Volkmann and Katz-Tao ring conjectures*; [Bourgain 2010](https://doi.org/10.1007/s11854-010-0028-x), *The discretized sum-product and projection theorems*


### Fourier Wave Packets and Annulus $L^2$ Bounds for Fu–Ren Incidence

`PaperLib.Analysis.TwoEndsFurstenberg.WavePackets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TwoEndsFurstenberg/WavePackets.lean) · 11 public theorems · 6 definitions · 1,410 lines

This module constructs the Gaussian frequency-space wave packets `Metric.ptSum` and `Metric.tubeSum` and proves the core Fourier-analytic estimates used in the proof (under standard Lean axioms) of the Fu–Ren (2024, Theorem 1.5) planar point–tube incidence theorem:

- `Metric.incidence_le_integral_norm_mul`: lower bound on `∫ ‖ptSum‖ * ‖tubeSum‖` in terms of `Metric.slopeTubeIncidences`.
- `Metric.integral_low_freq_le`: low-frequency bound on `{‖ξ‖ < R}`.
- `Metric.integral_annulus_ptSum_sq_le`: high-frequency $L^2$ bound for `ptSum` on dyadic annuli using Katz–Tao shell summation.
- `Metric.integral_annulus_tubeSum_sq_le`: high-frequency $L^2$ bound for `tubeSum` on dyadic annuli via angular slope-bin decoupling.

**Public declarations** (extracted from source; the module docstring lists none)

`ptSum`, `tubeSum`

**Literature-linked results**

- *theorem, exact match* — Wave-packet incidence lower bounds, low-frequency bounds, and dyadic annulus L² energy estimates for the high-low proof of Fu-Ren incidence. (11 declarations; Fu & Ren 2024; Guth, Solomon & Wang 2019)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Fu & Ren 2024](https://doi.org/10.4171/jfg/143), *Incidence estimates for α-dimensional tubes and β-dimensional balls in ℝ²*; [Guth, Solomon & Wang 2019](https://doi.org/10.1007/s00039-019-00519-y), *Incidence Estimates for Well Spaced Tubes*


