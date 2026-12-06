# Extensible Current

Area `PaperLib.Analysis.ExtensibleCurrent` of DeepMind's PaperLib: 12 modules, 381 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Complex Currents, Extensible Currents, and Extensible de Rham Cohomology |
| `BigradedCoord` | 79 | Euclidean Bigraded Form Coordinates and Bigraded Complex Currents |
| `BigradedForm` | 67 | Coordinate-Free `(p, q)`-Bidegree Projections, Conjugation, and Test-Form `∂`/`∂̄` |
| `CoordDbarSolver` | 9 | Coordinate Distributional `∂̄`-Solver on the Complex Upper Half-Space |
| `DeRhamCohomology` | 10 | Extensible de Rham Cohomology of Real and Complex Upper Half-Spaces |
| `GrowthWeightExtension` | 3 | Plurisubharmonic Growth Weights and Taylor-Subtracted Distribution Extension on Half-Spaces |
| `HalfSpaceDbar` | 32 | Exact-Support `∂̄`-Resolution on the Closed Complex Upper Half-Space |
| `HalfSpaceDdbar` | 14 | Bigraded Current Projections, Staircase Reduction, and Half-Space `∂∂̄`-Resolution |
| `HalfSpaceDolbeault` | 25 | Extensible Dolbeault Cohomology and Half-Space `∂̄`- and `∂`-Resolutions |
| `HalfSpacePoincare` | 15 | Compactly Supported Poincaré Homotopy on Euclidean Half-Spaces |
| `NewtonianParametrix` | 29 | Compactly Supported Newtonian Parametrix on Complex Euclidean Space |
| `ProductHomotopy` | 46 | Real Half-Space Geometry and One-Step Bott–Tu Product Homotopy |

### Complex Currents, Extensible Currents, and Extensible de Rham Cohomology

`PaperLib.Analysis.ExtensibleCurrent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/Basic.lean) · 52 public theorems · 16 definitions · 898 lines

This module builds complex-linear test-form operators, complex currents of dimension `r` on an open subset `Ω` of a real normed space `E`, extensible currents (currents on `Ω` admitting an extension to a global current on `⊤ : Opens E`), test forms supported in `closure Ω`, extensible de Rham cohomology, and top-degree Stokes vanishing for complex test forms on `⊤`.

**Main declarations**

- `TestFunction.monoCLMℂ` (`TestFunction.monoCLMℂ_def`), `TestFunction.postcompCLMℂ` (`TestFunction.postcompCLMℂ_def`), `TestFunction.extDerivCLMℂ` (`TestFunction.extDerivCLMℂ_def`): complex-linear lifts of test-function extension, coefficient postcomposition, and exterior differentiation.
- `Distribution.CurrentDim`: complex currents of dimension `r` on `Ω : Opens E`.
- `Distribution.currentRestrictCLM`, `Distribution.currentBoundaryCLM`, `Distribution.currentExtDerivCLM`: restriction, boundary, and exterior derivative of complex currents.
- `Distribution.IsExtensibleCurrent`, `Distribution.extensibleCurrentSubmodule`: extensible currents on `Ω`, with positive (`Distribution.exists_nonzero_isExtensibleCurrent`) and negative (`Distribution.exists_not_isExtensibleCurrent`) witnesses on the open half-line in `EuclideanSpace ℝ (Fin 1)`.
- `Distribution.closedSupportTestForms`: smooth compactly supported complex `r`-forms on `⊤` whose support lies in `closure Ω`.
- `Distribution.IsClosedCurrentDim`, `Distribution.extensibleClosedDimSubmodule`, `Distribution.extensibleExactDimSubmodule`, `Distribution.extensibleExactDimSubmodule_le_closed`, `Distribution.ExtensibleDeRhamCohomology`, `Distribution.subsingleton_extensibleDeRhamCohomology_iff`: closed/exact extensible currents and extensible de Rham cohomology.
- `Distribution.integral_extDerivCLMℂ_top_eq_zero`: top-degree Stokes vanishing for complex test forms on `⊤`.

**Literature-linked results**

- *theorem, close match* — Continuous linearity of current restriction and boundary operators and closed/exact subspace properties of extensible currents. (52 declarations; Harvey & Lawson 1975; Hörmander 1965; Harvey & Lawson 1974)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Harvey & Lawson 1974](https://doi.org/10.1090/s0002-9904-1974-13409-9), *Boundaries of complex analytic varieties*


### Euclidean Bigraded Form Coordinates and Bigraded Complex Currents

`PaperLib.Analysis.ExtensibleCurrent.BigradedCoord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/BigradedCoord.lean) · 79 public theorems · 24 definitions · 1,478 lines

