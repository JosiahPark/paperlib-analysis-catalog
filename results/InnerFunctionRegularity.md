# Inner Function Regularity

Area `PaperLib.Analysis.InnerFunctionRegularity` of DeepMind's PaperLib: 16 modules, 338 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 112 | Inner Function Regularity: Unit-Disc Function Spaces, Blaschke Products, and Carleson Contours |
| `CarlesonStripDecomp` | 24 | Carleson Strip Decomposition and Telescoping Boundary-Integral Estimate |
| `DyadicBoxGrid` | 61 | Dyadic Polar Carleson Grid, Tree Nesting, and Hyperbolic Finite Overlap |
| `DyadicWindowPacking` | 3 | Dyadic Carleson Packing Over Angular Intervals and Windows |
| `FineContourSeparation` | 1 | Pseudohyperbolic Separation of Fine Polar Contour Midpoints |
| `FinePolarColoring` | 19 | Fine Polar Stopping-Time Coloring, Modulus Band, and Endpoint Spacing |
| `FinePolarFrontier` | 9 | Fine Polar Contour Open Region and Frontier Coverage |
| `FinePolarGrid` | 34 | Fine Polar Carleson Grid, Cells, Edges, and Open-Arc Disjointness |
| `GarnettCarlesonContour` | 2 | Carleson Window Estimate and Garnett–Cohn Contour Existence |
| `GarnettDichotomy` | 2 | Garnett Stopping Dichotomy on Polar Carleson Squares |
| `GarnettPacking` | 17 | Garnett Stopping-Time Coloring and Dyadic Carleson Packing |
| `PolarGreenEnergy` | 2 | Global and Carleson-Square Littlewood–Paley $L^2$ Energy Bounds |
| `PolarGreenIdentity` | 8 | Polar Derivatives and Polar-Rectangle Green's Second Identity |
| `PolarOscillation` | 3 | Area Mean-Value Inequality and Whitney Polar-Box Oscillation Energy Bounds |
| `PolarRegions` | 22 | Polar Carleson Regions, Hyperbolic Neighborhoods, and Schwarz–Pick Derivative Bound |
| `Sharpness` | 19 | Inner Function Regularity: Non-Degenerate Witnesses and Hypothesis Sharpness |

### Inner Function Regularity: Unit-Disc Function Spaces, Blaschke Products, and Carleson Contours

`PaperLib.Analysis.InnerFunctionRegularity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/Basic.lean) · 112 public theorems · 30 definitions · 1,010 lines

Flags: 4 formalization caveats

Standard Lean axioms complex-analytic carriers, algebraic and measure-theoretic APIs, and foundational base cases on the open unit disc `Metric.ball (0 : ℂ) 1` supporting Garnett–Cohn Carleson level-set contours, Verbitsky–Ahern–Jevtić–Girela–González–Jevtić analytic Besov rescaling, and Ahern–Clark / Gröhn–Nicolau Stolz-angle derivative Hardy characterizations.

**Main declarations**

- **Circular means, Hardy spaces, and inner functions**: `Complex.diskCircleMeanRpow`, `Complex.diskIntegralMeanLp`, `Complex.MemDiskHardySpace`, `Complex.IsDiskInnerFunction`, `Complex.isDiskInnerFunction_const`, `Complex.isDiskInnerFunction_id`, `Complex.atomicDiskSingularInner`.
- **Möbius maps, pseudohyperbolic metric, and Blaschke products**: `Complex.diskMobiusSub`, `Complex.diskPseudoDist`, `Complex.diskBlaschkeFactor`, `Complex.SatisfiesDiskBlaschkeCondition`, `Complex.IsDiskBlaschkeProductWithZeros`.
- **Taylor coefficients, fractional derivatives, and analytic Besov spaces**: `Complex.diskTaylorCoeff`, `Complex.diskFractionalDeriv`, `Complex.analyticBesovNormRpow`, `Complex.MemAnalyticBesovSpace`, `Complex.memAnalyticBesovSpace_const_rescale`, `Complex.memAnalyticBesovSpace_id_rescale`.
- **Carleson subarcs, Carleson sequences, and Garnett–Cohn contours**: `Complex.DiskCarlesonSubarc`, `Complex.diskCarlesonWindow`, `Complex.IsDiskSeparatedSequence`, `Complex.IsDiskCarlesonSequence`, `Complex.IsGarnettCarlesonContour`, `Complex.isGarnettCarlesonContour_const`.
- **Stolz regions and Stolz-angle zero-sum integrals**: `Complex.diskStolzRegion`, `Complex.stolzAngleZeroSum`, `Complex.stolzAngleZeroSumIntegral`, `Complex.isDiskBlaschkeProductWithZeros_const_and_stolz_zero`, `Complex.isDiskBlaschkeProductWithZeros_id_and_stolz_lt_top`, `Complex.diskStolzRegion_eq_empty_of_lt_one`, `Complex.stolzAngleZeroSumIntegral_eq_zero_of_lt_one`.

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mashreghi 2009](https://doi.org/10.1017/cbo9780511814525), *Representation Theorems in Hardy Spaces*; [Garcia, Mashreghi & Ross 2018](https://doi.org/10.1007/978-3-319-78247-8), *Finite Blaschke Products and Their Connections*; [Mashreghi 2013](https://doi.org/10.1007/978-1-4614-5611-7), *Derivatives of Inner Functions*; [Ahern & Clark 1974](https://doi.org/10.1307/mmj/1029001255), *On inner functions with Hp-derivative*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Arcozzi, Rochberg & Sawyer 2002](https://doi.org/10.4171/rmi/326), *Carleson measures for analytic Besov spaces*; [Protas 1974](https://doi.org/10.1307/mmj/1029001157), *Blaschke products with derivative in Hp and Bp*


### Carleson Strip Decomposition and Telescoping Boundary-Integral Estimate

`PaperLib.Analysis.InnerFunctionRegularity.CarlesonStripDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/CarlesonStripDecomp.lean) · 24 public theorems · 12 definitions · 931 lines

