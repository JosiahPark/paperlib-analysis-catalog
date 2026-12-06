# Gromov Hyperbolic Domains

Area `PaperLib.Analysis.GromovHyperbolicDomains` of DeepMind's PaperLib: 17 modules, 544 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AveragingDomains/Basic` | 19 | Weighted $L^s(\mu)$-Averaging Domains: Definition, Monotonicity, and Necessity |
| `AveragingDomains/ConnectedUnions` | 24 | Weighted $L^s(\mu)$-Averaging Domains: Exponent Monotonicity, Local $A_r$, and Connected Unions |
| `AveragingDomains/ConvexDomains` | 10 | Weighted $L^s(\mu)$-Averaging Domains: Convex Domains, Balls, and Planar Cusp Counterexample |
| `AveragingDomains/Sufficiency` | 3 | Weighted $L^s(\mu)$-Averaging Domains: Whitney Sufficiency and Characterization |
| `ConformalRegularity` | 1 | Higher Regularity of $C^{1,1}$ Conformal Maps on Real Inner Product Spaces |
| `GeodesicGeometry` | 40 | Thin-Triangle Geodesic Geometry, Approximate Centers, and Ball Intersections |
| `GromovHyperbolic` | 32 | Gromov Hyperbolic Spaces, Four-Point Condition, and Rough Similarities |
| `HyperbolicModels` | 73 | Hilbert Hyperbolic Model Domains and Hästö's Distance-Ratio Dichotomy |
| `HyperbolicityConst` | 69 | Sharp Gromov Four-Point and Rips Slim-Triangle Hyperbolicity Constants |
| `L1ProductHyperbolicity` | 32 | Sharp Four-Point and Rips Hyperbolicity Constants of $\ell_1$-Products |
| `QuasihyperbolicBlowup` | 5 | Blow-Up Differentiability and $C^{1,1}$ Conformality of Quasihyperbolic Isometries |
| `QuasihyperbolicConvergence` | 9 | Pointed Gromov--Hausdorff Convergence of Quasihyperbolic Domains |
| `QuasihyperbolicIsometryPillar` | 11 | Martin–Osgood Conformality of Quasihyperbolic Isometries and Classification |
| `QuasihyperbolicMetric` | 57 | Boundary Distance, Distance-Ratio Metric, and Quasihyperbolic Length |
| `QuasihyperbolicSpace` | 54 | The Quasihyperbolic Metric Space, Properness, Infinitesimal Density, and Inradius |
| `ThinTriangles` | 40 | Rips Slim Geodesic Triangles, Tripod Thin Geodesic Triangles, and Bridson–Haefliger Equivalence |
| `UniformDomains` | 65 | John Domains, Uniform Domains, and the Gehring--Osgood Theorem |

### Weighted $L^s(\mu)$-Averaging Domains: Definition, Monotonicity, and Necessity

`PaperLib.Analysis.GromovHyperbolicDomains.AveragingDomains.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/AveragingDomains/Basic.lean) · 19 public theorems · 1 definitions · 730 lines

This module introduces weighted $L^s(\mu)$-averaging domains in pseudometric and finite-dimensional real normed spaces, proves domain monotonicity of quasihyperbolic distance, and establishes the necessity direction of the Staples (1989) / Liu--Ding (1999) / Ding--Nolder (2003) quasihyperbolic integrability characterization for Muckenhoupt $A_r(\mu)$ weights ($1 < r$).

**Main declarations**

- `MeasureTheory.IsLsAveraging`, `MeasureTheory.isLsAveraging_def`, `MeasureTheory.isLsAveraging_iff`, `MeasureTheory.IsLsAveraging.one_le`, `MeasureTheory.IsLsAveraging.measure_ne_top`, `MeasureTheory.IsLsAveraging.measure_lt_top`, `MeasureTheory.isLsAveraging_of_subsingleton`: weighted $L^s(\mu)$-averaging domain predicate and basic API.
- `Metric.quasihyperbolicEDist_mono_of_subset`, `Metric.quasihyperbolicDist_mono_of_subset`, `Metric.quasihyperbolicDist_mono_of_subset_of_isConnected`, `Metric.continuousOn_quasihyperbolicDist_right`: subset monotonicity and continuity of quasihyperbolic distance.
- `MeasureTheory.lintegral_quasihyperbolicDist_rpow_le_of_isLsAveraging`, `MeasureTheory.lintegral_quasihyperbolicDist_rpow_lt_top_of_isLsAveraging`: quantitative and qualitative necessity of $\int_\Omega k_\Omega(z, z_0)^s\,\mathrm{d}\nu(z) < \infty$ for bounded connected open proper $L^s(\nu)$-averaging domains with $\nu = w\,\mathrm{d}\mu$ and $w \in A_r(\mu)$ ($1 < r$), proved by testing truncations $u_N = \min(k_\Omega(\cdot, z_0), N)$ with Gehring's reverse Hölder self-improvement and dyadic annuli on the unit ball.

**Literature-linked results**

- *theorem, broader than source* — Basic API and measure-theoretic inequalities for Ls(μ)-averaging domains and Muckenhoupt-weighted measures. (13 declarations; Staples 1989; Ding 2004)
- *theorem, broader than source* — Domain-inclusion antitonicity and interior continuity of the quasihyperbolic distance. (4 declarations; Gehring & Osgood 1979)
- *theorem, close match* — Proves necessity of finite Ls(ν)-integrability of the quasihyperbolic distance on bounded connected proper averaging domains weighted by Muckenhoupt Ar weights. (2 declarations; Ding 2004; Coifman & Fefferman 1974)

**Sources**: [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Turesson 2000](https://doi.org/10.1007/bfb0103908), *Nonlinear Potential Theory and Weighted Sobolev Spaces*; [Staples 1989](https://doi.org/10.5186/aasfm.1989.1429), *Lp-averaging domains and the Poincaré inequality*; [Ding 2004](https://doi.org/10.1016/j.camwa.2004.06.016), *Lφ(μ)-averaging domains and the quasi-hyperbolic metric*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Weighted $L^s(\mu)$-Averaging Domains: Exponent Monotonicity, Local $A_r$, and Connected Unions

`PaperLib.Analysis.GromovHyperbolicDomains.AveragingDomains.ConnectedUnions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/AveragingDomains/ConnectedUnions.lean) · 24 public theorems · 3 definitions · 1,046 lines

This module introduces the domain-restricted Muckenhoupt $A_p(\Omega)$ characteristic and weight predicate (`MeasureTheory.muckenhouptConstOn`, `MeasureTheory.IsMuckenhouptWeightOn`), proves general-measure exponent monotonicity (`MeasureTheory.IsLsAveraging.mono_exponent`, $1 \le t \le s$, requiring no $A_r$ weight assumption) and overlapping union closure under positive intersection measure (`MeasureTheory.isLsAveraging_union_of_measure_inter_pos`), establishes binary, finite, and mixed-exponent connected union closure for domain-local $A_r$ weights, and retains the global-$A_r$ and unweighted Haar counterparts.

**Main declarations**

- `MeasureTheory.muckenhouptConstOn`, `MeasureTheory.muckenhouptConstOn_def`, `MeasureTheory.mul_rpow_setLAverage_le_muckenhouptConstOn`, `MeasureTheory.muckenhouptConstOn_le_iff`, `MeasureTheory.muckenhouptConstOn_mono`, `MeasureTheory.muckenhouptConstOn_le_muckenhouptConst`, `MeasureTheory.muckenhouptConstOn_congr_ae`: domain-restricted Muckenhoupt characteristic $[w]_{A_p(\mu, \Omega)}$ and API.
- `MeasureTheory.IsMuckenhouptWeightOn`, `MeasureTheory.isMuckenhouptWeightOn_def`, `MeasureTheory.isMuckenhouptWeightOn_iff`, `MeasureTheory.IsMuckenhouptWeightOn.one_lt`, `MeasureTheory.IsMuckenhouptWeightOn.mono`, `MeasureTheory.IsMuckenhouptWeight.isMuckenhouptWeightOn`, `MeasureTheory.IsMuckenhouptWeightOn.congr_ae`, `MeasureTheory.isMuckenhouptWeightOn_const`, `MeasureTheory.IsMuckenhouptWeightOn.withDensity_ball_pos`: domain-restricted $A_p(\Omega)$ weight predicate (`1 < p`) and API.
- `MeasureTheory.IsLsAveraging.mono_exponent`: general-measure exponent monotonicity ($L^s(\nu) \subseteq L^t(\nu)$ for $1 \le t \le s$).
- `MeasureTheory.isLsAveraging_union_of_measure_inter_pos`: general-measure binary union closure when $0 < \nu(G_1 \cap G_2)$.
- `MeasureTheory.isLsAveraging_union_of_isMuckenhouptWeightOn`, `MeasureTheory.isLsAveraging_biUnion_of_isMuckenhouptWeightOn`, `MeasureTheory.isLsAveraging_biUnion_min_of_isMuckenhouptWeightOn`: binary, finite, and mixed-exponent connected union closure for domain-local $A_r(\bigcup G_i)$ weights (`1 < r`).
- `MeasureTheory.IsLsAveraging.mono_exponent_of_isMuckenhouptWeight`, `MeasureTheory.IsLsAveraging.mono_exponent_haar`, `MeasureTheory.isLsAveraging_union_of_nonempty_inter`, `MeasureTheory.isLsAveraging_biUnion_of_isConnected`, `MeasureTheory.isLsAveraging_biUnion_min_of_isConnected`: global-$A_r$ and unweighted Haar statements on finite-dimensional real normed spaces.

**Literature-linked results**

