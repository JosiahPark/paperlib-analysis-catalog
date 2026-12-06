# Semicharacter Laplace

Area `PaperLib.Analysis.SemicharacterLaplace` of DeepMind's PaperLib: 1 modules, 51 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SemicharacterLaplace` | 51 | Semicharacter Laplace Transforms and Inversion on Discrete and Open-Compact Semilattices |

### Semicharacter Laplace Transforms and Inversion on Discrete and Open-Compact Semilattices

`PaperLib.Analysis.SemicharacterLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemicharacterLaplace.lean) · 51 public theorems · 7 definitions · 1,044 lines

This module develops the general theory of the Laplace transform of Borel measures on monoids and topological semilattices via bounded complex semicharacters (`Semicharacter`), together with inversion formulas in both the discrete and open-compact hit-and-miss settings:

- **Measure Laplace transform (`measureLaplaceTransform`)**: defines `measureLaplaceTransform μ ψ = ∫ g, ψ g ∂μ` for a Borel measure `μ` and `ψ : Semicharacter S`, with integrability criteria for finite measures and indicator evaluation formulas.
- **Open-compact semicharacters and Borel measurability**: lifts support indicator semicharacters to `TopologicalSpace.WithHitMiss (SetSemilattice S)`, proves that every semicharacter on an open-compact set semilattice has an open support set and equals its support indicator semicharacter (`TopologicalSpace.WithHitMiss.eq_supportIndicatorSemichar`), and establishes Borel measurability (`TopologicalSpace.WithHitMiss.measurable_semicharacter`).
- **Discrete weighted semilattice measures and discrete Laplace inversion**: constructs the summable set-ring `discreteSummableRing S Φ` and atomic measure `discreteWeightMeasure S Φ`, evaluates the Laplace transform on finite sets, proves the discrete Laplace inversion theorem (`discrete_laplace_inversion`), and derives the hereditary function Laplace transform and its inversion (`functionLaplaceTransform_inversion`), including $C^*$-algebra-valued local Hamiltonians on $\mathbb{Z}^n$ (`functionLaplaceTransform_lattice_inversion`).
- **Topological hit-and-miss Laplace inversion and regular measure uniqueness**: establishes the iterated difference-operator inversion formula (`topological_laplace_inversion`) for finite Borel measures on `WithHitMiss (SetSemilattice S)` and proves that regular Borel measures are uniquely determined by their values on the hit-and-miss basis (`measure_eq_of_hitMissSet_eq`) and (when finite) by their Laplace transforms (`measure_eq_of_laplaceTransform_eq`).

**Main declarations**

- `measureLaplaceTransform`, `measureLaplaceTransform_def`, `measureLaplaceTransform_apply`, `IntegrableSemicharacter`, `integrable_semicharacter_of_isFiniteMeasure`, `measureLaplaceTransform_eq_of_eq_indicator`, `integrable_indicator_one_iff`.
- `TopologicalSpace.WithHitMiss.supportIndicatorSemichar`, `TopologicalSpace.WithHitMiss.supportIndicatorSemichar_apply`, `TopologicalSpace.WithHitMiss.supportSet`, `TopologicalSpace.WithHitMiss.isOpen_supportSet`, `TopologicalSpace.WithHitMiss.eq_supportIndicatorSemichar`, `TopologicalSpace.WithHitMiss.isOpen_subset_setOf`, `TopologicalSpace.WithHitMiss.continuous_supportIndicatorSemichar_of_isClopen`, `TopologicalSpace.WithHitMiss.measurable_supportIndicatorSemichar`, `TopologicalSpace.WithHitMiss.measurable_semicharacter`, `TopologicalSpace.WithHitMiss.measureLaplaceTransform_supportIndicatorSemichar`.
- `discreteSummableRing`, `discreteWeightMeasure`, `discreteWeightMeasure_apply`, `discreteWeightMeasure_real_of_mem_ring`, `measureLaplaceTransform_discreteWeightMeasure`, `discrete_laplace_inversion`, `discrete_laplace_inversion_finset`, `functionLaplaceTransform`, `functionLaplaceTransform_inversion`, `functionLaplaceTransform_lattice_inversion`.
- `topological_laplace_inversion`, `topological_laplace_inversion_real`, `measure_eq_of_hitMissSet_eq`, `measure_eq_of_laplaceTransform_eq`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in SemicharacterLaplace. (25 declarations; Berg, Christensen & Ressel 1976)
- *theorem, close match* — Formalized theorems in SemicharacterLaplace. (25 declarations; Berg, Christensen & Ressel 1976)
- *theorem, close match* — Formalized theorems in SemicharacterLaplace. (1 declaration; Berg, Christensen & Ressel 1976)

**Sources**: [Berg, Christensen & Ressel 1984](https://doi.org/10.1007/978-1-4612-1128-0), *Harmonic Analysis on Semigroups*; [Berg, Christensen & Ressel 1976](https://doi.org/10.1007/bf01360957), *Positive definite functions on Abelian semigroups*


