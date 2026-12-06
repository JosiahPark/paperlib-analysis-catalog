# Complex Hessian

Area `PaperLib.Analysis.ComplexHessian` of DeepMind's PaperLib: 16 modules, 376 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallAutomorphism` | 28 | Unit Ball Möbius Automorphisms and Complex Monge–Ampère Invariance |
| `BallPerronDirichlet` | 2 | Bedford–Taylor Perron–Dirichlet Existence on Euclidean Balls |
| `BallSmoothDirichlet` | 14 | Smooth Perron Envelope for the Complex Monge–Ampère Dirichlet Problem on the Unit Ball |
| `BallVariation` | 42 | Local Midpoint Convexity, Smooth Regularized Maximum, and Ball Variations |
| `BedfordTaylor` | 28 | Bedford–Taylor Pluripotential Monge–Ampère Measures and Solutions |
| `BedfordTaylorComparison` | 3 | Bedford–Taylor Pluripotential Comparison Principle |
| `BedfordTaylorExistence` | 7 | Bedford–Taylor Monge–Ampère Measure Existence, Weak Continuity, and Homogeneity |
| `BedfordTaylorTheory` | 15 | Bedford–Taylor Pluripotential Theory: Existence, Comparison, and Ball Dirichlet Solvability |
| `ChernLevineNirenberg` | 6 | Chern–Levine–Nirenberg Inequality and Smooth Plurisubharmonic Mollification |
| `Domain` | 40 | Smooth $m$-Subharmonic Functions, Strongly $m$-Pseudoconvex Domains, and Viscosity Solutions |
| `GardingCone` | 44 | Hermitian Gårding Cones and the Complex $m$-Hessian Operator |
| `Minkowski` | 47 | Hermitian Minkowski Determinant Inequality and Real–Complex Hessian Comparison |
| `MixedMongeAmpere` | 46 | Polarized Complex Monge–Ampère Forms and Wirtinger Piola Integration by Parts |
| `SemiConcaveMA` | 17 | Radial Mollification and Second-Order Taylor Limits for Semi-Concave PSH Functions |
| `SmoothDirichletMA` | 1 | Smooth Unit-Ball Bedford–Taylor Dirichlet Existence |
| `SubharmonicMollifier` | 36 | Subharmonic Radial Mollification, Smooth-Difference Poisson–Jensen, and Sharpness |

### Unit Ball Möbius Automorphisms and Complex Monge–Ampère Invariance

`PaperLib.Analysis.ComplexHessian.BallAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BallAutomorphism.lean) · 28 public theorems · 2 definitions · 811 lines

Standard Lean axioms for unit ball Möbius automorphisms, complex and real Jacobian determinants, and holomorphic pullback invariance of the complex Monge–Ampère operator and pluripotential subsolutions, supersolutions, and solutions on `EuclideanSpace ℂ (Fin n)`.

**Main declarations**

- **Unit ball Möbius automorphisms**: `Complex.ballMoebius`, `Complex.ballMoebiusPartialBiholomorphism`, `Complex.one_sub_norm_sq_ballMoebius`, `Complex.mapsTo_ballMoebius_ball`, `Complex.mapsTo_ballMoebius_closedBall`, `Complex.mapsTo_ballMoebius_sphere`, `Complex.ballMoebius_neg_apply`, `Complex.ballMoebius_apply_neg_apply`, `Complex.contDiffAt_ballMoebius`, and `Complex.differentiableOn_ballMoebius_ball`.
- **Jacobian determinants**: `Complex.fderiv_ballMoebius_det`, `Complex.normSq_fderiv_ballMoebius_det`, and `Complex.abs_det_fderiv_real_eq_normSq`.
- **Holomorphic pullback of complex Hessians and Monge–Ampère solutions**: `Complex.leviMatrix_comp_contDiffAt`, `Complex.complexHessianOp_comp_contDiffAt`, `Complex.contDiffOn_comp_partialBiholomorphism_of_contDiffOn`, `Complex.isPlurisubharmonicOn_comp_partialBiholomorphism_of_contDiffOn`, `Complex.isPluripotentialMASub_comp_partialBiholomorphism_of_contDiffOn`, `Complex.isPluripotentialMASuper_comp_partialBiholomorphism_of_contDiffOn`, and `Complex.isPluripotentialMASol_comp_partialBiholomorphism_of_contDiffOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unit-ball Möbius automorphisms, Jacobian determinants, and pullback invariance of the complex Monge–Ampère operator. (28 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*


### Bedford–Taylor Perron–Dirichlet Existence on Euclidean Balls

`PaperLib.Analysis.ComplexHessian.BallPerronDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BallPerronDirichlet.lean) · 2 public theorems · 0 definitions · 866 lines

Standard Lean axioms proof of existence for the Bedford–Taylor pluripotential complex Monge–Ampère Dirichlet problem $(dd^c u)^n = f\,dV$ on Euclidean balls $B_r(z_0) \subset \mathbb{C}^n$ ($1 \le n$, $r > 0$) with arbitrary nonnegative continuous density $f \in C(\overline{B_r(z_0)}, [0, \infty))$ and arbitrary continuous boundary datum $g \in C(\partial B_r(z_0), \mathbb{R})$:

1. **Unit-ball continuous Perron–Dirichlet existence**: Tietze extension of $(f, g)$, radial mollification into smooth strictly positive approximants $(f_k, g_k)$, smooth Perron solutions $u_k$ on $B_1(0)$, uniform Cauchy stability via the Bedford–Taylor comparison principle (`Complex.bedfordTaylor_comparison_principle_of_riesz` and `Complex.bedfordTaylorMeasure_add_norm_sq_ge`), and weak continuity of $(dd^c u_k)^n$ (`Complex.isBedfordTaylorMeasureOn_tendstoLocallyUniformlyOn`) yield `Complex.bedfordTaylor_exists_dirichlet_unitBall`.
2. **General Euclidean-ball affine scaling**: change of variables under $w \mapsto z_0 + r w$ combines with the unit-ball theorem to prove `Complex.exists_isPluripotentialMASol_ball_dirichlet`.

**Main declarations**

- `Complex.bedfordTaylor_exists_dirichlet_unitBall`: existence of a continuous plurisubharmonic pluripotential solution on `ball 0 1` for continuous `f ≥ 0` on `closedBall 0 1` and continuous `g` on `sphere 0 1`.
- `Complex.exists_isPluripotentialMASol_ball_dirichlet`: existence of a continuous plurisubharmonic pluripotential solution on `ball z₀ r` (`r > 0`) for continuous `f ≥ 0` on `closedBall z₀ r` and continuous `g` on `sphere z₀ r`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Perron–Dirichlet existence for the Bedford–Taylor pluripotential complex Monge–Ampère equation on Euclidean balls. (2 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982; Kołodziej 1998)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*; [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Smooth Perron Envelope for the Complex Monge–Ampère Dirichlet Problem on the Unit Ball

`PaperLib.Analysis.ComplexHessian.BallSmoothDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BallSmoothDirichlet.lean) · 14 public theorems · 2 definitions · 1,383 lines