- *theorem, broader than source* — Domain monotonicity, almost-everywhere invariance, and positive measure estimates for localized Muckenhoupt weights. (18 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974)
- *theorem, close match* — Establishes exponent monotonicity and finite-union stability for Ls(μ)-averaging domains over overlapping connected components. (6 declarations; Staples 1989; Ding 2004)

**Sources**: [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Turesson 2000](https://doi.org/10.1007/bfb0103908), *Nonlinear Potential Theory and Weighted Sobolev Spaces*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Staples 1989](https://doi.org/10.5186/aasfm.1989.1429), *Lp-averaging domains and the Poincaré inequality*; [Ding 2004](https://doi.org/10.1016/j.camwa.2004.06.016), *Lφ(μ)-averaging domains and the quasi-hyperbolic metric*


### Weighted $L^s(\mu)$-Averaging Domains: Convex Domains, Balls, and Planar Cusp Counterexample

`PaperLib.Analysis.GromovHyperbolicDomains.AveragingDomains.ConvexDomains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/AveragingDomains/ConvexDomains.lean) · 10 public theorems · 1 definitions · 775 lines

This module proves that every bounded nonempty open proper convex domain in a finite-dimensional real normed space is $L^s(\nu)$-averaging for all $1 \le s$ and all Muckenhoupt $A_r(\mu)$ weights ($1 < r$), specializes this to unweighted Haar measures and open balls, and provides a sharp non-convex counterexample via the bounded open connected planar cubic cusp.

**Main declarations**

- `Metric.le_boundaryDist_affineCombination_of_convex`: concavity of boundary distance on open convex domains.
- `MeasureTheory.isLsAveraging_withDensity_of_convex`, `MeasureTheory.isLsAveraging_of_convex`, `MeasureTheory.isLsAveraging_ball`, `MeasureTheory.isLsAveraging_unitBall`: convex-domain weighted and unweighted $L^s$-averaging theorems and open-ball specializations.
- `MeasureTheory.cubicCuspPlane`, `MeasureTheory.isOpen_cubicCuspPlane`, `MeasureTheory.isBounded_cubicCuspPlane`, `MeasureTheory.cubicCuspPlane_compl_nonempty`, `MeasureTheory.isConnected_cubicCuspPlane`, `MeasureTheory.not_isLsAveraging_cubicCuspPlane_two`: bounded open connected planar cubic cusp failing $L^2$-averaging.

**Literature-linked results**

- *theorem, close match* — Proves convex domains and Euclidean balls are unweighted and Ar-weighted Ls-averaging domains. (5 declarations; Staples 1989; Ding 2004)
- *theorem, close match* — Verifies openness, connectedness, boundedness, and failure of the L2-averaging property on the planar cubic cusp. (5 declarations; Staples 1989)

**Sources**: [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Staples 1989](https://doi.org/10.5186/aasfm.1989.1429), *Lp-averaging domains and the Poincaré inequality*; [Ding 2004](https://doi.org/10.1016/j.camwa.2004.06.016), *Lφ(μ)-averaging domains and the quasi-hyperbolic metric*


### Weighted $L^s(\mu)$-Averaging Domains: Whitney Sufficiency and Characterization

`PaperLib.Analysis.GromovHyperbolicDomains.AveragingDomains.Sufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/AveragingDomains/Sufficiency.lean) · 3 public theorems · 1 definitions · 694 lines

This module proves the sufficiency direction and the full Staples (1989) / Liu--Ding (1999) / Ding--Nolder (2003) characterization of weighted $L^s(\nu)$-averaging domains for Muckenhoupt weights $\nu = w\,\mathrm{d}\mu$ ($w \in A_r(\mu)$, $1 < r$).

**Main declarations**

- `MeasureTheory.isLsAveraging_of_lintegral_quasihyperbolicDist_rpow_lt_top`: sufficiency of $\int_\Omega k_\Omega(z, z_0)^s\,\mathrm{d}\nu(z) < \infty$ for `IsLsAveraging (μ.withDensity w)` via Whitney decompositions, weighted doubling from $A_r(\mu)$, and a greedy exit-time chain along near-optimal piecewise-$C^1$ curves.
- `MeasureTheory.isLsAveraging_iff_lintegral_quasihyperbolicDist_lt_top`, `MeasureTheory.isLsAveraging_iff_lintegral_quasihyperbolicDist_lt_top_haar`: weighted and unweighted quasihyperbolic integrability characterizations of $L^s$-averaging domains ($1 \le s$).

**Literature-linked results**

- *theorem, close match* — Establishes sufficiency and full equivalence of quasihyperbolic distance Ls-integrability for weighted Ls-averaging domains. (3 declarations; Ding 2004; Staples 1989)

**Sources**: [Björn & Björn 2011](https://doi.org/10.4171/099), *Nonlinear Potential Theory on Metric Spaces*; [Turesson 2000](https://doi.org/10.1007/bfb0103908), *Nonlinear Potential Theory and Weighted Sobolev Spaces*; [Ding 2004](https://doi.org/10.1016/j.camwa.2004.06.016), *Lφ(μ)-averaging domains and the quasi-hyperbolic metric*; [Staples 1989](https://doi.org/10.5186/aasfm.1989.1429), *Lp-averaging domains and the Poincaré inequality*


### Higher Regularity of $C^{1,1}$ Conformal Maps on Real Inner Product Spaces

`PaperLib.Analysis.GromovHyperbolicDomains.ConformalRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/ConformalRegularity.lean) · 1 public theorems · 2 definitions · 1,470 lines

This module proves that every $C^1$ map $f : E \to E$ on an open subset $U$ of a finite-dimensional real inner product space $E$ with $\dim_{\mathbb{R}} E \ge 2$ whose Fréchet derivative `fderiv ℝ f` is locally Lipschitz on $U$ and which is conformal at every point of $U$ is automatically $C^3$-smooth on $U$:

- **Planar regime ($\dim_{\mathbb{R}} E = 2$)**: transporting a local Euclidean ball to $\mathbb{C}$ via an $\mathbb{R}$-linear isometric equivalence reduces conformality to complex differentiability of either $f$ or $\overline{f}$ on each connected ball, yielding real-analyticity and hence $C^3$ regularity.
- **Higher-dimensional regime ($\dim_{\mathbb{R}} E \ge 3$)**: following Hartman's regularity argument via Rademacher's theorem and weak Sobolev derivatives, the reciprocal conformal factor $\rho(x) = \|Df(x)e_0\|^{-1}$ and `fderiv ℝ f` are locally Lipschitz on $U$. Commutativity of second weak derivatives of $f$ yields almost-everywhere symmetry of $D(Df)$, hence the almost-everywhere Koszul formula expressing $\rho\, D(Df)$ through $\nabla\rho$. Pairing a smooth interior mollification of $Df(\cdot)v$ against $\rho^3 Df(\cdot)z$, integrating by parts, and passing to the limit identifies the weak derivative of $\nabla\rho$ on every interior ball as $\sigma \cdot \mathrm{id}$ where $\sigma = \|\nabla\rho\|^2 / (2\rho)$. The bilinear weak product rule shows that $\sigma$ has zero weak derivative, hence agrees almost everywhere with a constant; classical Sobolev representative theory then upgrades $\rho$ to $C^\infty$ and $f$ to $C^3$.

**Main declarations**

- `InnerProductSpace.contDiffOn_three_of_conformalAt_locallyLipschitzOn`: every $C^1$ conformal map with locally Lipschitz Fréchet derivative on an open subset of a finite-dimensional real inner product space of dimension at least $2$ is $C^3$ on that open subset.

**Literature-linked results**

- *theorem, close match* — Proves every C1 conformal mapping with locally Lipschitz Fréchet derivative on an open domain of dimension at least two is C3-smooth, via complex analyticity in dimension two and weak Sobolev–Koszul identities in higher dimensions. (1 declaration; Gehring & Palka 1976; Leoni 2017)

**Sources**: [Malý & Ziemer 1997](https://doi.org/10.1090/surv/051), *Fine Regularity of Solutions of Elliptic Partial Differential Equations*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Gehring & Palka 1976](https://doi.org/10.1007/bf02786713), *Quasiconformally homogeneous domains*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*


### Thin-Triangle Geodesic Geometry, Approximate Centers, and Ball Intersections

`PaperLib.Analysis.GromovHyperbolicDomains.GeodesicGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/GeodesicGeometry.lean) · 40 public theorems · 2 definitions · 848 lines

Flags: 1 formalization caveat

This module develops reusable thin-triangle metric geometry on geodesic pseudometric and metric spaces over `Metric.IsThinHyperbolic`, `Metric.IsDeltaHyperbolic`, and `TauCeti.IsGeodesicSpace`:

- **Covering radius (`Metric.minBallRadius`) and approximate centers (`Metric.IsApproxCenter`)**: the infimum radius of closed balls containing a subset $Y \subseteq X$, basic order/invariance properties, universal half-diameter lower bound, existence of $\varepsilon$-centers for bounded sets and $\varepsilon > 0$, and the triangle-inequality Gromov-product lower bound for $\varepsilon$-centers relative to an arbitrary basepoint.
- **Tripod thin-triangle projections and converse triangle inequality**: given a geodesic segment $\gamma$ from $a$ to $b$ and a point $x \in X$ in a tripod $\delta$-thin geodesic space, the initial subsegment up to distance $(b \mid x)_a$ from $a$ satisfies $d(x, \gamma(t)) + d(\gamma(t), a) \le d(x, a) + \delta$, and the terminal subsegment satisfies $d(x, \gamma(t)) + d(\gamma(t), b) \le d(x, b) + \delta$; unconditionally, every point $\gamma(t)$ satisfies the uniform distance bound $d(x, \gamma(t)) \le \max(d(a, x) - d(a, \gamma(t)),\, d(b, x) - d(\gamma(t), b)) + \delta$.
- **Thin quadrilaterals, diameter vs. radius, and stability of approximate centers**: the $2\delta$-slimness of geodesic quadrilaterals, the sharp radius-diameter sandwich $\mathrm{diam}(Y) / 2 \le r(Y) \le \mathrm{diam}(Y) / 2 + \delta$ for nonempty bounded sets (realized within $\delta$ by the midpoint of any diameter-attaining segment), stability $d(c, m) \le \varepsilon + 2\delta$ between an $\varepsilon$-center and a diameter midpoint, $(4\delta + 2\varepsilon)$-closeness of any two $\varepsilon$-centers, $3\delta$-closeness of diameter midpoints, and the two-sided basepoint-to-center distance estimate $R - r(Y) - \varepsilon \le d(o, c) \le R - r(Y) + 4\delta + \varepsilon$.
- **Equivariant center selection**: an isometric group action with minimal displacement strictly greater than $3\delta$ on a tripod $\delta$-thin geodesic space acts freely on nonempty finite subsets and therefore admits a $G$-equivariant $\varepsilon$-center selector for every $\varepsilon > 0$.
- **Diameter of intersections of two closed balls**: in a tripod $\delta$-thin geodesic space, any two points $a, b \in \overline{B}(c_1, r_1) \cap \overline{B}(c_2, r_2)$ satisfy $d(a, b) \le r_1 + r_2 - d(c_1, c_2) + 2\delta$, yielding the sharp diameter bound on the intersection of two closed balls.
- **Iterated Gromov product chain inequality**: in any Gromov $\delta$-hyperbolic pseudometric space, any chain $x_0, \dots, x_m$ with $m \le 2^k$ satisfies $(x_0 \mid x_m)_o \ge \min_{i < m} (x_i \mid x_{i+1})_o - k\delta$.
- **Non-vacuity and separation witnesses on $\mathbb{R}$**: explicit values of `Metric.minBallRadius`, positive and negative `Metric.IsApproxCenter` witnesses on $[0, 2]$, and sharp saturation of the ball-intersection bound.

**Main declarations**

- `Metric.minBallRadius`, `Metric.minBallRadius_def`, `Metric.minBallRadius_nonneg`, `Metric.minBallRadius_le_of_subset_closedBall`, `Metric.minBallRadius_mono`, `Metric.minBallRadius_empty`, `Metric.minBallRadius_singleton`, `Metric.half_diam_le_minBallRadius`, `Metric.minBallRadius_isometryEquiv_image`, `Metric.minBallRadius_smul`: covering radius of a subset in a pseudometric space.
- `Metric.IsApproxCenter`, `Metric.isApproxCenter_def`, `Metric.isApproxCenter_iff`, `Metric.IsApproxCenter.nonneg`, `Metric.IsApproxCenter.mono`, `Metric.IsApproxCenter.dist_le`, `Metric.exists_isApproxCenter`, `Metric.IsApproxCenter.map_isometryEquiv`, `Metric.IsApproxCenter.smul`, `Metric.IsApproxCenter.le_dist_basepoint`, `Metric.IsApproxCenter.le_gromovProduct`: $\varepsilon$-centers of subsets and their triangle-inequality Gromov product estimate.
- `Metric.IsThinHyperbolic.dist_add_dist_source_le`, `Metric.IsThinHyperbolic.dist_add_dist_target_le`, `Metric.IsThinHyperbolic.dist_le_max_sub_of_geodesicSegment`, `Metric.IsThinHyperbolic.dist_midpoint_le`, `Metric.IsThinHyperbolic.thin_quadrilateral`: tripod $\delta$-thin converse triangle inequalities, geodesic segment distance bound, and $2\delta$-slim quadrilaterals.
- `Metric.IsThinHyperbolic.subset_closedBall_midpoint`, `Metric.IsThinHyperbolic.minBallRadius_le_half_diam_add`, `Metric.IsThinHyperbolic.dist_approxCenter_midpoint_le`, `Metric.IsThinHyperbolic.dist_approxCenter_le`, `Metric.IsThinHyperbolic.dist_midpoints_le`, `Metric.IsThinHyperbolic.dist_basepoint_approxCenter_le`: diameter-vs-radius sandwich, stability of approximate centers and diameter midpoints, and basepoint-to-center distance upper bound.
- `Metric.IsThinHyperbolic.eq_one_of_smul_eq`, `Metric.IsThinHyperbolic.exists_equivariant_isApproxCenter`: freeness of large-displacement isometric actions on nonempty finite subsets and equivariant $\varepsilon$-center selection.
- `Metric.IsThinHyperbolic.dist_le_of_mem_closedBall_inter`, `Metric.IsThinHyperbolic.diam_closedBall_inter_le`: sharp upper bound on the diameter of the intersection of two closed balls.
- `Metric.IsDeltaHyperbolic.gromovProduct_chain_pow_two`, `Metric.IsDeltaHyperbolic.gromovProduct_chain_le`: iterated Gromov product chain inequalities for $2^k + 1$ points and for arbitrary chains of length at most $2^k$.
- `Metric.minBallRadius_Icc_zero_two`, `Metric.isApproxCenter_one_Icc_zero_two`, `Metric.not_isApproxCenter_zero_Icc_zero_two`, `Metric.diam_closedBall_inter_real_witness`: concrete non-vacuity and separation witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, broader than source* — Establishes covering radius bounds, scaling/isometry covariance, and existence of approximate triangle centers. (27 declarations; Väisälä 2005; Gromov 1987)
- *theorem, close match* — Proves thin-triangle midpoint distances, thin quadrilateral bounds, intersection diameters, and Gromov-product chain stability. (13 declarations; Väisälä 2005; Gromov 1987; Balogh & Buckley 2003)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Balogh & Buckley 2003](https://doi.org/10.1007/s00222-003-0287-6), *Geometric characterizations of Gromov hyperbolicity*


### Gromov Hyperbolic Spaces, Four-Point Condition, and Rough Similarities

`PaperLib.Analysis.GromovHyperbolicDomains.GromovHyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/GromovHyperbolic.lean) · 32 public theorems · 4 definitions · 588 lines

This module develops Gromov $\delta$-hyperbolic pseudometric spaces, Gromov hyperbolic spaces, the exact four-point metric characterization, Gromov's basepoint-change theorem with sharp $2\delta$ doubling constant, rough similarities and rough isometries together with quantitative invariance of hyperbolicity, sharp one-sided additive distortion pullbacks, isometric and subspace inheritance, bounded-diameter and ultrametric classes, and concrete nontrivial positive and negative witnesses on $\mathbb{R}$ and the Euclidean plane $\mathbb{R}^2$.

**Main declarations**

- `Metric.IsDeltaHyperbolic`, `Metric.isDeltaHyperbolic_def`, `Metric.isDeltaHyperbolic_iff`, `Metric.IsDeltaHyperbolic.nonneg`, `Metric.IsDeltaHyperbolic.le_gromovProduct_add`, `Metric.IsDeltaHyperbolic.gromovProduct_ge`, `Metric.IsDeltaHyperbolic.mono`: Gromov $\delta$-hyperbolicity via the Gromov product inequality $\min((x, y)_w, (y, z)_w) - \delta \le (x, z)_w$ over all basepoints $w$.
- `Metric.IsGromovHyperbolicSpace`, `Metric.isGromovHyperbolicSpace_iff`, `Metric.IsDeltaHyperbolic.isGromovHyperbolicSpace`: existential typeclass mixin for Gromov hyperbolic pseudometric spaces.
- `Metric.isDeltaHyperbolic_iff_four_point`, `Metric.IsDeltaHyperbolic.four_point`, `Metric.isDeltaHyperbolic_two_mul_of_basepoint`: exact equivalence with the four-point condition $d(x_1, x_3) + d(x_2, x_4) \le \max(d(x_1, x_2) + d(x_3, x_4), d(x_1, x_4) + d(x_2, x_3)) + 2\delta$ and Gromov's single-basepoint criterion yielding $2\delta$-hyperbolicity.
- `Metric.IsRoughSimilarity`, `Metric.isRoughSimilarity_def`, `Metric.isRoughSimilarity_iff`, `Metric.IsRoughSimilarity.lam_pos`, `Metric.IsRoughSimilarity.nonneg`, `Metric.IsRoughSimilarity.id`, `Metric.IsRoughSimilarity.comp`, `Metric.IsRoughIsometry`, `Metric.isRoughIsometry_def`, `Metric.isRoughIsometry_iff`: $(\lambda, C)$-rough similarities and $C$-rough isometries between pseudometric spaces.
- `Metric.IsRoughSimilarity.isDeltaHyperbolic`, `Metric.IsRoughSimilarity.isGromovHyperbolicSpace`, `Metric.IsRoughIsometry.isDeltaHyperbolic`, `Metric.isDeltaHyperbolic_of_dist_sandwich`, `Isometry.isDeltaHyperbolic`, `Isometry.isGromovHyperbolicSpace`, `Metric.IsDeltaHyperbolic.subtype`, `Metric.Subtype.instIsGromovHyperbolicSpace`: pullback of hyperbolicity along rough similarities with constant $(\delta + 2C)/\lambda$, one-sided additive sandwiches with sharp constant $\delta + C$, isometries, and subspaces.
- `Metric.isDeltaHyperbolic_of_diam_le`, `Metric.isDeltaHyperbolic_zero_of_isUltrametricDist`, `Metric.isGromovHyperbolicSpace_of_isUltrametricDist`, `Metric.isDeltaHyperbolic_real_zero`, `Metric.instIsGromovHyperbolicSpaceReal`, `Metric.not_isDeltaHyperbolic_euclidean_fin_two`, `Metric.not_isGromovHyperbolicSpace_euclidean_fin_two`: hyperbolicity of bounded spaces and ultrametric spaces, $0$-hyperbolicity of $\mathbb{R}$, and non-hyperbolicity of the Euclidean plane $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Proves invariance of Gromov hyperbolicity under rough similarities, rough isometries, isometries, and arbitrary subsets. (15 declarations; Väisälä 2005; Bonk & Schramm 2000)
- *theorem, close match* — Establishes the four-point characterization, basepoint-change doubling bound, ultrametric zero-hyperbolicity, and non-hyperbolicity of Euclidean R2. (17 declarations; Gromov 1987; Väisälä 2005)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*; [Bonk & Schramm 2000](https://doi.org/10.1007/s000390050009), *Embeddings of Gromov hyperbolic spaces*


### Hilbert Hyperbolic Model Domains and Hästö's Distance-Ratio Dichotomy

`PaperLib.Analysis.GromovHyperbolicDomains.HyperbolicModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/HyperbolicModels.lean) · 73 public theorems · 13 definitions · 946 lines

