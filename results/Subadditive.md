# Subadditive

Area `PaperLib.Analysis.Subadditive` of DeepMind's PaperLib: 12 modules, 614 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditivityComplex` | 39 | Additivity Cell Complexes and Polyhedral Vertex Reduction |
| `Basic` | 78 | Subadditive Functionals, Lipschitz Regularity, Sublinear Fill-In, and Hille–Phillips Nonnegativity |
| `ContinuousFekete` | 18 | Continuous-Time Fekete's Lemma for Positive-Argument Subadditive Functions |
| `DeBruijnErdos` | 33 | Cone-Restricted de Bruijn–Erdős Subadditivity |
| `ErodedCubeFekete` | 30 | Eroded-Cube Superadditivity and Multidimensional Fekete Convergence |
| `MonotoneCubeFekete` | 72 | Monotone Cube Superadditivity, Fekete Convergence, and Annular Vanishing |
| `Pexider` | 44 | Pexider Functional Equations on Intervals and Convex Sets |
| `PiecewiseAffine` | 76 | Knot Sets, Piecewise Affine Profiles, and Uniform-Grid Interpolation |
| `PositiveFekete` | 28 | Positive-Index Subadditive Sequences and Linear-Combination Limits |
| `RectSuperadditive` | 40 | Positive-Index Superadditivity and Two-Dimensional Rectangular Fekete Convergence |
| `SemiMultiplicative` | 90 | Semi-Multiplicative Functions, Almost Semi-Additive Transfers, and Conjugate Scale Transforms |
| `TwoSlope` | 66 | Two-Slope Piecewise Affine Decompositions and Two-Ray Subgroup Fill-In |

### Additivity Cell Complexes and Polyhedral Vertex Reduction

`PaperLib.Analysis.Subadditive.AdditivityComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/AdditivityComplex.lean) · 39 public theorems · 6 definitions · 814 lines

Planar polyhedral cell complexes cut out by adjacent breakpoint intervals of a knot set `U ⊆ ℝ`, characterization of cell extreme points and convex hulls, affine structure of the additivity slack `Δφ(x, y) = φ(x) + φ(y) - φ(x + y)` on each cell for piecewise affine functions, extreme-face convexity of the zero-slack additivity domain `E(φ)`, reduction of global and local slack bounds (and global subadditivity) to the vertex locus `V(U)`, and uniform positive slack separation on bounded cell families.

**Main declarations**

- `Subadditive.additivitySlack`, `Subadditive.additivityDomain`, `Subadditive.subadditive_iff_nonneg_additivitySlack`, `Subadditive.additivitySlack_pos_iff_notMem_additivityDomain`, `Subadditive.abs_additivitySlack_sub_le_three_mul`
- `Subadditive.additivityCell`, `Subadditive.additivityComplex`, `Subadditive.familyVertices`, `Subadditive.complexVertices`, `Subadditive.convex_additivityCell`, `Subadditive.isCompact_additivityCell`
- `Subadditive.mem_extremePoints_additivityCell_iff`, `Subadditive.extremePoints_additivityCell_subset_complexVertices`, `Subadditive.IsKnotSet.familyVertices_additivityComplex_eq_complexVertices`, `Subadditive.convexHull_extremePoints_additivityCell`, `Subadditive.IsKnotSet.sUnion_additivityComplex_eq_univ`
- `Subadditive.IsPiecewiseAffineWith.exists_affine_additivitySlack_on_cell`, `Subadditive.IsPiecewiseAffineWith.isExtreme_inter_additivityDomain`, `Subadditive.IsPiecewiseAffineWith.inter_additivityDomain_eq_convexHull_extremePoints`
- `Subadditive.IsPiecewiseAffineWith.forall_mem_additivityComplex_le_additivitySlack_iff`, `Subadditive.IsPiecewiseAffineWith.forall_mem_additivityComplex_lt_additivitySlack_iff`, `Subadditive.IsPiecewiseAffineWith.forall_le_additivitySlack_iff_complexVertices`, `Subadditive.IsPiecewiseAffineWith.subadditive_iff_complexVertices`
- `Subadditive.IsKnotSet.finite_complexVertices_inter_isBounded`, `Subadditive.IsKnotSet.finite_familyVertices_of_isBounded_sUnion`, `Subadditive.IsPiecewiseAffineWith.exists_pos_lt_additivitySlack_of_familyVertices`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / AdditivityComplex. (39 declarations; Hyers, Isac & Rassias 1998; Matkowski & Świątkowski 1993; Laatsch 1964)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*; [Laatsch 1964](https://doi.org/10.2140/pjm.1964.14.209), *Extensions of subadditive functions*


### Subadditive Functionals, Lipschitz Regularity, Sublinear Fill-In, and Hille–Phillips Nonnegativity

`PaperLib.Analysis.Subadditive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/Basic.lean) · 78 public theorems · 5 definitions · 864 lines

This module develops general analytical and algebraic infrastructure for subadditive real-valued functionals on additive monoids, abelian groups, and real normed spaces, building directly on Mathlib's `Subadditive`:

1. **Convex-cone closure and difference-quotient Lipschitz regularity**: closure of `Subadditive` under zero, addition, nonnegative scalar multiplication, pointwise maxima, and additive homomorphism pullbacks; global Lipschitz bounds propagated from small-ball or punctured-ball linear bounds and punctured `EReal` or `ℝ` upper limits; and midpoint sandwich transfers.
2. **Sublinear gauges and subgroup fill-in**: positively homogeneous subadditive gauges (`Subadditive.IsSublinear`), norm and absolute-value instances, nontrivial separation witnesses, subgroup infimal-convolution fill-in (`Subadditive.sublinearFillIn`), global subadditivity, periodicity, subgroup agreement, and the strict gap profile (`Subadditive.fillInCounterexampleFun`).
3. **Quasi-periodic detrending and Hille–Phillips nonnegativity**: quasi-periodic real-valued maps (`Function.IsQuasiPeriodicWith`, `Function.IsQuasiPeriodic`), linear detrending equivalences on `ℝ` and `I → ℝ`, and global nonnegativity of bounded-below or continuous periodic subadditive functions on monoids, `ℝ`, `Fin n → ℝ`, and `EuclideanSpace ℝ (Fin n)`.

**Main declarations**

- `subadditive_iff`, `Subadditive.zero`, `Subadditive.add`, `Subadditive.smul_of_nonneg`, `Subadditive.max`, `Subadditive.comp_map_add`, `Subadditive.comp_addHom`, `Subadditive.comp_addMonoidHom`: convex-cone closure for `Subadditive`.
- `Subadditive.abs_sub_le_of_ball_bound`, `Subadditive.abs_sub_le_of_punctured_ball_bound`, `Subadditive.lipschitzWith_of_local_linear_bound`, `Subadditive.lipschitzWith_of_ereal_limsup_le`, `Subadditive.lipschitzWith_of_limsup_le`, `Subadditive.lipschitzWith_of_subadditive_midpoint_left`, `Subadditive.lipschitzWith_of_subadditive_midpoint_right`: Lipschitz regularity and midpoint transfers.
- `Subadditive.IsSublinear`, `Subadditive.sublinearFillIn`, `Subadditive.sub_mem_lowerBounds_image_sublinearFillIn`, `Subadditive.sub_le_sublinearFillIn`, `Subadditive.subadditive_sublinearFillIn`, `Subadditive.sublinearFillIn_eq_on_subgroup`, `Subadditive.fillInCounterexampleFun`, `Subadditive.sublinearFillIn_fillInCounterexampleFun_lt`: sublinear gauges and subgroup fill-in.
- `Function.IsQuasiPeriodicWith`, `Function.IsQuasiPeriodic`, `Function.periodic_sub_div_mul_iff_isQuasiPeriodicWith`, `Function.periodic_sub_dotProduct_iff_isQuasiPeriodicWith`: quasi-periodic detrending.
- `Subadditive.nonneg_of_bddBelow`, `Subadditive.nonneg_of_exists_le`, `Subadditive.nonneg_of_continuous_of_periodic`, `Subadditive.nonneg_of_continuous_of_intPeriodic`, `Subadditive.nonneg_of_continuous_of_intPeriodic_pi`: Hille–Phillips nonnegativity.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / Basic. (78 declarations; Fekete 1923; Matkowski & Świątkowski 1993; Laatsch 1964; Hammersley 1962)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*; [Laatsch 1964](https://doi.org/10.2140/pjm.1964.14.209), *Extensions of subadditive functions*; [Hammersley 1962](https://doi.org/10.1017/s030500410003646x), *Generalization of the Fundamental Theorem on Subadditive Functions*


### Continuous-Time Fekete's Lemma for Positive-Argument Subadditive Functions

`PaperLib.Analysis.Subadditive.ContinuousFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/ContinuousFekete.lean) · 18 public theorems · 2 definitions · 428 lines

For a real-valued function $f : \mathbb{R} \to \mathbb{R}$ that is subadditive on $(0, \infty)$, $f(s + t) \le f(s) + f(t)$ for all $s, t > 0$, boundedness above on compact subintervals of $(0, \infty)$ (or even merely on $[s, 2s]$ for each $s > 0$) suffices for Fekete convergence of $f(t)/t$ as $t \to \infty$ to $\inf_{t > 0} f(t)/t$. No continuity or measurability assumption is needed, and $f$ is permitted to take negative values.

**Main declarations**

- `Subadditive.PosRealSubadditive`, `Subadditive.posRealSubadditive_def`, `Subadditive.posRealSubadditive_iff`, `Subadditive.posRealSubadditive`.
- `Subadditive.PosRealSubadditive.zero`, `Subadditive.PosRealSubadditive.add`, `Subadditive.PosRealSubadditive.smul_of_nonneg`, `Subadditive.PosRealSubadditive.max`, `Subadditive.PosRealSubadditive.apply_nsmul_le`.
- `Subadditive.continuousFeketeLim`, `Subadditive.continuousFeketeLim_def`, `Subadditive.tendsto_coe_div_atTop_continuousFeketeLim`, `Subadditive.tendsto_div_atTop_csInf`, `Subadditive.tendsto_div_atTop_csInf_of_linear_lower`, `Subadditive.tendsto_div_atTop_csInf_of_nonneg`, `Subadditive.tendsto_div_atTop_csInf_of_continuous`.
- `Subadditive.id_posRealSubadditive_witness`, `Subadditive.not_posRealSubadditive_sq`, `Subadditive.neg_id_posRealSubadditive_witness`, `Subadditive.discontinuous_posRealSubadditive_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / ContinuousFekete. (18 declarations; Hammersley 1962; Matkowski & Świątkowski 1993; Fekete 1923)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Hammersley 1962](https://doi.org/10.1017/s030500410003646x), *Generalization of the Fundamental Theorem on Subadditive Functions*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*


### Cone-Restricted de Bruijn–Erdős Subadditivity

`PaperLib.Analysis.Subadditive.DeBruijnErdos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/DeBruijnErdos.lean) · 33 public theorems · 3 definitions · 432 lines

In their study of linear and quadratic recursion formulas, de Bruijn and Erdős (1952) proved that Fekete's convergence of $a(n)/n$ to $\inf_{n \ge 1} a(n)/n$ persists when subadditivity $a(n + m) \le a(n) + a(m)$ is assumed only on the diagonal cone $n/2 \le m \le 2n$ ($n, m \ge 1$). This module develops:

1. **Cone-restricted subadditivity and closure**: `Subadditive.IsDeBruijnErdosSubadditive`, `_def`/`_iff` APIs, real cone equivalences, implications from `Subadditive.PosSubadditive` and `Subadditive`, convex-cone and maximum closure, and norm composition.
2. **Multiples and dyadic peel reduction**: `Subadditive.IsDeBruijnErdosSubadditive.apply_mul_le`, `Subadditive.IsDeBruijnErdosSubadditive.peel_step_le`, and `Subadditive.IsDeBruijnErdosSubadditive.exists_mul_add_le`.
3. **de Bruijn–Erdős convergence theorems**: `Subadditive.deBruijnErdosLim`, upper-limit absorption, bounded-below and nonnegative real convergence, and unconditional `EReal` convergence.
4. **Non-vacuity and separation witnesses**: `Subadditive.deBruijnErdosSepSeq`, separation from `Subadditive.PosSubadditive`, exact limit $-1$, and the quadratic counterexample.

**Main declarations**

- `Subadditive.IsDeBruijnErdosSubadditive`, `Subadditive.isDeBruijnErdosSubadditive_iff_real`, `Subadditive.isDeBruijnErdosSubadditive_iff_real_of_left_pos`, `Subadditive.PosSubadditive.isDeBruijnErdosSubadditive`, `Subadditive.isDeBruijnErdosSubadditive`, `Subadditive.isDeBruijnErdosSubadditive_norm_of_norm_add_le`.
- `Subadditive.IsDeBruijnErdosSubadditive.apply_mul_le`, `Subadditive.IsDeBruijnErdosSubadditive.peel_step_le`, `Subadditive.IsDeBruijnErdosSubadditive.exists_mul_add_le`.
- `Subadditive.deBruijnErdosLim`, `Subadditive.deBruijnErdosLim_le_div`, `Subadditive.IsDeBruijnErdosSubadditive.eventually_div_lt_of_div_lt`, `Subadditive.IsDeBruijnErdosSubadditive.tendsto_div`, `Subadditive.IsDeBruijnErdosSubadditive.tendsto_div_of_nonneg`, `Subadditive.IsDeBruijnErdosSubadditive.tendsto_ereal_div`.
- `Subadditive.deBruijnErdosSepSeq`, `Subadditive.isDeBruijnErdosSubadditive_deBruijnErdosSepSeq`, `Subadditive.not_posSubadditive_deBruijnErdosSepSeq`, `Subadditive.exists_isDeBruijnErdosSubadditive_not_posSubadditive`, `Subadditive.deBruijnErdosLim_deBruijnErdosSepSeq`, `Subadditive.not_isDeBruijnErdosSubadditive_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / DeBruijnErdos. (33 declarations; Bruijn & Erdös 1952; de Bruijn & Erdös 1951; Fekete 1923)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Bruijn & Erdös 1952](https://doi.org/10.1016/s1385-7258(52)50021-0), *Some linear and some quadratic recursion formulas. II*; [de Bruijn & Erdös 1951](https://doi.org/10.1016/s1385-7258(51)50054-9), *Some Linear and Some Quadratic Recursion Formulas. I*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*


### Eroded-Cube Superadditivity and Multidimensional Fekete Convergence

`PaperLib.Analysis.Subadditive.ErodedCubeFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/ErodedCubeFekete.lean) · 30 public theorems · 3 definitions · 491 lines

In spatial point processes, continuum percolation, and statistical mechanics on $\mathbb{R}^d$, superadditive functionals evaluated on macroscopic cubes $[-n, n]^d$ acquire a finite interaction corridor of width $R_0$ and boundary surface errors of order $n^{d - 1}$ when packing $[-n, n]^d$ by $\lfloor n / m \rfloor^d$ eroded sub-cubes of half-side $m - R_0$. This module formalizes macroscopic cube volumes, surface-area deficit bounds, eroded-cube superadditivity predicates, separation witnesses, and multidimensional Fekete convergence in `EReal` and `ℝ`.

**Main declarations**

- `Subadditive.cubeVol`: macroscopic volume $(2n)^d$ of $[-n, n]^d$ at integer scale $n$.
- `Subadditive.cubeVol_sub_mul_cubeVol_le_surface_error`: eroded packing surface-deficit bound.
- `Subadditive.IsErodedCubeSuperadditiveWith`, `Subadditive.IsErodedCubeVolumeSuperadditive`: eroded-cube superadditivity with surface constants $(C_1, C_2)$ and volume superadditivity.
- `Subadditive.ereal_limsup_shift_div_cubeVol_eq`, `Subadditive.ereal_limsup_add_div_cubeVol_eq`: shift invariance of `EReal` cube-volume upper limits under $m \mapsto m - R_0$ and $k \mapsto k + R_0$.
- `Subadditive.IsErodedCubeSuperadditiveWith.ereal_tendsto_div_cubeVol`, `Subadditive.tendsto_erodedCubeSuperadditive_div_cubeVol`, `Subadditive.IsErodedCubeSuperadditiveWith.exists_tendsto_div_cubeVol_of_bounds`: multidimensional Fekete convergence in `EReal` and under two-sided density bounds in `ℝ`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / ErodedCubeFekete. (30 declarations; Kingman 1968; Hammersley 1974; Liggett 1985; Hammersley 1962)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Hammersley 1974](https://doi.org/10.1214/aop/1176996611), *Postulates for Subadditive Processes*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*; [Hammersley 1962](https://doi.org/10.1017/s030500410003646x), *Generalization of the Fundamental Theorem on Subadditive Functions*


### Monotone Cube Superadditivity, Fekete Convergence, and Annular Vanishing

`PaperLib.Analysis.Subadditive.MonotoneCubeFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/MonotoneCubeFekete.lean) · 72 public theorems · 2 definitions · 867 lines

