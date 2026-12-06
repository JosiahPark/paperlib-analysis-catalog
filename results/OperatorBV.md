# Operator BV

Area `PaperLib.Analysis.OperatorBV` of DeepMind's PaperLib: 17 modules, 344 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 92 | First-Order Operator Functions of Bounded Variation and Operator Sobolev Spaces |
| `Compactness` | 3 | Compact Embedding of $\mathrm{BV}^{\mathbb{A}}(\Omega)$ into $L^1(\Omega)$ |
| `CompactnessBase` | 4 | One-Dimensional $\mathrm{BV}^{\mathbb{A}}$ Compactness and $\bar{\partial}$ Sharpness |
| `Distribution` | 29 | Distributional First-Order Operators, Polynomial Maps, and Distributional Poincaré Lemma |
| `Hypersurface` | 30 | Lipschitz Hypersurfaces, Essential/Reduced Boundaries, and Sobolev Hypersurface Traces |
| `Korn` | 9 | Korn-Type $W^{\mathbb{A}, p} \hookrightarrow W^{1, p}$ Embedding, Compactness, and Traces |
| `KornBase` | 5 | Euclidean Rellich--Kondrachov, Full-Gradient Korn Base Case, and $\bar{\partial}$ Sharpness |
| `Nullspace` | 19 | Distributional Nullspaces and Characterization of $\mathbb{C}$-Ellipticity |
| `OperatorSobolev` | 38 | Operator Sobolev Spaces $W^{\mathbb{A}, p}(\Omega)$ and One-Dimensional Korn Embedding |
| `Projection` | 8 | Orthogonal Nullspace Projections for $\mathbb{C}$-Elliptic First-Order Operators |
| `REllipticity` | 9 | $\mathbb{R}$-Ellipticity and Unique Continuation on Lipschitz Hypersurfaces |
| `Sobolev` | 2 | Limiting $L^1$ Gagliardo--Nirenberg--Sobolev Inequality for Cancelling Operators |
| `SobolevBase` | 3 | One-Dimensional Elliptic $L^1$-Sobolev Base Case and $\bar{\partial}$ Sharpness |
| `Symbol` | 32 | Complexified Symbols, $\mathbb{C}$-Ellipticity, and Cancellation |
| `Trace` | 11 | Strict Smooth Density, Boundary Trace, and Zero-Extension Formula for $\mathrm{BV}^{\mathbb{A}}$ |
| `TraceBase` | 2 | One-Dimensional Jump $\mathbb{A}$-Variation and $\bar{\partial}$ Trace Obstruction |
| `VariationMeasure` | 48 | Operator Derivative Vector Measures and the Total-Variation Identity |

### First-Order Operator Functions of Bounded Variation and Operator Sobolev Spaces

`PaperLib.Analysis.OperatorBV.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Basic.lean) · 92 public theorems · 13 definitions · 1,378 lines

For finite-dimensional real inner product spaces `E`, `V`, `W`, an open set `Ω : Opens E`, `μ : Measure E`, and `A : E →L[ℝ] (V →L[ℝ] W)`, this module develops $\mathrm{BV}^{\mathbb{A}}(\Omega)$ for `firstOrderApply A`:

1. `OperatorBV.adjointSymbolCLM`: formal adjoint symbol `E →L[ℝ] (W →L[ℝ] V)`.
2. `OperatorBV.aTotalVariationOn`: variational $\mathbb{A}$-total variation, smooth test-field equivalence, seminorm rules, kernel invariance (`A(D) P = 0`), `L¹_loc` lower semicontinuity, integral formulas, and whole-space mollification convergence.
3. `OperatorBV.HasWeakFirstOrderDerivOn`, `OperatorBV.HasWeakFDerivOn.hasWeakFirstOrderDerivOn`, and `OperatorBV.hasWeakFirstOrderDerivOn_of_contDiffOn`.
4. `OperatorBV.MemBVA`, `OperatorBV.bvaSubmodule`, `OperatorBV.BVA` (`‖u‖₁ + |A u|(Ω)`), `OperatorBV.BVA.restrictL`, `OperatorBV.StrictTendstoBVA`, and `OperatorBV.exists_testFunction_strictTendsto_top`.
5. Concrete witnesses: constants on bounded domains and `id` on `ball 0 1 ⊂ ℝ²`.

**Main declarations**

- `OperatorBV.adjointSymbolCLM`, `OperatorBV.adjointSymbolCLM_apply`, `OperatorBV.adjointSymbolCLM_def`.
- `OperatorBV.aTotalVariationOn`, `OperatorBV.aTotalVariationOn_eq_iSup_testFunction`, `OperatorBV.aTotalVariationOn_eq_zero_of_contDiffOn`, `OperatorBV.aTotalVariationOn_add_of_firstOrderApply_eq_zero`, `OperatorBV.aTotalVariationOn_le_liminf`, `OperatorBV.HasWeakFirstOrderDerivOn.aTotalVariationOn_eq_setLIntegral_enorm`, `ContDiffOn.aTotalVariationOn_eq_setLIntegral_enorm`, `ContDiff.aTotalVariationOn_eq_setLIntegral_enorm`, `OperatorBV.aTotalVariationOn_convolution_le`, `ContDiffBump.aTotalVariationOn_normed_convolution_le`, `OperatorBV.tendsto_aTotalVariationOn_normed_convolution`.
- `OperatorBV.HasWeakFirstOrderDerivOn`, `OperatorBV.HasWeakFDerivOn.hasWeakFirstOrderDerivOn`.
- `OperatorBV.MemBVA`, `OperatorBV.bvaSubmodule`, `OperatorBV.BVA`, `OperatorBV.BVA.restrictL`, `OperatorBV.StrictTendstoBVA`, `OperatorBV.exists_testFunction_strictTendsto_top`.
- `OperatorBV.aTotalVariationOn_const`, `OperatorBV.frobeniusEquiv2D`, `OperatorBV.memBVA_fullGrad_id_unitBall2D`.

**Literature-linked results**

- *theorem, close match* — Seminorm properties, mollification convergence, lower semicontinuity, and completeness of BV^A. (92 declarations; Breit, Diening & Gmeineder 2020; Kristensen 1999)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Breit, Diening & Gmeineder 2020](https://doi.org/10.2140/apde.2020.13.559), *On the trace operator for functions of bounded A-variation*; [Kristensen 1999](https://doi.org/10.1007/s002080050277), *Lower semicontinuity in spaces of weakly differentiable functions*


### Compact Embedding of $\mathrm{BV}^{\mathbb{A}}(\Omega)$ into $L^1(\Omega)$

`PaperLib.Analysis.OperatorBV.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Compactness.lean) · 3 public theorems · 0 definitions · 112 lines