This module builds the Euclidean coordinate bridge between coordinate-free bigraded alternating forms (`PaperLib.Analysis.ExtensibleCurrent.BigradedForm`) and the coordinate Dolbeault complex (`PaperLib.Analysis.SeveralComplexVariablesDbar.DolbeaultForm`), together with coordinate-free and coordinate bigraded current operators on `Distribution.CurrentDim`.

**Main declarations**

- **Euclidean coordinate `(p, q)`-forms**: `Complex.dzCLM`, `Complex.dbarzCLM`, `Complex.bidegreeBasisForm`, `Complex.bidegreeCoord`, `Complex.bidegreeProjCLM_bidegreeBasisForm`, `Complex.isPureBidegreeForm_bidegreeBasisForm`, `Complex.bidegreeCoord_bidegreeBasisForm`, `Complex.bidegreeProjCLM_eq_sum_bidegreeCoord`, `Complex.sum_bidegreeCoord_smul_bidegreeBasisForm`, `Complex.bidegreeCoord_testFormDbarCLM`, `Complex.smulBidegreeBasisFormCLM`, `Complex.exists_isPureBidegreeForm_fin_two`, `Complex.exists_not_isPureBidegreeForm_fin_two`.
- **Coordinate-free bigraded currents**: `Distribution.currentBidegreeProjCLM`, `Distribution.IsCurrentBidim`, `Distribution.sum_currentBidegreeProjCLM`, `Distribution.currentDelCLM`, `Distribution.currentDbarCLM`, `Distribution.currentDelCLM_add_currentDbarCLM`, `Distribution.currentDelCLM_currentDelCLM`, `Distribution.currentDbarCLM_currentDbarCLM`, `Distribution.currentDelCLM_dbar_add_dbar_del`, `Distribution.currentConjMap`, `Distribution.IsCurrentBidegree`.
- **Coordinate currents and distributional `∂̄`**: `TestFunction.conjWirtingerDerivCLM`, `Distribution.distConjWirtingerDeriv`, `Distribution.currentBidegreeCoordCLM`, `Distribution.currentOfBidegreeCoords`, `Distribution.isExtensibleCurrent_iff_forall_bidegreeCoord`, `Distribution.currentBidegreeCoordCLM_currentDbarCLM`, `Distribution.currentDbarCLM_apply_eq_sum_dbar`.

**Literature-linked results**

