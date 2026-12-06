# Dyadic Square Function

Area `PaperLib.Analysis.DyadicSquareFunction` of DeepMind's PaperLib: 11 modules, 405 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 142 | Dyadic Cubes, Martingale Differences, and the Dyadic Square Function |
| `BilinearShell` | 1 | Single-Shell Bilinear Two-Weight Estimate for Dyadic Sparse Forms ($2 < p < \infty$) |
| `Carleson` | 11 | Universal Dyadic Maximal Inequality and Dyadic Carleson Embedding |
| `LaceyLi` | 20 | The Lacey–Li Quantitative Two-Weight Estimate for the Dyadic Square Function |
| `Lp` | 10 | One-Dimensional Dyadic Square-Function $L^p$ Inequality ($1 < p < \infty$) |
| `Martingale` | 99 | Dyadic Filtrations, Martingales, Uncentered Square Functions, and Bit-Block Independence |
| `Orthogonality` | 12 | Orthogonality, Bessel Bounds, and Endpoint Sharpness for Dyadic Square Functions |
| `SparseDomination` | 2 | Pointwise Sparse Domination of the Dyadic Square Function on a Cube |
| `SparseOperator` | 9 | Finite Dyadic Sparse Square Operators, Principal Stopping Trees, and the $1 < p \le 2$ Bound |
| `SparseTwoWeight` | 2 | Quantitative Two-Weight Sparse Square Function Bounds ($2 < p < \infty$ and Full Range) |
| `TwoWeight` | 97 | Two-Weight Muckenhoupt Characteristics and Fujii–Wilson $A_\infty$ Bounds |

### Dyadic Cubes, Martingale Differences, and the Dyadic Square Function

`PaperLib.Analysis.DyadicSquareFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/Basic.lean) · 142 public theorems · 25 definitions · 1,112 lines

Flags: 4 formalization caveats

Foundational theory of half-open cubes and intervals, dyadic cubes and 1D dyadic intervals, origin dyadic intervals $[0, 2^{-k})$ and dyadic shells $[2^{-k}, 2^{-(k - 1)})$, dyadic children, local cube/interval integrability, dyadic martingale differences $\Delta_Q f$, and the dyadic square function $S f$ on `Fin d → ℝ` and `ℝ`, with the `Fin 1 → ℝ` $\leftrightarrow$ `ℝ` bridge.

**Main declarations**

- `MeasureTheory.halfOpenCube`, `MeasureTheory.IsHalfOpenCube`, `MeasureTheory.IsHalfOpenInterval`.
- `MeasureTheory.IsDyadicCube`, `MeasureTheory.IsDyadicInterval1D`, `MeasureTheory.dyadicSubcubes`, `MeasureTheory.dyadicSubintervals1D`, `MeasureTheory.unitIntervalIco`, `MeasureTheory.originDyadicIco`, `MeasureTheory.dyadicShellIco`.
- `MeasureTheory.dyadicChildCube`, `MeasureTheory.dyadicChildren`, `MeasureTheory.leftHalfIco`, `MeasureTheory.rightHalfIco`, `MeasureTheory.leftHalfSet`, `MeasureTheory.rightHalfSet`.
- `MeasureTheory.IsLocallyCubeIntegrable`, `MeasureTheory.IsLocallyIntervalIntegrable`.
- `MeasureTheory.dyadicDiff`, `MeasureTheory.intervalDiff`, `MeasureTheory.dyadicDiff1D`, `MeasureTheory.eDyadicSquareFunction`, `MeasureTheory.dyadicSquareFunction`, `MeasureTheory.eDyadicSquareFunction1D`, `MeasureTheory.dyadicSquareFunction1D`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for dyadic cubes, martingale differences, and the dyadic square function. (142 declarations; Wilson 1987; Hytönen & Kairema 2012; Edwards & Gaudry 1977)

**Sources**: [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*; [Hytönen & Kairema 2012](https://doi.org/10.4064/cm126-1-1), *Systems of dyadic cubes in a doubling metric space*; [Edwards & Gaudry 1977](https://doi.org/10.1007/978-3-642-66366-6), *Littlewood-Paley and Multiplier Theory*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Single-Shell Bilinear Two-Weight Estimate for Dyadic Sparse Forms ($2 < p < \infty$)

`PaperLib.Analysis.DyadicSquareFunction.BilinearShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/BilinearShell.lean) · 1 public theorems · 9 definitions · 1,424 lines

