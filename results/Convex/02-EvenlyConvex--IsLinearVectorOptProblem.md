# Convex — EvenlyConvex – IsLinearVectorOptProblem

Area `PaperLib.Analysis.Convex` of DeepMind's PaperLib: 246 modules, 9,974 public theorems, 932 definitions. This file is part 2 of 5 (39 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EvenlyConvex/Basic` | 45 | Open Half-Spaces, Hull Calculus, and Evenly Convex Witnesses |
| `EvenlyConvex/Conjugate` | 105 | Generalized $c$-Conjugation, $e'$-Convexity, and Fenchel–Moreau Duality |
| `EvenlyConvex/Function` | 11 | Evenly Convex Extended-Real Functions: Separation, Hull Comparison, and Witnesses |
| `EvenlyConvex/Sets` | 87 | Evenly Convex Sets, Functions, and Hulls |
| `ExpEnvelope` | 25 | Convex Secant Envelopes for `Real.exp` and Lambert $W$ Gap Thresholds |
| `FenchelIntrinsic` | 3 | Finite-Dimensional Convex Separation and Relative-Interior Fenchel–Rockafellar Duality |
| `FenchelRockafellar` | 41 | Fenchel–Rockafellar Strong Duality and Moreau–Rockafellar Subdifferential Calculus |
| `FiniteDimConvergence` | 9 | Locally Uniform Convergence of Convex Functions on Finite-Dimensional Spaces |
| `FiniteMin` | 65 | Finite-Family Minimum Envelopes, Concave Superdifferentials, and Log-Sum-Exp Subgradients |
| `FractalReal/Basic` | 45 | Generalized Convexity Classes and Yang's Fractal Real Line |
| `FreeBoundaryConjugate` | 42 | Free-Boundary Potential and Area Integrand Fenchel Conjugates |
| `GAConvex` | 20 | Geometric--Arithmetic (`GA`-) Convexity and Second-Order Differential Criteria |
| `GGConvex` | 31 | Geometrically Convex Sets and Multiplicative (`GG`-) Convexity |
| `GaugeExtremals` | 10 | Bauer's Maximum Principle and Extremals of Gauges and Infimal Convolutions |
| `GeometricMedian` | 56 | Geometric Median and Fermat–Weber Optimization |
| `GiniMean` | 29 | Weighted and Unweighted Gini Means |
| `GlaeserWhitney` | 65 | The $C^{1,1}$ Glaeser–Whitney Almost-Minimal Extension Theorem in Hilbert Spaces |
| `HConvex` | 67 | `$h$`-Convex Functions and Generalized Hermite--Hadamard Inequalities |
| `HalfLineConjugate` | 82 | Half-Line Antiderivative Conjugates and Elastic BPR Latencies |
| `HalfspaceSeparation` | 8 | Topology-Free Algebraic Separation and Step-Linear Halfspaces |
| `HarmonicConvex` | 24 | Harmonically Convex Functions and Harmonic Hermite–Hadamard Inequalities |
| `HarmonicMConvex` | 54 | Toader $m$-Convex Sets and Harmonically $(\alpha, m)$-Convex Functions |
| `Herfindahl` | 97 | Herfindahl–Hirschman Concentration Index, Tsallis Order-2 Entropy, and Schur Convexity |
| `HermiteConvex` | 34 | Convex $C^2$ Triangle Densities and Hermite Interpolation |
| `HessianTaylor` | 56 | Fréchet Taylor Remainders, Hessian Coercivity, Separate Convexity, and Schur Positivity |
| `HigherOrderConvex/BessenyeiPales` | 59 | Bessenyei–Páles Signed-Measure Integral Characterization of Higher-Order Convexity |
| `HigherOrderConvex/Defs` | 67 | Divided-Difference Algebra and Popoviciu Higher-Order Convexity |
| `HilbertMetric` | 102 | Hilbert's Projective Metric and Two-Cone Birkhoff Contraction |
| `HoffmanMajorization` | 67 | Ordered Probability Simplex, Consecutive Partitions, and Block-Averaging Matrices |
| `HoffmanMatrix` | 30 | Hoffman Matrices and Block-Averaging Polytopes |
| `HoffmanQuadratic` | 7 | Marshall–Olkin–Arnold Quadratic-Form Characterization of Sorted Majorization |
| `HyperbolaInversion` | 20 | Continuous Ball-Union Reduction and Focal Hyperbola Branches in `ℂ` |
| `IntegralInequalities` | 79 | Integral and Functional Convexity Inequalities |
| `IntervalJensen` | 12 | Interval Jensen Endpoint Rigidity, Scaled Integrals, and Quantitative Variance Bounds |
| `IntervalJensen/Basic` | 19 | Interval Jensen Inequalities, Second-Order Uniform Convexity, and Probability Power Means |
| `IntervalJensen/Dragomir` | 38 | Dragomir Convex-Interpolation Inequalities |
| `IntrinsicCore` | 59 | Intrinsic Core, Convex Cone Faces, Associated Subspaces, and Relative Conical Halfspaces |
| `InverseProductLog` | 6 | Joint Convexity of Inverse-Product Logarithmic Functions |
| `IsLinearVectorOptProblem/Basic` | 24 | Linear Vector Optimization Problems and Solution Sets for Approximate Efficiency |

### Open Half-Spaces, Hull Calculus, and Evenly Convex Witnesses

`PaperLib.Analysis.Convex.EvenlyConvex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/EvenlyConvex/Basic.lean) · 45 public theorems · 4 definitions · 712 lines

Extending `PaperLib.Analysis.Convex.EvenlyConvex.Sets` (which defines `PaperLib.EvenlyConvex.IsEvenlyConvex` and `PaperLib.EvenlyConvex.evenlyConvexHull`), this module develops:

1. **Open half-spaces**: `PaperLib.EvenlyConvex.openHalfSpace`, convexity, openness, full-space criterion, and representation of closed half-spaces as countable intersections of open half-spaces.
2. **Separation and operation lemmas**: `PaperLib.EvenlyConvex.isEvenlyConvex_openHalfSpace`, `PaperLib.EvenlyConvex.IsEvenlyConvex.biInter`, `PaperLib.EvenlyConvex.isEvenlyConvex_closedHalfSpace`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_forall_notMem_exists_openHalfSpace`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_forall_notMem_exists_ne_zero_strongDual`, `PaperLib.EvenlyConvex.isEvenlyConvex_singleton_of_separatingDual`, and translation, negation, scaling, and product-equivalence rules.
3. **Evenly convex hull calculus**: `PaperLib.EvenlyConvex.isEvenlyConvex_iff_evenlyConvexHull_eq`, `PaperLib.EvenlyConvex.evenlyConvexHull_singleton_of_separatingDual`, `PaperLib.EvenlyConvex.Dense.evenlyConvexHull_eq_univ`, `PaperLib.EvenlyConvex.mem_evenlyConvexHull_iff_forall_openHalfSpace`, compatibility with translations, negation, scaling, Minkowski sums (`PaperLib.EvenlyConvex.evenlyConvexHull_add_evenlyConvexHull`), products (`PaperLib.EvenlyConvex.evenlyConvexHull_prod`), and support-function invariance.
4. **Benchmark and counterexample witnesses in `ℝ × ℝ`**: a salient pointed convex cone (`PaperLib.EvenlyConvex.nonEConvPointedCone`) that fails to be evenly convex, and two evenly convex sets (`PaperLib.EvenlyConvex.parabolaEpigraph`, `PaperLib.EvenlyConvex.posXAxis`) whose Minkowski sum is not evenly convex.

**Main definitions**

- `PaperLib.EvenlyConvex.openHalfSpace`: open half-space `{x : E | l x < α}` determined by `l : StrongDual ℝ E` and `α : ℝ`.
- `PaperLib.EvenlyConvex.nonEConvPointedCone`: a salient pointed convex cone in `ℝ × ℝ` that fails to be evenly convex.
- `PaperLib.EvenlyConvex.parabolaEpigraph`, `PaperLib.EvenlyConvex.posXAxis`: two evenly convex sets in `ℝ × ℝ` whose Minkowski sum is not evenly convex.

**Main results**

- Open half-space API: `PaperLib.EvenlyConvex.openHalfSpace_def`, `PaperLib.EvenlyConvex.mem_openHalfSpace`, `PaperLib.EvenlyConvex.convex_openHalfSpace`, `PaperLib.EvenlyConvex.isOpen_openHalfSpace`, `PaperLib.EvenlyConvex.openHalfSpace_eq_univ_iff`, and `PaperLib.EvenlyConvex.closedHalfSpace_eq_iInter_openHalfSpace`.
- Separation and linear operations: `PaperLib.EvenlyConvex.isEvenlyConvex_openHalfSpace`, `PaperLib.EvenlyConvex.IsEvenlyConvex.biInter`, `PaperLib.EvenlyConvex.isEvenlyConvex_closedHalfSpace`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_forall_notMem_exists_openHalfSpace`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_forall_notMem_exists_ne_zero_strongDual`, `PaperLib.EvenlyConvex.isEvenlyConvex_singleton_of_separatingDual`, `PaperLib.EvenlyConvex.isEvenlyConvex_vadd_iff`, `PaperLib.EvenlyConvex.IsEvenlyConvex.neg`, `PaperLib.EvenlyConvex.isEvenlyConvex_neg_iff`, `PaperLib.EvenlyConvex.IsEvenlyConvex.smul₀`, `PaperLib.EvenlyConvex.IsEvenlyConvex.smul`, and `PaperLib.EvenlyConvex.isEvenlyConvex_prod_iff`.
- Evenly convex hull calculus: `PaperLib.EvenlyConvex.isEvenlyConvex_iff_evenlyConvexHull_eq`, `PaperLib.EvenlyConvex.evenlyConvexHull_singleton_of_separatingDual`, `PaperLib.EvenlyConvex.Dense.evenlyConvexHull_eq_univ`, `PaperLib.EvenlyConvex.mem_evenlyConvexHull_iff_forall_openHalfSpace`, `PaperLib.EvenlyConvex.evenlyConvexHull_vadd`, `PaperLib.EvenlyConvex.evenlyConvexHull_neg`, `PaperLib.EvenlyConvex.evenlyConvexHull_smul₀`, `PaperLib.EvenlyConvex.evenlyConvexHull_smul`, `PaperLib.EvenlyConvex.evenlyConvexHull_add_evenlyConvexHull_subset`, `PaperLib.EvenlyConvex.evenlyConvexHull_add_left`, `PaperLib.EvenlyConvex.evenlyConvexHull_add_right`, `PaperLib.EvenlyConvex.evenlyConvexHull_add_evenlyConvexHull`, `PaperLib.EvenlyConvex.evenlyConvexHull_prod`, `PaperLib.EvenlyConvex.sSup_image_coe_evenlyConvexHull`, and `PaperLib.EvenlyConvex.forall_coe_lt_iff_evenlyConvexHull`.
- Planar counterexamples: `PaperLib.EvenlyConvex.not_isEvenlyConvex_nonEConvPointedCone`, `PaperLib.EvenlyConvex.isEvenlyConvex_parabolaEpigraph`, `PaperLib.EvenlyConvex.isEvenlyConvex_posXAxis`, and `PaperLib.EvenlyConvex.not_isEvenlyConvex_parabolaEpigraph_add_posXAxis`.

**Literature-linked results**

- *theorem, close match* — Basic structural properties of open half-space intersections, convexity hulls, and separation examples in R^2. (45 declarations; Daniilidis & Martinez-Legaz 2002; Goberna & Rodríguez 2005; Fajardo & Vidal 2016)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Daniilidis & Martinez-Legaz 2002](https://doi.org/10.1016/s0022-247x(02)00206-8), *Characterizations of evenly convex sets and evenly quasiconvex functions*; [Goberna & Rodríguez 2005](https://doi.org/10.1016/j.ejor.2003.12.028), *Analyzing linear systems containing strict inequalities via evenly convex hulls*; [Fajardo & Vidal 2016](https://doi.org/10.1080/02331934.2016.1167207), *Stable strong Fenchel and Lagrange duality for evenly convex optimization problems*


### Generalized $c$-Conjugation, $e'$-Convexity, and Fenchel–Moreau Duality

`PaperLib.Analysis.Convex.EvenlyConvex.Conjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/EvenlyConvex/Conjugate.lean) · 105 public theorems · 9 definitions · 1,458 lines

Classical Fenchel conjugation on a real topological vector space `E` dualizes lower semicontinuous proper convex functionals through continuous affine minorants `x ↦ xStar x - β`. Because evenly convex functionals can omit boundary points along supporting hyperplanes, Martínez-Legaz and Vicente-Pérez introduced the generalized coupling

**Main definitions**

- `PaperLib.EvenlyConvex.cCoupling`, `PaperLib.EvenlyConvex.cPrimeCoupling`: generalized couplings on `E × (StrongDual ℝ E × StrongDual ℝ E × ℝ)` and its transpose.
- `PaperLib.EvenlyConvex.cConj`, `PaperLib.EvenlyConvex.cPrimeConj`: generalized `c`- and `c'`-conjugates of extended-real functionals.
- `PaperLib.EvenlyConvex.IsEPrimeConvexFun`, `PaperLib.EvenlyConvex.ePrimeConvexFunHull`: `e'`-convex functions and their hulls on `StrongDual ℝ E × StrongDual ℝ E × ℝ`.
- `PaperLib.EvenlyConvex.IsEPrimeConvexSet`, `PaperLib.EvenlyConvex.ePrimeConvexSetHull`: `e'`-convex sets and their hulls in `(StrongDual ℝ E × StrongDual ℝ E × ℝ) × ℝ`.
- `PaperLib.EvenlyConvex.cSubdiff`: generalized `c`-subdifferential of a functional `f : E → EReal`.

**Main results**

- Coupling properties: `PaperLib.EvenlyConvex.cCoupling_def`, `PaperLib.EvenlyConvex.cPrimeCoupling_def`, `PaperLib.EvenlyConvex.cPrimeCoupling_eq`, `PaperLib.EvenlyConvex.cCoupling_of_lt`, `PaperLib.EvenlyConvex.cCoupling_of_le`, `PaperLib.EvenlyConvex.cCoupling_ne_bot`, `PaperLib.EvenlyConvex.cCoupling_eq_coe_iff`, `PaperLib.EvenlyConvex.cCoupling_eq_top_iff`, `PaperLib.EvenlyConvex.cCoupling_zero_left`, `PaperLib.EvenlyConvex.cCoupling_zero_dual`, `PaperLib.EvenlyConvex.cCoupling_add_le`, and `PaperLib.EvenlyConvex.cCoupling_mono_alpha`.
- Conjugate calculus and Galois adjunction: `PaperLib.EvenlyConvex.cConj_eq_ite_fenchelConjugate`, `PaperLib.EvenlyConvex.le_add_cConj`, `PaperLib.EvenlyConvex.le_add_cPrimeConj`, `PaperLib.EvenlyConvex.cConj_le_iff_cPrimeConj_le`, biconjugate and triple-conjugate identities, and `PaperLib.EvenlyConvex.cPrimeConj_eq_iSup_dom`.
- Dual ray hulls: `PaperLib.EvenlyConvex.isEPrimeConvexSet_zero_zero_pos_ge`, `PaperLib.EvenlyConvex.ePrimeConvexSetHull_zero_zero_pos_gt`, and `PaperLib.EvenlyConvex.ePrimeConvexSetHull_zero_zero_pos_univ`.
- Evenly convex Fenchel–Moreau duality: `PaperLib.EvenlyConvex.isEvenlyConvexFun_cElementary`, `PaperLib.EvenlyConvex.exists_cElementary_le_of_lt`, `PaperLib.EvenlyConvex.isEPrimeConvexFun_cConj`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_cPrimeConj`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.cPrimeConj_cConj_eq`, `PaperLib.EvenlyConvex.IsEPrimeConvexFun.cConj_cPrimeConj_eq`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_eq_cPrimeConj_cConj`, `PaperLib.EvenlyConvex.ePrimeConvexFunHull_eq_cConj_cPrimeConj`, and `PaperLib.EvenlyConvex.cConj_evenlyConvexFunHull`.
- Generalized `c`-subdifferential: `PaperLib.EvenlyConvex.mem_cSubdiff_iff_add_cConj_eq`, `PaperLib.EvenlyConvex.exists_proper_isEvenlyConvexFun_le_of_mem_cSubdiff`, `PaperLib.EvenlyConvex.eq_cPrimeConj_cConj_of_nonempty_cSubdiff`, and `PaperLib.EvenlyConvex.eq_evenlyConvexFunHull_of_nonempty_cSubdiff`.
- Real half-line separation: `PaperLib.EvenlyConvex.fenchelConjugate_erealIndicator_Ioi_eq_Ici`, `PaperLib.EvenlyConvex.cConj_erealIndicator_Ioi`, `PaperLib.EvenlyConvex.cConj_erealIndicator_Ici`, and `PaperLib.EvenlyConvex.cConj_erealIndicator_Ioi_ne_Ici`.

**Literature-linked results**

- *theorem, close match* — Fenchel-Moreau biconjugation duality, e-convex hull characterizations, and generalized subdifferential optimality theorems. (105 declarations; Volle, Martínez-Legaz & Vicente-Pérez 2013; Fajardo, Vicente-Pérez & Rodríguez 2011; Fajardo, Rodríguez & Vidal 2015; Fajardo & Vidal 2016)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Volle, Martínez-Legaz & Vicente-Pérez 2013](https://doi.org/10.1007/s10957-013-0395-4), *Duality for Closed Convex Functions and Evenly Convex Functions*; [Fajardo, Vicente-Pérez & Rodríguez 2011](https://doi.org/10.1007/s11750-011-0208-6), *Infimal convolution, c-subdifferentiability, and Fenchel duality in evenly convex optimization*; [Fajardo, Rodríguez & Vidal 2015](https://doi.org/10.1007/s10957-015-0775-z), *Lagrange Duality for Evenly Convex Optimization Problems*; [Fajardo & Vidal 2016](https://doi.org/10.1080/02331934.2016.1167207), *Stable strong Fenchel and Lagrange duality for evenly convex optimization problems*


### Evenly Convex Extended-Real Functions: Separation, Hull Comparison, and Witnesses

`PaperLib.Analysis.Convex.EvenlyConvex.Function` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/EvenlyConvex/Function.lean) · 11 public theorems · 1 definitions · 243 lines

Extending `PaperLib.Analysis.Convex.EvenlyConvex.Sets` (which defines `PaperLib.EvenlyConvex.IsEvenlyConvexFun` and `PaperLib.EvenlyConvex.evenlyConvexFunHull`), this module develops:

1. **Epigraph separation and stability**: `PaperLib.EvenlyConvex.isEvenlyConvexFun_iff_forall_notMem_exists_strongDual`, bounded indexed pointwise suprema (`PaperLib.EvenlyConvex.IsEvenlyConvexFun.biSup`), continuous linear preimages (`PaperLib.EvenlyConvex.IsEvenlyConvexFun.preimage`), and vertical real translations (`PaperLib.EvenlyConvex.IsEvenlyConvexFun.add_const`).
2. **Hahn–Banach comparison & hull characterization**: `PaperLib.EvenlyConvex.isEvenlyConvexFun_iff_evenlyConvexFunHull_eq` and `PaperLib.EvenlyConvex.clconvFun_le_evenlyConvexFunHull` comparing `ConvexAnalysis.clconvFun` (`PaperLib.Analysis.Convex.ClosedHull`) with `PaperLib.EvenlyConvex.evenlyConvexFunHull`.
3. **Non-lower-semicontinuous witness**: `PaperLib.EvenlyConvex.nonLscEvenlyConvexExample` on `ℝ`, which is evenly convex yet fails to be lower semicontinuous at `0`.

**Main definitions**

- `PaperLib.EvenlyConvex.nonLscEvenlyConvexExample`: concrete evenly convex function on `ℝ` that is not lower semicontinuous at `0`.

**Main results**

- `PaperLib.EvenlyConvex.isEvenlyConvexFun_iff_forall_notMem_exists_strongDual`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.biSup`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.preimage`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.add_const`.
- `PaperLib.EvenlyConvex.isEvenlyConvexFun_iff_evenlyConvexFunHull_eq`, `PaperLib.EvenlyConvex.clconvFun_le_evenlyConvexFunHull`.
- `PaperLib.EvenlyConvex.nonLscEvenlyConvexExample_def`, `PaperLib.EvenlyConvex.nonLscEvenlyConvexExample_of_neg`, `PaperLib.EvenlyConvex.nonLscEvenlyConvexExample_of_nonneg`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_nonLscEvenlyConvexExample`, `PaperLib.EvenlyConvex.not_lowerSemicontinuous_nonLscEvenlyConvexExample`.

**Literature-linked results**

- *theorem, close match* — Equivalence between evenly convex epigraphs and pointwise suprema of affine functions bounded on open half-spaces. (11 declarations; Volle, Martínez-Legaz & Vicente-Pérez 2013; Daniilidis & Martinez-Legaz 2002; Fajardo & Vidal 2016)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Volle, Martínez-Legaz & Vicente-Pérez 2013](https://doi.org/10.1007/s10957-013-0395-4), *Duality for Closed Convex Functions and Evenly Convex Functions*; [Daniilidis & Martinez-Legaz 2002](https://doi.org/10.1016/s0022-247x(02)00206-8), *Characterizations of evenly convex sets and evenly quasiconvex functions*; [Fajardo & Vidal 2016](https://doi.org/10.1080/02331934.2016.1167207), *Stable strong Fenchel and Lagrange duality for evenly convex optimization problems*


### Evenly Convex Sets, Functions, and Hulls

`PaperLib.Analysis.Convex.EvenlyConvex.Sets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/EvenlyConvex/Sets.lean) · 87 public theorems · 7 definitions · 1,077 lines

A subset `C` of a real topological vector space `E` is *evenly convex* (Fenchel, 1952) if it is the intersection of a family of open half-spaces; equivalently, every point `x₀ ∉ C` can be strictly separated from `C` by a continuous linear functional `xStar : StrongDual ℝ E`, meaning `∀ x ∈ C, xStar (x - x₀) < 0`. Every open convex set and (in a locally convex space) every closed convex set is evenly convex, while arbitrary intersections and finite Cartesian products preserve even convexity.