Decomposes a Carleson square `Complex.garnettCarlesonSquare θ₀ h` minus a finite angularly disjoint family of sub-squares into horizontal and vertical polar boundary segments (`GarnettSeg`), and proves the telescoping Green boundary-integral bound `Complex.green_boundary_bound_garnettCarlesonDiff`.

**Main declarations**

- `Complex.disjoint_Ioo_of_disjoint_garnettCarlesonSquare`
- `Complex.GarnettSeg`
- `Complex.garnettAdjPairs`
- `Complex.garnettCarlesonSegs`
- `Complex.exists_garnettCarlesonStrips`
- `Complex.green_strips_log_bound_garnett`
- `Complex.green_strips_up_bound_garnett`
- `Complex.green_boundary_bound_garnettCarlesonDiff`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Dyadic Polar Carleson Grid, Tree Nesting, and Hyperbolic Finite Overlap

`PaperLib.Analysis.InnerFunctionRegularity.DyadicBoxGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/DyadicBoxGrid.lean) · 61 public theorems · 16 definitions · 1,156 lines

Formalizes the dyadic partition of the outer unit-disc annulus $\{z \in \mathbb{D} : 1 - \pi/16 \le \|z\| < 1\}$ into `GarnettDyadicBox` cells ($32 \cdot 2^d$ sectors at depth $d$), tree nesting and disjointness lemmas, an upper bound on the Littlewood–Paley energy on $\mathcal{N}_{1/4}(Q(\theta_0, h))$, a $56$-fold bounded-overlap theorem for the $1/4$-hyperbolic neighborhoods of top halves, and dyadic boundary-point separation inside small intervals.

**Main declarations**

- `Complex.GarnettDyadicBox`
- `Complex.diskHyperbolicNbhd_garnettCarlesonSquare_energy_le`
- `Complex.garnettDyadicBox_topHalf_boundedOverlap`
- `Complex.dyadicGridPoint_unique_in_interval`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Arcozzi, Rochberg & Sawyer 2002](https://doi.org/10.4171/rmi/326), *Carleson measures for analytic Besov spaces*


### Dyadic Carleson Packing Over Angular Intervals and Windows

`PaperLib.Analysis.InnerFunctionRegularity.DyadicWindowPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/DyadicWindowPacking.lean) · 3 public theorems · 2 definitions · 293 lines

Lifts the local dyadic Carleson packing bound `Complex.garnettPacking_width_sum_le` to global sums over all oscillation-heavy and transition boxes (`Complex.garnettPacking_global_width_sum_le`), localized sums meeting a short angular interval (`Complex.garnettPacking_interval_width_sum_le`), and a three-shift angular-period reduction for points inside a Carleson window (`Complex.mem_diskCarlesonWindow_angle_cases`) under standard Lean axioms.

**Main declarations**