This module proves the quantitative bilinear estimate (`MeasureTheory.sum_bilinearSparseShell_le`) on a single dyadic joint-$A_p$ shell $U \subseteq \mathcal{S}$ inside a finite $\frac{1}{2}$-Lebesgue-sparse family $\mathcal{S}$ of dyadic subcubes of $Q_{\mathrm{top}} = Q(K, M) \subseteq Q_0$ (`Fin d → ℝ`, $d \ne 0$, $2 < p < \infty$) under standard Lean axioms.

**Main declarations**

- `MeasureTheory.sum_bilinearSparseShell_le`: four-regime bilinear estimate on a single joint-$A_p$ shell of a $\frac{1}{2}$-Lebesgue-sparse dyadic family for $2 < p < \infty$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for single-shell bilinear two-weight estimates for dyadic sparse forms. (1 declaration; Hart 2012; Lacey 1996; Culiuc, Di Plinio & Ou 2018)

**Sources**: [Hart 2012](https://doi.org/10.1007/s00041-012-9238-1), *Bilinear Square Functions and Vector-Valued Calderón-Zygmund Operators*; [Lacey 1996](https://doi.org/10.5565/publmat_40296_10), *On bilinear Littlewood-Paley square functions*; [Culiuc, Di Plinio & Ou 2018](https://doi.org/10.4310/mrl.2018.v25.n1.a2), *Uniform sparse domination of singular integrals via dyadic shifts*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Universal Dyadic Maximal Inequality and Dyadic Carleson Embedding

`PaperLib.Analysis.DyadicSquareFunction.Carleson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/Carleson.lean) · 11 public theorems · 2 definitions · 577 lines

This module establishes the universal dyadic maximal inequality and finite-tree dyadic Carleson embedding theorem on $\mathbb{R}^d$ (`Fin d → ℝ`) under standard Lean axioms:

1. **Truncated and full dyadic maximal operators** (`PaperLib.MeasureTheory.eDyadicMaximalTrunc`, `PaperLib.MeasureTheory.eDyadicMaximal`) with respect to an arbitrary measure $\mu$ on `Fin d → ℝ`, with weak-type $(1, 1)$ constant $1$ (`PaperLib.MeasureTheory.mul_measure_lt_eDyadicMaximalTrunc_le`) and universal Doob $L^p(\mu)$ inequality (`PaperLib.MeasureTheory.lintegral_rpow_eDyadicMaximal_le`) for all $1 < p < \infty$.
2. **Finite-tree dyadic Carleson embedding** (`PaperLib.MeasureTheory.sum_dyadicCarleson_rpow_le`) proved via the layer-cake formula on a finite discrete measure space, together with the Fujii–Wilson $A_\infty$ Carleson packing bound (`PaperLib.MeasureTheory.sum_eWeightMeasure_le_mul_eRealFujiiWilsonChar`) for Lebesgue-sparse families of dyadic subcubes.

**Main declarations**

- `PaperLib.MeasureTheory.eDyadicMaximalTrunc`, `PaperLib.MeasureTheory.eDyadicMaximal`, `PaperLib.MeasureTheory.eDyadicMaximalTrunc_def`, `PaperLib.MeasureTheory.eDyadicMaximal_def`, `PaperLib.MeasureTheory.eDyadicMaximal_zero`.
- `PaperLib.MeasureTheory.setLAverage_le_eDyadicMaximalTrunc`, `PaperLib.MeasureTheory.setLAverage_le_eDyadicMaximal`, `PaperLib.MeasureTheory.measurable_eDyadicMaximalTrunc`, `PaperLib.MeasureTheory.measurable_eDyadicMaximal`, `PaperLib.MeasureTheory.mul_measure_lt_eDyadicMaximalTrunc_le`, `PaperLib.MeasureTheory.lintegral_rpow_eDyadicMaximal_le`.
- `PaperLib.MeasureTheory.sum_dyadicCarleson_rpow_le`, `PaperLib.MeasureTheory.sum_eWeightMeasure_le_mul_eRealFujiiWilsonChar`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for universal dyadic maximal inequality and dyadic Carleson embedding theorem. (11 declarations; Nazarov, Treil & Volberg 1997; Hytönen & Martikainen 2011)

**Sources**: [Nazarov, Treil & Volberg 1997](https://doi.org/10.1016/s0764-4442(97)85621-2), *Counterexample to the infinite dimensional carleson embedding theorem*; [Hytönen & Martikainen 2011](https://doi.org/10.1007/s12220-011-9230-z), *Non-homogeneous Tb Theorem and Random Dyadic Cubes on Metric Measure Spaces*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*


### The Lacey–Li Quantitative Two-Weight Estimate for the Dyadic Square Function

`PaperLib.Analysis.DyadicSquareFunction.LaceyLi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/LaceyLi.lean) · 20 public theorems · 2 definitions · 946 lines

