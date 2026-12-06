# Infty Projection

Area `PaperLib.Analysis.InftyProjection` of DeepMind's PaperLib: 1 modules, 34 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InftyProjection` | 34 | Finite $\ell_\infty$ Operators, Projection Constants, and Small-Projection Rigidity |

### Finite $\ell_\infty$ Operators, Projection Constants, and Small-Projection Rigidity

`PaperLib.Analysis.InftyProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/InftyProjection.lean) · 34 public theorems · 4 definitions · 1,130 lines

Flags: states conjecture(s)

This module develops theory for operators on finite-dimensional supremum spaces $\ell_\infty^n(\mathbb{K}) = \mathrm{PiLp}\;\infty\;(\mathrm{fun}\;\_ \mapsto \mathbb{K})$, exact finite-dimensional projection constant attainment and evaluations, finite-dimensional $\ell_\infty^N$ approximation via dual-sphere nets, and the canonical open conjecture bounding the Banach--Mazur distance to $\ell_\infty^m(\mathbb{R})$ under $\lambda(E) < 4/3$.

**Main declarations**

- **Matrix representation and exact $\ell_\infty$ operator norm** (`ContinuousLinearMap`):
- `ContinuousLinearMap.toPiLpTopMatrix`, `ContinuousLinearMap.toPiLpTopMatrix_def`, `ContinuousLinearMap.toPiLpTopMatrix_apply`, `ContinuousLinearMap.apply_eq_sum_toPiLpTopMatrix`, `ContinuousLinearMap.toPiLpTopMatrix_id`, `ContinuousLinearMap.toPiLpTopMatrix_comp`, `ContinuousLinearMap.ofPiLpTopMatrix`, `ContinuousLinearMap.ofPiLpTopMatrix_def`, `ContinuousLinearMap.ofPiLpTopMatrix_apply`, `ContinuousLinearMap.toPiLpTopMatrix_ofPiLpTopMatrix`, `ContinuousLinearMap.ofPiLpTopMatrix_toPiLpTopMatrix`: canonical matrix representation of operators between finite $\ell_\infty$ spaces.
- `ContinuousLinearMap.opNorm_piLp_top_le_iff`, `ContinuousLinearMap.sum_norm_toPiLpTopMatrix_le_opNorm`, `ContinuousLinearMap.opNorm_piLp_top_eq_sup'`: exact row-$\ell_1$-sum characterization of the operator norm on finite $\ell_\infty$ spaces.
- **Projection constant identities and attainment** (`Submodule`, `NormedSpace`):
- `Submodule.projectionConstant_eq_relativeProjectionConstant_piLp_top`: $\lambda_{\mathbb{K}}(V) = \lambda_{\mathbb{K}}(V, \ell_\infty(\iota, \mathbb{K}))$ for every subspace $V \subseteq \ell_\infty(\iota, \mathbb{K})$.
- `Submodule.relativeProjectionConstant_lt_top`, `Submodule.exists_retraction_enorm_eq_relativeProjectionConstant`, `Submodule.exists_retraction_norm_eq_relativeProjectionConstant`, `Submodule.exists_proj_piLp_top_norm_eq_projectionConstant`: finiteness and compactness attainment of minimal-norm retractions and projections in finite dimensions over $\mathbb{R}$ or $\mathbb{C}$.
- `NormedSpace.projectionConstant_le_banachMazurDist_piLp_top`, `NormedSpace.projectionConstant_toReal_le_banachMazurDist_piLp_top`: $\lambda_{\mathbb{K}}(E) \le d_{\mathrm{BM}}(E, \ell_\infty^m(\mathbb{K}))$ for every finite-dimensional normed space $E$ of dimension $m$.
- `NormedSpace.nonempty_linearIsometryEquiv_piLp_top_of_finrank_eq_one`, `NormedSpace.banachMazurDist_piLp_top_of_finrank_eq_one`: exact one-dimensional classification and Banach--Mazur distance `1`.
- **Finite-dimensional $\ell_\infty^N$ approximation and canonical open conjecture** (`NormedSpace`):
- `NormedSpace.exists_submodule_piLp_top_banachMazurDist_lt`: $(1 + \varepsilon)$-isometric embedding of any finite-dimensional real normed space into $\ell_\infty^N(\mathbb{R})$ via a finite net on the dual unit sphere.
- `NormedSpace.SmallProjectionPiLpTopBMConjecture`, `NormedSpace.smallProjectionPiLpTopBMConjecture_def`, `NormedSpace.smallProjectionPiLpTopBMConjecture_iff`, `NormedSpace.smallProjectionPiLpTopBMConjecture_iff_forall_finiteDimensional`, `NormedSpace.banachMazurDist_piLp_top_le_of_smallProjectionPiLpTopBMConjecture`, `NormedSpace.banachMazurDist_piLp_top_le_of_finrank_eq_one`: canonical open conjecture for $\lambda(V) < 4/3$, its equivalence for general finite-dimensional real spaces, conditional deduction, and unconditional $1$-dimensional case.
- **Concrete witnesses** (`ContinuousLinearMap`, `NormedSpace`):
- `ContinuousLinearMap.opNorm_piLp_top_hadamard_fin2`, `ContinuousLinearMap.opNorm_piLp_top_shear_fin2`, `NormedSpace.projectionConstant_top_piLp_top_fin_two`, `NormedSpace.banachMazurDist_top_piLp_top_fin_two`, `NormedSpace.zeroSumHyperplanePiLpTop`, `NormedSpace.instNontrivialZeroSumHyperplanePiLpTop`, `NormedSpace.projectionConstant_zeroSumHyperplanePiLpTop`: positive contraction, non-contraction, $\lambda = 1$ planar subspace, and exact $\lambda = 4/3$ zero-sum hyperplane boundary witness in $\ell_\infty^3(\mathbb{R})$.

**Literature-linked results**

- *conjecture, close match* — States the open small-projection Banach-Mazur conjecture: SmallProjectionPiLpTopBMConjecture. (1 declaration; König, Lewis & Lin 1983; König & Tomczak-Jaegermann 1990)
- *theorem, close match* — Formalized theorems in InftyProjection. (25 declarations; Isbell & Semadeni 1963; König, Lewis & Lin 1983)
- *theorem, close match* — Formalized theorems in InftyProjection. (9 declarations; Isbell & Semadeni 1963; König, Lewis & Lin 1983)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [König, Lewis & Lin 1983](https://doi.org/10.4064/sm-75-3-341-358), *Finite dimensional projection constants*; [König & Tomczak-Jaegermann 1990](https://doi.org/10.1090/s0002-9947-1990-0968885-6), *Bounds for projection constants and 1-summing norms*; [Isbell & Semadeni 1963](https://doi.org/10.1090/s0002-9947-1963-0146649-7), *Projection constants and spaces of continuous functions*