For a $\mathbb{C}$-elliptic constant-coefficient homogeneous first-order symbol $\mathbb{A} : \mathbb{R}^d \to \mathcal{L}(V, W)$ and a bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^d$, this module proves unconditionally under standard Lean axioms the Gmeineder--Raiță compact embedding theorem `OperatorBV.bva_isCompactOperator_toLpCLM` (`BVA A volume Ω ↪ L¹(Ω; V)` is a compact linear operator) and derives precompactness of open and closed $\mathrm{BV}^{\mathbb{A}}$-balls in $L^1(\Omega; V)$. The proof covers $\Omega$ by finitely many bounded open subdomains star-shaped with respect to a ball (`PaperLib.Analysis.BoundedVariation.OperatorBV.LipschitzStarCover`), applies the star-shaped compact embedding (`PaperLib.Analysis.BoundedVariation.OperatorBV.StarShapedCompactness`), and glues compactness across the finite cover. Companion one-dimensional base cases and the planar $\bar{\partial}$ non-compactness sharpness obstruction live in `PaperLib.Analysis.OperatorBV.CompactnessBase`.

**Main results**

- `OperatorBV.bva_isCompactOperator_toLpCLM`
- `OperatorBV.IsCEllipticSymbol.isCompact_closure_image_closedBall_bva`
- `OperatorBV.IsCEllipticSymbol.isCompact_closure_image_ball_bva`

**Literature-linked results**

- *theorem, close match* — Gmeineder-Raita compact embedding of BV^A(Omega) into L^1(Omega) for C-elliptic first-order symbols on Lipschitz domains. (3 declarations; Gmeineder & Raiţă 2019; Kristensen 1999)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Gmeineder & Raiţă 2019](https://doi.org/10.1016/j.jfa.2019.108278), *Embeddings for A-weakly differentiable functions on domains*; [Kristensen 1999](https://doi.org/10.1007/s002080050277), *Lower semicontinuity in spaces of weakly differentiable functions*


### One-Dimensional $\mathrm{BV}^{\mathbb{A}}$ Compactness and $\bar{\partial}$ Sharpness

`PaperLib.Analysis.OperatorBV.CompactnessBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/CompactnessBase.lean) · 4 public theorems · 3 definitions · 948 lines

This module proves under standard Lean axioms the one-dimensional bounded-interval compactness base cases for `BV` and `BV^A` (`totalVariationOn_top_indicator_Ioo_le`, `isCompactOperator_bvToL1CLM_Ioo`, `isCompactOperator_bvaToLpCLM_finOne_ball`) together with the planar $\bar{\partial}$ non-compactness sharpness obstruction (`not_isCompactOperator_bvaToLpCLM_dbarSymbol_unitBall`).

**Main declarations**

- `OperatorBV.totalVariationOn_top_indicator_Ioo_le`, `OperatorBV.isCompactOperator_bvToL1CLM_Ioo`, `OperatorBV.isCompactOperator_bvaToLpCLM_finOne_ball`: proved under standard Lean axioms: one-dimensional extension-by-zero variation estimate and compactness of `BV.toL1CLM` on $(-R, R)$ and `BVA.toLpCLM` on $B(0, R) \subset \mathbb{R}^1$.
- `OperatorBV.not_isCompactOperator_bvaToLpCLM_dbarSymbol_unitBall`: proved under standard Lean axioms: sharpness counterexample showing `dbarSymbol` on $B(0, 1) \subset \mathbb{R}^2$ fails compact embedding into $L^1$.

**Literature-linked results**

- *theorem, close match* — One-dimensional BV^A compact embedding base cases and planar dbar non-compactness counterexample. (4 declarations; Gmeineder & Raiţă 2019; Conti, Faraco & Maggi 2004)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Gmeineder & Raiţă 2019](https://doi.org/10.1016/j.jfa.2019.108278), *Embeddings for A-weakly differentiable functions on domains*; [Conti, Faraco & Maggi 2004](https://doi.org/10.1007/s00205-004-0350-5), *A New Approach to Counterexamples to L1 Estimates: Korn's Inequality, Geometric Rigidity, and Regularity for Gradients of Separately Convex Functions*


### Distributional First-Order Operators, Polynomial Maps, and Distributional Poincaré Lemma

`PaperLib.Analysis.OperatorBV.Distribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Distribution.lean) · 29 public theorems · 4 definitions · 1,059 lines

For finite-dimensional real inner product spaces `E`, real normed spaces `V` and `W`, an open set `Ω : Opens E`, and a constant-coefficient symbol `A : E →L[ℝ] (V →L[ℝ] W)`, this module develops:

1. `OperatorBV.firstOrderDist`: distributional operator `A(D) : 𝓓'(Ω, V) →L[ℝ] 𝓓'(Ω, W)`, orthonormal-basis independence, commutation with `lineDerivCLM`, consistency with `firstOrderApply A` on `C¹(Ω)`, equivalence with `HasWeakFirstOrderDerivOn`, and equivalence between `aTotalVariationOn = 0` and distributional `A(D) u = 0`.
2. `OperatorBV.iteratedCoordDeriv` and `OperatorBV.polyMapSubmodule`: multi-index distributional coordinate derivatives, finite-dimensional submodules of polynomial maps `E → V` of degree `≤ l`, smoothness/analyticity, vanishing of higher Haar-null polynomial maps, and the connected-open distributional Poincaré lemma.

**Main declarations**