**Main definitions**

- `PaperLib.EvenlyConvex.IsEvenlyConvex`: even convexity of sets in `E`.
- `PaperLib.EvenlyConvex.evenlyConvexHull`: the evenly convex hull of a set `D ⊆ E`.
- `PaperLib.EvenlyConvex.IsEvenlyConvexFun`: even convexity of `f : E → EReal`.
- `PaperLib.EvenlyConvex.evenlyConvexFunHull`: the evenly convex hull of `f : E → EReal`.
- `PaperLib.EvenlyConvex.openDiskUnionPoint`, `PaperLib.EvenlyConvex.closedDiskSubPoint`, and `PaperLib.EvenlyConvex.halfPlaneUnionNegAxis`: concrete planar witnesses separating even convexity from openness, closedness, and bare convexity.

**Main results**

- Characterizations and closure properties of evenly convex sets: `PaperLib.EvenlyConvex.isEvenlyConvex_def`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_lt`, `PaperLib.EvenlyConvex.isEvenlyConvex_iff_eq_iInter_openHalfSpaces`, `PaperLib.EvenlyConvex.IsEvenlyConvex.convex`, `PaperLib.EvenlyConvex.isEvenlyConvex_empty`, `PaperLib.EvenlyConvex.isEvenlyConvex_univ`, `PaperLib.EvenlyConvex.isEvenlyConvex_iInter`, `PaperLib.EvenlyConvex.isEvenlyConvex_sInter`, `PaperLib.EvenlyConvex.isEvenlyConvex_inter`, `PaperLib.EvenlyConvex.isEvenlyConvex_setOf_lt`, `PaperLib.EvenlyConvex.isEvenlyConvex_setOf_le`, `PaperLib.EvenlyConvex.isEvenlyConvex_of_isOpen`, `PaperLib.EvenlyConvex.isEvenlyConvex_of_isClosed`, `PaperLib.EvenlyConvex.isEvenlyConvex_singleton`, and `PaperLib.EvenlyConvex.IsEvenlyConvex.prod`.
- Evenly convex set hull axioms and separation: `PaperLib.EvenlyConvex.evenlyConvexHull_def`, `PaperLib.EvenlyConvex.mem_evenlyConvexHull_iff`, `PaperLib.EvenlyConvex.isEvenlyConvex_evenlyConvexHull`, `PaperLib.EvenlyConvex.subset_evenlyConvexHull`, `PaperLib.EvenlyConvex.evenlyConvexHull_min`, `PaperLib.EvenlyConvex.evenlyConvexHull_mono`, `PaperLib.EvenlyConvex.IsEvenlyConvex.evenlyConvexHull_eq`, `PaperLib.EvenlyConvex.evenlyConvexHull_idem`, `PaperLib.EvenlyConvex.evenlyConvexHull_empty`, `PaperLib.EvenlyConvex.evenlyConvexHull_univ`, `PaperLib.EvenlyConvex.mem_evenlyConvexHull_iff_forall_strongDual`, and `PaperLib.EvenlyConvex.evenlyConvexHull_subset_closure`.
- Evenly convex functions and their hulls: `PaperLib.EvenlyConvex.isEvenlyConvexFun_def`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_iff`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.convex_epigraph`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_top`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_bot`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_const`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_iSup`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_sSup`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_of_lowerSemicontinuous`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_erealIndicator_iff`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_def`, `PaperLib.EvenlyConvex.isEvenlyConvexFun_evenlyConvexFunHull`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_le`, `PaperLib.EvenlyConvex.le_evenlyConvexFunHull`, `PaperLib.EvenlyConvex.IsEvenlyConvexFun.evenlyConvexFunHull_eq`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_mono`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_idem`, `PaperLib.EvenlyConvex.evenlyConvexFunHull_erealIndicator`, and `PaperLib.EvenlyConvex.evenlyConvexFunHull_le_of_isProper`.

**Literature-linked results**

- *theorem, close match* — Open-half-space intersection characterizations, preservation under preimages and closure operations, and non-evenly-convex counterexamples. (87 declarations; Daniilidis & Martinez-Legaz 2002; Goberna & Rodríguez 2005; Fajardo, Rodríguez & Vidal 2015; Volle, Martínez-Legaz & Vicente-Pérez 2013)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Daniilidis & Martinez-Legaz 2002](https://doi.org/10.1016/s0022-247x(02)00206-8), *Characterizations of evenly convex sets and evenly quasiconvex functions*; [Goberna & Rodríguez 2005](https://doi.org/10.1016/j.ejor.2003.12.028), *Analyzing linear systems containing strict inequalities via evenly convex hulls*; [Fajardo, Vicente-Pérez & Rodríguez 2011](https://doi.org/10.1007/s11750-011-0208-6), *Infimal convolution, c-subdifferentiability, and Fenchel duality in evenly convex optimization*; [Fajardo, Rodríguez & Vidal 2015](https://doi.org/10.1007/s10957-015-0775-z), *Lagrange Duality for Evenly Convex Optimization Problems*; [Volle, Martínez-Legaz & Vicente-Pérez 2013](https://doi.org/10.1007/s10957-013-0395-4), *Duality for Closed Convex Functions and Evenly Convex Functions*


### Convex Secant Envelopes for `Real.exp` and Lambert $W$ Gap Thresholds

`PaperLib.Analysis.Convex.ExpEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/ExpEnvelope.lean) · 25 public theorems · 3 definitions · 485 lines

Flags: 2 formalization caveats

This module develops the affine upper secant envelope `Real.expSecant` of the exponential function on a compact interval $[l, u]$, characterizes the convex hull of the exponential subgraph on $[l, u]$, quantifies the exact worst-case logarithmic secant gap `Real.expLogSecantMaxGap`, inverts the gap bound via the two real Lambert $W$ branches `Real.lambertExpWidth`, proves the first-order Taylor tangent lower bound for `Real.exp`, and supplies concrete numerical gap and width bounds.

**Main declarations**

- `Real.expSecant`, `Real.expSecant_def`, `Real.expSecant_left`, `Real.expSecant_self`, `Real.expSecant_right`, `Real.expSecant_eq_exp_mul`: affine secant envelope of `Real.exp` on $[l, u]$, endpoint evaluations, degenerate interval value, and multiplicative factorization.
- `Real.exp_le_expSecant`, `Real.exp_lt_expSecant`, `Real.expSecant_pos`, `Real.expSecant_mono_endpoints`: majorization on $[l, u]$, strict majorization on $(l, u)$, positivity, and monotonicity under interval enlargement.
- `Real.convex_expSecantSubgraph`, `Real.convexHull_expSubgraph_eq`: convexity of the secant subgraph and exact identification with the convex hull of the exponential subgraph on $[l, u]$.
- `Real.expLogSecantMaxGap`, `Real.expLogSecantMaxGap_def`, `Real.expLogSecantMaxGap_zero`, `Real.log_expSecant_sub_le`, `Real.exists_log_expSecant_sub_eq`, `Real.expLogSecantMaxGap_nonneg`, `Real.monotoneOn_expLogSecantMaxGap`: worst-case logarithmic gap $\ln(\mathrm{expSecant}(l, u, x)) - x$ on $[l, u]$, attainability, nonnegativity, and monotonicity on $[0, \infty)$.
- `Real.lambertExpWidth`, `Real.lambertExpWidth_def`, `Real.lambertExpWidth_pos`, `Real.expLogSecantMaxGap_lambertExpWidth`, `Real.log_expSecant_sub_le_of_sub_le_lambertExpWidth`: exact Lambert $W$ width threshold $W_0(-e^{-(1+\delta)}) - W_{-1}(-e^{-(1+\delta)})$ and logarithmic tolerance bound.
- `Real.exp_taylor_one_le`, `Real.exp_taylor_one_eq_iff`: first-order Taylor tangent lower bound $e^{\bar{x}}(x - \bar{x} + 1) \le e^x$ and equality characterization.
- `Real.exp_zero_lt_expSecant_neg_one_one`, `Real.expLogSecantMaxGap_two_lt_half`, `Real.two_lt_lambertExpWidth_half`: concrete majorization and numerical gap/width bounds.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for affine secant envelopes of the exponential function and Lambert W logarithmic gap thresholds. (25 declarations; Corless, Gonnet, Hare et al. 1996; McCormick 1976; Falk & Hoffman 1976)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Corless, Gonnet, Hare et al. 1996](https://doi.org/10.1007/bf02124750), *On the Lambert W function*; [McCormick 1976](https://doi.org/10.1007/bf01580665), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems*; [Falk & Hoffman 1976](https://doi.org/10.1287/moor.1.3.251), *A Successive Underestimation Method for Concave Minimization Problems*


### Finite-Dimensional Convex Separation and Relative-Interior Fenchel–Rockafellar Duality

`PaperLib.Analysis.Convex.FenchelIntrinsic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FenchelIntrinsic.lean) · 3 public theorems · 0 definitions · 501 lines

In a finite-dimensional real normed space `E`, every nonempty convex set has nonempty intrinsic interior (`Set.Nonempty.intrinsicInterior`). Consequently, any two disjoint nonempty convex sets can be separated by a nonzero linear functional (`Convex.exists_linearMap_sep_of_disjoint_convex`) without requiring either set to have nonempty ambient interior, and strong Fenchel–Rockafellar duality holds under Rockafellar's relative-interior qualification `(intrinsicInterior ℝ {x | f x ≠ ⊤} ∩ intrinsicInterior ℝ {x | g x ≠ ⊤}).Nonempty` (`Convex.fenchel_rockafellar_duality_intrinsicInterior`) as well as in coordinate Euclidean form with `TauCeti.piDotPairing` (`Convex.fenchel_rockafellar_duality_piDotPairing_intrinsicInterior`).

**Main declarations**

- `Convex.exists_linearMap_sep_of_disjoint_convex`: nonzero linear separation of arbitrary disjoint nonempty convex sets in a finite-dimensional real normed space.
- `Convex.fenchel_rockafellar_duality_intrinsicInterior`: finite-dimensional Fenchel–Rockafellar strong duality (`IsGreatest`) under overlapping intrinsic interiors of effective domains.
- `Convex.fenchel_rockafellar_duality_piDotPairing_intrinsicInterior`: coordinate Euclidean specialization for `ι → ℝ` (`[Fintype ι]`, in particular `Fin L → ℝ`) with `TauCeti.piDotPairing`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for finite-dimensional convex separation and relative-interior Fenchel-Rockafellar strong duality. (3 declarations; Rockafellar 1966; Fenchel 1949; Moreau 1965)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Rockafellar 1966](https://doi.org/10.1215/s0012-7094-66-03312-6), *Extension of Fenchel's duality theorem for convex functions*; [Fenchel 1949](https://doi.org/10.4153/cjm-1949-007-x), *On Conjugate Convex Functions*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*


### Fenchel–Rockafellar Strong Duality and Moreau–Rockafellar Subdifferential Calculus

`PaperLib.Analysis.Convex.FenchelRockafellar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FenchelRockafellar.lean) · 41 public theorems · 2 definitions · 957 lines

Pointwise addition of extended-real convex functionals is dual to infimal convolution of their Legendre–Fenchel conjugates. On arbitrary real dual pairs, weak Fenchel duality, Kuhn–Tucker primal–dual optimality, and the inclusions `∂f(x) + ∂g(x) ⊆ ∂(f + g)(x)` and `A⋆(∂g(A x)) ⊆ ∂(g ∘ A)(x)` hold unconditionally. On any real topological vector space (without local convexity), Rockafellar's local upper-boundedness qualification enables geometric Hahn–Banach separation in `G × ℝ` to close the duality gap, attain the dual optimum, and prove exact equality in the Moreau–Rockafellar chain/sum rules and conjugate convolution `(f + g)⋆ = f⋆ □ g⋆`.

**Main declarations**

- `TauCeti.weak_fenchel_duality_pointwise`, `TauCeti.weak_fenchel_duality_le_iInf`, `TauCeti.weak_fenchel_duality`: unconditional weak Fenchel duality on paired real vector spaces.
- `TauCeti.kuhn_tucker_fenchel_iff`, `TauCeti.isGreatest_and_eq_iInf_of_mem_subdifferential`: primal–dual Kuhn–Tucker subdifferential optimality equivalence and saddle-point attainment.
- `TauCeti.fenchel_rockafellar_duality`, `TauCeti.fenchel_rockafellar_duality_id`, `TauCeti.fenchel_rockafellar_duality_innerₗ`: strong Fenchel–Rockafellar duality (`IsGreatest`) on real topological vector spaces and real Hilbert spaces.
- `TauCeti.convex_epigraph_sub_dual_iff`, `TauCeti.mem_subdifferential_sub_dual_iff`, `TauCeti.mem_subdifferential_topDualPairing_toDual_iff`: dual-tilt epigraph and subdifferential invariance and Hilbert-space Riesz subdifferential translation.
- `TauCeti.subdifferential_add_subset`, `TauCeti.image_subdifferential_comp_subset`, `TauCeti.subdifferential_add_comp_eq`, `TauCeti.subdifferential_add_eq`, `TauCeti.subdifferential_add_coe_of_continuousAt`, `TauCeti.subdifferential_add_coe_of_continuous`, `TauCeti.subdifferential_innerₗ_add_eq`: unconditional inclusions and Moreau–Rockafellar chain/sum rules.
- `TauCeti.fenchelConjugate_add_le_infimalConv`, `TauCeti.fenchelConjugate_add_eq_infimalConv`, `TauCeti.isExactInfimalConv_fenchelConjugate_add`, `TauCeti.fenchelConjugate_innerₗ_add_eq_infimalConv`: `(f + g)⋆ = f⋆ □ g⋆` and dual attainment.
- `TauCeti.negSqrtRay`, `TauCeti.nonposIndicator`, `TauCeti.subdifferential_negSqrtRay_ssubset_add`: qualification-failure counterexample on `ℝ` (`∂f(0) + ∂g(0) = ∅ ⊂ ∂(f + g)(0) = Set.univ`).

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Fenchel-Rockafellar strong duality, infimal convolution, and Moreau-Rockafellar subdifferential calculus. (41 declarations; Rockafellar 1966; Moreau 1965; Attouch & Brézis 1986; Rockafellar 1970)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1966](https://doi.org/10.1215/s0012-7094-66-03312-6), *Extension of Fenchel's duality theorem for convex functions*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Attouch & Brézis 1986](https://doi.org/10.1016/s0924-6509(09)70252-1), *Duality for the Sum of Convex Functions in General Banach Spaces*; [Rockafellar 1970](https://doi.org/10.2140/pjm.1970.33.209), *On the maximal monotonicity of subdifferential mappings*


### Locally Uniform Convergence of Convex Functions on Finite-Dimensional Spaces

`PaperLib.Analysis.Convex.FiniteDimConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FiniteDimConvergence.lean) · 9 public theorems · 0 definitions · 579 lines

Multidimensional Rockafellar convergence theorems (Rockafellar, *Convex Analysis*, Theorem 10.8) and sharpness witnesses for pointwise convergent families of finite-valued convex functions on open subsets of finite-dimensional real normed vector spaces:

1. **Simplicial cross-polytope local boundedness**: Given an open subset `s` of a finite-dimensional real normed space `E`, `x₀ ∈ s`, and a family `f : ι → E → ℝ` along a proper filter `l` that is eventually convex on `s` and converges pointwise on `s` to `g`, there exist `R > 0` and `C ≥ 0` with `Metric.ball x₀ (2 * R) ⊆ s` such that `|g z| ≤ C` and eventually `|f i z| ≤ C` for all `z ∈ Metric.ball x₀ (2 * R)` (`ConvexOn.eventually_abs_le_of_tendsto`).
2. **Uniform local Lipschitz equicontinuity**: Translating to `0` and applying `ConvexOn.lipschitzOnWith_ball_of_abs_le` yields a uniform Lipschitz constant on `Metric.ball x₀ R` for `g` and eventually `f i` (`ConvexOn.eventually_lipschitzOnWith_of_tendsto`).
3. **Locally uniform and compact-uniform convergence (Rockafellar Theorem 10.8)**: Pointwise convergence of eventually convex functions on an open set `s ⊆ E` upgrades automatically to uniform convergence on a compact neighborhood of every point of `s` (`ConvexOn.exists_nhds_tendstoUniformlyOn_of_tendsto`), locally uniform convergence on `s` (`ConvexOn.tendstoLocallyUniformlyOn_of_tendsto`), uniform convergence on every compact `K ⊆ s` (`ConvexOn.tendstoUniformlyOn_of_tendsto`), and global locally uniform convergence when `s = univ` (`ConvexOn.tendstoLocallyUniformly_of_tendsto_univ`).
4. **Non-vacuity witness and sharpness counterexamples**: On any nontrivial finite-dimensional `E`, `x ↦ (1 + (n + 1)⁻¹) * ‖x‖ ^ 2` converges locally uniformly to `‖·‖ ^ 2` (`ConvexOn.tendstoLocallyUniformly_one_add_inv_mul_norm_sq`); on the infinite-dimensional Hilbert space `ℓ²`, the convex coordinate projections `x ↦ |x n|` converge pointwise to `0` yet fail uniform convergence on every open ball (`ConvexOn.not_exists_ball_tendstoUniformlyOn_lp`); and on the non-open closed interval `Set.Icc (0 : ℝ) 1`, `x ↦ x ^ (n + 1)` converges pointwise yet fails locally uniform convergence (`ConvexOn.not_tendstoLocallyUniformlyOn_Icc_pow`).

**Main declarations**

