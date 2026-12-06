# Harmonic

Area `PaperLib.Analysis.Harmonic` of DeepMind's PaperLib: 22 modules, 483 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DistributionalSubharmonic` | 49 | Distributional Subharmonic Functions and $C^2$/Convexity Bridges |
| `DyadicCarleson/Defs` | 23 | Dyadic Carleson Packing Sequences and Basic Calculus |
| `DyadicCarleson/Embedding` | 4 | Dyadic Superlevel Packing, Sharp Doob Inequality, and Carleson Embedding |
| `GradientDistance` | 16 | Interior Gradient-to-Boundary-Distance Estimates for Bounded Harmonic Functions |
| `HardyAtom/Duality` | 23 | Atomic–BMO Oscillation Duality and Converse Seminorm Recovery |
| `IsolatedSingularity` | 9 | Isolated Singularities of Harmonic Functions and Bôcher's Decomposition |
| `KelvinTransform` | 33 | The Kelvin Transform, Conformal Laplacian Covariance, and Harmonic Liouville Rigidity |
| `Muckenhoupt/Defs` | 33 | Muckenhoupt `A₁` and `Aₚ` Characteristics and Weight Classes |
| `Muckenhoupt/Hierarchy` | 33 | Basic Properties, Conjugate Duality, Monotonicity, and Jones Factorization for Muckenhoupt Weights |
| `Muckenhoupt/PowerWeights` | 17 | Power Weights on the Real Line and Nontriviality Witnesses |
| `Muckenhoupt/RubioDeFrancia` | 7 | Rubio de Francia Neumann Iteration Algorithm |
| `PoissonGradient` | 0 | Compatibility Forwarding Shim: Interior Poisson Gradient Estimates |
| `Polyharmonic` | 67 | Polyharmonic Functions and Iterated Laplacians |
| `Polyharmonic/MeanValue` | 12 | Solid Mean-Value Characterization of Polyharmonic Functions |
| `Polyharmonic/Pizzetti` | 16 | Solid Pizzetti Expansion for Polyharmonic Functions |
| `Polyharmonic/VandermondeWeights` | 33 | Polyharmonic Mean-Value Vandermonde Matrix and Weights |
| `PolyharmonicRadial` | 14 | Iterated Laplacians of Radial Inverse-Power Profiles |
| `RieszBernstein` | 6 | Fejér–Riesz Trigonometric Interpolation and Multivariate Riesz–Bernstein Inequality |
| `RieszBernsteinCore1` | 33 | Fejér–Riesz Trigonometric Interpolation and Multivariate Riesz–Bernstein Inequality |
| `RieszKernelDecay` | 15 | Exterior Riesz–Kernel Convolution Decay and Integrability |
| `SchwarzLemma` | 14 | The Multidimensional Harmonic Schwarz Lemma |
| `SubMeanValue` | 26 | Fefferman–Stein $L^p$ Sub-Mean-Value Inequality and Radial Polar Disintegration |

### Distributional Subharmonic Functions and $C^2$/Convexity Bridges

`PaperLib.Analysis.Harmonic.DistributionalSubharmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/DistributionalSubharmonic.lean) · 49 public theorems · 3 definitions · 1,489 lines

This module develops distributionally subharmonic functions on open subsets of a finite-dimensional real inner product space $E$ with respect to an additive Haar measure $\mu$, and establishes the bridges connecting distributional subharmonicity, classical $C^2$ subharmonicity ($\Delta u \ge 0$), convexity, and continuous subharmonicity (`TauCeti.SubharmonicOn`).

**Main declarations**

- `InnerProductSpace.DistributionalSubharmonicOn` (with `_def`, `.mono`, `.congr_ae`, `.add`, `.const_smul`, `weaklyHarmonicOn_iff_distributionalSubharmonicOn_and_neg`): distributional subharmonicity via nonnegative test functions in $\mathcal{D}(\Omega, \mathbb{R})$.
- `ContDiffOn.distributionalSubharmonicOn_iff_laplacian_nonneg`, `ContDiffOn.convexOn_iff_forall_fderiv_fderiv_nonneg`, `ContDiffOn.laplacian_nonneg_of_convexOn`: $C^2$ Laplacian and Hessian bridges.
- `TauCeti.SubharmonicOn.le_average_toSphere`, `TauCeti.SubharmonicOn.le_setAverage_ball`, `ContDiffOn.subharmonicOn_iff_laplacian_nonneg`: full sphere and ball sub-mean-value inequalities and $C^2$ equivalence.
- `InnerProductSpace.subharmonicOn_iff_distributionalSubharmonicOn`, `ConvexOn.distributionalSubharmonicOn`: equivalence of continuous and distributional subharmonicity, and distributional subharmonicity of arbitrary convex functions.
- `InnerProductSpace.radialMollifier`, `TauCeti.SubharmonicOn.exists_smooth_subharmonic_approx`: radial smooth mollification and uniform approximation from above by smooth subharmonic functions.
- Planar witnesses on $\mathbb{R}^2$: quadratic convex $\|x\|^2$, non-smooth convex $\|x\|$, and non-convex subharmonic $\max(x_0^2 - x_1^2, 0)$.

**Literature-linked results**

- *theorem, close match* — Establishes equivalence between distributional subharmonicity, spherical/ball mean-value subharmonicity, smooth Laplacian non-negativity, convexity, and mollified smooth subharmonic approximation. (49 declarations; Greene & Wu 1979; Rosay & Rudin 1989; Bliedtner & Hansen 1986; Kellogg 1967)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Radó 1937](https://doi.org/10.1007/978-3-662-34476-7), *Subharmonic Functions*; [Greene & Wu 1979](https://doi.org/10.24033/asens.1361), *C∞ approximations of convex, subharmonic, and plurisubharmonic functions*; [Bliedtner & Hansen 1986](https://doi.org/10.1007/978-3-642-71131-2), *Potential Theory*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Rosay & Rudin 1989](https://doi.org/10.1307/mmj/1029003884), *A maximum principle for sums of subharmonic functions, and the convexity of level sets*


### Dyadic Carleson Packing Sequences and Basic Calculus

`PaperLib.Analysis.Harmonic.DyadicCarleson.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/DyadicCarleson/Defs.lean) · 23 public theorems · 3 definitions · 310 lines

This module defines the dyadic Carleson constant `MeasureTheory.dyadicCarlesonConst` and the finite Carleson packing predicates `MeasureTheory.IsDyadicCarlesonSeqWith` and `MeasureTheory.IsDyadicCarlesonSeq` over standard Euclidean dyadic cubes `TauCeti.dyadicCube` in `ι → ℝ`. It develops the basic calculus of Carleson constants (cube-packing characterization, monotonicity, subadditivity, nonnegative scalar homogeneity), exact evaluations on Kronecker single-cube and single-scale volume sequences, divergence of nonzero constant sequences, and positive and negative examples on `Fin 1 → ℝ`.

**Main declarations**

- `MeasureTheory.instDecidableSubsetDyadicCube`: classical decidability of dyadic cube inclusion.
- `MeasureTheory.dyadicCarlesonConst`, `MeasureTheory.dyadicCarlesonConst_def`, `MeasureTheory.tsum_ite_subset_dyadicCube_le`, `MeasureTheory.dyadicCarlesonConst_le_iff`: the dyadic Carleson constant `‖λ‖_𝒞 ∈ ℝ≥0∞` and its packing bound characterization.
- `MeasureTheory.IsDyadicCarlesonSeqWith`, `MeasureTheory.isDyadicCarlesonSeqWith_iff`, `MeasureTheory.IsDyadicCarlesonSeq`, `MeasureTheory.isDyadicCarlesonSeq_def`, `MeasureTheory.isDyadicCarlesonSeq_iff`: finite Carleson packing predicates and cone closure (`mono`, `add`, `smul`).
- `MeasureTheory.dyadicCarlesonConst_single`, `MeasureTheory.dyadicCarlesonConst_single_volume`, `MeasureTheory.dyadicCarlesonConst_ite_eq_scale_volume`, `MeasureTheory.dyadicCarlesonConst_const_eq_top`: exact single-cube, single-scale, and constant evaluations.
- `MeasureTheory.exists_isDyadicCarlesonSeq_fin_one`, `MeasureTheory.exists_not_isDyadicCarlesonSeq_fin_one`: positive and negative examples on `Fin 1 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proves scaling, subadditivity, monotonicity, single-cube norms, and separation examples for dyadic Carleson sequences. (23 declarations; Fefferman & Stein 1972; Arcozzi, Rochberg & Sawyer 2008)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Böttcher & Karlovich 1997](https://doi.org/10.1007/978-3-0348-8922-3), *Carleson Curves, Muckenhoupt Weights, and Toeplitz Operators*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*


### Dyadic Superlevel Packing, Sharp Doob Inequality, and Carleson Embedding

`PaperLib.Analysis.Harmonic.DyadicCarleson.Embedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/DyadicCarleson/Embedding.lean) · 4 public theorems · 1 definitions · 435 lines

This module establishes the disjoint dyadic superlevel packing bound, the unconditional maximal `Lᵖ` Carleson control (`1 ≤ p`), the sharp dimension-free strong-type `(p, p)` dyadic Doob maximal inequality (`1 < p`) with constant `(p / (p - 1)) ^ p`, and the sharp `Lᵖ` dyadic Carleson embedding theorem via Calderón–Zygmund superlevel decompositions and layer-cake integration.

**Main declarations**

- `MeasureTheory.tsum_ite_lt_setLAverage_le_dyadicCarlesonConst_mul_volume`: disjoint dyadic superlevel packing inequality bounding `∑_{⨍_Q ‖f‖ₑ > t} λ_Q` by `dyadicCarlesonConst lam * volume {x | t < TauCeti.dyadicMaximalFunction f x}`.
- `MeasureTheory.tsum_mul_setLAverage_rpow_le_dyadicCarlesonConst_mul_lintegral`: unconditional maximal `Lᵖ` Carleson control (`1 ≤ p`, without measurability or integrability hypotheses).
- `MeasureTheory.lintegral_rpow_dyadicMaximalFunction_le`: sharp dimension-free strong-type `(p, p)` dyadic Doob maximal inequality (`1 < p`) with constant `(p / (p - 1)) ^ p`.
- `MeasureTheory.tsum_mul_setLAverage_rpow_le_lintegral`: sharp `Lᵖ` dyadic Carleson embedding theorem (`1 < p`).

**Literature-linked results**