- `OperatorBV.firstOrderDist`, `OperatorBV.firstOrderDist_def`, `OperatorBV.firstOrderDist_apply_apply`, `OperatorBV.firstOrderDist_eq_sum`, `OperatorBV.firstOrderDist_lineDerivCLM`, `OperatorBV.lineDerivCLM_ofFun_contDiffOn`, `OperatorBV.firstOrderDist_ofFun_contDiffOn`, `OperatorBV.firstOrderDist_ofFun_eq_zero_iff`, `OperatorBV.firstOrderDist_ofFun_eq_ofFun_iff`, `OperatorBV.aTotalVariationOn_eq_zero_iff_firstOrderDist_eq_zero`.
- `OperatorBV.iteratedCoordDeriv`, `OperatorBV.polyMapSubmodule`, `OperatorBV.finiteDimensional_polyMapSubmodule`, `OperatorBV.polyMapSubmodule_mono`, `OperatorBV.contDiff_of_mem_polyMapSubmodule`, `OperatorBV.analyticOnNhd_of_mem_polyMapSubmodule`, `OperatorBV.iteratedFDeriv_succ_eq_zero_of_mem_polyMapSubmodule`, `OperatorBV.polyMap_eq_zero_of_ae_zero_of_isAddHaarMeasure`, `OperatorBV.polyMap_eq_zero_of_measure_pos`, `OperatorBV.exists_mem_polyMapSubmodule_of_forall_iteratedCoordDeriv_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Basis independence, test-function consistency, and distributional Poincare lemmas. (29 declarations; Breit, Diening & Gmeineder 2020; Alberti 1993)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Haroske & Triebel 2007](https://doi.org/10.4171/042), *Distributions, Sobolev Spaces, Elliptic Equations*; [Breit, Diening & Gmeineder 2020](https://doi.org/10.2140/apde.2020.13.559), *On the trace operator for functions of bounded A-variation*; [Alberti 1993](https://doi.org/10.1017/s030821050002566x), *Rank one property for derivatives of functions with bounded variation*


### Lipschitz Hypersurfaces, Essential/Reduced Boundaries, and Sobolev Hypersurface Traces

`PaperLib.Analysis.OperatorBV.Hypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Hypersurface.lean) · 30 public theorems · 6 definitions · 1,371 lines

Euclidean Lipschitz hypersurfaces in $\mathbb{R}^d$, the coincidence of topological frontier, essential boundary, and reduced boundary on bounded Lipschitz domains, and the canonical $W^{1,p}$ trace operator on bounded Lipschitz hypersurfaces.

**Main declarations**

- `MeasureTheory.IsLipschitzHypersurface`, `MeasureTheory.isLipschitzHypersurface_def`, `MeasureTheory.isLipschitzHypersurface_iff`, `MeasureTheory.IsLipschitzHypersurface.dim_pos`, `MeasureTheory.IsLipschitzHypersurface.measurableSet`, `MeasureTheory.IsLipschitzHypersurface.hausdorffMeasure_inter_open_pos`, `MeasureTheory.IsLipschitzHypersurface.eqOn_zero_of_ae_eq_zero_of_continuousOn`, `MeasureTheory.IsLipschitzHypersurface.eqOn_zero_of_ae_eq_zero`, `MeasureTheory.IsLipschitzHypersurface.hausdorffMeasure_lt_top_of_isBounded`, `MeasureTheory.IsLipschitzHypersurface.isFiniteMeasure_restrict_of_isBounded`.
- `MeasureTheory.isLipschitzHypersurface_empty`, `MeasureTheory.IsLipschitzHypersurface.inter_open`, `MeasureTheory.IsLipschitzHypersurface.image_affineIsometryEquiv`, `MeasureTheory.isLipschitzHypersurface_image_affineIsometryEquiv_iff`, `MeasureTheory.isLipschitzHypersurface_hyperplane`, `MeasureTheory.HasLipschitzBoundary.isLipschitzHypersurface_frontier`, `MeasureTheory.IsBoundedLipschitzDomain.isLipschitzHypersurface_frontier`, `MeasureTheory.isLipschitzHypersurface_sphere`, `MeasureTheory.HasLipschitzBoundary.isLipschitzHypersurface_inter_frontier`, `MeasureTheory.not_isLipschitzHypersurface_univ`.
- `MeasureTheory.HasLipschitzBoundary.frontier_subset_essentialBoundary`, `MeasureTheory.IsBoundedLipschitzDomain.frontier_subset_essentialBoundary`, `MeasureTheory.IsBoundedLipschitzDomain.euclideanSurfaceMeasure_eq_restrict_reducedBoundary`.
- `MeasureTheory.hypersurfaceTraceTopEuclidL`, `MeasureTheory.hypersurfaceTraceTopEuclidL_ae_eq_of_continuous`, `MeasureTheory.eq_hypersurfaceTraceTopEuclidL`, `MeasureTheory.hypersurfaceTraceTopEuclidL_contDiffSMul_ae`, `MeasureTheory.hypersurfaceTraceEuclidL`, `MeasureTheory.hypersurfaceTraceEuclidL_ae_eq_of_continuousOn`, `MeasureTheory.hypersurfaceTraceEuclidL_ae_eq_of_continuous`, `MeasureTheory.hypersurfaceTraceEuclidL_restrictL_ae_eq`, `MeasureTheory.hypersurfaceTraceEuclidL_const_ball_ne_zero`, `MeasureTheory.exists_extensionEuclidL`.

**Literature-linked results**