- *theorem, close match* — Bidegree commutation laws for current del/dbar operators, complex conjugation, and Wirtinger derivative rules. (79 declarations; Hörmander 1965; Shaw 1985; Harvey & Lawson 1975)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Shaw 1985](https://doi.org/10.1007/bf01394783), *L 2 estimates and existence theorems for the tangential Cauchy-Riemann complex*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*


### Coordinate-Free `(p, q)`-Bidegree Projections, Conjugation, and Test-Form `∂`/`∂̄`

`PaperLib.Analysis.ExtensibleCurrent.BigradedForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/BigradedForm.lean) · 67 public theorems · 15 definitions · 1,392 lines

Coordinate-free slot-level and `(p, q)`-bidegree projections and complex conjugation on continuous alternating forms `V [⋀^Fin k]→L[ℝ] ℂ` over a complex normed space `V`, lifted to test forms `𝓓(Ω, V [⋀^Fin k]→L[ℝ] ℂ)` together with the Dolbeault operators `∂` and `∂̄`.

**Main declarations**

- **Slot-level bidegree projections**: `Complex.slotBidegreeProjCLM`, `Complex.slotBidegreeProjCLM_apply`, `Complex.norm_slotBidegreeProjCLM_apply_le`, `Complex.slotBidegreeProjCLM_comp_perm`, `Complex.slotBidegreeProjCLM_update_smul`, `Complex.sum_slotBidegreeProjCLM`, `Complex.slotBidegreeProjCLM_bidegreeProjCLM`, `Complex.slotBidegreeProjCLM_alternatizeUncurryFin`.
- **Pointwise bidegree projections and conjugation**: `Complex.bidegreeProjCLM`, `Complex.bidegreeProjCLM_apply_eq_sum_slotBidegreeProjCLM`, `Complex.bidegreeProjCLM_eq_zero_of_add_ne`, `Complex.sum_bidegreeProjCLM`, `Complex.bidegreeProjCLM_bidegreeProjCLM`, `Complex.bidegreeProjCLM_idem`, `Complex.IsPureBidegreeForm`, `Complex.isPureBidegreeForm_fderiv`, `Complex.conjFormCLM`, `Complex.conjFormCLM_bidegreeProjCLM`, `Complex.exists_isPureBidegreeForm_complex`, `Complex.exists_not_isPureBidegreeForm_complex`.
- **Test-form projections, `∂`, `∂̄`, and conjugation**: `Complex.testFormBidegreeProjCLM`, `Complex.testFormConjCLM`, `Complex.testFormDelCLM`, `Complex.testFormDbarCLM`, `Complex.testFormDelCLM_add_testFormDbarCLM`, `Complex.testFormDelCLM_testFormDelCLM`, `Complex.testFormDbarCLM_testFormDbarCLM`, `Complex.testFormDelCLM_dbar_add_dbar_del`, `Complex.testFormConjCLM_testFormDelCLM`, `Complex.testFormConjCLM_testFormDbarCLM`.

**Literature-linked results**

- *theorem, close match* — Idempotence, operator norm bounds, and bidegree direct-sum decomposition on complex differential test forms. (67 declarations; Hörmander 1965; Sambou 2002; Shaw 1985)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*; [Shaw 1985](https://doi.org/10.1007/bf01394783), *L 2 estimates and existence theorems for the tangential Cauchy-Riemann complex*


### Coordinate Distributional `∂̄`-Solver on the Complex Upper Half-Space

`PaperLib.Analysis.ExtensibleCurrent.CoordDbarSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/CoordDbarSolver.lean) · 9 public theorems · 7 definitions · 1,227 lines

This module develops the coordinate distributional `∂̄`-operator and its formal adjoint on global scalar distributions on `EuclideanSpace ℂ (Fin n)`, proves the coordinate Weitzenböck–Kodaira identity `∂̄ ϑ + ϑ ∂̄ = □₀`, combines the compactly supported Newtonian parametrix with Demailly–Hörmander weighted `L²` `∂̄`-existence and polynomial-growth distribution extension to solve `∂̄ S = T` on `Complex.complexUpperHalfSpace n hn` for `∂̄`-closed global coordinate distributions, and dualizes via Hodge complement on `Fin n` to solve the divergence-form `∂̄` system arising from currents in bidegree coordinates.

**Main declarations**

- **Coordinate distributional `∂̄`, formal adjoint, and Weitzenböck identity**: `Complex.distDbar` (`Complex.distDbar_def`), `Complex.distDbarAdj` (`Complex.distDbarAdj_def`), `Complex.distDbar_parametrix`, `Complex.distDbar_add`, `Complex.distDbar_sub`, `Complex.distDbar_distDbar`, `Complex.distDbar_distDbarAdj_add_distDbarAdj_distDbar`.
- **Half-space coordinate `∂̄`-solver**: `Complex.exists_distDbar_eq_on_halfSpace`.
- **Hodge-complement divergence `∂̄`-solver**: `Complex.exists_divDbar_eq_on_halfSpace`.

**Literature-linked results**