Flags: 1 formalization caveat

Standard Lean axioms for the smooth subsolution Perron class `Complex.smoothBallPerronSet` and envelope `Complex.smoothBallPerronEnvelope` for the Dirichlet problem $(2^n \det L_u) \ge f$ on the unit ball $B_1(0) \subset \mathbb{C}^n$ with boundary data $g$ on $\partial B_1(0)$.

**Main declarations**

- **Perron class and global barriers**: `Complex.smoothBallPerronSet`, `Complex.smoothBallPerronEnvelope`, `Complex.lowerBarrier_mem_smoothBallPerronSet`, `Complex.le_harmonicBarrier_of_mem_smoothBallPerronSet`, `Complex.smoothBallPerronSet_nonempty`, `Complex.bddAbove_smoothBallPerronSet_at`, `Complex.le_smoothBallPerronEnvelope`, and `Complex.eqOn_smoothBallPerronEnvelope_sphere`.
- **Interior Lipschitz regularity and semiconcavity**: `Complex.lipschitzOnWith_smoothBallPerronEnvelope_closedBall` and `Complex.isSemiConcaveOn_smoothBallPerronEnvelope`.
- **Global continuity, plurisubharmonicity, and combined summary**: `Complex.continuousOn_smoothBallPerronEnvelope_closedBall`, `Complex.isPlurisubharmonicOn_smoothBallPerronEnvelope`, and `Complex.smoothBallPerronEnvelope_dirichlet_data`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the smooth subsolution Perron class and envelope for the complex Monge–Ampère Dirichlet problem on the unit ball. (14 declarations; Bedford & Taylor 1976; Cegrell 1984)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Cegrell 1984](https://doi.org/10.1007/bf01181695), *On the Dirichlet problem for the complex Monge-Ampère operator*


### Local Midpoint Convexity, Smooth Regularized Maximum, and Ball Variations

`PaperLib.Analysis.ComplexHessian.BallVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BallVariation.lean) · 42 public theorems · 4 definitions · 1,338 lines

Standard Lean axioms for continuous local midpoint convexity, smooth regularized maximum with complex Monge–Ampère lower-bound preservation, unit-ball Möbius conjugation variations `Complex.ballVar` and their Jacobian squared determinants `Complex.ballVarDetSq`, joint `C^∞` regularity, and uniform parametric second-order mean-value bounds on `EuclideanSpace ℂ (Fin n)`.

**Main declarations**

- **Continuous local midpoint convexity**: `Complex.convexOn_of_continuousOn_of_local_midpoint`.
- **Smooth regularized maximum**: `Complex.smoothMaxRaw`, `Complex.smoothMax`, pointwise bounds, `ContDiffAt` / `ContDiffOn` smoothness, `IsPlurisubharmonicOn` preservation, and `Complex.le_complexHessianOp_smoothMaxRaw` / `Complex.le_complexHessianOp_smoothMax`.
- **Unit ball variations**: `Complex.ballVar`, `Complex.ballVarDetSq`, ball/closed-ball/sphere invariance, `Complex.normSq_fderiv_ballVar_det`, and `Complex.complexHessianOp_comp_ballVar`.
- **Joint smoothness & uniform parametric MVT bounds**: `Complex.contDiffOn_ballVar_and_ballVarDetSq`, `Complex.norm_sub_zero_le_of_contDiffOn`, `Complex.norm_add_neg_sub_two_smul_le_of_contDiffOn`, and `Complex.exists_ballVar_uniform_bounds`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for local midpoint convexity, smooth regularized maxima, and Möbius conjugation variations for complex Monge–Ampère subsolutions. (42 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*


### Bedford–Taylor Pluripotential Monge–Ampère Measures and Solutions

`PaperLib.Analysis.ComplexHessian.BedfordTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BedfordTaylor.lean) · 28 public theorems · 5 definitions · 1,084 lines

Standard Lean axioms for the canonical Bedford–Taylor complex Monge–Ampère Borel measure $(dd^c u)^n$ of continuous plurisubharmonic functions on open subsets of `EuclideanSpace ℂ (Fin n)` with Lebesgue measure `MeasureTheory.volume` and smooth density $2^n \det(\partial\bar\partial \varphi) = 2^n H_n[\varphi]$:

1. **Bedford–Taylor measure characterization and canonical operator**: `Complex.IsBedfordTaylorMeasureOn Ω u μ` characterizes a Borel measure `μ` supported on `Ω` and finite on compact subsets of `Ω` whose integrals against every `χ : C_c(ℂⁿ, ℝ)` with `tsupport χ ⊆ U` (`U ⊆ Ω` open) are the limits of `∫ z in U, χ z * (2 ^ n * complexHessianOp n (φ k) z) ∂volume` along every locally uniformly convergent sequence `φ k ∈ C²(U) ∩ PSH(U)` converging locally uniformly on `U` to `u`. `Complex.bedfordTaylorMeasure Ω u` selects this canonical Borel measure when it exists (and falls back to the classical density measure otherwise).
2. **Uniqueness, smooth consistency, open-subset locality, and $n = 0$ base case (under standard Lean axioms)**: bump-function mollification of continuous PSH functions (`exists_c2_psh_tendstoUniformlyOn`) combined with Urysohn compact-cutoff uniqueness (`measure_restrict_eq_of_integral_cc_eq`) proves that `IsBedfordTaylorMeasureOn Ω u μ` uniquely determines `μ`, agrees with `(volume.withDensity (fun z ↦ ENNReal.ofReal (2 ^ n * complexHessianOp n u z))).restrict Ω` whenever `u ∈ C²(Ω) ∩ PSH(Ω)`, is local under `EqOn u₁ u₂ U` on open `U ⊆ Ω₁ ∩ Ω₂`, and evaluates unconditionally at complex dimension `n = 0` to `volume.restrict Ω`.
3. **Canonical pluripotential Monge–Ampère sub/super/solutions**: `Complex.IsPluripotentialMASub`, `Complex.IsPluripotentialMASuper`, and `Complex.IsPluripotentialMASol` are defined directly on `(Ω, f, u)` via `Complex.bedfordTaylorMeasure Ω u` with zero uninterpreted operator parameters, together with classical ball comparison (`Complex.smooth_ball_comparison`) and density-comparison helpers.

**Main declarations**

- `Complex.IsBedfordTaylorMeasureOn`, `Complex.isBedfordTaylorMeasureOn_iff`, `Complex.IsBedfordTaylorMeasureOn.eq`, `Complex.IsBedfordTaylorMeasureOn.restrict_eq_of_eqOn`, `Complex.IsBedfordTaylorMeasureOn.eq_withDensity_of_contDiffOn`, `Complex.isBedfordTaylorMeasureOn_zero_dim`, `Complex.not_isBedfordTaylorMeasureOn_zero`.
- `Complex.bedfordTaylorMeasure`, `Complex.isBedfordTaylorMeasureOn_bedfordTaylorMeasure_of_exists`, `Complex.bedfordTaylorMeasure_of_not_exists`, `Complex.bedfordTaylorMeasure_eq_of_isBedfordTaylorMeasureOn`, `Complex.bedfordTaylorMeasure_eq_withDensity_of_contDiffOn`, `Complex.bedfordTaylorMeasure_zero_dim`.
- `Complex.IsPluripotentialMASub`, `Complex.IsPluripotentialMASuper`, `Complex.IsPluripotentialMASol`, `Complex.isPluripotentialMASol_iff_sub_and_super`, `Complex.isPluripotentialMASol_norm_sq_sub_one`, `Complex.not_isPluripotentialMASol_zero_two_pow`, `Complex.exists_isPluripotentialMASol_ball_const`.
- `Complex.measure_restrict_eq_of_integral_cc_eq`, `Complex.withDensity_restrict_le_of_leOn`, `Complex.withDensity_restrict_eq_of_eqOn`, `Complex.leOn_of_withDensity_restrict_le`, `Complex.measure_restrict_eq_of_eq_on_closedBall_subset`, `Complex.complexHessianOp_congr_of_eventuallyEq`, `Complex.continuousOn_complexHessianOp_self`, `Complex.complexHessianOp_self_nonneg_of_isPlurisubharmonicOn`, `Complex.isPlurisubharmonicOn_norm_sq_sub_const`, `Complex.smooth_ball_comparison`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Bedford–Taylor pluripotential Monge–Ampère Borel measures, subsolutions, supersolutions, and solutions on C^n. (28 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*


### Bedford–Taylor Pluripotential Comparison Principle

`PaperLib.Analysis.ComplexHessian.BedfordTaylorComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BedfordTaylorComparison.lean) · 3 public theorems · 0 definitions · 962 lines

Standard Lean axioms proof of the pluripotential complex Monge–Ampère comparison principle of Bedford and Taylor (*Invent. Math.* **37**, 1976; *Acta Math.* **148**, 1982) on bounded open subsets `Ω ⊆ EuclideanSpace ℂ (Fin n)` (`1 ≤ n`):

1. **Minkowski quadratic superadditivity**: adding `α * (‖z‖² - c₀)` (`α ≥ 0`) increases `(dd^c u)^n|_Ω` by at least `(2 ^ n * α ^ n) • volume|_Ω` (`Complex.bedfordTaylorMeasure_add_norm_sq_ge`).
2. **Smooth-maximum cutoff integration by parts**: if `u < v` on `tsupport η \ interior {η = 1}` for a `C²` compactly supported test function `η` in `Ω`, then `∫_Ω η d(dd^c max(u, v))^n = ∫_Ω η d(dd^c v)^n` (`Complex.bedfordTaylorMeasure_max_cutoff_integral_eq`).
3. **Bedford–Taylor comparison principle**: `Complex.bedfordTaylor_comparison_principle_of_riesz`.

**Main declarations**

- `Complex.bedfordTaylorMeasure_add_norm_sq_ge`
- `Complex.bedfordTaylorMeasure_max_cutoff_integral_eq`
- `Complex.bedfordTaylor_comparison_principle_of_riesz`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Bedford–Taylor pluripotential complex Monge–Ampère comparison principle on bounded open domains in C^n. (3 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982; Cegrell & Persson 1992)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*; [Cegrell & Persson 1992](https://doi.org/10.1307/mmj/1029004461), *The Dirichlet problem for the complex Monge-Ampère operator: stability in L^2*


### Bedford–Taylor Monge–Ampère Measure Existence, Weak Continuity, and Homogeneity

`PaperLib.Analysis.ComplexHessian.BedfordTaylorExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BedfordTaylorExistence.lean) · 7 public theorems · 5 definitions · 1,392 lines

Constructive existence (under standard Lean axioms) of the Bedford–Taylor pluripotential Monge–Ampère measure $(dd^c u)^n$ for every continuous plurisubharmonic function `u` on an open subset `Ω ⊆ EuclideanSpace ℂ (Fin n)`:

1. **Weak stability and Cauchyness of smooth approximations**: `Complex.tendsto_sub_integral_complexHessianOp_of_tendstoLocallyUniformlyOn` and `Complex.cauchySeq_integral_complexHessianOp_of_tendstoLocallyUniformlyOn`.
2. **Riesz–Markov–Kakutani construction and characterization**: `Complex.bedfordTaylorRieszMeasure`, `Complex.isBedfordTaylorMeasureOn_bedfordTaylorRieszMeasure`, `Complex.bedfordTaylorRieszMeasure_eq_bedfordTaylorMeasure`.
3. **Weak continuity, constant translation invariance, and homogeneity**: `Complex.isBedfordTaylorMeasureOn_tendstoLocallyUniformlyOn`, `Complex.bedfordTaylorMeasure_add_const`, and `Complex.bedfordTaylorMeasure_smul`.

**Main declarations**

- `Complex.tendsto_sub_integral_complexHessianOp_of_tendstoLocallyUniformlyOn`, `Complex.cauchySeq_integral_complexHessianOp_of_tendstoLocallyUniformlyOn`
- `Complex.bedfordTaylorRieszMeasure`, `Complex.isBedfordTaylorMeasureOn_bedfordTaylorRieszMeasure`, `Complex.bedfordTaylorRieszMeasure_eq_bedfordTaylorMeasure`
- `Complex.isBedfordTaylorMeasureOn_tendstoLocallyUniformlyOn`, `Complex.bedfordTaylorMeasure_add_const`, `Complex.bedfordTaylorMeasure_smul`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for existence, weak continuity, and homogeneity of the Bedford–Taylor complex Monge–Ampère measure for continuous plurisubharmonic functions. (7 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982; Kołodziej 1998)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*; [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Bedford–Taylor Pluripotential Theory: Existence, Comparison, and Ball Dirichlet Solvability

`PaperLib.Analysis.ComplexHessian.BedfordTaylorTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/BedfordTaylorTheory.lean) · 15 public theorems · 0 definitions · 421 lines

Unconditional standard-Lean-axioms formalization of the pluripotential Monge–Ampère theorems of Eric Bedford and B. A. Taylor (*Invent. Math.* **37**, 1976, pp. 1–44; *Acta Math.* **148**, 1982, pp. 1–40) on `EuclideanSpace ℂ (Fin n)` with Lebesgue measure `MeasureTheory.volume` and smooth density $2^n \det(\partial\bar\partial \varphi) = 2^n H_n[\varphi]$:

1. **Existence and weak continuity of $(dd^c u)^n$** (`Complex.exists_isBedfordTaylorMeasureOn`): for every open set `Ω ⊆ ℂⁿ` and every continuous plurisubharmonic function `u` on `Ω`, there exists a (unique) Borel measure `μ` satisfying `Complex.IsBedfordTaylorMeasureOn Ω u μ`, constructed unconditionally via `Complex.bedfordTaylorRieszMeasure`. Combining this with standard-Lean-axioms uniqueness and mollification in `PaperLib.Analysis.ComplexHessian.BedfordTaylor` yields `Complex.isBedfordTaylorMeasureOn_bedfordTaylorMeasure`, `Complex.bedfordTaylorMeasure_restrict_self`, and open-subset locality `Complex.bedfordTaylorMeasure_restrict_eq_of_eqOn`.
2. **Pluripotential comparison principle** (`Complex.bedfordTaylor_comparison_principle`): for `1 ≤ n` and bounded open `Ω ⊆ ℂⁿ`, if `u, v ∈ C(closure Ω)` are plurisubharmonic on `Ω` with `(dd^c v)^n|_Ω ≤ (dd^c u)^n|_Ω` and `u ≤ v` on `frontier Ω`, then `u ≤ v` on `Ω` (and on `closure Ω`, `Complex.bedfordTaylor_comparison_principle_closure`, with Euclidean-ball specialization `Complex.bedfordTaylor_comparison_principle_ball`).
3. **Dirichlet problem on Euclidean balls** (`Complex.bedfordTaylor_exists_dirichlet_ball`): for `1 ≤ n`, `z₀ ∈ ℂⁿ`, `r > 0`, continuous nonnegative `f` on `closedBall z₀ r`, and continuous boundary data `g` on `sphere z₀ r`, there exists `u ∈ C(closedBall z₀ r)` plurisubharmonic on `ball z₀ r` solving `(dd^c u)^n = f dV` on `ball z₀ r` with `u = g` on `sphere z₀ r` (unique on `closedBall z₀ r` via `Complex.eqOn_closedBall_of_isPluripotentialMASol_ball`).
4. **Base cases and hypothesis-sharpness counterexamples (under standard Lean axioms)**: smooth uniqueness on Euclidean balls (`Complex.eqOn_closedBall_of_smooth_ball_ma`), failure of `Complex.bedfordTaylor_comparison_principle` at `n = 0` (`Complex.not_bedfordTaylor_comparison_dim_zero`), on unbounded open domains (`Complex.not_bedfordTaylor_comparison_unbounded`), and without plurisubharmonicity of `u` in nonlinear dimension `n = 2` (`Complex.not_smooth_ball_comparison_without_psh`), and failure of `Complex.bedfordTaylor_exists_dirichlet_ball` at `n = 0` (`Complex.not_bedfordTaylor_dirichlet_ball_dim_zero`).

**Main declarations**

- `Complex.exists_isBedfordTaylorMeasureOn`, `Complex.isBedfordTaylorMeasureOn_bedfordTaylorMeasure`, `Complex.bedfordTaylorMeasure_restrict_self`, `Complex.bedfordTaylorMeasure_restrict_eq_of_eqOn`.
- `Complex.bedfordTaylor_comparison_principle`, `Complex.bedfordTaylor_comparison_principle_closure`, `Complex.bedfordTaylor_comparison_principle_ball`, `Complex.eqOn_closedBall_of_isPluripotentialMASol_ball`.
- `Complex.bedfordTaylor_exists_dirichlet_ball`, `Complex.existsUnique_isPluripotentialMASol_ball`.
- Base cases (under standard Lean axioms) & sharpness counterexamples: `Complex.eqOn_closedBall_of_smooth_ball_ma`, `Complex.not_bedfordTaylor_comparison_dim_zero`, `Complex.not_bedfordTaylor_comparison_unbounded`, `Complex.not_bedfordTaylor_dirichlet_ball_dim_zero`, `Complex.not_smooth_ball_comparison_without_psh`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unified Bedford–Taylor pluripotential Monge–Ampère theory: measure existence, comparison principle, and ball Dirichlet solvability. (15 declarations; Bedford & Taylor 1976; Bedford & Taylor 1982; Kołodziej 1998)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*; [Kołodziej 1998](https://doi.org/10.1007/bf02392879), *The complex Monge-Ampère equation*


### Chern–Levine–Nirenberg Inequality and Smooth Plurisubharmonic Mollification

`PaperLib.Analysis.ComplexHessian.ChernLevineNirenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/ChernLevineNirenberg.lean) · 6 public theorems · 1 definitions · 998 lines