- *theorem, close match* — Coincidence of topological frontier, essential boundary, and reduced boundary on bounded Lipschitz domains, with trace bounds. (30 declarations; Chen, Ziemer & Torres 2008; Ding 1996)

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Chen, Ziemer & Torres 2008](https://doi.org/10.1002/cpa.20262), *Gauss-Green theorem for weakly differentiable vector fields, sets of finite perimeter, and balance laws*; [Ding 1996](https://doi.org/10.1090/s0002-9939-96-03132-2), *A proof of the trace theorem of Sobolev spaces on Lipschitz domains*


### Korn-Type $W^{\mathbb{A}, p} \hookrightarrow W^{1, p}$ Embedding, Compactness, and Traces

`PaperLib.Analysis.OperatorBV.Korn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Korn.lean) · 9 public theorems · 3 definitions · 625 lines

For a bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^d$, $1 < p < \infty$, and a $\mathbb{C}$-elliptic first-order constant-coefficient symbol $\mathbb{A} : \mathbb{R}^d \to \mathcal{L}(V, W)$, this module proves the Smith--Gmeineder--Raiță $L^p$ Korn-type coordinate embedding `OperatorBV.smith_gmeineder_raita_korn_embedding` strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) and derives:

1. Bounded linear coordinate lift `OperatorBV.w1pCoordToWApCLM` and `OperatorBV.wapCoordW1pSingleCLM` (`W^{\mathbb{A}, p}(\Omega) \to_L W^{1, p}(\Omega)`).
2. Compactness of the canonical inclusion `WAp.toLpCLM : WAp A volume Ω p →L[ℝ] Lp V p _` (`OperatorBV.wap_isCompactOperator_toLpCLM`).
3. Norm density of smooth test functions $\mathscr{D}(\mathbb{R}^d; V)$ in $W^{\mathbb{A}, p}(\Omega)$ (`OperatorBV.wap_dense_testFunction`).
4. Existence and uniqueness of the bounded linear hypersurface trace operator `OperatorBV.wapHypersurfaceTraceCLM` on any bounded Lipschitz hypersurface $\Gamma \subseteq \overline{\Omega}$ (`OperatorBV.wapHypersurfaceTraceCLM_ae_eq_of_continuousOn`, `OperatorBV.eq_wapHypersurfaceTraceCLM`).

**Main declarations**

- `OperatorBV.w1pCoordToWApCLM`, `OperatorBV.coeFn_w1pCoordToWApCLM`, `OperatorBV.w1pCoordToWApCLM_zero`
- `OperatorBV.smith_gmeineder_raita_korn_embedding`
- `OperatorBV.wapCoordW1pSingleCLM`, `OperatorBV.value_wapCoordW1pSingleCLM_ae`, `OperatorBV.wap_eq_sum_w1pCoordToWApCLM`
- `OperatorBV.wap_isCompactOperator_toLpCLM`
- `OperatorBV.wap_dense_testFunction`
- `OperatorBV.wapHypersurfaceTraceCLM`, `OperatorBV.wapHypersurfaceTraceCLM_ae_eq_of_continuousOn`, `OperatorBV.eq_wapHypersurfaceTraceCLM`

**Literature-linked results**

- *theorem, close match* — Smith-Gmeineder-Raita L^p Korn-type embedding W^{A,p} -> W^{1,p}, Rellich-type compactness, smooth density, and trace bounds. (9 declarations; Smith 1961; Gmeineder & Raiţă 2019)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Smith 1961](https://doi.org/10.1090/s0002-9904-1961-10622-8), *Inequalities for formally positive integro-differential forms*; [Gmeineder & Raiţă 2019](https://doi.org/10.1016/j.jfa.2019.108278), *Embeddings for A-weakly differentiable functions on domains*


### Euclidean Rellich--Kondrachov, Full-Gradient Korn Base Case, and $\bar{\partial}$ Sharpness

`PaperLib.Analysis.OperatorBV.KornBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/KornBase.lean) · 5 public theorems · 2 definitions · 811 lines

For a bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^d$ and $1 \le p \le \infty$, this module establishes under standard Lean axioms:

1. **Euclidean Rellich--Kondrachov & full-gradient base case**: `OperatorBV.isCompactOperator_w1p_valueL_euclid` and `OperatorBV.wap_korn_embedding_fullGradSymbol`.
2. **Sharpness counterexamples**: `OperatorBV.not_wap_korn_embedding_zero_ball` (zero symbol `0` on `B(0, R) ⊂ ℝ^d`) and `OperatorBV.not_wap_korn_embedding_dbarSymbol_unitBall` ($\bar{\partial}$ on $B(0, 1) \subset \mathbb{R}^2$).

**Main declarations**

- `OperatorBV.isCompactOperator_w1p_valueL_euclid`, `OperatorBV.frobCLMEquiv`, `OperatorBV.wap_korn_embedding_fullGradSymbol`, `OperatorBV.not_wap_korn_embedding_zero_ball`, `OperatorBV.not_wap_korn_embedding_dbarSymbol_unitBall`.

**Literature-linked results**

- *theorem, close match* — Euclidean Rellich-Kondrachov compactness, full-gradient Korn base case, and sharpness obstructions for zero and dbar symbols. (5 declarations; Horgan 1995; Conti, Faraco & Maggi 2004)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Horgan 1995](https://doi.org/10.1137/1037123), *Korn’s Inequalities and Their Applications in Continuum Mechanics*; [Conti, Faraco & Maggi 2004](https://doi.org/10.1007/s00205-004-0350-5), *A New Approach to Counterexamples to L1 Estimates: Korn's Inequality, Geometric Rigidity, and Regularity for Gradients of Separately Convex Functions*


### Distributional Nullspaces and Characterization of $\mathbb{C}$-Ellipticity

`PaperLib.Analysis.OperatorBV.Nullspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Nullspace.lean) · 19 public theorems · 5 definitions · 840 lines

For finite-dimensional real inner product spaces `E`, real normed spaces `V` and `W`, an open set `Ω : Opens E`, and a constant-coefficient symbol `A : E →L[ℝ] (V →L[ℝ] W)`, this module develops distributional and polynomial nullspaces (`aNullspaceOn`, `aNullspace`, `aNullPolySpace`) and proves the characterization of $\mathbb{C}$-ellipticity (finite-dimensionality of `aNullspace A`, $\mathbb{C}$-ellipticity, and bounded-degree polynomial representation on every connected open set).

**Main declarations**

- `OperatorBV.aNullspaceOn`, `OperatorBV.aNullspace`, `OperatorBV.aNullPolySpace`, `OperatorBV.contDiff_of_mem_aNullPolySpace`, `OperatorBV.analyticOnNhd_of_mem_aNullPolySpace`, `OperatorBV.ofFun_mem_aNullspaceOn_of_mem_aNullPolySpace`.
- `OperatorBV.IsCEllipticSymbol.exists_polyMap_of_mem_aNullspaceOn`, `OperatorBV.IsCEllipticSymbol.aNullPolySpace_le_polyMapSubmodule`, `OperatorBV.IsCEllipticSymbol.aNullPolySpaceEquivANullspaceOn`, `OperatorBV.IsCEllipticSymbol.aNullPolySpaceEquivANullspace`, `OperatorBV.IsCEllipticSymbol.finiteDimensional_aNullPolySpace`, `OperatorBV.IsCEllipticSymbol.finiteDimensional_aNullspace`, `OperatorBV.finiteDimensional_aNullspace_imp_isCEllipticSymbol`, `OperatorBV.tfae_finiteDimensional_aNullspace_isCElliptic_isPolynomialMapOfDegreeLE`, `OperatorBV.characterization_of_c_ellipticity`.
- Positive and negative nullspace witnesses: `OperatorBV.not_finiteDimensional_aNullspace_dbarSymbol`, `OperatorBV.finiteDimensional_aNullspace_fullGradSymbol`, `OperatorBV.finiteDimensional_aNullspace_symmGradSymbol`, `OperatorBV.finiteDimensional_aNullspace_traceFreeSymmGradSymbol`.

**Literature-linked results**

- *theorem, close match* — Characterization of C-ellipticity via finite-dimensionality of distributional nullspaces and polynomial representation. (19 declarations; Smith 1961; Nazarov 1998)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Haroske & Triebel 2007](https://doi.org/10.4171/042), *Distributions, Sobolev Spaces, Elliptic Equations*; [Smith 1961](https://doi.org/10.1090/s0002-9904-1961-10622-8), *Inequalities for formally positive integro-differential forms*; [Nazarov 1998](https://doi.org/10.1007/bf02433440), *Self-adjoint elliptic boundary-value problems. The polynomial property and formally positive operators*


### Operator Sobolev Spaces $W^{\mathbb{A}, p}(\Omega)$ and One-Dimensional Korn Embedding

`PaperLib.Analysis.OperatorBV.OperatorSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/OperatorSobolev.lean) · 38 public theorems · 9 definitions · 666 lines