- *theorem, close match* — Proves level-set packing and the discrete Lp dyadic Carleson embedding theorem controlled by the dyadic Hardy–Littlewood maximal function. (4 declarations; Fefferman & Stein 1972; Arcozzi, Rochberg & Sawyer 2008; Coifman & Fefferman 1974)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Böttcher & Karlovich 1997](https://doi.org/10.1007/978-3-0348-8922-3), *Carleson Curves, Muckenhoupt Weights, and Toeplitz Operators*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Interior Gradient-to-Boundary-Distance Estimates for Bounded Harmonic Functions

`PaperLib.Analysis.Harmonic.GradientDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/GradientDistance.lean) · 16 public theorems · 0 definitions · 420 lines

This module derives quantitative interior gradient and Fr\'echet-derivative estimates on open balls and arbitrary open domains from the multidimensional harmonic Schwarz lemma (`PaperLib.Analysis.Harmonic.SchwarzLemma`), following standard translation and rescaling arguments (cf. Axler--Bourdon--Ramey, Theorem 6.26).

**Main declarations**

- `Metric.infDist_frontier_pos_of_isOpen`: positivity of `Metric.infDist x (frontier D)` for $x \in D$ when $D$ is open and `frontier D` is nonempty.
- `Metric.ball_infDist_frontier_subset_of_isOpen`: containment `Metric.ball x (Metric.infDist x (frontier D)) ⊆ D` for any open set $D$ in a real normed space and any $x \in D$.
- `InnerProductSpace.HarmonicOnNhd.norm_fderiv_le_of_ball`, `InnerProductSpace.HarmonicOnNhd.abs_fderiv_le_of_ball`, `InnerProductSpace.HarmonicOnNhd.norm_gradient_le_of_ball`: interior derivative and gradient estimates on `Metric.ball x R`.
- `InnerProductSpace.HarmonicOnNhd.norm_fderiv_le_mul_div_infDist_frontier`, `InnerProductSpace.HarmonicOnNhd.abs_fderiv_le_mul_div_infDist_frontier`, `InnerProductSpace.HarmonicOnNhd.norm_gradient_le_mul_div_infDist_frontier`: gradient-to-boundary- distance estimates on arbitrary open domains $D$ with nonempty frontier.
- `InnerProductSpace.HarmonicOnNhd.fderiv_eq_zero_of_univ_bdd`, `InnerProductSpace.HarmonicOnNhd.norm_gradient_eq_zero_of_univ_bdd`: vanishing of the derivative and gradient for bounded entire harmonic functions ($D = \mathrm{univ}$).
- `InnerProductSpace.HarmonicOnNhd.tendsto_norm_fderiv_zero_atTop_infDist_frontier`, `InnerProductSpace.HarmonicOnNhd.tendsto_norm_gradient_zero_atTop_infDist_frontier`, `InnerProductSpace.HarmonicOnNhd.tendsto_norm_fderiv_infDist_frontier`, `InnerProductSpace.HarmonicOnNhd.tendsto_norm_gradient_infDist_frontier`: quantitative $\varepsilon$--$R$ and `Filter.Tendsto` asymptotic decay of derivatives and gradients as boundary distance tends to infinity.
- `InnerProductSpace.exists_mem_ball_infDist_frontier_pos`, `InnerProductSpace.exists_harmonicOnNhd_univ_gradient_ne_zero`: concrete planar boundary-distance and unboundedness-necessity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves interior gradient bounds for harmonic functions inversely proportional to distance to the boundary, together with Liouville decay and boundedness consequences. (16 declarations; Han & Lin 2000; Kellogg 1967; Kalaj & Vuorinen 2011)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Kalaj & Vuorinen 2011](https://doi.org/10.1090/s0002-9939-2011-10914-6), *On harmonic functions and the Schwarz lemma*


### Atomic–BMO Oscillation Duality and Converse Seminorm Recovery

`PaperLib.Analysis.Harmonic.HardyAtom.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/HardyAtom/Duality.lean) · 23 public theorems · 1 definitions · 656 lines

Flags: 1 formalization caveat

This module establishes the oscillation pairing duality between real-variable `(1, q)`-atoms (`MeasureTheory.IsHardyAtomOn`, `MeasureTheory.IsHardyAtom`) and functions of bounded mean oscillation (`TauCeti.bmoSeminorm`, `TauCeti.MemBMO`):

1. **Sharp `(1, ∞)`-atom pairing**: global integrability of `x ↦ a x • f x`, additive constant invariance, and `‖∫ x, a x • f x ∂μ‖ₑ ≤ TauCeti.bmoSeminorm f μ` on general pseudometric measure spaces.
2. **Euclidean `(1, q)`-atom pairing (`1 < q < ∞`)**: uniform dimension-and-exponent pairing bound `‖∫ x, a x • f x ∂μ‖ₑ ≤ C * TauCeti.bmoSeminorm f μ` against additive Haar measures on `EuclideanSpace ℝ (Fin n)` via Hölder's inequality and the `L^p` John–Nirenberg oscillation estimate.
3. **Converse recovery and atomic BMO characterization**: the explicit centered sign test atom `MeasureTheory.oscillationSignAtom` recovering half the ball oscillation on every open ball, yielding the two-sided Fefferman–Stein seminorm equivalence `⨆_a ‖∫ a f‖ₑ ≤ ‖f‖_{BMO} ≤ 2 ⨆_a ‖∫ a f‖ₑ` and the atomic characterization of `TauCeti.MemBMO`.

**Main declarations**

- `MeasureTheory.IsHardyAtomOn.integrable_smul_of_top`, `MeasureTheory.IsHardyAtom.integral_smul_add_const`, `MeasureTheory.IsHardyAtom.integral_smul_sub_const`, `MeasureTheory.IsHardyAtomOn.enorm_integral_smul_le_setLAverage`, `MeasureTheory.IsHardyAtom.enorm_integral_smul_le_bmoSeminorm`, `MeasureTheory.IsHardyAtom.enorm_integral_smul_le_bmoSeminorm_of_memBMO`: oscillation pairing bounds for `(1, ∞)`-atoms against `TauCeti.bmoSeminorm` and `TauCeti.MemBMO`.
- `MeasureTheory.exists_enorm_integral_smul_le_mul_bmoSeminorm`: Euclidean `(1, q)`-atom pairing bound (`1 < q < ∞`) via John–Nirenberg.
- `MeasureTheory.oscillationSignAtom`, `MeasureTheory.isHardyAtomOn_oscillationSignAtom`, `MeasureTheory.integral_oscillationSignAtom_mul`, `MeasureTheory.setLAverage_enorm_sub_setAverage_eq_two_mul_oscillationSignAtom`, `MeasureTheory.setLAverage_enorm_sub_setAverage_le_of_hardyAtom_top_le`, `MeasureTheory.bmoSeminorm_le_two_mul_iSup_hardyAtom_top`, `MeasureTheory.bmoSeminorm_le_of_hardyAtom_top_le`, `MeasureTheory.bmoSeminorm_equiv_iSup_hardyAtom_top`, `MeasureTheory.bmoSeminorm_equiv_iSup_hardyAtom_top_of_locallyIntegrable`, `MeasureTheory.memBMO_iff_locallyIntegrable_and_exists_hardyAtom_top_le`, `MeasureTheory.memBMO_iff_locallyIntegrable_and_exists_hardyAtom_top_le_of_ball`: explicit centered sign test atom, converse BMO bound, two-sided `⨆` seminorm equivalence, and atomic BMO characterization.

**Literature-linked results**

- *theorem, exact match* — Proves the atomic H1–BMO duality theorem identifying the BMO seminorm up to a factor of two with the supremum over ball Hardy atom pairings. (22 declarations; Fefferman & Stein 1972; Coifman & Fefferman 1974; Weisz 1994)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Strömberg & Torchinsky 1989](https://doi.org/10.1007/bfb0091154), *Weighted Hardy Spaces*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Weisz 1994](https://doi.org/10.1007/bfb0073448), *Martingale Hardy Spaces and their Applications in Fourier Analysis*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*


### Isolated Singularities of Harmonic Functions and Bôcher's Decomposition

`PaperLib.Analysis.Harmonic.IsolatedSingularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/IsolatedSingularity.lean) · 9 public theorems · 0 definitions · 924 lines

On a finite-dimensional real inner product space $E$ of dimension $n = \dim_{\mathbb{R}} E \ge 3$, the radial fundamental solution $x \mapsto \|x - c\|^{2 - n}$ of the Laplace operator governs the local behavior of real-valued harmonic functions near an isolated singularity $c \in E$:

1. **Removable singularity theorem**: if $u : E \to \mathbb{R}$ is harmonic on $B(c, r) \setminus \{c\}$ ($r > 0$) and $u(x) = o(\|x - c\|^{2 - n})$ as $x \to c$ ($x \neq c$) — in particular if $u$ is locally $O(1)$ near $c$ or bounded on $B(c, r) \setminus \{c\}$ — then $u$ extends uniquely to a harmonic function $H$ on $B(c, r)$.
2. **Bôcher's theorem**: if $u : E \to \mathbb{R}$ is harmonic and nonnegative (or bounded below) on $B(c, r) \setminus \{c\}$ ($r > 0$, $\dim_{\mathbb{R}} E \ge 3$), then there exist a unique $a \ge 0$ and a unique $H : E \to \mathbb{R}$ harmonic on $B(c, r)$ such that $u(x) = a \|x - c\|^{2 - n} + H(x)$ on $B(c, r) \setminus \{c\}$, proved via the Kelvin transform, radial barriers, spherical Harnack estimates, Newtonian potentials, and Liouville rigidity.
3. **Sharpness witnesses**: $x \mapsto \|x\|^{-1}$ on $B(0, 1) \setminus \{0\} \subset \mathbb{R}^3$ has $a = 1 > 0$ and no harmonic extension across $0$, while $x \mapsto -\log \|x\|$ on $B(0, 1) \setminus \{0\} \subset \mathbb{R}^2$ witnesses dimensional sharpness of $n \ge 3$.

**Main declarations**

- `InnerProductSpace.HarmonicOnNhd.eqOn_ball_of_eqOn_diff_singleton`, `InnerProductSpace.HarmonicOnNhd.eq_and_eqOn_of_bocher_decomposition`: uniqueness of harmonic extensions and Bôcher decompositions across an isolated singularity.
- `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isLittleO_norm_rpow`, `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isBigO_one`, `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isBounded`: removable singularity theorems under $o(\|x - c\|^{2 - n})$, local $O(1)$, and uniform boundedness.
- `InnerProductSpace.HarmonicOnNhd.exists_bocher_decomposition_of_nonneg`, `InnerProductSpace.HarmonicOnNhd.exists_bocher_decomposition_of_bddBelow`: Bôcher's theorem.
- `InnerProductSpace.exists_pos_harmonicOnNhd_punctured_ball_not_bddAbove`, `InnerProductSpace.exists_pos_harmonicOnNhd_punctured_ball_finrank_two`: sharpness witnesses.
- S. Axler, P. Bourdon, and W. Ramey, *Harmonic Function Theory*, 2nd ed., GTM 137, Springer, 2001, Chapters 2–3; (`\label{sec:harm-isol}`):
- `\label{prop:harm-isol-uniqueness}`: `InnerProductSpace.HarmonicOnNhd.eqOn_ball_of_eqOn_diff_singleton`, `InnerProductSpace.HarmonicOnNhd.eq_and_eqOn_of_bocher_decomposition`.
- `\label{thm:harm-isol-removable}`: `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isLittleO_norm_rpow`, `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isBigO_one`, `InnerProductSpace.HarmonicOnNhd.exists_harmonicOnNhd_ball_of_isBounded`.
- `\label{thm:harm-isol-bocher}`: `InnerProductSpace.HarmonicOnNhd.exists_bocher_decomposition_of_nonneg`, `InnerProductSpace.HarmonicOnNhd.exists_bocher_decomposition_of_bddBelow`.
- `\label{rem:harm-isol-sharpness}`: `InnerProductSpace.exists_pos_harmonicOnNhd_punctured_ball_not_bddAbove`, `InnerProductSpace.exists_pos_harmonicOnNhd_punctured_ball_finrank_two`.

**Literature-linked results**

- *theorem, close match* — Proves removable-singularity criteria under boundedness or fundamental-solution growth and establishes Bôcher's decomposition for harmonic functions bounded below on punctured balls. (9 declarations; Carleson 1963; Gardiner 1991; Landkof 1972)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Carleson 1963](https://doi.org/10.7146/math.scand.a-10667), *Removable Singularities of Continuous Harmonic Functions in Rm*; [Gardiner 1991](https://doi.org/10.2140/pjm.1991.147.71), *Removable singularities for subharmonic functions*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*


### The Kelvin Transform, Conformal Laplacian Covariance, and Harmonic Liouville Rigidity

`PaperLib.Analysis.Harmonic.KelvinTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/KelvinTransform.lean) · 33 public theorems · 1 definitions · 830 lines

