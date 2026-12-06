# Sum Of Translates

Area `PaperLib.Analysis.SumOfTranslates` of DeepMind's PaperLib: 10 modules, 210 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntiLipschitz` | 2 | Local Anti-Lipschitz Estimate and Global Injectivity for Sum of Translates |
| `Comparison` | 11 | Topological Comparison and Widening/Shortening Perturbation Lemmas |
| `Continuity` | 20 | Continuity and Semicontinuity of Interval Sum of Translates Maxima |
| `Defs` | 88 | Sum of Translates Functions: Kernels, External Fields, Simplices, and Maxima |
| `DifferenceMap` | 22 | Admissible Set, Difference Map, and $(PM_0)$ Propagation for Sum of Translates |
| `Extrema` | 8 | Torus Minimax and Maximin Equioscillation Theorems for Sum of Translates |
| `Homeomorphism` | 8 | Interval Difference Homeomorphism Theorem and Unique Equioscillation |
| `Lipschitz` | 22 | Local Lipschitz Regularity and Truncated Finite-Net Estimates for Sum of Translates |
| `Perturbation` | 2 | General Sum of Translates Perturbation Theorems |
| `TorusContinuity` | 27 | Continuity and Semicontinuity of Torus Sum of Translates Maxima |

### Local Anti-Lipschitz Estimate and Global Injectivity for Sum of Translates

`PaperLib.Analysis.SumOfTranslates.AntiLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/AntiLipschitz.lean) · 2 public theorems · 3 definitions · 998 lines

This module proves the uniform $\ell^1$ anti-Lipschitz lower bound `SumOfTranslates.exists_antiLipschitz_intervalDiffMap` on compact subsets of `SumOfTranslates.intervalAdmissibleSet` and deduces global injectivity `SumOfTranslates.injOn_intervalDiffMap`.

**Main declarations**

- `SumOfTranslates.exists_antiLipschitz_intervalDiffMap`.
- `SumOfTranslates.injOn_intervalDiffMap`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / AntiLipschitz. (2 declarations; de Boor & Pinkus 1978; Kilgore 1978; Kanter 1973)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [Kanter 1973](https://doi.org/10.2307/1996488), *The L p Norm of Sums of Translates of a Function*


### Topological Comparison and Widening/Shortening Perturbation Lemmas

`PaperLib.Analysis.SumOfTranslates.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Comparison.lean) · 11 public theorems · 0 definitions · 489 lines

This module develops the topological supremum comparison lemmas and the pairwise widening and shortening inequalities for periodic sum of translates kernels.

**Main declarations**