For finite-dimensional real inner product spaces `E`, `V`, `W`, an open set `Ω : Opens E`, `μ : Measure E`, `1 ≤ p ≤ ∞`, and a constant-coefficient symbol `A : E →L[ℝ] (V →L[ℝ] W)`, this module develops the operator Sobolev space $$W^{\mathbb{A}, p}(\Omega) = \{ u \in L^p(\Omega; V) : \mathbb{A}(D) u \in L^p(\Omega; W) \}:$$

**Main declarations**

- `OperatorBV.MemWAp`, `OperatorBV.memWAp_def`, `OperatorBV.memWAp_iff`, `OperatorBV.memWAp_zero`, `OperatorBV.MemWAp.add`, `OperatorBV.MemWAp.neg`, `OperatorBV.MemWAp.sub`, `OperatorBV.MemWAp.smul`, `OperatorBV.MemWAp.congr_ae`, `OperatorBV.MemWAp.of_contDiffOn`, `OperatorBV.MemWAp.memBVA`.
- `OperatorBV.wapSubmodule`, `OperatorBV.WAp`, `OperatorBV.WAp.ofFunction`, `OperatorBV.WAp.weakDerivLp`, `OperatorBV.WAp.toLpCLM`, `OperatorBV.WAp.weakDerivCLM`, `OperatorBV.WAp.toBVACLM`.
- `OperatorBV.wap_korn_embedding_finOne`.

**Literature-linked results**

- *theorem, close match* — Continuous embeddings into BV^A, completeness, and unconditional one-dimensional Korn-type inequalities. (38 declarations; Gmeineder & Raiţă 2019; Kondrat'ev & Oleinik 1988)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Gmeineder & Raiţă 2019](https://doi.org/10.1016/j.jfa.2019.108278), *Embeddings for A-weakly differentiable functions on domains*; [Kondrat'ev & Oleinik 1988](https://doi.org/10.1070/rm1988v043n05abeh001945), *Boundary-value problems for the system of elasticity theory in unbounded domains. Korn's inequalities*


### Orthogonal Nullspace Projections for $\mathbb{C}$-Elliptic First-Order Operators

`PaperLib.Analysis.OperatorBV.Projection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Projection.lean) · 8 public theorems · 6 definitions · 425 lines

For finite-dimensional real inner product spaces `E`, `V`, `W`, a $\mathbb{C}$-elliptic symbol `A : E →L[ℝ] (V →L[ℝ] W)`, and a finite Borel measure `ν` on `E` supported on a closed ball such that restriction to `L²(ν; V)` is injective on `aNullPolySpace A`, this module constructs the canonical linear nullspace projection `nullspaceProjectionL : Lp V p ν →ₗ[ℝ] aNullPolySpace A` and its bounded `L^p` realizations `nullspaceProjectionCLM` and `nullspaceProjectionToLpCLM` for every `1 ≤ p ≤ ∞` (via an `L²(ν)`-orthonormal basis of the finite-dimensional polynomial nullspace), establishes idempotence on `aNullPolySpace A`, coincidence with the orthogonal projection at `p = 2`, and injectivity of restriction for sets of positive Lebesgue measure and nonempty bounded Lipschitz hypersurfaces.

**Main declarations**

- `OperatorBV.aNullPolySpace.memLp_of_ae_mem_closedBall`, `OperatorBV.aNullPolySpace.toLpL`.
- `OperatorBV.nullspaceProjectionL`, `OperatorBV.nullspaceProjectionL_apply`, `OperatorBV.nullspaceProjectionL_self`, `OperatorBV.nullspaceProjectionCLM`, `OperatorBV.toLpL_nullspaceProjectionL_two_eq_orthogonalProjection`, `OperatorBV.nullspaceProjectionToLpCLM`.
- `OperatorBV.injective_aNullPolySpace_toLpL_of_volume_pos`, `OperatorBV.injective_aNullPolySpace_toLpL_of_isLipschitzHypersurface`.

**Literature-linked results**

- *theorem, close match* — Idempotence on nullspaces, coincidence with L^2 orthogonal projections, and L^2 restriction injectivity criteria. (8 declarations; Gmeineder & Raiţă 2019; Nazarov 1998)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Gmeineder & Raiţă 2019](https://doi.org/10.1016/j.jfa.2019.108278), *Embeddings for A-weakly differentiable functions on domains*; [Nazarov 1998](https://doi.org/10.1007/bf02433440), *Self-adjoint elliptic boundary-value problems. The polynomial property and formally positive operators*


### $\mathbb{R}$-Ellipticity and Unique Continuation on Lipschitz Hypersurfaces

`PaperLib.Analysis.OperatorBV.REllipticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/REllipticity.lean) · 9 public theorems · 2 definitions · 465 lines

This module develops the real-analytic nullspace predicate `PaperLib.OperatorBV.HasAnalyticNullspace`, characterizes $\mathbb{R}$-ellipticity of a constant-coefficient first-order symbol `A` via nonvanishing of globally real-analytic `A`-free maps on nonempty Euclidean Lipschitz hypersurfaces (`PaperLib.OperatorBV.isEllipticSymbol_iff_forall_isLipschitzHypersurface_analytic`), proves that any symbol with real-analytic nullspace is $\mathbb{R}$-elliptic and satisfies unique continuation on Lipschitz hypersurfaces, and specializes this result to $\mathbb{C}$-elliptic operators and their polynomial nullspaces `aNullPolySpace A`.

