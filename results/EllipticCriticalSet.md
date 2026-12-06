# Elliptic Critical Set

Area `PaperLib.Analysis.EllipticCriticalSet` of DeepMind's PaperLib: 23 modules, 399 public theorems, 78 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptedFrequency` | 19 | Adapted Solid-Ball Frequency, Doubling Transfer, and Upgraded Harmonic Approximation |
| `Basic` | 63 | Uniformly Elliptic Matrix Fields, Weak Divergence-Form Solutions, and Critical Sets |
| `Counterexample` | 39 | Low-Dimensional Critical-Set Rigidity and Simon's Three-Dimensional Example |
| `DiscreteReifenberg` | 1 | Discrete Reifenberg Packing Theorem |
| `Doubling` | 28 | Normalized Ball Oscillation Doubling and Quantitative Unique Continuation |
| `EllipticApproximation` | 29 | Adapted Coordinates, Interior Schauder Estimates, and Harmonic Approximation |
| `EllipticFrequency` | 2 | Elliptic Frequency Bridging, Jones `β²` Bound, and Off-Plane Stability |
| `FrequencyBridge` | 12 | Normal-Coordinate Rescaling and Harmonic Frequency-Bridge Estimates |
| `HarmonicBeta` | 14 | Harmonic Compactness and Quantitative Jones `β²_{d-2}` Bounds |
| `HarmonicCompactness` | 1 | Harmonic Compactness and Off-Plane Gradient Positivity |
| `HarmonicPinching` | 3 | Harmonic Solid-Ball Frequency Pinching |
| `HarmonicRigidity` | 1 | Harmonic ODE Rigidity at a Critical Point |
| `HolderBound` | 24 | Scale-Normalized Unit-Ball Critical-Set Bounds and Local-to-Global Reductions |
| `HuangJiang` | 20 | The Huang–Jiang Critical-Set Theorem and Unconditional Corollaries |
| `HuangJiangProof` | 1 | Proof of the Huang–Jiang Hölder Critical-Set Bound |
| `JonesBeta` | 27 | Discrete Mass, Jones `β`-Numbers, Non-Degenerate Plane Tilts, and Tube Packings |
| `PlaneTilt` | 23 | Normal-Frame Affine `k`-Plane Geometry and Tilt Lemma |
| `Pushforward` | 10 | Diffeomorphism, Boundary-Collar, and Covering Estimates for Critical Sets |
| `ReifenbergChain` | 10 | Multi-Scale Reifenberg Map Chains |
| `ReifenbergMap` | 11 | Single-Scale Reifenberg Gluing Map and Local Section Propagation |
| `ReifenbergPartition` | 30 | Cubic-Hermite Radial Bumps and `C^{1,1}` Partitions of Unity |
| `ReifenbergTree` | 30 | Multi-Scale Reifenberg Tree and Sub-Chain Packing |
| `SphericalExpansion` | 1 | Solid-Ball Spherical Harmonic Expansions and Parseval Identities |

### Adapted Solid-Ball Frequency, Doubling Transfer, and Upgraded Harmonic Approximation

`PaperLib.Analysis.EllipticCriticalSet.AdaptedFrequency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/AdaptedFrequency.lean) · 19 public theorems · 5 definitions · 1,481 lines

This module develops the $A(x)^{1/2}$-adapted solid-ball oscillation and doubling frequency for weak solutions $u$ of variable-coefficient divergence-form elliptic equations $\mathrm{div}(A \nabla u) = 0$, proves doubling comparability and dyadic monotonicity under standard Lean axioms, and establishes a general-radius upgraded harmonic approximation with $L^\infty(\overline{B_{r_0}})$ error strictly smaller than $\varepsilon^{2/(d+2)}$.

**Main definitions**

- `adaptedOsc`, `adaptedFreq`, `freqErrExp`, `modFreq`: $A(x)^{1/2}$-adapted solid-ball $L^2$ oscillation, raw doubling frequency, error exponent $2\alpha/(d+2)$, and modified frequency $\Theta(x, r) = \widetilde{N}_u(x, r) + C_{\mathrm{mod}} r^{\beta}$.
- `Internal.ellipticDyadicShift`: elliptic dyadic scale shift $k_\lambda$ ensuring $\lambda^{-1/2} \le 2^{k_\lambda}$.

**Main results**

- `integral_ball_ellipticSqrtCLM_sandwich`: two-sided change-of-variables sandwich for integrals over $A(x)^{1/2}$-adapted balls.
- `adaptedOsc_pos_and_doubling`, `adaptedFreq_le_raw_bound`, `adaptedOsc_mono_le`: positivity, doubling comparability, and radius monotonicity for `adaptedOsc` and `adaptedFreq`.
- `exists_upgraded_harmonic_approx`: general-radius frozen-coefficient harmonic approximation on $0 < r_0 < r_1 < R_1 < R_2$ with $C^1(\overline{B_{r_1}})$ gradient error $O(\varepsilon^{2\alpha/(d+2\alpha)} S)$ and $L^\infty(\overline{B_{r_0}})$ error $O(\varepsilon^{(2 + d p_1)/(d+2)} S)$.
- `exists_monotone_adapted_freq`, `modFreq_le_two_pow_mul`: positivity, uniform two-sided bounds, and dyadic monotonicity of `modFreq`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms covering solid-ball oscillation calculus, Jacobian determinant change-of-variables bounds, adapted doubling transfer, general-radius upgraded frozen-coefficient harmonic approximation, and uniform two-sided bounds and dyadic monotonicity of the modified adapted frequency. (19 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Uniformly Elliptic Matrix Fields, Weak Divergence-Form Solutions, and Critical Sets

`PaperLib.Analysis.EllipticCriticalSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/Basic.lean) · 63 public theorems · 7 definitions · 1,019 lines

This module develops coefficient predicates, distributional $C^1$ weak-solution theory, and critical-set calculus for divergence-form elliptic operators $\mathrm{div}(A \nabla u) = 0$:

1. **Uniformly elliptic symmetric matrix fields and entrywise Hölder bounds**: `IsUniformlyEllipticMatrixField`, its equivalence with `TauCeti.PDE.UniformlyEllipticOn` via symmetric polarization, two-constant normalization `ellipticityRatioConst`, and `HasHolderMatrixBound` bridged to `HolderOnWith` and `TauCeti.PDE.matrixBilinearForm`.
2. **Distributional $C^1$ weak divergence-form solutions**: `IsWeakDivFormSolutionOn` on open subsets of `EuclideanSpace ℝ (Fin d)`, coordinate-free gradient bilinear equivalence, explicit Bochner integrability guard, linearity, classical divergence and Laplacian bridges, constant-coefficient affine solutions, affine rescaling equivalence, and a smooth non-solution witness.
3. **Critical, singular, and boundary critical sets on real normed spaces**: `ellipticCriticalSet`, `ellipticSingularSet`, and `boundaryCriticalSet`, pointwise and open differentiable characterizations, Hilbert-space gradient characterization via `TauCeti.gradient_eq_zero_iff`, affine rescaling identities, and closedness up to the boundary.

**Main declarations**