- **Topological comparison lemmas**: `SumOfTranslates.iSup_add_lt_iSup_add_of_upperSemicontinuous`, `SumOfTranslates.iSup_add_lt_iSup_add_of_continuousOn`.
- **Widening and shortening perturbation lemmas**: `SumOfTranslates.widening_add_le_of_le`, `SumOfTranslates.widening_add_lt_of_le`, `SumOfTranslates.widening_add_le`, `SumOfTranslates.widening_add_lt`, `SumOfTranslates.shortening_add_ge`, `SumOfTranslates.shortening_add_gt`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Comparison. (11 declarations; Kilgore 1978; de Boor & Pinkus 1978; Ganzburg 2002)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Ganzburg 2002](https://doi.org/10.1006/jath.2002.3729), *The Bernstein Constant and Polynomial Interpolation at the Chebyshev Nodes*


### Continuity and Semicontinuity of Interval Sum of Translates Maxima

`PaperLib.Analysis.SumOfTranslates.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Continuity.lean) · 20 public theorems · 2 definitions · 1,194 lines

This module establishes kernel regularity and the continuity and upper semicontinuity theory for Fenton's sum of translates maxima on the unit interval $[0, 1]$:

1. **Kernel regularity and endpoint limits**: every `IsKernelFun K` is extended continuous and bounded above on $[-1, 1]$ (`IsKernelFun.continuousOn_Icc`, `IsKernelFun.bddAbove_Icc`); every $1$-periodic kernel `IsPeriodicKernel K` is continuous on $\mathbb{R}$, bounded above, and descends continuously to $\mathbb{T}$ (`IsPeriodicKernel.continuous_torusFun`). Conversely, any real function concave on $(-1, 0)$ and $(0, 1)$ with matching limits at $0$ extends to an `IsKernelFun` (`kernelExtend`, `isKernelFun_kernelExtend`).
2. **Interval global maxima (Farkas–Nagy–Révész, JMAA Lemma 3.3)**: for any kernel functions and any external $n$-field function $J$ on $[0, 1]$, `intervalMaxSup K J` is finite and continuous on $[0, 1]^n$ (`intervalMaxSup_ne_bot`, `intervalMaxSup_ne_top`, `continuousOn_intervalMaxSup`).
3. **Interval maxima (Farkas–Nagy–Révész, JMAA Lemma 3.1 & Prop. 3.6(a))**: on `closedIntervalSimplex n`, each `intervalMax K J · k` is upper semicontinuous when $J$ is upper semicontinuous (`upperSemicontinuousOn_intervalMax_of_upperSemicontinuousOn`), and extended continuous when $J$ is extended continuous (`continuousOn_intervalMax_of_continuousOn`) or when all kernels $K_j$ are singular (`continuousOn_intervalMax_of_singular`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsKernelFun.continuousOn_Icc`, `IsKernelFun.bddAbove_Icc`, `IsPeriodicKernel.continuous`, `IsPeriodicKernel.bddAbove`, `IsPeriodicKernel.continuous_torusFun`, `kernelExtend`, `kernelExtend_of_mem_Ioo_neg`, `kernelExtend_of_mem_Ioo_pos`, `isKernelFun_kernelExtend`, `pureSumTranslates_ne_top`, `pureSumTranslates_ne_top_of_periodic`, `torusPureSumTranslates_ne_top`, `continuousOn_pureSumTranslates`, `continuous_pureSumTranslates_of_periodic`, `continuous_torusPureSumTranslates`, `intervalMaxSup_ne_bot`, `intervalMaxSup_ne_top`, `continuousOn_intervalMaxSup`, `upperSemicontinuousOn_intervalMax_of_upperSemicontinuousOn`, `continuousOn_intervalMax_of_continuousOn`, `continuousOn_intervalMax_of_singular`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Continuity. (20 declarations; Kilgore 1978; Kanter 1973; de Boor & Pinkus 1978)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [Kanter 1973](https://doi.org/10.2307/1996488), *The L p Norm of Sums of Translates of a Function*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*


### Sum of Translates Functions: Kernels, External Fields, Simplices, and Maxima

`PaperLib.Analysis.SumOfTranslates.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Defs.lean) · 88 public theorems · 43 definitions · 1,140 lines

Foundational definitions and APIs for Fenton's sum of translates method on the unit interval $[0, 1]$ and the additive unit circle $\mathbb{T} = \mathbb{R} / \mathbb{Z}$ (`UnitAddCircle`), with extended-real values in $\underline{\mathbb{R}} = \mathbb{R} \cup \{-\infty\}$ represented by `EReal` (bounded away from `⊤`).

**Main declarations**

- **Kernel predicates and log-sine kernel**: `SumOfTranslates.IsKernelFun`, `SumOfTranslates.IsSingularKernel`, `SumOfTranslates.IsStrictConcaveKernel`, `SumOfTranslates.IsPeriodicKernel`, `SumOfTranslates.HasPeriodizedMonotonicity`, `SumOfTranslates.logSinKernel`, `SumOfTranslates.isKernelFun_logSinKernel`, `SumOfTranslates.isSingularKernel_logSinKernel`, `SumOfTranslates.isStrictConcaveKernel_logSinKernel`, `SumOfTranslates.isPeriodicKernel_logSinKernel`, `SumOfTranslates.hasPeriodizedMonotonicity_logSinKernel`.
- **External field predicates**: `SumOfTranslates.IsFieldFunOnIcc`, `SumOfTranslates.IsPeriodicFieldFun`.
- **Interval, lifted cyclic, and torus simplices and cutting maps**: `SumOfTranslates.extendedNode`, `SumOfTranslates.intervalSimplex`, `SumOfTranslates.closedIntervalSimplex`, `SumOfTranslates.intervalPiece`, `SumOfTranslates.liftedCyclicSimplex`, `SumOfTranslates.openLiftedCyclicSimplex`, `SumOfTranslates.liftedArc`, `SumOfTranslates.torusCut`, `SumOfTranslates.torusCutInv`, `SumOfTranslates.torusLift0`, `SumOfTranslates.torusClosedArc`, `SumOfTranslates.closedTorusSimplex`, `SumOfTranslates.openTorusSimplex`, `SumOfTranslates.torusDiag`, `SumOfTranslates.torusArc`.
- **Sum of translates functions and minimax/maximin envelopes**: `SumOfTranslates.pureSumTranslates`, `SumOfTranslates.sumTranslates`, `SumOfTranslates.intervalMax`, `SumOfTranslates.intervalMaxSup`, `SumOfTranslates.intervalMaxInf`, `SumOfTranslates.intervalMinimax`, `SumOfTranslates.intervalMaximin`, `SumOfTranslates.torusFun`, `SumOfTranslates.liftedArcMax`, `SumOfTranslates.liftedMaxSup`, `SumOfTranslates.liftedMaxInf`, `SumOfTranslates.torusPureSumTranslates`, `SumOfTranslates.torusSumTranslates`, `SumOfTranslates.torusArcMax`, `SumOfTranslates.torusMaxSup`, `SumOfTranslates.torusMaxInf`, `SumOfTranslates.torusMinimax`, `SumOfTranslates.torusMaximin`, `SumOfTranslates.IsTorusEquioscillating`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Defs. (88 declarations; Kilgore 1978; de Boor & Pinkus 1978; Peter, Potts & Tasche 2011)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Peter, Potts & Tasche 2011](https://doi.org/10.1137/100790094), *Nonlinear Approximation by Sums of Exponentials and Translates*


### Admissible Set, Difference Map, and $(PM_0)$ Propagation for Sum of Translates

`PaperLib.Analysis.SumOfTranslates.DifferenceMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/DifferenceMap.lean) · 22 public theorems · 2 definitions · 637 lines

This module introduces the admissible node domain `SumOfTranslates.intervalAdmissibleSet` and Fenton's difference map `SumOfTranslates.intervalDiffMap` on $[0, 1]$, and establishes:

1. **Domain and map properties**: compactness of `closedIntervalSimplex`, inclusion of `intervalAdmissibleSet` in `intervalSimplex`, openness, nonemptiness, continuity of `intervalDiffMap`, and characterization of zero difference (`intervalDiffMap_eq_zero_iff`).
2. **Concave derivative propagation of $(PM_0)$**: propagation of periodized $0$-monotonicity everywhere to left/right derivatives (`rightDeriv_sub_one_le`, `leftDeriv_sub_one_le`), together with a uniform positive lower bound on $K'_+(u) - K'_-(w)$.
3. **$\ell^1$ M-matrix lower bound**: `SumOfTranslates.mul_sum_abs_le_sum_abs_mulVec` for matrices with nonnegative off-diagonal entries and uniformly negative column sums.

**Main declarations**

- `SumOfTranslates.intervalAdmissibleSet`, `SumOfTranslates.intervalDiffMap`, `SumOfTranslates.isCompact_closedIntervalSimplex`, `SumOfTranslates.intervalAdmissibleSet_subset_intervalSimplex`, `SumOfTranslates.isOpen_intervalAdmissibleSet`, `SumOfTranslates.nonempty_intervalAdmissibleSet`, `SumOfTranslates.intervalDiffMap_eq_zero_iff`, `SumOfTranslates.continuousOn_intervalDiffMap`.
- `SumOfTranslates.HasPeriodizedMonotonicity.rightDeriv_sub_one_le`, `SumOfTranslates.HasPeriodizedMonotonicity.leftDeriv_sub_one_le`, `SumOfTranslates.HasPeriodizedMonotonicity.exists_pos_le_rightDeriv_sub_leftDeriv`, `SumOfTranslates.mul_sum_abs_le_sum_abs_mulVec`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / DifferenceMap. (22 declarations; de Boor & Pinkus 1978; Kilgore 1978)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*


### Torus Minimax and Maximin Equioscillation Theorems for Sum of Translates

`PaperLib.Analysis.SumOfTranslates.Extrema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Extrema.lean) · 8 public theorems · 1 definitions · 1,466 lines

This module establishes the general torus minimax and maximin existence and equioscillation theorems for singular $1$-periodic kernel functions and arbitrary $1$-periodic external $n$-field functions:

1. **Strictly concave kernels**: `SumOfTranslates.exists_torusMinimax_equioscillating_of_strictConcave` and `SumOfTranslates.exists_torusMaximin_equioscillating_of_strictConcave`, proved via the torus continuity theory (`TorusContinuity`) and the lifted perturbation theorem (`exists_perturbation_lifted`).
2. **General singular concave kernels**: `SumOfTranslates.exists_torusMinimax_equioscillating` and `SumOfTranslates.exists_torusMaximin_equioscillating`, proved by monotone strictification $K(t) + \eta \lvert \sin(\pi t) \rvert$ and $K(t) + \eta (\lvert \sin(\pi t) \rvert - 1)$ with compact subsequence extraction on `liftedCyclicSimplex n`.
3. **Finiteness of minimax and maximin values**: `SumOfTranslates.torusMinimax_ne_bot`, `SumOfTranslates.torusMinimax_ne_top`, `SumOfTranslates.torusMaximin_ne_bot`, `SumOfTranslates.torusMaximin_ne_top`.

**Main declarations**

- `SumOfTranslates.torusMinimax_ne_bot`, `SumOfTranslates.torusMinimax_ne_top`, `SumOfTranslates.torusMaximin_ne_bot`, `SumOfTranslates.torusMaximin_ne_top`.
- `SumOfTranslates.exists_torusMinimax_equioscillating_of_strictConcave`, `SumOfTranslates.exists_torusMaximin_equioscillating_of_strictConcave`.
- `SumOfTranslates.exists_torusMinimax_equioscillating`, `SumOfTranslates.exists_torusMaximin_equioscillating`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Extrema. (8 declarations; Kilgore 1978; de Boor & Pinkus 1978; Ganzburg 2002)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Ganzburg 2002](https://doi.org/10.1006/jath.2002.3729), *The Bernstein Constant and Polynomial Interpolation at the Chebyshev Nodes*


### Interval Difference Homeomorphism Theorem and Unique Equioscillation

`PaperLib.Analysis.SumOfTranslates.Homeomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Homeomorphism.lean) · 8 public theorems · 1 definitions · 364 lines