**Main declarations**

- `PaperLib.OperatorBV.HasAnalyticNullspace`, `PaperLib.OperatorBV.hasAnalyticNullspace_iff`, `PaperLib.OperatorBV.IsCEllipticSymbol.hasAnalyticNullspace`, `PaperLib.OperatorBV.HasAnalyticNullspace.isEllipticSymbol`.
- `PaperLib.OperatorBV.isEllipticSymbol_iff_forall_isLipschitzHypersurface_analytic`, `PaperLib.OperatorBV.HasAnalyticNullspace.eq_zero_of_eqOn_zero_isLipschitzHypersurface`.
- `PaperLib.OperatorBV.IsCEllipticSymbol.eq_zero_of_eqOn_zero_isLipschitzHypersurface`, `PaperLib.OperatorBV.IsCEllipticSymbol.eq_zero_of_ae_eq_zero_isLipschitzHypersurface`.
- `PaperLib.OperatorBV.hasAnalyticNullspace_fullGradSymbol`, `PaperLib.OperatorBV.hasAnalyticNullspace_symmGradSymbol`.

**Literature-linked results**

- *theorem, close match* — Real-analytic characterization of R-ellipticity and unique continuation on nonempty Euclidean Lipschitz hypersurfaces. (9 declarations; Morrey & Nirenberg 1957; Smith 1961)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Morrey & Nirenberg 1957](https://doi.org/10.1002/cpa.3160100204), *On the analyticity of the solutions of linear elliptic systems of partial differential equations*; [Smith 1961](https://doi.org/10.1090/s0002-9904-1961-10622-8), *Inequalities for formally positive integro-differential forms*


### Limiting $L^1$ Gagliardo--Nirenberg--Sobolev Inequality for Cancelling Operators

`PaperLib.Analysis.OperatorBV.Sobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Sobolev.lean) · 2 public theorems · 0 definitions · 102 lines

For a finite-dimensional real inner product space $E$ of dimension $d \ge 2$ and an $\mathbb{R}$-elliptic, cancelling constant-coefficient homogeneous first-order symbol $\mathbb{A} : E \to \mathcal{L}(V, W)$, this module proves unconditionally under standard Lean axioms Van Schaftingen's limiting $L^1$ Sobolev inequality `OperatorBV.vanSchaftingen_limiting_sobolev` and derives the unified $\mathbb{C}$-elliptic Sobolev bound `OperatorBV.IsCEllipticSymbol.exists_eLpNorm_sobolev_le` across all dimensions $d \ge 1$ by combining `vanSchaftingen_limiting_sobolev` ($d \ge 2$) with the unconditional one-dimensional Fundamental Theorem of Calculus bound and sharpness counterexamples in `PaperLib.Analysis.OperatorBV.SobolevBase`.

**Main results**

- `OperatorBV.vanSchaftingen_limiting_sobolev`
- `OperatorBV.IsCEllipticSymbol.exists_eLpNorm_sobolev_le`

**Literature-linked results**

- *theorem, exact match* — Van Schaftingen (2013, J. Eur. Math. Soc.) limiting L^1 Sobolev inequality for R-elliptic, cancelling first-order differential operators. (1 declaration; Van Schaftingen 2013)
- *theorem, close match* — Unified C-elliptic limiting L^1 Sobolev inequality (d >= 1), combining Van Schaftingen's limiting L^1 Sobolev theorem (d >= 2) with the one-dimensional elliptic base case. (1 declaration; Van Schaftingen 2013)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Van Schaftingen 2013](https://doi.org/10.4171/jems/380), *Limiting Sobolev inequalities for vector fields and canceling linear differential operators*


### One-Dimensional Elliptic $L^1$-Sobolev Base Case and $\bar{\partial}$ Sharpness

`PaperLib.Analysis.OperatorBV.SobolevBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/SobolevBase.lean) · 3 public theorems · 5 definitions · 740 lines

This module establishes under standard Lean axioms the one-dimensional elliptic $L^1 \to L^\infty$ Sobolev inequality (`OperatorBV.IsEllipticSymbol.exists_eLpNorm_top_le_of_finrank_eq_one`) together with sharpness counterexamples refuting the $L^1$ Sobolev estimate when ellipticity (`A = 0`) or cancellation (`OperatorBV.dbarSymbol` on `ℝ²`) fails.

**Main declarations**

- `OperatorBV.IsEllipticSymbol.exists_eLpNorm_top_le_of_finrank_eq_one`
- `OperatorBV.not_exists_eLpNorm_sobolev_le_zero`
- `OperatorBV.not_exists_eLpNorm_sobolev_le_dbarSymbol`

**Literature-linked results**

- *theorem, close match* — Unconditional one-dimensional elliptic L^1 -> L^infty Sobolev bound and non-cancelling dbar/zero sharpness obstructions. (3 declarations; Van Schaftingen 2013; Conti, Faraco & Maggi 2004)