Nonnegative extensive functionals on macroscopic cubes $[-n, n]^d$ (such as relative entropy in continuum statistical mechanics) are monotone in $n$ and superadditive under disjoint sub-cube packing: $\lfloor n / m \rfloor^d \, s(m) \le s(n)$ for all $0 < m \le n$, taking values in $[0, \infty]$ (`ℝ≥0∞`). Building on `Subadditive.cubeVol` from `PaperLib.Analysis.Subadditive.ErodedCubeFekete`, this module develops:

1. `Subadditive.IsMonotoneCubeSuperadditive` (`ℝ≥0∞`) and `Subadditive.IsMonotoneCubeSuperadditiveReal` (`ℝ`), with `_def`/`_iff` APIs, cone and maximum closure, `ENNReal.ofReal`/`ENNReal.toReal` bridges, and embedding into zero-corridor `Subadditive.IsErodedCubeSuperadditiveWith`.
2. Packing-density and cube-volume ratio limits (`Subadditive.tendsto_natDiv_pow_div_cubeVol`, `Subadditive.tendsto_cubeVol_add_div_cubeVol`) and general shift-invariance / annular-vanishing theorems in `ℝ`, `ℝ≥0∞`, and `EReal`.
3. Unified `ℝ≥0∞` monotone cube Fekete convergence to $\sup_{m \ge 1} s(m) / (2m)^d$ (both finite and infinite limits), `EReal` and finite-limit `ℝ` forms, automatic finiteness $s(n) \ne \infty$ for all $n \in \mathbb{N}$ (including $n = 0$), and annular vanishing.
4. Non-vacuity and separation witnesses (finite limit $1$, infinite limit $\infty$, scaling failure, and monotonicity sharpness at $n = 0$).