- Local bounds: `ConvexOn.eventually_abs_le_of_tendsto`, `ConvexOn.eventually_lipschitzOnWith_of_tendsto`
- Rockafellar Theorem 10.8: `ConvexOn.exists_nhds_tendstoUniformlyOn_of_tendsto`, `ConvexOn.tendstoLocallyUniformlyOn_of_tendsto`, `ConvexOn.tendstoUniformlyOn_of_tendsto`, `ConvexOn.tendstoLocallyUniformly_of_tendsto_univ`
- Witnesses and sharpness: `ConvexOn.tendstoLocallyUniformly_one_add_inv_mul_norm_sq`, `ConvexOn.not_exists_ball_tendstoUniformlyOn_lp`, `ConvexOn.not_tendstoLocallyUniformlyOn_Icc_pow`

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for simplicial local boundedness and locally uniform convergence of finite-dimensional convex functions. (9 declarations; Wijsman 1964; Wijsman 1966; Mosco 1969)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Wijsman 1964](https://doi.org/10.1090/s0002-9904-1964-11072-7), *Convergence of sequences of convex sets, cones and functions*; [Wijsman 1966](https://doi.org/10.1090/s0002-9947-1966-0196599-8), *Convergence of Sequences of Convex Sets, Cones and Functions. II*; [Mosco 1969](https://doi.org/10.1016/0001-8708(69)90009-7), *Convergence of convex sets and of solutions of variational inequalities*


### Finite-Family Minimum Envelopes, Concave Superdifferentials, and Log-Sum-Exp Subgradients

`PaperLib.Analysis.Convex.FiniteMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FiniteMin.lean) · 65 public theorems · 3 definitions · 882 lines

Finite-family pointwise minimum envelopes (`PaperLib.Convex.finsetMinEnvelope`) and active minimizer sets (`PaperLib.Convex.activeMinSet`), concave superdifferentials (`PaperLib.Convex.concaveSuperdiff`) bridged directly to `TauCeti.subdifferential`, Demyanov–Danskin active-branch supergradient theorems, weighted-sum and `Finset.logSumExp` / `Finset.softmax` subgradient composition rules, and nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main definitions**

- `PaperLib.Convex.finsetMinEnvelope`: pointwise minimum envelope of a finite nonempty family of real-valued functions.
- `PaperLib.Convex.activeMinSet`: set of active minimizer indices attaining `PaperLib.Convex.finsetMinEnvelope`.
- `PaperLib.Convex.concaveSuperdiff`: concave superdifferential with respect to a bilinear pairing.

**Main results**

- `PaperLib.Convex.finsetMinEnvelope_def`, `PaperLib.Convex.finsetMinEnvelope_eq_inf'`, `PaperLib.Convex.finsetMinEnvelope_singleton`, `PaperLib.Convex.finsetMinEnvelope_const`, `PaperLib.Convex.finsetMinEnvelope_le`, `PaperLib.Convex.le_finsetMinEnvelope`, `PaperLib.Convex.le_finsetMinEnvelope_iff`, `PaperLib.Convex.exists_mem_eq_finsetMinEnvelope`, `PaperLib.Convex.finsetMinEnvelope_mono`, `PaperLib.Convex.finsetMinEnvelope_antitone_finset`, `PaperLib.Convex.finsetMinEnvelope_add_const`, `PaperLib.Convex.finsetMinEnvelope_smul_nonneg`, `PaperLib.Convex.concaveOn_finsetMinEnvelope`, `PaperLib.Convex.continuousOn_finsetMinEnvelope`, `PaperLib.Convex.continuous_finsetMinEnvelope`, `PaperLib.Convex.activeMinSet_def`, `PaperLib.Convex.mem_activeMinSet_iff`, `PaperLib.Convex.activeMinSet_subset`, `PaperLib.Convex.activeMinSet_nonempty`, `PaperLib.Convex.activeMinSet_singleton`.
- `PaperLib.Convex.concaveSuperdiff_def`, `PaperLib.Convex.mem_concaveSuperdiff_iff`, `PaperLib.Convex.le_add_of_mem_concaveSuperdiff`, `PaperLib.Convex.mem_concaveSuperdiff_iff_isMaxOn_sub`, `PaperLib.Convex.mem_concaveSuperdiff_iff_neg_mem_subdifferential`, `PaperLib.Convex.mem_subdifferential_neg_iff_neg_mem_concaveSuperdiff`, `PaperLib.Convex.concaveSuperdiff_eq_neg_preimage_subdifferential`, `PaperLib.Convex.convex_concaveSuperdiff`, `PaperLib.Convex.isClosed_concaveSuperdiff`, `PaperLib.Convex.mem_concaveSuperdiff_of_affine`, `PaperLib.Convex.add_mem_concaveSuperdiff`, `PaperLib.Convex.smul_mem_concaveSuperdiff`, `PaperLib.Convex.mem_concaveSuperdiff_innerₗ_iff`, `PaperLib.Convex.mem_concaveSuperdiff_innerₗ_affine`, `PaperLib.Convex.concaveSuperdiff_innerₗ_affine_eq`, `PaperLib.Convex.isClosed_concaveSuperdiff_innerₗ`.
- `PaperLib.Convex.mem_concaveSuperdiff_finsetMinEnvelope_of_mem_activeMinSet`, `PaperLib.Convex.sum_smul_mem_concaveSuperdiff_finsetMinEnvelope`, `PaperLib.Convex.convexHull_iUnion_concaveSuperdiff_subset`, `PaperLib.Convex.mem_concaveSuperdiff_finsetMinEnvelope_inner_affine`, `PaperLib.Convex.sum_smul_mem_concaveSuperdiff_finsetMinEnvelope_inner_affine`.
- `PaperLib.Convex.sum_smul_mem_concaveSuperdiff`, `PaperLib.Convex.add_mem_subdifferential_coe`, `PaperLib.Convex.neg_sum_smul_mem_subdifferential`, `PaperLib.Convex.sum_softmax_mul_sub_le_logSumExp_sub`, `PaperLib.Convex.convexOn_logSumExp_neg_comp`, `PaperLib.Convex.convexOn_univ_logSumExp_neg_comp`, `PaperLib.Convex.continuousOn_logSumExp_neg_comp`, `PaperLib.Convex.continuous_logSumExp_neg_comp`, `PaperLib.Convex.le_logSumExp_neg_comp_add`, `PaperLib.Convex.neg_sum_softmax_smul_mem_subdifferential_logSumExp`, `PaperLib.Convex.neg_sum_softmax_smul_add_mem_subdifferential_logSumExp_add`, `PaperLib.Convex.le_logSumExp_neg_comp_add_inner`, `PaperLib.Convex.neg_sum_softmax_smul_mem_subdifferential_logSumExp_inner`, `PaperLib.Convex.neg_sum_softmax_smul_add_mem_subdifferential_logSumExp_add_inner`.
- Witnesses on `EuclideanSpace ℝ (Fin 2)`: `PaperLib.Convex.finsetMinEnvelope_fin_two_coord_eq_min`, `PaperLib.Convex.activeMinSet_fin_two_coord_diag`, `PaperLib.Convex.activeMinSet_fin_two_coord_strict`, `PaperLib.Convex.basis_zero_mem_concaveSuperdiff_fin_two_coord`, `PaperLib.Convex.basis_one_mem_concaveSuperdiff_fin_two_coord`, `PaperLib.Convex.midpoint_mem_concaveSuperdiff_fin_two_coord`, `PaperLib.Convex.neg_basis_zero_not_mem_concaveSuperdiff_fin_two_coord`, `PaperLib.Convex.two_basis_zero_not_mem_concaveSuperdiff_fin_two_coord`, `PaperLib.Convex.neg_basis_zero_mem_subdifferential_logSumExp_fin_two`, `PaperLib.Convex.pos_basis_zero_not_mem_subdifferential_logSumExp_fin_two`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Hiriart-Urruty & Lemaréchal 1993](https://doi.org/10.1007/978-3-662-02796-7), *Convex Analysis and Minimization Algorithms I*


### Generalized Convexity Classes and Yang's Fractal Real Line

`PaperLib.Analysis.Convex.FractalReal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FractalReal/Basic.lean) · 45 public theorems · 11 definitions · 788 lines

Reusable foundations for classical generalized convexity classes on real intervals and Yang's local-fractional ordered-field model `ℝ^α` (`0 < α ≤ 1`), proved under standard Lean axioms:

1. **Interval characterization of classical convexity**: `PaperLib.Convex.convexOn_iff_interval_ineq` expresses `ConvexOn ℝ V G` on a convex set `V ⊆ ℝ` via the one-parameter segment inequality `G (ζ * m₁ + (1 - ζ) * m₂) ≤ ζ * G m₁ + (1 - ζ) * G m₂` for `ζ ∈ [0, 1]`.
2. **Godunova–Levin functions (`Q(V)`) and `P`-functions (`P(V)`)**: `PaperLib.Convex.IsGodunovaLevinOn`, `PaperLib.Convex.IsPFunctionOn`, the inclusion `P(V) ⊆ Q(V)` (`PaperLib.Convex.IsPFunctionOn.isGodunovaLevinOn`), the inclusions of nonnegative convex and monotone functions into `P(V)` (`PaperLib.ConvexOn.isPFunctionOn_of_nonneg`, `PaperLib.MonotoneOn.isPFunctionOn_of_nonneg`), and the Dragomir–Pečarić–Persson midpoint-spike example `PaperLib.Convex.godunovaLevinSpike` (`PaperLib.Convex.isGodunovaLevinOn_godunovaLevinSpike`).
3. **`s`-Convex functions in the second sense (`K_s^2`, Breckner / Hudzik–Maligranda)**: `PaperLib.Convex.IsSConvexSecondOn`, identification with `ConvexOn ℝ V G` at `s = 1`, Hudzik–Maligranda nonnegativity for `0 < s < 1`, the `G 0 = 0` characterization for sub-convex combinations `ζ₁ + ζ₂ ≤ 1`, the power-offset family `PaperLib.Convex.powerOffsetFun`, and Pinheiro's bent-chord majorization `PaperLib.Convex.sConvexBentChord`.
4. **`s`-Godunova–Levin functions (`Q_{s_2}(V)`, Dragomir)**: `PaperLib.Convex.IsSGodunovaLevinOn`, boundary identifications `Q_0(V) = P(V)` and `Q_1(V) = Q(V)`, and exponent monotonicity `Q_{s₁}(V) ⊆ Q_{s₂}(V)` for `0 ≤ s₁ ≤ s₂ ≤ 1`.
5. **Yang's fractal real line `ℝ^α` (`0 < α ≤ 1`) and generalized `s`-convexity (`GK_s^2`)**: the ordered-ring model `PaperLib.Convex.FractalReal α` with canonical embedding `PaperLib.Convex.FractalReal.ofReal`, generalized convexity `PaperLib.Convex.IsFractalConvexOn`, and generalized `s`-convexity `PaperLib.Convex.IsFractalSConvexSecondOn`.

**Main definitions**

- `PaperLib.Convex.IsGodunovaLevinOn`: Godunova–Levin function class `Q(V)`.
- `PaperLib.Convex.godunovaLevinSpike`: Dragomir–Pečarić–Persson midpoint-spike function.
- `PaperLib.Convex.IsPFunctionOn`: `P`-function class `P(V)`.
- `PaperLib.Convex.IsSConvexSecondOn`: `s`-convex functions in the second sense `K_s^2(V)`.
- `PaperLib.Convex.powerOffsetFun`: Hudzik–Maligranda power-offset family on `[0, ∞)`.
- `PaperLib.Convex.sConvexBentChord`: Pinheiro's bent-chord interpolant on `[a, b]`.
- `PaperLib.Convex.IsSGodunovaLevinOn`: `s`-Godunova–Levin function class `Q_{s_2}(V)`.
- `PaperLib.Convex.FractalReal`, `PaperLib.Convex.FractalReal.ofReal`: Yang's ordered fractal real line `ℝ^α` and its canonical embedding from `ℝ`.
- `PaperLib.Convex.IsFractalConvexOn`: generalized convexity `GK_α(V)` for `ℝ^α`-valued functions.
- `PaperLib.Convex.IsFractalSConvexSecondOn`: generalized `s`-convexity `GK_s^2(V)` for `ℝ^α`-valued functions.

**Main results**

- `PaperLib.Convex.convexOn_iff_interval_ineq`: one-parameter interval characterization of `ConvexOn ℝ V G`.
- `PaperLib.Convex.isGodunovaLevinOn_godunovaLevinSpike`: the midpoint-spike function belongs to `Q([m₁, m₂])`.
- `PaperLib.Convex.IsPFunctionOn.isGodunovaLevinOn`, `PaperLib.ConvexOn.isPFunctionOn_of_nonneg`, `PaperLib.MonotoneOn.isPFunctionOn_of_nonneg`: inclusions between convex, monotone, `P`-, and Godunova–Levin classes.
- `PaperLib.Convex.isSConvexSecondOn_one_iff_convexOn`, `PaperLib.Convex.IsSConvexSecondOn.nonneg_of_lt_one`, `PaperLib.Convex.IsSConvexSecondOn.subconvex_iff_apply_zero_eq_zero`, `PaperLib.Convex.sConvexSecond_power_offset_mem`, `PaperLib.Convex.not_sConvexSecond_power_offset_of_neg`, `PaperLib.Convex.IsSConvexSecondOn.le_sConvexBentChord`: Hudzik–Maligranda theorems, power-offset sharpness, and Pinheiro's bent-chord bound.
- `PaperLib.Convex.isSGodunovaLevinOn_zero_iff_isPFunctionOn`, `PaperLib.Convex.isSGodunovaLevinOn_one_iff_isGodunovaLevinOn`, `PaperLib.Convex.IsSGodunovaLevinOn.mono`: boundary identifications and exponent monotonicity for `Q_{s_2}(V)`.
- `PaperLib.Convex.isFractalConvexOn_iff_convexOn`, `PaperLib.Convex.isFractalSConvexSecondOn_iff_isSConvexSecondOn`, `PaperLib.Convex.IsFractalSConvexSecondOn.subconvex_iff_apply_zero_eq_zero`, `PaperLib.Convex.IsFractalSConvexSecondOn.nonneg_of_lt_one`, `PaperLib.Convex.IsFractalSConvexSecondOn.mono_exponent`, `PaperLib.Convex.IsFractalSConvexSecondOn.mono_exponent_of_nonneg`, `PaperLib.Convex.fractalSConvexSecond_power_offset_mem`, `PaperLib.Convex.not_fractalSConvexSecond_power_offset_of_neg`: coordinate equivalences, nonnegativity, exponent monotonicity, and sharpness for `GK_α` and `GK_s^2`.

**Literature-linked results**

- *theorem, close match* — Establishes inclusion hierarchies, nonnegativity, bent-chord inequalities, and sharpness examples across Godunova–Levin, P-, and s-convex classes. (25 declarations; Pearce & Rubinov 1999; Radulescu, Radulescu & Alexandrescu 2009; Dragomir & Mond 1998; Pečarić, Proschan & Tong 1992)
- *theorem, close match* — Proves order and ring equivalences on FractalReal α alongside exponent monotonicity and characterizations of fractal s-convexity. (20 declarations; Mo, Sui & Yu 2014)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Pearce & Rubinov 1999](https://doi.org/10.1006/jmaa.1999.6593), *P-functions, Quasi-convex Functions, and Hadamard-type Inequalities*; [Radulescu, Radulescu & Alexandrescu 2009](https://doi.org/10.7153/mia-12-69), *On the Godunova-Levin-Schur class of functions*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Mo, Sui & Yu 2014](https://doi.org/10.1155/2014/636751), *Generalized Convex Functions on Fractal Sets and Two Related Inequalities*; [Dragomir & Mond 1998](https://doi.org/10.1515/dema-1998-0214), *Integral Inequalities of Hadamard Type for Log-Convex Functions*


### Free-Boundary Potential and Area Integrand Fenchel Conjugates

`PaperLib.Analysis.Convex.FreeBoundaryConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/FreeBoundaryConjugate.lean) · 42 public theorems · 7 definitions · 734 lines

This module computes exact Legendre–Fenchel conjugates and biconjugates for two model integrands arising in nonparametric minimal-surface free-boundary problems:

1. The lower semicontinuous, nonconvex step-ramp potential `g(t) = -t` for `t ≤ 0`, `g(t) = 0` for `0 < t < 1`, and `g(t) = -1` for `t ≥ 1`, whose Fenchel conjugate is `g^*(s) = s + 1` on `[-1, 0]` (and `⊤` elsewhere) and whose biconjugate is `g^{**}(t) = -min(t, 1)`, with strict convexification gap `{t | g^{**}(t) < g(t)} = (0, 1)`.
2. The nonparametric area integrand `Φ(z) = √(1 + ‖z‖²)` on an arbitrary real inner product space, together with its linear-growth bounds, convexity, exact Fenchel conjugate `Φ^*(p) = -√(1 - ‖p‖²)` for `‖p‖ ≤ 1` (and `⊤` for `‖p‖ > 1`), and the partial Fenchel conjugate of the coupled free-boundary integrand `Φ(z) + λ g(t)`.

**Public declarations** (extracted from source; the module docstring lists none)

`freeBoundaryPotential`, `freeBoundaryPotential_def`, `freeBoundaryPotential_apply`, `freeBoundaryPotential_of_nonpos`, `freeBoundaryPotential_of_Ico`, `freeBoundaryPotential_of_one_le`, `freeBoundaryPotential_zero`, `freeBoundaryPotential_one`, `neg_one_le_freeBoundaryPotential`, `antitone_freeBoundaryPotential`, `lowerSemicontinuous_freeBoundaryPotential`, `freeBoundaryPotential_nonpos_of_nonneg`, `freeBoundaryPotential_eq_neg_indicator_of_nonneg`, `freeBoundaryPotentialEReal`, `freeBoundaryPotentialEReal_def`, `freeBoundaryPotentialEReal_apply`, `freeBoundaryPotentialConjugate`, `freeBoundaryPotentialConjugate_def`, `freeBoundaryPotentialConjugate_eq`, `scaled_freeBoundaryPotentialConjugate_eq`, `fenchelConjugate_smul_freeBoundaryPotential`, `freeBoundaryPotentialBiconjugate`, `freeBoundaryPotentialBiconjugate_def`, `freeBoundaryPotentialBiconjugate_eq`, `freeBoundaryPotentialBiconjugate_le`, `setOf_freeBoundaryPotentialBiconjugate_lt`, `freeBoundaryPotentialBiconjugate_eq_of_not_mem_Ioo`, `areaIntegrand`, `areaIntegrand_def`, `areaIntegrand_apply`, `areaIntegrand_zero`, `areaIntegrand_pos`, `areaIntegrand_nonneg`, `norm_le_areaIntegrand`, `areaIntegrand_le_one_add_norm`, `convexOn_areaIntegrand`, `freeBoundaryIntegrand`, `freeBoundaryIntegrand_def`, `freeBoundaryIntegrand_apply`, `areaIntegrandConjugate` …

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Fenchel conjugates and biconjugates of step-ramp free-boundary potentials and nonparametric area integrands. (42 declarations; Alt & Caffarelli 1981; Moreau 1965; Fenchel 1949)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Ekeland & Témam 1999](https://doi.org/10.1137/1.9781611971088), *Convex Analysis and Variational Problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Alt & Caffarelli 1981](https://doi.org/10.1515/crll.1981.325.105), *Existence and regularity for a minimum problem with free boundary*; [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Fenchel 1949](https://doi.org/10.4153/cjm-1949-007-x), *On Conjugate Convex Functions*


### Geometric--Arithmetic (`GA`-) Convexity and Second-Order Differential Criteria

`PaperLib.Analysis.Convex.GAConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GAConvex.lean) · 20 public theorems · 3 definitions · 513 lines

Building on `PaperLib.Analysis.Convex.GGConvex`, this module develops `GA`-convex, `GA`-concave, and strictly `GA`-convex functions on geometrically convex subsets of `(0, ∞)`, proving the weighted AM--GM inclusion from `GG`-convexity into `GA`-convexity, exponential reparametrization `t ↦ H(e^t)`, and exact second-order differential characterizations via the sign of `H'(x) + x H''(x)`.

**Main definitions**

- `PaperLib.IsGAConvexOn`: geometric-arithmetic (`GA`-) convexity on a geometrically convex set `s`.
- `PaperLib.IsGAConcaveOn`: geometric-arithmetic (`GA`-) concavity on `s`.
- `PaperLib.IsStrictGAConvexOn`: strict geometric-arithmetic (`GA`-) convexity on `s`.

**Main results**

- `PaperLib.isGAConcaveOn_iff_neg`, `PaperLib.IsGGConvexOn.isGAConvexOn`, `PaperLib.IsStrictGGConvexOn.isStrictGAConvexOn`, `PaperLib.IsStrictGAConvexOn.isGAConvexOn`.
- `PaperLib.isGAConvexOn_iff_convexOn_comp_exp`, `PaperLib.isStrictGAConvexOn_iff_strictConvexOn_comp_exp`.
- `PaperLib.isGAConvexOn_iff_deriv_add_mul_deriv_deriv_nonneg`, `PaperLib.isGAConcaveOn_iff_deriv_add_mul_deriv_deriv_nonpos`, `PaperLib.isStrictGAConvexOn_of_deriv_add_mul_deriv_deriv_pos`.
- `PaperLib.isGAConvexOn_neg_log`, `PaperLib.isGAConcaveOn_neg_log`, `PaperLib.not_isGGConvexOn_neg_log`, `PaperLib.isGAConcaveOn_neg`, `PaperLib.not_isGAConvexOn_neg`.
- `PaperLib.exists_isGAConvexOn_and_isGAConcaveOn_not_isGGConvexOn`, `PaperLib.exists_isGAConcaveOn_not_isGAConvexOn`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Geometric--Arithmetic (GA-) Convexity and Second-Order Differential Criteria. (20 declarations; Niculescu 2000; Xi, Bai & Qi 2012; Niculescu 2011)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Beckenbach & Bellman 1965](https://doi.org/10.1007/978-3-662-35199-4), *Inequalities*; [Niculescu 2000](https://doi.org/10.7153/mia-03-19), *Convexity according to the geometric mean*; [Xi, Bai & Qi 2012](https://doi.org/10.1007/s00010-011-0114-x), *Hermite–Hadamard type inequalities for the m- and (α, m)-geometrically convex functions*; [Niculescu 2011](https://doi.org/10.1016/j.na.2011.08.066), *The Hermite–Hadamard inequality for log-convex functions*


### Geometrically Convex Sets and Multiplicative (`GG`-) Convexity

`PaperLib.Analysis.Convex.GGConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GGConvex.lean) · 31 public theorems · 4 definitions · 617 lines

This module develops geometrically convex subsets of `(0, ∞)`, multiplicatively convex (`PaperLib.IsGGConvexOn`), multiplicatively concave (`PaperLib.IsGGConcaveOn`), and strictly multiplicatively convex (`PaperLib.IsStrictGGConvexOn`) functions, logarithmic-exponential duality to classical convexity, and first-order elasticity monotonicity characterizations, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.IsGeomConvexSet`: geometric convexity of a subset `s ⊆ (0, ∞)`.
- `PaperLib.IsGGConvexOn`: multiplicative (`GG`-) convexity on a geometrically convex set `s`.
- `PaperLib.IsGGConcaveOn`: multiplicative (`GG`-) concavity on a geometrically convex set `s`.
- `PaperLib.IsStrictGGConvexOn`: strict multiplicative (`GG`-) convexity on `s`.

**Main results**

- `PaperLib.isGeomConvexSet_iff_ordConnected`, `PaperLib.IsGeomConvexSet.convex_preimage_exp`, `PaperLib.IsGeomConvexSet.convex_image_log`, `PaperLib.isGeomConvexSet_Ioi_zero`, `PaperLib.isGeomConvexSet_Ioo`, `PaperLib.isGeomConvexSet_Icc`.
- `PaperLib.IsStrictGGConvexOn.isGGConvexOn`, `PaperLib.isGGConvexOn_iff_convexOn_log_comp_exp`, `PaperLib.isStrictGGConvexOn_iff_strictConvexOn_log_comp_exp`, `PaperLib.isGGConcaveOn_iff_inv`.
- `PaperLib.isGGConvexOn_iff_monotoneOn_mul_deriv_div`, `PaperLib.isGGConcaveOn_iff_antitoneOn_mul_deriv_div`, `PaperLib.IsGeomConvexSet.isStrictGGConvexOn_of_strictMonoOn_mul_deriv_div`.
- `PaperLib.exists_isStrictGGConvexOn_Ioi_zero`, `PaperLib.exists_pos_isGGConcaveOn_not_isGGConvexOn`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Geometrically Convex Sets and Multiplicative (GG-) Convexity. (29 declarations; Niculescu 2000; Xi, Bai & Qi 2012; Niculescu 2011)
- *theorem, close match* — Theorems proved under standard Lean axioms in Geometrically Convex Sets and Multiplicative (GG-) Convexity. (2 declarations; Niculescu 2000; Xi, Bai & Qi 2012; Niculescu 2011)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Beckenbach & Bellman 1965](https://doi.org/10.1007/978-3-662-35199-4), *Inequalities*; [Niculescu 2000](https://doi.org/10.7153/mia-03-19), *Convexity according to the geometric mean*; [Xi, Bai & Qi 2012](https://doi.org/10.1007/s00010-011-0114-x), *Hermite–Hadamard type inequalities for the m- and (α, m)-geometrically convex functions*; [Niculescu 2011](https://doi.org/10.1016/j.na.2011.08.066), *The Hermite–Hadamard inequality for log-convex functions*


### Bauer's Maximum Principle and Extremals of Gauges and Infimal Convolutions

`PaperLib.Analysis.Convex.GaugeExtremals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GaugeExtremals.lean) · 10 public theorems · 0 definitions · 725 lines

Develops extremal structure for compact convex sets in locally convex topological vector spaces, sublevel sets of convex positively 1-homogeneous gauges, finite sums of gauges, and exact infimal convolutions of positively 1-homogeneous extended-real gauges, together with concrete two-dimensional polygonal and anisotropic witnesses on `ℝ × ℝ`.

**Main declarations**

- **Bauer's maximum principle**: `Convex.exists_mem_extremePoints_isMaxOn_of_isCompact`, `Convex.sSup_image_eq_sSup_image_extremePoints`.
- **Gauge sublevel and sum extremals**: `Convex.mem_extremePoints_sublevel_iff_strict`, `Convex.mem_extremePoints_add_gauge_of_left`, `Convex.mem_extremePoints_add_gauge_of_right`, `Convex.subset_extremePoints_add_gauge`.
- **Infimal-convolution extremals**: `Convex.extremePoints_infimalConv_subset`.
- **Concrete two-dimensional witnesses on `ℝ × ℝ`**: `Convex.mem_extremePoints_abs_add_abs_prod`, `Convex.mem_extremePoints_sum_gauge_prod`, `Convex.mem_extremePoints_infimalConv_anisotropic_prod`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for Bauer's maximum principle and extreme points of gauge sublevel sets, gauge sums, and infimal convolutions. (10 declarations; Bauer 1958; Krein & Milman 1940; Freund 1987)

**Sources**: [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Alfsen 1971](https://doi.org/10.1007/978-3-642-65009-3), *Compact Convex Sets and Boundary Integrals*; [Bourbaki 1987](https://openalex.org/W193286599), *Topological vector spaces. Chapters 1-5*; [Bauer 1958](https://doi.org/10.1007/bf01898615), *Minimalstellen von Funktionen und Extremalpunkte*; [Krein & Milman 1940](https://doi.org/10.4064/sm-9-1-133-138), *On extreme points of regular convex sets*; [Freund 1987](https://doi.org/10.1007/bf02591851), *Dual gauge programs, with applications to quadratic programming and the minimum-norm problem*


### Geometric Median and Fermat–Weber Optimization

`PaperLib.Analysis.Convex.GeometricMedian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GeometricMedian.lean) · 56 public theorems · 2 definitions · 1,058 lines