**Sources**: [Saloff-Coste 2001](https://doi.org/10.1017/cbo9780511549762), *Aspects of Sobolev-Type Inequalities*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Van Schaftingen 2013](https://doi.org/10.4171/jems/380), *Limiting Sobolev inequalities for vector fields and canceling linear differential operators*; [Conti, Faraco & Maggi 2004](https://doi.org/10.1007/s00205-004-0350-5), *A New Approach to Counterexamples to L1 Estimates: Korn's Inequality, Geometric Rigidity, and Regularity for Gradients of Separately Convex Functions*


### Complexified Symbols, $\mathbb{C}$-Ellipticity, and Cancellation

`PaperLib.Analysis.OperatorBV.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Symbol.lean) · 32 public theorems · 7 definitions · 1,002 lines

This module develops $\mathbb{C}$-elliptic and cancelling symbols for first-order homogeneous constant-coefficient operators `A : E →L[ℝ] (V →L[ℝ] W)` between real normed spaces. `complexSymbol A` extends `ξ ↦ A ξ` $\mathbb{C}$-linearly to `Complexification E`; `A` is $\mathbb{C}$-elliptic (`IsCEllipticSymbol A`) when `complexSymbol A ξ` is injective for `ξ ≠ 0`, and cancelling (`IsCancellingSymbol A`) when `⋂_{ξ ≠ 0} LinearMap.range (A ξ).toLinearMap = {0}`.

**Main declarations**

- `OperatorBV.complexSymbol`, `OperatorBV.complexSymbol_def`, `OperatorBV.complexSymbol_ofReal`, `OperatorBV.complexSymbol_apply_re`, `OperatorBV.complexSymbol_apply_im`, `OperatorBV.complexSymbol_smul`, `OperatorBV.complexSymbol_add`, `OperatorBV.complexSymbol_sum_smul`, `OperatorBV.complexSymbol_sum_smul_ofReal`: complexified symbol and evaluation API.
- `OperatorBV.IsCEllipticSymbol`, `OperatorBV.isCEllipticSymbol_def`, `OperatorBV.isCEllipticSymbol_iff`, `OperatorBV.IsCEllipticSymbol.isEllipticSymbol`, `OperatorBV.IsEllipticSymbol.isCEllipticSymbol_of_finrank_eq_one`, `OperatorBV.complexSymbol_eq_sum_orthonormalBasis`, `OperatorBV.isCEllipticSymbol_iff_orthonormalBasis`, `OperatorBV.isCEllipticSymbol_iff_matrix_mulVec_injective`, `OperatorBV.isCEllipticSymbol_iff_exists_det_submatrix_ne_zero`: $\mathbb{C}$-ellipticity, real comparison, and orthonormal-basis characterizations.
- `OperatorBV.IsCancellingSymbol`, `OperatorBV.isCancellingSymbol_def`, `OperatorBV.isCancellingSymbol_iff`, `OperatorBV.IsCEllipticSymbol.isCancellingSymbol`: cancellation and Gmeineder--Raiţă cancellation for $\mathbb{C}$-elliptic symbols (`dim E ≥ 2`).
- `OperatorBV.isCEllipticSymbol_fullGradSymbol`, `OperatorBV.isCEllipticSymbol_symmGradSymbol`, `OperatorBV.isCEllipticSymbol_traceFreeSymmGradSymbol`, `OperatorBV.not_isCEllipticSymbol_traceFreeSymmGradSymbol_two`, `OperatorBV.isCancellingSymbol_fullGradSymbol`, `OperatorBV.isCancellingSymbol_symmGradSymbol`, `OperatorBV.isCancellingSymbol_traceFreeSymmGradSymbol`, `OperatorBV.dbarSymbol`, `OperatorBV.isEllipticSymbol_dbarSymbol`, `OperatorBV.not_isCEllipticSymbol_dbarSymbol`, `OperatorBV.not_isCancellingSymbol_dbarSymbol`, `OperatorBV.not_isCEllipticSymbol_zero`: canonical witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Implication from C-ellipticity to cancellation in dimension >= 2 and canonical elliptic/non-cancelling witnesses. (32 declarations; Van Schaftingen 2013; Smith 1961)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Van Schaftingen 2013](https://doi.org/10.4171/jems/380), *Limiting Sobolev inequalities for vector fields and canceling linear differential operators*; [Smith 1961](https://doi.org/10.1090/s0002-9904-1961-10622-8), *Inequalities for formally positive integro-differential forms*


### Strict Smooth Density, Boundary Trace, and Zero-Extension Formula for $\mathrm{BV}^{\mathbb{A}}$

`PaperLib.Analysis.OperatorBV.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/Trace.lean) · 11 public theorems · 1 definitions · 1,022 lines

For a bounded Lipschitz domain $\Omega \subseteq \mathbb{R}^d$ and a constant-coefficient homogeneous first-order differential symbol $\mathbb{A} : \mathbb{R}^d \to \mathcal{L}(V, W)$, this module develops (entirely under standard Lean axioms):

1. **Smooth Gauss–Green jump formula and Reshetnyak tightness**: `OperatorBV.hasADerivMeasure_top_indicator_testFunction` proves the exact distributional $\mathbb{A}$-derivative measure formula for $\mathbf{1}_\Omega \psi$ ($\psi \in \mathscr{D}(\mathbb{R}^d; V)$) from `HasLocallyFinitePerimeterOn.integral_trace_fderiv_eq_integral_inner_outerNormal` (in `PaperLib.Geometry.MeasureTheory`), and `OperatorBV.tendsto_integral_aDerivMeasure_of_strictTendsto` proves weak* convergence of `aDerivMeasure` against global test functions under strict convergence in $\mathrm{BV}^{\mathbb{A}}(\Omega)$.
2. **Breit–Diening–Gmeineder strict smooth density and $\mathbb{C}$-elliptic boundary trace**: `OperatorBV.bva_exists_testFunction_strictTendsto` and `OperatorBV.bva_exists_frontierTraceCLM`, yielding the canonical boundary trace operator `OperatorBV.bvaFrontierTraceCLM`, sequential strict continuity, and uniqueness `OperatorBV.eq_bvaFrontierTraceCLM`.
3. **Extension-by-zero jump measure and total-variation identities**: `OperatorBV.hasADerivMeasure_top_indicator_bva`, `OperatorBV.memBVA_top_indicator_bva`, `OperatorBV.aTotalVariationOn_top_indicator_bva`, and `OperatorBV.aTotalVariationOn_top_indicator_bva_le_add_enorm_trace`.

**Main declarations**

- `OperatorBV.hasADerivMeasure_top_indicator_testFunction`, `OperatorBV.tendsto_integral_aDerivMeasure_of_strictTendsto`
- `OperatorBV.bva_exists_testFunction_strictTendsto`, `OperatorBV.bva_exists_frontierTraceCLM`
- `OperatorBV.bvaFrontierTraceCLM`, `OperatorBV.bvaFrontierTraceCLM_ae_eq_of_continuousOn`, `OperatorBV.bvaFrontierTraceCLM_tendsto_of_strictTendsto`, `OperatorBV.eq_bvaFrontierTraceCLM`
- `OperatorBV.hasADerivMeasure_top_indicator_bva`, `OperatorBV.memBVA_top_indicator_bva`, `OperatorBV.aTotalVariationOn_top_indicator_bva`, `OperatorBV.aTotalVariationOn_top_indicator_bva_le_add_enorm_trace`

**Literature-linked results**

- *theorem, close match* — Smooth Gauss-Green jump identities, Reshetnyak tightness, Breit-Diening-Gmeineder strict density, and trace uniqueness. (11 declarations; Breit, Diening & Gmeineder 2020; Villamor & Manfredi 1998)