Standard Lean axioms for positive Radon measure comparison, $C^3$ plurisubharmonic mollification and $C^2$ Hessian approximation on compact subsets, and the Chern–Levine–Nirenberg (CLN) mass inequality for polarized complex Monge–Ampère forms on `EuclideanSpace ℂ (Fin n)`:

1. **Positive measure domination from compactly supported integrals**: `Complex.measure_restrict_le_of_integral_cc_le`.
2. **Smooth plurisubharmonic mollification and $C^2$ Hessian approximation**: `Complex.exists_c3_psh_tendstoUniformlyOn` and `Complex.exists_c3_psh_near_c2`.
3. **Loewner Hessian bounds and continuity of polarized Levi determinants**: `Complex.leviMatrix_posSemidef_bounds_of_contDiff_hasCompactSupport` and `Complex.continuousOn_polarizedDet_leviMatrix`.
4. **Chern–Levine–Nirenberg (CLN) mass inequality**: `Complex.exists_cln_bound_polarizedDet`.

**Main declarations**

- `Complex.measure_restrict_le_of_integral_cc_le`
- `Complex.exists_c3_psh_tendstoUniformlyOn`, `Complex.exists_c3_psh_near_c2`
- `Complex.leviMatrix_posSemidef_bounds_of_contDiff_hasCompactSupport`, `Complex.continuousOn_polarizedDet_leviMatrix`, `Complex.exists_cln_bound_polarizedDet`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for smooth plurisubharmonic mollification and the Chern–Levine–Nirenberg mass inequality for polarized complex Monge–Ampère forms. (6 declarations; Chern, Levine & Nirenberg 2015; Bedford & Taylor 1982)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Chern, Levine & Nirenberg 2015](https://doi.org/10.1515/9781400871230-007), *Intrinsic norms on a complex manifold*; [Bedford & Taylor 1982](https://doi.org/10.1007/bf02392348), *A new capacity for plurisubharmonic functions*


### Smooth $m$-Subharmonic Functions, Strongly $m$-Pseudoconvex Domains, and Viscosity Solutions

`PaperLib.Analysis.ComplexHessian.Domain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/Domain.lean) · 40 public theorems · 6 definitions · 593 lines

Foundational notions of complex $m$-Hessian potential theory on `EuclideanSpace ℂ (Fin n)`:

1. **$C^2$ $m$-subharmonic functions**: `Complex.IsSmoothMSubharmonicOn` and `Complex.IsStrictSmoothMSubharmonicOn`, their monotonicity and algebraic closure, the inclusion of $C^2$ plurisubharmonic functions, and positive/negative squared-norm witnesses.
2. **Strongly $m$-pseudoconvex domains**: `Complex.IsStronglyMPseudoconvexDomain` via a $C^2$ exhaustion function $\rho$ with nonvanishing boundary differential, strict Hermitian Gårding positivity on a neighborhood of $\overline{\Omega}$, and normalized lower bound $S_k(\partial\bar\partial\rho) \ge 1$ on $\Omega$, together with Euclidean ball witnesses and non-tautology obstructions (`∅` and `Set.univ`).
3. **Complex $m$-Hessian viscosity solutions**: `Complex.IsComplexHessianViscSub`, `Complex.IsComplexHessianViscSuper`, and `Complex.IsComplexHessianViscSol`, together with their exact $C^2$ equivalences against classical $m$-subharmonic differential inequalities and equations via Hermitian Gårding PSD monotonicity.

**Main declarations**

- **$C^2$ $m$-subharmonic functions**: `Complex.IsSmoothMSubharmonicOn`, `Complex.IsStrictSmoothMSubharmonicOn`, `Complex.IsSmoothMSubharmonicOn.mono_order`, `Complex.isSmoothMSubharmonicOn_of_isPlurisubharmonicOn`, `Complex.isSmoothMSubharmonicOn_norm_sq`, `Complex.isStrictSmoothMSubharmonicOn_norm_sq`, `Complex.isSmoothMSubharmonicOn_add_const`, `Complex.isSmoothMSubharmonicOn_smul`, `Complex.not_isSmoothMSubharmonicOn_neg_norm_sq`.
- **Strongly $m$-pseudoconvex domains**: `Complex.IsStronglyMPseudoconvexDomain`, `Complex.IsStronglyMPseudoconvexDomain.isOpen`, `Complex.IsStronglyMPseudoconvexDomain.isBounded`, `Complex.IsStronglyMPseudoconvexDomain.nonempty`, `Complex.isStronglyMPseudoconvexDomain_ball`, `Complex.not_isStronglyMPseudoconvexDomain_empty`, `Complex.not_isStronglyMPseudoconvexDomain_univ`.
- **Viscosity subsolutions, supersolutions, and solutions**: `Complex.IsComplexHessianViscSub`, `Complex.IsComplexHessianViscSuper`, `Complex.IsComplexHessianViscSol`, `Complex.isComplexHessianViscSub_iff_of_contDiffOn`, `Complex.isComplexHessianViscSuper_iff_of_contDiffOn`, `Complex.isComplexHessianViscSol_iff_of_contDiffOn`, `Complex.isComplexHessianViscSol_norm_sq`, `Complex.not_isComplexHessianViscSub_neg_norm_sq`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for smooth m-subharmonic functions, strongly m-pseudoconvex domains, and viscosity solutions for complex Hessian equations. (40 declarations; Blocki 2005; Lu 2013; Crandall, Ishii & Lions 1992)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Blocki 2005](https://doi.org/10.5802/aif.2137), *Weak solutions to the complex Hessian equation*; [Lu 2013](https://doi.org/10.1016/j.jfa.2013.01.001), *Viscosity solutions to complex Hessian equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Hermitian Gårding Cones and the Complex $m$-Hessian Operator

`PaperLib.Analysis.ComplexHessian.GardingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/GardingCone.lean) · 44 public theorems · 6 definitions · 897 lines