- `Complex.garnettPacking_global_width_sum_le`
- `Complex.garnettPacking_interval_width_sum_le`
- `Complex.mem_diskCarlesonWindow_angle_cases`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Pseudohyperbolic Separation of Fine Polar Contour Midpoints

`PaperLib.Analysis.InnerFunctionRegularity.FineContourSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/FineContourSeparation.lean) · 1 public theorems · 3 definitions · 624 lines

Proves that for any radial and angular grid resolutions `M_rad N_rad N_sub : ℕ` and core radius `r_core ∈ (0, annulusRadLo)`, the family of subarc midpoints `(e.toSubarc r_core).midpoint` across all edges `e : GarnettFineEdge M_rad N_rad N_sub` is uniformly pseudohyperbolically separated in the open unit disc `Metric.ball (0 : ℂ) 1`.

**Main declarations**

- `PaperLib.Analysis.InnerFunctionRegularity.garnettFineEdge_midpoint_separated`

**Literature-linked results**

- *theorem, close match* — Proves pseudohyperbolic separation of fine polar contour subarc midpoints. (1 declaration; Cohn 1982; Cohn 1983)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1983](https://doi.org/10.1307/mmj/1029002853), *On the Hp classes of derivatives of functions orthogonal to invariant subspaces*


### Fine Polar Stopping-Time Coloring, Modulus Band, and Endpoint Spacing

`PaperLib.Analysis.InnerFunctionRegularity.FinePolarColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/FinePolarColoring.lean) · 19 public theorems · 5 definitions · 1,000 lines

Defines the fine-grid stopping-time coloring `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor` combining `Complex.garnettDyadicIn` on non-oscillatory dyadic top halves with Schwarz–Pick midpoint thresholding on the core, inner annulus, and oscillation-heavy dyadic boxes, proves the strict sublevel/superlevel/frontier modulus band on `PaperLib.Analysis.InnerFunctionRegularity.fineContourOpen`, and establishes uniform pseudohyperbolic endpoint spacing across all fine polar edges under standard Lean axioms.

**Main declarations**

- **Fine-grid resolution schedule**: `PaperLib.Analysis.InnerFunctionRegularity.fineNSub`, `PaperLib.Analysis.InnerFunctionRegularity.fineInnerNRad`, `PaperLib.Analysis.InnerFunctionRegularity.fineCoreRadius`
- **Polar chord identity**: `PaperLib.Analysis.InnerFunctionRegularity.norm_pcirc_sub_pcirc_same_rad`
- **Fine-cell oscillation bound**: `PaperLib.Analysis.InnerFunctionRegularity.garnettFineCell_norm_sub_center_le`
- **Stopping-time cell coloring**: `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_core`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_inner`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_outer_osc`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_outer_not_osc`
- **Modulus band**: `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_true_norm_lt`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineColor_false_norm_gt`, `PaperLib.Analysis.InnerFunctionRegularity.garnettFineContour_modulus_band`
- **Endpoint spacing**: `PaperLib.Analysis.InnerFunctionRegularity.garnettFineEdge_endpoint_pseudoDist_bounds`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Fine Polar Contour Open Region and Frontier Coverage

`PaperLib.Analysis.InnerFunctionRegularity.FinePolarFrontier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/FinePolarFrontier.lean) · 9 public theorems · 3 definitions · 1,126 lines

Defines the sublevel cell union `fineContourSet` and its interior `fineContourOpen` for any boolean cell coloring on `GarnettFineCell`, proves openness, unit-disc containment, and cell witnesses for points in `fineContourOpen` and its complement inside `Metric.ball (0 : ℂ) 1`, and proves that `frontier (fineContourOpen r_core color) ∩ Metric.ball 0 1` is covered by the closed arcs of boundary edges of `GarnettFineEdge` under standard Lean axioms.

**Main declarations**

- **Contour region**: `PaperLib.Analysis.InnerFunctionRegularity.fineContourSet`, `PaperLib.Analysis.InnerFunctionRegularity.fineContourSet_def`, `PaperLib.Analysis.InnerFunctionRegularity.mem_fineContourSet_iff`, `PaperLib.Analysis.InnerFunctionRegularity.fineContourOpen`, `PaperLib.Analysis.InnerFunctionRegularity.fineContourOpen_def`, `PaperLib.Analysis.InnerFunctionRegularity.isOpen_fineContourOpen`, `PaperLib.Analysis.InnerFunctionRegularity.fineContourOpen_subset_ball`
- **Cell witnesses and frontier coverage**: `PaperLib.Analysis.InnerFunctionRegularity.mem_fineContourOpen_exists_cell`, `PaperLib.Analysis.InnerFunctionRegularity.notMem_fineContourOpen_exists_cell`, `PaperLib.Analysis.InnerFunctionRegularity.mem_frontier_fineContourOpen_exists_cells`, `PaperLib.Analysis.InnerFunctionRegularity.fineContour_frontier_subset`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Fine Polar Carleson Grid, Cells, Edges, and Open-Arc Disjointness

`PaperLib.Analysis.InnerFunctionRegularity.FinePolarGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/FinePolarGrid.lean) · 34 public theorems · 22 definitions · 1,400 lines