**Sources**: [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Breit, Diening & Gmeineder 2020](https://doi.org/10.2140/apde.2020.13.559), *On the trace operator for functions of bounded A-variation*; [Villamor & Manfredi 1998](https://doi.org/10.1512/iumj.1998.47.1323), *An extension of Reshetnyak's Theorem*


### One-Dimensional Jump $\mathbb{A}$-Variation and $\bar{\partial}$ Trace Obstruction

`PaperLib.Analysis.OperatorBV.TraceBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/TraceBase.lean) · 2 public theorems · 2 definitions · 393 lines

This module proves under standard Lean axioms the exact one-dimensional jump $\mathbb{A}$-variation formula for extending a constant by zero outside $(-R, R) \subset \mathbb{R}^1$ and the planar $\bar{\partial}$ trace obstruction on $B(0, 1) \subset \mathbb{R}^2$.

**Main declarations**

- `OperatorBV.aTotalVariationOn_top_indicator_finOne_const`: exact one-dimensional jump $\mathbb{A}$-variation formula `|A (1_{B(0, R)} c)|(ℝ¹) = 2 ‖A e₀ c‖ₑ`.
- `OperatorBV.not_exists_bvaTrace_dbarSymbol_unitBall`: sharpness counterexample showing `dbarSymbol` on $B(0, 1) \subset \mathbb{R}^2$ admits no continuous linear trace into $L^1(\partial B(0, 1))$.

**Literature-linked results**

- *theorem, close match* — Exact one-dimensional jump A-variation formula and nonexistence of continuous L^1 trace for planar dbar on the unit ball. (2 declarations; Breit, Diening & Gmeineder 2020; Ding 1996)

**Sources**: [Giusti 1984](https://doi.org/10.1007/978-1-4684-9486-0), *Minimal Surfaces and Functions of Bounded Variation*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Breit, Diening & Gmeineder 2020](https://doi.org/10.2140/apde.2020.13.559), *On the trace operator for functions of bounded A-variation*; [Ding 1996](https://doi.org/10.1090/s0002-9939-96-03132-2), *A proof of the trace theorem of Sobolev spaces on Lipschitz domains*


### Operator Derivative Vector Measures and the Total-Variation Identity

`PaperLib.Analysis.OperatorBV.VariationMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorBV/VariationMeasure.lean) · 48 public theorems · 5 definitions · 1,198 lines

Flags: 1 formalization caveat

For finite-dimensional real inner product spaces `E`, `V`, `W`, a symbol `A : E →L[ℝ] (V →L[ℝ] W)`, `μ : Measure E`, and `Ω : Opens E`, this module develops the distributional $\mathbb{A}$-derivative vector measure `m : VectorMeasure E W` (`HasADerivMeasure` and `aDerivMeasure`):

1. **Finite variation (`OperatorBV.isFiniteMeasure_variation_of_finiteDimensional`)**: finite-dim inner-product vector measures have finite total variation, plus disjoint-support identities.
2. **Distributional $\mathbb{A}$-derivative measures (`OperatorBV.HasADerivMeasure`)**: test-field equivalence, uniqueness, algebraic closure, and `withDensityᵥ` on weak/`C¹` derivatives.
3. **Riesz–Markov–Kakutani existence (`OperatorBV.MemBVA.exists_hasADerivMeasure`)**: canonical derivative measure `OperatorBV.aDerivMeasure A μ Ω u` for `u` in `MemBVA A μ Ω u`.
4. **Variation identity (`OperatorBV.HasADerivMeasure.variation_eq_aTotalVariationOn`)**: `m.variation U = aTotalVariationOn A μ U u` for `U ≤ Ω`, and `m.variation univ = |A u|(Ω)`.
5. **Planar witnesses**: constants and `id` under `fullGradSymbol` on `ball 0 1 ⊂ ℝ²`.

**Main declarations**

- `OperatorBV.isFiniteMeasure_variation_of_finiteDimensional`, `OperatorBV.variation_add_eq_of_disjoint_support`, `OperatorBV.variation_sub_eq_of_disjoint_support`, `OperatorBV.variation_add_eq_of_mutuallySingular`, `OperatorBV.variation_sub_withDensityᵥ_eq_of_disjoint`, `OperatorBV.variation_sub_withDensityᵥ_le_of_disjoint`.
- `OperatorBV.HasADerivMeasure`, `OperatorBV.hasADerivMeasure_def`, `OperatorBV.hasADerivMeasure_iff`, `OperatorBV.hasADerivMeasure_iff_testFunction`, `OperatorBV.HasADerivMeasure.unique`, `OperatorBV.HasADerivMeasure.of_hasWeakFirstOrderDerivOn`, `OperatorBV.HasADerivMeasure.eq_withDensityᵥ_of_contDiffOn`.
- `OperatorBV.MemBVA.exists_hasADerivMeasure`, `OperatorBV.aDerivMeasure`, `OperatorBV.aDerivMeasure_eq`, `OperatorBV.aDerivMeasure_of_not_memBVA`, `OperatorBV.MemBVA.hasADerivMeasure`.
- `OperatorBV.HasADerivMeasure.aTotalVariationOn_le_variation`, `OperatorBV.HasADerivMeasure.variation_le_aTotalVariationOn`, `OperatorBV.HasADerivMeasure.variation_eq_aTotalVariationOn`, `OperatorBV.HasADerivMeasure.variation_univ`, `OperatorBV.MemBVA.aDerivMeasure_variation_univ`, `OperatorBV.MemBVA.aDerivMeasure_eq_zero_iff_aTotalVariationOn_eq_zero`.
- `OperatorBV.aDerivMeasure_const`, `OperatorBV.aDerivMeasure_const_unitBall2D_eq_zero`, `OperatorBV.aDerivMeasure_fullGrad_id_unitBall2D`.

**Literature-linked results**

- *theorem, close match* — Riesz-Markov-Kakutani existence, uniqueness, and total-variation equality for BV^A derivative measures. (48 declarations; Breit, Diening & Gmeineder 2020; Kristensen 1999)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Ambrosio, Fusco & Pallara 2000](https://doi.org/10.1093/oso/9780198502456.001.0001), *Functions of Bounded Variation and Free Discontinuity Problems*; [Breit, Diening & Gmeineder 2020](https://doi.org/10.2140/apde.2020.13.559), *On the trace operator for functions of bounded A-variation*; [Kristensen 1999](https://doi.org/10.1007/s002080050277), *Lower semicontinuity in spaces of weakly differentiable functions*


