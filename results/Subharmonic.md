# Subharmonic

Area `PaperLib.Analysis.Subharmonic` of DeepMind's PaperLib: 3 modules, 124 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/MaximumPrinciple` | 30 | Subharmonic Functions: Closure, Maximum Principles, Hadamard Convexity, and $C^2$ Characterization |
| `Core/MeanValue` | 46 | Subharmonic Functions: Extended-Real Averages and Spherical/Ball Mean-Value Characterization |
| `StieltjesBernsteinInvInterop/StieltjesTransformBernsteinInversionConeBridge` | 48 | Convex Cone Closure, Curvature Subharmonicity, and Inversion Bridge for Stieltjes Transforms |

### Subharmonic Functions: Closure, Maximum Principles, Hadamard Convexity, and $C^2$ Characterization

`PaperLib.Analysis.Subharmonic.Core.MaximumPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subharmonic/Core/MaximumPrinciple.lean) · 30 public theorems · 5 definitions · 1,451 lines

Core structural theorems for upper-semicontinuous $[-\infty, \infty)$-valued subharmonic functions on finite-dimensional real inner product spaces, proved entirely under standard Lean axioms.

**Main declarations and source correspondence**

- Closure (`\label{subhmp:sec-closure}`): `IsSubharmonicOn.const_mul`, `IsSubharmonicOn.add`, `isSubharmonicOn_finset_sum`, `IsSubharmonicOn.sup`, `IsSubharmonicOn.max`, `isSubharmonicOn_finset_sup`, `convexERealExt`, `IsSubharmonicOn.comp_convexOn_monotone`, `isSubharmonicOn_iInf_of_antitone`, `uscReg`, `upperSemicontinuousOn_uscReg`, `isSubharmonicOn_uscReg_iSup`.
- Maximum principles (`\label{subhmp:sec-max-principle}`): `weakMaximumPrinciple`, `subharmonic_strongMaximumPrinciple`.
- Monotonicity and Hadamard convexity (`\label{subhmp:sec-hadamard}`): `sphereMean_mono`, `ballMean_le_sphereMean`, `ballMean_mono`, `fundamentalRadialScale`, `strictMonoOn_fundamentalRadialScale`, `sphereMean_hadamard_convex`, `ballMean_monotone_and_logRadiusConvex`.
- Exact $C^2$ characterization (`\label{subhmp:sec-c2}`): `c2_isSubharmonic_iff_laplacian_nonneg`.
- Non-vacuity witnesses (`\label{subhmp:sec-witnesses}`): `isSubharmonicOn_max_inner_zero`, `c2_norm_sq_laplacian_witness`, `strongMaximumPrinciple_const_witness`, `uscReg_dirac_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subharmonic / Core / MaximumPrinciple. (30 declarations; Littman 1959; Riihentaus 2001; Li & Schoen 1984)