Flags: 1 formalization caveat

In dimension $n = \dim_{\mathbb{R}} E$, precomposing a function $u : E \to F$ with unit-sphere inversion $\iota(x) = \|x\|^{-2} x$ does not commute with the Euclidean Laplacian when $n \neq 2$: conformal rescaling stretches metric lengths by $\|x\|^{-2}$ while the trace of the Hessian acquires a first-order radial drift proportional to $n - 2$. Multiplying by the Newtonian factor $\|x\|^{2 - n}$ produces the **Kelvin transform** $\mathcal{K}[u](x) = \|x\|^{2 - n} \bullet u(\iota(x)) \quad (x \neq 0), \qquad \mathcal{K}[u](0) = 0,$ whose first-order gradient cross-term cancels the Laplacian drift of $\iota$ identically across every finite dimension. Consequently $\Delta(\mathcal{K}[u])(x) = \|x\|^{-(n + 2)} \bullet (\Delta u)(\iota(x))$ for every Banach-valued $C^2$ map near $\iota(x)$, turning exterior harmonic problems on $\{y \in E : R < \|y\|\}$ into punctured interior harmonic problems on $B(0, R^{-1}) \setminus \{0\}$.

**Main declarations**

- `InnerProductSpace.kelvinTransform`: unit-sphere Kelvin transform of a map $u : E \to F$, defined by $\|x\|^{2 - \dim_{\mathbb{R}} E} \bullet u(\iota(x))$ for $x \neq 0$ and $0$ at the origin.
- `InnerProductSpace.kelvinTransform_def`, `InnerProductSpace.kelvinTransform_zero`, `InnerProductSpace.kelvinTransform_of_ne_zero`, `InnerProductSpace.kelvinTransform_eq_smul_inv_norm_sq`: evaluation and radial inversion formulas.
- `InnerProductSpace.kelvinTransform_add`, `InnerProductSpace.kelvinTransform_sub`, `InnerProductSpace.kelvinTransform_neg`, `InnerProductSpace.kelvinTransform_smul`, `InnerProductSpace.kelvinTransform_comp_CLM`, `InnerProductSpace.kelvinTransform_of_norm_eq_one`, `InnerProductSpace.eqOn_kelvinTransform_sphere`: algebraic linearity, continuous linear map commutation, and fixed boundary values on the unit sphere.
- `InnerProductSpace.kelvinTransform_kelvinTransform_of_ne_zero`, `InnerProductSpace.eqOn_kelvinTransform_kelvinTransform_compl_zero`, `InnerProductSpace.kelvinTransform_const_of_ne_zero`, `InnerProductSpace.kelvinTransform_norm_rpow_two_sub_finrank_smul_of_ne_zero`, `InnerProductSpace.kelvinTransform_comp_linearIsometryEquiv`: involutivity on $E \setminus \{0\}$, constant-to-Newtonian-power duality, and orthogonal equivariance.
- `InnerProductSpace.ContDiffAt.kelvinTransform`, `InnerProductSpace.ContDiffAt.laplacian_kelvinTransform`: smoothness preservation and the exact conformal Laplacian identity $\Delta(\mathcal{K}[u])(x) = \|x\|^{-(n + 2)} \bullet (\Delta u)(\iota(x))$ away from the origin.
- `InnerProductSpace.harmonicAt_kelvinTransform_iff`, `InnerProductSpace.harmonicOnNhd_kelvinTransform_iff_image`, `InnerProductSpace.harmonicOnNhd_exterior_iff_kelvinTransform_punctured_ball`: pointwise, punctured-set, and exterior-to-punctured-ball harmonicity equivalences.
- `InnerProductSpace.exists_nonconst_harmonicOnNhd_kelvinTransform_compl_zero`, `InnerProductSpace.exists_contDiff_not_harmonicAt_and_not_harmonicAt_kelvinTransform`: three-dimensional positive and negative non-vacuity witnesses for punctured harmonicity and the Kelvin transform.
- `InnerProductSpace.HarmonicOnNhd.eq_of_forall_pos_exists_norm_le_mul_norm`, `InnerProductSpace.HarmonicOnNhd.eq_of_isLittleO_norm`, `InnerProductSpace.HarmonicOnNhd.eq_of_norm_le_const`, `InnerProductSpace.HarmonicOnNhd.eq_of_isBounded_range`: sublinear and bounded Banach-valued harmonic Liouville theorems.
- `InnerProductSpace.HarmonicOnNhd.eq_of_bddBelow`, `InnerProductSpace.HarmonicOnNhd.eq_of_bddAbove`: one-sided real-valued harmonic Liouville / Picard theorems.
- `InnerProductSpace.HarmonicOnNhd.eq_add_fderiv_zero_of_norm_le_add_mul`: affine classification of entire normed-space-valued harmonic maps of at most linear growth.

**Literature-linked results**

- *theorem, close match* — Establishes linearity, involution, conformal-symmetry, Laplacian transformation, harmonicity preservation, exterior-to-punctured-ball duality, and Liouville rigidity for the Kelvin transform. (33 declarations; Dassios 2009; Bogdan & Żak 2006; Landkof 1972; Ransford 1995)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Dassios 2009](https://doi.org/10.1093/imamat/hxn027), *The Kelvin transformation in potential theory and Stokes flow*; [Bogdan & Żak 2006](https://doi.org/10.1007/s10959-006-0003-8), *On Kelvin Transformation*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*


### Muckenhoupt `A₁` and `Aₚ` Characteristics and Weight Classes

`PaperLib.Analysis.Harmonic.Muckenhoupt.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Muckenhoupt/Defs.lean) · 33 public theorems · 6 definitions · 366 lines

This module defines the Muckenhoupt $A_1$ and $A_p$ ($1 < p < \infty$) characteristics and weight classes on pseudometric measure spaces, together with their essential-infimum and almost-everywhere congruence API.

**Main declarations**

- `MeasureTheory.muckenhouptA1Char`, `MeasureTheory.muckenhouptA1Char_eq_iSup_essInf`, `MeasureTheory.muckenhouptA1Char_le_iff_essInf`, `MeasureTheory.muckenhouptA1Char_le_iff`, `MeasureTheory.muckenhouptA1Char_congr_ae`: Muckenhoupt $A_1$ characteristic and essential-infimum representation.
- `MeasureTheory.IsMuckenhouptA1With`, `MeasureTheory.isMuckenhouptA1With_iff_muckenhouptA1Char_le`, `MeasureTheory.IsMuckenhouptA1`, `MeasureTheory.isMuckenhouptA1_iff_muckenhouptA1Char_lt_top`: quantitative and qualitative $A_1$ weight predicates.
- `MeasureTheory.muckenhouptApChar`, `MeasureTheory.muckenhouptApChar_le_iff`, `MeasureTheory.mul_setLAverage_rpow_le_muckenhouptApChar`, `MeasureTheory.muckenhouptApChar_congr_ae`: Muckenhoupt $A_p$ characteristic and pairing bounds.
- `MeasureTheory.IsMuckenhouptApWith`, `MeasureTheory.IsMuckenhouptAp`, `MeasureTheory.isMuckenhouptAp_iff_exists_isMuckenhouptApWith`: quantitative and qualitative $A_p$ weight predicates.

**Literature-linked results**

- *theorem, close match* — Establishes supremum-essential-infimum and Lp average characterizations together with almost-everywhere invariance of Muckenhoupt A1 and Ap weights. (33 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974; Christ & Fefferman 1983)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Christ & Fefferman 1983](https://doi.org/10.1090/s0002-9939-1983-0684636-9), *A note on weighted norm inequalities for the Hardy-Littlewood maximal operator*


### Basic Properties, Conjugate Duality, Monotonicity, and Jones Factorization for Muckenhoupt Weights

`PaperLib.Analysis.Harmonic.Muckenhoupt.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Muckenhoupt/Hierarchy.lean) · 33 public theorems · 0 definitions · 568 lines