Global metric geometry and Gromov hyperbolicity of the Hilbert upper half-space $\mathbb{H}(E) \subseteq E \times_{\ell^2} \mathbb{R}$ and Poincaré ball $B_E(0, 1) \subseteq E$ over any real inner product space $E$, linked via the inverse stereographic hemisphere lift; specialization to Mathlib's `UpperHalfPlane` and TauCeti's `TauCeti.PoincareDisc`; sharp $2$-bi-Lipschitz `Metric.distRatio` comparison on $\mathbb{H}(E)$; and Hästö's distance-ratio dichotomy between single-puncture spaces and multi-boundary-point domains.

**Main declarations**

- `Metric.upperHalfSpaceSet`, `Metric.upperHalfSpaceReflect`, `Metric.PoincareHalfSpace`, `Metric.PoincareBall`, `Metric.poincareBallLift`, `Metric.dist_poincareBallLift`: Hilbert upper half-space $\mathbb{H}(E)$, Poincaré unit ball $B_E(0, 1)$, and hemisphere lift.
- `Metric.isDeltaHyperbolic_poincareHalfSpace`, `Metric.isDeltaHyperbolic_poincareBall`, `Metric.upperHalfPlaneIsoPoincareHalfSpace`, `Metric.isDeltaHyperbolic_upperHalfPlane`, `Metric.hyperbolicDist_eq_arsinh`, `Metric.poincareDiscIsoPoincareBall`, `Metric.isDeltaHyperbolic_poincareDisc`: $(\log 8)$- and $(\frac{1}{2}\log 8)$-hyperbolicity.
- `Metric.boundaryDist_upperHalfSpaceSet`, `Metric.distRatio_le_dist_poincareHalfSpace`, `Metric.half_distRatio_le_dist_poincareHalfSpace`, `Metric.dist_poincareHalfSpace_le_two_mul_distRatio`: sharp $2$-bi-Lipschitz `distRatio` bounds.
- `Metric.abs_log_dist_sub_le_distRatio_compl_singleton`, `Metric.distRatio_compl_singleton_le_abs_log_dist_sub_add_log_three`, `Metric.isDeltaHyperbolic_compl_singleton_distRatio`, `Metric.not_isDeltaHyperbolic_upperHalfSpace_real_distRatio`, `Metric.upperHalfSpace_real_biLipschitz_not_isGromovHyperbolicSpace`, `Metric.doublyPuncturedPlane`, `Metric.not_isDeltaHyperbolic_doublyPuncturedPlane_distRatio`: Hästö's $(\log 3)$-hyperbolicity vs. multi-boundary non-hyperbolicity.

**Literature-linked results**

- *theorem, close match* — Verifies explicit distance formulas, reflection involution, and Gromov δ-hyperbolicity of the Poincaré upper half-space, Poincaré ball, and planar disc models. (58 declarations; Bonk & Schramm 2000; Gromov 1987)
- *theorem, close match* — Compares the boundary distance-ratio metric j with hyperbolic distance, proves hyperbolicity on punctured Euclidean space, and exhibits failure of hyperbolicity on upper half-spaces and doubly punctured planes. (15 declarations; Gehring & Palka 1976; Bonk, Heinonen & Koskela 2018; Väisälä 2005)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Bonk & Schramm 2000](https://doi.org/10.1007/s000390050009), *Embeddings of Gromov hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Gehring & Palka 1976](https://doi.org/10.1007/bf02786713), *Quasiconformally homogeneous domains*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*; [Bonk, Heinonen & Koskela 2018](https://doi.org/10.24033/ast.505), *Uniformizing Gromov hyperbolic spaces*


### Sharp Gromov Four-Point and Rips Slim-Triangle Hyperbolicity Constants

`PaperLib.Analysis.GromovHyperbolicDomains.HyperbolicityConst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/HyperbolicityConst.lean) · 69 public theorems · 4 definitions · 941 lines

Defines the pointwise four-point defect `Metric.fourPointDefect`, sharp Gromov four-point constant `Metric.fourPointConst : ℝ≥0∞`, and sharp Rips slim-triangle constant `Metric.ripsConst : ℝ≥0∞` on arbitrary pseudometric spaces, with exact equivalences to `Metric.IsDeltaHyperbolic`, `Metric.IsGromovHyperbolicWith`, and `Metric.IsRipsHyperbolic` (including infimum attainment without properness), $0$-hyperbolicity deficit decomposition, universal half-diameter bounds, bigon lower bound, isometry/exhaustion functoriality, factor-$4$ bridges, zero-hyperbolicity of metric and combinatorial trees, and sharp zero, infinite, and nonzero finite witnesses.

**Main declarations**

- `Metric.fourPointSum`, `Metric.fourPointDefect`, `Metric.fourPointDefect_eq_half_sub_mid`, `Metric.fourPointDefect_le_iff`, `Metric.fourPointDefect_le_half_ediam`, `Metric.IsDeltaHyperbolic.zero_three_sums_deficit`, `Metric.exists_deficit_of_fourPointConst_eq_zero`: four-point defect, $S_4$ symmetries, half-diameter bounds, and $0$-hyperbolicity deficit decomposition.
- `Metric.fourPointConst`, `Metric.fourPointConst_le_ofReal_iff_isDeltaHyperbolic`, `Metric.fourPointConst_eq_iInf_isDeltaHyperbolic`, `Metric.fourPointConst_eq_zero_iff`, `Metric.fourPointConst_lt_top_iff_isGromovHyperbolicSpace`, `Metric.fourPointConst_le_half_ediam`, `Isometry.fourPointConst_le`, `Metric.fourPointConst_eq_iSup_of_monotone_union`: sharp four-point constant API.
- `Metric.ripsConst`, `Metric.isRipsHyperbolic_iff_ripsConst_le`, `Metric.ripsConst_eq_iSup_infDist`, `Metric.le_ripsConst_of_bigon`, `Metric.ripsConst_le_half_ediam`, `Isometry.ripsConst_le`, `Metric.ripsConst_le_four_mul_fourPointConst`, `Metric.fourPointConst_le_four_mul_ripsConst`: sharp Rips constant API and factor-$4$ bridges.
- `Metric.IsRealTree.fourPointConst_eq_zero`, `Metric.IsRealTree.ripsConst_eq_zero`, `SimpleGraph.IsTree.weightedDist_four_point`, `SimpleGraph.IsTree.fourPointConst_weightedMetric_eq_zero`, `SimpleGraph.IsTree.fourPointConst_withGraphDist_eq_zero`: metric and combinatorial trees.
- `Metric.fourPointConst_real`, `Metric.ripsConst_real`, `Metric.fourPointConst_euclidean_fin_two`, `Metric.ripsConst_euclidean_fin_two`, `Metric.fourPointConst_diamond_eq_one`, `Metric.fourPointConst_unitSquare_eq_half`, `Metric.ripsConst_unitSquare_eq_half`: witnesses.

**Literature-linked results**

- *theorem, broader than source* — Establishes symmetry, normalization, and diameter bounds for the pointwise four-point hyperbolicity defect. (20 declarations; Väisälä 2005; Gromov 1987)
- *theorem, close match* — Characterizes the sharp four-point and Rips constants, proves zero-hyperbolicity on real trees and metric graph trees, and evaluates explicit unit-square and Euclidean examples. (49 declarations; Väisälä 2005; Bonk & Schramm 2000)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Bonk & Schramm 2000](https://doi.org/10.1007/s000390050009), *Embeddings of Gromov hyperbolic spaces*


### Sharp Four-Point and Rips Hyperbolicity Constants of $\ell_1$-Products

`PaperLib.Analysis.GromovHyperbolicDomains.L1ProductHyperbolicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/L1ProductHyperbolicity.lean) · 32 public theorems · 4 definitions · 1,224 lines

Flags: 1 formalization caveat

This module develops the metric, variational, geodesic, and sharp Gromov/Rips hyperbolicity theory of finite $\ell_1$-products `PiLp 1 Y`:

- **$\ell_1$-product distances, diameters, and total variation**: `PiLp.edist_one_eq_sum`, `PiLp.dist_one_eq_sum`, `PiLp.ediam_one_eq_sum`, `PiLp.isBounded_univ_one_iff`, `PiLp.diam_one_eq_sum`, `Metric.eVariationOn_piLp_one_eq_sum`.
- **Sequential geodesics and tree-projection rigidity**: `PiLp.sequentialGeodesic`, `PiLp.sequentialGeodesic_def`, `PiLp.sequentialGeodesic_apply`, `PiLp.sequentialGeodesic_apply_eq_left`, `PiLp.sequentialGeodesic_apply_eq_right`, `PiLp.isGeodesicSegment_sequentialGeodesic`, `PiLp.isGeodesicSpace_one`, `PiLp.isGeodesicSegment_one_proj_monotone`.
- **Sharp four-point constant of $\ell_1$-products**: `Metric.piLpOneExtremalQuadruple`, `Metric.fourPointDefect_extremalQuadruple`, `Metric.fourPointConst_piLp_one_eq`, `Metric.exists_fourPointDefect_eq_piLp_one`.
- **Sharp Rips constant of $\ell_1$-products of compact $\mathbb{R}$-trees & witnesses**: `Metric.ripsConst_piLp_one_le_sum_sub`, `Metric.ripsConst_piLp_one_of_isRealTree`, `Metric.fourPointConst_piLp_one_unitCube_fin_three`, `Metric.ripsConst_piLp_one_unitCube_fin_three`, `Metric.fourPointConst_piLp_one_dominantRect`, `Metric.ripsConst_piLp_one_dominantRect`.

**Public declarations** (extracted from source; the module docstring lists none)

`edist_one_eq_sum`, `dist_one_eq_sum`, `ediam_one_eq_sum`, `diam_one_eq_sum`, `isBounded_univ_one_iff`, `eVariationOn_piLp_one_eq_sum`, `prefixDist`, `sequentialParam`, `sequentialGeodesic`, `sequentialParam_eq_zero_of_le`, `sequentialParam_eq_one_of_ge`, `sequentialParam_eq_div_of_mem`, `sequentialGeodesic_apply_eq_left`, `sequentialGeodesic_apply_eq_right`, `isGeodesicSegment_sequentialGeodesic`, `isGeodesicSegment_one_proj_monotone`, `piLpOneExtremalQuadruple`, `fourPointDefect_extremalQuadruple`, `fourPointConst_piLp_one_eq`, `exists_fourPointDefect_eq_piLp_one`, `ripsConst_piLp_one_le_sum_sub`, `ripsConst_piLp_one_of_isRealTree`, `fourPointConst_piLp_one_unitCube_fin_three`, `ripsConst_piLp_one_unitCube_fin_three`, `fourPointConst_piLp_one_dominantRect`, `ripsConst_piLp_one_dominantRect`

**Literature-linked results**

- *theorem, close match* — Verifies l1 distance/diameter decompositions and constructs sequential geodesic segments in finite l1 products of geodesic spaces. (22 declarations; Michel, Rodríguez, Sigarreta & Villeta 2010; Väisälä 2005)
- *theorem, close match* — Computes exact four-point and Rips hyperbolicity constants for finite l1 products, finite-dimensional cubes, and dominant rectangles. (10 declarations; Michel, Rodríguez, Sigarreta & Villeta 2010; Väisälä 2005)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Michel, Rodríguez, Sigarreta & Villeta 2010](https://doi.org/10.1007/s12044-010-0048-6), *Gromov hyperbolicity in Cartesian product graphs*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*


### Blow-Up Differentiability and $C^{1,1}$ Conformality of Quasihyperbolic Isometries

`PaperLib.Analysis.GromovHyperbolicDomains.QuasihyperbolicBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/QuasihyperbolicBlowup.lean) · 5 public theorems · 1 definitions · 1,459 lines

This module establishes the first two analytic stages of the Martin--Osgood conformality theorem for quasihyperbolic isometries between proper connected open domains in finite-dimensional real inner product spaces, without invoking quasihyperbolic geodesic regularity:

- **Rational Gehring--Palka lower bound and quantitative local distortion (`PaperLib.Metric.dist_div_add_le_quasihyperbolicDist`, `PaperLib.Metric.dist_map_bounds_of_quasihyperbolicIsometry`, `PaperLib.Metric.locallyLipschitzOn_of_quasihyperbolicIsometry`)**: combining the ball segment upper bound on `Metric.quasihyperbolicDist` with the Gehring--Palka distance-ratio lower bound and the $1$-Lipschitz continuity of `Metric.boundaryDist` yields explicit two-sided local Euclidean distortion bounds with $1 + O(r)$ relative error on balls of radius $r \le \delta_\Omega(x)/16$, implying that every quasihyperbolic isometric embedding is locally Lipschitz.
- **Dyadic Apollonius blow-up and $C^1$ conformality (`PaperLib.Metric.contDiffOn_one_and_conformalAt_of_quasihyperbolicIsometry`)**: applying Apollonius's midpoint identity in an inner product space to dyadic difference quotients constructs a Cauchy blow-up limit preserving inner products via polarization of the squared norm identity. Expanding along an orthonormal basis yields Fréchet differentiability everywhere on $\Omega$, exact conformal norm scaling $\|Df(x)v\| = (\delta_{\Omega'}(f(x))/\delta_\Omega(x))\|v\|$, and local $C^{1, 1/2}$ regularity (hence `ContDiffOn ℝ 1 f Ω`).
- **Quantitative orthogonal polarization and $C^{1,1}$ regularity (`PaperLib.Metric.locallyLipschitzOn_fderiv_of_quasihyperbolicIsometry`)**: plugging the $O(r^{1/2})$ derivative oscillation into the quadratic orthogonality defect bounds the symmetric strain of $Df(x + z) - Df(x)$ by $O(r)$, and a three-point braid polarization identity upgrades the Taylor remainder to $O(\|h\|^2)$, proving `LocallyLipschitzOn Ω (fderiv ℝ f)`.

**Main declarations**

- `PaperLib.Metric.dist_div_add_le_quasihyperbolicDist`: rational Gehring--Palka lower bound $\mathrm{dist}(x, y) / (\delta_s(x) + \mathrm{dist}(x, y)) \le k_s(x, y)$.
- `PaperLib.Metric.dist_map_bounds_of_quasihyperbolicIsometry`: two-sided local Euclidean distortion bounds for maps preserving `Metric.quasihyperbolicDist`.
- `PaperLib.Metric.locallyLipschitzOn_of_quasihyperbolicIsometry`: local Lipschitz continuity of quasihyperbolic isometric maps.
- `PaperLib.Metric.contDiffOn_one_and_conformalAt_of_quasihyperbolicIsometry`: $C^1$ regularity, pointwise conformality, and boundary-distance scaling of `fderiv ℝ f`.
- `PaperLib.Metric.locallyLipschitzOn_fderiv_of_quasihyperbolicIsometry`: local Lipschitz continuity of `fderiv ℝ f` ($C^{1,1}$ regularity).

**Literature-linked results**

- *theorem, close match* — Establishes local bi-Lipschitz estimates, C1 regularity, conformality, and locally Lipschitz derivatives for quasihyperbolic isometries via infinitesimal blowup. (5 declarations; Martin 1985; Gehring & Osgood 1979; Bonk, Heinonen & Koskela 2018)

**Sources**: [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Martin 1985](https://doi.org/10.1090/s0002-9947-1985-0805959-2), *Quasiconformal and bi-Lipschitz homeomorphisms, uniform domains and the quasihyperbolic metric*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*; [Bonk, Heinonen & Koskela 2018](https://doi.org/10.24033/ast.505), *Uniformizing Gromov hyperbolic spaces*


### Pointed Gromov--Hausdorff Convergence of Quasihyperbolic Domains

`PaperLib.Analysis.GromovHyperbolicDomains.QuasihyperbolicConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/QuasihyperbolicConvergence.lean) · 9 public theorems · 0 definitions · 1,270 lines

This module develops the Herron--Richard--Snipes (2020) convergence theory for quasihyperbolic domains in finite-dimensional real normed spaces:

- **Uniform convergence of $1$-Lipschitz maps (`Metric.tendstoUniformlyOn_of_lipschitz_of_tendsto`, `Metric.tendstoUniformlyOn_of_lipschitz_of_isBounded`)**: pointwise convergence (or convergence on a dense subset) of $1$-Lipschitz maps upgrades to uniform convergence on totally bounded and compact sets, and hence on bounded sets in proper spaces.
- **Pointed Gromov--Hausdorff convergence from boundary-distance convergence (`Metric.tendstoPointedGH_quasihyperbolic_of_boundaryDist_div_tendstoUniformlyOn`, `Metric.tendstoPointedGH_quasihyperbolic_of_boundaryDist_sub_tendstoUniformlyOn`)**: if domains $V_j$ eventually exhaust every closed quasihyperbolic ball $K$ of $\Omega$ and $\delta_\Omega / \delta_{V_j} \to 1$ uniformly on $K$ (in particular, if $\delta_{V_j} \to \delta_\Omega$ uniformly on each $K$), then $(V_j, k_{V_j}; a)$ converges in the pointed Gromov--Hausdorff sense to $(\Omega, k_\Omega; a)$.
- **Normalized Arzelà--Ascoli limit domains (`Metric.exists_subseq_limitDomain_of_tendstoPointedGH_quasihyperbolic`, `Metric.exists_limitDomain_of_tendstoPointedGH_quasihyperbolic`)**: given domains $U_j$ with $\delta_{U_j}(0) = 1$ converging in the pointed Gromov--Hausdorff sense to $(U_{\lim}, k_{U_{\lim}}; 0)$, any subsequence has a further subsequence whose boundary-distance functions converge locally uniformly to a $1$-Lipschitz limit $\varphi$ whose $0$-component $D$ of $\{\varphi > 0\}$ has $\delta_D = \varphi|_D$ and is pointed isometric to $(U_{\lim}, k_{U_{\lim}}; 0)$.

**Main declarations**