- *theorem, close match* — Exactness dbar^2 = 0 and parametrix solving identities for distributional coordinate dbar complexes. (9 declarations; Hörmander 1965; Sambou 2002; Harvey & Lawson 1977)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*; [Harvey & Lawson 1977](https://doi.org/10.2307/1971093), *On Boundaries of Complex Analytic Varieties, II*


### Extensible de Rham Cohomology of Real and Complex Upper Half-Spaces

`PaperLib.Analysis.ExtensibleCurrent.DeRhamCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/DeRhamCohomology.lean) · 10 public theorems · 4 definitions · 522 lines

This module proves the vanishing of positive-degree extensible de Rham cohomology on the real upper half-space `ℝ^{n+1}_+ = Distribution.realUpperHalfSpace n` and the complex upper half-space `ℍ_n = Complex.complexUpperHalfSpace n hn` (`1 ≤ n`), together with Martineau's support characterization for global extensions of currents and sharp degree-zero non-vanishing witnesses.

**Main declarations**

- **Martineau support characterization**: `Distribution.exists_monoCLMℂ_eq_of_tsupport_subset`, `Distribution.currentRestrictCLM_eq_iff`, `Distribution.currentRestrictCLM_eq_zero_of_vanishOn_closedSupportTestForms`, `Distribution.apply_eq_zero_of_isExtensibleCurrent_of_forall_mem_closedSupportTestForms`.
- **Real upper half-space extensible de Rham resolution**: `Distribution.exists_extensible_currentExtDerivCLM_eq_realUpperHalfSpace`, `Distribution.subsingleton_extensibleDeRhamCohomology_realUpperHalfSpace`, `Distribution.not_subsingleton_extensibleDeRhamCohomology_realUpperHalfSpace_zero`.
- **Complex upper half-space specialization**: `Distribution.exists_extensible_currentExtDerivCLM_eq_complexUpperHalfSpace`, `Distribution.subsingleton_extensibleDeRhamCohomology_complexUpperHalfSpace`, `Distribution.not_subsingleton_extensibleDeRhamCohomology_complexUpperHalfSpace_zero`.

**Literature-linked results**

- *theorem, close match* — Restriction-induced vanishing and non-vanishing criteria for extensible de Rham cohomology classes. (10 declarations; Harvey & Lawson 1975; Harvey & Lawson 1974; Harvey & Lawson 1977)

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*; [Harvey & Lawson 1974](https://doi.org/10.1090/s0002-9904-1974-13409-9), *Boundaries of complex analytic varieties*; [Harvey & Lawson 1977](https://doi.org/10.2307/1971093), *On Boundaries of Complex Analytic Varieties, II*


### Plurisubharmonic Growth Weights and Taylor-Subtracted Distribution Extension on Half-Spaces

`PaperLib.Analysis.ExtensibleCurrent.GrowthWeightExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/GrowthWeightExtension.lean) · 3 public theorems · 7 definitions · 1,440 lines

This module constructs smooth strictly plurisubharmonic growth weights on the complex upper half-space `Ω = Complex.complexUpperHalfSpace n hn` (`{z ∈ ℂ^n | 0 < Im z_{n-1}}`) and proves that locally polynomially bounded `L²` functions on `Ω` admit continuous complex-linear global distribution extensions to `⊤ : Opens (EuclideanSpace ℂ (Fin n))` via radial localization and normal Taylor subtraction at the boundary hyperplane `{Im z_{n-1} = 0}`.

**Main declarations**

- `Complex.exists_psh_growth_weight_halfSpace`: for any nonnegative growth sequence `C : ℕ → ℝ` and boundary-order sequence `N : ℕ → ℕ`, constructs a smooth strictly plurisubharmonic weight `ρ(z) = ‖z‖² + exp(φ(‖z‖²)) · (4 + log(1 + (Im z_{n-1})⁻¹))` on `complexUpperHalfSpace n hn` that is `(q + 1)`-compound positive for every `q + 1 ≤ n`, dominates any `C¹` `(0, q + 1)`-form `v` obeying the prescribed radial/boundary growth bounds in `weightedCurvatureQuad ρ v * exp(-ρ)`, and obeys a local polynomial lower bound `c * (Im z_{n-1})^M ≤ exp(-ρ z)` on every ball `closedBall 0 R ∩ Ω`.
- `Complex.exists_global_dist_extension_of_local_poly_l2`: Taylor-subtracted global distribution extension for any `AEStronglyMeasurable` function `u : ℂ^n → ℂ` on `complexUpperHalfSpace n hn` such that `‖u z‖² * (Im z_{n-1})^M` is integrable on `closedBall 0 R ∩ Ω` for each `R ≥ 0`.
- `Complex.exists_global_dist_extension_of_weighted_l2_density`: combined corollary producing global distribution extensions for all components of a Dolbeault `(0, q)`-form `u` with integrable `weightedL2Density ρ u` on `complexUpperHalfSpace n hn` under a local polynomial lower bound on `exp(-ρ)`.

**Literature-linked results**

- *theorem, close match* — Plurisubharmonic growth-weight construction yielding global extension of half-space holomorphic functions and currents. (3 declarations; Hörmander 1965; Sambou 2002)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*