This module establishes the foundational properties and structural hierarchy of Muckenhoupt $A_1$ and $A_p$ ($1 < p < \infty$) weights on pseudometric measure spaces: the sharp lower bound by $1$, positive homothety invariance, constant weights, exact Hölder conjugate $A_p$–$A_{p'}$ duality, the quantitative embedding $A_1 \subseteq A_p$, exponent monotonicity $A_p \subseteq A_q$ ($p \le q$), and directional Jones factorization $w_1 w_2^{1 - p} \in A_p$.

**Main declarations**

- `MeasureTheory.one_le_muckenhouptApChar`, `MeasureTheory.IsMuckenhouptApWith.one_le`, `MeasureTheory.IsMuckenhouptA1With.one_le`, `MeasureTheory.one_le_muckenhouptA1Char`: sharp lower bound by $1$ on spaces admitting a ball of finite positive measure.
- `MeasureTheory.muckenhouptA1Char_const_mul`, `MeasureTheory.muckenhouptApChar_const_mul`, `MeasureTheory.isMuckenhouptA1With_const_mul_iff`, `MeasureTheory.isMuckenhouptA1_const_mul_iff`, `MeasureTheory.isMuckenhouptApWith_const_mul_iff`, `MeasureTheory.isMuckenhouptAp_const_mul_iff`: positive homothety invariance.
- `MeasureTheory.isMuckenhouptA1With_const`, `MeasureTheory.isMuckenhouptA1_const`, `MeasureTheory.muckenhouptA1Char_const_eq_one`, `MeasureTheory.isMuckenhouptApWith_const`, `MeasureTheory.isMuckenhouptAp_const`, `MeasureTheory.muckenhouptApChar_const_eq_one`: constant-weight membership and exact unit characteristic.
- `MeasureTheory.ae_rpow_neg_one_div_sub_pos_lt_top`, `MeasureTheory.muckenhouptApChar_dual_of_holderConjugate`, `MeasureTheory.muckenhouptApChar_div_sub_dual`, `MeasureTheory.isMuckenhouptAp_iff_dual_of_holderConjugate`, `MeasureTheory.isMuckenhouptAp_iff_div_sub_dual`: Hölder conjugate $A_p$–$A_q$ duality.
- `MeasureTheory.IsMuckenhouptA1With.muckenhouptApChar_le`, `MeasureTheory.muckenhouptApChar_le_muckenhouptA1Char`, `MeasureTheory.IsMuckenhouptA1With.isMuckenhouptApWith`, `MeasureTheory.IsMuckenhouptA1.isMuckenhouptAp`: quantitative embedding $A_1 \subseteq A_p$.
- `MeasureTheory.muckenhouptApChar_le_of_le`, `MeasureTheory.IsMuckenhouptApWith.mono_exponent`, `MeasureTheory.IsMuckenhouptAp.mono_exponent`: exponent monotonicity $A_p \subseteq A_q$.
- `MeasureTheory.ae_mul_rpow_one_sub_pos_lt_top`, `MeasureTheory.muckenhouptApChar_mul_rpow_one_sub_le`, `MeasureTheory.IsMuckenhouptA1With.isMuckenhouptApWith_mul_rpow_one_sub`, `MeasureTheory.IsMuckenhouptA1With.isMuckenhouptAp_mul_rpow_one_sub`, `MeasureTheory.IsMuckenhouptA1.isMuckenhouptAp_mul_rpow_one_sub`: directional Jones factorization $w_1 w_2^{1 - p} \in A_p$.

**Literature-linked results**

- *theorem, close match* — Proves unit lower bounds on characteristics, positive-constant scaling invariance, Hölder-conjugate Ap duality, A1 ⊆ Ap inclusions, and monotonicity in p. (33 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974; Rubio de Francia 1982; Christ & Fefferman 1983)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Rubio de Francia 1982](https://doi.org/10.1090/s0273-0979-1982-15047-9), *Factorization and extrapolation of weights*; [Christ & Fefferman 1983](https://doi.org/10.1090/s0002-9939-1983-0684636-9), *A note on weighted norm inequalities for the Hardy-Littlewood maximal operator*


### Power Weights on the Real Line and Nontriviality Witnesses

`PaperLib.Analysis.Harmonic.Muckenhoupt.PowerWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Muckenhoupt/PowerWeights.lean) · 17 public theorems · 1 definitions · 382 lines

This module establishes the sharp classification of power weights $w_\alpha(x) = |x|^\alpha$ in the Muckenhoupt classes $A_1(\mathrm{d}x)$ (`-1 < α ≤ 0`) and $A_p(\mathrm{d}x)$ (`-1 < α < p - 1`, `1 < p`) on $(\mathbb{R}, \mathrm{d}x)$, together with concrete membership and non-membership witnesses.

**Main declarations**

- `MeasureTheory.realPowerWeight`, `MeasureTheory.realPowerWeight_apply`, `MeasureTheory.realPowerWeight_zero_exponent`, `MeasureTheory.measurable_realPowerWeight`, `MeasureTheory.ae_realPowerWeight_pos_lt_top`: power weight $|x|^\alpha$ on `ℝ` and basic API.
- `MeasureTheory.isMuckenhouptA1With_realPowerWeight_of_gt_neg_one_of_nonpos`, `MeasureTheory.isMuckenhouptA1_realPowerWeight_of_gt_neg_one_of_nonpos`, `MeasureTheory.isMuckenhouptAp_realPowerWeight_of_gt_neg_one_of_nonpos`: quantitative and qualitative $A_1$ and $A_p$ inclusions for `-1 < α ≤ 0`.
- `MeasureTheory.not_isMuckenhouptA1_realPowerWeight_of_pos`, `MeasureTheory.muckenhouptApChar_realPowerWeight_eq_top_of_le_neg_one`, `MeasureTheory.not_isMuckenhouptAp_realPowerWeight_of_le_neg_one`, `MeasureTheory.not_isMuckenhouptA1_realPowerWeight_of_le_neg_one`, `MeasureTheory.not_isMuckenhouptAp_realPowerWeight_of_sub_one_le`: sharp endpoint and non-integrability failures.
- `MeasureTheory.isMuckenhouptA1_realPowerWeight_iff`, `MeasureTheory.isMuckenhouptAp_realPowerWeight_iff`: complete characterizations of $A_1$ and $A_p$ power weights on `ℝ`.
- `MeasureTheory.isMuckenhouptA1_realPowerWeight_neg_half`, `MeasureTheory.exists_isMuckenhouptA1_volume_real`, `MeasureTheory.exists_not_isMuckenhouptAp_two_volume_real`: nontriviality witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes the exact exponent range characterizing when |x|^α belongs to Muckenhoupt A1(ℝ) and Ap(ℝ) together with negative witnesses outside the range. (17 declarations; Muckenhoupt 1972; Coifman & Fefferman 1974; Turesson 2000)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Turesson 2000](https://doi.org/10.1007/bfb0103908), *Nonlinear Potential Theory and Weighted Sobolev Spaces*


### Rubio de Francia Neumann Iteration Algorithm

`PaperLib.Analysis.Harmonic.Muckenhoupt.RubioDeFrancia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Muckenhoupt/RubioDeFrancia.lean) · 7 public theorems · 1 definitions · 205 lines

This module develops the Rubio de Francia Neumann-series majorant `rubioDeFrancia` on the ordered Banach space `Lp ℝ q μ` (`1 ≤ q`), establishing norm summability, pointwise domination, the factor-`2` norm estimate, and the invariant $A_1$-type eigen-inequality for positive sublinear operators.

**Main declarations**

- `MeasureTheory.rubioDeFrancia`, `MeasureTheory.rubioDeFrancia_def`: Neumann series majorant `∑' k, ((2 * B)⁻¹) ^ k • (S^[k] h)` on `Lp ℝ q μ`.
- `MeasureTheory.summable_norm_rubioDeFrancia`, `MeasureTheory.summable_rubioDeFrancia`: norm and Banach-space convergence of the Neumann series.
- `MeasureTheory.le_rubioDeFrancia`, `MeasureTheory.rubioDeFrancia_nonneg`: pointwise domination and nonnegativity in `Lp ℝ q μ`.
- `MeasureTheory.norm_rubioDeFrancia_le`: quantitative norm bound `‖rubioDeFrancia S B h‖ ≤ 2 * ‖h‖`.
- `MeasureTheory.map_rubioDeFrancia_le`: invariant $A_1$-type eigen-inequality `S (rubioDeFrancia S B h) ≤ (2 * B) • rubioDeFrancia S B h`.

**Literature-linked results**

- *theorem, exact match* — Establishes norm convergence, pointwise majorization f ≤ R f, non-negativity, and sharp operator-norm bounds for the Rubio de Francia iteration. (7 declarations; Rubio de Francia 1982; Muckenhoupt 1972; Strömberg & Torchinsky 1989)

**Sources**: [Cruz-Uribe, Martell & Pérez 2011](https://doi.org/10.1007/978-3-0348-0072-3), *Weights, Extrapolation and the Theory of Rubio de Francia*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Rubio de Francia 1982](https://doi.org/10.1090/s0273-0979-1982-15047-9), *Factorization and extrapolation of weights*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Strömberg & Torchinsky 1989](https://doi.org/10.1007/bfb0091154), *Weighted Hardy Spaces*


### Compatibility Forwarding Shim: Interior Poisson Gradient Estimates

`PaperLib.Analysis.Harmonic.PoissonGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/PoissonGradient.lean) · 0 public theorems · 1 definitions · 28 lines

Backward-compatible forwarding shim (since 2026-11-23; retain until RUNNING+QUEUED papers &lt; 2,000) re-exporting `PaperLib.Analysis.HarmonicAnalysis.PoissonGradient`. New code should import the canonical module under `PaperLib.Analysis.HarmonicAnalysis` directly.

**Public declarations** (extracted from source; the module docstring lists none)

`poissonGradientCompatShim`

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*


### Polyharmonic Functions and Iterated Laplacians

`PaperLib.Analysis.Harmonic.Polyharmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Polyharmonic.lean) · 67 public theorems · 3 definitions · 865 lines

This module extends Mathlib's theory of harmonic functions on finite-dimensional real inner product spaces (`Mathlib.Analysis.InnerProductSpace.Harmonic.Basic`) to polyharmonic functions of arbitrary order $m \in \mathbb{N}$ with values in a real normed vector space $F$.

**Main declarations**