This module proves the Lacey–Li quantitative two-weight upper bound for the dyadic square function (`Lacey--Li 2016, Theorem 1.2`) unconditionally from standard Lean axioms, together with characteristic positivity bounds and weighted $L^p$ interfaces on $\mathbb{R}^d$ (`Fin d → ℝ`) and $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.allHalfOpenCubes`, `MeasureTheory.allHalfOpenCubes_def`, `MeasureTheory.mem_allHalfOpenCubes_iff`, `MeasureTheory.exists_mem_allHalfOpenCubes`, `MeasureTheory.exists_notMem_allHalfOpenCubes`, `MeasureTheory.dyadicSubcubes_subset_allHalfOpenCubes`, `MeasureTheory.dyadicSubcubes_nonempty`.
- `MeasureTheory.integrableOn_mul_of_memWeightedLp`, `MeasureTheory.isLocallyCubeIntegrable_mul_of_memWeightedLp`, `MeasureTheory.eDyadicSquareFunction_eq_zero_of_ae_eq_zero`.
- `MeasureTheory.zero_lt_eRealJointApChar_dyadicSubcubes`, `MeasureTheory.one_le_eRealFujiiWilsonChar_dyadicSubcubes`, `MeasureTheory.zero_lt_eRealJointApChar_allHalfOpenCubes`, `MeasureTheory.one_le_eRealFujiiWilsonChar_allHalfOpenCubes`: strict positivity and `1 ≤` lower bounds for dyadic and Euclidean cube two-weight characteristics.
- `MeasureTheory.laceyLi_dyadicSquareFunction_twoWeight_bound`: Lacey–Li quantitative two-weight estimate for the dyadic square function (`Lacey--Li 2016, Theorem 1.2`).
- `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_twoWeight_bound`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_allHalfOpenCubes_bound`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_twoWeight_ofReal_bound`, `MeasureTheory.memWeightedLp_dyadicSquareFunction_twoWeight`, `MeasureTheory.weightedLpNorm_dyadicSquareFunction_twoWeight_le`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction1D_twoWeight_bound`: weighted $L^p$ interfaces in `ℝ≥0∞`, real-valued, Euclidean-cube, and 1D forms.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Lacey-Li quantitative two-weight norm bound for the dyadic square function. (20 declarations; Lacey, Moen, Pérez & Torres 2010; Lacey 1996; Petermichl 2007)