This module completes the Farkas--Nagy--Révész locally bi-Lipschitz homeomorphism theorem (`thm:sot-homeo-main`) for Fenton's sum of translates difference map `SumOfTranslates.intervalDiffMap` on the open admissible node set `SumOfTranslates.intervalAdmissibleSet`:

1. **Openness**: `SumOfTranslates.isOpen_image_intervalDiffMap` via Brouwer's invariance of domain (`PaperLib.Topology.BorsukUlam.InvarianceDomain.isOpen_image_of_continuousOn_injOn`).
2. **Closedness**: `SumOfTranslates.isClosed_image_intervalDiffMap` via properness on the compact simplex `closedIntervalSimplex n`.
3. **Bijectivity and homeomorphism**: `SumOfTranslates.bijOn_intervalDiffMap` and `SumOfTranslates.intervalDiffHomeomorph`.
4. **Local bi-Lipschitzness and unique equioscillation**: `SumOfTranslates.locally_lipschitz_intervalDiffHomeomorph`, `SumOfTranslates.locally_lipschitz_intervalDiffHomeomorph_symm`, and `SumOfTranslates.existsUnique_intervalEquioscillating`.

**Main declarations**

- `SumOfTranslates.isOpen_image_intervalDiffMap`, `SumOfTranslates.isClosed_image_intervalDiffMap`, `SumOfTranslates.bijOn_intervalDiffMap`, `SumOfTranslates.intervalDiffHomeomorph`, `SumOfTranslates.locally_lipschitz_intervalDiffHomeomorph`, `SumOfTranslates.locally_lipschitz_intervalDiffHomeomorph_symm`, `SumOfTranslates.existsUnique_intervalEquioscillating`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Homeomorphism. (8 declarations; de Boor & Pinkus 1978; Kilgore 1978; Peter, Potts & Tasche 2011)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [Peter, Potts & Tasche 2011](https://doi.org/10.1137/100790094), *Nonlinear Approximation by Sums of Exponentials and Translates*


### Local Lipschitz Regularity and Truncated Finite-Net Estimates for Sum of Translates

`PaperLib.Analysis.SumOfTranslates.Lipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Lipschitz.lean) · 22 public theorems · 2 definitions · 927 lines

This module proves local Lipschitz continuity of `SumOfTranslates.intervalDiffMap` on compact subsets of `SumOfTranslates.intervalAdmissibleSet`, together with the truncated field, finite-net, and piecewise-active branch Lipschitz estimates needed for the anti-Lipschitz theorem.

**Main declarations**

- `SumOfTranslates.exists_lipschitzOnWith_intervalDiffMap`.
- `SumOfTranslates.exists_gap_and_bounds_on_compact`, `SumOfTranslates.exists_singular_cutoff`, `SumOfTranslates.exists_kernel_lipschitz_away`, `SumOfTranslates.exists_kernel_lower_bound_away`.
- `SumOfTranslates.truncField`, `SumOfTranslates.intervalMax_truncField_eq`, `SumOfTranslates.intervalMax_truncField_ge_of_gap`, `SumOfTranslates.exists_finite_net_Icc`, `SumOfTranslates.truncBranch`, `SumOfTranslates.lipschitzOnWith_truncBranch`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Lipschitz. (22 declarations; de Boor & Pinkus 1978; Peter, Potts & Tasche 2011; Kanter 1973)

**Sources**: [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Peter, Potts & Tasche 2011](https://doi.org/10.1137/100790094), *Nonlinear Approximation by Sums of Exponentials and Translates*; [Kanter 1973](https://doi.org/10.2307/1996488), *The L p Norm of Sums of Translates of a Function*


### General Sum of Translates Perturbation Theorems

`PaperLib.Analysis.SumOfTranslates.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/Perturbation.lean) · 2 public theorems · 5 definitions · 1,477 lines