### Exact-Support `∂̄`-Resolution on the Closed Complex Upper Half-Space

`PaperLib.Analysis.ExtensibleCurrent.HalfSpaceDbar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/HalfSpaceDbar.lean) · 32 public theorems · 12 definitions · 1,365 lines

Geometry of the complex upper half-space `{z ∈ ℂ^n | 0 < Im z_{n-1}}`, its Levi-flatness and pseudoconvexity, exact-support compactly supported `∂̄`-resolution on its closure `{z ∈ ℂ^n | 0 ≤ Im z_{n-1}}` for Dolbeault `(0, q + 1)`-forms (and `(p, q + 1)`-forms) in the sharp degree range `q + 1 ≤ n - 1`, and the top-degree integral obstruction at `q = n`.

**Main declarations**

- **Half-space geometry & pseudoconvexity**: `Complex.complexUpperHalfSpace`, `Complex.complexClosedUpperHalfSpace`, `Complex.complexHalfSpaceBoundary`, `Complex.complexLowerHalfSpace`, `Complex.closure_complexUpperHalfSpace`, `Complex.interior_closure_complexUpperHalfSpace`, `Complex.frontier_complexUpperHalfSpace`, `Complex.compl_complexClosedUpperHalfSpace`, `Complex.convex_complexUpperHalfSpace`, `Complex.convex_complexClosedUpperHalfSpace`, `Complex.convex_complexLowerHalfSpace`, `Complex.not_isBounded_complexUpperHalfSpace`, `Complex.not_isBounded_complexLowerHalfSpace`, `Complex.leviForm_im_last_eq_zero`, `Complex.hasSmoothStrictlyPshExhaustion_complexUpperHalfSpace`, `Complex.isPseudoconvex_complexUpperHalfSpace`.
- **Exact-support `∂̄`-resolution**: `Complex.exists_closedHalfSpace_dbar_eq`, `Complex.exists_closedHalfSpace_biDbar_eq`.
- **Top-degree obstruction**: `Complex.topOrderEmb`, `Complex.dbar_top_eq_zero`, `Complex.integral_dbar_eq_zero_of_hasCompactSupport`, `Complex.integral_dbar_top_eq_zero_of_hasCompactSupport`, `Complex.exists_closedHalfSpace_dbar_closed_top_not_exact`.

**Literature-linked results**

- *theorem, close match* — Solvability of dbar for extensible currents supported on the complex half-space via weighted L^2 estimates. (32 declarations; Hörmander 1965; Shaw 1985; Harvey & Lawson 1975)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Shaw 1985](https://doi.org/10.1007/bf01394783), *L 2 estimates and existence theorems for the tangential Cauchy-Riemann complex*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*


### Bigraded Current Projections, Staircase Reduction, and Half-Space `∂∂̄`-Resolution

`PaperLib.Analysis.ExtensibleCurrent.HalfSpaceDdbar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/HalfSpaceDdbar.lean) · 14 public theorems · 0 definitions · 979 lines

This module develops bigraded projection identities for complex currents—including dimensional vanishing above the ambient complex dimension and commutation with `∂`, `∂̄`, and `d`—and applies them together with the half-space extensible de Rham and Dolbeault resolutions to prove the staircase bidegree reduction and the extensible `∂∂̄`-lemma on the complex upper half-space `ℍ_n = Complex.complexUpperHalfSpace n hn`, accompanied by a sharpness counterexample showing that off-diagonal components of an arbitrary `d`-primitive need not be `d`-closed.

**Main declarations**

- **Bigraded current projection & vanishing**: `Distribution.currentBidegreeProjCLM_eq_zero_of_lt`, `Distribution.IsCurrentBidim.add`, `Distribution.IsCurrentBidim.neg`, `Distribution.IsCurrentBidim.sub`, `Distribution.IsCurrentBidim.smul`, `Distribution.IsCurrentBidim.currentBidegreeProjCLM_eq_zero_of_ne`, `Distribution.currentDelCLM_currentBidegreeProjCLM_zero_left`, `Distribution.currentDbarCLM_currentBidegreeProjCLM_zero_right`, `Distribution.currentBidegreeProjCLM_currentDelCLM`, `Distribution.currentBidegreeProjCLM_currentDbarCLM`, `Distribution.currentBidegreeProjCLM_currentExtDerivCLM`.
- **Half-space staircase reduction & `∂∂̄`-resolution**: `Distribution.exists_extensible_bidegree_staircase_halfSpace`, `Distribution.exists_extensible_currentDel_currentDbar_eq_halfSpace`.
- **Off-diagonal non-closedness counterexample**: `Distribution.exists_extensible_primitive_offDiag_not_closed_halfSpace`.