**Sources**: [Lacey, Moen, Pérez & Torres 2010](https://doi.org/10.1016/j.jfa.2010.02.004), *Sharp weighted bounds for fractional integral operators*; [Lacey 1996](https://doi.org/10.5565/publmat_40296_10), *On bilinear Littlewood-Paley square functions*; [Petermichl 2007](https://doi.org/10.1090/s0002-9939-07-08934-4), *The sharp weighted bound for the Riesz transforms*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*


### One-Dimensional Dyadic Square-Function $L^p$ Inequality ($1 < p < \infty$)

`PaperLib.Analysis.DyadicSquareFunction.Lp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/Lp.lean) · 10 public theorems · 0 definitions · 873 lines

This module establishes the unweighted $L^p([0, 1))$ inequality ($1 < p < \infty$) for the one-dimensional centered dyadic square function `MeasureTheory.dyadicSquareFunction1D` on `MeasureTheory.unitIntervalIco` equipped with restricted Lebesgue probability measure `volume.restrict unitIntervalIco`, together with its bridge to 1D Haar wavelet expansions and concrete benchmarks:

1. Conditional expectation $L^p$ contraction for the centered dyadic martingale $f_N - f_0$ (`MeasureTheory.integral_abs_dyadicMartingale1D_sub_zero_rpow_le`).
2. Monotone convergence and discrete lower Burkholder--Davis--Gundy bounds for the extended and real-valued dyadic square functions (`MeasureTheory.lintegral_eDyadicSquareFunction1D_unitIntervalIco_rpow_le`, `MeasureTheory.memLp_dyadicSquareFunction1D_unitIntervalIco`, `MeasureTheory.integral_dyadicSquareFunction1D_unitIntervalIco_rpow_le`, `MeasureTheory.integral_dyadicSquareFunction1D_unitIntervalIco_rpow_le_two_mul`, and `MeasureTheory.eLpNorm_dyadicSquareFunction1D_unitIntervalIco_le`).
3. Exact identification of dyadic martingale differences with 1D Haar wavelet terms (`MeasureTheory.dyadicDiff1D_dyadicInterval1D_eq_haarCoeff1D`) and the resulting $L^p$ bound for partial Haar square functions (`MeasureTheory.integral_haarSquareFun1DPartial_rpow_le`).
4. Concrete witnesses on $[0, 1)$ via the fundamental Haar wavelet `haar1D 1 0` and the unit constant function (`MeasureTheory.exists_nontrivial_dyadicSquareFunction1D_lp` and `MeasureTheory.exists_const_dyadicSquareFunction1D_zero_of_norm_one`).

**Main declarations**

- `MeasureTheory.integral_abs_dyadicMartingale1D_sub_zero_rpow_le`
- `MeasureTheory.lintegral_eDyadicSquareFunction1D_unitIntervalIco_rpow_le`
- `MeasureTheory.memLp_dyadicSquareFunction1D_unitIntervalIco`
- `MeasureTheory.integral_dyadicSquareFunction1D_unitIntervalIco_rpow_le`
- `MeasureTheory.integral_dyadicSquareFunction1D_unitIntervalIco_rpow_le_two_mul`
- `MeasureTheory.eLpNorm_dyadicSquareFunction1D_unitIntervalIco_le`
- `MeasureTheory.dyadicDiff1D_dyadicInterval1D_eq_haarCoeff1D`
- `MeasureTheory.integral_haarSquareFun1DPartial_rpow_le`
- `MeasureTheory.exists_nontrivial_dyadicSquareFunction1D_lp`
- `MeasureTheory.exists_const_dyadicSquareFunction1D_zero_of_norm_one`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for unweighted Lp boundedness of the one-dimensional dyadic square function. (10 declarations; Wilson 1987; Petermichl 2007)

**Sources**: [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*; [Petermichl 2007](https://doi.org/10.1090/s0002-9939-07-08934-4), *The sharp weighted bound for the Riesz transforms*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Dyadic Filtrations, Martingales, Uncentered Square Functions, and Bit-Block Independence

`PaperLib.Analysis.DyadicSquareFunction.Martingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/Martingale.lean) · 99 public theorems · 14 definitions · 1,373 lines

Probabilistic and martingale formulation of the one-dimensional dyadic square function on the half-open unit interval $[0, 1)$ (`MeasureTheory.unitIntervalIco`) equipped with restricted Lebesgue probability measure `volume.restrict unitIntervalIco`:

1. Dyadic generations `MeasureTheory.dyadicGen1D`, the level-$n$ dyadic index `MeasureTheory.unitDyadicIdx`, and dyadic bits `MeasureTheory.unitDyadicBit`.
2. Cylinder-set identification on dyadic subintervals, conditional uniform laws under `ProbabilityTheory.cond volume I`, and mutual independence and identical distribution of disjoint length-$L$ bit blocks `MeasureTheory.dyadicBitBlock`.
3. The dyadic $\sigma$-algebras `MeasureTheory.dyadicSigmaAlgebra1D`, filtration `MeasureTheory.dyadicFiltration1D`, dyadic martingale `MeasureTheory.dyadicMartingale1D`, conditional expectation identification, and the uncentered dyadic square functions `MeasureTheory.eUncenteredDyadicSquareFunction1D` and `MeasureTheory.uncenteredDyadicSquareFunction1D`, bridged to `MeasureTheory.martingaleSquareFunInf` and `MeasureTheory.eDyadicSquareFunction1D`.
4. Combinatorial dyadic step martingales `MeasureTheory.IsDyadicStepMartingale` and step evaluations `MeasureTheory.dyadicStepEval`, with exact finite-horizon evaluation of averages, dyadic martingales, and centered and uncentered square functions, plus nontrivial benchmarks.

**Main declarations**

- `MeasureTheory.dyadicGen1D`, `MeasureTheory.unitDyadicIdx`, `MeasureTheory.unitDyadicBit`.
- `MeasureTheory.isProbabilityMeasure_volume_restrict_unitIntervalIco`, `MeasureTheory.dyadicSubBitBlock`, `MeasureTheory.dyadicBitBlock`, `MeasureTheory.dyadicBitVecNat`, `MeasureTheory.iIndepFun_dyadicBitBlock_fin`, `MeasureTheory.iIndepFun_dyadicBitBlock`, `MeasureTheory.identDistrib_dyadicBitBlock`.
- `MeasureTheory.dyadicSigmaAlgebra1D`, `MeasureTheory.dyadicFiltration1D`, `MeasureTheory.dyadicMartingale1D`, `MeasureTheory.martingale_dyadicMartingale1D`, `MeasureTheory.dyadicMartingale1D_ae_eq_condExp`, `MeasureTheory.eUncenteredDyadicSquareFunction1D`, `MeasureTheory.uncenteredDyadicSquareFunction1D`.
- `MeasureTheory.IsDyadicStepMartingale`, `MeasureTheory.dyadicStepEval`, `MeasureTheory.setAverage_dyadicStepEval_of_le`, `MeasureTheory.dyadicMartingale1D_dyadicStepEval_of_le`, `MeasureTheory.dyadicMartingale1D_dyadicStepEval_of_ge`, `MeasureTheory.eUncenteredDyadicSquareFunction1D_dyadicStepEval`, `MeasureTheory.uncenteredDyadicSquareFunction1D_dyadicStepEval`, `MeasureTheory.eDyadicSquareFunction1D_dyadicStepEval`, `MeasureTheory.rademacherDyadicStep`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for dyadic filtrations, martingales, uncentered square functions, and bit-block independence. (99 declarations; Hytönen, van Neerven, Veraar & Weis 2016; Wilson 1987)

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*


### Orthogonality, Bessel Bounds, and Endpoint Sharpness for Dyadic Square Functions