- `Metric.tendstoUniformlyOn_of_lipschitz_of_tendsto_closure`, `Metric.tendstoUniformlyOn_of_lipschitz_of_tendsto`, `Metric.tendstoUniformlyOn_of_lipschitz_of_isCompact`, `Metric.tendstoUniformlyOn_of_lipschitz_of_isBounded`: uniform convergence of $1$-Lipschitz maps on totally bounded, compact, and bounded sets.
- `Metric.tendstoPointedGH_quasihyperbolic_of_boundaryDist_div_tendstoUniformlyOn'`, `Metric.tendstoPointedGH_quasihyperbolic_of_boundaryDist_div_tendstoUniformlyOn`, `Metric.tendstoPointedGH_quasihyperbolic_of_boundaryDist_sub_tendstoUniformlyOn`: pointed Gromov--Hausdorff convergence of quasihyperbolic domains from uniform ratio or boundary-distance convergence on closed quasihyperbolic balls.
- `Metric.exists_subseq_limitDomain_of_tendstoPointedGH_quasihyperbolic`, `Metric.exists_limitDomain_of_tendstoPointedGH_quasihyperbolic`: Arzelà--Ascoli extraction of a normalized limit domain $D$ pointed isometric to the pointed Gromov--Hausdorff limit.

**Literature-linked results**