This module proves the multi-node perturbation theorems on the lifted cyclic simplex $\overline{\Sigma}_n$ and the torus cyclic simplex $\overline{L} \subseteq \mathbb{T}^n$, preserving arc maxima monotonicity and strictness under strict concavity of the kernel.

**Main declarations**

- `SumOfTranslates.exists_perturbation_lifted`: general perturbation theorem on `liftedCyclicSimplex n`.
- `SumOfTranslates.exists_perturbation_torus`: general perturbation theorem on `closedTorusSimplex n`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / Perturbation. (2 declarations; Kilgore 1978; de Boor & Pinkus 1978; Ganzburg 2002)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Pinkus 1985](https://doi.org/10.1007/978-3-642-69894-1), *n-Widths in Approximation Theory*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*; [de Boor & Pinkus 1978](https://doi.org/10.1016/0021-9045(78)90014-x), *Proof of the conjectures of Bernstein and Erdös concerning the optimal nodes for polynomial interpolation*; [Ganzburg 2002](https://doi.org/10.1006/jath.2002.3729), *The Bernstein Constant and Polynomial Interpolation at the Chebyshev Nodes*


### Continuity and Semicontinuity of Torus Sum of Translates Maxima

`PaperLib.Analysis.SumOfTranslates.TorusContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SumOfTranslates/TorusContinuity.lean) · 27 public theorems · 1 definitions · 1,477 lines

This module develops the topological properties of the lifted cyclic and torus simplices and the continuity and upper semicontinuity theory for Fenton's sum of translates maxima on the additive unit circle $\mathbb{T} = \mathbb{R} / \mathbb{Z}$ (`UnitAddCircle`):

1. **Torus cut and lift regularity**: `torusLift0` is continuous away from $0 \in \mathbb{T}$ and `torusCutInv c` is continuous away from $c \in \mathbb{T}$.
2. **Simplex topology**: nonemptiness, closedness, openness, and compactness of `liftedCyclicSimplex`, `openLiftedCyclicSimplex`, and `closedTorusSimplex`.
3. **Torus global maxima**: for $1$-periodic kernels and a $1$-periodic external $n$-field $J$, `torusMaxSup K J` is finite and continuous on $\mathbb{T}^n$, agrees with the maximum of `torusArcMax` on `closedTorusSimplex n`, and matches `liftedMaxSup`.
4. **Lifted arc maxima regularity**: upper semicontinuity and continuity of `liftedArcMax` and `liftedMaxInf` on all of `liftedCyclicSimplex n`.
5. **Torus arc maxima and maximin regularity**: upper semicontinuity and continuity of `torusArcMax` on `closedTorusSimplex n \ torusDiag n` and `closedTorusSimplex 1`, continuity of `torusMaxInf` on all of `closedTorusSimplex n` (including at `torusDiag n` for $n \ge 2$), and interiority of finite-arc-maxima tuples.

**Main declarations**

- `SumOfTranslates.continuousAt_torusLift0`, `SumOfTranslates.continuousOn_torusLift0`, `SumOfTranslates.continuousAt_torusCutInv`, `SumOfTranslates.continuousOn_torusCutInv`.
- `SumOfTranslates.nonempty_liftedCyclicSimplex`, `SumOfTranslates.nonempty_closedTorusSimplex`, `SumOfTranslates.isClosed_liftedCyclicSimplex`, `SumOfTranslates.isCompact_liftedCyclicSimplex_slice`, `SumOfTranslates.isCompact_closedTorusSimplex`, `SumOfTranslates.isOpen_openLiftedCyclicSimplex`.
- `SumOfTranslates.torusMaxSup_ne_bot`, `SumOfTranslates.torusMaxSup_ne_top`, `SumOfTranslates.continuous_torusMaxSup`, `SumOfTranslates.torusMaxSup_eq_iSup_torusArcMax`, `SumOfTranslates.liftedMaxSup_eq_torusMaxSup`.
- `SumOfTranslates.upperSemicontinuousOn_liftedArcMax_of_upperSemicontinuousOn`, `SumOfTranslates.continuousOn_liftedArcMax_of_continuous`, `SumOfTranslates.continuousOn_liftedArcMax_of_singular`, `SumOfTranslates.continuousOn_liftedMaxInf_of_singular`.
- `SumOfTranslates.upperSemicontinuousOn_torusArcMax_of_upperSemicontinuousOn`, `SumOfTranslates.continuousOn_torusArcMax_of_continuous`, `SumOfTranslates.continuousOn_torusArcMax_of_singular`, `SumOfTranslates.upperSemicontinuousOn_torusArcMax_of_one`, `SumOfTranslates.continuousOn_torusArcMax_of_one_of_continuous`, `SumOfTranslates.continuousOn_torusArcMax_of_one_of_singular`, `SumOfTranslates.continuousOn_torusMaxInf_of_singular`, `SumOfTranslates.mem_openTorusSimplex_of_forall_torusArcMax_ne_bot`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SumOfTranslates / TorusContinuity. (27 declarations; Peter, Potts & Tasche 2011; Kanter 1973; Kilgore 1978)

**Sources**: [Korneichuk 1991](https://doi.org/10.1017/cbo9781107325791), *Exact Constants in Approximation Theory*; [Kammler 2008](https://doi.org/10.1017/cbo9780511619700), *A First Course in Fourier Analysis*; [Peter, Potts & Tasche 2011](https://doi.org/10.1137/100790094), *Nonlinear Approximation by Sums of Exponentials and Translates*; [Kanter 1973](https://doi.org/10.2307/1996488), *The L p Norm of Sums of Translates of a Function*; [Kilgore 1978](https://doi.org/10.1016/0021-9045(78)90013-8), *A characterization of the Lagrange interpolating projection with minimal Tchebycheff norm*