**Main declarations**

- `Subadditive.IsMonotoneCubeSuperadditive`, `Subadditive.IsMonotoneCubeSuperadditiveReal`: monotone cube-packing superadditivity predicates in `ℝ≥0∞` and `ℝ`.
- `Subadditive.isMonotoneCubeSuperadditive_ofReal_iff`, `Subadditive.IsMonotoneCubeSuperadditiveReal.isErodedCubeSuperadditiveWith`: exact bridges between `ℝ`, `ℝ≥0∞`, and zero-corridor `IsErodedCubeSuperadditiveWith`.
- `Subadditive.tendsto_natDiv_pow_div_cubeVol`, `Subadditive.tendsto_cubeVol_add_div_cubeVol`: packing density and shifted volume-ratio limits.
- `Subadditive.tendsto_shift_add_div_cubeVol`, `Subadditive.tendsto_shift_sub_div_cubeVol`, `Subadditive.tendsto_shift_add_sub_div_cubeVol`, `Subadditive.tendsto_sub_shift_sub_div_cubeVol`, `Subadditive.tendsto_shift_add_sub_shift_sub_div_cubeVol`, `Subadditive.ennreal_tendsto_shift_add_div_cubeVol`, `Subadditive.ennreal_tendsto_shift_sub_div_cubeVol`, `Subadditive.ennreal_tendsto_shift_add_sub_div_cubeVol`, `Subadditive.ennreal_tendsto_sub_shift_sub_div_cubeVol`, `Subadditive.ereal_tendsto_shift_add_div_cubeVol`, `Subadditive.ereal_tendsto_shift_sub_div_cubeVol`: general shift-invariance and annular-vanishing theorems.
- `Subadditive.IsMonotoneCubeSuperadditive.tendsto_div_cubeVol_iSup`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_toEReal_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditive.ne_top_of_iSup_ne_top`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_toReal_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_annulus_add_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_toReal_annulus_add_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_toReal_annulus_sub_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditive.tendsto_toReal_annulus_add_sub_div_cubeVol`, `Subadditive.IsMonotoneCubeSuperadditiveReal.tendsto_div_cubeVol_of_le_mul`: monotone cube Fekete convergence, finiteness propagation, and annular vanishing.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / MonotoneCubeFekete. (72 declarations; Kingman 1968; Hammersley 1974; Liggett 1985; Fekete 1923)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*; [Hammersley 1974](https://doi.org/10.1214/aop/1176996611), *Postulates for Subadditive Processes*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*


### Pexider Functional Equations on Intervals and Convex Sets

`PaperLib.Analysis.Subadditive.Pexider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/Pexider.lean) · 44 public theorems · 8 definitions · 916 lines

This module develops local Pexider and restricted additivity predicates and proves the one-dimensional and higher-dimensional Pexider interval rigidity theorems on intervals and convex subsets of real vector and seminormed spaces:

1. **Local Pexider and restricted additivity (`Subadditive.IsPexiderOn`, `Subadditive.IsAdditiveOn`)**: functional equations `f u + g v = h (u + v)` and `π u + π v = π (u + v)` on `U × V`, symmetry, monotonicity, and `AddMonoidHom.isAdditiveOn`.
2. **One-dimensional Pexider interval rigidity (`Subadditive.pexider_interval_lemma`)**: bounded solutions on `[u₁, u₂] × [v₁, v₂]` (`u₁ < u₂`, `v₁ < v₂`, boundedness via `Subadditive.exists_abs_le_iff_bddBelow_and_bddAbove`) are affine on `[u₁, u₂]`, `[v₁, v₂]`, and `[u₁ + v₁, u₂ + v₂]` with unique common slope `(f u₂ - f u₁) / (u₂ - u₁)`.
3. **Directional and subspace Pexider rigidity (`Subadditive.directional_interval_lemma`, `Subadditive.subspace_interval_lemma`, `Subadditive.full_space_interval_lemma`)**: affine segment stability (`Subadditive.convex_add_smul_mem_of_mem_Icc`) propagates rigidity along directions and yields `g : Module.Dual ℝ L` governing `π` across `U`, `V`, and `U + V`.
4. **Euclidean planar witnesses (`Subadditive.planarAffineWitness`, `Subadditive.planarQuadraticWitness`, `Subadditive.planarUnitBox`)**: separation witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Subadditive.IsPexiderOn`, `Subadditive.IsAdditiveOn`, `AddMonoidHom.isAdditiveOn`.
- `Subadditive.exists_abs_le_iff_bddBelow_and_bddAbove`, `Subadditive.pexider_sub_add_nat_mul_eq`, `Subadditive.pexider_rat_slope_eq`, `Subadditive.pexider_affine_on_first_Icc`, `Subadditive.pexider_interval_lemma`, `Subadditive.pexider_interval_lemma_of_bdd`, `Subadditive.pexider_interval_slope_unique`.
- `Subadditive.convex_add_smul_mem_of_mem_Icc`, `Subadditive.directional_interval_lemma_Icc`, `Subadditive.directional_interval_lemma`, `Subadditive.directional_slope_eq`.
- `Subadditive.stepRadius`, `Subadditive.subspaceSlopeAt`, `Subadditive.subspaceDualAt`, `Subadditive.subspace_interval_lemma`, `Subadditive.full_space_interval_lemma`.
- `Subadditive.planarAffineWitness`, `Subadditive.planarQuadraticWitness`, `Subadditive.planarUnitBox`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / Pexider. (44 declarations; McKiernan 1979; McKiernan 1979; Baron & Kannappan 1990)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [McKiernan 1979](https://doi.org/10.2140/pjm.1979.82.499), *General Pexider equations. I. Existence of injective solutions*; [McKiernan 1979](https://doi.org/10.2140/pjm.1979.82.503), *General Pexider equations. II. An application of the theory of webs*; [Baron & Kannappan 1990](https://doi.org/10.4064/fm-134-3-247-254), *On the Pexider difference*


### Knot Sets, Piecewise Affine Profiles, and Uniform-Grid Interpolation

`PaperLib.Analysis.Subadditive.PiecewiseAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/PiecewiseAffine.lean) · 76 public theorems · 5 definitions · 961 lines

Unbounded locally finite knot sets and adjacent breakpoint intervals on `ℝ`, globally defined one-dimensional piecewise affine functions with explicit breakpoint sets, equivalence with `TauCeti.IsPLOn` on `ℝ` and `TauCeti.IsPiecewiseAffineOn` on compact intervals, and uniform-grid secant affine interpolation of two-sided discrete profiles `u : ℤ → ℝ` preserving piecewise affineness, periodicity, subadditivity, reflection symmetry, and uniform oscillation bounds.

**Main declarations**

- `Subadditive.IsKnotSet`, `Subadditive.IsAdjacentPair`, `Subadditive.isKnotSet_periodic_finite`, `Subadditive.isKnotSet_zmultiples`, `Subadditive.IsKnotSet.exists_isAdjacentPair_mem_Ico`, `Subadditive.IsAdjacentPair.eq_of_mem_Ico`, `Subadditive.IsKnotSet.existsUnique_isAdjacentPair_mem_Ico`, `Subadditive.IsKnotSet.finite_adjacentPair_inter_isBounded`, `Subadditive.periodic_knot_subinterval_of_isAdjacentPair`
- `Subadditive.IsPiecewiseAffineWith`, `Subadditive.IsPiecewiseAffine`, `Subadditive.IsPiecewiseAffineWith.of_cover`, `Subadditive.IsPiecewiseAffine.continuous`, `Subadditive.IsKnotSet.isPiecewiseAffineWith_iff`, `Subadditive.IsPiecewiseAffineWith.add_union`, `Subadditive.IsPiecewiseAffineWith.sub_union`, `Subadditive.IsPiecewiseAffineWith.comp_affine`, `Subadditive.IsPiecewiseAffineWith.ite_le`, `Subadditive.IsPiecewiseAffineWith.of_periodic_eqOn_Icc`
- `Subadditive.IsPiecewiseAffine.isPLOn_univ`, `Subadditive.IsPiecewiseAffine.isPiecewiseAffineOn_Icc`, `Subadditive.IsPiecewiseAffine.exists_partition_Icc`, `Subadditive.isPiecewiseAffine_iff_isPLOn_univ`
- `Subadditive.gridAffineInterp`, `Subadditive.gridAffineInterp_one_eq_linearInterpolate`, `Subadditive.isPiecewiseAffineWith_gridAffineInterp`, `Subadditive.periodic_gridAffineInterp`, `Subadditive.subadditive_gridAffineInterp`, `Subadditive.gridAffineInterp_add_reflect_eq`, `Subadditive.abs_gridAffineInterp_sample_sub_le`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / PiecewiseAffine. (76 declarations; Laatsch 1964; Matkowski & Świątkowski 1993; Kuczma 2009)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Kuczma, Choczewski & Ger 1990](https://doi.org/10.1017/cbo9781139086639), *Iterative Functional Equations*; [Laatsch 1964](https://doi.org/10.2140/pjm.1964.14.209), *Extensions of subadditive functions*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*


### Positive-Index Subadditive Sequences and Linear-Combination Limits

`PaperLib.Analysis.Subadditive.PositiveFekete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/PositiveFekete.lean) · 28 public theorems · 2 definitions · 455 lines

Flags: 1 formalization caveat

In combinatorics, ergodic theory, and asymptotic geometry, real sequences $a : \mathbb{N} \to \mathbb{R}$ are frequently defined or subadditive only for positive indices $m, n \ge 1$, while coupled asymptotic densities $(l_n, c_n)$ obey Fekete subadditivity only after passing to linearly independent combinations $n (\alpha_i l_n + \beta_i c_n)$. This module develops:

1. **Positive-index subadditivity and zero extension**: `Subadditive.PosSubadditive`, its algebraic cone closure (`zero`, `add`, `smul_of_nonneg`, `max`), the zero extension `Subadditive.posZeroExtend`, and the exact equivalence `Subadditive.subadditive_posZeroExtend_iff`.
2. **Bounded Fekete convergence for global and positive-index sequences**: `Subadditive.tendsto_div_of_nonneg_of_le`, `Subadditive.tendsto_div_of_bdd`, `Subadditive.tendsto_div_of_pos`, `Subadditive.tendsto_div_of_pos_of_bdd`, and the rescaled variant `Subadditive.tendsto_of_posSubadditive_natCast_mul`.
3. **Invertible linear-combination limits and separation witnesses**: general $2 \times 2$ simultaneous convergence `Subadditive.tendsto_pair_of_posSubadditive_linear_comb`, the $[0, 1]$ coupled specialization `Subadditive.tendsto_of_subadditive_linear_combinations` (and ordered limit form `Subadditive.tendsto_of_subadditive_linear_combinations_le`), and positive, negative, and active separation witnesses (`Subadditive.natCast_posSubadditive_witness`, `Subadditive.not_posSubadditive_sq`, `Subadditive.exists_posSubadditive_not_subadditive`, `Subadditive.subadditive_linear_comb_witness`).

**Main declarations**

- `Subadditive.PosSubadditive`: positive-index subadditivity $u(m + n) \le u(m) + u(n)$ for $1 \le m, 1 \le n$.
- `Subadditive.posZeroExtend`, `Subadditive.subadditive_posZeroExtend_iff`: canonical extension by $0 \mapsto 0$ reducing positive-index subadditivity on $\mathbb{N}$ to `Subadditive`.
- `Subadditive.tendsto_div_of_nonneg_of_le`, `Subadditive.tendsto_div_of_bdd`: Fekete convergence of $a(n) / n$ into $[0, C]$ or $[c, C]$ under linear growth bounds on $n \ge 1$.
- `Subadditive.tendsto_div_of_pos`, `Subadditive.tendsto_div_of_pos_of_bdd`, `Subadditive.tendsto_of_posSubadditive_natCast_mul`: positive-index Fekete convergence via zero extension.
- `Subadditive.tendsto_pair_of_posSubadditive_linear_comb`, `Subadditive.tendsto_of_subadditive_linear_combinations`, `Subadditive.tendsto_of_subadditive_linear_combinations_le`: simultaneous convergence of coupled sequences from invertible linear combinations with positive-index subadditive rescalings.
- `Subadditive.natCast_posSubadditive_witness`, `Subadditive.not_posSubadditive_sq`, `Subadditive.exists_posSubadditive_not_subadditive`, `Subadditive.subadditive_linear_comb_witness`: positive, negative, separation, and active non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / PositiveFekete. (28 declarations; Fekete 1923; Hammersley 1962; Kingman 1968)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Hammersley 1962](https://doi.org/10.1017/s030500410003646x), *Generalization of the Fundamental Theorem on Subadditive Functions*; [Kingman 1968](https://doi.org/10.1111/j.2517-6161.1968.tb00749.x), *The Ergodic Theory of Subadditive Stochastic Processes*


### Positive-Index Superadditivity and Two-Dimensional Rectangular Fekete Convergence

`PaperLib.Analysis.Subadditive.RectSuperadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/RectSuperadditive.lean) · 40 public theorems · 8 definitions · 952 lines

In lattice combinatorics, symbolic dynamics, and statistical mechanics on planar strips and grids, counting functions $f(m, n)$ on $m \times n$ rectangles are supermultiplicative along horizontal and vertical concatenation ($f(m_1, n) f(m_2, n) \le f(m_1 + m_2, n)$ and $f(m, n_1) f(m, n_2) \le f(m, n_1 + n_2)$ for $m, m_i, n, n_i \ge 1$), so $u(m, n) = \log f(m, n)$ is rectangularly superadditive. This module develops:

1. **One-dimensional positive-index superadditivity and supermultiplicativity**: `Subadditive.PosSuperadditive` and `Subadditive.PosSupermultiplicative`, negation/logarithmic bridges, and Fekete convergence (`tendsto_div_sSup`, `tendsto_rpow_sSup`, `tendsto_rpow_mul_sSup`).
2. **Bivariate rectangular superadditivity and supermultiplicativity**: `Subadditive.PosRectSuperadditive` and `Subadditive.PosRectSupermultiplicative`, logarithmic bridge, integer-multiple bounds (`apply_mul_left_ge`, `apply_mul_right_ge`, `apply_mul_ge`), and monotonicity (`mono`).
3. **Two-dimensional rectangular Fekete convergence**: `Subadditive.rectSup`, `Subadditive.rowSup`, `Subadditive.rectGrowthConst`, and `Subadditive.rowGrowthConst`, with joint `atTop ×ˢ atTop`, fixed-width row, and strip-to-plane convergence plus explicit bounds.
4. **Boundary-shift sandwich transfers and separation witnesses**: `Subadditive.tendsto_rpow_of_sandwich_rect`, `Subadditive.tendsto_rpow_of_sandwich_row`, `Subadditive.tendsto_rowLimit_of_sandwich`, `Subadditive.posRectSupermultiplicative_two_pow_mul`, `Subadditive.rectGrowthConst_two_pow_mul`, and `Subadditive.not_posRectSupermultiplicative_two_pow_add`.

**Main declarations**

- `Subadditive.PosSuperadditive`, `Subadditive.PosSupermultiplicative`, `Subadditive.PosSuperadditive.tendsto_div_sSup`, `Subadditive.PosSupermultiplicative.tendsto_rpow_sSup`, `Subadditive.PosSupermultiplicative.tendsto_rpow_mul_sSup`.
- `Subadditive.PosRectSuperadditive`, `Subadditive.PosRectSupermultiplicative`, `Subadditive.rectSup`, `Subadditive.rowSup`, `Subadditive.rectGrowthConst`, `Subadditive.rowGrowthConst`.
- `Subadditive.PosRectSuperadditive.tendsto_div_rectSup`, `Subadditive.PosRectSuperadditive.tendsto_div_rowSup`, `Subadditive.PosRectSuperadditive.tendsto_rowSup_rectSup`, `Subadditive.PosRectSupermultiplicative.tendsto_rpow_rectGrowthConst`, `Subadditive.PosRectSupermultiplicative.tendsto_rpow_rowGrowthConst`, `Subadditive.PosRectSupermultiplicative.tendsto_rowGrowthConst_rectGrowthConst`.
- `Subadditive.tendsto_rpow_of_sandwich_rect`, `Subadditive.tendsto_rpow_of_sandwich_row`, `Subadditive.tendsto_rowLimit_of_sandwich`, `Subadditive.posRectSupermultiplicative_two_pow_mul`, `Subadditive.rectGrowthConst_two_pow_mul`, `Subadditive.not_posRectSupermultiplicative_two_pow_add`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / RectSuperadditive. (40 declarations; Fekete 1923; Hammersley 1974; Liggett 1985)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Hammersley 1974](https://doi.org/10.1214/aop/1176996611), *Postulates for Subadditive Processes*; [Liggett 1985](https://doi.org/10.1214/aop/1176992811), *An Improved Subadditive Ergodic Theorem*


### Semi-Multiplicative Functions, Almost Semi-Additive Transfers, and Conjugate Scale Transforms

`PaperLib.Analysis.Subadditive.SemiMultiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/SemiMultiplicative.lean) · 90 public theorems · 8 definitions · 942 lines