- `IsUniformlyEllipticMatrixField`, `isUniformlyEllipticMatrixField_iff_uniformlyEllipticOn`, `IsUniformlyEllipticMatrixField.uniformlyEllipticOn`, `ellipticityRatioConst`, `isUniformlyEllipticMatrixField_ellipticityRatioConst`.
- `HasHolderMatrixBound`, `hasHolderMatrixBound_coe_iff_holderOnWith`, `HasHolderMatrixBound.holderOnWith_matrixBilinearForm`, `HasHolderMatrixBound.continuousOn_entry`, `HasHolderMatrixBound.of_lipschitz_ball`.
- `IsWeakDivFormSolutionOn`, `sum_divForm_eq_matrixBilinearForm_gradient`, `isWeakDivFormSolutionOn_iff_matrixBilinearForm`, `integrableOn_divForm_of_continuousOn`, `isWeakDivFormSolutionOn_of_fderiv_flux_eq_zero`, `IsWeakDivFormSolutionOn.comp_add_smul`, `isWeakDivFormSolutionOn_one_of_laplacian_eq_zero`, `isWeakDivFormSolutionOn_comp_add_smul_iff`, `isWeakDivFormSolutionOn_const_matrix_inner_add_const`, `not_isWeakDivFormSolutionOn_one_sq_coord`.
- `ellipticCriticalSet`, `mem_ellipticCriticalSet_iff_hasFDerivAt_zero`, `ellipticSingularSet`, `ellipticCriticalSet_eq_of_differentiableOn`, `mem_ellipticCriticalSet_iff_gradient`, `fderiv_const_mul_comp_add_smul_add_const`, `image_add_smul_ellipticCriticalSet_inter_ball`, `boundaryCriticalSet`, `boundaryCriticalSet_inter_eq_ellipticCriticalSet_of_isOpen`, `boundaryCriticalSet_eq_of_hasFDerivWithinAt`, `isClosed_boundaryCriticalSet_of_continuousOn`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Uniformly Elliptic Matrix Fields, Weak Divergence-Form Solutions, and Critical Sets. (25 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)
- *theorem, related* — Theorems proved under standard Lean axioms in Uniformly Elliptic Matrix Fields, Weak Divergence-Form Solutions, and Critical Sets. (25 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)
- *theorem, related* — Theorems proved under standard Lean axioms in Uniformly Elliptic Matrix Fields, Weak Divergence-Form Solutions, and Critical Sets. (13 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Low-Dimensional Critical-Set Rigidity and Simon's Three-Dimensional Example

`PaperLib.Analysis.EllipticCriticalSet.Counterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/Counterexample.lean) · 39 public theorems · 4 definitions · 891 lines

This module establishes the low-dimensional and degenerate regimes calibrating codimension-two critical-set bounds for divergence-form elliptic operators $\mathrm{div}(A \nabla u) = 0$, together with Leon Simon's three-dimensional variable-coefficient construction separating the critical set $\mathcal{C}(u)$ from the singular set $\mathcal{S}(u)$:

1. **Affine solutions, constant degeneracy, zero-dimensional collapse, and planar counting**: non-zero affine functions on real inner product spaces have empty critical sets and zero Hausdorff critical-set measure; constant functions have full critical sets and infinite $(d - 2)$-Hausdorff measure on every open ball; in dimension $d = 0$ every function is constant with full critical set; and in dimension $d = 2$ the $(2 - 2)$-Hausdorff measure coincides with `Measure.count` via `TauCeti.hausdorffMeasure_zero_eq_count`, converting measure bounds into finiteness and explicit cardinality bounds.
2. **Unconditional one-dimensional critical-set emptiness**: by the one-dimensional Du Bois--Reymond constancy lemma on open intervals, every non-constant weak solution of $\mathrm{div}(A \nabla u) = 0$ on $B_R(x_0) \subseteq \mathbb{R}^1$ with uniformly elliptic continuous scalar coefficient $A_{00}$ has empty critical set.
3. **Simon's three-dimensional divergence-form example**: for $u_g(x_0, x_1, x_2) = x_0 x_1 + g(x_2)^2$ and the symmetric matrix field $A_a(x)$ with off-diagonal $(0, 1)$-entry $a(x_2)$, the ODE $2 a + (g^2)'' = 0$ produces weak solutions of $\mathrm{div}(A_a \nabla u_g) = 0$; instantiating $g(t) = 1 + \frac{1}{16} \sin t$ and $a(t) = \frac{1}{16} \sin t - \frac{1}{256} (\cos^2 t - \sin^2 t)$ yields a smooth non-constant weak solution with $(\frac{1}{2}, 2)$-elliptic Lipschitz coefficients whose singular set on $\mathbb{R}^3$ is empty while its critical set is infinite and meets $B_2(0) \subset B_4(0)$.

**Main declarations**

- `ellipticCriticalSet_inner_add_const_of_ne_zero`, `hausdorffMeasure_ellipticCriticalSet_inner_add_const_of_ne_zero`, `ellipticCriticalSet_const`, `hausdorffMeasure_codim_two_ball_eq_top`, `hausdorffMeasure_ellipticCriticalSet_const_inter_ball_eq_top`.
- `not_exists_ne_on_zero_dim`, `ellipticCriticalSet_zero_dim`, `hausdorffMeasure_planar_codim_two_eq_count`, `finite_and_ncard_le_of_hausdorffMeasure_planar_le`.
- `ellipticCriticalSet_one_dim_eq_empty`, `hausdorffMeasure_ellipticCriticalSet_one_dim`.
- `simonThreeDimExample`, `contDiff_simonThreeDimExample`, `simonEllipticMatrix`, `contDiff_simonEllipticMatrix_entry`, `ellipticCriticalSet_simonThreeDimExample`, `ellipticSingularSet_simonThreeDimExample`, `isUniformlyEllipticMatrixField_simonEllipticMatrix`, `hasHolderMatrixBound_simonEllipticMatrix`, `isWeakDivFormSolutionOn_simonThreeDimExample`.
- `simonOscillatingWave`, `contDiff_simonThreeDimExample_simonOscillatingWave`, `simonOscillatingCoeff`, `contDiff_simonEllipticMatrix_simonOscillatingCoeff_entry`, `isUniformlyEllipticMatrixField_simonOscillatingCoeff`, `hasHolderMatrixBound_simonOscillatingCoeff`, `isWeakDivFormSolutionOn_simonOscillatingWave`, `exists_ne_on_ball_simonOscillatingWave`, `ellipticSingularSet_simonOscillatingWave`, `infinite_ellipticCriticalSet_simonOscillatingWave`, `nonempty_ellipticCriticalSet_simonOscillatingWave_inter_ball`, `nonempty_diff_critical_singular_simonOscillatingWave`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Low-Dimensional Critical-Set Rigidity and Simon's Three-Dimensional Example. (25 declarations; Hardt & Simon 1989; Cheeger, Naber & Valtorta 2015; Lin 1991)
- *theorem, close match* — Theorems proved under standard Lean axioms in Low-Dimensional Critical-Set Rigidity and Simon's Three-Dimensional Example. (14 declarations; Hardt & Simon 1989; Cheeger, Naber & Valtorta 2015; Lin 1991)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Hardt & Simon 1989](https://doi.org/10.4310/jdg/1214443599), *Nodal sets for solutions of elliptic equations*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Lin 1991](https://doi.org/10.1002/cpa.3160440303), *Nodal sets of solutions of elliptic and parabolic equations*


### Discrete Reifenberg Packing Theorem

`PaperLib.Analysis.EllipticCriticalSet.DiscreteReifenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/DiscreteReifenberg.lean) · 1 public theorems · 1 definitions · 1,400 lines

This module proves the discrete Reifenberg theorem (`discrete_reifenberg_packing`) for `1 ≤ k ≤ d` by strong downward induction on dyadic scales, combining the multi-scale tree and sub-chain packing bounds in `ReifenbergTree.lean` with local tube-covering and rescaled `β`-number packing estimates.

**Public declarations** (extracted from source; the module docstring lists none)

