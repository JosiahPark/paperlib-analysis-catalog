# Riemann Stieltjes

Area `PaperLib.Analysis.RiemannStieltjes` of DeepMind's PaperLib: 2 modules, 178 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 128 | One-Dimensional Riemann–Stieltjes and Darboux–Stieltjes Integration: Refinements and Algebra |
| `Integrability` | 50 | Riemann–Darboux Equivalence, Continuous and Step Integrands, and Jump Sharpness |

### One-Dimensional Riemann–Stieltjes and Darboux–Stieltjes Integration: Refinements and Algebra

`PaperLib.Analysis.RiemannStieltjes.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RiemannStieltjes/Basic.lean) · 128 public theorems · 13 definitions · 1,293 lines

Flags: 3 formalization caveats

This module develops subdivision refinements, tagged Riemann–Stieltjes sums, lower and upper Darboux–Stieltjes sums, monotone refinement sandwiching, refinement-directed Riemann–Stieltjes integrability, lower and upper Darboux–Stieltjes integrals, uniqueness, congruence, and complete bilinear algebra in both the integrand `f` and the integrator `g` on compact intervals `[a, b]`.

**Main declarations**

- `IntervalSubdivision.IsRefinement`, `IntervalSubdivision.refine`, `IntervalSubdivision.isRefinement_refine_left`, `IntervalSubdivision.isRefinement_refine_right`: the node-inclusion refinement preorder on `IntervalSubdivision a b` and the canonical node-union common refinement.
- `IntervalSubdivision.IsTag`, `IntervalSubdivision.taggedStieltjesSum`, `IntervalSubdivision.lowerStieltjesSum`, `IntervalSubdivision.upperStieltjesSum`: cell tags `ξ k ∈ [P.pts k.castSucc, P.pts k.succ]`, tagged Riemann–Stieltjes sums, and lower and upper Darboux–Stieltjes sums, together with cell-image boundedness guards, Darboux sandwiching, monotonicity of lower and upper sums under refinement (`IsRefinement.lowerStieltjesSum_le`, `IsRefinement.upperStieltjesSum_le`), and `lowerStieltjesSum_le_upperStieltjesSum_any`.
- `MeasureTheory.IsBoundedOnIcc`, `MeasureTheory.HasRiemannStieltjesIntegral`, `MeasureTheory.RiemannStieltjesIntegrableOn`, `MeasureTheory.riemannStieltjesIntegral`, `MeasureTheory.lowerRiemannStieltjesIntegral`, `MeasureTheory.upperRiemannStieltjesIntegral`: boundedness on `[a, b]`, refinement-filter Riemann–Stieltjes integrability and integral value, lower and upper Darboux–Stieltjes integrals, uniqueness (`MeasureTheory.HasRiemannStieltjesIntegral.unique`), `MeasureTheory.lowerRiemannStieltjesIntegral_le_upperRiemannStieltjesIntegral`, elementary evaluations, congruence on `[a, b]`, and bilinear algebra in `(f, g)`.

**Literature-linked results**

- *theorem, close match* — Common refinement existence, monotonicity of Darboux-Stieltjes sums under refinement, uniqueness, additivity, and interval splitting. (128 declarations; Hildebrandt 1938; Hewitt 1960)

**Sources**: [Carter & van Brunt 2000](https://doi.org/10.1007/978-1-4612-1174-7), *The Lebesgue-Stieltjes Integral*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hildebrandt 1938](https://doi.org/10.1080/00029890.1938.11990804), *Definitions of Stieltjes Integrals of the Riemann Type*; [Hewitt 1960](https://doi.org/10.1080/00029890.1960.11989522), *Integration by Parts for Stieltjes Integrals*


### Riemann–Darboux Equivalence, Continuous and Step Integrands, and Jump Sharpness

`PaperLib.Analysis.RiemannStieltjes.Integrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RiemannStieltjes/Integrability.lean) · 50 public theorems · 1 definitions · 1,360 lines