This module develops the convex analysis, differential optimality, subdifferential characterizations, uniqueness geometry, and explicit planar and scalar witnesses for the Fermat–Weber geometric median problem, unified with the canonical empirical Fréchet median and one-dimensional `L¹` median APIs in `ProbabilityTheory` / `PaperLib.ProbabilityTheory`:

1. **Fermat–Weber objective and geometric median**: `Convex.fermatWeberObj` and `Convex.IsGeometricMedian` (defined directly as membership in `PaperLib.ProbabilityTheory.empiricalFrechetMedianSet`), exact scaling/equivalence bridges with `PaperLib.ProbabilityTheory.empiricalFrechetMedianFunction`, `PaperLib.ProbabilityTheory.empiricalGeometricMedian`, and `ProbabilityTheory.IsGeometricMedian1D`, convexity of the objective and of its solution set, Lipschitz continuity, coercivity along `Bornology.cobounded` and `Filter.cocompact`, and global existence in proper normed spaces.
2. **Smoothness and optimality off anchor points**: Fréchet differentiability and gradient formula `∇ f(b) = ∑ i, ‖b - y i‖⁻¹ • (b - y i)` away from `Set.range y`, the exact unit-vector stationarity characterization, and the Weiszfeld fixed-point equation with positive total inverse weight.
3. **Subdifferential optimality at anchor points and the `120°` theorem**: characterization of `TauCeti.subdifferential` and `IsGeometricMedian` at an anchor `y i₀` via the unit-ball norm bound on the resultant unit vector `∑ j ≠ i₀, ‖y i₀ - y j‖⁻¹ • (y i₀ - y j)`, yielding the sharp `120°` (`inner ≤ -1/2`) criterion for three distinct points.
4. **Segment-intersection uniqueness, non-collinear strict convexity, and 1D medians**: strict triangle equality characterization via `segment ℝ a c`, strict uniqueness for four points on two intersecting segments, strict convexity and uniqueness for non-collinear configurations in strictly convex spaces, and interval optimality off anchors for even-size strictly monotone scalar data.
5. **Non-vacuity and sharpness witnesses**: concrete active and negative witnesses on `EuclideanSpace ℝ (Fin 2)` (symmetric square, exact `120°` obtuse triangle, equilateral triangle) and on `ℝ`.

**Main declarations**

- `Convex.fermatWeberObj`, `Convex.IsGeometricMedian`, `Convex.fermatWeberObj_eq_card_mul_empiricalFrechetMedianFunction`, `Convex.isGeometricMedian_iff_mem_empiricalFrechetMedianSet`, `Convex.isGeometricMedian_empiricalGeometricMedian`, `Convex.isGeometricMedian_iff_isGeometricMedian1D`, `Convex.convexOn_fermatWeberObj`, `Convex.lipschitzWith_fermatWeberObj`, `Convex.tendsto_fermatWeberObj_cocompact`, `Convex.exists_isGeometricMedian`.
- `Convex.hasFDerivAt_fermatWeberObj`, `Convex.hasGradientAt_fermatWeberObj`, `Convex.isGeometricMedian_iff_sum_unit_eq_zero_of_notMem_range`, `Convex.weiszfeld_fixed_point_of_isGeometricMedian`.
- `Convex.isGeometricMedian_anchor_iff`, `Convex.isGeometricMedian_finThree_anchor_iff_inner_le_neg_half`.
- `Convex.norm_sub_add_norm_sub_eq_iff`, `Convex.isStrictMin_of_two_segments`, `Convex.strictConvexOn_fermatWeberObj_of_not_collinear`, `Convex.existsUnique_isGeometricMedian_of_not_collinear`, `Convex.isGeometricMedian_of_mem_Ioo_even`.
- `Convex.isGeometricMedian_square_zero`, `Convex.isGeometricMedian_obtuseTriangle_zero`, `Convex.isGeometricMedian_equilateralTriangle_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for the Fermat-Weber geometric median, Weiszfeld stationarity, and anchor-point subdifferential optimality. (56 declarations; Weiszfeld & Plastria 2008; Kuhn 1973; Vardi & Zhang 2000)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Weiszfeld & Plastria 2008](https://doi.org/10.1007/s10479-008-0352-z), *On the point for which the sum of the distances to n given points is minimum*; [Kuhn 1973](https://doi.org/10.1007/bf01584648), *A note on Fermat's problem*; [Vardi & Zhang 2000](https://doi.org/10.1073/pnas.97.4.1423), *The multivariate L1-median and associated data depth*


### Weighted and Unweighted Gini Means

`PaperLib.Analysis.Convex.GiniMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GiniMean.lean) · 29 public theorems · 3 definitions · 606 lines

Flags: 1 formalization caveat

This module defines the weighted and unweighted two-parameter Gini means on finite index types `ι : Type*` together with the associated Gini deviation kernel `Convex.giniChi`, develops their basic algebraic, homogeneity, positivity, symmetry, and inversion properties, relates `s = 0` to `Convex.weightedPowerMean`, establishes the deviation-kernel characterization and general Minkowski subadditivity criteria, and records base-case bounds and counterexamples.

**Main declarations**

- Weighted and unweighted Gini means: `Convex.weightedGiniMean`, `Convex.weightedGiniMean_def`, `Convex.weightedGiniMean_apply_of_ne`, `Convex.weightedGiniMean_apply_self`, `Convex.giniMean`, `Convex.giniMean_def`, `Convex.giniMean_apply_of_ne`, `Convex.giniMean_apply_self`, `Convex.giniMean_eq_weightedGiniMean_const`.
- Bridge, positivity, constant, scaling, symmetry, and parameter-inversion laws: `Convex.weightedGiniMean_zero_eq_weightedPowerMean`, `Convex.weightedGiniMean_pos`, `Convex.giniMean_pos`, `Convex.weightedGiniMean_const`, `Convex.giniMean_const`, `Convex.weightedGiniMean_smul`, `Convex.giniMean_smul`, `Convex.weightedGiniMean_comm`, `Convex.giniMean_comm`, `Convex.weightedGiniMean_neg_params`, `Convex.giniMean_neg_params`.
- Gini deviation kernel: `Convex.giniChi`, `Convex.giniChi_def`, `Convex.giniChi_apply_of_ne`, `Convex.giniChi_apply_self`, `Convex.giniChi_one`, `Convex.giniChi_comm`, `Convex.sum_giniChi_div_weightedGiniMean`, `Convex.weightedGiniMean_le_of_sum_giniChi_nonpos`.
- Minkowski subadditivity and counterexamples: `Convex.weightedGiniMean_le_add_of_giniChi_convex`, `Convex.giniMean_le_add_of_giniChi_convex`, `Convex.weightedGiniMean_one_zero_add`, `Convex.giniMean_one_zero_add`, `Convex.giniMean_one_zero_le_add`, `Convex.weightedGiniMean_two_zero_le_add`, `Convex.giniMean_two_zero_le_add`, `Convex.giniMean_two_zero_le_add_fin2`, `Convex.not_global_giniMean_minkowski_of_neg_param`, `Convex.not_global_giniMean_holder_of_zero_max`.

**Literature-linked results**

- *theorem, close match* — Establishes the main identities, bounds, and structural theorems for weighted and unweighted two-parameter Gini means, Gini deviation kernels, and Minkowski inequalities. (27 declarations; Leach & Sholander 1978; Leach & Sholander 1983; Dresher 1953)

**Sources**: [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Leach & Sholander 1978](https://doi.org/10.1080/00029890.1978.11994526), *Extended Mean Values*; [Leach & Sholander 1983](https://doi.org/10.1016/0022-247x(83)90280-9), *Extended mean values II*; [Dresher 1953](https://doi.org/10.1215/s0012-7094-53-02026-2), *Moment spaces and inequalities*


### The $C^{1,1}$ Glaeser–Whitney Almost-Minimal Extension Theorem in Hilbert Spaces

`PaperLib.Analysis.Convex.GlaeserWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/GlaeserWhitney.lean) · 65 public theorems · 13 definitions · 1,458 lines

Flags: 7 formalization caveats

Explicit convex-duality construction and almost-minimality characterization for the Glaeser–Whitney $C^{1,1}$ extension problem on arbitrary subsets of a real Hilbert space (Daniilidis, Haddou, Le Gruyer, and Ley, 2018), together with the practical finite and Euclidean extension criteria:

1. **Glaeser–Whitney quantities & constants**: pairwise coefficients `glaeserWhitneyCoeffA` and `glaeserWhitneyCoeffB`, the tight Glaeser–Whitney modulus `glaeserWhitneyGamma1`, global gradient Lipschitz constant `gradLipConst`, the decoupled quotient constants `glaeserWhitneyK1` and `glaeserWhitneyK2`, the quadratic regularization modulus `glaeserWhitneyMu`, and the practical extension constant `cWConstant < 32`.
2. **Explicit convexified conjugate construction (`glaeserWhitneyConvexExtension`, `glaeserWhitneyExtension`)**: adding $(\bar{\mu}/2)\|\cdot\|^2$ converts the data on $S$ into an $M^{-1}$-strongly convex proper lower semicontinuous dual potential $\Phi$ whose Fenchel conjugate $F = \Phi^\star$ is globally convex with $(2\bar{\mu})$-Lipschitz gradient and interpolates $(\tilde{\alpha}, \tilde{v})$ on $S$; subtracting $(\bar{\mu}/2)\|\cdot\|^2$ recovers an explicit $C^{1,1}_{\bar{\mu}}$ interpolant $G$ via Moreau–Zălinescu cocoercivity.
3. **Almost-minimality (`glaeserWhitneyGamma1_univ_eq_gradLipConst`, `glaeserWhitney_extension_almostMinimal`)**: showing $\Gamma_1(\mathbb{H}, G, \nabla G) = \mathrm{Lip}(\nabla G)$ for every $C^{1,1}$ function and proving that `glaeserWhitneyExtension` achieves $\mathrm{Lip}(\nabla G) \le \frac{5 + \sqrt{29}}{2}\,\Gamma_1(S, \alpha, v)$ (via $(2 + \sqrt{5})\,\Gamma_1(S, \alpha, v)$).
4. **Practical criterion (`practical_whitney_extension`, `practical_whitney_extension_pos`, `practical_whitney_extension_euclidean`)**: any $1$-jet $(\alpha, v)$ on a nonempty subset $S$ of a Hilbert space (or `EuclideanSpace ℝ (Fin m)`) satisfying $\lVert v(p) - v(q)\rVert \le M\lVert p - q\rVert$ and $|\alpha(p) - \alpha(q) - \langle v(q), p - q\rangle| \le M\lVert p - q\rVert^2$ extends globally with Lipschitz gradient constant $c_W M < 32 M$.
5. **Witnesses**: a concrete non-affine, non-convex two-point extension on any `[Nontrivial H]` with positive gradient Lipschitz constant, and a countable sharpness example showing that the quadratic remainder bound cannot be dropped even when $K_2 = 0$.

**Main declarations**

- `Convex.glaeserWhitneyCoeffA`, `Convex.glaeserWhitneyCoeffB`, `Convex.glaeserWhitneyGamma1`, `Convex.gradLipConst`, `Convex.glaeserWhitneyK1`, `Convex.glaeserWhitneyK2`, `Convex.glaeserWhitneyMu`, `Convex.cWConstant`, `Convex.cWConstant_lt_32`.
- `Convex.glaeserWhitneyConvexExtensionWith`, `Convex.glaeserWhitneyExtensionWith`, `Convex.glaeserWhitneyConvexExtension`, `Convex.glaeserWhitneyExtension`, `Convex.glaeserWhitneyConvexExtensionWith_spec`, `Convex.glaeserWhitneyExtensionWith_spec`.
- `Convex.glaeserWhitneyGamma1_le_of_hasLipschitzGrad`, `Convex.glaeserWhitneyGamma1_univ_eq_gradLipConst`, `Convex.glaeserWhitney_extension_almostMinimal`, `Convex.glaeserWhitney_extension_almostMinimal_of_finite`.
- `Convex.practical_whitney_extension`, `Convex.practical_whitney_extension_pos`, `Convex.practical_whitney_extension_euclidean`.
- `Convex.glaeserWhitney_positive_witness`, `Convex.glaeserWhitney_sharpness_no_c11_extension`.

**Literature-linked results**

- *theorem, close match* — Almost-minimal Lipschitz constant bounds, exact C¹,¹ convex and general extension theorems (Daniilidis-Haddou-Le Gruyer-Ley), and finite/Euclidean extension criteria. (65 declarations; Daniilidis, Haddou, Le Gruyer & Ley 2018; Wells 1973; Dieudonné 1970; Frerick 2007)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton—Jacobi Equations, and Optimal Control*; [Daniilidis, Haddou, Le Gruyer & Ley 2018](https://doi.org/10.1090/proc/14012), *Explicit formulas for C¹,¹ Glaeser-Whitney extensions of 1-Taylor fields in Hilbert spaces*; [Wells 1973](https://doi.org/10.4310/jdg/1214431488), *Differentiable functions on Banach spaces with Lipschitz derivatives*; [Frerick 2007](https://doi.org/10.1515/crelle.2007.005), *Extension operators for spaces of infinite differentiable Whitney jets*; [Dieudonné 1970](https://doi.org/10.1007/bf02795491), *Sur un théorème de Glaeser*


### `$h$`-Convex Functions and Generalized Hermite--Hadamard Inequalities

`PaperLib.Analysis.Convex.HConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HConvex.lean) · 67 public theorems · 2 definitions · 999 lines

Reusable theory of Varošanec `$h$`-convex and `$h$`-concave functions on convex subsets of `ℝ`, algebraic and order closure, bridges to classical `ConvexOn` and `ConcaveOn`, Varošanec's power-function classification for `x ↦ x ^ r` relative to `t ↦ t ^ k`, the Sarikaya--Saglam--Yildirim Hermite--Hadamard inequalities, and separation witnesses:

1. **Core definitions and duality** (`Real.HConvexOn`, `Real.HConcaveOn`, `Real.hConvexOn_def`, `Real.hConvexOn_iff`, `Real.hConcaveOn_def`, `Real.hConcaveOn_iff`, `Real.hConcaveOn_iff_neg`): convex domains `s : Set ℝ` equipped with `f ((1 - t) * x + t * y) ≤ h (1 - t) * f x + h t * f y` (respectively the reverse inequality) for `t ∈ [0, 1]`, midpoint bounds, congruence, and subset restriction.
2. **Closure calculus and classical convexity bridges**: closure under addition, nonnegative scaling, pointwise supremum (when `0 ≤ h` on `[0, 1]`), comparison in `h` (when `0 ≤ f` on `s`), `OrdConnected` equivalences, exact equivalence `Real.HConvexOn s id f ↔ ConvexOn ℝ s f`, and the nonnegative super-identity inclusion `Real.ConvexOn.hConvexOn`.
3. **Varošanec's power-function classification**: `Real.hConvexOn_Ioi_rpow_rpow` and its exact `iff` characterizations on `(0, ∞)` and `(0, 1]`, plus the dual `$h$`-concave power criterion.
4. **Sarikaya--Saglam--Yildirim Hermite--Hadamard inequalities**: lower midpoint, upper endpoint, and combined double bounds on `[a, b]` and on arbitrary convex sets `s` containing `a < b`, specialization to `h(t) = t ^ k`, and direct recovery of `TauCeti.hermiteHadamardLowerDefect` / `TauCeti.hermiteHadamardUpperDefect` nonnegativity when `h = id`.
5. **Separation witnesses**: classical quadratic witness, strictly sublinear `x ^ (1 / 2)` witness on `[1, 4]` where classical Hermite--Hadamard fails on both sides while `$h$`-convex Hermite--Hadamard holds strictly, and sharp negative counterexamples for overly small `h`, nonpositive `h (1 / 2)`, and pointwise suprema with negative `h`.

**Main declarations**

- Definitions & basic API: `Real.HConvexOn`, `Real.HConcaveOn`, `Real.hConvexOn_def`, `Real.hConvexOn_iff`, `Real.hConcaveOn_def`, `Real.hConcaveOn_iff`, `Real.hConcaveOn_iff_neg`, `Real.hConvexOn_iff_neg`, `Real.HConvexOn.convex`, `Real.HConcaveOn.convex`, `Real.HConvexOn.apply_le`, `Real.HConcaveOn.le_apply`, `Real.HConvexOn.midpoint_le`, `Real.HConcaveOn.le_midpoint`, `Real.HConvexOn.neg`, `Real.HConcaveOn.neg`, `Real.HConvexOn.congr`, `Real.HConcaveOn.congr`, `Real.HConvexOn.congr_h`, `Real.HConcaveOn.congr_h`, `Real.HConvexOn.subset`, `Real.HConcaveOn.subset`.
- Closure & bridges: `Real.HConvexOn.add`, `Real.HConcaveOn.add`, `Real.HConvexOn.smul`, `Real.HConcaveOn.smul`, `Real.HConvexOn.sup`, `Real.HConcaveOn.inf`, `Real.HConvexOn.mono_h`, `Real.HConcaveOn.mono_h`, `Real.hConvexOn_iff_ordConnected`, `Real.hConcaveOn_iff_ordConnected`, `Real.hConvexOn_id_iff_convexOn`, `Real.hConcaveOn_id_iff_concaveOn`, `Real.ConvexOn.hConvexOn`, `Real.ConcaveOn.hConcaveOn`.
- Power-function criterion: `Real.hConvexOn_Ioi_rpow_rpow`, `Real.hConvexOn_Ioi_rpow_rpow_iff`, `Real.hConvexOn_Ioc_rpow_rpow`, `Real.hConvexOn_Ioc_rpow_rpow_iff`, `Real.hConcaveOn_Ioi_rpow_rpow`, `Real.hConcaveOn_Ioc_rpow_rpow`.
- Hermite--Hadamard inequalities: `Real.HConvexOn.hermiteHadamard_lower`, `Real.HConvexOn.hermiteHadamard_upper`, `Real.HConvexOn.hermiteHadamard_bounds`, `Real.HConcaveOn.hermiteHadamard_lower`, `Real.HConcaveOn.hermiteHadamard_upper`, `Real.HConcaveOn.hermiteHadamard_bounds`, `Real.HConvexOn.hermiteHadamard_lower_of_mem`, `Real.HConvexOn.hermiteHadamard_upper_of_mem`, `Real.HConvexOn.hermiteHadamard_bounds_of_mem`, `Real.HConcaveOn.hermiteHadamard_lower_of_mem`, `Real.HConcaveOn.hermiteHadamard_upper_of_mem`, `Real.HConcaveOn.hermiteHadamard_bounds_of_mem`, `Real.HConvexOn.hermiteHadamard_id_bounds`, `Real.HConvexOn.hermiteHadamardDefects_nonneg_of_id`, `Real.HConvexOn.hermiteHadamard_rpow_bounds`.
- Witnesses: `Real.hConvexOn_univ_id_sq`, `Real.hermiteHadamard_sq_zero_one_witness`, `Real.hConvexOn_Ioi_sqrt_rpow`, `Real.not_convexOn_Ioi_rpow_half`, `Real.not_hConvexOn_Ioi_id_rpow_half`, `Real.hermiteHadamard_rpow_half_one_four_witness`, `Real.not_hConvexOn_Ioc_rpow_two_rpow_two`, `Real.not_hConvexOn_Ioc_rpow_half_rpow_three_fourths`, `Real.not_hermiteHadamard_lower_of_neg_h`, `Real.exists_hConvexOn_sup_not_hConvexOn_of_neg_h`.

**Literature-linked results**