Flags: 4 formalization caveats

Defines the outer annulus inner radius `annulusRadLo` and grid step sizes (`fineInnerRadStep`, `fineInnerAngStep`, `fineOuterRadStep`, `fineOuterAngStep`), the adaptive polar cell decomposition `GarnettFineCell`, the edge decomposition `GarnettFineEdge` into `DiskCarlesonSubarc` segments, and the proof that open edge arcs are pairwise disjoint inside `Metric.ball (0 : ℂ) 1`.

**Main declarations**

- **Grid parameters**: `PaperLib.Analysis.InnerFunctionRegularity.annulusRadLo`, `PaperLib.Analysis.InnerFunctionRegularity.fineInnerRadStep`, `PaperLib.Analysis.InnerFunctionRegularity.fineInnerAngStep`, `PaperLib.Analysis.InnerFunctionRegularity.fineOuterRadStep`, `PaperLib.Analysis.InnerFunctionRegularity.fineOuterAngStep`
- **Fine polar cells**: `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineCell`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineCell.cellSet`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineCell.cellCenter`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineCell.exists_cell_mem_of_mem_ball`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineCell.cellSet_locallyFinite_ball`
- **Fine polar edges**: `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineEdge`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineEdge.leftCell`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineEdge.rightCell`, `PaperLib.Analysis.InnerFunctionRegularity.GarnettFineEdge.toSubarc`, `PaperLib.Analysis.InnerFunctionRegularity.fineEdge_inUnitDisc`, `PaperLib.Analysis.InnerFunctionRegularity.fineEdge_openArc_pairwise_disjoint`, `PaperLib.Analysis.InnerFunctionRegularity.fineEdge_arc_subset_leftCell`, `PaperLib.Analysis.InnerFunctionRegularity.fineEdge_arc_subset_rightCell`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1983](https://doi.org/10.1307/mmj/1029002853), *On the Hp classes of derivatives of functions orthogonal to invariant subspaces*


### Carleson Window Estimate and Garnett–Cohn Contour Existence

`PaperLib.Analysis.InnerFunctionRegularity.GarnettCarlesonContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/GarnettCarlesonContour.lean) · 2 public theorems · 9 definitions · 1,412 lines

Proves that the boundary edges of the adaptive fine polar contour form a Carleson sequence in `Metric.ball (0 : ℂ) 1` (`Complex.garnettFineContour_carlesonSequence`) and establishes the full Garnett–Cohn Carleson contour theorem (`Complex.garnett_exists_carlesonContour_of_bounded`) for any bounded holomorphic function on the unit disc under standard Lean axioms.

**Main declarations**

- `Complex.garnettFineContour_carlesonSequence`
- `Complex.garnett_exists_carlesonContour_of_bounded`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Garnett Stopping Dichotomy on Polar Carleson Squares

`PaperLib.Analysis.InnerFunctionRegularity.GarnettDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/GarnettDichotomy.lean) · 2 public theorems · 2 definitions · 1,289 lines

Proves both directions of Garnett's quantitative $L^2$ Littlewood–Paley stopping dichotomy `Complex.garnett_stopping_dichotomy` (high-to-low) and `Complex.garnett_stopping_dichotomy_up` (low-to-high) under standard Lean axioms: if a bounded holomorphic function jumps from $\ge \varepsilon / 2$ to $\le \varepsilon / 4$ (or vice versa) between the top half of $Q(\theta_0, h)$ and the top halves of angularly disjoint sub-squares covering at least $(1 - \varepsilon^2 / 16) h$ of the base arc, then the $L^2$ Littlewood–Paley energy of $f$ on the $1/4$-pseudohyperbolic neighborhood of $Q(\theta_0, h) \setminus \bigcup_j Q(\theta_j, h_j)$ is bounded below by $c\,\varepsilon^4 h$.

**Main declarations**