**Literature-linked results**

- *theorem, close match* — ddbar-lemma solvability and bidegree decomposition for extensible currents on the complex upper half-space. (14 declarations; Hörmander 1965; Shaw 1985; Harvey & Lawson 1977)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Shaw 1985](https://doi.org/10.1007/bf01394783), *L 2 estimates and existence theorems for the tangential Cauchy-Riemann complex*; [Harvey & Lawson 1977](https://doi.org/10.2307/1971093), *On Boundaries of Complex Analytic Varieties, II*


### Extensible Dolbeault Cohomology and Half-Space `∂̄`- and `∂`-Resolutions

`PaperLib.Analysis.ExtensibleCurrent.HalfSpaceDolbeault` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/HalfSpaceDolbeault.lean) · 25 public theorems · 7 definitions · 613 lines

This module defines `∂̄`-closed and `∂`-closed complex currents, constructs the extensible Dolbeault cohomology `\check{H}^{p, q}(Ω)` on an open subset `Ω ⊆ EuclideanSpace ℂ (Fin n)`, proves vanishing of `\check{H}^{p, q}(Ω)` on the complex upper half-space `Ω = Complex.complexUpperHalfSpace n hn` for all `0 ≤ p ≤ n` and `1 ≤ q ≤ n` (together with the conjugate `∂`-resolution for `1 ≤ p ≤ n`, `0 ≤ q ≤ n`), and records both the sharp `q = 0` non-vanishing witness and negative closedness witnesses.

**Main declarations**

- **Closed currents and extensible Dolbeault cohomology**: `Distribution.IsDbarClosedCurrentDim`, `Distribution.IsDelClosedCurrentDim`, `Distribution.exists_not_isDbarClosedCurrentDim`, `Distribution.exists_not_isDelClosedCurrentDim`, `Distribution.extensibleDbarClosedSubmodule`, `Distribution.extensibleDbarExactSubmodule`, `Distribution.extensibleDbarExactSubmodule_le_closed`, `Distribution.ExtensibleDolbeaultCohomology`, `Distribution.subsingleton_extensibleDolbeaultCohomology_iff`.
- **Half-space extensible `∂̄`- and `∂`-resolutions**: `Distribution.exists_extensible_currentDbarCLM_eq_halfSpace`, `Distribution.exists_extensible_currentDelCLM_eq_halfSpace`, `Distribution.subsingleton_extensibleDolbeaultCohomology_halfSpace`.
- **Sharpness at `q = 0`**: `Distribution.exists_nonzero_dbarClosed_extensible_bidegree_zero_halfSpace`, `Distribution.nontrivial_extensibleDolbeaultCohomology_zero_halfSpace`.

**Literature-linked results**

- *theorem, close match* — Vanishing and non-vanishing criteria for half-space extensible Dolbeault cohomology. (25 declarations; Hörmander 1965; Shaw 1985; Harvey & Lawson 1977)