- *theorem, close match* — Algebraic and order closure of h-convexity, power-function classification, and generalized Hermite-Hadamard integral inequalities. (67 declarations; Varošanec 2007; Dragomir 2015)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Varošanec 2007](https://doi.org/10.1016/j.jmaa.2006.02.086), *On h-convexity*; [Dragomir 2015](https://doi.org/10.4067/s0716-09172015000400002), *Inequalities of Hermite-Hadamard Type for h-Convex Functions on Linear Spaces*


### Half-Line Antiderivative Conjugates and Elastic BPR Latencies

`PaperLib.Analysis.Convex.HalfLineConjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HalfLineConjugate.lean) · 82 public theorems · 8 definitions · 941 lines

Flags: 5 formalization caveats

Univariate Legendre--Fenchel conjugate theory for continuous monotone latency functions `τ : ℝ → ℝ` on `[0, ∞)`, bridging directly to `TauCeti.fenchelConjugate` and `TauCeti.subdifferential` for `innerₗ ℝ`, and specializing to elastic BPR and shifted-power congestion latencies and their `μ → 0⁺` asymptotic limits.

**Main declarations**

- **Antiderivative & coercivity**: `halfLineAntideriv`, `halfLineAntideriv_sub`, `hasDerivAt_halfLineAntideriv_of_pos`, `hasDerivWithinAt_halfLineAntideriv_Ici`, `continuousOn_halfLineAntideriv`, `hasDerivAt_halfLineAntideriv`, `halfLineAntideriv_add_mul_sub_le`, `halfLineAntideriv_add_mul_sub_lt`, `convexOn_Ici_halfLineAntideriv`, `strictConvexOn_Ici_halfLineAntideriv`, `IsHalfLineCoerciveLatency` (with `_def`, `_iff`, and projections).
- **Extended-real bridge & Fenchel duality**: `halfLineAntiderivExt`, `halfLineAntiderivConjDom`, `halfLineAntiderivConj`, `fenchelConjugate_halfLineAntiderivExt_ne_bot`, `fenchelConjugate_halfLineAntiderivExt_ne_top_iff`, `coe_halfLineAntiderivConj_eq_fenchelConjugate`, `halfLineAntiderivConj_nonneg`, `mem_halfLineAntiderivConjDom_of_le`, `mul_le_halfLineAntideriv_add_conj`, `mem_halfLineAntiderivConjDom_of_le_zero_val`, `halfLineAntiderivConj_of_le_zero_val`, `apply_mem_halfLineAntiderivConjDom`, `halfLineAntiderivConj_apply_eq`, `isGreatest_halfLineAntideriv_conj`, `halfLineAntideriv_eq_sSup_conj`, `convex_halfLineAntiderivConjDom`, `convexOn_halfLineAntiderivConj`, `monotoneOn_halfLineAntiderivConj`.
- **Right-inverse & differentiability**: `halfLineLatencyInv`, `halfLineLatencyInv_of_le_zero`, `halfLineAntiderivConjDom_eq_univ`, `halfLineLatencyInv_nonneg`, `halfLineLatencyInv_pos_iff`, `apply_halfLineLatencyInv_eq`, `halfLineLatencyInv_apply_eq`, `halfLineLatencyInv_eq_zero_or_apply_eq`, `le_apply_halfLineLatencyInv`, `halfLineLatencyInv_eq_iff`, `monotone_halfLineLatencyInv`, `strictMonoOn_halfLineLatencyInv`, `continuous_halfLineLatencyInv`, `halfLineAntiderivConj_eq_mul_sub`, `halfLineAntideriv_add_conj_eq_mul_iff`, `halfLineAntiderivConj_add_mul_sub_le`, `hasDerivAt_halfLineAntiderivConj`, `continuous_halfLineAntiderivConj`, `convexOn_univ_halfLineAntiderivConj`, `halfLineLatencyInv_mem_subdifferential`, `mem_subdifferential_halfLineAntiderivConj_iff`.
- **Elastic BPR & shifted-power latencies**: `elasticBprLatency`, `elasticBprLatency_zero`, `elasticBprLatency_one_div_four_eq_bprLatency`, `isHalfLineCoerciveLatency_elasticBprLatency`, `halfLineLatencyInv_elasticBprLatency`, `tendsto_elasticBprLatency_zero_of_lt`, `elasticBprLatency_self_cap`, `tendsto_elasticBprLatency_atTop_of_gt`, `shiftedPowerLatency`, `shiftedPowerLatency_zero`, `shiftedPowerLatency_one_div_four`, `isHalfLineCoerciveLatency_shiftedPowerLatency`, `halfLineLatencyInv_shiftedPowerLatency`, `tendsto_shiftedPowerLatency_atTop_of_pos`.
- **Witnesses**: `isHalfLineCoerciveLatency_affine_one`, `halfLineAntideriv_affine_one`, `halfLineLatencyInv_affine_one`, `halfLineAntiderivConj_affine_one`, `not_isHalfLineCoerciveLatency_const_one`, `two_notMem_halfLineAntiderivConjDom_const_one`, `fenchelConjugate_halfLineAntiderivExt_const_one_two`.

**Literature-linked results**

- *theorem, close match* — Differentiability, strict convexity, Legendre-Fenchel conjugate identities, and subdifferential characterizations for half-line antiderivatives of monotone latencies. (82 declarations; Como, Lovisari & Savla 2016; Bauschke & Combettes 2017; Zălinescu 2002)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Como, Lovisari & Savla 2016](https://doi.org/10.1016/j.trb.2016.06.007), *Convexity and robustness of dynamic traffic assignment and freeway network control*; [Beck & Teboulle 2012](https://doi.org/10.1137/100818327), *Smoothing and First Order Methods: A Unified Framework*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Zălinescu 2002](https://doi.org/10.1142/5021), *Convex Analysis in General Vector Spaces*


### Topology-Free Algebraic Separation and Step-Linear Halfspaces

`PaperLib.Analysis.Convex.HalfspaceSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HalfspaceSeparation.lean) · 8 public theorems · 2 definitions · 572 lines

This module proves topology-free separation theorems over arbitrary real vector spaces `E` under standard Lean axioms and connects step-linear functions (`PaperLib.StepAffine.IsStepLinear`) to asymmetric conical halfspaces:

1. **Algebraic Hahn--Banach separation via intrinsic core (`Convex.exists_linearMap_sep_of_intrinsicCore_nonempty`)**: two disjoint nonempty convex sets `Q` and `M` with `(Set.intrinsicCore Q).Nonempty` and `M ⊆ affineSpan ℝ Q` are separated by a linear functional `φ : E →ₗ[ℝ] ℝ` that is strictly greater on `Set.intrinsicCore Q` than on `M`.
2. **Aliprantis--Border cone-subspace separation (`ConvexCone.exists_linearMap_pos_zero_of_intrinsicCore_nonempty_disjoint`)**: a convex cone `Q` with nonempty intrinsic core and a disjoint subspace `M ⊆ Submodule.span ℝ (Q : Set E)` are separated by a nonzero linear functional `φ : E →ₗ[ℝ] ℝ` positive on `Set.intrinsicCore Q`, nonnegative on `Q`, and vanishing on `M`.
3. **Kakutani--Tukey / Stone separation by asymmetric conical halfspaces (`ConvexCone.exists_isAsymmetric_isHalfspace_sep`)**: disjoint convex cones `K₁, K₂` with `K₁` asymmetric are separated if and only if there exists an asymmetric conical halfspace `H` containing `K₁` and disjoint from `K₂`.
4. **Step-linear positivity cones (`Convex.IsStepLinear.posCone`)**: the strict positivity set `{y : E | 0 < u y}` of a step-linear function `u` is an asymmetric conical halfspace (`Convex.IsStepLinear.isAsymmetric_and_isHalfspace_posCone`).

**Main declarations**

- `Convex.exists_linearMap_sep_of_intrinsicCore_nonempty`, `ConvexCone.exists_linearMap_pos_zero_of_intrinsicCore_nonempty_disjoint`, `ConvexCone.exists_isAsymmetric_isHalfspace_sep`.
- `Convex.IsStepLinear.posCone`, `Convex.IsStepLinear.coe_posCone`, `Convex.IsStepLinear.mem_posCone_iff`, `Convex.IsStepLinear.isAsymmetric_and_isHalfspace_posCone`.
- `ConvexCone.exists_halfspace_finsuppPosOrthant_sep_neg`, `Convex.isAsymmetric_and_isHalfspace_finsuppCoord`.

**Literature-linked results**

- *theorem, close match* — Topology-free linear separation from nonempty intrinsic cores and asymmetric conical halfspace characterizations for step-linear maps. (8 declarations; Yu 1974; Bauschke, Borwein & Li 1999)

**Sources**: [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Bauschke, Borwein & Li 1999](https://doi.org/10.1007/s101070050083), *Strong conical hull intersection property, bounded linear regularity, Jameson's property (G), and error bounds in convex optimization*


### Harmonically Convex Functions and Harmonic Hermite–Hadamard Inequalities

`PaperLib.Analysis.Convex.HarmonicConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HarmonicConvex.lean) · 24 public theorems · 2 definitions · 602 lines

This module develops harmonically convex and harmonically concave real functions on subsets of `ℝ \ {0}`, proving cone and monotone-convex composition stability, reciprocal convexity duality on `[a, b] ⊆ (0, ∞)`, `[a, b] ⊆ (-∞, 0)`, and `(0, ∞)`, the reciprocal Jacobian change-of-variables formula, the harmonic Hermite–Hadamard double inequality, and subadditive fractional power bounds, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.HarmonicallyConvexOn`: harmonic convexity of `f : ℝ → ℝ` on `s ⊆ ℝ \ {0}`.
- `PaperLib.HarmonicallyConcaveOn`: harmonic concavity of `f : ℝ → ℝ` on `s ⊆ ℝ \ {0}`.

**Main results**

- `PaperLib.harmonicallyConcaveOn_iff_neg`, `PaperLib.HarmonicallyConvexOn.harmonicMean_le`, `PaperLib.HarmonicallyConvexOn.add`, `PaperLib.HarmonicallyConvexOn.smul`, `PaperLib.convexOn_comp_harmonicallyConvexOn`: negation duality, harmonic-mean midpoint bound, cone closure, and monotone-convex composition.
- `PaperLib.harmonicallyConvexOn_iff_convexOn_inv_Icc_pos`, `PaperLib.harmonicallyConvexOn_iff_convexOn_inv_Icc_neg`, `PaperLib.harmonicallyConvexOn_Ioi_zero_iff_convexOn_inv`: reciprocal convexity duality on positive intervals, negative intervals, and `(0, ∞)`.
- `PaperLib.concaveOn_hermiteHadamard_bounds`, `PaperLib.intervalIntegrable_div_sq_of_zero_notMem`, `PaperLib.integral_div_sq_eq_integral_inv`, `PaperLib.HarmonicallyConvexOn.hermiteHadamard_bounds`, `PaperLib.HarmonicallyConvexOn.hermiteHadamard_bounds_of_mem`, `PaperLib.HarmonicallyConcaveOn.hermiteHadamard_bounds`: reciprocal Jacobian substitution and İşcan's harmonic Hermite–Hadamard double inequalities.
- `PaperLib.abs_rpow_sub_rpow_le_of_lt`, `PaperLib.abs_one_sub_rpow_sub_rpow_le`, `PaperLib.exists_abs_rpow_sub_rpow_gt_of_one_lt`, `PaperLib.exists_harmonicallyConvexOn_and_not_harmonicallyConvexOn`: subadditive fractional power bounds, exponent sharpness at `α > 1`, and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicConvex (Harmonically Convex Functions and Harmonic Hermite--Hadamard Inequalities). (15 declarations; Niculescu & Persson 2004; Chu, Wang & Zhang 2011; Hanson & Mond 1982)
- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicConvex (Harmonically Convex Functions and Harmonic Hermite--Hadamard Inequalities). (9 declarations; Niculescu & Persson 2004; Chu, Wang & Zhang 2011; Hanson & Mond 1982)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Niculescu & Persson 2004](https://doi.org/10.14321/realanalexch.29.2.0663), *Old and New on the Hermite-Hadamard Inequality*; [Chu, Wang & Zhang 2011](https://doi.org/10.1002/mana.200810197), *The Schur multiplicative and harmonic convexities of the complete symmetric function*; [Hanson & Mond 1982](https://doi.org/10.1080/02522667.1982.10698716), *Further Generalizations of Convexity in Mathematical Programming*


### Toader $m$-Convex Sets and Harmonically $(\alpha, m)$-Convex Functions

`PaperLib.Analysis.Convex.HarmonicMConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HarmonicMConvex.lean) · 54 public theorems · 4 definitions · 941 lines

This module extends `PaperLib.Analysis.Convex.HarmonicConvex` with the general theory of Toader's $m$-convex sets in real modules, harmonically $m$-convex subsets of `ℝ` (including their star-shapedness toward `0` for `0 < m < 1` and sharpness at `m = 1`), and İşcan's harmonically $(\alpha, m)$-convex and harmonically $m$-convex real functions together with upper harmonic Hermite--Hadamard inequalities and sharpness of the $m$-weight, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.IsMConvexSet`: Toader's $m$-convexity for subsets of a real module.
- `PaperLib.IsHarmonicallyMConvexSet`: harmonically $m$-convex subsets of `ℝ \ {0}`.
- `PaperLib.HarmonicallyAlphaMConvexOn`: İşcan's harmonically $(\alpha, m)$-convex real functions.
- `PaperLib.HarmonicallyMConvexOn`: harmonically $m$-convex real functions.

**Main results**

- `PaperLib.isMConvexSet_one_iff_convex`, `PaperLib.isMConvexSet_zero_iff_starConvex`, `PaperLib.isMConvexSet_singleton_iff`, `PaperLib.IsMConvexSet.smul_mem`, `PaperLib.IsMConvexSet.inter`, `PaperLib.isMConvexSet_iInter`, `PaperLib.IsMConvexSet.linear_image`, `PaperLib.IsMConvexSet.prod`, `PaperLib.IsMConvexSet.add`, `PaperLib.IsMConvexSet.smul`: endpoint specializations and structural closure of Toader $m$-convex sets.
- `PaperLib.isHarmonicallyMConvexSet_Ioi_zero`, `PaperLib.isHarmonicallyMConvexSet_Ioc_zero`, `PaperLib.isHarmonicallyMConvexSet_one_Icc_pos`, `PaperLib.IsHarmonicallyMConvexSet.inter`, `PaperLib.isHarmonicallyMConvexSet_iff_isMConvexSet_inv`, `PaperLib.IsHarmonicallyMConvexSet.mul_mem`, `PaperLib.IsHarmonicallyMConvexSet.smul_subset`, `PaperLib.isHarmonicallyMConvexSet_one_Icc_not_smul_subset`: examples, reciprocal $m^{-1}$-convexity duality, star-shapedness for `0 < m < 1`, and sharpness at `m = 1`.
- `PaperLib.harmonicallyAlphaMConvexOn_one_iff`, `PaperLib.harmonicallyMConvexOn_one_iff`, `PaperLib.HarmonicallyMConvexOn.add`, `PaperLib.HarmonicallyMConvexOn.smul`, `PaperLib.HarmonicallyMConvexOn.sup`, `PaperLib.harmonicallyMConvexOn_id_Ioi`, `PaperLib.harmonicallyMConvexOn_sq_Ioi`, `PaperLib.harmonicallyMConvexOn_neg_inv_Ioi`, `PaperLib.harmonicallyMConvexOn_const_nonpos`: parameter reductions, cone/lattice closure, and model examples.
- `PaperLib.HarmonicallyAlphaMConvexOn.hermiteHadamard_le`, `PaperLib.HarmonicallyMConvexOn.hermiteHadamard_le`, `PaperLib.HarmonicallyMConvexOn.hermiteHadamard_le_Ioi`, `PaperLib.HarmonicallyMConvexOn.hermiteHadamard_le_unscaled_of_nonneg`, `PaperLib.exists_harmonicallyMConvexOn_gt_unscaled_hermiteHadamard`: İşcan's upper harmonic $(\alpha, m)$-convex and $m$-convex Hermite--Hadamard inequalities and sharpness of the $m$-weight.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicMConvex (Toader m-Convex Sets and Harmonically (alpha, m)-Convex Functions). (15 declarations; Set, Sardari, Özdemir & Rooin 2012; Niculescu & Persson 2004; Hanson & Mond 1982)
- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicMConvex (Toader m-Convex Sets and Harmonically (alpha, m)-Convex Functions). (15 declarations; Set, Sardari, Özdemir & Rooin 2012; Niculescu & Persson 2004; Hanson & Mond 1982)
- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicMConvex (Toader m-Convex Sets and Harmonically (alpha, m)-Convex Functions). (15 declarations; Set, Sardari, Özdemir & Rooin 2012; Niculescu & Persson 2004; Hanson & Mond 1982)
- *theorem, close match* — Proved harmonic-analytic and inequality results in Analysis.Convex.HarmonicMConvex (Toader m-Convex Sets and Harmonically (alpha, m)-Convex Functions). (9 declarations; Set, Sardari, Özdemir & Rooin 2012; Niculescu & Persson 2004; Hanson & Mond 1982)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Pečarić, Proschan & Tong 1992](https://doi.org/10.1016/s0076-5392(08)x6162-4), *Convex Functions, Partial Orderings, and Statistical Applications*; [Set, Sardari, Özdemir & Rooin 2012](https://doi.org/10.5666/kmj.2012.52.3.307), *On Generalizations of the Hadamard Inequality for (alpha, m)-Convex Functions*; [Hanson & Mond 1982](https://doi.org/10.1080/02522667.1982.10698716), *Further Generalizations of Convexity in Mathematical Programming*; [Niculescu & Persson 2004](https://doi.org/10.14321/realanalexch.29.2.0663), *Old and New on the Hermite-Hadamard Inequality*


### Herfindahl–Hirschman Concentration Index, Tsallis Order-2 Entropy, and Schur Convexity

`PaperLib.Analysis.Convex.Herfindahl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/Herfindahl.lean) · 97 public theorems · 6 definitions · 1,060 lines

Flags: 4 formalization caveats

This module develops the mathematical theory of the Herfindahl–Hirschman concentration index $H(p) = \sum_{x \in X} p(x)^2$, its normalized weight version $H_{\mathrm{norm}}(w) = \sum_{x \in X} \bigl(w(x) / \sum_{y \in X} w(y)\bigr)^2$, and its basis-point scaling $10000 \cdot H_{\mathrm{norm}}(w)$ over finite types `X : Type*`:

1. **Definitions and algebraic invariance**: `InformationTheory.herfindahlIndex`, `InformationTheory.marketShare`, `InformationTheory.normalizedHerfindahl`, `InformationTheory.basisPointsHerfindahl`, permutation invariance along equivalences, zero-sum scale invariance of `normalizedHerfindahl`, and evaluation on uniform and Dirac vectors.
2. **Exact Tsallis entropy of order 2 and variance decomposition**: the exact linear complementarity $H(p) = 1 - H_2(p)$ with order-$2$ Tsallis entropy (`InformationTheory.tsallisEntropy`), and the quadratic variance decomposition around the uniform distribution $|X|^{-1}$: $H(p) = |X|^{-1} + \sum_{x \in X} (p(x) - |X|^{-1})^2$.
3. **Sharp extremal bounds on probability distributions and the standard simplex**: sharp lower bound $|X|^{-1} \le H(p)$ and upper bound $H(p) \le 1$ on `ProbabilityTheory.IsProbDist p` and `Convexity.StdSimplex ℝ X`, with exact equality characterizations (uniform barycenter vs. Dirac vertices) and strict upper bound $H(p) < 1$ for full-support distributions on `[Nontrivial X]`.
4. **Strict Schur convexity and Robin Hood / Pigou–Dalton transfer monotonicity**: strict Schur convexity of `herfindahlIndex` on `Fin n → ℝ` via `Majorization.isStrictSchurConvexOn_sum_sq`, strict majorization monotonicity, the exact quadratic transfer identity $H(\mathrm{robinHood}(p, i, j, \delta)) = H(p) - 2\delta(p(i) - p(j) - \delta)$, and strict decrease under `TauCeti.IsAntitoneRobinHoodStep`.
5. **Slice and conditional concentration and uniform scaling ratio**: conditional slice distributions `InformationTheory.sliceDist`, slice Herfindahl index `InformationTheory.conditionalHerfindahl`, within-slice decomposition and coarse-graining aggregation bounds along fibers and product projections, product multiplicativity, and the uniform scaling ratio $H_{\mathrm{norm}}(\mathbf{1}_{X_2}) / H_{\mathrm{norm}}(\mathbf{1}_{X_1}) = |X_1| / |X_2|$.
6. **Non-vacuity witnesses on `Fin 2` and `Fin 3`**: concrete strict-gap, majorization, uniform ratio, and basis-point witnesses.

**Main declarations**

- `InformationTheory.herfindahlIndex`, `InformationTheory.marketShare`, `InformationTheory.normalizedHerfindahl`, `InformationTheory.basisPointsHerfindahl`
- `InformationTheory.herfindahlIndex_eq_one_sub_tsallisEntropy`, `InformationTheory.tsallisEntropy_two_eq_one_sub_herfindahlIndex`
- `InformationTheory.herfindahlIndex_eq_inv_card_add_sq_dev`
- `InformationTheory.inv_card_le_herfindahlIndex`, `InformationTheory.herfindahlIndex_eq_inv_card_iff`, `InformationTheory.herfindahlIndex_le_one`, `InformationTheory.herfindahlIndex_eq_one_iff`, `InformationTheory.herfindahlIndex_lt_one_of_nontrivial`
- `InformationTheory.isStrictSchurConvexOn_herfindahlIndex`, `InformationTheory.herfindahlIndex_lt_of_majorizedBy`, `InformationTheory.herfindahlIndex_lt_of_robinHood`
- `InformationTheory.sliceDist`, `InformationTheory.conditionalHerfindahl`, `InformationTheory.herfindahlIndex_eq_sum_fiber_mul_conditionalHerfindahl`, `InformationTheory.herfindahlIndex_le_herfindahlIndex_pushforward`, `InformationTheory.normalizedHerfindahl_uniform_ratio`
- `InformationTheory.exists_herfindahlIndex_strict_gap`

**Literature-linked results**

- *theorem, close match* — Schur convexity of the Herfindahl index, extremality on uniform and point-mass distributions, and exact identity with Tsallis order-2 entropy. (97 declarations; Michelini & Pickford 1985; Tsallis 1988; Rado 1952)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Michelini & Pickford 1985](https://doi.org/10.1080/01621459.1985.10478112), *Estimating the Herfindahl Index from Concentration Ratio Data*; [Tsallis 1988](https://doi.org/10.1007/bf01016429), *Possible generalization of Boltzmann-Gibbs statistics*; [Rado 1952](https://doi.org/10.1112/jlms/s1-27.1.1), *An Inequality*


### Convex $C^2$ Triangle Densities and Hermite Interpolation

`PaperLib.Analysis.Convex.HermiteConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HermiteConvex.lean) · 34 public theorems · 4 definitions · 887 lines

Flags: 1 formalization caveat