- `InnerProductSpace.iteratedLaplacian`: the $m$-fold iterated Laplacian $\Delta^m f$ on a finite-dimensional real inner product space $E$.
- `InnerProductSpace.iteratedLaplacian_def`, `InnerProductSpace.iteratedLaplacian_zero`, `InnerProductSpace.iteratedLaplacian_one`, `InnerProductSpace.iteratedLaplacian_succ`, `InnerProductSpace.iteratedLaplacian_succ'`, `InnerProductSpace.iteratedLaplacian_add`, `InnerProductSpace.iteratedLaplacian_congr_nhds`: base, stepping, semigroup, and local congruence identities for $\Delta^m$.
- `ContDiffAt.laplacian`, `ContDiffOn.laplacian`, `ContDiffAt.iteratedLaplacian`, `ContDiffOn.iteratedLaplacian`, `ContDiff.iteratedLaplacian`: regularity transfer across $\Delta$ and $\Delta^m$ at a point, on an open set, and globally.
- `InnerProductSpace.iteratedLaplacian_add_nhds`, `InnerProductSpace.iteratedLaplacian_sub_nhds`, `InnerProductSpace.iteratedLaplacian_neg`, `InnerProductSpace.iteratedLaplacian_smul_nhds`, `InnerProductSpace.iteratedLaplacian_zero_fun`, `InnerProductSpace.iteratedLaplacian_const`, `InnerProductSpace.iteratedLaplacian_comp_CLM_nhds`: local linearity and constant annihilation for $\Delta^m$.
- `InnerProductSpace.iteratedLaplacian_comp_linearIsometryEquiv_right`, `InnerProductSpace.iteratedLaplacian_comp_add_right`, `InnerProductSpace.iteratedLaplacian_comp_smul_right`: orthogonal, translation, and homothety covariance of $\Delta^m$.
- `InnerProductSpace.PolyharmonicAt`, `InnerProductSpace.PolyharmonicOnNhd`: pointwise and neighborhood-set polyharmonicity predicates of order $m \in \mathbb{N}$.
- `InnerProductSpace.polyharmonicAt_def`, `InnerProductSpace.polyharmonicOnNhd_def`, `InnerProductSpace.polyharmonicAt_zero_iff`, `InnerProductSpace.polyharmonicAt_one_iff_harmonicAt`, `InnerProductSpace.polyharmonicOnNhd_one_iff_harmonicOnNhd`: definitional and low-order characterizations identifying $1$-polyharmonicity with harmonicity.
- `InnerProductSpace.PolyharmonicAt.contDiffAt`, `InnerProductSpace.PolyharmonicAt.eventuallyEq_zero`, `InnerProductSpace.PolyharmonicAt.iteratedLaplacian_eq_zero`, `InnerProductSpace.PolyharmonicAt.eventually`, `InnerProductSpace.isOpen_setOfPred_polyharmonicAt`, `InnerProductSpace.polyharmonicAt_congr_nhds`, `InnerProductSpace.PolyharmonicOnNhd.contDiffOn`, `InnerProductSpace.PolyharmonicOnNhd.continuousOn`, `InnerProductSpace.PolyharmonicOnNhd.mono`: regularity, openness, congruence, and monotonicity.
- `InnerProductSpace.PolyharmonicAt.laplacian`, `InnerProductSpace.PolyharmonicOnNhd.laplacian`, `InnerProductSpace.PolyharmonicAt.iteratedLaplacian`, `InnerProductSpace.PolyharmonicOnNhd.iteratedLaplacian`: order reduction under $\Delta$ and $\Delta^k$.
- `InnerProductSpace.PolyharmonicAt.add`, `InnerProductSpace.PolyharmonicAt.sub`, `InnerProductSpace.PolyharmonicAt.neg`, `InnerProductSpace.PolyharmonicAt.const_smul`, `InnerProductSpace.PolyharmonicAt.sum`, `InnerProductSpace.PolyharmonicAt.comp_CLM`, `InnerProductSpace.polyharmonicAt_comp_CLE_iff`, `InnerProductSpace.polyharmonicAt_const`, `InnerProductSpace.PolyharmonicOnNhd.add`, `InnerProductSpace.PolyharmonicOnNhd.sub`, `InnerProductSpace.PolyharmonicOnNhd.neg`, `InnerProductSpace.PolyharmonicOnNhd.const_smul`, `InnerProductSpace.PolyharmonicOnNhd.sum`, `InnerProductSpace.PolyharmonicOnNhd.comp_CLM`, `InnerProductSpace.polyharmonicOnNhd_comp_CLE_iff`, `InnerProductSpace.polyharmonicOnNhd_const`: vector-space and continuous-linear-map closure.
- `InnerProductSpace.polyharmonicAt_comp_linearIsometryEquiv_right_iff`, `InnerProductSpace.polyharmonicAt_comp_add_right_iff`, `InnerProductSpace.polyharmonicAt_comp_smul_right_iff`: invariance of polyharmonicity under orthogonal maps, translations, and nonzero dilations.
- `InnerProductSpace.polyharmonicOnNhd_one_sq_sub_sq`, `InnerProductSpace.polyharmonicOnNhd_two_norm_sq`, `InnerProductSpace.not_harmonicAt_norm_sq_zero`, `InnerProductSpace.polyharmonicOnNhd_three_norm_sq_sq`, `InnerProductSpace.not_polyharmonicAt_two_norm_sq_sq_zero`: non-vacuity and strict-hierarchy separation witnesses on $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic, linearity, smoothness, and orthogonal-transformation invariance of iteratedLaplacian together with characterization and polynomial examples of polyharmonic functions. (67 declarations; Grunau & Sweers 1997; Edmunds, Fortunato & Jannelli 1990; Hayman & Korenblum 1993; Begehr, Du & Wang 2008)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Ingham & Kelmanson 1984](https://doi.org/10.1007/978-3-642-82330-5), *Boundary Integral Equation Analyses of Singular, Potential, and Biharmonic Problems*; [Grunau & Sweers 1997](https://doi.org/10.1007/s002080050052), *Positivity for equations involving polyharmonic operators with Dirichlet boundary conditions*; [Hayman & Korenblum 1993](https://doi.org/10.1007/bf03341969), *Representation and Uniqueness Theorems for Polyharmonic Functions*; [Edmunds, Fortunato & Jannelli 1990](https://doi.org/10.1007/bf00381236), *Critical exponents, critical dimensions and the biharmonic operator*; [Begehr, Du & Wang 2008](https://doi.org/10.1007/s10231-007-0050-5), *A Dirichlet problem for polyharmonic functions*; [Krupchyk, Lassas & Uhlmann 2013](https://doi.org/10.1090/s0002-9947-2013-05713-3), *Inverse boundary value problems for the perturbed polyharmonic operator*


### Solid Mean-Value Characterization of Polyharmonic Functions

`PaperLib.Analysis.Harmonic.Polyharmonic.MeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Polyharmonic/MeanValue.lean) · 12 public theorems · 1 definitions · 1,289 lines

This module proves the complete solid mean-value characterization of $(m + 1)$-polyharmonic functions on any finite-dimensional real inner product space $E$ equipped with an additive Haar measure $\mu$, together with the explicit two-radius biharmonic specialization.

**Main declarations**

- `InnerProductSpace.sum_setAverage_ball_eq_setAverage_ball_zero`: pullback of an alternating Vandermonde combination of solid ball averages to the origin-centered ball `ball 0 r`.
- `InnerProductSpace.HasSolidPolyMeanValueOn`, `InnerProductSpace.hasSolidPolyMeanValueOn_def`: the solid polyharmonic mean-value property on closed balls inside a set.
- `InnerProductSpace.PolyharmonicOnNhd.eq_sum_setAverage_ball`, `InnerProductSpace.PolyharmonicOnNhd.eq_sum_setAverage_ball_of_integrableOn`: forward solid mean-value theorems on closed and open balls.
- `InnerProductSpace.polyharmonicOnNhd_of_contDiffOn_hasSolidPolyMeanValueOn`, `InnerProductSpace.norm_fderiv_le_of_hasSolidPolyMeanValueOn`, `InnerProductSpace.polyharmonicOnNhd_of_continuousOn_hasSolidPolyMeanValueOn`: smooth converse, symmetric-difference gradient estimate, and full continuous converse via mollification.
- `InnerProductSpace.polyharmonicOnNhd_iff_solidMeanValue`: the complete solid mean-value characterization of $(m + 1)$-polyharmonic functions on an open set.
- `InnerProductSpace.biharmonicOnNhd_iff_solidMeanValue`, `InnerProductSpace.biharmonicOnNhd_iff_solidMeanValue_ball_zero`: the explicit biharmonic solid mean-value characterization in both ball-average and pulled-back forms.
- `InnerProductSpace.hasSolidPolyMeanValueOn_norm_sq_fin2`, `InnerProductSpace.not_biharmonic_solidMeanValue_norm_pow_four_fin2`: positive and negative nontrivial witnesses on $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between polyharmonicity and solid multi-ball mean-value identities, interior derivative estimates, biharmonic quadratic examples, and fourth-power counterexamples. (12 declarations; Hayman & Korenblum 1993; Huber 1955; Grunau & Sweers 1997)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Ingham & Kelmanson 1984](https://doi.org/10.1007/978-3-642-82330-5), *Boundary Integral Equation Analyses of Singular, Potential, and Biharmonic Problems*; [Hayman & Korenblum 1993](https://doi.org/10.1007/bf03341969), *Representation and Uniqueness Theorems for Polyharmonic Functions*; [Begehr, Du & Wang 2008](https://doi.org/10.1007/s10231-007-0050-5), *A Dirichlet problem for polyharmonic functions*; [Huber 1955](https://doi.org/10.2140/pjm.1955.5.433), *The reflection principle for polyharmonic functions*; [Grunau & Sweers 1997](https://doi.org/10.1007/s002080050052), *Positivity for equations involving polyharmonic operators with Dirichlet boundary conditions*


### Solid Pizzetti Expansion for Polyharmonic Functions

`PaperLib.Analysis.Harmonic.Polyharmonic.Pizzetti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Polyharmonic/Pizzetti.lean) · 16 public theorems · 4 definitions · 860 lines

Flags: 2 formalization caveats

This module develops the radial Pizzetti integral operator, the spherical and solid Pizzetti expansion coefficients, the one-step spherical Green–Pizzetti identity, the $m$-step solid Pizzetti expansion with remainder, its exact polynomial reduction for $m$-polyharmonic functions, and the $r \to 0^+$ asymptotic limit of the remainder.

**Main declarations**