`PaperLib.Analysis.DyadicSquareFunction.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/Orthogonality.lean) · 12 public theorems · 1 definitions · 927 lines

This module develops standard Lean axioms harmonic-analysis foundations for dyadic square functions on $\mathbb{R}^d$ (`Fin d → ℝ`):

1. **Martingale-difference zero-mean, orthogonality, and unweighted $L^2$ Bessel inequality**: proves $\int \Delta_Q f = 0$, $L^2$-orthogonality $\int (\Delta_{Q_1} f)(\Delta_{Q_2} f) = 0$ for distinct dyadic cubes, telescoping variance identities over dyadic generations, and the unconditional Bessel bound $\|S_{Q_0} f\|_{L^2(Q_0)} \le \|f\|_{L^2(Q_0)}$ ($p = 2$, $w = \sigma = 1$).
2. **Endpoint $p = 1$ failure and constant-positivity sharpness**: proves that the indicator of the unit cube $f = \mathbf{1}_{[0, 1)^d} \in L^1(\mathbb{R}^d)$ satisfies $\|S_{\mathbb{R}^d} f\|_{L^1(\mathbb{R}^d)} = \infty$ in every dimension $d \ge 1$ (showing the hypothesis $p > 1$ in the two-weight square-function estimate is sharp), and that no nonpositive constant $C \le 0$ can bound the dyadic square function.

**Main declarations**

- `MeasureTheory.ae_eq_zero_of_eWeightedLpNorm_eq_zero`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_le_lintegral`.
- `MeasureTheory.integral_dyadicDiff_eq_zero`, `MeasureTheory.setIntegral_dyadicDiff_eq_zero_of_subset`, `MeasureTheory.integral_dyadicDiff_mul_eq_zero`, `MeasureTheory.setIntegral_sq_dyadicDiff_eq`, `MeasureTheory.lintegral_sq_eDyadicSquareFunction_le`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_two_const_one_le`.
- `MeasureTheory.lintegral_eDyadicSquareFunction_indicator_unitCube_eq_top`, `MeasureTheory.memWeightedLp_indicator_unitCube_const_one`, `MeasureTheory.eWeightedLpNorm_dyadicSquareFunction_indicator_unitCube_one_eq_top`, `MeasureTheory.not_eWeightedLpNorm_dyadicSquareFunction_le_zero`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for orthogonality, Bessel bounds, and endpoint sharpness for dyadic square functions. (12 declarations; Edwards & Gaudry 1977; Wilson 1987)

**Sources**: [Edwards & Gaudry 1977](https://doi.org/10.1007/978-3-642-66366-6), *Littlewood-Paley and Multiplier Theory*; [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Wojtaszczyk 1997](https://doi.org/10.1017/cbo9780511623790), *A Mathematical Introduction to Wavelets*


### Pointwise Sparse Domination of the Dyadic Square Function on a Cube

`PaperLib.Analysis.DyadicSquareFunction.SparseDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/SparseDomination.lean) · 2 public theorems · 9 definitions · 1,194 lines

This module proves the stopping-cube pointwise sparse domination theorem for finite-horizon dyadic martingale square functions on a top dyadic cube $Q_{\mathrm{top}} = Q(K, M) \subset \mathbb{R}^d$ ($d \ne 0$) under standard Lean axioms.

**Main declarations**

- `MeasureTheory.exists_sparse_domination_dyadicSquareFunction_cube`: stopping-cube pointwise sparse domination of finite-horizon dyadic square functions on a top dyadic cube.
- `MeasureTheory.sum_sq_dyadicDiff_zero`: base-case witness verifying vanishing of finite martingale-difference square sums on the zero function.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for stopping-cube pointwise sparse domination of the dyadic square function. (2 declarations; Lerner 2012; Conde-Alonso, Culiuc, Di Plinio & Ou 2017; Lerner & Ombrosi 2019)