Elementary symmetric invariants `Complex.hermitianElemSymm` of complex $n \times n$ matrices, closed and open Hermitian Gårding cones `Complex.IsHermitianGarding` and `Complex.IsStrictHermitianGarding`, Hermitian Gårding monotonicity under positive semidefinite addition, and the complex $m$-Hessian differential operator `Complex.complexHessianOp` on `EuclideanSpace ℂ (Fin n)` with its $m = 1$ Laplacian bridge.

**Main declarations**

- **Hermitian elementary symmetric invariants**: `Complex.hermitianElemSymm`, `Complex.hermitianElemSymm_one`, `Complex.hermitianElemSymm_self`, `Complex.hermitianElemSymm_one_matrix`, `Complex.hermitianElemSymm_zero_matrix`, `Complex.hermitianElemSymm_smul`, `Complex.hermitianElemSymm_conj_unitary`, `Complex.hermitianElemSymm_map_ofReal`, `Complex.hermitianElemSymm_diagonal`, `Complex.hermitianElemSymm_eq_sum_eigenvalues`.
- **Hermitian Gårding cones & PSD monotonicity**: `Complex.IsHermitianGarding`, `Complex.IsStrictHermitianGarding`, `Complex.IsHermitianGarding.mono_order`, `Complex.isHermitianGarding_of_posSemidef`, `Complex.isStrictHermitianGarding_of_posDef`, `Complex.IsHermitianGarding.smul`, `Complex.IsHermitianGarding.conj_unitary`, `Complex.IsHermitianGarding.add_posSemidef`, `Complex.hermitianElemSymm_le_add_posSemidef`.
- **Complex $m$-Hessian operator**: `Complex.complexHessianOp`, `Complex.complexHessianOp_const`, `Complex.complexHessianOp_zero`, `Complex.complexHessianOp_norm_sq`, `Complex.complexHessianOp_add_const`, `Complex.complexHessianOp_smul`, `Complex.complexHessianOp_one_eq_quarter_laplacian`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for elementary symmetric invariants of Hermitian matrices, Hermitian Gårding cones, and the complex m-Hessian operator. (44 declarations; Gårding 1959; Blocki 2005; Li 2004)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*; [Blocki 2005](https://doi.org/10.5802/aif.2137), *Weak solutions to the complex Hessian equation*; [Li 2004](https://doi.org/10.4310/ajm.2004.v8.n1.a8), *On the Dirichlet problems for symmetric function equations of the eigenvalues of the complex Hessian*


### Hermitian Minkowski Determinant Inequality and Real–Complex Hessian Comparison

`PaperLib.Analysis.ComplexHessian.Minkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/Minkowski.lean) · 47 public theorems · 4 definitions · 909 lines

Hermitian Minkowski determinant inequality and concavity of `A ↦ (det A).re ^ (1 / n)` on the positive semidefinite cone of complex Hermitian matrices, together with the standard real complex structure matrix `J`, the real-symmetric-to-Hermitian averaging map `Complex.realSymmToHermitian`, the block determinant identity `det ((M + Jᵀ M J) / 2) = (det (realSymmToHermitian M)).re ^ 2`, the real-to-complex determinant comparison `det M ≤ (det (realSymmToHermitian M)).re ^ 2`, and its specialization to the real and complex Hessians of functions on `EuclideanSpace ℂ (Fin n)`.

**Main declarations**

- **Hermitian determinant positivity & Minkowski inequality**: `Complex.det_im_eq_zero_of_isHermitian`, `Complex.det_re_nonneg_of_posSemidef`, `Complex.det_re_pos_of_posDef`, `Complex.det_re_rpow_add_ge`, `Complex.rpow_det_re_add_ge`, `Complex.rpow_det_add_ge_real`, `Complex.concaveOn_det_re_rpow`, `Complex.concaveOn_rpow_det_re`.
- **Complex structure & real-to-Hermitian block determinant**: `Complex.complexStructureMatrix`, `Complex.complexStructureMatrix_transpose`, `Complex.complexStructureMatrix_mul_self`, `Complex.complexStructureMatrix_transpose_mul_self`, `Complex.complexStructureMatrix_det`, `Complex.realSymmToHermitian`, `Complex.realSymmToHermitian_isHermitian`, `Complex.realSymmToHermitian_posSemidef`, `Complex.realSymmToHermitian_posDef`, `Complex.det_half_add_conj_complexStructureMatrix`, `Complex.det_le_sq_det_re_realSymmToHermitian`, `Complex.rpow_det_le_rpow_det_re_realSymmToHermitian`.
- **Real and complex Hessian comparison on `ℂⁿ`**: `Complex.realHessianMatrix`, `Complex.isHermitian_realHessianMatrix`, `Complex.realSymmToHermitian_realHessianMatrix`, `Complex.det_realHessianMatrix_eq_det_hessianOperator`, `Complex.det_realHessianMatrix_avg_eq`, `Complex.det_realHessianMatrix_le`, `Complex.rpow_det_realHessianMatrix_le`, `Complex.posSemidef_realHessianMatrix_of_convexOn`, `Complex.det_realHessianMatrix_le_of_convexOn`, `Complex.rpow_det_realHessianMatrix_le_of_convexOn`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Hermitian Minkowski determinant inequality and real–complex Hessian comparison. (47 declarations; Gårding 1959; Klimek 1991)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*; [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*


### Polarized Complex Monge–Ampère Forms and Wirtinger Piola Integration by Parts

`PaperLib.Analysis.ComplexHessian.MixedMongeAmpere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/MixedMongeAmpere.lean) · 46 public theorems · 4 definitions · 1,468 lines

Multilinear and differential identities for the Bedford–Taylor complex Monge–Ampère operator on `EuclideanSpace ℂ (Fin n)`:

1. **Polarized matrix determinants and cofactors**: `Complex.polarizedDet` and `Complex.polarizedCofactor`, permutation symmetry, self-evaluation (`n! det A`), determinant multiplication `polarizedDet (fun r ↦ A * M r * B) = det A * det B * polarizedDet M`, Hermitian reality, positive semidefinite nonnegativity (`polarizedDet_re_nonneg_of_posSemidef`), and Loewner monotonicity.
2. **Coordinate Wirtinger calculus and Piola integration by parts**: `Complex.coordWderiv` and `Complex.coordConjWderiv`, divergence-free cofactor identities, and the two-step integration by parts formula `Complex.integral_polarizedDet_leviMatrix_eq_swap` exchanging a compactly supported `C²` test function `χ` with any `C²` slot of a mixed complex Hessian.

**Main declarations**

- `Complex.polarizedDet`, `Complex.polarizedDet_def`, `Complex.polarizedDet_perm`, `Complex.polarizedDet_self`, `Complex.polarizedDet_mul`, `Complex.polarizedDet_im_eq_zero_of_isHermitian`, `Complex.polarizedDet_re_nonneg_of_posSemidef`, `Complex.polarizedDet_re_le_of_sub_posSemidef`, `Complex.abs_polarizedDet_re_update_le`, `Complex.polarizedCofactor`, `Complex.polarizedCofactor_def`, `Complex.polarizedDet_eq_sum_polarizedCofactor`.
- `Complex.coordWderiv`, `Complex.coordConjWderiv`, `Complex.coordWderiv_coordConjWderiv_ofReal`, `Complex.coordConjWderiv_coordWderiv_ofReal`, `Complex.integral_polarizedDet_leviMatrix_eq_swap`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for polarized complex Monge–Ampère forms, matrix cofactors, and Wirtinger Piola integration by parts. (46 declarations; Bedford & Taylor 1976; Blocki 2005; Dinew & Kołodziej 2014)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Blocki 2005](https://doi.org/10.5802/aif.2137), *Weak solutions to the complex Hessian equation*; [Dinew & Kołodziej 2014](https://doi.org/10.2140/apde.2014.7.227), *A priori estimates for complex Hessian equations*


### Radial Mollification and Second-Order Taylor Limits for Semi-Concave PSH Functions

`PaperLib.Analysis.ComplexHessian.SemiConcaveMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/SemiConcaveMA.lean) · 17 public theorems · 1 definitions · 1,283 lines

Standard Lean axioms for radial smooth mollification of continuous plurisubharmonic and semi-concave functions on `EuclideanSpace ℂ (Fin n)`, pointwise second-order Taylor (`T₂`) convergence of real Hessians, Levi matrices, and complex $m$-Hessian operators, and spectral / plurisubharmonicity properties of quadratic models:

1. **Radial mollification of PSH and semi-concave functions**: `Complex.isPlurisubharmonicOn_radialMollification`, `Complex.isSemiConcaveOn_radialMollification`, `Complex.posSemidef_sub_leviMatrix_radialMollification`, `Complex.complexHessianOp_radialMollification_le`.
2. **Pointwise second-order Taylor limit of `leviMatrix` and `complexHessianOp`**: `Complex.integral_sub_mul_rescaledMollifier_symm_eq_zero`, `Complex.tendsto_fderiv_fderiv_radialMollification_of_isLittleO`, `Complex.tendsto_leviMatrix_radialMollification_of_isLittleO`, `Complex.tendsto_complexHessianOp_radialMollification_of_isLittleO`, `Complex.posSemidef_leviMatrix_of_isLittleO`.
3. **Truncated ball mollification and quadratic-model spectral lemmas**: `Complex.exists_mollified_psh_of_isSemiConcaveOn`, `Complex.posDef_of_posSemidef_of_det_re_pos`, `Complex.exists_pos_sub_posDef_of_posDef`, `Complex.leviMatrix_quad_add_mul_norm_sq`, `Complex.isPlurisubharmonicOn_quad_add_mul_norm_sq`, `Complex.tendsto_complexHessianOp_quad_add_mul_norm_sq`, `Complex.isPlurisubharmonicOn_quad_sub_mul_norm_sq`, `Complex.tendsto_complexHessianOp_quad_sub_mul_norm_sq`.

**Public declarations** (extracted from source; the module docstring lists none)

`isPlurisubharmonicOn_radialMollification`, `isSemiConcaveOn_radialMollification`, `posSemidef_sub_leviMatrix_radialMollification`, `complexHessianOp_radialMollification_le`, `integral_sub_mul_rescaledMollifier_symm_eq_zero`, `tendsto_fderiv_fderiv_radialMollification_of_isLittleO`, `tendsto_leviMatrix_radialMollification_of_isLittleO`, `tendsto_complexHessianOp_radialMollification_of_isLittleO`, `posSemidef_leviMatrix_of_isLittleO`, `exists_mollified_psh_of_isSemiConcaveOn`, `posDef_of_posSemidef_of_det_re_pos`, `exists_pos_sub_posDef_of_posDef`, `leviMatrix_quad_add_mul_norm_sq`, `isPlurisubharmonicOn_quad_add_mul_norm_sq`, `tendsto_complexHessianOp_quad_add_mul_norm_sq`, `isPlurisubharmonicOn_quad_sub_mul_norm_sq`, `tendsto_complexHessianOp_quad_sub_mul_norm_sq`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for radial mollification and second-order Taylor limits for semi-concave plurisubharmonic functions and complex m-Hessian operators. (17 declarations; Eyssidieux, Guedj & Zeriahi 2011; Lu 2013; Dinew & Kołodziej 2014)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Eyssidieux, Guedj & Zeriahi 2011](https://doi.org/10.1002/cpa.20364), *Viscosity solutions to degenerate complex Monge-Ampère equations*; [Lu 2013](https://doi.org/10.1016/j.jfa.2013.01.001), *Viscosity solutions to complex Hessian equations*; [Dinew & Kołodziej 2014](https://doi.org/10.2140/apde.2014.7.227), *A priori estimates for complex Hessian equations*


### Smooth Unit-Ball Bedford–Taylor Dirichlet Existence

`PaperLib.Analysis.ComplexHessian.SmoothDirichletMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/SmoothDirichletMA.lean) · 1 public theorems · 1 definitions · 799 lines