- `InnerProductSpace.radialPizzettiOp`, `InnerProductSpace.radialPizzettiOp_def`, `InnerProductSpace.radialPizzettiOp_pow_two_mul`: the radial Pizzetti integral operator and its evaluation on even monomials.
- `InnerProductSpace.pizzettiSphereCoeff`, `InnerProductSpace.pizzettiBallCoeff`, `InnerProductSpace.pizzettiBallCoeff_zero`, `InnerProductSpace.pizzettiBallCoeff_pos`: the spherical and solid Pizzetti expansion coefficients.
- `InnerProductSpace.average_toSphere_eq_add_radialPizzettiOp`: the one-step spherical Green identity relating the sphere average of $u$ to $u(0)$ and the radial Pizzetti operator applied to the sphere average of $\Delta u$.
- `InnerProductSpace.pizzettiBallRemainder`, `InnerProductSpace.pizzettiBallRemainder_def`: the $m$-step solid Pizzetti remainder.
- `InnerProductSpace.setAverage_ball_eq_pizzetti_add_remainder`, `InnerProductSpace.PolyharmonicOnNhd.setAverage_ball_eq_pizzetti`: the $m$-step solid Pizzetti expansion with integral remainder and its exact polynomial form for $m$-polyharmonic functions.
- `InnerProductSpace.tendsto_pizzettiBallRemainder_div_pow`: the $r \to 0^+$ asymptotic limit of the normalized Pizzetti remainder.

**Literature-linked results**

- *theorem, close match* — Derives finite-order spherical and solid-ball Pizzetti formulas with explicit remainder decay and exact finite expansions for polyharmonic functions. (16 declarations; Hayman & Korenblum 1993; Borichev & Hedenmalm 2014; Kellogg 1967)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Ingham & Kelmanson 1984](https://doi.org/10.1007/978-3-642-82330-5), *Boundary Integral Equation Analyses of Singular, Potential, and Biharmonic Problems*; [Hayman & Korenblum 1993](https://doi.org/10.1007/bf03341969), *Representation and Uniqueness Theorems for Polyharmonic Functions*; [Kellogg 1967](https://doi.org/10.1007/978-3-642-86748-4), *Foundations of Potential Theory*; [Borichev & Hedenmalm 2014](https://doi.org/10.1016/j.aim.2014.07.020), *Weighted integrability of polyharmonic functions*


### Polyharmonic Mean-Value Vandermonde Matrix and Weights

`PaperLib.Analysis.Harmonic.Polyharmonic.VandermondeWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/Polyharmonic/VandermondeWeights.lean) · 33 public theorems · 4 definitions · 864 lines

Flags: 1 formalization caveat

This module develops the algebraic theory of the squared-radius Vandermonde matrix $V$, its first-column minors $v_{k,1}$, and the normalized polyharmonic solid mean-value weights $c_k = v_{k,1} / \det V$ associated to an ordered family of radii $\alpha : \mathrm{Fin}\, m \to \mathbb{R}$.

**Main declarations**

- `InnerProductSpace.polyMeanValueMatrix`, `InnerProductSpace.polyMeanValueMatrix_def`, `InnerProductSpace.polyMeanValueMatrix_apply`, `InnerProductSpace.polyMeanValueMatrix_apply_eq_pow_two_mul`, `InnerProductSpace.det_polyMeanValueMatrix`, `InnerProductSpace.det_polyMeanValueMatrix_pos`: the squared-radius Vandermonde matrix, its determinant formula, and strict positivity for strictly increasing nonnegative radii.
- `InnerProductSpace.polyMeanValueMinor`, `InnerProductSpace.polyMeanValueMinor_def`, `InnerProductSpace.polyMeanValueMinor_eq_prod`, `InnerProductSpace.polyMeanValueMinor_pos`: first-column minors, Vandermonde factorization, and positivity for strictly increasing positive radii.
- `InnerProductSpace.polyMeanValueWeight`, `InnerProductSpace.polyMeanValueWeight_def`, `InnerProductSpace.polyMeanValueWeight_pos`, `InnerProductSpace.sign_mul_polyMeanValueWeight_eq_prod`, `InnerProductSpace.polyMeanValueWeight_eq_prod`: normalized mean-value weights, positivity, and closed-form product formulas.
- `InnerProductSpace.sum_sign_mul_polyMeanValueWeight`, `InnerProductSpace.sum_sign_mul_polyMeanValueWeight_mul_pow`, `InnerProductSpace.sum_sign_mul_polyMeanValueWeight_mul_pow_succ`, `InnerProductSpace.polyMeanValueWeight_fin2_zero`, `InnerProductSpace.polyMeanValueWeight_fin2_one`: exact Lagrange moment identities and explicit biharmonic (`Fin 2`) formulas.
- `InnerProductSpace.geomRadiusSeq`, `InnerProductSpace.geomRadiusSeq_def`, `InnerProductSpace.geomRadiusSeq_last`, `InnerProductSpace.geomRadiusSeq_pos`, `InnerProductSpace.strictMono_geomRadiusSeq`: geometric radius sequence $\alpha_i = x^{m - i}$ and its basic monotonicity properties.
- `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_le`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_lt_iff`, `InnerProductSpace.one_le_polyMeanValueWeight_geomRadiusSeq_zero`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_le_two_pow`, `InnerProductSpace.sum_sign_mul_polyMeanValueWeight_geomRadiusSeq_mul_self_pos`, `InnerProductSpace.exists_sum_sign_mul_polyMeanValueWeight_geomRadiusSeq_mul_self_ne_zero`: exact geometric-progression weight formula, sharp upper bound with strictness characterization, lower bound at $k = 0$, $2^m x^{k(k+1)}$ estimate for $x \le 1/4$, and positivity of the first-moment alternating sum for small $x$.
- `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_one_half_zero`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_two_half_zero`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_two_half_zero_lt`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_two_half_one`, `InnerProductSpace.polyMeanValueWeight_geomRadiusSeq_two_half_one_eq`: concrete non-vacuity and sharpness witnesses for $m = 1$ and $m = 2$ at $x = 1 / 2$.

**Literature-linked results**

- *theorem, close match* — Establishes closed-form Vandermonde determinant and minor products, alternating moment vanishing identities, and sharp growth bounds for geometric radius nodes. (33 declarations; Hayman & Korenblum 1993; Begehr, Du & Wang 2008; Krupchyk, Lassas & Uhlmann 2013)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Ingham & Kelmanson 1984](https://doi.org/10.1007/978-3-642-82330-5), *Boundary Integral Equation Analyses of Singular, Potential, and Biharmonic Problems*; [Hayman & Korenblum 1993](https://doi.org/10.1007/bf03341969), *Representation and Uniqueness Theorems for Polyharmonic Functions*; [Begehr, Du & Wang 2008](https://doi.org/10.1007/s10231-007-0050-5), *A Dirichlet problem for polyharmonic functions*; [Krupchyk, Lassas & Uhlmann 2013](https://doi.org/10.1090/s0002-9947-2013-05713-3), *Inverse boundary value problems for the perturbed polyharmonic operator*


### Iterated Laplacians of Radial Inverse-Power Profiles

`PaperLib.Analysis.Harmonic.PolyharmonicRadial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/PolyharmonicRadial.lean) · 14 public theorems · 1 definitions · 460 lines

This module computes the exact closed-form $m$-fold iterated negative Laplacian $(-\Delta)^m$ of the smooth radial inverse-power profile $x \mapsto (1 + \|x\|^2)^{-b}$ ($b \in \mathbb{R}$) on any finite-dimensional real inner product space $E$ of dimension $N = \mathrm{finrank}_{\mathbb{R}} E$, establishes strict positivity and pointwise lower bounds in the subcritical regime $b > 0$ and $2 b + 2 m < N$, and verifies positive and sign-changing sharpness witnesses on $\mathbb{R}^3$.

**Main declarations**

- `InnerProductSpace.polyharmonicRadialCoeff`: closed-form coefficient $c_{N, m, k}(b)$ in the expansion of $(-\Delta)^m (1 + \|x\|^2)^{-b}$.
- `InnerProductSpace.polyharmonicRadialCoeff_def`, `InnerProductSpace.polyharmonicRadialCoeff_zero_order`, `InnerProductSpace.polyharmonicRadialCoeff_of_lt`, `InnerProductSpace.polyharmonicRadialCoeff_nonneg`, `InnerProductSpace.polyharmonicRadialCoeff_pos`, `InnerProductSpace.polyharmonicRadialCoeff_zero_pos`: definitional, vanishing, nonnegativity, and positivity API for `polyharmonicRadialCoeff`.
- `InnerProductSpace.contDiff_one_add_norm_sq_rpow`: global $C^\infty$ smoothness of $y \mapsto (1 + \|y\|^2)^b$ on any real inner product space.
- `InnerProductSpace.neg_laplacian_one_add_norm_sq_rpow`: exact negative Laplacian formula for $y \mapsto (1 + \|y\|^2)^{-b}$ on a finite-dimensional real inner product space.
- `InnerProductSpace.iteratedNegLaplacian_one_add_norm_sq_rpow`: exact closed-form expansion for $(-1)^m \Delta^m (y \mapsto (1 + \|y\|^2)^{-b})$.
- `InnerProductSpace.le_iteratedNegLaplacian_one_add_norm_sq_rpow`, `InnerProductSpace.iteratedNegLaplacian_one_add_norm_sq_rpow_pos`: subcritical lower bound and strict positivity for $0 < b$ and $2 b + 2 m < \mathrm{finrank}_{\mathbb{R}} E$.
- `InnerProductSpace.iteratedNegLaplacian_one_add_norm_sq_rpow_fin3_zero_eq`, `InnerProductSpace.iteratedNegLaplacian_one_add_norm_sq_rpow_fin3_zero_pos`, `InnerProductSpace.exists_iteratedNegLaplacian_one_add_norm_sq_rpow_lt_zero_fin3`: three-dimensional positive witness ($b = 1 / 4$, $x = 0$) and threshold-sharpness sign-changing counterexample ($b = 1$, $m = 1$).

**Literature-linked results**

- *theorem, close match* — Computes iterated negative Laplacians of smoothed radial powers in closed form and identifies positive versus sign-changing parameter regimes. (14 declarations; Edmunds, Fortunato & Jannelli 1990; Grunau & Sweers 1997; Owen 1999)

**Sources**: [Ingham & Kelmanson 1984](https://doi.org/10.1007/978-3-642-82330-5), *Boundary Integral Equation Analyses of Singular, Potential, and Biharmonic Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Edmunds, Fortunato & Jannelli 1990](https://doi.org/10.1007/bf00381236), *Critical exponents, critical dimensions and the biharmonic operator*; [Grunau & Sweers 1997](https://doi.org/10.1007/s002080050052), *Positivity for equations involving polyharmonic operators with Dirichlet boundary conditions*; [Owen 1999](https://doi.org/10.1017/s0308210500013160), *The Hardy–Rellich inequality for polyharmonic operators*


### Fejér–Riesz Trigonometric Interpolation and Multivariate Riesz–Bernstein Inequality

`PaperLib.Analysis.Harmonic.RieszBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/RieszBernstein.lean) · 6 public theorems · 3 definitions · 339 lines