This module establishes the equivalence between refinement-directed Riemann–Stieltjes integrability and Rudin's Darboux–Stieltjes upper-and-lower sum criterion for monotone nondecreasing integrators on `[a, b]`, together with order monotonicity, uniform-norm bounds, Chasles interval additivity, integrability of continuous functions, exact evaluation of half-open and closed interval indicators at continuity points, density of the common continuity locus of finitely many monotone functions, simultaneous nonnegative step-function sandwiching, and the counterexample at a shared jump discontinuity.

**Main declarations**

- `lowerRiemannStieltjesIntegral_eq_upper_of_darboux`, `hasRiemannStieltjesIntegral_of_darboux`, `RiemannStieltjesIntegrableOn.exists_subdivision_upper_sub_lower_lt`, `riemannStieltjesIntegrableOn_iff_darboux`, `riemannStieltjesIntegrableOn_iff_lower_eq_upper`, `RiemannStieltjesIntegrableOn.riemannStieltjesIntegral_eq_lower`, `RiemannStieltjesIntegrableOn.riemannStieltjesIntegral_eq_upper`, `RiemannStieltjesIntegrableOn.lowerStieltjesSum_le_riemannStieltjesIntegral`, `RiemannStieltjesIntegrableOn.riemannStieltjesIntegral_le_upperStieltjesSum`: Riemann–Darboux equivalence and Darboux sandwich bounds on `riemannStieltjesIntegral`.
- `riemannStieltjesIntegral_nonneg`, `riemannStieltjesIntegral_mono`, `abs_riemannStieltjesIntegral_le`, `IntervalSubdivision.append`, `riemannStieltjesIntegrableOn_iff_split`, `riemannStieltjesIntegral_add_adjacent`: positivity, order monotonicity, supremum bound, subdivision concatenation, and Chasles interval additivity.
- `ContinuousOn.riemannStieltjesIntegrableOn_of_monotoneOn`, `Continuous.riemannStieltjesIntegrableOn_of_monotone`: Riemann–Stieltjes integrability of continuous functions against monotone integrators.
- `hasRiemannStieltjesIntegral_indicator_Ico_left`, `riemannStieltjesIntegral_indicator_Ico_left`, `hasRiemannStieltjesIntegral_indicator_Ico`, `riemannStieltjesIntegral_indicator_Ico`, `hasRiemannStieltjesIntegral_indicator_singleton_right`, `riemannStieltjesIntegral_indicator_singleton_right`, `hasRiemannStieltjesIntegral_indicator_Icc_right`, `riemannStieltjesIntegral_indicator_Icc_right`: integrability and exact integrals of half-open, singleton, and closed interval indicators at relative continuity points of `g`.
- `countable_compl_iInter_continuousAt_of_monotone`, `dense_iInter_continuousAt_of_monotone`, `IntervalSubdivision.exists_mesh_le_continuousAt`, `hasRiemannStieltjesIntegral_step_Ico_add_singleton`, `exists_subdivision_step_sandwich_of_continuousOn`, `exists_step_sandwich_of_continuousOn`: countability of the joint discontinuity locus, density of common continuity points for finitely many monotone functions, strict small-mesh subdivisions at common continuity nodes, and simultaneous nonnegative step-function sandwiching.
- `lowerStieltjesSum_indicator_Ici_half`, `upperStieltjesSum_indicator_Ici_half`, `lowerRiemannStieltjesIntegral_indicator_Ici_half`, `upperRiemannStieltjesIntegral_indicator_Ici_half`, `not_riemannStieltjesIntegrableOn_indicator_Ici_half`: persistent unit Darboux gap and non-integrability of `1_{[1/2, ∞)}` against itself on `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Equivalence of refinement-directed Riemann-Stieltjes integrability with Darboux upper-lower criterion, uniform norm bounds, and common-jump nonintegrability. (50 declarations; Hildebrandt 1938; Schramm 1985)

**Sources**: [Carter & van Brunt 2000](https://doi.org/10.1007/978-1-4612-1174-7), *The Lebesgue-Stieltjes Integral*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hildebrandt 1938](https://doi.org/10.1080/00029890.1938.11990804), *Definitions of Stieltjes Integrals of the Riemann Type*; [Schramm 1985](https://doi.org/10.1090/s0002-9947-1985-0766206-3), *Functions of Φ-bounded variation and Riemann-Stieltjes integration*