`discrete_reifenberg_packing`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Discrete Reifenberg Packing Theorem. (1 declaration; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Normalized Ball Oscillation Doubling and Quantitative Unique Continuation

`PaperLib.Analysis.EllipticCriticalSet.Doubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/Doubling.lean) · 28 public theorems · 3 definitions · 674 lines

This module develops scale-normalized and contained-subball $L^2$-oscillation doubling predicates on Euclidean space and proves quantitative unique continuation from oscillation doubling alone:

1. **Normalized ball and contained-subball $L^2$-oscillation doubling**: `HasNormalizedBallL2DoublingOn`, `HasSubballL2DoublingOn`, and the totalized-value-safe frequency conversion `doublingFreqOfConst`.
2. **Ball-average equivalence, affine rescaling, and non-vacuity witnesses**: Euclidean ball volume doubling `volume_real_ball_two_mul`, ball-average characterizations `setAverage_ball_two_mul_sub_sq_le_iff` and `hasNormalizedBallL2DoublingOn_iff_setAverage`, frequency/domain monotonicity, affine rescaling `setIntegral_ball_comp_add_smul` and `hasNormalizedBallL2DoublingOn_comp_add_smul_iff`, subball-to-normalized conversion `HasSubballL2DoublingOn.hasNormalizedBallL2DoublingOn`, affine positive witnesses, and radial-hinge counterexamples.
3. **Unique-continuation propagation of constancy and oscillation positivity**: dyadic constancy propagation `eqOn_ball_four_mul_of_setIntegral_sub_sq_eq_zero`, non-constancy equivalence `exists_ne_on_ball_two_mul_iff_four_mul_of_hasNormalizedBallL2DoublingOn`, strict oscillation positivity `setIntegral_ball_sub_sq_pos_of_hasNormalizedBallL2DoublingOn`, and derivative non-constancy `exists_ne_on_ball_iff_exists_fderiv_ne_zero` on real normed spaces.

**Main declarations**

- `HasNormalizedBallL2DoublingOn`, `HasSubballL2DoublingOn`, `doublingFreqOfConst`.
- `volume_real_ball_two_mul`, `setAverage_ball_two_mul_sub_sq_le_iff`, `hasNormalizedBallL2DoublingOn_iff_setAverage`, `setIntegral_ball_comp_add_smul`, `hasNormalizedBallL2DoublingOn_comp_add_smul_iff`.
- `doublingFreqOfConst_nonneg`, `doublingFreqOfConst_eq_zero_iff`, `four_rpow_doublingFreqOfConst`, `le_two_rpow_add_two_mul_doublingFreqOfConst`, `HasSubballL2DoublingOn.hasNormalizedBallL2DoublingOn`.
- `hasNormalizedBallL2DoublingOn_inner_add_const`, `hasSubballL2DoublingOn_inner_add_const`, `exists_nontrivial_hasSubballL2DoublingOn`, `not_hasNormalizedBallL2DoublingOn_radial_hinge`, `not_hasSubballL2DoublingOn_radial_hinge`.
- `eqOn_ball_four_mul_of_setIntegral_sub_sq_eq_zero`, `exists_ne_on_ball_two_mul_iff_four_mul_of_hasNormalizedBallL2DoublingOn`, `setIntegral_ball_sub_sq_pos_of_hasNormalizedBallL2DoublingOn`, `exists_ne_on_ball_iff_exists_fderiv_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Normalized Ball Oscillation Doubling and Quantitative Unique Continuation. (25 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)
- *theorem, close match* — Theorems proved under standard Lean axioms in Normalized Ball Oscillation Doubling and Quantitative Unique Continuation. (3 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Adapted Coordinates, Interior Schauder Estimates, and Harmonic Approximation

`PaperLib.Analysis.EllipticCriticalSet.EllipticApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/EllipticApproximation.lean) · 29 public theorems · 3 definitions · 1,489 lines

1. **Matrix square root**: `ellipticSqrt`, `ellipticSqrtCLM`, algebraic/norm/coercivity bounds, Lipschitz continuity `norm_ellipticSqrtCLM_sub_le`, and Hölder operator-norm bound `norm_toEuclideanCLM_sub_le_of_hasHolderMatrixBound`.

**Public declarations** (extracted from source; the module docstring lists none)

`ellipticSqrt`, `ellipticSqrt_def`, `ellipticSqrt_one`, `ellipticSqrtCLM`, `ellipticSqrtCLM_def`, `ellipticSqrtCLM_apply`, `ellipticSqrtCLM_one`, `ellipticSqrt_isSymm`, `ellipticSqrt_mul_self`, `ellipticSqrt_det_ne_zero`, `ellipticSqrt_inv_isSymm`, `ellipticSqrt_mul_inv`, `ellipticSqrt_inv_mul`, `ellipticSqrtCLM_comp_inv`, `inv_comp_ellipticSqrtCLM`, `norm_ellipticSqrtCLM_sq`, `sqrt_mul_norm_le_ellipticSqrtCLM`, `norm_ellipticSqrtCLM_le_inv_sqrt_mul`, `sqrt_mul_norm_sq_le_inner_ellipticSqrtCLM`, `norm_toEuclideanCLM_ellipticSqrt_inv_apply_le`, `norm_toEuclideanCLM_ellipticSqrt_inv_le`, `norm_ellipticSqrtCLM_sub_le`, `norm_toEuclideanCLM_sub_le_of_hasHolderMatrixBound`, `adaptedMatrix`, `adaptedMatrix_def`, `adaptedMatrix_zero`, `isUniformlyEllipticMatrixField_adaptedMatrix`, `hasHolderMatrixBound_adaptedMatrix`, `isWeakDivFormSolutionOn_adapted`, `exists_w1p_of_isWeakDivFormSolutionOn`, `exists_unit_c1alpha_bound`, `exists_harmonic_approx_unit`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Adapted Coordinates, Interior Schauder Estimates, and Harmonic Approximation. (25 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)
- *theorem, close match* — Theorems proved under standard Lean axioms in Adapted Coordinates, Interior Schauder Estimates, and Harmonic Approximation. (4 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Elliptic Frequency Bridging, Jones `β²` Bound, and Off-Plane Stability

`PaperLib.Analysis.EllipticCriticalSet.EllipticFrequency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/EllipticFrequency.lean) · 2 public theorems · 2 definitions · 1,069 lines

This module connects weak divergence-form solutions of uniformly elliptic PDEs with `C^α` coefficients (`-div(A ∇u) = 0` on `B_4(0)`) to the harmonic compactness, homogeneity pinching, and Jones `β²` machinery. Using the normal-coordinate adapted rescaling `v(y) = u(z + 4 s₁ √A(z) y)`, upgraded `C^1` harmonic approximation, and local `L²` oscillation equivalence, we prove:

1. `exists_elliptic_jonesBetaSq_le`: the `(d - 2)`-dimensional Jones `β²`-number of critical points in `B(z, s)` is controlled by the summed modified frequency drop between `2^(kL + 2) s` and `2^(kL + 3) s`.
2. `exists_elliptic_offPlane_and_freq_close`: quantitative linear independence and small modified frequency pinching at `d - 1` points force the critical set in `B(z, 2s)` into an `εs`-tube around the `(d - 2)`-plane and pin the modified frequency at scale `ρs` within `ε`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_elliptic_jonesBetaSq_le`, `exists_elliptic_offPlane_and_freq_close`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Elliptic Frequency Bridging, Jones β² Bound, and Off-Plane Stability. (2 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Normal-Coordinate Rescaling and Harmonic Frequency-Bridge Estimates

`PaperLib.Analysis.EllipticCriticalSet.FrequencyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/FrequencyBridge.lean) · 12 public theorems · 2 definitions · 1,026 lines

This module develops normal-coordinate rescaling, orthonormal normal-frame pushforwards through symmetric uniformly elliptic matrix square roots, local $L^2$ oscillation transfer, logarithmic oscillation comparison with harmonic approximants, and harmonic frequency-pinching bounds:

1. **Normal-coordinate inverse map**: `PaperLib.Analysis.EllipticCriticalSet.ellipticCoordInv`, left-inverse identities (`ellipticCoordInv_apply_of_isSymm`, `ellipticCoordInv_apply`), norm bounds (`ellipticCoordInv_norm_le_of_isSymm`, `ellipticCoordInv_norm_le`), and self-adjointness `ellipticSqrtCLM_adjoint`.
2. **Orthonormal normal-frame pushforward**: `PaperLib.Analysis.EllipticCriticalSet.exists_pushforward_normalFrame` for any symmetric uniformly elliptic matrix $B$ and `exists_pushforward_normalFrame_at` on arbitrary domains $U$.
3. **Homogeneity defect and frequency closeness**: `PaperLib.Analysis.EllipticCriticalSet.shifted_homogeneity_integral_le` on general domains $U$, and `PaperLib.Analysis.EllipticCriticalSet.homogeneity_lambda_close_to_freq` at arbitrary radii $r > 0$ with $4r < R$.
4. **Oscillation transfer and frequency pinching**: `PaperLib.Analysis.EllipticCriticalSet.sqrt_S_le_mul_sqrt_adaptedOsc`, `PaperLib.Analysis.EllipticCriticalSet.harmonic_log_ratio_close_of_approx`, and `PaperLib.Analysis.EllipticCriticalSet.harmonic_pinching_of_freq_close`.

**Public declarations** (extracted from source; the module docstring lists none)

`ellipticCoordInv`, `ellipticCoordInv_apply_of_isSymm`, `ellipticCoordInv_apply`, `ellipticCoordInv_norm_le_of_isSymm`, `ellipticCoordInv_norm_le`, `ellipticSqrtCLM_adjoint`, `shifted_homogeneity_integral_le`, `homogeneity_lambda_close_to_freq`, `exists_pushforward_normalFrame`, `exists_pushforward_normalFrame_at`, `sqrt_S_le_mul_sqrt_adaptedOsc`, `harmonic_log_ratio_close_of_approx`, `harmonic_pinching_of_freq_close`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Normal-Coordinate Rescaling and Harmonic Frequency-Bridge Estimates. (12 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Harmonic Compactness and Quantitative Jones `β²_{d-2}` Bounds

`PaperLib.Analysis.EllipticCriticalSet.HarmonicBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HarmonicBeta.lean) · 14 public theorems · 0 definitions · 1,215 lines

This module establishes interior regularity, $C^1$-sequential compactness, uniform $L^2$ lower bounds for $d - 1$ orthonormal affine linear ODEs, and the quantitative Jones $\beta^2_{d-2}$ bound for normalized harmonic functions on balls in $\mathbb{R}^d$:

1. **Interior regularity and sequential compactness**: `exists_harmonic_C0_C1_C2_bound` and `exists_harmonic_subseq_tendstoUniformlyOn`.
2. **Uniform ODE lower bound**: `exists_harmonic_ode_lower_bound`.
3. **Quantitative Jones $\beta^2_{d-2}$ estimate**: `exists_harmonic_jonesBetaSq_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_eval_of_tendstoUniformlyOn`, `tendstoUniformlyOn_comp_continuous`, `tendsto_setIntegral_of_tendstoUniformlyOn`, `harmonic_limit_zero_and_L2_ball4`, `eq_zero_of_setIntegral_sq_eq_zero`, `harmonic_not_const_on_ball`, `isCompact_orthonormal_frame_set`, `exists_subseq_or`, `exists_normalFrame_of_span`, `tendsto_harmonicSolidOsc_shift`, `exists_harmonic_C0_C1_C2_bound`, `exists_harmonic_subseq_tendstoUniformlyOn`, `exists_harmonic_ode_lower_bound`, `exists_harmonic_jonesBetaSq_le`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Harmonic Compactness and Quantitative Jones β²_(d-2) Bounds. (14 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Harmonic Compactness and Off-Plane Gradient Positivity

`PaperLib.Analysis.EllipticCriticalSet.HarmonicCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HarmonicCompactness.lean) · 1 public theorems · 0 definitions · 1,447 lines

This module re-exports `PaperLib.Analysis.EllipticCriticalSet.HarmonicBeta` (providing `exists_harmonic_C0_C1_C2_bound`, `exists_harmonic_subseq_tendstoUniformlyOn`, `exists_harmonic_ode_lower_bound`, and `exists_harmonic_jonesBetaSq_le`) and establishes the remaining compactness and homogeneous-rigidity theorem:

- `exists_harmonic_offPlane_grad_pos_and_freq_close`: uniform off-plane gradient positivity and shifted solid-ball frequency inheritance for nearly radially homogeneous harmonic functions near a $\gamma$-nondegenerate $(d - 2)$-plane.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_harmonic_offPlane_grad_pos_and_freq_close`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Harmonic Compactness and Off-Plane Gradient Positivity. (1 declaration; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Harmonic Solid-Ball Frequency Pinching

`PaperLib.Analysis.EllipticCriticalSet.HarmonicPinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HarmonicPinching.lean) · 3 public theorems · 1 definitions · 508 lines

This module establishes exact solid-ball doubling monotonicity and radial homogeneity pinching bounds for harmonic functions on balls in $\mathbb{R}^d$ ($d \ge 2$).

**Main declarations**

- `harmonicSolidOsc`: normalized solid-ball $L^2$ oscillation $\mathcal{H}_h(r)$.
- `harmonic_solidBall_doubling_mono`: exact log-convexity $\mathcal{H}_h(2r)^2 \le \mathcal{H}_h(r) \mathcal{H}_h(4r)$.
- `four_mul_harmonicSolidOsc_le`: lower doubling bound $4 \, \mathcal{H}_h(r) \le \mathcal{H}_h(2r)$.
- `harmonic_homogeneity_error_le_pinching`: quantitative control of the radial homogeneity defect on $B_{2r}(0)$ by the solid-ball doubling-index drop $\theta_h(2r) - \theta_h(r)$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Harmonic Solid-Ball Frequency Pinching. (3 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Harmonic ODE Rigidity at a Critical Point

`PaperLib.Analysis.EllipticCriticalSet.HarmonicRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HarmonicRigidity.lean) · 1 public theorems · 0 definitions · 815 lines

This module establishes the rigidity lemma for harmonic functions needed in the compactness step of the $L^2$-best-approximation theorem: no non-constant harmonic function $h$ on $B_5(0) \subseteq \mathbb{R}^d$ ($d \ge 2$) possessing a critical point $x_0 \in \overline{B_1(0)}$ can satisfy $\langle v_j, \nabla h(z) \rangle + a_j h(z) = b_j$ on the annulus $B_4(0) \setminus \overline{B_2(0)}$ along $d - 1$ orthonormal directions $v_1, \dots, v_{d-1}$.

**Main declarations**

- `harmonic_const_of_critPt_of_indep_linear_ode`: uniqueness/constancy of harmonic functions on $B_5(0)$ with a critical point in $\overline{B_1(0)}$ satisfying $d - 1$ orthonormal affine first-order PDEs on $B_4(0) \setminus \overline{B_2(0)}$.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Harmonic ODE Rigidity at a Critical Point. (1 declaration; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Scale-Normalized Unit-Ball Critical-Set Bounds and Local-to-Global Reductions

`PaperLib.Analysis.EllipticCriticalSet.HolderBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HolderBound.lean) · 24 public theorems · 1 definitions · 731 lines