This module formalizes the classical $2m$-node Fejér–Riesz interpolation formula for trigonometric polynomials of degree at most $m$, the associated Fejér kernel identities, Bernstein's derivative inequality, and multivariate $d$-variate extensions including block-structured trigonometric polynomials over jointly $\mathbb{F}_2$-independent blocks.

**Main Definitions**

- `fejerRieszNode`: The $2m$ Fejér–Riesz interpolation nodes $t_k = \frac{(2k+1)\pi}{2m}$.
- `fejerRieszWeight`: The positive Riesz weights $w_k = \frac{1}{4m^2 \sin^2(t_k/2)}$.
- `fejerKernel`: The order-$m$ Fejér kernel $K_m(\theta) = \sum_{|j|<m} (1 - |j|/m) e^{ij\theta}$.
- `trigPoly`, `trigPolyDeriv`, `realTrigPoly`: Degree-$m$ complex and real trigonometric polynomials and their derivatives.
- `mvTrigPoly`, `mvMixedDeriv`: Multivariate $d$-variate trigonometric polynomials and their mixed partial derivatives.
- `JointlyF2Independent`: Joint $\mathbb{F}_2$-linear independence of indicator vectors of $d$ coordinate blocks in $\mathrm{Fin}\, n$.
- `ambientTrigPoly`, `blockMixedDeriv`, `blockStructuredTrigPoly`: Ambient $n$-variate trigonometric polynomials, mixed block-directional derivatives, and block-structured trigonometric polynomials.

**Main Results**

- `fejerKernel_closed_form`: $K_m(\theta) = \frac{1}{m} \left(\frac{\sin(m\theta/2)}{\sin(\theta/2)}\right)^2$ for $\sin(\theta/2) \ne 0$.
- `sum_fejerRieszWeight`: $\sum_{k=0}^{2m-1} w_k = 1$.
- `riesz_interpolation_zero`, `riesz_interpolation`: Exact Riesz interpolation formula for $P'(0)$ and $P'(\theta)$.
- `bernstein_ineq_zero`, `bernstein_ineq`, `bernstein_ineq_real_zero`: Bernstein's derivative inequality $\|P'(0)\| \le m \|P\|_\infty$ and $\|P'(\theta)\| \le m \|P\|_\infty$.
- `mv_riesz_interpolation`, `mv_riesz_bernstein_ineq`: Multivariate $d$-variate Riesz interpolation and Bernstein inequality for mixed partial derivatives.
- `block_riesz_interpolation`, `block_riesz_bernstein_ineq`, `block_structured_riesz_bernstein_of_jointlyF2Independent`: Multivariate Riesz–Bernstein inequalities over coordinate blocks and jointly $\mathbb{F}_2$-independent blocks.

**Sources**: [Zygmund 2002](https://zbmath.org/1084.42002), *Trigonometric Series (Vols. I & II, 3rd ed.)*


### Fejér–Riesz Trigonometric Interpolation and Multivariate Riesz–Bernstein Inequality

`PaperLib.Analysis.Harmonic.RieszBernsteinCore1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/RieszBernsteinCore1.lean) · 33 public theorems · 15 definitions · 1,295 lines

This module formalizes the classical $2m$-node Fejér–Riesz interpolation formula for trigonometric polynomials of degree at most $m$, the associated Fejér kernel identities, Bernstein's derivative inequality, and multivariate $d$-variate extensions including block-structured trigonometric polynomials over jointly $\mathbb{F}_2$-independent blocks.

**Main Definitions**

- `fejerRieszNode`: The $2m$ Fejér–Riesz interpolation nodes $t_k = \frac{(2k+1)\pi}{2m}$.
- `fejerRieszWeight`: The positive Riesz weights $w_k = \frac{1}{4m^2 \sin^2(t_k/2)}$.
- `fejerKernel`: The order-$m$ Fejér kernel $K_m(\theta) = \sum_{|j|<m} (1 - |j|/m) e^{ij\theta}$.
- `trigPoly`, `trigPolyDeriv`, `realTrigPoly`: Degree-$m$ complex and real trigonometric polynomials and their derivatives.
- `mvTrigPoly`, `mvMixedDeriv`: Multivariate $d$-variate trigonometric polynomials and their mixed partial derivatives.
- `JointlyF2Independent`: Joint $\mathbb{F}_2$-linear independence of indicator vectors of $d$ coordinate blocks in $\mathrm{Fin}\, n$.
- `ambientTrigPoly`, `blockMixedDeriv`, `blockStructuredTrigPoly`: Ambient $n$-variate trigonometric polynomials, mixed block-directional derivatives, and block-structured trigonometric polynomials.

**Main Results**

- `fejerKernel_closed_form`: $K_m(\theta) = \frac{1}{m} \left(\frac{\sin(m\theta/2)}{\sin(\theta/2)}\right)^2$ for $\sin(\theta/2) \ne 0$.
- `sum_fejerRieszWeight`: $\sum_{k=0}^{2m-1} w_k = 1$.
- `riesz_interpolation_zero`, `riesz_interpolation`: Exact Riesz interpolation formula for $P'(0)$ and $P'(\theta)$.
- `bernstein_ineq_zero`, `bernstein_ineq`, `bernstein_ineq_real_zero`: Bernstein's derivative inequality $\|P'(0)\| \le m \|P\|_\infty$ and $\|P'(\theta)\| \le m \|P\|_\infty$.
- `mv_riesz_interpolation`, `mv_riesz_bernstein_ineq`: Multivariate $d$-variate Riesz interpolation and Bernstein inequality for mixed partial derivatives.
- `block_riesz_interpolation`, `block_riesz_bernstein_ineq`, `block_structured_riesz_bernstein_of_jointlyF2Independent`: Multivariate Riesz–Bernstein inequalities over coordinate blocks and jointly $\mathbb{F}_2$-independent blocks.

**Sources**: [Zygmund 2002](https://zbmath.org/1084.42002), *Trigonometric Series (Vols. I & II, 3rd ed.)*


### Exterior Riesz–Kernel Convolution Decay and Integrability

`PaperLib.Analysis.Harmonic.RieszKernelDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/RieszKernelDecay.lean) · 15 public theorems · 0 definitions · 782 lines

Let `E` be a finite-dimensional real normed space of dimension `N = Module.finrank ℝ E` equipped with its Borel `σ`-algebra and an additive Haar measure `μ`. For `0 < α < N`, `σ > N - α`, and `lam > 0`, this module establishes global integrability, uniform unit-ball upper bounds, and the uniform exterior convolution decay estimates for the Riesz kernel `‖x - y‖ ^ (-α)` convolved against the regularized polynomial weight `(lam + ‖y‖ ^ 2) ^ (-σ / 2)`:

1. **Integrability of regularized quadratic weights and Riesz convolutions**: `MeasureTheory.integrable_lam_add_norm_sq_rpow`, `MeasureTheory.integrable_lam_add_norm_sq_rpow_iff`, `MeasureTheory.integrable_one_add_norm_sq_rpow`, and global integrability `MeasureTheory.integrable_norm_sub_rpow_mul_add_norm_sq_rpow` for all `σ > N - α` (including the critical value `σ = N`), together with strict positivity `MeasureTheory.integral_norm_sub_rpow_mul_add_norm_sq_rpow_pos`.
2. **Uniform unit-ball bound**: `MeasureTheory.exists_norm_le_one_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le` gives a uniform constant `C > 0` bounding `∫ y, ‖x - y‖ ^ (-α) * (lam + ‖y‖ ^ 2) ^ (-σ / 2) ∂μ ≤ C` for all `1 ≤ lam` and `‖x‖ ≤ 1`.
3. **Uniform exterior Riesz-kernel convolution decay**: for `1 ≤ lam ≤ 2` and `1 ≤ ‖x‖`, a three-region decomposition into `closedBall 0 (‖x‖ / 2)`, `ball x (‖x‖ / 2)`, and the complement yields constants independent of `lam` and `x`:
- Subcritical regime (`N - α < σ < N`): `MeasureTheory.exists_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le_lt` bounds the convolution by `C * (lam + ‖x‖ ^ 2) ^ ((N - α - σ) / 2)`.
- Supercritical regime (`N < σ`): `MeasureTheory.exists_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le_gt` bounds the convolution by `C * (lam + ‖x‖ ^ 2) ^ (-α / 2)`.
4. **standard Lean axioms non-vacuity and sharpness witnesses on `ℝ`**: concrete positive bounds at `α = 1 / 2` in both the supercritical (`σ = 3 / 2`) and subcritical (`σ = 3 / 4`) regimes, together with non-integrability counterexamples at the sharp boundaries `σ = N - α` (`α = 1 / 2`, `σ = 1 / 2`), `σ = N` (`σ = 1`), and `α = N` (`α = 1`).

**Main declarations**

- `MeasureTheory.integrable_lam_add_norm_sq_rpow`, `MeasureTheory.integrable_lam_add_norm_sq_rpow_iff`, `MeasureTheory.integrable_one_add_norm_sq_rpow`: integrability of `(lam + ‖y‖ ^ 2) ^ (-σ / 2)` for `σ > dim E` and `lam > 0`.
- `MeasureTheory.integrable_norm_sub_rpow_mul_add_norm_sq_rpow`: global integrability of `y ↦ ‖x - y‖ ^ (-α) * (lam + ‖y‖ ^ 2) ^ (-σ / 2)` for `0 < α < dim E`, `dim E - α < σ`, `0 < lam`, and every `x : E`.
- `MeasureTheory.integral_norm_sub_rpow_mul_add_norm_sq_rpow_pos`: strict positivity of the convolution integral.
- `MeasureTheory.exists_norm_le_one_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le`: uniform upper bound for `1 ≤ lam` and `‖x‖ ≤ 1`.
- `MeasureTheory.exists_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le_lt`, `MeasureTheory.exists_integral_norm_sub_rpow_mul_add_norm_sq_rpow_le_gt`: uniform exterior decay bounds for `1 ≤ lam ≤ 2` and `1 ≤ ‖x‖` in the regimes `N - α < σ < N` and `N < σ`.
- `MeasureTheory.integrable_one_add_sq_rpow_neg_three_fourths_real`, `MeasureTheory.integrable_abs_sub_half_mul_add_sq_three_fourths_real`, `MeasureTheory.exists_integral_abs_sub_half_mul_add_sq_three_fourths_pos_le_real`, `MeasureTheory.exists_integral_abs_sub_half_mul_add_sq_three_eighths_pos_le_real`, `MeasureTheory.not_integrable_abs_rpow_neg_half_mul_one_add_sq_rpow_neg_quarter_real`, `MeasureTheory.not_integrable_one_add_sq_rpow_neg_half_real`, `MeasureTheory.not_integrable_abs_inv_mul_one_add_sq_inv_real`: standard Lean axioms positive and sharpness witnesses on `(ℝ, volume)`.

