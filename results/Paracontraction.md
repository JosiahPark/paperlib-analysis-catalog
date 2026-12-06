# Paracontraction

Area `PaperLib.Analysis.Paracontraction` of DeepMind's PaperLib: 1 modules, 38 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Paracontraction` | 38 | Paracontracting Operators and Unions of Nonexpansive Maps |

### Paracontracting Operators and Unions of Nonexpansive Maps

`PaperLib.Analysis.Paracontraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Paracontraction.lean) · 38 public theorems · 6 definitions · 564 lines

This module develops paracontracting operators on pseudometric and normed spaces, upper semicontinuous finite-set selector maps, finite unions of operators and their common and weak fixed-point sets, Krasnoselskii--Mann set-valued updates, and uniform strict descent on compact subsets:

- Paracontracting operators (`IsParacontractingOn`): maps $T : X \to X$ satisfying $\mathrm{dist}(z, T(x)) \le \mathrm{dist}(z, x)$ for all $z \in C \cap \mathrm{Fix}(T)$ and $x \in C$, and strictly $\mathrm{dist}(z, T(y)) < \mathrm{dist}(z, y)$ whenever $y \in C \setminus \mathrm{Fix}(T)$. Includes bridges from Krasnoselskii averages of nonexpansive operators in real inner product spaces and from contractions, as well as the closedness and uniform ball compactness consequences of bounded compactness.
- Upper semicontinuous finite-set selectors (`IsSelectorUpperSemicontinuousOn`) and set-valued unions (`unionOperator`, `commonFixedPointsOn`, `unionFixedPointsOn`, `krasnoselskiiAvgSet`).
- Quantitative uniform strict descent on compact subsets (`exists_pos_dist_le_sub_of_isCompact`) together with finite-exceedance to asymptotic-zero helpers (`encard_setOf_le_of_forall_card_filter_range_le`, `tendsto_zero_of_forall_pos_encard_le`).
- Positive, negative, and sharpness witnesses separating paracontractions from general nonexpansive operators.

**Main declarations**

- `IsParacontractingOn`, `isParacontractingOn_def`, `isParacontractingOn_iff`, `IsParacontractingOn.dist_le`, `IsParacontractingOn.dist_lt`, `isParacontractingOn_id`, `IsParacontractingOn.mono`, `IsParacontractingOn.isQuasiNonexpansiveOn`, `IsNonexpansiveOn.isParacontractingOn_krasnoselskiiAvg`, `ContractingWith.isParacontractingOn`
- `isClosed_of_forall_isCompact_closedBall_inter`, `isCompact_closedBall_inter_of_forall`
- `IsSelectorUpperSemicontinuousOn`, `isSelectorUpperSemicontinuousOn_def`, `isSelectorUpperSemicontinuousOn_iff`, `isSelectorUpperSemicontinuousOn_const`, `IsSelectorUpperSemicontinuousOn.eventually_subset`
- `unionOperator`, `unionOperator_def`, `mem_unionOperator_iff`, `unionOperator_eq_image`
- `commonFixedPointsOn`, `commonFixedPointsOn_def`, `mem_commonFixedPointsOn_iff`, `commonFixedPointsOn_subset`, `commonFixedPointsOn_eq_iInter_fixedPointsOn`
- `unionFixedPointsOn`, `unionFixedPointsOn_def`, `mem_unionFixedPointsOn_iff`, `unionFixedPointsOn_subset`, `commonFixedPointsOn_subset_unionFixedPointsOn`
- `krasnoselskiiAvgSet`, `krasnoselskiiAvgSet_def`, `mem_krasnoselskiiAvgSet_iff`, `krasnoselskiiAvgSet_eq_image`, `krasnoselskiiAvgSet_subset_of_convex`, `iterate_krasnoselskiiAvgSet_mem`
- `exists_pos_dist_le_sub_of_isCompact`, `encard_setOf_le_of_forall_card_filter_range_le`, `tendsto_zero_of_forall_pos_encard_le`
- `isParacontractingOn_half_smul`, `not_isParacontractingOn_neg_univ`, `exists_isNonexpansiveOn_and_not_isParacontractingOn`, `not_exists_pos_dist_le_sub_neg_id`

**Literature-linked results**

- *theorem, close match* — Formalized theorems in Paracontraction. (25 declarations; Elsner, Koltracht & Neumann 1992; Censor & Reich 1996)
- *theorem, close match* — Formalized theorems in Paracontraction. (13 declarations; Elsner, Koltracht & Neumann 1992; Censor & Reich 1996)

**Sources**: [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Elsner, Koltracht & Neumann 1992](https://doi.org/10.1007/bf01396232), *Convergence of sequential and asynchronous nonlinear paracontractions*; [Censor & Reich 1996](https://doi.org/10.1080/02331939608844225), *Iterations of paracontractions and firmaly nonexpansive operators with applications to feasibility and optimization*