This module develops compactly supported symmetric tent ("triangle") second-derivative densities on bounded real intervals `(0, c)`, their twice-differentiable convex primitives, and $C^2$ convex Hermite interpolation of prescribed endpoint values, slopes, and nonnegative second derivatives:

1. **Triangle density (`Real.triangleDensity`)**: for `0 < c`, `0 < P`, and `τ ∈ (0, c)`, the continuous nonnegative tent density `t ↦ (P / min τ (c - τ)) * max 0 (1 - |t - τ| / min τ (c - τ))` supported inside `(0, c)` with total mass `P` (`Real.integral_triangleDensity`) and first moment `P * τ` (`Real.integral_mul_triangleDensity`), extended by `0` outside the admissible parameter regime.
2. **Triangle primitive (`Real.trianglePrimitive`)**: the second-order Volterra integral `x ↦ y₀ + d₀ * x + ∫ t in 0..x, triangleDensity c P τ t * (x - t)`, proved to be `ContDiff ℝ 2` (`Real.contDiff_two_trianglePrimitive`) and globally convex on `ℝ` (`Real.convexOn_univ_trianglePrimitive`), with exact first and second derivatives and exact endpoint data `(y₀, d₀, 0)` at `0` and `(y₀ + d₀ * c + P * (c - τ), d₀ + P, 0)` at `c`.
3. **Convex $C^2$ Hermite interpolation (`Real.exists_convex_contDiff_two_hermite`)**: given `a < b`, `0 ≤ s₀`, `0 ≤ s₁`, `d₀ < d₁`, and strict secant compatibility `y₁ - y₀ - d₀ * (b - a) ∈ (0, (d₁ - d₀) * (b - a))`, there exists `g : ℝ → ℝ` with `ContDiff ℝ 2 g` and `ConvexOn ℝ Set.univ g` matching `(y₀, d₀, s₀)` at `a` and `(y₁, d₁, s₁)` at `b`. A concrete worked instance on `[1, 3]` matching `(2, 1, 3)` at `1` and `(6, 5, 7)` at `3` is recorded as `Real.exists_convex_contDiff_two_hermite_benchmark`.

**Main declarations**

- `Real.triangleDensity`, `Real.triangleDensity_def`, `Real.triangleDensity_of_pos`, `Real.triangleDensity_of_not`, `Real.triangleDensity_symm`, `Real.continuous_triangleDensity`, `Real.triangleDensity_nonneg`, `Real.triangleDensity_le_peak`, `Real.triangleDensity_self`, `Real.triangleDensity_eq_zero_of_abs_ge`, `Real.triangleDensity_eq_zero_of_notMem_Ioo`, `Real.triangleDensity_zero`, `Real.triangleDensity_right`, `Real.triangleDensity_eq_zero_of_nonpos`, `Real.triangleDensity_eq_zero_of_le`, `Real.integral_triangleDensity`, `Real.integral_mul_triangleDensity`.
- `Real.trianglePrimitive`, `Real.trianglePrimitive_def`, `Real.trianglePrimitive_eq_sub`, `Real.hasDerivAt_trianglePrimitive`, `Real.deriv_trianglePrimitive`, `Real.differentiable_trianglePrimitive`, `Real.hasDerivAt_deriv_trianglePrimitive`, `Real.deriv2_trianglePrimitive`, `Real.differentiable_deriv_trianglePrimitive`, `Real.contDiff_two_trianglePrimitive`, `Real.convexOn_univ_trianglePrimitive`, `Real.trianglePrimitive_zero`, `Real.deriv_trianglePrimitive_zero`, `Real.deriv2_trianglePrimitive_zero`, `Real.trianglePrimitive_right`, `Real.deriv_trianglePrimitive_right`, `Real.deriv2_trianglePrimitive_right`.
- `Real.exists_convex_contDiff_two_hermite`, `Real.exists_convex_contDiff_two_hermite_benchmark`.

**Literature-linked results**

- *theorem, close match* — Positivity, total mass, C^2 smoothness, and existence of C^2 convex Hermite interpolants with prescribed endpoint values and derivatives. (34 declarations; Gavrilović 1975; Thakur 1978)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Gavrilović 1975](https://doi.org/10.1016/0022-247x(75)90095-5), *Optimal approximation of convex curves by functions which are piecewise linear*; [Thakur 1978](https://doi.org/10.1137/0134059), *Error Analysis for Convex Separable Programs: The Piecewise Linear Approximation and The Bounds on The Optimal Objective Value*


### Fréchet Taylor Remainders, Hessian Coercivity, Separate Convexity, and Schur Positivity

`PaperLib.Analysis.Convex.HessianTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HessianTaylor.lean) · 56 public theorems · 3 definitions · 983 lines

Coordinate-free second-order Taylor analysis, convex compactness separation, Young absorption, separate-convexity gradient growth, and block Schur-complement positivity on real normed and inner product spaces:

1. **Fréchet Taylor remainder (Bregman divergence)**: `Convex.taylorRemainder`, linearity, affine invariance, integral representation via `fderiv ℝ (fderiv ℝ f)`, and two-sided quadratic bounds.
2. **Strict positive-definite Hessians**: `strictConvexOn_of_hessian_pos`, finite-dimensional compact uniform coercivity `exists_hessian_coercive_on_compact`, and ray-monotonicity.
3. **Mazur separation and Young absorption**: compactness and open-convex containment of `closedConvexHull ℝ K` with positive `Metric.cthickening`, and sharp `youngEpsilonConst`.
4. **Separate convexity and Dacorogna's Proposition 2.32**: `Convex.IsSeparatelyConvex` (with `EuclideanSpace` / `Matrix` bridges) and `p`-growth gradient bounds on `ι → ℝ`, normed spaces, coordinate isomorphisms, and Frobenius-normed matrices.
5. **Schur-complement positive-definiteness** (`schur_quadratic_pos_iff`, nontrivial-space, coercive, quantitative, and matrix forms) and `[Nontrivial]` non-vacuity / sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`taylorRemainder`, `taylorRemainder_def`, `taylorRemainder_self`, `_root_.HasFDerivAt.taylorRemainder_eq`, `taylorRemainder_add`, `taylorRemainder_smul`, `taylorRemainder_const`, `taylorRemainder_clm`, `taylorRemainder_of_affine`, `taylorRemainder_add_affine`, `taylorRemainder_eq_integral_fderiv_fderiv`, `taylorRemainder_eq_integral_fderiv_fderiv_of_convex`, `norm_taylorRemainder_le_of_segment`, `norm_taylorRemainder_le_of_convex`, `quadratic_le_taylorRemainder_of_segment`, `quadratic_le_taylorRemainder_of_convex`, `strictConvexOn_of_hessian_pos`, `exists_hessian_coercive_on_compact`, `monotoneOn_taylorRemainder_ray`, `taylorRemainder_ray_le`, `taylorRemainder_ray_le_of_hessian_pos`, `taylorRemainder_ray_lt_of_hessian_pos`, `isCompact_closedConvexHull_of_isCompact`, `closedConvexHull_subset_of_isCompact_of_isOpen_convex`, `exists_isCompact_isClosed_convex_between`, `exists_compact_convex_and_cthickening_subset`, `youngEpsilonConst`, `youngEpsilonConst_def`, `youngEpsilonConst_pos`, `mul_le_young_epsilon`, `exists_young_epsilon`, `IsSeparatelyConvex`, `isSeparatelyConvex_iff`, `_root_.ConvexOn.isSeparatelyConvex`, `isSeparatelyConvex_const`, `IsSeparatelyConvex.add`, `IsSeparatelyConvex.const_mul`, `_root_.ConvexOn.isSeparatelyConvex_of_euclideanSpace`, `_root_.ConvexOn.isSeparatelyConvex_of_matrix`, `norm_fderiv_le_of_isSeparatelyConvex` …

**Literature-linked results**

- *theorem, close match* — Second-order Taylor remainder identities, Hessian coercivity bounds, gradient growth under separate convexity, and block Schur-complement positivity. (56 declarations; Zhang 2005; Rockafellar & Wets 1998; Matoušek & Plecháč 1998; Dacorogna & Maréchal 2008)

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Zhang 2005](https://doi.org/10.1007/b105056), *The Schur Complement and Its Applications*; [Matoušek & Plecháč 1998](https://doi.org/10.1007/pl00009331), *On Functional Separately Convex Hulls*; [Dacorogna & Maréchal 2008](https://doi.org/10.68381/jca15019), *The Role of Perspective Functions in Convexity, Polyconvexity, Rank-One Convexity and Separate Convexity*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Bessenyei–Páles Signed-Measure Integral Characterization of Higher-Order Convexity

`PaperLib.Analysis.Convex.HigherOrderConvex.BessenyeiPales` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HigherOrderConvex/BessenyeiPales.lean) · 59 public theorems · 5 definitions · 1,309 lines

This module develops algebraic moments and Weierstrass moment uniqueness for compactly supported real signed Borel measures on `ℝ` (specializing to `[0, 1]`), proves the Bessenyei–Páles (2010) signed-measure integral characterization of Popoviciu higher-order convexity on open intervals with discrete specializations and sharpness counterexamples, and deduces moment-matching and strict `(n + 1)`-st moment separation rigidity for finite Borel measures ordered over `n`-convex functions. All declarations are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Convex.upperSimplex`, `PaperLib.Convex.diagSet`: upper-triangular simplex `Δ(I)` and diagonal `D(I)`.
- `PaperLib.MeasureTheory.SignedMeasure.signedMoment`: `k`-th algebraic moment of a real signed Borel measure.
- `PaperLib.Convex.forwardDiffSignedMeasure`, `PaperLib.Convex.midpointJensenSignedMeasure`: binomial forward-difference and three-point midpoint-Jensen signed Borel measures on `[0, 1]`.

**Main results**

- Compact-support and `[0, 1]` Weierstrass moment uniqueness in `PaperLib.MeasureTheory.SignedMeasure`: `eq_zero_of_totalVariation_compl_eq_zero_of_signedMoment_eq_zero`, `eq_zero_of_totalVariation_compl_Icc_of_signedMoment_eq_zero`, `eq_zero_iff_forall_signedMoment_eq_zero`, `exists_signedMoment_ne_zero`, `existsUnique_minimal_signedMoment_ne_zero`.
- `PaperLib.Convex.bessenyei_pales_zero`, `PaperLib.Convex.bessenyei_pales_smooth`, `PaperLib.Convex.bessenyei_pales`, `PaperLib.Convex.bessenyei_pales_measure_sub`: Bessenyei–Páles theorem for `n = 0`, `C^n`, continuous functions, and differences of finite Borel measures on `[0, 1]`.
- `PaperLib.Convex.bessenyei_pales_forwardDiff`, `PaperLib.Convex.bessenyei_pales_midpoint_jensen`: discrete forward-difference and midpoint-Jensen specializations.
- `PaperLib.Convex.exists_signedMoment_neg_not_isConvexOfOrderOn`, `PaperLib.Convex.exists_not_diagSet_subset_not_isConvexOfOrderOn`, `PaperLib.Convex.exists_discontinuous_midpoint_jensen_not_isConvexOfOrderOn`: sharpness witnesses.
- `PaperLib.Convex.integral_pow_eq_of_forall_isConvexOfOrderOn_integral_le`, `PaperLib.Convex.integral_pow_succ_le_of_forall_isConvexOfOrderOn_integral_le`, `PaperLib.Convex.integral_pow_succ_lt_of_forall_isConvexOfOrderOn_integral_le`, `PaperLib.Convex.integral_pow_succ_lt_of_forall_isConvexOfOrderOn_univ_integral_le`, `PaperLib.Convex.not_forall_isConvexOfOrderOn_integral_le_of_eq_moments`, `PaperLib.Convex.not_forall_isConvexOfOrderOn_univ_integral_le_of_eq_moments`, `PaperLib.Convex.not_forall_isConvexOfOrderOn_integral_le_of_ne_of_eq_moments`: moment matching and strict `(n + 1)`-st moment separation rigidity on `[a, b]`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Bessenyei-Pales signed-measure integral characterization of higher-order convexity. (59 declarations; Bessenyei & Páles 2010; Mehmood, Agarwal, Butt & Pečarić 2017; Butt, Pečarić & Vukelić 2015)

**Sources**: [Bessenyei & Páles 2010](https://doi.org/10.1017/s0308210509001188), *Characterization of higher-order monotonicity via integral inequalities*; [Mehmood, Agarwal, Butt & Pečarić 2017](https://doi.org/10.1186/s13660-017-1379-y), *New generalizations of Popoviciu-type inequalities via new Green’s functions and Montgomery identity*; [Butt, Pečarić & Vukelić 2015](https://doi.org/10.1007/s00009-015-0573-8), *Generalization of Popoviciu-Type Inequalities Via Fink’s Identity*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Kannappan 2009](https://doi.org/10.1007/978-0-387-89492-8), *Functional Equations and Inequalities with Applications*


### Divided-Difference Algebra and Popoviciu Higher-Order Convexity

`PaperLib.Analysis.Convex.HigherOrderConvex.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HigherOrderConvex/Defs.lean) · 67 public theorems · 2 definitions · 898 lines

This module develops the algebraic calculus of scalar Lagrange divided differences (`Lagrange.dividedDiff`) over arbitrary fields—low-order evaluations, linearity, affine node rescaling, polynomial coefficient extraction and degree-vanishing, Newton's interpolation remainder identity, and the anchor-slope reduction—and builds on it the theory of Popoviciu higher-order convexity and concavity (`PaperLib.Convex.IsConvexOfOrderOn`, `PaperLib.Convex.IsConcaveOfOrderOn`) for real functions on subsets of `ℝ`. All results are proved using only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Convex.IsConvexOfOrderOn`: Popoviciu `n`-convexity of `f : ℝ → ℝ` on a subset `s ⊆ ℝ` via nonnegativity of `(n + 2)`-node divided differences.
- `PaperLib.Convex.IsConcaveOfOrderOn`: Popoviciu `n`-concavity of `f : ℝ → ℝ` on a subset `s ⊆ ℝ` via nonpositivity of `(n + 2)`-node divided differences.

**Main results**

- `PaperLib.Lagrange.dividedDiff_empty`, `PaperLib.Lagrange.dividedDiff_single`, `PaperLib.Lagrange.dividedDiff_pair`: low-order evaluations for `Lagrange.dividedDiff`.
- `PaperLib.Lagrange.dividedDiff_polynomial_eq_coeff`, `PaperLib.Lagrange.dividedDiff_polynomial_eq_zero_of_natDegree_lt`, `PaperLib.Lagrange.dividedDiff_pow_self_eq_one`, `PaperLib.Lagrange.dividedDiff_pow_eq_zero_of_lt`: polynomial coefficient identification, polynomial vanishing below the node order, and leading-monomial normalization.
- `PaperLib.Lagrange.interpolate_cons_eq_add_C_mul_nodal`, `PaperLib.Lagrange.eval_sub_interpolate_eq_dividedDiff_mul_prod`, `PaperLib.Lagrange.dividedDiff_cons_eq_dividedDiff_slope`: Newton's divided-difference polynomial step, Newton's interpolation remainder identity, and the anchor-slope divided-difference reduction.
- `PaperLib.Convex.isConvexOfOrderOn_iff_strictMono`, `PaperLib.Convex.isConcaveOfOrderOn_iff_strictMono`, `PaperLib.Convex.isConvexOfOrderOn_iff_dividedDiff_init_le_tail`, `PaperLib.Convex.isConvexOfOrderOn_succ_iff_slope`: strictly increasing node characterizations, adjacent divided-difference monotonicity, and Popoviciu's inductive anchor-slope characterization.
- `PaperLib.Convex.IsConvexOfOrderOn.mono`, `PaperLib.Convex.isConvexOfOrderOn_const`, `PaperLib.Convex.isConvexOfOrderOn_zero`, `PaperLib.Convex.IsConvexOfOrderOn.add`, `PaperLib.Convex.IsConvexOfOrderOn.smul`, `PaperLib.Convex.IsConvexOfOrderOn.const_mul`, `PaperLib.Convex.IsConvexOfOrderOn.comp_affine_pos`, `PaperLib.Convex.IsConvexOfOrderOn.comp_affine_neg_of_odd`, `PaperLib.Convex.IsConvexOfOrderOn.comp_affine_neg_of_even`, `PaperLib.Convex.isConvexOfOrderOn_of_tendsto`: convex-cone operations, parity-governed affine precomposition, and closure under pointwise limits.
- `PaperLib.Convex.isConvexOfOrderOn_zero_iff_monotoneOn`, `PaperLib.Convex.isConcaveOfOrderOn_zero_iff_antitoneOn`, `PaperLib.Convex.isConvexOfOrderOn_one_iff_convexOn`, `PaperLib.Convex.isConcaveOfOrderOn_one_iff_concaveOn`: exact equivalence with `MonotoneOn`/`AntitoneOn` at `n = 0` and `ConvexOn`/`ConcaveOn` at `n = 1` on convex sets.
- `PaperLib.Convex.isConvexOfOrderOn_polynomial_of_natDegree_le`, `PaperLib.Convex.isConcaveOfOrderOn_polynomial_of_natDegree_le`, `PaperLib.Convex.isConvexOfOrderOn_pow_of_le`, `PaperLib.Convex.isConcaveOfOrderOn_pow_of_le`, `PaperLib.Convex.isConvexOfOrderOn_pow_succ`, `PaperLib.Convex.not_isConcaveOfOrderOn_pow_succ_Icc`, `PaperLib.Convex.isConvexOfOrderOn_of_contDiff_iteratedDeriv_nonneg`, `PaperLib.Convex.isConvexOfOrderOn_open_iff_iteratedDeriv_nonneg`, `PaperLib.Convex.isConcaveOfOrderOn_open_iff_iteratedDeriv_nonpos`: polynomial vanishing, sharp monomial witnesses, Newton-interpolant crossing inequalities, and $C^{n+1}$ derivative characterizations via Rolle's theorem and the Hermite--Genocchi simplex identity.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for divided-difference algebra and Popoviciu higher-order convexity. (67 declarations; Bessenyei & Páles 2010; Farwig & Zwick 1985; Trif 2002)

**Sources**: [Bessenyei & Páles 2010](https://doi.org/10.1017/s0308210509001188), *Characterization of higher-order monotonicity via integral inequalities*; [Farwig & Zwick 1985](https://doi.org/10.1016/0022-247x(85)90036-8), *Some divided difference inequalities for n-convex functions*; [Trif 2002](https://doi.org/10.1016/s0022-247x(02)00181-6), *On the stability of a functional equation deriving from an inequality of Popoviciu for convex functions*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Rassias 2000](https://doi.org/10.1007/978-94-011-4341-7), *Functional Equations and Inequalities*


### Hilbert's Projective Metric and Two-Cone Birkhoff Contraction

`PaperLib.Analysis.Convex.HilbertMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HilbertMetric.lean) · 102 public theorems · 14 definitions · 1,232 lines

Flags: 5 formalization caveats

Relative to a pointed cone $C \subseteq E$ in a real vector space, the upper and lower cone gauges $M_C(x, y) = \inf\{\beta \ge 0 \mid \beta y - x \in C\}$ and $m_C(x, y) = \sup\{\alpha \ge 0 \mid x - \alpha y \in C\}$ measure two-sided positive scalar comparability, and $d_C(x, y) = \log(M_C(x, y) / m_C(x, y))$ defines *Hilbert's projective metric* on each Birkhoff–Thompson part of $C$. This module develops:

1. **Abstract pointed-cone calculus (`PointedCone`)**: positive ray scaling, self-distance, submultiplicativity under cone dominance, explicit bracket bounds, reciprocity $m_C(x, y) = M_C(y, x)^{-1}$, symmetry, nonnegativity, the triangle inequality, multiplicative approximation brackets, closed-cone attainment and ray/unit-sphere separation, and the **two-space Birkhoff contraction theorem** from $(E, C)$ to $(F, C')$ with contraction factor $\tanh(\Delta / 4)$ requiring zero closedness hypotheses on either cone.
2. **Continuous-function cone calculus (`ContinuousMap`)**: `ContinuousMap.nonnegCone Z` and `ContinuousMap.posPartSet Z` in $C(Z, \mathbb{R})$, pointwise reciprocal/quotient/log/exp and external product operations, exact supremum-norm and logarithmic-oscillation formulas on compact nonempty spaces, reciprocal isometry, pointwise-product subadditivity, external-product exact additivity, and nontrivial witnesses on $C(\mathrm{Bool}, \mathbb{R})$.

**Main declarations**

- **Abstract gauges & pseudometric**: `PointedCone.coneUpperGauge`, `PointedCone.coneLowerGauge`, `PointedCone.hilbertDist`, `PointedCone.coneUpperGauge_smul`, `PointedCone.coneLowerGauge_smul`, `PointedCone.hilbertDist_smul`, `PointedCone.hilbertDist_self`, `PointedCone.coneUpperGauge_le_mul_of_dominates`, `PointedCone.coneUpperGauge_le_mul`, `PointedCone.coneLowerGauge_le_coneUpperGauge_of_brackets`, `PointedCone.coneLowerGauge_eq_inv_coneUpperGauge`, `PointedCone.hilbertDist_eq_log_mul`, `PointedCone.hilbertDist_comm`, `PointedCone.hilbertDist_nonneg`, `PointedCone.hilbertDist_triangle`, `PointedCone.exists_brackets_div_lt_mul_exp`, `PointedCone.hilbertDist_eq_zero_iff`, `PointedCone.hilbertDist_eq_zero_iff_eq_of_norm_eq_one`.
- **Two-cone Birkhoff contraction**: `PointedCone.projDiam`, `PointedCone.birkhoffContractionRatio`, `PointedCone.hilbertDist_map_le_tanh`, `PointedCone.hilbertDist_map_le_tanh_projDiam`, `PointedCone.birkhoffContractionRatio_le_tanh`, `PointedCone.birkhoffContractionRatio_le_tanh_projDiam`.
- **Continuous-function cone calculus & witnesses**: `ContinuousMap.nonnegCone`, `ContinuousMap.salient_nonnegCone`, `ContinuousMap.isClosed_nonnegCone`, `ContinuousMap.posPartSet`, `ContinuousMap.posInv`, `ContinuousMap.posDiv`, `ContinuousMap.posLog`, `ContinuousMap.posExp`, `ContinuousMap.mulProd`, `ContinuousMap.setOf_samePart_nonnegCone_one_eq_posPartSet`, `ContinuousMap.coneUpperGauge_nonnegCone_eq`, `ContinuousMap.coneLowerGauge_nonnegCone_eq`, `ContinuousMap.hilbertDist_nonnegCone_eq`, `ContinuousMap.hilbertDist_nonnegCone_one_right`, `ContinuousMap.hilbertDist_nonnegCone_eq_osc_log`, `ContinuousMap.abs_log_div_le_abs_log_div_add_hilbertDist`, `ContinuousMap.hilbertDist_posInv`, `ContinuousMap.hilbertDist_mul_le`, `ContinuousMap.hilbertDist_mulProd`, `ContinuousMap.boolExpStep`, `ContinuousMap.hilbertDist_boolExpStep_one`, `ContinuousMap.boolIndicatorTrue`, `ContinuousMap.boolIndicatorTrue_mem_nonnegCone_not_samePart_one`.

**Literature-linked results**

- *theorem, close match* — Triangle inequality, symmetry, scale invariance, and the two-cone Birkhoff contraction theorem bounding projective Lipschitz constants via tanh of diameter. (102 declarations; Birkhoff 1957; Bushell 1973)

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*; [Birkhoff 1957](https://doi.org/10.1090/s0002-9947-1957-0087058-6), *Extensions of Jentzsch's Theorem*; [Bushell 1973](https://doi.org/10.1007/bf00247467), *Hilbert's metric and positive contraction mappings in a Banach space*


### Ordered Probability Simplex, Consecutive Partitions, and Block-Averaging Matrices

`PaperLib.Analysis.Convex.HoffmanMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HoffmanMajorization.lean) · 67 public theorems · 8 definitions · 676 lines

This module develops the convex-geometric structure of the nonincreasing probability simplex (`Antitone`) and the combinatorics and majorization properties of consecutive interval partitions and their associated symmetric doubly stochastic block-averaging matrices:

1. **Nonincreasing probability simplex (`HoffmanMajorization.NonincreasingSimplex`)**: convexity, strict positivity of the leading coordinate, antisymmetry of majorization on antitone tuples, the uniform prefix vectors `HoffmanMajorization.extremalNonincreasing`, and the convex-hull and extreme-point characterizations (`HoffmanMajorization.nonincreasingSimplex_eq_convexHull_extremal`, `HoffmanMajorization.extremePoints_nonincreasingSimplex`).
2. **Consecutive partitions and block-averaging matrices (`HoffmanMajorization.ConsecutivePartition`, `Matrix.blockAvgMatrix`)**: encoding consecutive intervals of `Fin d` via cut sets `Finset (Fin (d - 1))`, equivalence blocks `blockOf S i = Finset.Icc (blockStart S i) (blockEnd S i)`, symmetry, double stochasticity, order preservation on antitone vectors, invariance of the nonincreasing probability simplex, and majorization `blockAvgMatrix S *ᵥ y ≺ y`.

**Main declarations**

- `HoffmanMajorization.NonincreasingSimplex`, `HoffmanMajorization.extremalNonincreasing`, `HoffmanMajorization.nonincreasingSimplex_eq_convexHull_extremal`, `HoffmanMajorization.extremePoints_nonincreasingSimplex`, `HoffmanMajorization.antitone_eq_of_majorizedBy_of_majorizedBy`
- `HoffmanMajorization.ConsecutivePartition`, `HoffmanMajorization.sameBlock`, `HoffmanMajorization.blockOf`, `HoffmanMajorization.blockStart`, `HoffmanMajorization.blockEnd`, `Matrix.blockAvgMatrix`, `Matrix.blockAvgMatrix_isSymm`, `Matrix.blockAvgMatrix_mem_doublyStochastic`, `Matrix.blockAvgMatrix_mulVec_antitone`, `Matrix.blockAvgMatrix_mulVec_mem_nonincreasingSimplex`, `Matrix.blockAvgMatrix_mulVec_majorizedBy`

**Literature-linked results**

- *theorem, close match* — Extreme-point vertex characterization of the ordered probability simplex and doubly stochastic majorization properties of block-averaging matrices. (67 declarations; Hoffman 1969; Hoffman 1968; Kästner, Borobia, Dress & Zylka 1998)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Hoffman 1969](https://doi.org/10.1007/bf01817716), *A special class of doubly stochastic matrices*; [Hoffman 1968](https://doi.org/10.1007/bf01817593), *A special class of doubly stochastic matrices*; [Kästner, Borobia, Dress & Zylka 1998](https://doi.org/10.1016/s0024-3795(97)10027-1), *Extremal majorizing and anti-majorizing matrices*


### Hoffman Matrices and Block-Averaging Polytopes

`PaperLib.Analysis.Convex.HoffmanMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HoffmanMatrix.lean) · 30 public theorems · 9 definitions · 1,411 lines

Flags: 1 formalization caveat

Building on `PaperLib.Analysis.Convex.HoffmanMajorization`, this module develops Hoffman's special class of symmetric doubly stochastic matrices (Hoffman 1969):

1. **Hoffman matrices and convex-hull decomposition (`Matrix.entryOrZero`, `Matrix.IsHoffman`, `Matrix.setOf_isHoffman_eq_convexHull_blockAvgMatrix`, `Matrix.IsHoffman.exists_convexComb_blockAvgMatrix`)**: zero-padded integer-indexed matrix access, upper-triangular supermodular inequalities, entrywise nonnegativity and double stochasticity, decomposition into consecutive block-averaging matrices `Matrix.blockAvgMatrix S`, invariance of antitone cones and `HoffmanMajorization.NonincreasingSimplex`, and majorization `R *ᵥ y ≺ y`.
2. **Sorted majorization via Hoffman matrices and two-dimensional classification (`HoffmanMajorization.majorizedBy_iff_exists_isHoffman_mulVec`, `Matrix.isHoffman_fin_two_iff`)**: for antitone `x, y : Fin d → ℝ`, `x ≺ y` holds if and only if `x = R *ᵥ y` for some Hoffman matrix `R`, proved via Hahn–Banach separation and upper concave-hull block averaging; explicit parametrization of `2 × 2` Hoffman matrices.
3. **Strict containment and separation witnesses**: non-extremal `3 × 3` Hoffman matrix outside `Set.range Matrix.blockAvgMatrix`, and symmetric doubly stochastic `2 × 2` swap matrix failing `Matrix.IsHoffman`.

**Main declarations**

- `Matrix.entryOrZero`, `Matrix.IsHoffman`, `Matrix.IsHoffman.topRight_nonneg`, `Matrix.IsHoffman.nonneg`, `Matrix.IsHoffman.mem_doublyStochastic`, `Matrix.convex_setOf_isHoffman`, `Matrix.blockAvgMatrix_univ`, `Matrix.isHoffman_blockAvgMatrix`, `Matrix.isHoffman_one`
- `Matrix.IsHoffman.exists_convexComb_blockAvgMatrix`, `Matrix.setOf_isHoffman_eq_convexHull_blockAvgMatrix`, `Matrix.IsHoffman.mulVec_antitone`, `Matrix.IsHoffman.mulVec_mem_nonincreasingSimplex`, `Matrix.IsHoffman.mulVec_majorizedBy`
- `HoffmanMajorization.dotProduct_eq_sum_Iic_mul_diff`, `HoffmanMajorization.dotProduct_nonneg_of_prefix_nonneg_of_sum_zero`, `HoffmanMajorization.prefix_le_and_sum_eq_of_majorizedBy_antitone`, `HoffmanMajorization.majorizedBy_iff_exists_isHoffman_mulVec`, `Matrix.isHoffman_fin_two_iff`
- `Matrix.exists_isHoffman_fin3_not_blockAvgMatrix`, `Matrix.exists_symm_doublyStochastic_not_isHoffman_fin2`

**Literature-linked results**

- *theorem, close match* — Decomposition of Hoffman matrices as convex combinations of consecutive-partition block-averaging matrices and order-preserving majorization equivalence. (30 declarations; Hoffman 1969; Hoffman 1968; Kästner, Borobia, Dress & Zylka 1998)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Hoffman 1969](https://doi.org/10.1007/bf01817716), *A special class of doubly stochastic matrices*; [Hoffman 1968](https://doi.org/10.1007/bf01817593), *A special class of doubly stochastic matrices*; [Kästner, Borobia, Dress & Zylka 1998](https://doi.org/10.1016/s0024-3795(97)10027-1), *Extremal majorizing and anti-majorizing matrices*


### Marshall–Olkin–Arnold Quadratic-Form Characterization of Sorted Majorization

`PaperLib.Analysis.Convex.HoffmanQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HoffmanQuadratic.lean) · 7 public theorems · 1 definitions · 242 lines

Building on `PaperLib.Analysis.Convex.HoffmanMatrix`, this module develops the Marshall–Olkin–Arnold quadratic-form criterion for majorization on nonnegative nonincreasing vectors:

1. **Row-difference prefix positivity (`HoffmanMajorization.IsAntitoneDiffPrefixNonneg`)**: matrices whose adjacent row differences have nonnegative prefix sums preserve antitonicity on nonnegative antitone vectors, and include all nonnegative antitone diagonal matrices.
2. **Quadratic-form characterization (`HoffmanMajorization.majorizedBy_iff_forall_quadForm_le`)**: for nonnegative antitone `x, y : Fin d → ℝ`, `x ≺ y` holds if and only if `x ⬝ᵥ (A *ᵥ x) ≤ y ⬝ᵥ (A *ᵥ y)` for all `A` satisfying `IsAntitoneDiffPrefixNonneg A`.
3. **Sharpness witness (`HoffmanMajorization.exists_majorizedBy_quadForm_gt_fin2`)**: signed `Fin 2` antitone vectors demonstrating that the nonnegativity hypothesis `0 ≤ x, y` cannot be dropped.

**Main declarations**

- `HoffmanMajorization.IsAntitoneDiffPrefixNonneg`, `HoffmanMajorization.isAntitoneDiffPrefixNonneg_def`, `HoffmanMajorization.isAntitoneDiffPrefixNonneg_iff`, `HoffmanMajorization.IsAntitoneDiffPrefixNonneg.isSymm`, `HoffmanMajorization.IsAntitoneDiffPrefixNonneg.mulVec_antitone`, `HoffmanMajorization.isAntitoneDiffPrefixNonneg_diagonal`, `HoffmanMajorization.majorizedBy_iff_forall_quadForm_le`, `HoffmanMajorization.exists_majorizedBy_quadForm_gt_fin2`

**Literature-linked results**

- *theorem, close match* — Marshall-Olkin-Arnold quadratic-form characterization of sorted majorization and positive semidefinite comparison inequalities. (7 declarations; Hoffman 1969; Kästner, Borobia, Dress & Zylka 1998)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Hoffman 1969](https://doi.org/10.1007/bf01817716), *A special class of doubly stochastic matrices*; [Kästner, Borobia, Dress & Zylka 1998](https://doi.org/10.1016/s0024-3795(97)10027-1), *Extremal majorizing and anti-majorizing matrices*


### Continuous Ball-Union Reduction and Focal Hyperbola Branches in `ℂ`

`PaperLib.Analysis.Convex.HyperbolaInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/HyperbolaInversion.lean) · 20 public theorems · 2 definitions · 527 lines

This module establishes two general geometric and topological results unconditionally under standard Lean axioms:

1. **Continuous ball-union reduction on pseudometric spaces** (`namespace PaperLib.Metric`): if a family of closed balls `Metric.closedBall (c r) (ρ r)` varies continuously in `r` over an order-connected real interval `I` with least element `α` where the radius vanishes (`ρ α = 0`), then every point in the union of the closed balls already lies on the boundary sphere `Metric.sphere (c r₁) (ρ r₁)` for some `r₁ ∈ I`. Specializations for `Set.Icc α β` and `Set.Ico α β` follow immediately, and a constant-radius counterexample on `ℂ` shows sharpness of the vanishing-radius hypothesis `ρ α = 0`.
2. **Focal hyperbola branches in `ℂ` and bridge to `Convex.hyperbolaBranch`** (`namespace PaperLib.Complex`): for any `δ : ℝ`, the focal hyperbola region `PaperLib.Complex.focalHyperbolaBranch δ = {w : ℂ | 2 * δ ≤ ‖w + 1‖ - ‖w - 1‖}` has foci `-1, 1` and focal-distance difference `2 * δ`. As an `ℝ`-parametrized family on `ℂ`, it is genuinely distinct from the fixed asymptotic-axis planar epigraph `Convex.hyperbolaBranch : Set (ℝ × ℝ)` in `PaperLib.Analysis.Convex.LinearImageClosure` (for instance, `PaperLib.Complex.focalHyperbolaBranch 0 = {w : ℂ | 0 ≤ w.re}` is a closed half-plane). On the open interval `0 < δ < 1`, however, `PaperLib.Complex.focalHyperbolaBranch δ` coincides with `{w : ℂ | 1 ≤ w.re ^ 2 / δ ^ 2 - w.im ^ 2 / (1 - δ ^ 2) ∧ 0 < w.re}`, equals the intersection of its closed tangent half-planes, and is the exact linear preimage of `Convex.hyperbolaBranch` under the continuous asymptotic-coordinate map `PaperLib.Complex.hyperbolaAsymptoteMap δ`, yielding convexity directly from `Convex.convex_hyperbolaBranch`.

**Main definitions**

- `PaperLib.Complex.focalHyperbolaBranch`: the closed region in `ℂ` bounded by the focal hyperbola with foci `-1, 1` and focal-distance difference `2 * δ`.
- `PaperLib.Complex.hyperbolaAsymptoteMap`: real-linear asymptotic-coordinate map `ℂ →ₗ[ℝ] ℝ × ℝ` pulling back `Convex.hyperbolaBranch` to `PaperLib.Complex.focalHyperbolaBranch δ` for `0 < δ < 1`.

**Main results**

- `PaperLib.Metric.iUnion_closedBall_eq_iUnion_sphere_of_continuous`, `PaperLib.Metric.iUnion_Icc_closedBall_eq_iUnion_sphere`, `PaperLib.Metric.iUnion_Ico_closedBall_eq_iUnion_sphere`: reduction of unions of continuously varying closed balls with zero initial radius to unions of spheres.
- `PaperLib.Metric.not_iUnion_Icc_closedBall_eq_iUnion_sphere_of_rho_ne_zero`: counterexample on `ℂ` showing sharpness of the vanishing-radius hypothesis `ρ α = 0`.
- `PaperLib.Complex.focalHyperbolaBranch_def`, `PaperLib.Complex.mem_focalHyperbolaBranch_iff`, `PaperLib.Complex.focalHyperbolaBranch_subset_of_le`, `PaperLib.Complex.focalHyperbolaBranch_antitone`, `PaperLib.Complex.conj_mem_focalHyperbolaBranch_iff`, `PaperLib.Complex.focalHyperbolaBranch_zero`, `PaperLib.Complex.isClosed_focalHyperbolaBranch`: basic membership, monotonicity, conjugation symmetry, degenerate half-plane case, and closedness of `focalHyperbolaBranch`.
- `PaperLib.Complex.mem_focalHyperbolaBranch_iff_sq`, `PaperLib.Complex.focalHyperbolaBranch_eq_sq`, `PaperLib.Complex.le_re_of_mem_focalHyperbolaBranch`, `PaperLib.Complex.focalHyperbolaBranch_eq_iInter_tangent`: Cartesian quadratic and tangent half-plane characterizations for `0 < δ < 1`.
- `PaperLib.Complex.hyperbolaAsymptoteMap_apply`, `PaperLib.Complex.continuous_hyperbolaAsymptoteMap`, `PaperLib.Complex.mem_focalHyperbolaBranch_iff_mem_convex_hyperbolaBranch`, `PaperLib.Complex.focalHyperbolaBranch_eq_preimage_convex_hyperbolaBranch`, `PaperLib.Complex.convex_focalHyperbolaBranch`: continuity, asymptotic-coordinate preimage equivalence with `Convex.hyperbolaBranch`, and convexity for `0 < δ < 1`.

**Sources**: Munkres 2000, *Topology*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*


### Integral and Functional Convexity Inequalities

`PaperLib.Analysis.Convex.IntegralInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IntegralInequalities.lean) · 79 public theorems · 5 definitions · 988 lines