**Literature-linked results**

- *theorem, close match* — Establishes sharp integrability criteria and convolution-decay estimates for smoothed Riesz-type radial kernels and boundary non-integrability witnesses. (15 declarations; Adams 1975; Burenkov & Guliyev 2009; Baroni 2015)

**Sources**: [Adams & Hedberg 1996](https://doi.org/10.1007/978-3-662-03282-4), *Function Spaces and Potential Theory*; [Landkof 1972](https://doi.org/10.1007/978-3-642-65183-0), *Foundations of Modern Potential Theory*; [Adams 1975](https://doi.org/10.1215/s0012-7094-75-04265-9), *A note on Riesz potentials*; [Burenkov & Guliyev 2009](https://doi.org/10.1007/s11118-008-9113-5), *Necessary and Sufficient Conditions for the Boundedness of the Riesz Potential in Local Morrey-type Spaces*; [Baroni 2015](https://doi.org/10.1007/s00526-014-0768-z), *Riesz potential estimates for a general class of quasilinear equations*


### The Multidimensional Harmonic Schwarz Lemma

`PaperLib.Analysis.Harmonic.SchwarzLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/SchwarzLemma.lean) · 14 public theorems · 1 definitions · 677 lines

Flags: 1 formalization caveat

This module defines the sharp dimensional harmonic Schwarz constant `harmonicSchwarzConst n` and proves the multidimensional **Schwarz lemma for bounded harmonic functions** on the open unit ball of any finite-dimensional real inner product space `E` (Axler--Bourdon--Ramey, Theorem 6.26).

**Main declarations**

- `InnerProductSpace.harmonicSchwarzConst`: dimensional Schwarz constant $K_n$ for bounded harmonic functions on the unit ball of $\mathbb{R}^n$.
- `InnerProductSpace.harmonicSchwarzConst_def`, `InnerProductSpace.harmonicSchwarzConst_zero`, `InnerProductSpace.harmonicSchwarzConst_succ`, `InnerProductSpace.harmonicSchwarzConst_one`, `InnerProductSpace.harmonicSchwarzConst_two`, `InnerProductSpace.harmonicSchwarzConst_eq_gamma`, `InnerProductSpace.harmonicSchwarzConst_pos`, `InnerProductSpace.harmonicSchwarzConst_nonneg`, `InnerProductSpace.one_le_harmonicSchwarzConst`: defining formula, low-dimensional evaluations, Gamma-function closed form, positivity, and lower bound by $1$.
- `InnerProductSpace.HarmonicOnNhd.abs_fderiv_zero_le_harmonicSchwarzConst`: directional derivative bound $|D u(0)(v)| \le K_n \|v\|$ for real-valued harmonic functions bounded by $1$ on the unit ball.
- `InnerProductSpace.HarmonicOnNhd.norm_fderiv_zero_le_harmonicSchwarzConst`: operator-norm derivative bound $\|D u(0)\| \le K_n$ for normed-space-valued harmonic maps bounded by $1$ on the unit ball.
- `InnerProductSpace.HarmonicOnNhd.norm_gradient_zero_le_harmonicSchwarzConst`: gradient bound $\|\nabla u(0)\| \le K_n$ for real-valued harmonic functions bounded by $1$ on the unit ball.
- `InnerProductSpace.harmonicSchwarzConst_one_attained`: exact attainment witness $u(x) = x_0$ in dimension $1$.
- `InnerProductSpace.exists_harmonicOnNhd_ball_norm_gradient_zero_gt_of_unbounded`: sharpness counterexample on $\mathbb{R}^2$ showing that the uniform unit-ball bound $|u| \le 1$ cannot be omitted.

**Literature-linked results**

- *theorem, exact match* — Establishes Gamma-function identities for the sharp Schwarz constant, proves optimal center gradient bounds on bounded harmonic functions, and constructs extremal sharpness witnesses. (14 declarations; Kalaj & Vuorinen 2011; Burgeth 1992; Mateljević 2018)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Todorčević 2019](https://doi.org/10.1007/978-3-030-22591-9), *Harmonic Quasiconformal Mappings and Hyperbolic Type Metrics*; [Kalaj & Vuorinen 2011](https://doi.org/10.1090/s0002-9939-2011-10914-6), *On harmonic functions and the Schwarz lemma*; [Burgeth 1992](https://doi.org/10.1007/bf02567058), *A Schwarz Lemma for harmonic and hyperbolic-harmonic functions in higher dimensions*; [Mateljević 2018](https://doi.org/10.1016/j.jmaa.2018.03.069), *Schwarz lemma and Kobayashi metrics for harmonic and holomorphic functions*


### Fefferman–Stein $L^p$ Sub-Mean-Value Inequality and Radial Polar Disintegration

`PaperLib.Analysis.Harmonic.SubMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Harmonic/SubMeanValue.lean) · 26 public theorems · 4 definitions · 996 lines

Flags: 1 formalization caveat

Let $E$ be a finite-dimensional real inner product space and $F$ be a real normed vector space. This module develops two potential-theoretic and measure-theoretic tools for harmonic maps $u : E \to F$:

1. **Fefferman–Stein / Hardy–Littlewood $L^p$ sub-mean-value inequality ($0 < p < \infty$)**: across the full exponent range $0 < p < \infty$, including the non-convex sub-linear regime $0 < p < 1$ where $x \mapsto \|u(x)\|^p$ need not be subharmonic, $\|u(x_0)\|^p$ is bounded by an explicit dimensional-exponent multiple of the ball average of $\|u\|^p$.
2. **Orthogonal-invariant Borel measures, spherical disintegration, and radial harmonic mean-value identities**: any Borel measure invariant under linear isometries of $E$ disintegrates into its radial pushforward along the norm coupled with uniform spherical averages on concentric spheres, forcing every integrable entire harmonic map to integrate to $\mu(E) \bullet u(0)$ and every radially weighted entire harmonic map to integrate to $(\int_E w(\|x\|)\,\mathrm{d}\mu(x)) \bullet u(0)$.

**Main declarations**

- `InnerProductSpace.harmonicLpSubMeanConst`: explicit constant for the $L^p$ sub-mean-value inequality on $d$-dimensional inner product spaces ($1$ for $1 \le p$, $2^{d/p + d}$ for $p < 1$).
- `InnerProductSpace.HarmonicOnNhd.norm_rpow_le_inv_measureReal_mul_setIntegral_ball`, `InnerProductSpace.HarmonicOnNhd.norm_rpow_le_inv_measureReal_mul_setIntegral_ball_of_closedBall`, `InnerProductSpace.HarmonicOnNhd.norm_rpow_le_div_pow_finrank_mul_setIntegral_ball`: Fefferman–Stein / Hardy–Littlewood $L^p$ ($0 < p < \infty$) sub-mean-value inequalities on open balls, closed balls, and with explicit radius-power scaling.
- `MeasureTheory.IsOrthogonalInvariantMeasure`: Borel measures on $E$ invariant under all linear isometries $U : E \simeq_{\mathrm{li}} E$, closed under scalar multiplication, radial set restriction, radial density weighting, point mass at the origin, and additive Haar measures.
- `MeasureTheory.IsOrthogonalInvariantMeasure.lintegral_eq_lintegral_map_norm_laverage_toSphere`, `MeasureTheory.IsOrthogonalInvariantMeasure.integral_eq_integral_map_norm_average_toSphere`: polar / spherical disintegration of s-finite orthogonal-invariant Borel measures on nontrivial inner product spaces.
- `InnerProductSpace.HarmonicOnNhd`: `integral_eq_measureReal_univ_smul_zero_of_isOrthogonalInvariantMeasure` and `integral_radial_smul_eq_of_isOrthogonalInvariantMeasure` (radial harmonic mean-value identities for finite and radially weighted orthogonal-invariant measures across all finite dimensions).
- `InnerProductSpace.harmonicOnNhd_eval_zero_fin2`, `InnerProductSpace.norm_rpow_eval_zero_le_setIntegral_ball_fin2`, `InnerProductSpace.integral_exp_neg_norm_sq_mul_eval_zero_fin2`, `MeasureTheory.not_isOrthogonalInvariantMeasure_dirac_single_fin2`, `InnerProductSpace.integral_dirac_single_eval_zero_ne_fin2`: planar positive and negative witnesses confirming domain inhabitation and sharpness of orthogonal invariance.

**Literature-linked results**

- *theorem, close match* — Proves the Lp harmonic sub-mean-value inequality on open and closed balls across all 0 &lt; p &lt; ∞. (7 declarations; Rosay & Rudin 1989; Greene & Wu 1979)
- *theorem, close match* — Characterizes orthogonally invariant measures and establishes radial-integration evaluation formulas at the origin for harmonic functions. (19 declarations; Doob 2001; Bliedtner & Hansen 1986)

**Sources**: [Armitage & Gardiner 2001](https://doi.org/10.1007/978-1-4471-0233-5), *Classical Potential Theory*; [Radó 1937](https://doi.org/10.1007/978-3-662-34476-7), *Subharmonic Functions*; [Rosay & Rudin 1989](https://doi.org/10.1307/mmj/1029003884), *A maximum principle for sums of subharmonic functions, and the convexity of level sets*; [Greene & Wu 1979](https://doi.org/10.24033/asens.1361), *C∞ approximations of convex, subharmonic, and plurisubharmonic functions*; [Doob 2001](https://doi.org/10.1007/978-3-642-56573-1), *Classical Potential Theory and Its Probabilistic Counterpart*; [Bliedtner & Hansen 1986](https://doi.org/10.1007/978-3-642-71131-2), *Potential Theory*