This module formulates the fixed-parameter scale-normalized unit-ball codimension-two Hausdorff critical-set bound for divergence-form elliptic equations $\mathrm{div}(A \nabla u) = 0$ with Hölder coefficients under normalized ball $L^2$-oscillation doubling, establishes basic parameter monotonicity, one-dimensional critical-set emptiness, combined hypothesis non-vacuity, and planar counting finiteness, and proves parameter equivalences, Lipschitz coefficient extension, arbitrary-ball rescaling, diffeomorphism and boundary-collar transfers, and finite global covering reductions under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Fixed-parameter unit-ball critical-set bound (`2 ≤ d`)**: `HasUniformCriticalSetBound` at $(d, \lambda_0, \alpha, M, N_0)$ restricted to dimensions $d \ge 2$, together with its characterization `hasUniformCriticalSetBound_iff`, dimension guard `HasUniformCriticalSetBound.two_le` / `not_hasUniformCriticalSetBound_of_lt_two`, and parameter monotonicity lemmas (`mono_const`, `mono_ellipticity`, `mono_freq`).
2. **One-dimensional emptiness, non-vacuity, and planar finiteness**: `ellipticCriticalSet_unitBall_one_dim_eq_empty` and `ellipticCriticalSet_unitBall_one_dim_inter_eq_empty` ($d = 1$ emptiness without doubling or negative-dimension Hausdorff measures), `exists_nontrivial_unitBall_elliptic_solution` ($d \ge 2$, $A \equiv I_d$, $u(x) = \langle e_0, x \rangle$), and `HasUniformCriticalSetBound.exists_finite_and_ncard_le_two` ($d = 2$, cardinality bounded by $\lfloor C \rfloor$).
3. **Parameter equivalences and Lipschitz extension**: singular-set inheritance (`HasUniformCriticalSetBound.exists_singularSet_bound`), single-constant $\Lambda \ge 1$ form, contained-subball doubling form via `doublingFreqOfConst`, two-constant $(\lambda_*, \Lambda_*)$ form via `ellipticityRatioConst`, and extension/equivalence from $\alpha \in (0, 1)$ to $\alpha \in (0, 1]$ (`HasUniformCriticalSetBound.lipschitz_of_holder`, `hasUniformCriticalSetBound_of_forall_lt_one`, `forall_hasUniformCriticalSetBound_lt_one_iff_le_one`).
4. **Scale-invariant arbitrary-ball, diffeomorphism, boundary-collar, and global covering bounds**: scale-normalized $M_0 r_0^{-\alpha}$ ball bounds, bounded-radius $0 < r_0 \le R_{\max}$ and fixed-radius center-uniform ball bounds, $C^1$-immersion and Lipschitz boundary-collar bounds, and `Finset`-indexed interior and collar-plus-interior covering estimates.

**Main declarations**

- `HasUniformCriticalSetBound`, `hasUniformCriticalSetBound_iff`, `HasUniformCriticalSetBound.two_le`, `not_hasUniformCriticalSetBound_of_lt_two`, `HasUniformCriticalSetBound.mono_const`, `HasUniformCriticalSetBound.mono_ellipticity`, `HasUniformCriticalSetBound.mono_freq`: fixed-parameter unit-ball codimension-two critical-set predicate (`2 ≤ d`) and basic API.
- `ellipticCriticalSet_unitBall_one_dim_eq_empty`, `ellipticCriticalSet_unitBall_one_dim_inter_eq_empty`, `exists_nontrivial_unitBall_elliptic_solution`, `HasUniformCriticalSetBound.exists_finite_and_ncard_le_two`: unconditional $d = 1$ emptiness, combined non-vacuity witness for $d \ge 2$, and planar finiteness with floor cardinality bound.
- `HasUniformCriticalSetBound.exists_singularSet_bound`, `exists_singleConst_criticalSet_bound_of_hasUniformCriticalSetBound`, `exists_subball_criticalSet_bound_of_hasUniformCriticalSetBound`, `exists_twoConst_criticalSet_bound_of_hasUniformCriticalSetBound`, `HasUniformCriticalSetBound.lipschitz_of_holder`, `hasUniformCriticalSetBound_of_forall_lt_one`, `forall_hasUniformCriticalSetBound_lt_one_iff_le_one`: parameter equivalences and Lipschitz extension.
- `HasUniformCriticalSetBound.exists_scaleNorm_ball_bound`, `HasUniformCriticalSetBound.exists_boundedRadius_ball_bound`, `HasUniformCriticalSetBound.exists_ball_criticalSet_bound`, `HasUniformCriticalSetBound.exists_diffeo_criticalSet_bound`, `HasUniformCriticalSetBound.exists_collar_boundaryCriticalSet_bound`, `HasUniformCriticalSetBound.exists_finset_ball_criticalSet_bound`, `HasUniformCriticalSetBound.exists_finset_collar_boundaryCriticalSet_bound`: arbitrary-ball rescaling, diffeomorphism, boundary-collar, and finite-covering reductions.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Scale-Normalized Unit-Ball Critical-Set Bounds and Local-to-Global Reductions. (24 declarations; Cheeger, Naber & Valtorta 2015; Cheeger & Naber 2013; Logunov 2017)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Cheeger & Naber 2013](https://doi.org/10.1002/cpa.21446), *Quantitative Stratification and the Regularity of Harmonic Maps and Minimal Currents*; [Logunov 2017](https://doi.org/10.4007/annals.2018.187.1.4), *Nodal sets of Laplace eigenfunctions: polynomial upper estimates of the Hausdorff measure*


### The Huang–Jiang Critical-Set Theorem and Unconditional Corollaries

`PaperLib.Analysis.EllipticCriticalSet.HuangJiang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HuangJiang.lean) · 20 public theorems · 0 definitions · 589 lines

This module pairs a connected-domain unique-continuation propagation lemma for contained-subball $L^2$-oscillation doubling with the proved Huang–Jiang theorem (2023) on codimension-two Hausdorff measure bounds for critical sets of divergence-form elliptic equations $\mathrm{div}(A \nabla u) = 0$ with uniformly elliptic $\alpha$-Hölder coefficients, and derives the full suite of unconditional corollaries under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Connected-domain unique continuation**: `eqOn_of_isPreconnected_hasSubballL2DoublingOn` and `exists_ne_on_ball_of_isPreconnected_hasSubballL2DoublingOn` propagate constancy (and equivalently non-constancy) of any continuous function satisfying `HasSubballL2DoublingOn` on a connected open domain $U$ across every open subball $B_r(x_0) \subseteq U$ ($r > 0$).
2. **Canonical Huang–Jiang theorem**: `huangJiang_holder_criticalSet_bound` asserts the scale-normalized unit-ball estimate $\mathcal{H}^{d-2}(\mathcal{C}(u, B_4(0)) \cap B_1(0)) \le C(d, \lambda_0, \alpha, M, N_0)$ for $d \ge 2$, $\lambda_0 \in (0, 1]$, $\alpha \in (0, 1)$, $M \ge 0$, and $N_0 \ge 0$.
3. **Unconditional parameter, classical, geometric, and compact-domain corollaries**: unconditional `PaperLib.Analysis.EllipticCriticalSet.HasUniformCriticalSetBound` across all $d \ge 2$ and $\alpha \in (0, 1]$, Cheeger–Naber–Valtorta Lipschitz ($\alpha = 1$) and classical harmonic ($A \equiv I_d$) estimates, singular-set and planar cardinality bounds, single-constant, subball-doubling, and two-constant forms, scale-normalized, bounded-radius, and fixed-radius arbitrary-ball bounds, $C^1$-diffeomorphism, boundary-collar, and finite-covering estimates, and local codimension-two Hausdorff finiteness (planar finiteness at $d = 2$) on compact subsets of connected open domains.

**Main declarations**

- `eqOn_of_isPreconnected_hasSubballL2DoublingOn`, `exists_ne_on_ball_of_isPreconnected_hasSubballL2DoublingOn`: connected-domain unique-continuation propagation of constancy and non-constancy under contained-subball $L^2$ doubling.
- `huangJiang_holder_criticalSet_bound`: Huang–Jiang Hölder critical-set bound (2023).
- `hasUniformCriticalSetBound_of_two_le`, `cheegerNaberValtorta_lipschitz_criticalSet_bound`, `exists_harmonic_criticalSet_bound`: unconditional `PaperLib.Analysis.EllipticCriticalSet.HasUniformCriticalSetBound` for $d \ge 2$ and $\alpha \in (0, 1]$, Lipschitz, and harmonic critical-set bounds.
- `exists_singularSet_bound`, `exists_planar_criticalSet_finite_and_ncard_le`, `exists_singleConst_criticalSet_bound`, `exists_subball_criticalSet_bound`, `exists_twoConst_criticalSet_bound`: singular-set, planar cardinality, and parameter-variant unit-ball bounds for all $\alpha \in (0, 1]$.
- `exists_scaleNorm_ball_criticalSet_bound`, `exists_boundedRadius_ball_criticalSet_bound`, `exists_ball_criticalSet_bound`, `exists_diffeo_criticalSet_bound`, `exists_collar_boundaryCriticalSet_bound`, `exists_finset_ball_criticalSet_bound`, `exists_finset_collar_boundaryCriticalSet_bound`: scale-invariant arbitrary-ball, diffeomorphism, boundary-collar, and finite-covering bounds.
- `hausdorffMeasure_ellipticCriticalSet_inter_compact_lt_top`, `finite_ellipticCriticalSet_inter_compact_two`: local codimension-two finiteness and planar finiteness on compact subsets of connected open domains.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in The Huang–Jiang Critical-Set Theorem and Unconditional Corollaries. (20 declarations; Cheeger, Naber & Valtorta 2015; Cheeger & Naber 2013; Logunov 2017)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Cheeger & Naber 2013](https://doi.org/10.1002/cpa.21446), *Quantitative Stratification and the Regularity of Harmonic Maps and Minimal Currents*; [Logunov 2017](https://doi.org/10.4007/annals.2018.187.1.4), *Nodal sets of Laplace eigenfunctions: polynomial upper estimates of the Hausdorff measure*


### Proof of the Huang–Jiang Hölder Critical-Set Bound

`PaperLib.Analysis.EllipticCriticalSet.HuangJiangProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/HuangJiangProof.lean) · 1 public theorems · 7 definitions · 1,450 lines