**Sources**: [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Shaw 1985](https://doi.org/10.1007/bf01394783), *L 2 estimates and existence theorems for the tangential Cauchy-Riemann complex*; [Harvey & Lawson 1977](https://doi.org/10.2307/1971093), *On Boundaries of Complex Analytic Varieties, II*


### Compactly Supported Poincaré Homotopy on Euclidean Half-Spaces

`PaperLib.Analysis.ExtensibleCurrent.HalfSpacePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/HalfSpacePoincare.lean) · 15 public theorems · 9 definitions · 721 lines

Inducting on dimension via `Distribution.productHomotopyCLM`, this module constructs the Bott–Tu compactly supported Poincaré homotopy operator `Distribution.compactPoincareHomotopyCLM` (and its complex-linear lift `Distribution.compactPoincareHomotopyCLMℂ`) on test differential forms over `EuclideanSpace ℝ (Fin m)`. It establishes:

- the degree-zero and intermediate-degree homotopy identities (`K (d φ) = φ` for `0`-forms and `d (K φ) + K (d φ) = φ` for `1 ≤ k + 1 ≤ n` on `ℝ^{n+1}`),
- preservation of topological support in the closed and open real upper half-spaces,
- the top-degree bump form `Distribution.topBumpForm` supported in `realUpperHalfSpace n` with integral `1` and top-degree homotopy formula `d (K φ) = φ - (∫ φ) ⊗ τ_{n+1}`,
- the sharp exact-support Poincaré lemma on `realClosedUpperHalfSpace n` in degrees `1 ≤ p ≤ n`, the top-degree zero-integral characterization at `p = n + 1`, and the nonzero-mean top-degree counterexample.

**Main declarations**

- `Distribution.compactPoincareHomotopyCLM`, `Distribution.compactPoincareHomotopyCLM_zero_dim`, `Distribution.compactPoincareHomotopyCLMℂ`, `Distribution.compactPoincareHomotopyCLMℂ_def`, `Distribution.compactPoincareHomotopyCLMℂ_apply`.
- `Distribution.compactPoincareHomotopyCLM_extDeriv_zero`, `Distribution.extDeriv_compactPoincareHomotopyCLM_add`, `Distribution.tsupport_compactPoincareHomotopyCLM_subset_closedUpperHalfSpace`, `Distribution.tsupport_compactPoincareHomotopyCLM_subset_upperHalfSpace`.
- `Distribution.topBumpForm`, `Distribution.tsupport_topBumpForm_subset_upperHalfSpace`, `Distribution.integral_topBumpForm_eq_one`, `Distribution.smulTopBumpForm`, `Distribution.smulTopBumpForm_apply`, `Distribution.extDeriv_compactPoincareHomotopyCLM_top`, `Distribution.extDeriv_compactPoincareHomotopyCLM_top_real`.
- `Distribution.exists_closedUpperHalfSpace_extDeriv_eq`, `Distribution.exists_closedUpperHalfSpace_top_extDeriv_eq_iff`, `Distribution.exists_closedUpperHalfSpace_top_not_extDeriv`.

**Literature-linked results**

- *theorem, close match* — Homotopy formula dH + Hd = Id preserving compact support in the closed upper half-space. (15 declarations; Sambou 2002; Harvey & Lawson 1975; Hörmander 1965)

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*


### Compactly Supported Newtonian Parametrix on Complex Euclidean Space

`PaperLib.Analysis.ExtensibleCurrent.NewtonianParametrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/NewtonianParametrix.lean) · 29 public theorems · 21 definitions · 1,462 lines

This module constructs the compactly supported Newtonian parametrix `E = χ · G` for the complex quarter-Laplacian `□₀ := ∑ j, ∂_{z_j} ∂_{\bar z_j} = Δ / 4` on `EuclideanSpace ℂ (Fin n)` for `1 ≤ n`, unifying the planar logarithmic fundamental solution (`n = 1`) and the higher-dimensional Newtonian fundamental solution (`n ≥ 2`).

**Main declarations**

- **Laplacian–Wirtinger bridge**: `Complex.laplacian_eq_four_mul_sum_wirtingerDeriv_conjWirtingerDeriv`.
- **Compactly supported Newtonian parametrix and smooth remainder**: `Complex.compactParametrixBump`, `Complex.compactParametrixKernel`, `Complex.compactParametrixKernel_neg`, `Complex.tsupport_compactParametrixKernel_subset`, `Complex.integrable_compactParametrixKernel`, `Complex.contDiffOn_compactParametrixKernel`, `Complex.exists_norm_iteratedFDeriv_compactParametrixKernel_le`, `Complex.compactParametrixRemainder`, `Complex.tsupport_compactParametrixRemainder_subset`.
- **Convolution operators on test functions and global scalar distributions**: `Complex.parametrixConvTestCLM`, `Complex.remainderConvTestCLM`, `Complex.testWirtingerDerivCLM`, `Complex.testConjWirtingerDerivCLM`, `Complex.sum_testWirtingerDeriv_conjWirtingerDeriv_parametrixConvTestCLM`, `Complex.parametrixConvDistCLM`, `Complex.remainderDistCLM`, `Complex.distWirtingerDerivCLM`, `Complex.distConjWirtingerDerivCLM`, `Complex.sum_distWirtingerDeriv_conjWirtingerDeriv_parametrixConvDistCLM`, `Complex.remainderDistCLM_eq_integral_smooth`.
- **Off-support smoothness and locally polynomial growth on the complex upper half-space**: `Complex.exists_smooth_polyGrowth_of_parametrixConvDist_vanish_on_halfSpace`.