This module formalizes classical integral and discrete functional inequalities for real-valued convex functions on intervals, cones, and Euclidean spaces:

1. **Hermite–Hadamard defect functionals and double inequality**: lower midpoint defect `TauCeti.hermiteHadamardLowerDefect` and upper trapezoid defect `TauCeti.hermiteHadamardUpperDefect`, their linearity and affine invariance, and the scaled, normalized, and strict Hermite–Hadamard inequalities on `[a, b]`.
2. **Bullen's midpoint–trapezoid refinement**: `hermiteHadamardLowerDefect f a b ≤ hermiteHadamardUpperDefect f a b` and Bullen's scaled and normalized bounds.
3. **Popoviciu's three-point inequality and continuous converse**: `TauCeti.popoviciuDefect`, its nonnegativity for convex functions, and exact equivalence with convexity for continuous functions on convex `I ⊆ ℝ` via `TauCeti.convexOn_of_midpoint`.
4. **Petrović's inequality on `[0, +∞)` and pointed cones**: finite-sum zero-anchored bounds, superadditivity when `f 0 ≤ 0`, and ray extensions on `PointedCone ℝ E` and cone-closed sets.
5. **Higher-dimensional counterexample and witnesses**: `g(x₁, x₂) = (x₁ - x₂)²` on `EuclideanSpace ℝ (Fin 2)` (and `ℝ × ℝ`) failing Petrović superadditivity off a single ray in the nonnegative quadrant, plus positive and negative defect witnesses.

**Main declarations**

- `TauCeti.hermiteHadamardLowerDefect`, `TauCeti.hermiteHadamardUpperDefect`
- `TauCeti.hermiteHadamardLowerDefect_nonneg`, `TauCeti.hermiteHadamardUpperDefect_nonneg`, `TauCeti.hermiteHadamard_scaled_bounds`, `TauCeti.hermiteHadamard_bounds`
- `TauCeti.hermiteHadamardLowerDefect_pos`, `TauCeti.hermiteHadamardUpperDefect_pos`, `TauCeti.hermiteHadamard_strict_bounds`
- `TauCeti.hermiteHadamardLowerDefect_le_upperDefect`, `TauCeti.bullen_scaled_le`, `TauCeti.bullen_le`, `TauCeti.bullen_defect_bounds`
- `TauCeti.popoviciuDefect`, `TauCeti.popoviciuDefect_nonneg`, `TauCeti.popoviciu_le`, `TauCeti.convexOn_of_popoviciuDefect_nonneg`, `TauCeti.convexOn_iff_popoviciuDefect_nonneg`
- `TauCeti.petrovic_sum_le`, `TauCeti.petrovic_superadditive`, `TauCeti.petrovic_add_le`, `TauCeti.petrovic_ray_sum_le`, `TauCeti.petrovic_pointedCone_ray_sum_le`
- `TauCeti.euclideanCoordDiffSq`, `TauCeti.convexOn_univ_euclideanCoordDiffSq`, `TauCeti.euclideanCoordDiffSq_petrovic_counterexample`, `TauCeti.exists_petrovic_quadrant_counterexample`

**Literature-linked results**

- *theorem, close match* — Nonnegativity and symmetry of Hermite-Hadamard double bounds, Popoviciu convexity inequalities, and quadrant-cone discrete difference inequalities. (79 declarations; Guessab & Schmeisser 2002; Yang & Tseng 1999; Butt, Pečarić & Vukelić 2015; Butt, Khan & Pečarić 2015)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Guessab & Schmeisser 2002](https://doi.org/10.1006/jath.2001.3658), *Sharp Integral Inequalities of the Hermite–Hadamard Type*; [Trif 2002](https://doi.org/10.1016/s0022-247x(02)00181-6), *On the stability of a functional equation deriving from an inequality of Popoviciu for convex functions*; [Niculescu & Persson 2004](https://doi.org/10.14321/realanalexch.29.2.0663), *Old and New on the Hermite-Hadamard Inequality*; [Yang & Tseng 1999](https://doi.org/10.1006/jmaa.1999.6506), *On Certain Integral Inequalities Related to Hermite–Hadamard Inequalities*; [Butt, Pečarić & Vukelić 2015](https://doi.org/10.1007/s00009-015-0573-8), *Generalization of Popoviciu-Type Inequalities Via Fink’s Identity*; [Butt, Khan & Pečarić 2015](https://doi.org/10.7153/mia-18-118), *Popoviciu type inequalities via Green function and generalized Montgomery identity*


### Interval Jensen Endpoint Rigidity, Scaled Integrals, and Quantitative Variance Bounds

`PaperLib.Analysis.Convex.IntervalJensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IntervalJensen.lean) · 12 public theorems · 1 definitions · 472 lines

Building on the real-interval Jensen inequalities in `PaperLib.Analysis.Convex.IntervalJensen.Basic` (which establish average containment and Jensen's inequality on arbitrary convex sets `I : Set ℝ` without closedness or continuity hypotheses), this module provides:

1. **Endpoint rigidity & scaled finite-measure Jensen forms**: `Convex.ae_eq_const_of_average_notMem_interior` proves `δ =ᵐ[μ] const _ (⨍ x, δ x ∂μ)` whenever `⨍ x, δ x ∂μ ∉ interior I`; `ConvexOn.mul_map_average_le_integral_of_real` and `StrictConvexOn.mul_map_average_eq_integral_iff_ae_eq_const_of_real` give unnormalized finite-measure integral inequalities and equality criteria (with `μ = 0` handled in the inequality).
2. **Second-derivative quadratic lower bound & variance gap**: `Convex.add_deriv_mul_add_sq_le_of_le_deriv2` and `Convex.add_deriv_mul_add_sq_le_of_contDiffOn` establish the quadratic Taylor lower bound directly on any convex set `J` without requiring an open superset; `MeasureTheory.memLp_two_of_le_deriv2`, `Convex.integral_sq_sub_average_le_of_le_deriv2`, and `ProbabilityTheory.variance_smul_le_of_le_deriv2` (with `ContDiffOn ℝ 2` specialization `ProbabilityTheory.variance_smul_le_of_contDiffOn`) derive automatic `L²` membership and quantitative variance coercivity.
3. **Non-vacuity and sharpness witnesses**: strict open-interval log-entropy gap on `(0, ∞)`, affine non-strict sharpness, and tight quadratic variance gap.

**Main declarations**

- `Convex.ae_eq_const_of_average_notMem_interior`
- `ConvexOn.mul_map_average_le_integral_of_real`, `StrictConvexOn.mul_map_average_eq_integral_iff_ae_eq_const_of_real`
- `Convex.add_deriv_mul_add_sq_le_of_le_deriv2`, `Convex.add_deriv_mul_add_sq_le_of_contDiffOn`
- `MeasureTheory.memLp_two_of_le_deriv2`, `Convex.integral_sq_sub_average_le_of_le_deriv2`, `ProbabilityTheory.variance_smul_le_of_le_deriv2`, `ProbabilityTheory.variance_smul_le_of_contDiffOn`
- `StrictConvexOn.mul_log_open_interval_strict_jensen_witness`, `Convex.affine_map_average_eq_nonconstant_witness`, `ProbabilityTheory.sq_variance_gap_tight_witness`

**Literature-linked results**

- *theorem, close match* — Almost-everywhere constancy when the integral mean hits an interval boundary, scaled Jensen integral bounds, strict-convexity equality rigidity, and quantitative variance lower bounds. (12 declarations; Guessab & Schmeisser 2002; Niculescu & Persson 2004; Yang & Tseng 1999)

**Sources**: [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Guessab & Schmeisser 2002](https://doi.org/10.1006/jath.2001.3658), *Sharp Integral Inequalities of the Hermite–Hadamard Type*; [Niculescu & Persson 2004](https://doi.org/10.14321/realanalexch.29.2.0663), *Old and New on the Hermite-Hadamard Inequality*; [Yang & Tseng 1999](https://doi.org/10.1006/jmaa.1999.6506), *On Certain Integral Inequalities Related to Hermite–Hadamard Inequalities*


### Interval Jensen Inequalities, Second-Order Uniform Convexity, and Probability Power Means

`PaperLib.Analysis.Convex.IntervalJensen.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IntervalJensen/Basic.lean) · 19 public theorems · 0 definitions · 678 lines