**Sources**: [Lerner 2012](https://doi.org/10.1093/imrn/rns145), *A Simple Proof of the A2 Conjecture*; [Conde-Alonso, Culiuc, Di Plinio & Ou 2017](https://doi.org/10.2140/apde.2017.10.1255), *A sparse domination principle for rough singular integrals*; [Lerner & Ombrosi 2019](https://doi.org/10.1007/s12220-019-00172-9), *Some Remarks on the Pointwise Sparse Domination*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Finite Dyadic Sparse Square Operators, Principal Stopping Trees, and the $1 < p \le 2$ Bound

`PaperLib.Analysis.DyadicSquareFunction.SparseOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/SparseOperator.lean) · 9 public theorems · 5 definitions · 1,363 lines

This module defines the finite dyadic sparse square function operator on $\mathbb{R}^d$ (`Fin d → ℝ`), proves the real-valued weighted Carleson embedding bridge and principal stopping-tree decomposition on finite dyadic cube families, and establishes the quantitative two-weight bound in the subquadratic and quadratic regime $1 < p \le 2$ under standard Lean axioms.

**Main declarations**

- `MeasureTheory.eSparseSquareFunctionFinset`, `MeasureTheory.eSparseSquareFunctionFinset_def`, `MeasureTheory.eSparseSquareFunctionFinset_zero`, `MeasureTheory.measurable_eSparseSquareFunctionFinset`.
- `MeasureTheory.sum_weightMeasure_dyadicCarleson_rpow_le`: real-valued weighted Carleson embedding on finite dyadic subfamilies with packing constant $\Lambda$.
- `MeasureTheory.exists_dyadicPrincipalStopping_finset`: $\frac{1}{2}$-weight-sparse principal stopping tree and minimal stopping-ancestor map on any finite dyadic subfamily.
- `MeasureTheory.sum_weightMeasure_le_mul_fujiiWilsonChar`, `MeasureTheory.sum_measureReal_dyadicSparse_le`, `MeasureTheory.sum_measureReal_dyadicSparse_of_average_ge_le`: real-valued Fujii–Wilson weight packing, $\frac{1}{2}$-sparse volume packing, and high-weight-average level-set volume decay.
- `MeasureTheory.sparseSquareFunction_twoWeight_bound_le_two`: quantitative two-weight sparse square function bound for $1 < p \le 2$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for finite dyadic sparse square operators, stopping trees, and subquadratic bounds. (9 declarations; Hytönen 2012; Culiuc, Di Plinio & Ou 2018; Lerner & Ombrosi 2019)

**Sources**: [Hytönen 2012](https://doi.org/10.4007/annals.2012.175.3.9), *The sharp weighted bound for general Calderón--Zygmund operators*; [Culiuc, Di Plinio & Ou 2018](https://doi.org/10.4310/mrl.2018.v25.n1.a2), *Uniform sparse domination of singular integrals via dyadic shifts*; [Lerner & Ombrosi 2019](https://doi.org/10.1007/s12220-019-00172-9), *Some Remarks on the Pointwise Sparse Domination*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Edwards & Gaudry 1977](https://doi.org/10.1007/978-3-642-66366-6), *Littlewood-Paley and Multiplier Theory*


### Quantitative Two-Weight Sparse Square Function Bounds ($2 < p < \infty$ and Full Range)

`PaperLib.Analysis.DyadicSquareFunction.SparseTwoWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/SparseTwoWeight.lean) · 2 public theorems · 3 definitions · 736 lines

This module completes the quantitative two-weight $L^p(Q_{\mathrm{top}}, \sigma) \to L^p(Q_{\mathrm{top}}, w)$ estimate for finite $\frac{1}{2}$-Lebesgue-sparse dyadic square functions on a top dyadic cube $Q_{\mathrm{top}} = Q(K, M) \subseteq Q_0$ (`Fin d → ℝ`, $d \ne 0$) under standard Lean axioms:

1. **Superquadratic regime ($2 < p < \infty$)**: proved via $L^{(p / 2)'}(w)$ self-testing of the bilinear sparse form, dyadic $A_p$-shell summation of `sum_bilinearSparseShell_le`, and square-root subadditivity (`MeasureTheory.sparseSquareFunction_twoWeight_bound_gt_two`).
2. **Unified quantitative bound (`MeasureTheory.sparseSquareFunction_twoWeight_bound`)**: combines the $1 < p \le 2$ theorem from `SparseOperator` with the $2 < p < \infty$ theorem to yield the exact Lacey–Li characteristic dependence across all $1 < p < \infty$.

**Main declarations**

- `MeasureTheory.sparseSquareFunction_twoWeight_bound_gt_two`: quantitative two-weight sparse square function bound for $2 < p < \infty$.
- `MeasureTheory.sparseSquareFunction_twoWeight_bound`: unified quantitative two-weight sparse square function bound for all $1 < p < \infty$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for quantitative two-weight sparse square-function bounds across the full exponent range. (2 declarations; Hytönen 2012; Lacey, Moen, Pérez & Torres 2010; Cascante, Ortega & Verbitsky 2004)

**Sources**: [Hytönen 2012](https://doi.org/10.4007/annals.2012.175.3.9), *The sharp weighted bound for general Calderón--Zygmund operators*; [Lacey, Moen, Pérez & Torres 2010](https://doi.org/10.1016/j.jfa.2010.02.004), *Sharp weighted bounds for fractional integral operators*; [Cascante, Ortega & Verbitsky 2004](https://doi.org/10.1512/iumj.2004.53.2443), *Nonlinear potentials and two weight trace inequalities for general dyadic and radial kernels*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*


### Two-Weight Muckenhoupt Characteristics and Fujii–Wilson $A_\infty$ Bounds

`PaperLib.Analysis.DyadicSquareFunction.TwoWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DyadicSquareFunction/TwoWeight.lean) · 97 public theorems · 23 definitions · 1,033 lines

This module develops reusable two-weight harmonic-analysis infrastructure on general measure spaces and Euclidean spaces: weighted $L^p$ norms, localized maximal functions, Fujii–Wilson $A_\infty$ characteristics, joint two-weight Muckenhoupt $A_p$ characteristics, the Nazarov–Petermichl–Treil–Volberg bound $[w]_{A_\infty} \lesssim [w]_{A_p}$ via the Hardy–Littlewood maximal inequality, and transport along measure-preserving measurable equivalences.

**Main declarations**

- `MeasureTheory.IsWeightOn`, `MeasureTheory.eWeightMeasure`, `MeasureTheory.weightMeasure`, `MeasureTheory.weightedMeasure`, `MeasureTheory.eWeightedLpNorm`, `MeasureTheory.weightedLpNorm`, `MeasureTheory.MemWeightedLp`: weights, weighted measures, and weighted $L^p$ norms.
- `MeasureTheory.eLocalMaximal`, `MeasureTheory.eRealLocalMaximal`, `MeasureTheory.eFujiiWilsonTerm`, `MeasureTheory.eFujiiWilsonChar`, `MeasureTheory.eRealFujiiWilsonChar`, `MeasureTheory.fujiiWilsonChar`, `MeasureTheory.IsFujiiWilsonAInfty`: localized maximal operators and Fujii–Wilson $A_\infty$.
- `MeasureTheory.dualWeight`, `MeasureTheory.eJointApTerm`, `MeasureTheory.eJointApChar`, `MeasureTheory.eRealJointApTerm`, `MeasureTheory.jointApTerm`, `MeasureTheory.eRealJointApChar`, `MeasureTheory.jointApChar`, `MeasureTheory.eFamilyApChar`, `MeasureTheory.IsJointMuckenhouptAp`, `MeasureTheory.eFamilyApChar_ball_eq_muckenhouptApChar`: joint two-weight $A_p$, family one-weight $A_p$, and the bridge to `MeasureTheory.muckenhouptApChar`.
- `MeasureTheory.setLAverage_le_eJointApTerm_dualWeight_mul_sq_rpow_half`, `MeasureTheory.eLocalMaximal_le_eFamilyApChar_mul_sq_rpow_half`, `MeasureTheory.eFujiiWilsonChar_le_mul_eFamilyApChar_of_l2`, `MeasureTheory.eFujiiWilsonChar_le_mul_eFamilyApChar_1D`, `MeasureTheory.eRealFujiiWilsonChar_le_mul_eFamilyApChar_1D`, `MeasureTheory.fujiiWilsonChar_le_mul_eFamilyApChar_1D`, `MeasureTheory.eFujiiWilsonChar_le_mul_eFamilyApChar_dyadic`: Nazarov–Petermichl–Treil–Volberg bounds in abstract $L^2$, 1D interval, and $d$-dimensional dyadic settings.
- `MeasureTheory.eWeightedLpNorm_comp_measurableEquiv`, `MeasureTheory.memWeightedLp_comp_measurableEquiv_iff`, `MeasureTheory.isWeightOn_comp_measurableEquiv_iff`, `MeasureTheory.eRealJointApChar_comp_measurableEquiv`, `MeasureTheory.eRealFujiiWilsonChar_comp_measurableEquiv`: measure-preserving transport.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for two-weight Muckenhoupt characteristics and Fujii-Wilson A-infinity bounds. (97 declarations; Nazarov, Treil & Volberg 1999; Wilson 1987; Cascante, Ortega & Verbitsky 2004)

**Sources**: [Nazarov, Treil & Volberg 1999](https://doi.org/10.1090/s0894-0347-99-00310-0), *The Bellman functions and two-weight inequalities for Haar multipliers*; [Wilson 1987](https://doi.org/10.1215/s0012-7094-87-05502-5), *Weighted inequalities for the dyadic square function without dyadic A∞*; [Cascante, Ortega & Verbitsky 2004](https://doi.org/10.1512/iumj.2004.53.2443), *Nonlinear potentials and two weight trace inequalities for general dyadic and radial kernels*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*