**Literature-linked results**

- *theorem, close match* — Parametrix identity Laplacian(E_c * u) = u + R * u and compactly supported smoothing estimates. (29 declarations; Hörmander 1965; Sambou 2002)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*


### Real Half-Space Geometry and One-Step Bott–Tu Product Homotopy

`PaperLib.Analysis.ExtensibleCurrent.ProductHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ExtensibleCurrent/ProductHomotopy.lean) · 46 public theorems · 26 definitions · 1,240 lines

This module develops two foundational ingredients for the compactly supported Poincaré homotopy on Euclidean half-spaces:

1. **Real upper half-space geometry** on `EuclideanSpace ℝ (Fin (n + 1))`: the open upper half-space `realUpperHalfSpace n = {x | 0 < x_n}`, its closure `realClosedUpperHalfSpace n`, boundary hyperplane `realHalfSpaceBoundary n`, open lower half-space `realLowerHalfSpace n`, their topological closure/interior/frontier/convexity/unboundedness properties, and non-vacuity witnesses.
2. **One-step Bott–Tu fiber-integration and homotopy operators** on test differential forms over a product `E × ℝ`: fiber integration `fiberIntCLM`, vertical bump-wedge lift `wedgeBumpCLM` using a normalized smooth bump `verticalBump` supported in `(1, 2)`, and the compactly supported upward cylinder homotopy `productHomotopyCLM` satisfying `d (H η) + H (d η) = η - e_* (π_* η)`, `H (d φ) = φ` in degree `0`, `ℂ`-linearity on `ℂ`-valued forms, and preservation of support in `E × [0, ∞)` and `E × (0, ∞)`.

**Main declarations**

- **Half-space geometry**: `Distribution.realUpperHalfSpace`, `Distribution.realClosedUpperHalfSpace`, `Distribution.realHalfSpaceBoundary`, `Distribution.realLowerHalfSpace`, `Distribution.closure_realUpperHalfSpace`, `Distribution.interior_realClosedUpperHalfSpace`, `Distribution.frontier_realUpperHalfSpace`, `Distribution.compl_realClosedUpperHalfSpace`, `Distribution.convex_realUpperHalfSpace`, `Distribution.not_isBounded_realUpperHalfSpace`, `Distribution.exists_mem_and_notMem_realUpperHalfSpace`.
- **Vertical bump**: `Distribution.verticalBump`, `Distribution.tsupport_verticalBump_subset_Ioo`, `Distribution.integral_verticalBump`, `Distribution.contDiff_verticalBump`, `Distribution.hasCompactSupport_verticalBump`.
- **Product-fiber operators & homotopy**: `Distribution.contractInlCLM`, `Distribution.wedgeDtLeftCLM`, `Distribution.fiberIntCLM`, `Distribution.wedgeBumpCLM`, `Distribution.productHomotopyCLM`, `Distribution.extDerivCLM_fiberIntCLM_add`, `Distribution.fiberIntCLM_extDerivCLM_zero`, `Distribution.extDerivCLM_wedgeBumpCLM`, `Distribution.productHomotopyCLM_extDerivCLM_zero`, `Distribution.extDerivCLM_productHomotopyCLM_add`, `Distribution.tsupport_productHomotopyCLM_subset_Ici`, `Distribution.tsupport_productHomotopyCLM_subset_Ioi`.

**Literature-linked results**

- *theorem, close match* — Support control and cochain homotopy identities for fiber-integrated half-space extension maps. (46 declarations; Sambou 2002; Harvey & Lawson 1975; Harvey & Lawson 1974)

**Sources**: [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Sambou 2002](https://doi.org/10.1002/1522-2616(200202)235:1<179::aid-mana179>3.0.co;2-8), *Résolution du d-bar pour les Courants Prolongeables*; [Harvey & Lawson 1975](https://doi.org/10.2307/1971032), *On Boundaries of Complex Analytic Varieties, I*; [Harvey & Lawson 1974](https://doi.org/10.1090/s0002-9904-1974-13409-9), *Boundaries of complex analytic varieties*