In nonlinear elliptic differential inequalities, Orlicz–Sobolev theory, and asymptotic growth analysis on $(0, \infty)$, nonlinearities frequently satisfy submultiplicativity up to a positive factor ($c \, g(t_1 t_2) \le g(t_1) g(t_2)$ for $t_1, t_2 > 0$). Under the group isomorphism $\exp : (\mathbb{R}, +) \xrightarrow{\sim} ((0, \infty), \cdot)$, semi-multiplicativity and almost semi-multiplicativity correspond to subadditivity and almost semi-additivity on $\mathbb{R}$. When an elliptic principal part is governed by an increasing bijection $\varphi$ of $(0, \infty)$ with almost semi-multiplicative inverse $\varphi^{-1}$, the conjugate scale transform $\eta(t) := t / \varphi^{-1}(1 / t)$ governs capacity and blow-up estimates via its inverse $\eta^{-1}$ and a reciprocal scale-product inequality.

**Main declarations**

- `Subadditive.IsSemiMultiplicativeOnPos`, `Subadditive.IsMultiplicativeOnPos`, `Subadditive.IsAlmostSemiMultiplicativeWith`, `Subadditive.IsAlmostSemiMultiplicative`, `Subadditive.IsAlmostSemiAdditiveWith`, `Subadditive.IsAlmostSemiAdditive`: positive multiplicative and additive subadditivity predicates.
- `Subadditive.isSemiMultiplicativeOnPos_iff_subadditive_log_comp_exp`, `Subadditive.isAlmostSemiMultiplicative_iff_isAlmostSemiAdditive_log_comp_exp`: exact transfers along $s \mapsto \log(g(\exp s))$.
- `Subadditive.IsAlmostSemiMultiplicative.mul`, `Subadditive.IsAlmostSemiMultiplicative.comp_of_monotoneOn`, `Subadditive.not_isAlmostSemiMultiplicative_inv_comp_one_add`: product and monotone superposition closure and sharpness of outer monotonicity.
- `Subadditive.IsAlmostSemiMultiplicativeWith.div_le_map_mul`, `Subadditive.IsAlmostSemiMultiplicative.exists_dilation_bounds`, `Subadditive.IsAlmostSemiMultiplicative.exists_le_of_div_mem_Icc`: quotient lower bounds, two-sided dilation bounds, and compact ratio estimates.
- `Subadditive.conjScaleTransform`, `Subadditive.conjScaleInv`, `Subadditive.bijOn_conjScaleTransform`, `Subadditive.continuousOn_conjScaleTransform`, `Subadditive.isAlmostSemiMultiplicative_conjScaleInv`, `Subadditive.exists_dilation_bounds_conjScaleTransform`, `Subadditive.exists_dilation_bounds_conjScaleInv`, `Subadditive.exists_mul_conjScaleTransform_div_conjScaleInv_le`: conjugate scale transform, canonical inverse, dilation bounds, and reciprocal scale-product inequality.
- `Subadditive.isMultiplicativeOnPos_rpow`, `Subadditive.isAlmostSemiMultiplicative_rpow_mul_log_rpow`, `Subadditive.not_isAlmostSemiMultiplicative_exp`: power, logarithmic-power, and exponential benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / SemiMultiplicative. (90 declarations; Czerwik 2002; Matkowski & Świątkowski 1993; Laatsch 1964)

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Kuczma, Choczewski & Ger 1990](https://doi.org/10.1017/cbo9781139086639), *Iterative Functional Equations*; [Czerwik 2002](https://doi.org/10.1142/9789812778116), *Functional Equations and Inequalities in Several Variables*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*; [Laatsch 1964](https://doi.org/10.2140/pjm.1964.14.209), *Extensions of subadditive functions*


### Two-Slope Piecewise Affine Decompositions and Two-Ray Subgroup Fill-In

`PaperLib.Analysis.Subadditive.TwoSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subadditive/TwoSlope.lean) · 66 public theorems · 7 definitions · 924 lines

This module develops the structural, measure-theoretic, and infimal-convolution theory of one-dimensional two-slope piecewise affine functions on `ℝ`, building on `PaperLib.Analysis.Subadditive.Basic` and `PaperLib.Analysis.Subadditive.PiecewiseAffine`:

1. **Two-slope piecewise affine functions (`IsTwoSlopeWith`, `IsTwoSlope`)**: locally finite closed interval covers on which `φ : ℝ → ℝ` is affine with slope in `{sPos, sNeg}` (`sNeg < sPos`), universe-polymorphic cover construction, knot-set adjacent-pair characterization, closure under positive scaling, affine drift addition, positive affine precomposition, simultaneous domain and range reflection, continuous pasting, and periodic extension, plus separation witnesses.
2. **Slope-length functionals and unique increment measure decomposition (`twoSlopePosLen`, `twoSlopeNegLen`)**: algebraic length and increment identities, endpoint additivity, finite two-slope interval partitions summing subinterval lengths, compact-interval characterization of `IsTwoSlope`, nonnegativity, Lipschitz-type directional slope bounds, and unique decomposition `(μ₁, μ₂) ∈ ℝ₊²` of increments on `[x, y]`.
3. **Two-ray sublinear gauges and subgroup fill-in preservation (`twoRaySublinear`, `twoRayFillInKnot`, `twoRayFillInKnotSet`)**: piecewise linear two-ray gauges on `ℝ`, unconditional positive homogeneity, exact sublinearity characterization `sNeg ≤ sPos`, explicit `min` formula and attainment on knot-set subgroups, and preservation of `IsKnotSet`, `IsTwoSlopeWith`, `IsTwoSlope`, and global `Subadditive` under `sublinearFillIn`.

**Main declarations**

- `Subadditive.IsTwoSlopeWith`, `Subadditive.IsTwoSlope`, `Subadditive.IsTwoSlopeWith.of_cover`, `Subadditive.IsKnotSet.isTwoSlopeWith_iff`: two-slope piecewise affine predicates, cover constructor, and knot-set characterization.
- `Subadditive.IsTwoSlopeWith.smul_pos`, `Subadditive.IsTwoSlopeWith.add_affine`, `Subadditive.IsTwoSlopeWith.comp_affine_pos`, `Subadditive.IsTwoSlopeWith.const_sub_comp_sub`, `Subadditive.IsTwoSlopeWith.ite_le`, `Subadditive.IsTwoSlopeWith.of_periodic_eqOn_Icc`: structural closure operations.
- `Subadditive.twoSlopePosLen`, `Subadditive.twoSlopeNegLen`, `Subadditive.IsTwoSlopeWith.exists_partition_twoSlopeLen_eq_sum`, `Subadditive.isTwoSlope_iff_forall_Icc`, `Subadditive.IsTwoSlope.existsUnique_measure_decomposition`: slope-length functionals, compact interval partition characterization, and unique nonnegative increment decomposition.
- `Subadditive.twoRaySublinear`, `Subadditive.twoRaySublinear_mul_of_nonneg`, `Subadditive.twoRaySublinear_smul_of_nonneg`, `Subadditive.isSublinear_twoRaySublinear_iff`, `Subadditive.twoRayFillInKnot`, `Subadditive.twoRayFillInKnotSet`, `Subadditive.sublinearFillIn_twoRaySublinear_eq_min_on_Icc`, `Subadditive.isKnotSet_twoRayFillInKnotSet`, `Subadditive.isTwoSlopeWith_sublinearFillIn_twoRaySublinear`, `Subadditive.isTwoSlope_sublinearFillIn_zmultiples`, `Subadditive.subadditive_sublinearFillIn_zmultiples`: two-ray sublinear gauges, knot-set preservation, and two-slope / subadditive preservation under subgroup fill-in.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subadditive / TwoSlope. (66 declarations; Laatsch 1964; Hyers, Isac & Rassias 1998; Matkowski & Świątkowski 1993)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; [Laatsch 1964](https://doi.org/10.2140/pjm.1964.14.209), *Extensions of subadditive functions*; [Hyers, Isac & Rassias 1998](https://doi.org/10.1007/978-1-4612-1790-9), *Stability of Functional Equations in Several Variables*; [Matkowski & Świątkowski 1993](https://doi.org/10.1090/s0002-9939-1993-1176072-2), *On subadditive functions*