- `Complex.garnett_stopping_dichotomy`
- `Complex.garnett_stopping_dichotomy_up`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Arcozzi, Rochberg & Sawyer 2002](https://doi.org/10.4171/rmi/326), *Carleson measures for analytic Besov spaces*


### Garnett Stopping-Time Coloring and Dyadic Carleson Packing

`PaperLib.Analysis.InnerFunctionRegularity.GarnettPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/GarnettPacking.lean) · 17 public theorems · 5 definitions · 1,124 lines

Formalizes the oscillation and stopping-time coloring predicates on `Complex.GarnettDyadicBox`, the modulus transition bounds on top halves, the oscillation-heavy Carleson packing theorem `Complex.garnettOsc_width_sum_le`, and the full Carleson packing theorem `Complex.garnettPacking_width_sum_le` under standard Lean axioms.

**Main declarations**

- `Complex.garnettDyadicOsc`, `Complex.garnettDyadicInAt`, `Complex.garnettDyadicIn`, `Complex.isGarnettTransBox`
- `Complex.garnettDyadicIn_true_norm_lt`, `Complex.garnettDyadicIn_false_norm_gt`, `Complex.garnettDyadicIn_flip_true_norm_le`, `Complex.garnettDyadicIn_flip_false_norm_ge`
- `Complex.garnettOsc_width_sum_le`
- `Complex.garnettPacking_width_sum_le`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Cohn 1982](https://doi.org/10.2140/pjm.1982.103.347), *Carleson measures for functions orthogonal to invariant subspaces*; [Cohn 1986](https://doi.org/10.2307/2374661), *Radial Limits and Star Invariant Subspaces of Bounded Mean Oscillation*


### Global and Carleson-Square Littlewood–Paley $L^2$ Energy Bounds

`PaperLib.Analysis.InnerFunctionRegularity.PolarGreenEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/PolarGreenEnergy.lean) · 2 public theorems · 1 definitions · 505 lines

Unconditional $L^2$ Littlewood–Paley energy estimates on the open unit disc `Metric.ball (0 : ℂ) 1` and on polar Carleson squares `Complex.garnettCarlesonSquare θ₀ h` for holomorphic maps bounded by $1$ in modulus, proved under standard Lean axioms.

**Main declarations**

- `Complex.littlewoodPaleyEnergy_unitDisc_le`
- `Complex.littlewoodPaleyEnergy_garnettCarlesonSquare_le`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Partington 1989](https://doi.org/10.1017/cbo9780511623769), *An Introduction to Hankel Operators*; [Ahern & Clark 1974](https://doi.org/10.1307/mmj/1029001255), *On inner functions with Hp-derivative*; [Ahern & Clark 1976](https://doi.org/10.1307/mmj/1029001659), *On inner functions with Bp derivative*


### Polar Derivatives and Polar-Rectangle Green's Second Identity

`PaperLib.Analysis.InnerFunctionRegularity.PolarGreenIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/PolarGreenIdentity.lean) · 8 public theorems · 1 definitions · 385 lines

Radial and angular derivative bounds for $\|f(r e^{i\theta})\|^2$ and the exact polar-rectangle Green's second identity for $\|f\|^2$ against $\log(c / r)$ on $\mathbb{D}$, proved under standard Lean axioms.

**Main declarations**

- **Polar derivatives**: `Complex.deriv_norm_sq_radial_eq`, `Complex.deriv_norm_sq_angular_eq`, `Complex.abs_deriv_norm_sq_radial_le`, `Complex.abs_deriv_norm_sq_angular_le`, `Complex.intervalIntegrable_deriv_radial`, `Complex.intervalIntegrable_deriv_angular`
- **Polar Green's identity**: `Complex.green_second_identity_garnettPolarBox_log_div`, `Complex.green_second_identity_garnettPolarBox`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett & Marshall 2005](https://doi.org/10.1017/cbo9780511546617), *Harmonic Measure*; [Ahern & Clark 1974](https://doi.org/10.1307/mmj/1029001255), *On inner functions with Hp-derivative*; [Linden 1976](https://doi.org/10.1307/mmj/1029001620), *Hp-derivatives of Blaschke products*


### Area Mean-Value Inequality and Whitney Polar-Box Oscillation Energy Bounds

`PaperLib.Analysis.InnerFunctionRegularity.PolarOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/PolarOscillation.lean) · 3 public theorems · 1 definitions · 407 lines

Unconditional $L^2$ area mean-value inequality for $f'$ and Whitney polar-box oscillation energy lower bounds over $1/4$-pseudohyperbolic neighborhoods on `Metric.ball (0 : ℂ) 1` under standard Lean axioms.