**Sources**: [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Littman 1959](https://doi.org/10.1512/iumj.1959.8.58048), *A Strong Maximum Principle for Weakly L-Subharmonic Functions*; [Riihentaus 2001](https://doi.org/10.1016/s0723-0869(01)80029-3), *A generalized mean value inequality for subharmonic functions*; [Li & Schoen 1984](https://doi.org/10.1007/bf02392380), *Lp and mean value properties of subharmonic functions on Riemannian manifolds*


### Subharmonic Functions: Extended-Real Averages and Spherical/Ball Mean-Value Characterization

`PaperLib.Analysis.Subharmonic.Core.MeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subharmonic/Core/MeanValue.lean) · 46 public theorems · 6 definitions · 1,381 lines

Foundational theory of extended-real averages, spherical and ball means, and upper-semicontinuous $[-\infty, \infty)$-valued subharmonic functions on finite-dimensional real inner product spaces, proved entirely under standard Lean axioms.

**Main declarations**

- `Subharmonic.erealAverage`, `Subharmonic.ballMeasure`, `Subharmonic.sphereMean`, `Subharmonic.ballMean`, `Subharmonic.radialUnitMeasure`: extended-real averages, spherical and ball means, deficit-integral formulas, Bochner bridges, monotone convergence, reverse Fatou, and Tonelli exchange.
- `Subharmonic.IsSubharmonicOn`, `Subharmonic.isSubharmonicOn_iff`, `Subharmonic.IsSubharmonicOn.mono`, `Subharmonic.IsSubharmonicOn.le_ballMean`, `Subharmonic.isSubharmonicOn_iff_ballMean`, `Subharmonic.isSubharmonicOn_coe_iff_tauCeti`: subharmonicity via spherical and ball sub-mean-value inequalities, Baire continuous-majorant representation, and equivalence with `TauCeti.SubharmonicOn` for continuous functions.
- Non-vacuity witnesses: `Subharmonic.isSubharmonicOn_norm_sq`, `Subharmonic.zero_lt_sphereMean_norm_sq`, `Subharmonic.not_isSubharmonicOn_neg_norm_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subharmonic / Core / MeanValue. (46 declarations; Li & Schoen 1984; Riihentaus 2001; Stoll 2016)

**Sources**: [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Li & Schoen 1984](https://doi.org/10.1007/bf02392380), *Lp and mean value properties of subharmonic functions on Riemannian manifolds*; [Riihentaus 2001](https://doi.org/10.1016/s0723-0869(01)80029-3), *A generalized mean value inequality for subharmonic functions*; [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*


### Convex Cone Closure, Curvature Subharmonicity, and Inversion Bridge for Stieltjes Transforms

`PaperLib.Analysis.Subharmonic.StieltjesBernsteinInvInterop.StieltjesTransformBernsteinInversionConeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Subharmonic/StieltjesBernsteinInvInterop/StieltjesTransformBernsteinInversionConeBridge.lean) · 48 public theorems · 0 definitions · 1,019 lines

This module establishes the interoperability bridge connecting Stieltjes representations (`TauCeti.RepresentsStieltjes`), Stieltjes--Bernstein transforms (`TauCeti.stieltjesBernsteinTransform`), logarithmic convexity and concavity (`Convex.LogConvexOn`, `Convex.LogConcaveOn`), one-dimensional subharmonicity (`TauCeti.SubharmonicOn`), and Stieltjes measure inversion (`MeasureTheory.Measure.stieltjesInversion`).

**Main results**

- **Weight API and convex cone closure**: `stieltjesWeight_zero`, `stieltjesWeight_pos`, `stieltjesWeight_nonneg`, `stieltjesWeight_le_one`, `stieltjesWeight_antitone`, `representsStieltjes_zero`, `representsStieltjes_convexCone_closure`, `representsStieltjes_finset_conicalSum`, `isStieltjesFunction_convexCone_closure`, `isCompleteBernsteinFunction_convexCone_closure`, `representsStieltjes_eq_stieltjesBernsteinTransform_div`, and `representsStieltjes_stieltjesBernsteinTransform_div`.
- **Derivative calculus and Cauchy--Schwarz curvature**: `representsStieltjes_contDiffOn`, `representsStieltjes_hasDerivAt`, `representsStieltjes_deriv_eq`, `representsStieltjes_hasDerivAt_deriv`, `representsStieltjes_iteratedDeriv_two_eq`, `integral_inv_add_sq_le_mul`, `representsStieltjes_two_mul_deriv_sq_le`, and `representsStieltjes_deriv_sq_le_mul_iteratedDeriv_two`.
- **Logarithmic convexity and subharmonicity**: `representsStieltjes_logConvexOn` (unconditional via an additive shift `f + ε` and `Convex.logConvexOn_of_tendsto`), `isStieltjesFunction_logConvexOn`, `representsStieltjes_pos_of_ne_zero`, `representsStieltjes_pos_of_data_ne_zero`, `representsStieltjes_convexOn_log`, `representsStieltjes_laplacian_log_nonneg`, `representsStieltjes_log_subharmonicOn`, and `isStieltjesFunction_log_subharmonicOn`.
- **Stieltjes--Bernstein transforms**: `stieltjesBernsteinTransform_contDiffOn`, `stieltjesBernsteinTransform_iteratedDeriv_two_eq`, `stieltjesBernsteinTransform_secondDeriv_nonpos`, `stieltjesBernsteinTransform_logConvex_nonneg` (showing that `t ↦ stieltjesBernsteinTransform μ a b t / t` is log-convex on `(0, ∞)` and the transform is nonnegative on `[0, ∞)`), `stieltjesBernsteinTransform_logConcaveOn`, `stieltjesBernsteinTransform_inv_logConvexOn`, `stieltjesBernsteinTransform_laplacian_neg_log_nonneg`, and `stieltjesBernsteinTransform_neg_log_subharmonicOn`.
- **Inversion idempotence and reciprocity**: `compl_singleton_zero_eq_Ioi_nnreal`, `stieltjesInversion_idempotent_onIoi_simp`, `stieltjesInversion_restrict_Ioi`, `representsStieltjes_dualInversion_reciprocity`, `stieltjesBernsteinTransform_dualInversion_eq_mul_comp_inv`, `stieltjesBernsteinTransform_stieltjesInversion_stieltjesInversion`, `stieltjesBernsteinTransform_stieltjesInversion_stieltjesInversion_eq_restrict`, `representsCompleteBernstein_dualInversion`, and `representsCompleteBernstein_dualInversion_iff`.
- **Non-vacuity and sharpness witnesses**: `stieltjesCone_dirac_subharmonic_witness`, `stieltjesInversion_atom_zero_sharpness_witness`, and `stieltjesBernsteinTransform_not_logConvexOn_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for Subharmonic / StieltjesBernsteinInvInterop / StieltjesTransformBernsteinInversionConeBridge. (48 declarations; Schoenberg 1938; Widder 1938; Sumner 1949; Geronimo & Hill 2003)

**Sources**: [Doetsch 1974](https://doi.org/10.1007/978-3-642-65690-3), *Introduction to the Theory and Application of the Laplace Transformation*; [Schiff 1999](https://doi.org/10.1007/978-0-387-22757-3), *The Laplace Transform*; [Schoenberg 1938](https://doi.org/10.2307/1968466), *Metric Spaces and Completely Monotone Functions*; [Widder 1938](https://doi.org/10.1090/s0002-9947-1938-1501933-2), *The Stieltjes transform*; [Sumner 1949](https://doi.org/10.1090/s0002-9904-1949-09194-2), *An inversion formula for the generalized Stieltjes transform*; [Geronimo & Hill 2003](https://doi.org/10.1016/s0021-9045(02)00042-4), *Necessary and sufficient condition that the limit of Stieltjes transforms is a Stieltjes transform*; [Nussbaum 1955](https://doi.org/10.1215/s0012-7094-55-02263-8), *The Hausdorff-Bernstein-Widder theorem for semi-groups in locally compact Abelian groups*