This module extends Mathlib's integral Jensen inequalities (`Mathlib.Analysis.Convex.Integral`) to arbitrary convex subsets (intervals) `I ⊆ ℝ` without closedness or endpoint continuity hypotheses, establishes 1D second-order quadratic lower bounds from `Convex.quadratic_le_taylorRemainder_of_convex`, and proves probability-measure power-mean (Lyapunov) monotonicity with its exact equality characterization.

**Main declarations**

- `PaperLib.Convex.average_mem_real`, `PaperLib.Convex.integral_mem_real`: the mean of an integrable real function taking values a.e. in an arbitrary convex set `I : Set ℝ` lies in `I`.
- `PaperLib.ConvexOn.exists_affine_le_of_mem_interior`, `PaperLib.StrictConvexOn.exists_affine_lt_of_mem_interior`: supporting affine minorants at interior points of `I` without continuity assumptions.
- `PaperLib.ConvexOn.map_average_le_real`, `PaperLib.ConvexOn.map_integral_le_real`, `PaperLib.ConcaveOn.le_map_average_real`, `PaperLib.ConcaveOn.le_map_integral_real`: 1D interval Jensen inequalities on arbitrary intervals `I ⊆ ℝ`.
- `PaperLib.StrictConvexOn.ae_eq_const_or_map_average_lt_real`, `PaperLib.StrictConvexOn.ae_eq_const_or_map_integral_lt_real`, `PaperLib.StrictConvexOn.map_average_eq_iff_real`, `PaperLib.StrictConvexOn.map_integral_eq_iff_real`, `PaperLib.StrictConcaveOn.ae_eq_const_or_lt_map_average_real`, `PaperLib.StrictConcaveOn.map_average_eq_iff_real`, `PaperLib.StrictConcaveOn.map_integral_eq_iff_real`: strict interval Jensen inequalities and a.e. constancy characterizations of equality.
- `PaperLib.ContDiffOn.le_add_deriv_add_half_sq_of_second_deriv_ge`: quadratic lower bound from a uniform lower bound `α ≤ deriv (deriv f)` on a convex subinterval.
- `PaperLib.MeasureTheory.integral_rpow_le_rpow_of_le`, `PaperLib.MeasureTheory.integral_rpow_lt_rpow_of_lt`, `PaperLib.MeasureTheory.integral_rpow_eq_rpow_iff`: probability-measure power-mean monotonicity for `0 < q ≤ p` and exact strictness/equality characterization.

**Literature-linked results**

- *theorem, close match* — Proves integral Jensen inequalities on arbitrary convex intervals without closedness hypotheses, quadratic lower bounds, and probability power-mean comparisons. (19 declarations; Dragomir & Goh 1996; Zhao, An, Ye & Liu 2018; Costa 2017)

**Sources**: [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Bullen 2003](https://doi.org/10.1007/978-94-017-0399-4), *Handbook of Means and Their Inequalities*; [Dragomir & Goh 1996](https://doi.org/10.1016/0895-7177(96)00085-4), *A counterpart of Jensen's discrete inequality for differentiable convex mappings and applications in information theory*; [Zhao, An, Ye & Liu 2018](https://doi.org/10.1186/s13660-018-1896-3), *New Jensen and Hermite-Hadamard type inequalities for h-convex interval-valued functions*; [Costa 2017](https://doi.org/10.1016/j.fss.2017.02.001), *Jensen's inequality type integral for fuzzy-interval-valued functions*


### Dragomir Convex-Interpolation Inequalities

`PaperLib.Analysis.Convex.IntervalJensen.Dragomir` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IntervalJensen/Dragomir.lean) · 38 public theorems · 0 definitions · 748 lines

This module formalizes S. S. Dragomir's midpoint-refined lower and max-refined upper convex-interpolation inequalities on `[0, 1]` and arbitrary closed intervals `[a, b]` (`a ≤ b` and `a < b`), assuming only `ConvexOn ℝ (Set.Icc ...)` with no continuity or differentiability hypotheses, together with normed-space segment convexity and continuity refinements and concrete sharpness witnesses.

**Main declarations**

- `PaperLib.IntervalJensen.half_le_max_self_one_sub`, `PaperLib.IntervalJensen.two_mul_max_self_one_sub_pos`, `PaperLib.IntervalJensen.two_mul_min_self_one_sub_pos`: denominator positivity and `1 / 2 ≤ max t (1 - t)` bounds on `[0, 1]` and `(0, 1)`.
- `PaperLib.IntervalJensen.two_mul_min_sub_eq`, `PaperLib.IntervalJensen.two_mul_max_sub_eq`, `PaperLib.IntervalJensen.sub_le_two_mul_max_sub`, `PaperLib.IntervalJensen.two_mul_max_sub_pos`, `PaperLib.IntervalJensen.two_mul_min_sub_pos`: `[a, b]` midpoint-deviation identities and denominator positivity.
- `PaperLib.ConvexOn.half_add_sub_midpoint_nonneg_unit`, `PaperLib.ConvexOn.dragomir_min_le_unit`, `PaperLib.ConvexOn.dragomir_le_sub_min_unit`, `PaperLib.ConvexOn.dragomir_le_add_max_unit`, `PaperLib.ConvexOn.dragomir_div_max_nonneg_unit`, `PaperLib.ConvexOn.dragomir_div_max_le_unit`, `PaperLib.ConvexOn.dragomir_le_div_min_unit`, `PaperLib.ConvexOn.dragomir_div_bounds_unit`: Dragomir's `[0, 1]` convex-interpolation inequalities and safe quotient forms without continuity.
- `PaperLib.ConvexOn.comp_one_sub_mul_add_mul`, `PaperLib.ConvexOn.half_add_sub_midpoint_nonneg`, `PaperLib.ConvexOn.dragomir_min_le_lineMap`, `PaperLib.ConvexOn.dragomir_le_sub_min_lineMap`, `PaperLib.ConvexOn.dragomir_le_add_max_lineMap`, `PaperLib.ConvexOn.dragomir_div_max_le_lineMap`, `PaperLib.ConvexOn.dragomir_le_div_min_lineMap`, `PaperLib.ConvexOn.dragomir_mul_min_le`, `PaperLib.ConvexOn.dragomir_mul_le_sub_min`, `PaperLib.ConvexOn.dragomir_le_mul_add_max`, `PaperLib.ConvexOn.dragomir_div_max_nonneg`, `PaperLib.ConvexOn.dragomir_div_max_le`, `PaperLib.ConvexOn.dragomir_le_div_min`, `PaperLib.ConvexOn.dragomir_div_add_two_mul_abs_le`, `PaperLib.ConvexOn.dragomir_le_div_sub_two_mul_abs`, `PaperLib.ConvexOn.dragomir_div_bounds`: general `[a, b]` interval versions (`a ≤ b` / `a < b`) via the affine parametrization `t ↦ (1 - t) * a + t * b`.
- `PaperLib.IntervalJensen.convexOn_norm_one_sub_smul_add_smul`, `PaperLib.IntervalJensen.continuous_norm_one_sub_smul_add_smul`, `PaperLib.IntervalJensen.norm_one_sub_smul_add_smul_le_dragomir`, `PaperLib.IntervalJensen.one_sub_mul_norm_add_mul_norm_le_dragomir`, `PaperLib.IntervalJensen.dragomir_norm_div_max_le`, `PaperLib.IntervalJensen.dragomir_norm_le_div_min`: general normed-space segment convexity, continuity, and Dragomir triangle-inequality refinements.

**Literature-linked results**

- *theorem, close match* — Proves Dragomir's midpoint-refined lower and max-refined upper convex-interpolation inequalities on intervals and normed-space segments. (38 declarations; Dragomir & Goh 1996; Dragomir & Mond 1998; Dragomir 2015; Sadowska 1997)

**Sources**: [Mitrinović, Pečarić & Fink 1993](https://doi.org/10.1007/978-94-017-1043-5), *Classical and New Inequalities in Analysis*; [Beckenbach & Bellman 1961](https://doi.org/10.1007/978-3-642-64971-4), *Inequalities*; [Dragomir & Goh 1996](https://doi.org/10.1016/0895-7177(96)00085-4), *A counterpart of Jensen's discrete inequality for differentiable convex mappings and applications in information theory*; [Dragomir & Mond 1998](https://doi.org/10.1515/dema-1998-0214), *Integral Inequalities of Hadamard Type for Log-Convex Functions*; [Dragomir 2015](https://doi.org/10.4067/s0716-09172015000400002), *Inequalities of Hermite-Hadamard Type for h-Convex Functions on Linear Spaces*; [Sadowska 1997](https://doi.org/10.1007/bf03322144), *Hadamard Inequality and a Refinement of Jensen Inequality for Set-Valued Functions*


### Intrinsic Core, Convex Cone Faces, Associated Subspaces, and Relative Conical Halfspaces

`PaperLib.Analysis.Convex.IntrinsicCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IntrinsicCore.lean) · 59 public theorems · 12 definitions · 870 lines

This module develops the topology-free algebraic theory of relative algebraic interiority, convex faces of cones, associated subspaces, and relative conical halfspaces over an arbitrary real vector space `E` under standard Lean axioms without topological or finite-dimensionality assumptions:

1. **Relative algebraic interior (`Set.intrinsicCore`) and algebraic openness (`Set.IsAlgOpen`, `Set.IsRelAlgOpen`)**: line-interval characterizations of `Set.algebraicCore` and `Set.intrinsicCore`, the convex characterization `Convex.mem_intrinsicCore_iff`, and affine/linear hull agreement `ConvexCone.affineSpan_coe_eq_span_coe` and `ConvexCone.span_eq_sub` for nonempty convex cones.
2. **Convex faces on cones without topology**: monotone-chain union closure `Set.IsConvexFace.sUnion_of_isChain`, positive-scaling closure for nonempty convex faces of a convex cone `Set.IsConvexFace.smul_mem_of_convexCone`, and intrinsic-core absorption `Set.IsConvexFace.eq_self_of_inter_intrinsicCore_nonempty`.
3. **Associated vector subspace, asymmetry, and relative conical halfspaces**: `ConvexCone.neg`, `ConvexCone.associatedSubspace`, `ConvexCone.supAssociatedSubspace`, `ConvexCone.IsAsymmetric`, `ConvexCone.IsHalfspaceIn` (bridged to `PaperLib.StepAffine.IsHalfspace` on `⊤`), and the subspace-complement characterization `ConvexCone.IsAsymmetric.isHalfspaceIn_iff`.
4. **Domain and sharpness witnesses**: an infinite-dimensional positive orthant cone on `ℕ →₀ ℝ` with empty intrinsic core, alongside planar witnesses separating `Set.algebraicCore` from `Set.intrinsicCore`.

**Main declarations**

- `Set.mem_algebraicCore_iff_dir_Ioo`, `Set.mem_algebraicCore_iff_line_Ioo`, `Set.IsAlgOpen`, `Set.intrinsicCore`, `Set.IsRelAlgOpen`, `Convex.mem_intrinsicCore_iff`, `ConvexCone.smul_mem_intrinsicCore`, `ConvexCone.affineSpan_coe_eq_span_coe`, `ConvexCone.span_eq_sub`.
- `Set.IsConvexFace.sUnion_of_isChain`, `Set.IsConvexFace.smul_mem_of_convexCone`, `Set.IsConvexFace.toConvexCone`, `Set.IsConvexFace.eq_self_of_inter_intrinsicCore_nonempty`.
- `ConvexCone.neg`, `ConvexCone.associatedSubspace`, `ConvexCone.supAssociatedSubspace`, `ConvexCone.IsAsymmetric`, `ConvexCone.IsHalfspaceIn`, `ConvexCone.isHalfspaceIn_top_iff`, `ConvexCone.IsAsymmetric.isHalfspaceIn_iff`, `ConvexCone.isAsymmetric_and_isHalfspace_linearPosCone`.
- `ConvexCone.finsuppPosOrthant`, `ConvexCone.intrinsicCore_finsuppPosOrthant_eq_empty`, `Set.algebraicCore_posHorizRay_eq_empty`, `Set.isRelAlgOpen_posHorizRay`.

**Literature-linked results**

- *theorem, close match* — Vector-space structure of associated subspaces, algebraic core invariance properties, and topology-free halfspace decompositions. (59 declarations; Yu 1974; Bauschke, Borwein & Li 1999)

**Sources**: [Holmes 1975](https://doi.org/10.1007/978-1-4684-9369-6), *Geometric Functional Analysis and its Applications*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Yu 1974](https://doi.org/10.1007/bf00932614), *Cone convexity, cone extreme points, and nondominated solutions in decision problems with multiobjectives*; [Bauschke, Borwein & Li 1999](https://doi.org/10.1007/s101070050083), *Strong conical hull intersection property, bounded linear regularity, Jameson's property (G), and error bounds in convex optimization*


### Joint Convexity of Inverse-Product Logarithmic Functions

`PaperLib.Analysis.Convex.InverseProductLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/InverseProductLog.lean) · 6 public theorems · 0 definitions · 272 lines

This module establishes global first-order Taylor lower bounds and joint convexity for the bivariate inverse-product logarithmic functions $(x, y) \mapsto \log(1 + 1 / (x y))$ and $(x, y) \mapsto \log_b(1 + 1 / (x y))$ ($b > 1$) on the positive orthant $(0, \infty)^2$, together with sharpness witnesses showing that joint convexity fails on all of $\mathbb{R}^2$ and that the function is not jointly concave on $(0, \infty)^2$.

**Main declarations**

- Supporting hyperplane bounds: `Convex.log_one_add_inv_mul_ge_taylor`, `Convex.logb_one_add_inv_mul_ge_taylor`.
- Joint convexity on the positive orthant: `Convex.convexOn_log_one_add_inv_mul`, `Convex.convexOn_logb_one_add_inv_mul`.
- Sharpness counterexamples: `Convex.not_convexOn_univ_log_one_add_inv_mul`, `Convex.not_concaveOn_log_one_add_inv_mul`.

**Literature-linked results**

- *theorem, close match* — Global first-order Taylor lower bounds, joint convexity on the open positive orthant, and failure of global convexity on Euclidean space for log(1 + 1/(xy)). (6 declarations; Meftah 2023; Guan 2007)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Niculescu & Persson 2018](https://doi.org/10.1007/978-3-319-78337-6), *Convex Functions and Their Applications*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Meftah 2023](https://doi.org/10.1090/proc/16292), *Maclaurin type inequalities for multiplicatively convex functions*; [Guan 2007](https://doi.org/10.7153/mia-10-69), *A class of symmetric functions for multiplicatively convex function*


### Linear Vector Optimization Problems and Solution Sets for Approximate Efficiency

`PaperLib.Analysis.Convex.IsLinearVectorOptProblem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Convex/IsLinearVectorOptProblem/Basic.lean) · 24 public theorems · 6 definitions · 372 lines

Flags: 1 formalization caveat

This module develops foundational textbook definitions and characterizations for linear vector optimization problems and solution sets associated with exact and approximate efficiency and Geoffrion proper efficiency:

- **Linear vector optimization problems**: `Multiobjective.IsLinearVectorOptProblem` for a vector optimization problem `(K, X, f)` with an affine objective `f`, a convex polyhedral feasible set `X`, and a convex polyhedral ordering cone `K`, together with coordinatewise affine and linear-plus-constant characterizations (`Multiobjective.isLinearVectorOptProblem_iff_coord_affine`, `Multiobjective.isLinearVectorOptProblem_iff_coord_linear_add`) and the nonnegative-orthant identity example (`Multiobjective.isLinearVectorOptProblem_id_nonnegOrthant`).
- **Efficient and approximate efficient solution sets**: `Multiobjective.efficientSet`, `Multiobjective.approxEfficientSet`, their `_def`/`_iff` API, reduction at zero tolerance (`Multiobjective.approxEfficientSet_zero_eq`), nonnegative-orthant coordinatewise characterization (`Multiobjective.mem_approxEfficientSet_nonnegOrthant_iff`), and radial-cone characterizations (`Multiobjective.mem_approxEfficientSet_iff_radialCone`, `Multiobjective.radialCone_add_inter_neg_iff_of_isSalient`, `Multiobjective.mem_approxEfficientSet_iff_radialCone_add`).
- **Trade-off ratios and Geoffrion proper efficiency sets**: `Multiobjective.tradeOffRatio`, `Multiobjective.geoffrionProperSet`, `Multiobjective.approxGeoffrionProperSet`, reduction at zero tolerance (`Multiobjective.approxGeoffrionProperSet_zero_eq`), inclusion in the approximate efficient set (`Multiobjective.approxGeoffrionProperSet_subset_approxEfficientSet`), trade-off ratio characterization (`Multiobjective.mem_approxGeoffrionProperSet_iff_tradeOffRatio`), and the unbounded trade-off characterization for approximate efficient points failing approximate Geoffrion proper efficiency (`Multiobjective.not_mem_approxGeoffrionProperSet_iff`).

**Main declarations**

- `Multiobjective.IsLinearVectorOptProblem`, `Multiobjective.isLinearVectorOptProblem_def`, `Multiobjective.isLinearVectorOptProblem_iff`, `Multiobjective.isLinearVectorOptProblem_iff_coord_affine`, `Multiobjective.isLinearVectorOptProblem_iff_coord_linear_add`, `Multiobjective.isLinearVectorOptProblem_id_nonnegOrthant`.
- `Multiobjective.efficientSet`, `Multiobjective.efficientSet_def`, `Multiobjective.mem_efficientSet_iff`, `Multiobjective.approxEfficientSet`, `Multiobjective.approxEfficientSet_def`, `Multiobjective.mem_approxEfficientSet_iff`, `Multiobjective.approxEfficientSet_zero_eq`, `Multiobjective.mem_approxEfficientSet_nonnegOrthant_iff`.
- `Multiobjective.mem_approxEfficientSet_iff_radialCone`, `Multiobjective.radialCone_add_inter_neg_iff_of_isSalient`, `Multiobjective.mem_approxEfficientSet_iff_radialCone_add`.
- `Multiobjective.tradeOffRatio`, `Multiobjective.tradeOffRatio_def`, `Multiobjective.tradeOffRatio_apply`, `Multiobjective.geoffrionProperSet`, `Multiobjective.geoffrionProperSet_def`, `Multiobjective.mem_geoffrionProperSet_iff`, `Multiobjective.approxGeoffrionProperSet`, `Multiobjective.approxGeoffrionProperSet_def`, `Multiobjective.mem_approxGeoffrionProperSet_iff`, `Multiobjective.approxGeoffrionProperSet_zero_eq`, `Multiobjective.approxGeoffrionProperSet_subset_approxEfficientSet`, `Multiobjective.mem_approxGeoffrionProperSet_iff_tradeOffRatio`, `Multiobjective.not_mem_approxGeoffrionProperSet_iff`.

**Literature-linked results**

- *theorem, close match* — Proves affine/linear characterizations, radial-cone efficiency criteria, and trade-off ratio characterizations of approximate Geoffrion proper efficiency. (24 declarations; Jahn 2004; Boț, Grad & Wanka 2009; Geoffrion 1968; Loridan 1984)

**Sources**: [Luc 1989](https://doi.org/10.1007/978-3-642-50280-4), *Theory of Vector Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Geoffrion 1968](https://doi.org/10.1016/0022-247x(68)90201-1), *Proper efficiency and the theory of vector maximization*; [Loridan 1984](https://doi.org/10.1007/bf00936165), *ε-solutions in vector minimization problems*; [Boț, Grad & Wanka 2009](https://doi.org/10.1007/978-3-642-02886-1), *Duality in Vector Optimization*