**Main declarations**

- `Complex.norm_deriv_sq_le_setLIntegral_ball`
- `Complex.oscillationEnergy_garnettPolarBox_ge`
- `Complex.oscillationEnergy_garnettPolarBox_ge_of_aspectRatio`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mashreghi 2013](https://doi.org/10.1007/978-1-4614-5611-7), *Derivatives of Inner Functions*; [Ahern & Clark 1971](https://doi.org/10.7146/math.scand.a-11015), *Radial nth Derivatives of Blaschke Products.*; [Cargo 1962](https://doi.org/10.4153/cjm-1962-026-2), *Angular and Tangential Limits of Blaschke Products and their Successive Derivatives*


### Polar Carleson Regions, Hyperbolic Neighborhoods, and Schwarz–Pick Derivative Bound

`PaperLib.Analysis.InnerFunctionRegularity.PolarRegions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/PolarRegions.lean) · 22 public theorems · 5 definitions · 278 lines

Geometric regions on the open unit disc `Metric.ball (0 : ℂ) 1` used in the Garnett–Cohn Carleson contour construction together with the disc Schwarz–Pick derivative bound under standard Lean axioms.

**Main declarations**

- **Polar Carleson squares & top halves**: `Complex.garnettCarlesonSquare`, `Complex.garnettCarlesonTopHalf`, `Complex.measurableSet_garnettCarlesonSquare`
- **Polar boxes & pseudohyperbolic neighborhoods**: `Complex.garnettPolarBox`, `Complex.isCompact_garnettPolarBox`, `Complex.diskHyperbolicNbhd`, `Complex.isOpen_diskHyperbolicNbhd`, `Complex.measurableSet_diskHyperbolicNbhd`, `Complex.ball_subset_diskHyperbolicNbhd_of_mem_closure`
- **Schwarz–Pick bound**: `Complex.norm_deriv_le_two_mul_one_sub_norm_div_of_ball`

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Mashreghi 2009](https://doi.org/10.1017/cbo9780511814525), *Representation Theorems in Hardy Spaces*; [Protas 1974](https://doi.org/10.1307/mmj/1029001157), *Blaschke products with derivative in Hp and Bp*; [Kim 1984](https://doi.org/10.2140/pjm.1984.114.175), *Derivatives of Blaschke products*


### Inner Function Regularity: Non-Degenerate Witnesses and Hypothesis Sharpness

`PaperLib.Analysis.InnerFunctionRegularity.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InnerFunctionRegularity/Sharpness.lean) · 19 public theorems · 6 definitions · 1,009 lines

Witnesses (under standard Lean axioms) and hypothesis-sharpness counterexamples for all three complex-analytic pillars in `PaperLib.Analysis.InnerFunctionRegularity.Megatheorems`:

**Main declarations**

- `Complex.exists_isGarnettCarlesonContour_id`, `Complex.not_exists_isGarnettCarlesonContour_indicator_zero`
- `Complex.lacunaryDiskSchur`, `Complex.memAnalyticBesovSpace_lacunaryDiskSchur_three_fourths`, `Complex.not_memAnalyticBesovSpace_lacunaryDiskSchur_three_halves`, `Complex.exists_schur_holomorphic_not_memAnalyticBesovSpace_rescale_iff`
- `Complex.stolzAngleZeroSumIntegral_eq_zero_of_le_one_of_ne_zero`
- `Complex.isDiskInnerFunction_atomicDiskSingularInner`, `Complex.not_exists_isDiskBlaschkeProductWithZeros_atomicDiskSingularInner`, `Complex.memDiskHardySpace_deriv_atomicDiskSingularInner`, `Complex.atomicDiskSingularInner_sharpness`

**Sources**: [Garcia, Mashreghi & Ross 2018](https://doi.org/10.1007/978-3-319-78247-8), *Finite Blaschke Products and Their Connections*; [Mashreghi 2013](https://doi.org/10.1007/978-1-4614-5611-7), *Derivatives of Inner Functions*; [Ahern & Clark 1974](https://doi.org/10.1307/mmj/1029001255), *On inner functions with Hp-derivative*; [Protas 1974](https://doi.org/10.1307/mmj/1029001157), *Blaschke products with derivative in Hp and Bp*; [Cargo 1962](https://doi.org/10.4153/cjm-1962-026-2), *Angular and Tangential Limits of Blaschke Products and their Successive Derivatives*