This module proves `huangJiang_holder_criticalSet_bound_proof`, establishing the scale-normalized codimension-two Hausdorff measure bound $$\mathcal{H}^{d-2}(\mathcal{C}(u, B_4(0)) \cap B_1(0)) \le C(d, \lambda_0, \alpha, M, N_0)$$ for non-constant weak divergence-form elliptic solutions with $\alpha$-Hölder uniformly elliptic coefficients and normalized ball $L^2$-oscillation doubling, combining the adapted frequency monotonicity (`AdaptedFrequency.lean`), elliptic Jones $\beta^2$ and off-plane stability estimates (`EllipticFrequency.lean`), and the discrete Reifenberg packing theorem (`DiscreteReifenberg.lean`).

**Main declarations**

- `huangJiang_holder_criticalSet_bound_proof`: complete proof under standard Lean axioms of the Huang–Jiang codimension-two critical-set bound for all $d \ge 2$, $\lambda_0 \in (0, 1]$, $\alpha \in (0, 1)$, $M \ge 0$, and $N_0 \ge 0$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Proof of the Huang–Jiang Hölder Critical-Set Bound. (1 declaration; Cheeger, Naber & Valtorta 2015; Cheeger & Naber 2013; Logunov 2017)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Cheeger & Naber 2013](https://doi.org/10.1002/cpa.21446), *Quantitative Stratification and the Regularity of Harmonic Maps and Minimal Currents*; [Logunov 2017](https://doi.org/10.4007/annals.2018.187.1.4), *Nodal sets of Laplace eigenfunctions: polynomial upper estimates of the Hausdorff measure*


### Discrete Mass, Jones `β`-Numbers, Non-Degenerate Plane Tilts, and Tube Packings

`PaperLib.Analysis.EllipticCriticalSet.JonesBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/JonesBeta.lean) · 27 public theorems · 4 definitions · 1,219 lines

This module builds the geometric-measure-theoretic layer between the linear-algebraic plane-tilt primitives in `PlaneTilt.lean` and the discrete Reifenberg theorem in `DiscreteReifenberg.lean`:

1. **Discrete `k`-mass** (`discreteMass`) and **affine `k`-plane energy** (`planeEnergy`) on a ball, with monotonicity and Chebyshev off-plane bounds.
2. **Jones `β²`-number** (`jonesBetaSq`) and **exact minimizer existence** (`exists_minimizing_plane`) via center-of-mass reduction and compactness of the orthonormal Stiefel frame set.
3. **Affine `(k - 1)`-degeneracy** (`IsPlaneDegenerate`) and **non-degenerate plane tilt** (`plane_tilt_of_not_degenerate`) connecting `planeEnergy` directly to `PlaneTilt.plane_tilt_of_separated_points`.
4. **Finite maximal separated nets** (`exists_maximal_separated_subset`), **Euclidean `m`-ball volume packing** (`sum_pow_le_of_disjoint_balls`), **degenerate-tube covering** (`exists_tube_net_cover`), and **large-ball packing inside a `(k - 1)`-tube** (`sum_pow_le_in_tube_large`).

**Public declarations** (extracted from source; the module docstring lists none)

`discreteMass`, `planeEnergy`, `jonesBetaSq`, `IsPlaneDegenerate`, `discreteMass_nonneg`, `discreteMass_mono_set`, `discreteMass_mono_index`, `discreteMass_eq_sum_filter`, `discreteMass_union_le`, `discreteMass_biUnion_le`, `discreteMass_univ_eq`, `planeEnergy_nonneg`, `planeEnergy_mono_index`, `planeEnergy_ball_mono`, `exists_orthonormal_frame`, `exists_minimizing_plane`, `jonesBetaSq_nonneg`, `jonesBetaSq_le_planeEnergy`, `jonesBetaSq_mono_index`, `jonesBetaSq_ball_mono`, `discreteMass_offPlane_le`, `exists_affine_indep_in_subset`, `plane_tilt_of_not_degenerate`, `exists_maximal_separated_subset`, `sum_pow_le_of_disjoint_balls`, `exists_tube_net_cover`, `sum_pow_le_in_tube_large`, `discreteMass_empty`, `planeEnergy_empty`, `planeEnergy_rescale`, `jonesBetaSq_rescale`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Discrete Mass, Jones β-Numbers, Non-Degenerate Plane Tilts, and Tube Packings. (25 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)
- *theorem, close match* — Theorems proved under standard Lean axioms in Discrete Mass, Jones β-Numbers, Non-Degenerate Plane Tilts, and Tube Packings. (2 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Normal-Frame Affine `k`-Plane Geometry and Tilt Lemma

`PaperLib.Analysis.EllipticCriticalSet.PlaneTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/PlaneTilt.lean) · 23 public theorems · 5 definitions · 719 lines

This file develops the linear-algebraic and geometric primitives for affine `k`-planes in `ℝ^d` represented by a basepoint `p` and an orthonormal `(d - k)`-frame `w` of unit normals:

- Orthogonal projections `normalProjCLM`, `tangentProjCLM`, and affine projection `affinePlaneProj` with idempotence, self-adjointness, Pythagoras, and quadratic projection-interaction bounds.
- Existence of an orthonormal tangent isometry (`exists_orthonormal_tangent_isometry`).
- The Gram–Schmidt **`k`-plane Tilt Lemma** (`plane_tilt_of_separated_points`).
- Euclidean volume packing bound for separated finite sets (`card_separated_in_ball_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`normalProjCLM`, `tangentProjCLM`, `affinePlaneProj`, `normalProjCLM_apply`, `tangentProjCLM_apply`, `affinePlaneProj_apply`, `normalProjCLM_sub_eq_neg_tangentProjCLM_sub`, `norm_normalProjCLM_sub_eq`, `normalProjCLM_idem`, `tangentProjCLM_normalProjCLM`, `normalProjCLM_tangentProjCLM`, `tangentProjCLM_idem`, `normalProjCLM_selfAdjoint`, `inner_tangentProjCLM_normalProjCLM`, `norm_sq_normalProjCLM`, `norm_sq_eq_tangent_add_normal`, `norm_normalProjCLM_le`, `norm_tangentProjCLM_le`, `norm_tangentProjCLM_normalProjCLM_le`, `affinePlaneProj_sub_eq`, `normalProjCLM_affinePlaneProj_sub`, `affinePlaneProj_eq_self_of_normalProjCLM_eq_zero`, `exists_orthonormal_tangent_isometry`, `tiltConst`, `tiltConst_pos`, `plane_tilt_of_separated_points`, `card_separated_in_ball_le`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Normal-Frame Affine k-Plane Geometry and Tilt Lemma. (23 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Diffeomorphism, Boundary-Collar, and Covering Estimates for Critical Sets

`PaperLib.Analysis.EllipticCriticalSet.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/Pushforward.lean) · 10 public theorems · 0 definitions · 311 lines

This module establishes geometric pushforward identities and Hausdorff measure estimates for interior, singular, and closure-relative boundary critical sets:

1. **Normed-space singular monotonicity and affine critical-set pushforwards**: monotonicity `ellipticSingularSet_mono` of `ellipticSingularSet` with respect to domain inclusion, and exact affine rescaling pushforward `image_add_smul_ellipticCriticalSet` on general real normed vector spaces.
2. **Diffeomorphism critical-set pushforwards and codimension-two Hausdorff bounds**: the differentiability-guarded pushforward identity `image_ellipticCriticalSet_inter_of_differentiableAt` and codimension-two Hausdorff measure estimate `hausdorffMeasure_ellipticCriticalSet_image_le_of_differentiableAt`, together with the unconditional $C^1$-immersion pushforward `image_ellipticCriticalSet_inter_of_contDiffOn` and Hausdorff bound `hausdorffMeasure_ellipticCriticalSet_image_le_of_contDiffOn` via the inverse function theorem.
3. **Affine Hausdorff scaling, Lipschitz boundary-collar pushforwards, and finite coverings**: exact Hausdorff $s$-measure scaling `hausdorffMeasure_add_smul_image` under $z \mapsto x_0 + r_0 z$, Lipschitz closure-relative boundary-collar codimension-two estimates `hausdorffMeasure_boundaryCriticalSet_image_le` and `hausdorffMeasure_boundaryCriticalSet_image_le_of_ball_bound`, and finite-covering Hausdorff subadditivity `hausdorffMeasure_inter_le_sum_of_subset_biUnion` on Borel extended metric spaces.

**Main declarations**

- `ellipticSingularSet_mono`, `image_add_smul_ellipticCriticalSet`: domain monotonicity of singular sets and affine rescaling image identity for critical sets on real normed spaces.
- `image_ellipticCriticalSet_inter_of_differentiableAt`, `hausdorffMeasure_ellipticCriticalSet_image_le_of_differentiableAt`: differentiability-guarded critical-set pushforward and codimension-two Hausdorff bound.
- `image_ellipticCriticalSet_inter_of_contDiffOn`, `hausdorffMeasure_ellipticCriticalSet_image_le_of_contDiffOn`: unconditional $C^1$-immersion critical-set pushforward and codimension-two Hausdorff bound without regularity hypotheses on $u$.
- `hausdorffMeasure_add_smul_image`, `hausdorffMeasure_boundaryCriticalSet_image_le`, `hausdorffMeasure_boundaryCriticalSet_image_le_of_ball_bound`, `hausdorffMeasure_inter_le_sum_of_subset_biUnion`: affine dilation Hausdorff scaling, Lipschitz boundary-collar transfers, and finite-covering subadditivity.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Diffeomorphism, Boundary-Collar, and Covering Estimates for Critical Sets. (10 declarations; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


### Multi-Scale Reifenberg Map Chains

`PaperLib.Analysis.EllipticCriticalSet.ReifenbergChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/ReifenbergChain.lean) · 10 public theorems · 4 definitions · 1,448 lines

Under standard Lean axioms, this module develops the multi-scale Reifenberg map iteration theorem in `ℝ^d`: given a sequence of separated nets `(Z m)` at geometric scales `r_m = r₀ * ρ ^ m` (`r₀ > 0`, `0 < ρ ≤ 1 / 8`) equipped with approximating affine `k`-planes `(p m z, w m z)`, local tilt bounds `τ m z`, and cumulative cone square-summability `∑ τ² ≤ ε²` below `chainEpsMax d ρ`, the iterated gluing maps `T_m = σ_m ∘ T_{m-1}` satisfy global `2`-Lipschitz control, uniform tail stabilization, interior derivative-Lipschitz recurrence, and local section preimages near every active node up to any terminal scale `M : ℕ` (`exists_reifenberg_chain_map`).

**Main definitions**

- `PaperLib.Analysis.Reifenberg.geomScale`: geometric scale sequence `r₀ * ρ ^ m`.
- `PaperLib.Analysis.Reifenberg.chainEpsMax`: dimension- and ratio-dependent smallness threshold `(100 * reifenbergDerivConst d * (reifenbergDerivConst d + ρ⁻¹))⁻¹`.
- `PaperLib.Analysis.Reifenberg.ReifenbergChain`: multi-scale separated net, approximating affine `k`-plane, local tilt, and cone square-summability data.

**Main results**

- `PaperLib.Analysis.Reifenberg.geomScale_pos`, `PaperLib.Analysis.Reifenberg.geomScale_zero`, `PaperLib.Analysis.Reifenberg.geomScale_succ`, `PaperLib.Analysis.Reifenberg.geomScale_add`, `PaperLib.Analysis.Reifenberg.geomScale_le_of_le`, `PaperLib.Analysis.Reifenberg.sum_geomScale_range_le`, `PaperLib.Analysis.Reifenberg.chainEpsMax_pos`.
- `PaperLib.Analysis.Reifenberg.exists_reifenberg_chain_map`: builds a globally `2`-Lipschitz map `T : ℝ^k → ℝ^d` with domain localization and `(D.parentTol + 3 * D.ε) * r_m` pullback error at every scale `m ≤ M`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Multi-Scale Reifenberg Map Chains. (10 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Single-Scale Reifenberg Gluing Map and Local Section Propagation

`PaperLib.Analysis.EllipticCriticalSet.ReifenbergMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/ReifenbergMap.lean) · 11 public theorems · 3 definitions · 1,197 lines

This file defines the single-scale Reifenberg gluing map `reifenbergStep` built from the normal-frame affine projections in `PlaneTilt.lean` and the `C¹` partition of unity in `ReifenbergPartition.lean`, and proves its four core estimates:

1. Displacement and normal-distance contraction on the interior plateau (`reifenbergStep_displacement_le`, `reifenbergStep_normal_dist_le`).
2. Unified **Pythagorean squashing** and one-scale **angle reset** (`reifenbergStep_pythagorean_bounds`, `reifenbergStep_bilip_step`).
3. Interior operator-norm and derivative-Lipschitz control (`reifenbergStep_fderiv_lip_on_interior`).
4. Local surjectivity / graph-section propagation via the Banach fixed-point theorem (`exists_section_of_approx_deriv`).

**Public declarations** (extracted from source; the module docstring lists none)