- *theorem, close match* — Proves uniform convergence on compacta and pointed Gromov–Hausdorff convergence of rescaled quasihyperbolic domains to limit domains. (9 declarations; Bonk, Heinonen & Koskela 2018; Bonk & Kleiner 2005; Martin 1985)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Bonk, Heinonen & Koskela 2018](https://doi.org/10.24033/ast.505), *Uniformizing Gromov hyperbolic spaces*; [Bonk & Kleiner 2005](https://doi.org/10.1090/s0002-9939-05-07564-7), *Quasi-hyperbolic planes in hyperbolic groups*; [Martin 1985](https://doi.org/10.1090/s0002-9947-1985-0805959-2), *Quasiconformal and bi-Lipschitz homeomorphisms, uniform domains and the quasihyperbolic metric*


### Martin–Osgood Conformality of Quasihyperbolic Isometries and Classification

`PaperLib.Analysis.GromovHyperbolicDomains.QuasihyperbolicIsometryPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/QuasihyperbolicIsometryPillar.lean) · 11 public theorems · 0 definitions · 550 lines

This module formalizes the Martin–Osgood conformality theorem for surjective quasihyperbolic isometries between proper connected open domains in finite-dimensional real inner product spaces of dimension at least $2$, together with its complex and higher-dimensional classification corollaries and witnesses (under standard Lean axioms):

- **Martin–Osgood conformality theorem (`Metric.martinOsgood_conformal_of_quasihyperbolicIsometry`)**: every surjective quasihyperbolic isometry $f : (\Omega, k_\Omega) \to (\Omega', k_{\Omega'})$ between proper connected open subsets of a finite-dimensional real inner product space $E$ with $\dim_{\mathbb{R}} E \ge 2$ is $C^3$-smooth and conformal on $\Omega$, with differential norm $\|Df(x)v\| = (\delta_{\Omega'}(f(x)) / \delta_\Omega(x)) \|v\|$.
- **Complex planar dichotomy (`Metric.martinOsgood_complex_holomorphic_or_antiholomorphic`, `Metric.martinOsgood_complex_analytic_and_boundaryDist`)**: on proper connected open domains $\Omega, \Omega' \subsetneq \mathbb{C}$, $f$ is either holomorphic or antiholomorphic on $\Omega$ with nowhere-vanishing complex derivative and exact boundary-distance scaling $\delta_{\Omega'}(f(z)) = |f'(z)| \delta_\Omega(z)$ (or $|\overline{f}'(z)| \delta_\Omega(z)$).
- **Higher-dimensional Möbius rigidity (`Metric.martinOsgood_mobius_of_three_le_finrank`)**: for $\dim_{\mathbb{R}} E \ge 3$, combining the Martin–Osgood theorem with Liouville's theorem (`TauCeti.exists_eq_smul_linearIsometry_add_or_inversion_of_conformalAt`) shows that $f$ agrees on $\Omega$ with either a similarity $x \mapsto r A x + a$ or a similarity composed with a unit inversion centered outside $\Omega$.
- **Subtype isometry interface (`Metric.martinOsgood_of_isometryEquiv`, `Metric.martinOsgood_complex_of_isometryEquiv`, `Metric.martinOsgood_mobius_of_isometryEquiv`)**: ergonomic corollaries for `IsometryEquiv` maps `Φ : Ω ≃ᵢ Ω'` with `quasihyperbolicMetricSpace`.
- **Witnesses (under standard Lean axioms) (`Metric.quasihyperbolicDist_similarity_bijOn`, `Metric.quasihyperbolicDist_inv_compl_zero`, `Metric.quasihyperbolicDist_univ_eq_zero`, `Metric.exists_nonconformal_bijOn_univ_quasihyperbolicIsometry`)**: affine similarities, complex inversion on $\mathbb{C} \setminus \{0\}$, and sharpness of properness on $\mathbb{C}$.

**Main declarations**

- `Metric.quasihyperbolicDist_similarity_bijOn`: similarity bijections and quasihyperbolic isometry witnesses.
- `Metric.quasihyperbolicDist_inv_compl_zero`: complex inversion $z \mapsto z^{-1}$ as a surjective quasihyperbolic isometry of $\mathbb{C} \setminus \{0\}$.
- `Metric.quasihyperbolicDist_univ_eq_zero`, `Metric.exists_nonconformal_bijOn_univ_quasihyperbolicIsometry`: vanishing of `quasihyperbolicDist Set.univ` and a non-conformal affine bijection preserving it.
- `Metric.martinOsgood_conformal_of_quasihyperbolicIsometry`: Martin–Osgood (1986, Theorem 2.6) conformality and $C^3$-smoothness theorem.
- `Metric.martinOsgood_complex_holomorphic_or_antiholomorphic`, `Metric.martinOsgood_complex_analytic_and_boundaryDist`: planar holomorphic/antiholomorphic classification corollaries.
- `Metric.martinOsgood_mobius_of_three_le_finrank`: higher-dimensional ($\dim E \ge 3$) Möbius classification corollary.
- `Metric.martinOsgood_of_isometryEquiv`, `Metric.martinOsgood_complex_of_isometryEquiv`, `Metric.martinOsgood_mobius_of_isometryEquiv`: `IsometryEquiv` subtype corollaries.

**Literature-linked results**

- *theorem, exact match* — Proves the Martin–Osgood rigidity theorem showing that quasihyperbolic isometries are conformal, holomorphic/antiholomorphic on C, and Möbius in dimensions at least three. (11 declarations; Martin 1985; Gehring & Osgood 1979)

**Sources**: [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Martin 1985](https://doi.org/10.1090/s0002-9947-1985-0805959-2), *Quasiconformal and bi-Lipschitz homeomorphisms, uniform domains and the quasihyperbolic metric*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*


### Boundary Distance, Distance-Ratio Metric, and Quasihyperbolic Length

`PaperLib.Analysis.GromovHyperbolicDomains.QuasihyperbolicMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/QuasihyperbolicMetric.lean) · 57 public theorems · 6 definitions · 954 lines

Flags: 2 formalization caveats

This module develops the metric and analytic foundations of boundary distance, Seittenranta's distance-ratio metric, and the Gehring--Palka quasihyperbolic path length on open proper subsets of metric and real normed spaces, together with ball evaluations and comparison with the Poincaré hyperbolic path length on the complex unit disc:

- **Boundary distance (`Metric.boundaryDist`)**: for $s \subseteq X$ in a pseudometric space $X$, $\delta_s(x) = \mathrm{infDist}(x, s^c)$ is nonnegative, $1$-Lipschitz, continuous, and strictly positive at every $x \in s$ whenever $s$ is open and $s^c \neq \emptyset$.
- **Weighted distance-ratio and Seittenranta's theorem (`Metric.weightDistRatio`, `Metric.distRatio`, `Metric.distRatioMetricSpace`)**: for any positive $1$-Lipschitz weight $w : X \to \mathbb{R}$, $j_w(x, y) = \log(1 + \mathrm{dist}(x, y) / \min(w(x), w(y)))$ dominates $|\log w(x) - \log w(y)|$ and satisfies the triangle inequality. Specializing to $w = \delta_s$ on an open proper subset $s \subsetneq X$ yields a metric $j_s$ on $s$ inducing the ambient subspace topology, invariant under translations and nonzero scalar dilations in real normed spaces.
- **Quasihyperbolic density, length, and the Gehring--Palka lower bound (`Metric.quasihyperbolicDensity`, `Metric.quasihyperbolicLength`, `Metric.distRatio_le_quasihyperbolicLength`)**: integrating the quasihyperbolic density $\delta_s(x)^{-1}$ via `TauCeti.densityLength` yields an unoriented, affinely invariant path length $k_s(\gamma; a, b)$ dominating both $j_s(\gamma(a), \gamma(b))$ and $|\log \delta_s(\gamma(b)) - \log \delta_s(\gamma(a))|$ for $C^1$ paths in $s$, with equality attained along radial rays in punctured normed spaces $E \setminus \{0\}$.
- **Open balls and Poincaré hyperbolic comparison (`Metric.boundaryDist_ball`, `Metric.half_quasihyperbolicLength_le_hyperbolicLength`, `Metric.hyperbolicLength_le_quasihyperbolicLength`)**: on any open ball $B(c, r)$ in a nontrivial real normed space, $\delta_{B(c, r)}(x) = r - \mathrm{dist}(x, c)$; on the unit disc $B(0, 1) \subset \mathbb{C}$, the Poincaré length `TauCeti.hyperbolicLength` satisfies $\frac{1}{2} k_{B(0, 1)}(\gamma; a, b) \le \ell_{\mathbb{D}}(\gamma; a, b) \le k_{B(0, 1)}(\gamma; a, b)$.

**Main declarations**

- `Metric.boundaryDist`: boundary distance $\delta_s(x) = \mathrm{infDist}(x, s^c)$.
- `Metric.lipschitzWith_one_boundaryDist`, `Metric.abs_boundaryDist_sub_le`, `Metric.continuous_boundaryDist`, `Metric.boundaryDist_pos_of_isOpen`: $1$-Lipschitz continuity and strict positivity on open proper subsets.
- `Metric.weightDistRatio`, `Metric.abs_log_sub_le_weightDistRatio`, `Metric.weightDistRatio_triangle`: Seittenranta's weighted distance-ratio functional, logarithmic weight oscillation bound, and triangle inequality.
- `Metric.distRatio`, `Metric.distRatio_triangle`, `Metric.distRatioMetricSpace`, `Metric.distRatio_add_left`, `Metric.distRatio_smul₀`: geometric distance-ratio metric on open proper subsets, topology-compatible `MetricSpace` instance on `s`, and similarity invariance.
- `Metric.quasihyperbolicDensity`, `Metric.quasihyperbolicLength`: quasihyperbolic density $\delta_s(x)^{-1}$ and `TauCeti.densityLength`-based quasihyperbolic path length.
- `Metric.distRatio_le_quasihyperbolicLength`, `Metric.abs_log_boundaryDist_sub_le_quasihyperbolicLength`: Gehring--Palka distance-ratio and logarithmic boundary-distance lower bounds for $C^1$ curves.
- `Metric.quasihyperbolicLength_ray_compl_zero`, `Metric.quasihyperbolicLength_ray_compl_zero_eq_distRatio`: radial ray sharpness on $E \setminus \{0\}$ and concrete nontrivial witnesses on $\mathbb{R}$.
- `Metric.boundaryDist_ball`, `Metric.boundaryDist_unitBall`, `Metric.half_quasihyperbolicLength_le_hyperbolicLength`, `Metric.hyperbolicLength_le_quasihyperbolicLength`: open-ball boundary distance and two-sided comparison with `TauCeti.hyperbolicLength` on $B(0, 1) \subset \mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Establishes triangle and logarithm inequalities for j and boundary distance, similarity invariance, and comparisons with quasihyperbolic and hyperbolic lengths. (57 declarations; Gehring & Palka 1976; Gehring & Osgood 1979)

**Sources**: [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Gehring & Palka 1976](https://doi.org/10.1007/bf02786713), *Quasiconformally homogeneous domains*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*


### The Quasihyperbolic Metric Space, Properness, Infinitesimal Density, and Inradius

`PaperLib.Analysis.GromovHyperbolicDomains.QuasihyperbolicSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/QuasihyperbolicSpace.lean) · 54 public theorems · 4 definitions · 1,267 lines

Flags: 1 formalization caveat

This module develops the intrinsic quasihyperbolic metric $k_s$ on open proper connected subsets $s \subsetneq E$ of a real normed space $E$, together with the domain inradius $r(s)$:

- **Piecewise-$C^1$ integrability and Gehring--Palka bounds (`Metric.intervalIntegrable_quasihyperbolicSpeed_of_isPiecewiseC1On`, `Metric.distRatio_le_quasihyperbolicLength_of_isPiecewiseC1On`, `Metric.abs_log_boundaryDist_sub_le_quasihyperbolicLength_of_isPiecewiseC1On`)**: extends quasihyperbolic speed integrability, the Gehring--Palka distance-ratio lower bound, and logarithmic boundary-distance oscillation bounds from $C^1$ paths to piecewise-$C^1$ paths, alongside translation, dilation, linear isometry, and $C^1$ conformal density change laws for `Metric.quasihyperbolicLength`.
- **Quasihyperbolic extended and real distances (`Metric.quasihyperbolicEDist`, `Metric.quasihyperbolicDist`)**: defined by infimizing `Metric.quasihyperbolicLength` over piecewise-$C^1$ curves in $s$ parametrized on $[0, 1]$, satisfying symmetry, the triangle inequality, finiteness on open connected subsets, the Gehring--Palka lower bound $j_s(x, y) \le k_s(x, y)$, and Euclidean ball segment upper bounds.
- **Metric space structure, properness, and infinitesimal density (`Metric.quasihyperbolicMetricSpace`, `Metric.properSpace_quasihyperbolicMetricSpace`, `Metric.tendsto_quasihyperbolicDist_div_dist`)**: equips $(s, k_s)$ with a `MetricSpace` inducing the subspace topology, proves properness when $E$ is finite-dimensional, and establishes $\lim_{y \to x} k_s(x, y) / \|x - y\| = \delta_s(x)^{-1}$.
- **Similarity and $C^1$ conformal invariance (`Metric.quasihyperbolicDist_similarity`, `Metric.quasihyperbolicDist_eq_of_c1_diffeo`)**: invariance of $k_s$ under translations, nonzero dilations, linear isometric equivalences, similarities $x \mapsto b + c\,Q x$, and $C^1$ conformal diffeomorphisms.
- **Inradius (`Metric.inradius`)**: defines $r(s) = \sup_{x \in s} \delta_s(x) \in [0, \infty]$ in pseudometric spaces, with finiteness on bounded proper subsets, similarity scaling, and concrete witnesses on balls and punctured spaces.

**Main declarations**

- `Metric.intervalIntegrable_quasihyperbolicSpeed_of_isPiecewiseC1On`, `Metric.distRatio_le_quasihyperbolicLength_of_isPiecewiseC1On`, `Metric.abs_log_boundaryDist_sub_le_quasihyperbolicLength_of_isPiecewiseC1On`: piecewise-$C^1$ integrability and Gehring--Palka bounds.
- `Metric.quasihyperbolicLength_add_left`, `Metric.quasihyperbolicLength_smul₀`, `Metric.quasihyperbolicLength_linearIsometry`, `Metric.quasihyperbolicLength_eq_of_c1_density`: similarity and $C^1$ conformal transformation laws for quasihyperbolic path length.
- `Metric.quasihyperbolicEDist`, `Metric.quasihyperbolicDist`, `Metric.quasihyperbolicEDist_lt_top`, `Metric.quasihyperbolicDist_triangle`, `Metric.distRatio_le_quasihyperbolicDist`: extended and real-valued quasihyperbolic distances, finiteness, and Gehring--Palka lower bound.
- `Metric.quasihyperbolicDist_le_div_of_dist_lt_boundaryDist`, `Metric.quasihyperbolicDist_le_neg_log_of_dist_lt_boundaryDist`: Euclidean ball segment upper bounds.
- `Metric.quasihyperbolicMetricSpace`, `Metric.properSpace_quasihyperbolicMetricSpace`, `Metric.tendsto_quasihyperbolicDist_div_dist`: metric space structure, finite-dimensional properness, and infinitesimal quasihyperbolic density limit.
- `Metric.quasihyperbolicDist_add_left`, `Metric.quasihyperbolicDist_smul₀`, `Metric.quasihyperbolicDist_linearIsometry`, `Metric.quasihyperbolicDist_similarity`, `Metric.quasihyperbolicDist_eq_of_c1_diffeo`: similarity and conformal invariance of quasihyperbolic distance.
- `Metric.inradius`, `Metric.inradius_lt_top_of_isBounded`, `Metric.inradius_ball`: domain inradius, boundedness finiteness, similarity scaling, and open-ball evaluation.

**Literature-linked results**

- *theorem, close match* — Proves triangle inequality, finiteness on open connected domains, properness of the quasihyperbolic metric space, infinitesimal Euclidean asymptotics, and similarity invariance. (36 declarations; Gehring & Osgood 1979; Martin 1985; Heinonen & Rohde 1993)
- *theorem, broader than source* — Establishes piecewise-C1 path length bounds, inradius invariance properties, and invariance of quasihyperbolic length under translations, scalings, and linear isometries. (18 declarations; Gehring & Osgood 1979; Smith & Stegenga 1991)

**Sources**: [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*; [Martin 1985](https://doi.org/10.1090/s0002-9947-1985-0805959-2), *Quasiconformal and bi-Lipschitz homeomorphisms, uniform domains and the quasihyperbolic metric*; [Heinonen & Rohde 1993](https://doi.org/10.1017/s0305004100071681), *The Gehring–Hayman inequality for quasihyperbolic geodesics*; [Smith & Stegenga 1991](https://doi.org/10.5186/aasfm.1991.1625), *Exponential integrability of the quasi-hyperbolic metric on Hölder domains*


### Rips Slim Geodesic Triangles, Tripod Thin Geodesic Triangles, and Bridson–Haefliger Equivalence

`PaperLib.Analysis.GromovHyperbolicDomains.ThinTriangles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/ThinTriangles.lean) · 40 public theorems · 4 definitions · 796 lines

This module develops Rips $\delta$-slim and tripod $\delta$-thin geodesic triangles and spaces in pseudometric and geodesic spaces, establishes arclength point-selection and distance formulas along geodesic segments, proves the quantitative Bridson–Haefliger comparisons between Gromov $\delta$-hyperbolicity, tripod $\delta$-thinness, and Rips $\delta$-slimness with sharp constants, derives the equivalence of Gromov, thin-triangle, and Rips hyperbolicity on geodesic spaces, and exhibits nontrivial positive and negative geodesic witnesses on $\mathbb{R}$ and the Euclidean plane $\mathbb{R}^2$.

**Main declarations**

- `Metric.IsSlimGeodesicTriangle`, `Metric.isSlimGeodesicTriangle_def`, `Metric.isSlimGeodesicTriangle_iff`, `Metric.IsSlimGeodesicTriangle.nonneg`, `Metric.IsSlimGeodesicTriangle.mono`, `Metric.IsSlimGeodesicTriangle.perm_yz`, `Metric.IsSlimGeodesicTriangle.perm_xy`, `Metric.IsSlimGeodesicTriangle.rot`: Rips $\delta$-slim geodesic triangles, monotonicity in $\delta$, and side-permutation symmetries.
- `Metric.IsRipsHyperbolic`, `Metric.isRipsHyperbolic_def`, `Metric.isRipsHyperbolic_iff`, `Metric.IsRipsHyperbolic.nonneg`, `Metric.IsRipsHyperbolic.mono`: Rips $\delta$-hyperbolic pseudometric spaces where all geodesic triangles are $\delta$-slim.
- `Metric.IsThinGeodesicTriangle`, `Metric.isThinGeodesicTriangle_def`, `Metric.isThinGeodesicTriangle_iff`, `Metric.IsThinGeodesicTriangle.nonneg`, `Metric.IsThinGeodesicTriangle.mono`: tripod $\delta$-thin geodesic triangles controlled up to the Gromov products at all three vertices.
- `Metric.IsThinHyperbolic`, `Metric.isThinHyperbolic_def`, `Metric.isThinHyperbolic_iff`, `Metric.IsThinHyperbolic.nonneg`, `Metric.IsThinHyperbolic.mono`: tripod $\delta$-thin pseudometric spaces where all geodesic triangles are $\delta$-thin.
- `Metric.dist_geodesicSegment_eq_abs_sub_source`, `Metric.dist_geodesicSegment_eq_abs_sub_target`, `Metric.geodesicSegment_source_param_spec`, `Metric.exists_mem_Icc_dist_source_eq`, `Metric.geodesicSegment_target_param_spec`, `Metric.exists_mem_Icc_dist_target_eq`: arclength distance identities and explicit point-at-distance parameterizations along geodesic segments from either endpoint.
- `Metric.IsDeltaHyperbolic.isThinGeodesicTriangle`, `Metric.IsDeltaHyperbolic.isThinHyperbolic`, `Metric.IsThinGeodesicTriangle.isSlimGeodesicTriangle`, `Metric.IsThinHyperbolic.isRipsHyperbolic`, `Metric.IsSlimGeodesicTriangle.isThinGeodesicTriangle`, `Metric.IsRipsHyperbolic.isThinHyperbolic`, `Metric.IsThinHyperbolic.isDeltaHyperbolic`, `Metric.IsRipsHyperbolic.isDeltaHyperbolic`: quantitative Bridson–Haefliger implications between Gromov $\delta$-hyperbolicity, $4\delta$- and $\delta$-thinness, and $\delta$-slimness.
- `Metric.gromovHyperbolic_tfae`, `Metric.isGromovHyperbolicSpace_iff_exists_isThinHyperbolic`, `Metric.isGromovHyperbolicSpace_iff_exists_isRipsHyperbolic`, `Metric.isThinHyperbolic_real_zero`, `Metric.isRipsHyperbolic_real_zero`, `Metric.not_isThinHyperbolic_euclidean_fin_two`, `Metric.not_isRipsHyperbolic_euclidean_fin_two`: equivalence of Gromov, thin-triangle, and Rips hyperbolicity on geodesic spaces, together with nontrivial positive and negative geodesic witnesses on $\mathbb{R}$ and $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Proves equivalence among δ-hyperbolicity, Rips thin triangles, slim triangles, and thin geodesic triangles on geodesic metric spaces. (40 declarations; Väisälä 2005; Gromov 1987; Bonk & Schramm 2000)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Väisälä 2005](https://doi.org/10.1016/j.exmath.2005.01.010), *Gromov hyperbolic spaces*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Bonk & Schramm 2000](https://doi.org/10.1007/s000390050009), *Embeddings of Gromov hyperbolic spaces*


### John Domains, Uniform Domains, and the Gehring--Osgood Theorem

`PaperLib.Analysis.GromovHyperbolicDomains.UniformDomains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/GromovHyperbolicDomains/UniformDomains.lean) · 65 public theorems · 6 definitions · 903 lines

This module develops Fritz John's twisted-cone domains (`Metric.IsJohnCurve`, `Metric.IsJohnDomainWithCenter`, `Metric.IsJohnDomain`), Martio--Sarvas uniform domains (`Metric.IsUniformCurve`, `Metric.IsUniformDomain`), their structural hierarchy and canonical Euclidean examples and counterexamples, and the quantitative Gehring--Osgood two-sided quasihyperbolic bound along smooth uniform curves in real normed spaces:

- **John and uniform curves and domains (`Metric.IsJohnCurve`, `Metric.IsJohnDomainWithCenter`, `Metric.IsJohnDomain`, `Metric.IsUniformCurve`, `Metric.IsUniformDomain`)**: formulated in pseudometric spaces via `TauCeti.IsCurveJoining`, `eVariationOn`, and `Metric.boundaryDist`, with bounded-variation consequences and monotonicity in $A \ge 1$.
- **Path-connectedness, boundedness, and uniform-to-John inclusion (`Metric.IsJohnDomain.isPathConnected`, `Metric.IsUniformDomain.isPathConnected`, `Metric.IsJohnDomain.isBounded`, `Metric.IsUniformDomain.isJohnDomainWithCenter_of_dist_le`)**: John and nonempty uniform domains are path-connected; $A$-John domains with center $x_0$ satisfy $\mathrm{dist}(x, y) \le 2 A\,\delta_s(x_0)$ and are bounded; and bounded open proper $A$-uniform domains of diameter at most $D \ge 0$ are $\max(A, 2 A^2 D / \delta_s(x_0))$-John around any $x_0 \in s$.
- **Normed balls, real intervals, and the non-uniform convex planar strip (`Metric.isJohnDomainWithCenter_ball`, `Metric.isUniformDomain_Ioi_zero`, `Metric.not_isJohnDomain_Ioi_zero`, `Metric.isUniformDomain_Ioo`, `Metric.isJohnDomainWithCenter_Ioo`, `Metric.planarInfiniteStrip`, `Metric.not_isUniformDomain_planarInfiniteStrip`)**: open balls $B(c, r)$ in nontrivial real normed spaces are $1$-John with center $c$; $(0, \infty) \subset \mathbb{R}$ is $1$-uniform yet not $A$-John for any $A$; intervals $(a, b)$ ($a < b$) are $1$-uniform and $1$-John with center $(a + b) / 2$; and $\mathbb{R} \times (-1, 1) \subset \mathbb{R}^2$ is open and convex yet fails $A$-uniformity for every $A \in \mathbb{R}$.
- **Gehring--Osgood two-sided quasihyperbolic bound (`Metric.quasihyperbolicLength_le_of_uniform_speed`, `Metric.gehring_osgood_uniform_curve_bounds`)**: along smooth uniform curves in an open proper subset $s \subsetneq E$, $j_s(x, y) \le k_s(\gamma; 0, 1) \le 2 A (2 A + 1)\,j_s(x, y)$.

**Main declarations**

- `Metric.IsJohnCurve`, `Metric.IsJohnDomainWithCenter`, `Metric.IsJohnDomain`: $A$-John curves and domains in pseudometric spaces.
- `Metric.IsUniformCurve`, `Metric.IsUniformDomain`: $A$-uniform curves and domains in pseudometric spaces.
- `Metric.IsJohnDomainWithCenter.isPathConnected`, `Metric.IsJohnDomain.isPathConnected`, `Metric.IsUniformDomain.isPathConnected`: path-connectedness of John and nonempty uniform domains.
- `Metric.IsJohnDomainWithCenter.dist_center_le`, `Metric.IsJohnDomainWithCenter.dist_le`, `Metric.IsJohnDomain.isBounded`: radius/diameter bounds and boundedness of John domains.
- `Metric.IsUniformDomain.isJohnDomainWithCenter_of_dist_le`: inclusion of bounded open proper uniform domains into John domains.
- `Metric.isJohnDomainWithCenter_ball`, `Metric.isJohnDomain_ball`: open balls in nontrivial real normed spaces are $1$-John domains.
- `Metric.isUniformDomain_Ioi_zero`, `Metric.not_isJohnDomain_Ioi_zero`, `Metric.isUniformDomain_Ioo`, `Metric.isJohnDomainWithCenter_Ioo`: real interval examples.
- `Metric.planarInfiniteStrip`, `Metric.isOpen_planarInfiniteStrip`, `Metric.convex_planarInfiniteStrip`, `Metric.not_isUniformDomain_planarInfiniteStrip`: open convex planar infinite strip counterexample.
- `Metric.quasihyperbolicLength_le_of_uniform_speed`, `Metric.gehring_osgood_uniform_curve_bounds`: Gehring--Osgood quasihyperbolic bounds.

**Literature-linked results**

- *theorem, close match* — Characterizes John and uniform domains, proves boundedness and inclusion into balls/intervals, and separates uniform non-John rays and non-uniform infinite strips. (50 declarations; Gehring & Osgood 1979; Väisälä 1988)
- *theorem, close match* — Proves the Gehring–Osgood quasihyperbolic logarithmic length bound along uniform curves and supplies strip/ray boundary distance calculations. (15 declarations; Gehring & Osgood 1979; Väisälä 1988; Aikawa 2001)

**Sources**: [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Gehring & Osgood 1979](https://doi.org/10.1007/bf02798768), *Uniform domains and the quasi-hyperbolic metric*; [Väisälä 1988](https://doi.org/10.2748/tmj/1178228081), *Uniform domains*; [Aikawa 2001](https://doi.org/10.2969/jmsj/05310119), *Boundary Harnack principle and Martin boundary for a uniform domain*