Standard Lean axioms proof of existence for the Bedford–Taylor pluripotential complex Monge–Ampère Dirichlet problem $(dd^c u)^n = f\,dV$ on the unit ball $B_1(0) \subset \mathbb{C}^n$ ($1 \le n$) with smooth strictly positive right-hand side $f \in C^2(\mathbb{C}^n)$ and smooth boundary datum $g \in C^2(\mathbb{C}^n)$.

**Main declarations**

- `Complex.bedfordTaylor_exists_dirichlet_unitBall_smooth`: existence of a continuous plurisubharmonic pluripotential solution on $B_1(0)$ agreeing with $g$ on $\partial B_1(0)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unit-ball Bedford–Taylor Dirichlet existence with smooth strictly positive right-hand side. (1 declaration; Bedford & Taylor 1976; Cegrell 1984; Li 2004)

**Sources**: [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Guedj & Zeriahi 2016](https://doi.org/10.4171/167), *Degenerate Complex Monge–Ampère Equations*; [Bedford & Taylor 1976](https://doi.org/10.1007/bf01418826), *The Dirichlet problem for a complex Monge-Ampère equation*; [Cegrell 1984](https://doi.org/10.1007/bf01181695), *On the Dirichlet problem for the complex Monge-Ampère operator*; [Li 2004](https://doi.org/10.4310/ajm.2004.v8.n1.a8), *On the Dirichlet problems for symmetric function equations of the eigenvalues of the complex Hessian*


### Subharmonic Radial Mollification, Smooth-Difference Poisson–Jensen, and Sharpness

`PaperLib.Analysis.ComplexHessian.SubharmonicMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ComplexHessian/SubharmonicMollifier.lean) · 36 public theorems · 8 definitions · 1,481 lines

Flags: 1 formalization caveat

Second-moment mollifier constants, singularity-free smooth-difference radial Poisson–Jensen identities, sharp $L^1$ radial-mollification error bounds for $C^2$ subharmonic functions, boundary-collar $O(\delta^{1 + \alpha})$ Hölder estimates, and an explicit $C^2$ annular subharmonic (and plurisubharmonic) sharpness witness on finite-dimensional real inner product spaces (`MeasureTheory`).

**Main declarations**

- `MeasureTheory.mollifierSecondMomentConst`, `MeasureTheory.mollifierSecondMomentConst_nonneg`, `MeasureTheory.mollifierSecondMomentConst_pos`, `MeasureTheory.mollifierSecondMomentConst_normalizedRadialBump_pos`, `MeasureTheory.integral_norm_sq_mul_rescaledMollifier`: normalized second-moment constant $c_2(\varphi) = \frac{1}{2 \dim E} \int_E \|y\|^2 \varphi(y)\,\mathrm{d}y$ and strict positivity.
- `MeasureTheory.radialMollifierPotential`, `MeasureTheory.radialMollifierPotential_nonneg`, `MeasureTheory.radialMollifierPotential_eq_zero_of_le_norm`, `MeasureTheory.contDiff_radialMollifierPotential`, `MeasureTheory.laplacian_radialMollifierPotential`, `MeasureTheory.integral_radialMollifierPotential`, `MeasureTheory.radialMollification_sub_radialMollification_eq_integral_laplacian`: singularity-free smooth-difference radial potential solving $\Delta w_{\varepsilon, \delta} = \varphi_\delta - \varphi_{\varepsilon\delta}$ in every dimension $\dim E \ge 1$ and the exact Poisson–Jensen identity $u^\delta(x) - u^{\varepsilon\delta}(x) = \int_E w_{\varepsilon, \delta}(y)\,\Delta u(x - y)$.
- `MeasureTheory.le_radialMollification_of_laplacian_nonneg`, `MeasureTheory.integrableOn_radialMollification_sub_and_setIntegral_le`, `MeasureTheory.setIntegral_radialMollification_sub_le_of_laplacian_nonneg`, `MeasureTheory.setIntegral_shrunkDomain_two_mul_radialMollification_sub_le`, `MeasureTheory.setIntegral_radialMollification_normalizedRadialBump_sub_le`, `MeasureTheory.setIntegral_shrunkDomain_two_mul_radialMollification_normalizedRadialBump_sub_le`: sub-mean-value inequality and sharp repaired $L^1$ mollification error bounds on $\Omega_\delta$ and $\Omega_{2\delta}$.
- `MeasureTheory.abs_radialMollification_sub_le_of_hasBoundaryHolderOnWith`, `MeasureTheory.setIntegral_collar_radialMollification_sub_le`, `MeasureTheory.setIntegral_shrunkDomain_radialMollification_sub_le_rpow_one_add`: boundary-collar $O(\delta^{1 + \alpha})$ estimate and combined interior-plus-collar $O(\delta^{1 + \alpha})$ total $L^1$ mollification bound.
- `MeasureTheory.radialAnnularSubharmonic`, `MeasureTheory.contDiff_radialAnnularSubharmonic`, `MeasureTheory.laplacian_radialAnnularSubharmonic_nonneg`, `MeasureTheory.isPlurisubharmonicOn_radialAnnularSubharmonic`, `MeasureTheory.shrunkDomain_ball_eq_ball`, `MeasureTheory.setIntegral_radialMollification_radialAnnularSubharmonic_pos`, `MeasureTheory.exists_contDiff_laplacian_nonneg_setIntegral_mollification_pos_laplacian_zero`, `MeasureTheory.exists_plurisubharmonic_setIntegral_mollification_pos_laplacian_zero`: explicit $C^2$ annular subharmonic / plurisubharmonic counterexample refuting the shrunk-domain Laplacian RHS for every constant.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for radial mollification of subharmonic functions, smooth-difference Poisson–Jensen identities, and L^1 mollification error bounds. (36 declarations; Klimek 1991; Hörmander 1973)

**Sources**: [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Klimek 1991](https://doi.org/10.1093/oso/9780198535683.001.0001), *Pluripotential Theory*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*