`reifenbergStep`, `reifenbergStep_eq_self`, `differentiableAt_reifenbergStep`, `fderiv_reifenbergStep_eq_id`, `reifenbergStep_displacement_le`, `reifenbergStep_normal_dist_le`, `reifenbergDerivConst`, `reifenbergDerivConst_pos`, `reifenbergDerivConst_eq`, `reifenbergStep_pythagorean_bounds`, `reifenbergStep_bilip_step`, `reifenbergStep_fderiv_lip_on_interior`, `exists_section_of_approx_deriv`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Single-Scale Reifenberg Gluing Map and Local Section Propagation. (11 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Cubic-Hermite Radial Bumps and `C^{1,1}` Partitions of Unity

`PaperLib.Analysis.EllipticCriticalSet.ReifenbergPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/ReifenbergPartition.lean) · 30 public theorems · 8 definitions · 1,240 lines

This file constructs the explicit `C^{1,1}` cubic-Hermite radial bump `radialBump` on `ℝ^d` with arbitrary radii `0 ≤ r₁ < r₂` (equal to `1` on `closedBall z r₁` and `0` outside `ball z r₂`) together with its explicit Fréchet derivative `radialBumpDeriv`, and the associated finite `C^{1,1}` partition of unity `pouWeight Z r₁ r₂ z` on a finite center set `Z ⊂ ℝ^d`, with explicit derivative and derivative-Lipschitz bounds in terms of both local overlap multiplicity and the separation ratio `r₂ / r` of an `r`-separated net. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Analysis.EllipticCriticalSet.radialBump`: radial cubic-Hermite bump on `ℝ^d` with inner radius `r₁` and outer radius `r₂`.
- `PaperLib.Analysis.EllipticCriticalSet.radialBumpDeriv`: explicit Fréchet derivative of `radialBump`.
- `PaperLib.Analysis.EllipticCriticalSet.pouWeight`: normalized finite partition-of-unity weight.
- `PaperLib.Analysis.EllipticCriticalSet.pouWeightDeriv`: explicit Fréchet derivative of `pouWeight`.

**Main results**

- `PaperLib.Analysis.EllipticCriticalSet.contDiff_radialBump`: `radialBump z r₁ r₂` is `C¹` with Lipschitz Fréchet derivative `radialBumpDeriv z r₁ r₂` (`radialBumpDeriv_lip`).
- `PaperLib.Analysis.EllipticCriticalSet.sum_pouWeight_le_one` and `PaperLib.Analysis.EllipticCriticalSet.sum_pouWeight_eq_one_of_mem`: partition-of-unity normalization bounds.
- `PaperLib.Analysis.EllipticCriticalSet.norm_pouWeightDeriv_le_of_card_le`, `PaperLib.Analysis.EllipticCriticalSet.pouWeight_lip_of_card_le`, and `PaperLib.Analysis.EllipticCriticalSet.pouWeightDeriv_lip_of_card_le`: `C^{1,1}` bounds in terms of local overlap multiplicity `M`.
- `PaperLib.Analysis.EllipticCriticalSet.norm_pouWeightDeriv_le`, `PaperLib.Analysis.EllipticCriticalSet.pouWeight_lip`, and `PaperLib.Analysis.EllipticCriticalSet.pouWeightDeriv_lip`: explicit `C^{1,1}` bounds for `r`-separated finite nets `Z`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Cubic-Hermite Radial Bumps and C^{1,1} Partitions of Unity. (30 declarations; David & Toro 2011; Naber & Valtorta 2016; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [David & Toro 2011](https://doi.org/10.1090/s0065-9266-2011-00629-5), *Reifenberg parameterizations for sets with holes*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Multi-Scale Reifenberg Tree and Sub-Chain Packing

`PaperLib.Analysis.EllipticCriticalSet.ReifenbergTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/ReifenbergTree.lean) · 30 public theorems · 18 definitions · 1,318 lines

This module provides the dimension-dependent constants, local degeneracy and plane-tilt estimates, multi-scale stopping-time tree construction (`ScaleTree`, `build_scaleTree`), and sub-chain packing bounds (`sum_stopped_pow_le`, `sum_good_leaves_pow_le`) used to prove the discrete Reifenberg packing theorem in `DiscreteReifenberg.lean`.

**Public declarations** (extracted from source; the module docstring lists none)

`reifenbergScale`, `reifenbergScale_pos`, `reifenbergScale_zero`, `reifenbergScale_succ`, `reifenbergScale_le_of_le`, `sum_reifenbergScale_range_le`, `chainEpsMax`, `chainEpsMax_pos`, `reifenbergIndConst`, `reifenbergIndConst_eq`, `reifenbergIndConst_pos`, `reifenbergGamma`, `reifenbergGamma_pos`, `reifenbergGamma_le_inv`, `reifenbergGamma_tube_bound`, `reifenbergConeEps`, `reifenbergConeEps_pos`, `reifenbergDelta`, `reifenbergDelta_pos`, `reifenbergDelta_bounds`, `reifenbergPackConst`, `reifenbergPackConst_eq`, `reifenbergPackConst_pos`, `norm_inv_smul_sub`, `reifenbergScale_eq_formula`, `reifenbergScale_add`, `IsDegenerateBall`, `isDegenerateBall_iff`, `treeAnc`, `treeAnc_zero`, `treeAnc_self`, `treeAnc_succ_of_le`, `coneBetaSum`, `coneBetaSum_eq`, `isGoodCenter`, `isGoodCenter_iff`, `ScaleTree`, `build_scaleTree`, `treeAnc_mem_and_dist`, `tree_norm_le_four` …

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Multi-Scale Reifenberg Tree and Sub-Chain Packing. (24 declarations; Naber & Valtorta 2016; Jones 1990; Reifenberg 1960)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Naber & Valtorta 2016](https://doi.org/10.4007/annals.2017.185.1.3), *Rectifiable-Reifenberg and the regularity of stationary and minimizing harmonic maps*; [Jones 1990](https://doi.org/10.1007/bf01233418), *Rectifiable sets and the Traveling Salesman Problem*; [Reifenberg 1960](https://doi.org/10.1007/bf02547186), *Solution of the Plateau problem for m-dimensional surfaces of varying topological type*


### Solid-Ball Spherical Harmonic Expansions and Parseval Identities

`PaperLib.Analysis.EllipticCriticalSet.SphericalExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticCriticalSet/SphericalExpansion.lean) · 1 public theorems · 0 definitions · 1,073 lines

This module develops spherical harmonic series expansions and solid-ball Parseval identities for harmonic functions on closed balls $\overline{B_R(0)} \subseteq \mathbb{R}^d$ ($d \ge 2$).

**Main declarations**

- `harmonic_solidBall_parseval`: exact power-series Parseval expansions on $B_r(0)$ ($0 < r < R$) for both the solid-ball oscillation $\int_{B_r(0)} (h(x) - h(0))^2 \, dx$ and the radial homogeneity error $\int_{B_r(0)} (\langle x, \nabla h(x) \rangle - N(h(x) - h(0)))^2 \, dx$.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Solid-Ball Spherical Harmonic Expansions and Parseval Identities. (1 declaration; Cheeger, Naber & Valtorta 2015; Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999; Cheng 1976)

**Sources**: [Han & Lin 2000](https://doi.org/10.1090/cln/001), *Elliptic Partial Differential Equations*; [Simon 1996](https://doi.org/10.1007/978-3-0348-9193-6), *Theorems on Regularity and Singularity of Energy Minimizing Maps*; [Cheeger, Naber & Valtorta 2015](https://doi.org/10.1002/cpa.21518), *Critical Sets of Elliptic Equations*; [Hardt, Hoffmann-Ostenhof, Hoffmann-Ostenhof & Nadirashvili 1999](https://doi.org/10.4310/jdg/1214425070), *Critical sets of solutions to elliptic equations*; [Cheng 1976](https://doi.org/10.1007/bf02568142), *Eigenfunctions and nodal sets*


