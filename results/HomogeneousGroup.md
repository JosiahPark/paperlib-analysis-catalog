# Homogeneous Group

Area `PaperLib.Analysis.HomogeneousGroup` of DeepMind's PaperLib: 16 modules, 649 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Calculus` | 68 | Differential Calculus, Rapid-Decay Functions, Conjugation Hölder Bounds, and $L^1$ Moduli |
| `Defs` | 91 | Homogeneous Groups, Canonical Quasi-Norms, Doubling, and Rapid Decay |
| `DilatedFourier` | 28 | Dilated Group Fourier Transform and Euler Dilation Differentiation |
| `DilatedKernel` | 28 | Right Haar Convolution, Dilated Kernel Regularity, and Schwartz Density |
| `DyadicPartition` | 40 | General Dyadic Spectral Partitions and Finite-Overlap PVM Orthogonality |
| `EuclideanRockland` | 14 | Unconditional Euclidean Rockland Spectral Theory and Separation Witnesses |
| `HalfLineHardy` | 18 | Half-Line Monotone Power-Integral, Muckenhoupt–Hardy, and Knopp–Levin Inequalities |
| `LieHaar` | 9 | Automatic Haar Bi-Invariance on $C^1$ Homogeneous Lie Groups |
| `MeasureConvolution` | 64 | Complex Measure Convolution, Minkowski–Young Bounds, Associativity, and Dirac Singularity |
| `Polar` | 74 | Folland–Stein Quasi-Norms, Polar Decomposition, and Radon Surface Measure Uniqueness |
| `PolarDecomposition` | 29 | Homogeneous Quasi-Norms, Folland–Stein Polar Decomposition, and Quasi-Ball Volumes |
| `PolarWitnesses` | 29 | Concrete Polar Quasi-Norms, Euclidean and Heisenberg Witnesses, and Sharpness |
| `QuasiNormPolar` | 75 | General Homogeneous Quasi-Norms and Polar Decomposition |
| `RocklandSpectral` | 58 | Unitary Representations, Group Fourier Transform, and Rockland Spectral Calculus |
| `SpectralDerivative` | 14 | General Dyadic Littlewood–Paley Reconstruction and PVM Dilation Differentiation |
| `TwoWeightHardy` | 10 | Two-Weight Integral Hardy Inequality on Homogeneous Groups |

### Differential Calculus, Rapid-Decay Functions, Conjugation Hölder Bounds, and $L^1$ Moduli

`PaperLib.Analysis.HomogeneousGroup.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/Calculus.lean) · 68 public theorems · 10 definitions · 1,436 lines

This module develops smooth differential calculus and Schwartz-type rapid-decay analysis on smooth homogeneous groups (`SmoothHomogeneousGroup`), building on the homogeneous quasi-norm, dilations, and bi-invariant Haar measure in `PaperLib.Analysis.HomogeneousGroup.Defs`.

**Main declarations**

- `HomogeneousGroup.minWeight`, `HomogeneousGroup.maxWeight`, `HomogeneousGroup.holderExp`, `HomogeneousGroup.abs_coords_le_rpow_homNorm`, `HomogeneousGroup.norm_coords_le_of_homNorm_le_one`, `HomogeneousGroup.homNorm_le_of_norm_coords_le`, `HomogeneousGroup.homNorm_le_of_norm_coords_le_one`: weight extremes, Hölder exponent $d_{\min} / d_{\max}$, and two-sided coordinate-norm comparisons.
- `HomogeneousGroup.mulCoords`, `HomogeneousGroup.invCoords`, `HomogeneousGroup.leftDiffOp`, `HomogeneousGroup.rightDiffOp`, `HomogeneousGroup.leftDiffOp_translate_left`, `HomogeneousGroup.rightDiffOp_translate_right`, `HomogeneousGroup.leftDiffOp_comp_dilation`, `HomogeneousGroup.rightDiffOp_comp_dilation`, `HomogeneousGroup.exists_norm_fderiv_mulCoords_right_zero_le`, `HomogeneousGroup.exists_norm_fderiv_mulCoords_left_zero_le`: coordinate group operations, invariant directional derivatives, translation invariance, dilation homogeneity, and polynomial growth of multiplication differentials.
- `HomogeneousGroup.IsSmoothRapidDecay` with `.continuous`, `.bound_rpow`, `.bound_fderiv_coords`, `.memLp`, `.integrable`, `.add`, `.smul`, `.conj`, `.comp_dilation`, `.translate_left`, `.translate_right`, `.bound_leftDiffOp`, `.bound_rightDiffOp`: smooth rapid-decay functions $\mathcal{S}(G)$, closure properties, $L^p$ integrability, and invariant derivative decay.
- `HomogeneousGroup.conjHolderConst`, `HomogeneousGroup.homNorm_conj_le`, `HomogeneousGroup.homNorm_conj_eq_of_commGroup`: global conjugation Hölder bound $|u^{-1} v u| \le C (1 + |u|)^{1 - \alpha} |v|^\alpha$ and exact abelian identity.
- `HomogeneousGroup.exists_lintegral_sub_left_mul_le`, `HomogeneousGroup.exists_lintegral_sub_right_mul_le`: global $L^1$ left- and right-translation moduli of continuity for smooth rapid-decay functions.
- `HomogeneousGroup.isSmoothRapidDecay_of_contDiff_hasCompactSupport`, `HomogeneousGroup.exists_isSmoothRapidDecay_ne_zero`, `HomogeneousGroup.not_isSmoothRapidDecay_const_one`, `HomogeneousGroup.exists_isSmoothRapidDecay_multiplicative_pi`, `HomogeneousGroup.exists_isSmoothRapidDecay_heisenberg`: compactly supported inclusion and nontrivial positive and negative witnesses on Euclidean and Heisenberg groups.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for differential calculus, Schwartz rapid-decay functions, conjugation Hölder bounds, and L^1 moduli on smooth homogeneous groups. (68 declarations; Folland & Stein 1982; Folland 1975)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Folland 1975](https://doi.org/10.1007/bf02386204), *Subelliptic estimates and function spaces on nilpotent Lie groups*


### Homogeneous Groups, Canonical Quasi-Norms, Doubling, and Rapid Decay

`PaperLib.Analysis.HomogeneousGroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/Defs.lean) · 91 public theorems · 17 definitions · 1,205 lines

This module introduces homogeneous groups `HomogeneousGroup` and smooth homogeneous Lie groups `SmoothHomogeneousGroup` in the sense of Folland–Stein: locally compact topological groups identified globally with $\mathbb{R}^n$ via a coordinate homeomorphism sending $1 \mapsto 0$, equipped with a one-parameter family of anisotropic coordinatewise dilations $\delta_r(x_1, \dots, x_n) = (r^{d_1} x_1, \dots, r^{d_n} x_n)$ ($d_i > 0$) that are group automorphisms for $r > 0$, together with a bi-invariant Lebesgue Haar measure.

**Main declarations**

- `HomogeneousGroup`, `SmoothHomogeneousGroup`: homogeneous and smooth homogeneous group classes.
- `HomogeneousGroup.homDim`, `HomogeneousGroup.dilation`, `HomogeneousGroup.dilationHomeomorph`, `HomogeneousGroup.dilationMulAut`: homogeneous dimension and anisotropic dilation automorphisms.
- `HomogeneousGroup.haarMeasure`, `HomogeneousGroup.isUnimodularGroup`, `HomogeneousGroup.map_dilation_haarMeasure`, `HomogeneousGroup.haarMeasure_image_dilation`, `HomogeneousGroup.lintegral_comp_dilation`, `HomogeneousGroup.integral_comp_dilation`: bi-invariant Haar measure, unimodularity, inversion invariance, and dilation scaling.
- `HomogeneousGroup.rawHomNorm`, `HomogeneousGroup.homNorm`, `HomogeneousGroup.isCompact_closedHomBall`, `HomogeneousGroup.quasiTriangleConst`, `HomogeneousGroup.homNorm_mul_le`: canonical symmetric homogeneous quasi-norm and automatic quasi-triangle inequality.
- `HomogeneousGroup.homDist`, `HomogeneousGroup.homBall`, `HomogeneousGroup.exists_homBall_subset_nhds`, `HomogeneousGroup.unitBallVol`, `HomogeneousGroup.haarMeasure_homBall`, `HomogeneousGroup.haarMeasure_homBall_two_mul`: left-invariant quasi-metric, neighborhood basis of quasi-balls, exact ball volume scaling, and doubling.
- `HomogeneousGroup.tailConst`, `HomogeneousGroup.lintegral_one_add_homNorm_rpow_tail_le`, `HomogeneousGroup.lintegral_one_add_homNorm_rpow_lt_top_iff`: outer tail estimate and sharp integrability threshold at $L = Q$.
- `HomogeneousGroup.instSmoothHomogeneousGroupMultiplicativePi`, `HomogeneousGroup.instSmoothHomogeneousGroupHeisenberg`, `HomogeneousGroup.heisenberg_dilation_eq_koranyi`, `HomogeneousGroup.heisenberg_homNorm_equiv_koranyiNorm`: Euclidean and Heisenberg witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for homogeneous groups, canonical homogeneous quasi-norms, doubling Haar measures, and rapid-decay spaces. (91 declarations; Folland & Stein 1982; Bonfiglioli, Lanconelli & Uguzzoni 2007)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*


### Dilated Group Fourier Transform and Euler Dilation Differentiation

`PaperLib.Analysis.HomogeneousGroup.DilatedFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/DilatedFourier.lean) · 28 public theorems · 4 definitions · 783 lines

Flags: 1 formalization caveat

The dilated group Fourier transform $s \mapsto \widehat{K}(s \cdot \pi)$ on a homogeneous group $G$, coordinate weight dilation matrices, the Euler radial differential operator $\sum_{i=1}^n d_i u_i \partial_i$ and Euler dilation generator $\mathcal{E} K = -Q K - \sum_{i=1}^n d_i u_i \partial_i K$, Schwartz-space stability, zero-integral cancellation, operator-norm Euler differentiation of $\widehat{K}(s \cdot \pi)$, and concrete character/maximal witnesses.

**Main declarations**

- `HomogeneousGroup.weightDiagCLM`, `HomogeneousGroup.weightDiagCLM_def`, `HomogeneousGroup.weightDiagCLM_apply`: diagonal coordinate-weight map on $\mathbb{R}^n$.
- `HomogeneousGroup.dilatedFourier`, `HomogeneousGroup.dilatedFourier_def`, `HomogeneousGroup.dilatedFourier_of_pos`, `HomogeneousGroup.dilatedFourier_of_nonpos`, `HomogeneousGroup.dilatedFourier_eq_groupFourierTransform_dilatedKernel`, `HomogeneousGroup.opNorm_dilatedFourier_le`, `HomogeneousGroup.dilatedFourier_add`, `HomogeneousGroup.dilatedFourier_smul`, `HomogeneousGroup.dilatedFourier_mul`: dilated group Fourier transform and algebraic/dilation identities.
- `HomogeneousGroup.hasDerivAt_coords_dilation`, `HomogeneousGroup.hasDerivAt_coords_dilation_inv`, `HomogeneousGroup.eulerRadialOp`, `HomogeneousGroup.eulerKernel`, `HomogeneousGroup.hasDerivAt_dilatedKernel`, `HomogeneousGroup.deriv_dilatedKernel`, `HomogeneousGroup.smul_deriv_dilatedKernel`, `HomogeneousGroup.IsSmoothRapidDecay.eulerRadialOp`, `HomogeneousGroup.IsSmoothRapidDecay.eulerKernel`, `HomogeneousGroup.integral_eulerKernel_eq_zero`, `HomogeneousGroup.hasDerivAt_dilatedFourier`, `HomogeneousGroup.deriv_dilatedFourier`, `HomogeneousGroup.smul_deriv_dilatedFourier`, `HomogeneousGroup.hasDerivAt_dilatedFourier_comp_exp`: Euler differential calculus in physical and Fourier space.
- `HomogeneousGroup.dilatedFourier_multiplicative_pi_char_eq`, `HomogeneousGroup.exists_dilatedFourier_witness_multiplicative_pi`, `HomogeneousGroup.exists_haarConv_dilatedKernel_ne_zero`, `HomogeneousGroup.exists_dilatedFourier_nonpos_separation`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for dilated group Fourier transforms and Euler radial dilation differentiation on homogeneous Lie groups. (28 declarations; Folland & Stein 1982; Hulanicki 1984)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Hulanicki 1984](https://doi.org/10.4064/sm-78-3-253-266), *A functional calculus for Rockland operators on nilpotent Lie groups*


### Right Haar Convolution, Dilated Kernel Regularity, and Schwartz Density

`PaperLib.Analysis.HomogeneousGroup.DilatedKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/DilatedKernel.lean) · 28 public theorems · 3 definitions · 758 lines

Right-kernel Haar convolution $f \mapsto f * K$ on $L^p(G)$ ($1 \le p \le \infty$) with associativity, dilated kernel regularity and rational-reduction Borel measurability of finite- and global-scale maximal operators, and $L^p$-density and Schwartz embedding into $\mathcal{S}(G)$.

**Main declarations**

- `HomogeneousGroup.measurePreserving_left_mul_inv`, `HomogeneousGroup.haarConv_eq_integral_mul_inv`, `HomogeneousGroup.haarConv_eq_haarConv_inv`, `HomogeneousGroup.haarConv_right_congr_ae`, `HomogeneousGroup.eLpNorm_haarConv_right_le`, `HomogeneousGroup.memLp_haarConv_right`, `HomogeneousGroup.haarConvCLMRight`, `HomogeneousGroup.haarConvCLMRight_def`, `HomogeneousGroup.haarConvCLMRight_coeFn`, `HomogeneousGroup.opNorm_haarConvCLMRight_le`, `HomogeneousGroup.integrable_haarConv`, `HomogeneousGroup.haarConvCLM_comp_haarConvCLM`, `HomogeneousGroup.haarConvCLMRight_comp_haarConvCLMRight`, `HomogeneousGroup.haarConv_assoc_of_bounded`, `HomogeneousGroup.haarConvCLMRight_comp`, `HomogeneousGroup.haarConv_assoc_ae`: right Haar convolution, Minkowski–Young bounds, and operator/almost-everywhere associativity.
- `HomogeneousGroup.dilatedKernel_haarConv`, `HomogeneousGroup.haarConv_dilatedKernel_eq`, `HomogeneousGroup.integral_norm_dilatedKernel`, `HomogeneousGroup.continuousOn_dilation_pair`, `HomogeneousGroup.continuousOn_haarConv_dilatedKernel`, `HomogeneousGroup.iSup_enorm_haarConv_dilatedKernel_eq_rat`, `HomogeneousGroup.iSup_enorm_haarConv_dilatedKernel_Icc_eq_rat`, `HomogeneousGroup.measurable_iSup_enorm_haarConv_dilatedKernel`, `HomogeneousGroup.measurable_iSup_enorm_haarConv_dilatedKernel_Icc`: dilation equivariance, joint continuity, rational reduction, and Borel measurability of maximal suprema.
- `HomogeneousGroup.IsSmoothRapidDecay.mul`, `HomogeneousGroup.exists_isSmoothRapidDecay_eLpNorm_sub_le`, `HomogeneousGroup.exists_seq_isSmoothRapidDecay_tendsto_Lp`, `HomogeneousGroup.isSmoothRapidDecay_of_schwartzMap`: multiplicative closure, $L^p$ density of $\mathcal{S}(G)$ ($1 \le p < \infty$), and Euclidean Schwartz inclusion.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for right Haar convolution, dilated kernel regularity, maximal operator measurability, and Schwartz density on homogeneous groups. (28 declarations; Folland & Stein 1982; Folland 1975)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Folland 1975](https://doi.org/10.1007/bf02386204), *Subelliptic estimates and function spaces on nilpotent Lie groups*


### General Dyadic Spectral Partitions and Finite-Overlap PVM Orthogonality

`PaperLib.Analysis.HomogeneousGroup.DyadicPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/DyadicPartition.lean) · 40 public theorems · 5 definitions · 684 lines

General dyadic spectral partitions of unity (`IsDyadicPartition`) adapted to homogeneous Rockland degree $\nu > 0$, canonical `dyadicBump` witness, missing-degree unscaled counterexamples, finite-overlap stride estimates, closed dyadic projection-valued-measure orthogonality bounds, and cross-overlap finite-band symbol expansions.

**Main declarations**

- `HomogeneousGroup.IsDyadicPartition`, `HomogeneousGroup.isDyadicPartition_def`, `HomogeneousGroup.isDyadicPartition_iff`, `HomogeneousGroup.isDyadicPartition_dyadicBump`, `HomogeneousGroup.dyadicPartitionSymbol`, `HomogeneousGroup.dyadicPartitionSymbol_def`, `HomogeneousGroup.dyadicPartitionSymbol_apply`, `HomogeneousGroup.not_isDyadicPartition_zero`, `HomogeneousGroup.not_isDyadicPartition_nonpos_left`, `HomogeneousGroup.tsum_dyadicBump_two_unscaled_eq_two`, `HomogeneousGroup.tsum_dyadicBump_two_unscaled_ne_one`: general continuous compactly supported dyadic partition of unity predicate, canonical witness, and unscaled/degenerate counterexamples.
- `HomogeneousGroup.dyadicOverlapStride`, `HomogeneousGroup.dyadicOverlapStride_def`, `HomogeneousGroup.dyadicOverlapStride_pos`, `HomogeneousGroup.dyadicClosedInterval`, `HomogeneousGroup.dyadicClosedInterval_def`, `HomogeneousGroup.mem_dyadicClosedInterval`, `HomogeneousGroup.measurableSet_dyadicClosedInterval`, `HomogeneousGroup.dyadic_dilate_eq_zero_of_notMem_dyadicClosedInterval`, `HomogeneousGroup.tsum_diag_dyadicClosedInterval_le`, `HomogeneousGroup.sum_norm_sq_dyadicClosedProj_le`, `HomogeneousGroup.tsum_hilbertSchmidtNorm_sq_comp_dyadicClosedInterval_le`, `HomogeneousGroup.proj_dyadicClosedInterval_comp_integral`, `HomogeneousGroup.integral_comp_proj_dyadicClosedInterval`: finite-overlap stride, containment, and closed-interval PVM square-function orthogonality.
- `HomogeneousGroup.dyadicCrossOverlap`, `HomogeneousGroup.dyadicCrossOverlap_def`, `HomogeneousGroup.dyadicCrossOverlap_pos`, `HomogeneousGroup.dyadic_mul_eq_zero_of_dyadicCrossOverlap_le`, `HomogeneousGroup.dyadic_eq_sum_Icc_mul_partition`, `HomogeneousGroup.dyadicPartitionSymbol_eq_sum_Icc_mul`: cross-overlap disjointness and finite-band symbol truncation identities.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for dyadic spectral partitions of unity adapted to Rockland degree and finite-overlap projection-valued measure orthogonality. (40 declarations; Hulanicki 1984; Rockland 1978)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Hulanicki 1984](https://doi.org/10.4064/sm-78-3-253-266), *A functional calculus for Rockland operators on nilpotent Lie groups*; [Rockland 1978](https://doi.org/10.1090/s0002-9947-1978-0486314-0), *Hypoellipticity on the Heisenberg Group-Representation-Theoretic Criteria*


### Unconditional Euclidean Rockland Spectral Theory and Separation Witnesses

`PaperLib.Analysis.HomogeneousGroup.EuclideanRockland` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/EuclideanRockland.lean) · 14 public theorems · 4 definitions · 537 lines

Unconditional (under standard Lean axioms) instantiation of the Rockland spectral framework on the Euclidean homogeneous group `Multiplicative (Fin d → ℝ)` with Plancherel Lebesgue measure, unitary character representations $\pi_\xi(x) = e^{-2\pi i \langle x, \xi\rangle} \mathrm{id}$, and point-mass spectral resolutions $E_\xi = \delta_{\|\xi\|_2^2}$ of the Euclidean Laplacian $\mathcal{R} = -\Delta$ ($\nu = 2$), together with nontrivial positive and negative separation witnesses.

**Main declarations**

- `HomogeneousGroup.euclideanPlancherelMeasure`, `HomogeneousGroup.euclideanRep`, `HomogeneousGroup.euclideanRep_apply`, `HomogeneousGroup.isStronglyContinuousUnitary_euclideanRep`, `HomogeneousGroup.euclideanLaplacianSpectral`, `HomogeneousGroup.integral_dirac_pvm`.
- `HomogeneousGroup.isPlancherelFamily_euclidean`, `HomogeneousGroup.isRocklandSpectralFamily_euclidean`, `HomogeneousGroup.satisfiesRocklandPowerBound_euclidean_iff`, `HomogeneousGroup.satisfiesRocklandPowerBound_adjoint_euclidean_of_left`.
- `HomogeneousGroup.exists_not_isStronglyContinuousUnitary`, `HomogeneousGroup.not_isPlancherelFamily_zero_measure`, `HomogeneousGroup.not_isRocklandSpectralFamily_neg_degree`, `HomogeneousGroup.not_isRocklandSpectralFamily_euclidean_zero`, `HomogeneousGroup.not_satisfiesRocklandPowerBound_dirac_zero_bound`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Euclidean instantiation of the Rockland spectral framework with Plancherel Lebesgue measure and unitary characters. (14 declarations; Hulanicki 1984; Folland 2015)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hulanicki 1984](https://doi.org/10.4064/sm-78-3-253-266), *A functional calculus for Rockland operators on nilpotent Lie groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Half-Line Monotone Power-Integral, Muckenhoupt–Hardy, and Knopp–Levin Inequalities

`PaperLib.Analysis.HomogeneousGroup.HalfLineHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/HalfLineHardy.lean) · 18 public theorems · 3 definitions · 1,463 lines

This module establishes the one-dimensional weighted integral inequalities on the positive half-line $(0, \infty)$ supporting continuous Hardy and exponential-mean analysis:

1. **Monotone power-integral chain-rule inequalities**: sharp upper bounds for $\int_0^R w(t)\bigl(\int_0^t w(s)\,ds\bigr)^{-\theta}\,dt$ and $\int_R^\infty u(t)\bigl(\int_t^\infty u(s)\,ds\bigr)^{-\theta}\,dt$ when $0 < \theta < 1$.
2. **Two-weight Muckenhoupt–Bradley Hardy inequality ($1 < p \le q$)**: characterization of the two-weight $L^p(v) \to L^q(u)$ Hardy operator via the one-dimensional Muckenhoupt constant `MeasureTheory.muckenhouptConst1D`, with explicit sufficiency, necessity, and best-constant bounds.
3. **Exponential-mean Knopp / Levin–Cochran–Lee inequality ($1 \le k$)**: weighted $L^k$ control of $\exp\bigl(U^{-1}\int_0^U \log G(V)\,dV\bigr)$ by $\int_0^\infty G(V)\,dV$ with optimal constant $e \cdot k^{-1/k}$, together with sharpness and power-weight witnesses.

**Main declarations**

- `MeasureTheory.lintegral_Ioo_mul_rpow_neg_le`, `MeasureTheory.lintegral_Ioi_mul_rpow_neg_le`: monotone power-integral chain-rule inequalities on $(0, R)$ and $(R, \infty)$ ($0 < \theta < 1$).
- `MeasureTheory.muckenhouptConst1D`, `MeasureTheory.muckenhouptConst1D_def`, `MeasureTheory.muckenhouptConst1D_apply`, `MeasureTheory.HoldsTwoWeightHardy1D`, `MeasureTheory.holdsTwoWeightHardy1D_iff`, `MeasureTheory.HoldsTwoWeightHardy1D.nonneg`, `MeasureTheory.HoldsTwoWeightHardy1D.mono`, `MeasureTheory.bestTwoWeightHardyConst1D`, `MeasureTheory.bestTwoWeightHardyConst1D_def`: one-dimensional Muckenhoupt–Bradley constant, two-weight Hardy predicate, and best constant.
- `MeasureTheory.holdsTwoWeightHardy1D_of_lt_top`, `MeasureTheory.muckenhouptConst1D_le_of_holdsTwoWeightHardy1D`, `MeasureTheory.exists_holdsTwoWeightHardy1D_iff`, `MeasureTheory.bestTwoWeightHardyConst1D_mem_Icc`: Muckenhoupt–Bradley characterization ($1 < p \le q$) and best-constant enclosure.
- `MeasureTheory.lintegral_exp_avg_log_rpow_le`, `MeasureTheory.lintegral_exp_avg_log_le`: one-dimensional exponential-mean Knopp / Levin–Cochran–Lee inequality ($1 \le k$ and $k = 1$).
- `MeasureTheory.exists_knopp_counterexample_of_lt_exp_one`, `MeasureTheory.muckenhouptConst1D_rpow`, `MeasureTheory.holdsTwoWeightHardy1D_rpow_one`, `MeasureTheory.not_exists_holdsTwoWeightHardy1D_const_one`: sharpness and concrete power-weight evaluations.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for one-dimensional weighted Muckenhoupt–Hardy, power-integral, and Knopp–Levin inequalities on the positive half-line. (18 declarations; Muckenhoupt 1972; Bradley 1978)

**Sources**: [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Muckenhoupt 1972](https://doi.org/10.4064/sm-44-1-31-38), *Hardy's inequality with weights*; [Bradley 1978](https://doi.org/10.4153/cmb-1978-071-7), *Hardy Inequalities with Mixed Norms*


### Automatic Haar Bi-Invariance on $C^1$ Homogeneous Lie Groups

`PaperLib.Analysis.HomogeneousGroup.LieHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/LieHaar.lean) · 9 public theorems · 5 definitions · 414 lines

In Folland–Stein's definition of a homogeneous Lie group, $G$ is a Lie group globally identified with $\mathbb{R}^n$ ($1 \mapsto 0$) and equipped with positive-weight coordinatewise dilations $\delta_r(x_1, \dots, x_n) = (r^{d_1} x_1, \dots, r^{d_n} x_n)$ ($d_i > 0$) that are group automorphisms for all $r > 0$. A foundational consequence is that **bi-invariance of coordinate Lebesgue measure does not need to be assumed**: because $\delta_{r^{-1}} \circ L_{\delta_r(a)} \circ \delta_r = L_a$ has identical Jacobian determinant to $L_{\delta_r(a)}$ at $\delta_r(x)$, sending $r \to 0^+$ forces $\det D L_a(x) = \det D L_0(0) = \det(\mathrm{id}) = 1$ everywhere (and symmetrically $\det D R_a(x) = 1$).

**Main declarations**

- `HomogeneousGroup.det_fderiv_slice_eq_one_of_dilation`: Fréchet Jacobian determinant identity $\det D_2 m(a, x) = 1$ for any $C^1$ map $m : \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^n$ satisfying $m(0, y) = y$ and positive-weight dilation equivariance.
- `HomogeneousGroup.isMulLeftInvariant_map_coords_symm_volume_of_contDiff`, `HomogeneousGroup.isMulRightInvariant_map_coords_symm_volume_of_contDiff`: automatic left- and right-invariance of `Measure.map coords.symm volume` for $C^1$ coordinate multiplication.
- `HomogeneousGroup.ofContDiffMul`, `SmoothHomogeneousGroup.ofContDiff`: constructors building `HomogeneousGroup G` and `SmoothHomogeneousGroup G` without assuming Haar invariance.
- `HomogeneousGroup.smoothHomogeneousGroupHeisenberg_ofContDiff`: positive `[Nontrivial]` witness constructing `SmoothHomogeneousGroup (TauCeti.HeisenbergGroup ℝ)` purely from polynomial smoothness and Carnot dilation automorphisms.
- `HomogeneousGroup.affineCoordMul`, `HomogeneousGroup.contDiff_affineCoordMul`, `HomogeneousGroup.map_affineCoordMul_left_ne_volume`: sharpness counterexample showing that the smooth non-unimodular $a x + b$ multiplication on $\mathbb{R}^2$ does not preserve Lebesgue measure under left translation.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for automatic bi-invariance of Lebesgue/Haar measure on C^1 homogeneous Lie groups with positive dilation weights. (9 declarations; Folland & Stein 1982; Bonfiglioli, Lanconelli & Uguzzoni 2007)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*


### Complex Measure Convolution, Minkowski–Young Bounds, Associativity, and Dirac Singularity

`PaperLib.Analysis.HomogeneousGroup.MeasureConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/MeasureConvolution.lean) · 64 public theorems · 14 definitions · 1,460 lines

This module develops finite complex Borel measure calculus, dilated measures, left group convolution with finite measures and $L^1$ kernels, Minkowski–Young $L^p$ bounds ($1 \le p \le \infty$), Fubini associativity, $L^2$-adjoint formulas, and Dirac mutual singularity on a homogeneous group `HomogeneousGroup`.

**Main declarations**

- `HomogeneousGroup.complexMeasureVar`, `HomogeneousGroup.complexMeasureMass`, `HomogeneousGroup.norm_apply_le_complexMeasureVar`, `HomogeneousGroup.complexIntegral`, `HomogeneousGroup.norm_complexIntegral_le`, `HomogeneousGroup.enorm_complexIntegral_le`, `HomogeneousGroup.complexIntegral_add`, `HomogeneousGroup.complexIntegral_smul`, `HomogeneousGroup.complexIntegral_congr_ae`: Jordan-part total variation upper bound, mass, and complex measure integration.
- `HomogeneousGroup.ofFiniteMeasure`, `HomogeneousGroup.ofIntegrable`, `HomogeneousGroup.HasCompactSupportMeasure`, `HomogeneousGroup.exists_ball_support_of_hasCompactSupportMeasure`: canonical embeddings of finite positive measures and $L^1$ densities into `ComplexMeasure G`, and compact support.
- `HomogeneousGroup.dilatedMeasure`, `HomogeneousGroup.dilatedComplexMeasure`, `HomogeneousGroup.complexIntegral_dilatedComplexMeasure`, `HomogeneousGroup.dilatedComplexMeasure_ofIntegrable`: anisotropic measure dilation and compatibility with $L^1$ kernel dilation.
- `HomogeneousGroup.haarConv`, `HomogeneousGroup.leftMeasureConv`, `HomogeneousGroup.leftComplexMeasureConv`, `HomogeneousGroup.eLpNorm_leftMeasureConv_le`, `HomogeneousGroup.memLp_leftMeasureConv`, `HomogeneousGroup.eLpNorm_leftComplexMeasureConv_le`, `HomogeneousGroup.memLp_leftComplexMeasureConv`, `HomogeneousGroup.leftComplexMeasureConvCLM`, `HomogeneousGroup.haarConvCLM`: pointwise and bounded $L^p$ convolution operators ($1 \le p \le \infty$) with Minkowski–Young norm bounds.
- `HomogeneousGroup.smoothedKernel`, `HomogeneousGroup.integrable_smoothedKernel`, `HomogeneousGroup.leftComplexMeasureConv_haarConv_ae_eq`, `HomogeneousGroup.leftComplexMeasureConvCLM_comp_haarConvCLM`, `HomogeneousGroup.smoothedKernel_dilatedComplexMeasure`, `HomogeneousGroup.adjoint_haarConvCLM`: measure–kernel smoothing, Fubini associativity, dilation equivariance, and $L^2$-adjoint formula.
- `HomogeneousGroup.haarMeasure_singleton_eq_zero`, `HomogeneousGroup.not_absolutelyContinuous_dirac_haarMeasure`, `HomogeneousGroup.not_exists_density_dirac_haarMeasure`: non-atomicity of Haar measure and impossibility of representing a Dirac mass by an $L^1$ density on any nontrivial homogeneous group.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for complex Borel measure convolution, dilated measures, Minkowski–Young L^p bounds, and L^2-adjoint formulas on homogeneous groups. (64 declarations; Folland & Stein 1982; Grafakos 2014)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Folland–Stein Quasi-Norms, Polar Decomposition, and Radon Surface Measure Uniqueness

`PaperLib.Analysis.HomogeneousGroup.Polar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/Polar.lean) · 74 public theorems · 9 definitions · 1,250 lines

This module develops arbitrary continuous symmetric homogeneous quasi-norms `HomogeneousGroup.QuasiNorm` on Folland–Stein homogeneous groups `HomogeneousGroup G`, proves automatic bi-Lipschitz equivalence with the canonical coordinate gauge `homNorm`, compactness of closed quasi-balls and unit quasi-spheres, automatic quasi-triangle constants, the explicit Folland–Stein Radon polar surface measure `surfaceMeasure`, both Lebesgue (`lintegral`) and Bochner $L^1(G)$ polar decomposition formulas, Radon existence and uniqueness (`∃! σ`), global `lintegral` surface-measure uniqueness, radial integration identities, and exact power-weight ball/exterior integrals.

**Main declarations**

- `HomogeneousGroup.continuous_dilation_prod`, `HomogeneousGroup.measurable_dilation_prod`, `HomogeneousGroup.haarMeasure_singleton_one`: joint continuity and measurability of anisotropic dilations and nullity of `{1}` on nontrivial homogeneous groups.
- `HomogeneousGroup.QuasiNorm`: continuous symmetric degree-one homogeneous definite quasi-norms on `HomogeneousGroup G`, with `openBall`, `closedBall`, `unitSphere`, `puncturedUnitBall`, `radialProj`, `surfaceMeasure`, and `sphereArea`.
- `HomogeneousGroup.QuasiNorm.exists_bounds_homNorm`, `HomogeneousGroup.QuasiNorm.isCompact_closedBall`, `HomogeneousGroup.QuasiNorm.isCompact_unitSphere`, `HomogeneousGroup.QuasiNorm.exists_quasiTriangleConst`: equivalence of all continuous symmetric homogeneous quasi-norms with `homNorm`, compactness, and automatic quasi-triangle inequality.
- `HomogeneousGroup.QuasiNorm.surfaceMeasure_compl_unitSphere`, `HomogeneousGroup.QuasiNorm.regular_surfaceMeasure`, `HomogeneousGroup.QuasiNorm.surfaceMeasure_univ_pos`, `HomogeneousGroup.QuasiNorm.sphereArea_pos`: Radon regularity, spherical support, positivity, and finiteness of the Folland–Stein surface measure.
- `HomogeneousGroup.QuasiNorm.lintegral_eq_polar`, `HomogeneousGroup.QuasiNorm.integral_eq_polar`, `HomogeneousGroup.QuasiNorm.existsUnique_radon_polar`, `HomogeneousGroup.QuasiNorm.surfaceMeasure_unique_of_lintegral_eq_polar`: polar decomposition for Lebesgue and Banach-valued Bochner integrals, Radon existence/uniqueness, and global `lintegral` uniqueness.
- `HomogeneousGroup.QuasiNorm.lintegral_radial`, `HomogeneousGroup.QuasiNorm.integral_radial`, `HomogeneousGroup.QuasiNorm.setLIntegral_rpow_openBall`, `HomogeneousGroup.QuasiNorm.setIntegral_rpow_openBall`, `HomogeneousGroup.QuasiNorm.setLIntegral_rpow_openBall_eq_top`, `HomogeneousGroup.QuasiNorm.setLIntegral_rpow_compl_openBall`, `HomogeneousGroup.QuasiNorm.setIntegral_rpow_compl_openBall`, `HomogeneousGroup.QuasiNorm.setLIntegral_rpow_compl_openBall_eq_top`, `HomogeneousGroup.QuasiNorm.haarMeasure_openBall`: radial reduction, ball/exterior power-weight formulas, sharp integrability thresholds at $\gamma + Q = 0$, and exact ball volume.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Folland–Stein symmetric homogeneous quasi-norms, polar decomposition, and uniqueness of the Radon surface measure. (74 declarations; Folland & Stein 1982; Fischer & Ruzhansky 2016)

**Sources**: [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*


### Homogeneous Quasi-Norms, Folland–Stein Polar Decomposition, and Quasi-Ball Volumes

`PaperLib.Analysis.HomogeneousGroup.PolarDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/PolarDecomposition.lean) · 29 public theorems · 8 definitions · 888 lines

This module develops general continuous homogeneous quasi-norms `HomogeneousGroup.IsQuasiNorm` on a homogeneous group `HomogeneousGroup`, global equivalence of any two homogeneous quasi-norms, Folland–Stein polar coordinates with respect to an arbitrary homogeneous quasi-norm, exact quasi-ball volumes, sphere nullity, spherical averages, and metric-space polar decompositions at a basepoint (`MeasureTheory.HasPolarDecompositionAt`) instantiated on general homogeneous groups, Euclidean spaces, and the real Heisenberg group `TauCeti.HeisenbergGroup ℝ`.

**Main declarations**

- `HomogeneousGroup.IsQuasiNorm`: typeclass for continuous symmetric homogeneous quasi-norms $N : G \to [0, \infty)$ ($N(x^{-1}) = N(x)$, $N(\delta_r x) = r N(x)$ for $r > 0$, $N(x) = 0 \iff x = 1$), with canonical instances on `HomogeneousGroup.homNorm`, Euclidean norms on `Multiplicative (Fin d → ℝ)`, and `TauCeti.HeisenbergGroup.koranyiNorm`.
- `HomogeneousGroup.IsQuasiNorm.equiv_homNorm`, `HomogeneousGroup.IsQuasiNorm.isCompact_closedBall`, `HomogeneousGroup.IsQuasiNorm.exists_quasiTriangleConst`: global two-sided equivalence with `homNorm`, compactness of closed sublevel sets, and automatic quasi-triangle inequality.
- `HomogeneousGroup.unitSphere`, `HomogeneousGroup.quasiBall`, `HomogeneousGroup.sphericalAvg`, `HomogeneousGroup.unitSphereMeasure`: unit quasi-sphere $\mathfrak{S}_N$, open quasi-balls $B_N(x, r)$, spherical average, and Folland–Stein surface measure $\sigma_N$.
- `HomogeneousGroup.lintegral_eq_polar`, `HomogeneousGroup.integral_eq_polar`, `HomogeneousGroup.haarMeasure_quasiBall`, `HomogeneousGroup.haarMeasure_quasiSphere_eq_zero`: Folland–Stein polar integration formulas, exact quasi-ball volume $\mu(B_N(x, R)) = R^Q \sigma_N(\mathfrak{S}_N) / Q$, and quasi-sphere nullity.
- `MeasureTheory.HasPolarDecompositionAt`, `HomogeneousGroup.hasPolarDecompositionAt_of_isQuasiNorm`, `HomogeneousGroup.hasPolarDecompositionAt_euclidean`, `HomogeneousGroup.hasPolarDecompositionAt_heisenberg_koranyi`: metric-measure polar decomposition at a basepoint and witnesses on homogeneous groups, Euclidean spaces, and the Korányi Heisenberg group.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global equivalence of homogeneous quasi-norms, polar coordinates, and quasi-ball volume formulas on homogeneous groups. (29 declarations; Folland & Stein 1982; Bogachev 2007)

**Sources**: [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Concrete Polar Quasi-Norms, Euclidean and Heisenberg Witnesses, and Sharpness

`PaperLib.Analysis.HomogeneousGroup.PolarWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/PolarWitnesses.lean) · 29 public theorems · 12 definitions · 1,075 lines

This module instantiates `QuasiNorm` and `QuasiNorm.surfaceMeasure` on the canonical coordinate gauge `canonicalQuasiNorm`, general $d$-dimensional Euclidean spaces `Multiplicative (Fin d → ℝ)`, the one-dimensional real line `Multiplicative ℝ` ($Q = 1$, $\sigma = \delta_1 + \delta_{-1}$, $|\mathfrak{S}| = 2$), and the non-abelian first Heisenberg group `TauCeti.HeisenbergGroup ℝ` ($Q = 4$, both Korányi–Cygan `koranyiQuasiNorm` and balanced box `heisenbergBoxQuasiNorm` with explicit six-face Radon surface measure `heisenbergBoxSurfaceMeasure` of surface area $32$), together with separation and hypothesis-sharpness counterexamples.

**Main declarations**

- `HomogeneousGroup.canonicalQuasiNorm`: canonical symmetric coordinate quasi-norm `homNorm` bundled as a `QuasiNorm`.
- `HomogeneousGroup.euclideanQuasiNorm`, `HomogeneousGroup.euclideanQuasiNorm_two_ne_canonical`: Euclidean $\ell^2$ quasi-norm on `Multiplicative (Fin d → ℝ)` and non-coincidence with `canonicalQuasiNorm` in dimension $2$.
- `HomogeneousGroup.instSmoothHomogeneousGroupMultiplicativeReal`, `HomogeneousGroup.absQuasiNorm`, `HomogeneousGroup.absQuasiNorm_surfaceMeasure_eq`, `HomogeneousGroup.absQuasiNorm_sphereArea`: Euclidean line `Multiplicative ℝ` with $Q = 1$, Haar measure `volume`, surface measure $\delta_1 + \delta_{-1}$, and sphere area $2$.
- `HomogeneousGroup.heisenberg_exists_mul_ne_mul_comm`, `HomogeneousGroup.koranyiQuasiNorm`, `HomogeneousGroup.heisenbergBoxQuasiNorm`, `HomogeneousGroup.heisenbergBoxQuasiNorm_ne_koranyiQuasiNorm`, `HomogeneousGroup.heisenbergBoxSurfaceMeasure`, `HomogeneousGroup.heisenbergBoxQuasiNorm_surfaceMeasure_eq`, `HomogeneousGroup.heisenbergBoxQuasiNorm_sphereArea`, `HomogeneousGroup.toKoranyiHomeomorph`, `HomogeneousGroup.instProperSpaceWithKoranyiMetric`: non-abelian Heisenberg group `TauCeti.HeisenbergGroup ℝ` ($Q = 4$), Korányi and balanced box quasi-norms, six-face Radon surface measure, exact sphere area $32$, and scoped `ProperSpace` / Borel structures on `TauCeti.HeisenbergGroup.WithKoranyiMetric`.
- `HomogeneousGroup.haarMeasure_singleton_one_multiplicative_fin_zero`, `HomogeneousGroup.surfaceMeasure_multiplicative_fin_zero`, `HomogeneousGroup.heisenberg_unbalancedBox_inv_ne`: sharpness of nontriviality and inversion symmetry.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for concrete polar quasi-norm witnesses on Euclidean spaces and Heisenberg groups. (29 declarations; Folland & Stein 1982; Bonfiglioli, Lanconelli & Uguzzoni 2007)

**Sources**: [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*


### General Homogeneous Quasi-Norms and Polar Decomposition

`PaperLib.Analysis.HomogeneousGroup.QuasiNormPolar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/QuasiNormPolar.lean) · 75 public theorems · 10 definitions · 1,368 lines

This module develops general continuous homogeneous quasi-norms `IsHomogQuasiNorm` on a homogeneous group `HomogeneousGroup` in the sense of Folland–Stein (Proposition 1.15): two-sided equivalence with the canonical norm `homNorm`, compactness of closed quasi-balls and spheres, automatic quasi-triangle inequality, exact volume scaling, nullity of spheres, the polar homeomorphism onto $(0, \infty) \times \mathfrak{S}_N$, the unique finite Radon surface measure `quasiSphereMeasure`, polar Lebesgue/Bochner integration formulas, radial slice identities, and concrete witnesses.

**Main declarations**

- `HomogeneousGroup.IsHomogQuasiNorm`, `HomogeneousGroup.isQuasiNorm_iff`, `HomogeneousGroup.IsHomogQuasiNorm.map_one`, `HomogeneousGroup.IsHomogQuasiNorm.pos_iff`, `HomogeneousGroup.IsHomogQuasiNorm.ne_zero_iff`: general homogeneous quasi-norms and basic properties.
- `HomogeneousGroup.originQuasiBall`, `HomogeneousGroup.closedQuasiBall`, `HomogeneousGroup.quasiSphere`, `HomogeneousGroup.unitQuasiSphere`: open/closed quasi-balls, spheres, and the unit quasi-sphere.
- `HomogeneousGroup.IsHomogQuasiNorm.exists_pos_le_and_le_homNorm`, `HomogeneousGroup.IsHomogQuasiNorm.isCompact_closedQuasiBall`, `HomogeneousGroup.IsHomogQuasiNorm.isCompact_quasiSphere`, `HomogeneousGroup.IsHomogQuasiNorm.isCompact_unitQuasiSphere`, `HomogeneousGroup.IsHomogQuasiNorm.exists_quasiTriangle`: two-sided equivalence with `homNorm`, compactness, and quasi-triangle inequality.
- `HomogeneousGroup.IsHomogQuasiNorm.unitQuasiSphere_nonempty`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_quasiBall_pos`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_closedQuasiBall_lt_top`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_quasiBall_eq_closedQuasiBall`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_quasiBall`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_closedQuasiBall`, `HomogeneousGroup.haarMeasure_singleton_one_eq_zero`, `HomogeneousGroup.IsHomogQuasiNorm.haarMeasure_quasiSphere_eq_zero`: volume scaling and null spheres.
- `HomogeneousGroup.IsHomogQuasiNorm.polarHomeomorph`: radial-angular polar homeomorphism `(Ioi (0 : ℝ) × unitQuasiSphere N) ≃ₜ ({(1 : G)}ᶜ : Set G)`.
- `HomogeneousGroup.quasiSphereMeasure`, `HomogeneousGroup.isFiniteMeasure_quasiSphereMeasure`, `HomogeneousGroup.regular_quasiSphereMeasure`, `HomogeneousGroup.quasiSphereMeasure_univ`, `HomogeneousGroup.quasiSphereMeasure_univ_eq_quasiBall`, `HomogeneousGroup.quasiSphereMeasure_univ_pos`, `HomogeneousGroup.quasiSphereMeasure_univ_ne_top`, `HomogeneousGroup.lintegral_eq_polar_quasiSphere`, `HomogeneousGroup.lintegral_eq_polar_quasiSphere'`, `HomogeneousGroup.measurable_lintegral_dilation`, `HomogeneousGroup.aemeasurable_lintegral_dilation`, `HomogeneousGroup.integrable_iff_polar`, `HomogeneousGroup.integrableOn_integral_dilation`, `HomogeneousGroup.integral_eq_polar_quasiSphere`, `HomogeneousGroup.integral_eq_polar_real`, `HomogeneousGroup.lintegral_comp_quasiNorm`, `HomogeneousGroup.setLIntegral_compl_closedQuasiBall_comp_quasiNorm`, `HomogeneousGroup.setLIntegral_closedQuasiBall_comp_quasiNorm`, `HomogeneousGroup.eq_quasiSphereMeasure_of_lintegral_indicator`, `HomogeneousGroup.eq_quasiSphereMeasure_of_integral_polar`: finite Radon surface measure, Lebesgue and Bochner polar integration, radial slice formulas, and uniqueness.
- `HomogeneousGroup.isQuasiNorm_homNorm`, `HomogeneousGroup.isQuasiNorm_euclideanNorm`, `HomogeneousGroup.quasiSphereMeasure_euclideanNorm_univ`, `HomogeneousGroup.isQuasiNorm_koranyiNorm`, `HomogeneousGroup.not_isQuasiNorm_neg_homNorm`, `HomogeneousGroup.continuous_neg_homNorm`, `HomogeneousGroup.neg_homNorm_inv`, `HomogeneousGroup.neg_homNorm_dilation`, `HomogeneousGroup.neg_homNorm_eq_zero_iff`, `HomogeneousGroup.quasiSphere_neg_homNorm_one`: canonical, Euclidean, and Korányi witnesses alongside sharpness of nonnegativity.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for general continuous homogeneous quasi-norms, closed quasi-ball compactness, and polar integration on homogeneous groups. (75 declarations; Folland & Stein 1982; Ruzhansky & Suragan 2019)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*


### Unitary Representations, Group Fourier Transform, and Rockland Spectral Calculus

`PaperLib.Analysis.HomogeneousGroup.RocklandSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/RocklandSpectral.lean) · 58 public theorems · 24 definitions · 1,491 lines

Strongly continuous unitary representations, group and measure Fourier transforms, Plancherel and positive Rockland spectral families, (under standard Lean axioms) smooth dyadic partition of unity, $L^2$ Littlewood– Paley reconstruction, fractional Rockland power bounds, and $\ell^2(\mathbb{Z})$ / signed-sum $L^2$ spectral decay bounds.

**Main declarations**

- `IsStronglyContinuousUnitary`, `dilateRep`, `dilatedKernel`, `dyadicKernel`, `groupFourierTransform`, `measureFourierTransform`, `IsPlancherelFamily`, `IsRocklandSpectralFamily`, `pvm_intertwine_integral`, `groupFourierTransform_dilated_spectralKernel`, `dyadicBump`, `dyadicBumpSymbol`, `truncPow`, `dyadicSpectralInterval`, `SatisfiesRocklandPowerBound`, `tendsto_sum_Icc_haarConv_dyadicKernel_L2`, `opNorm_dyadicSpectral_comp_dilatedMeasure_le`, `tsum_l2_smoothed_dilated_le`, `smoothedDyadicVecCLM`, `opNorm_smoothedDyadicVecCLM_le`, `opNorm_weightedSum_smoothedDyadic_L2_le`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unitary representations, group Fourier transforms, Plancherel families, and positive Rockland spectral calculus. (58 declarations; Rockland 1978; Hulanicki 1984)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Rockland 1978](https://doi.org/10.1090/s0002-9947-1978-0486314-0), *Hypoellipticity on the Heisenberg Group-Representation-Theoretic Criteria*; [Hulanicki 1984](https://doi.org/10.4064/sm-78-3-253-266), *A functional calculus for Rockland operators on nilpotent Lie groups*


### General Dyadic Littlewood–Paley Reconstruction and PVM Dilation Differentiation

`PaperLib.Analysis.HomogeneousGroup.SpectralDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/SpectralDerivative.lean) · 14 public theorems · 6 definitions · 682 lines

General $L^2$ Littlewood–Paley reconstruction for left and right Haar convolutions generated by arbitrary dyadic partitions of unity (`IsDyadicPartition`), uniform-in-spectrum operator-norm differentiation of dilated spectral multipliers $\int \eta(b s^\nu \lambda)\,dE(\lambda)$, and the $\nu$-uniform Euler derivative bound for `dyadicBump`.

**Main declarations**

- `HomogeneousGroup.tendsto_sum_Icc_haarConv_partition_L2_left`, `HomogeneousGroup.tendsto_sum_Icc_haarConv_partition_L2_right`: left and right $L^2(G)$ Littlewood–Paley reconstruction for arbitrary dyadic spectral partitions of unity `IsDyadicPartition ν c d η`.
- `HomogeneousGroup.hasDerivAt_pvm_integral_dilateSymbol`: uniform-in-spectrum operator-norm differentiation of `s ↦ P.integral (dilateSymbol (b * s ^ ν) ηSym)` for $s_0 > 0$ and $\eta \in C_c^2(\mathbb{R})$.
- `HomogeneousGroup.dyadicUnitProfile`, `HomogeneousGroup.dyadicUnitProfile_def`, `HomogeneousGroup.dyadicBump_eq_log_comp`, `HomogeneousGroup.dyadicEulerFunc`, `HomogeneousGroup.dyadicEulerFunc_def`, `HomogeneousGroup.contDiff_dyadicBump_two`, `HomogeneousGroup.dyadicEulerFunc_eq_zero_of_notMem`, `HomogeneousGroup.contDiff_dyadicEulerFunc`, `HomogeneousGroup.tsupport_dyadicEulerFunc_subset`, `HomogeneousGroup.hasCompactSupport_dyadicEulerFunc`, `HomogeneousGroup.dyadicBumpEulerBound`, `HomogeneousGroup.dyadicBumpEulerBound_def`, `HomogeneousGroup.dyadicBumpEulerBound_pos`, `HomogeneousGroup.norm_dyadicEulerFunc_le`: smoothness, compact support, and $\nu$-uniform Euler derivative bound for `dyadicBump`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for dyadic Littlewood–Paley L^2 reconstruction and projection-valued measure dilation differentiation on homogeneous groups. (14 declarations; Hulanicki 1984; Grafakos 2014)

**Sources**: [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Hulanicki 1984](https://doi.org/10.4064/sm-78-3-253-266), *A functional calculus for Rockland operators on nilpotent Lie groups*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*


### Two-Weight Integral Hardy Inequality on Homogeneous Groups

`PaperLib.Analysis.HomogeneousGroup.TwoWeightHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousGroup/TwoWeightHardy.lean) · 10 public theorems · 5 definitions · 1,115 lines

This module formalizes the Ruzhansky–Verma two-weight Muckenhoupt–Bradley characterization for the ball-average Hardy operator on a homogeneous Lie group `G` equipped with a continuous homogeneous quasi-norm `N` (`1 < p ≤ q < ∞`), reducing the group inequality via Folland–Stein polar decomposition (`PaperLib.Analysis.HomogeneousGroup.PolarDecomposition`) to the one-dimensional half-line Muckenhoupt–Bradley theory (`PaperLib.Analysis.HomogeneousGroup.HalfLineHardy`).

**Main declarations**

- `HomogeneousGroup.homogMuckenhouptConst`, `HomogeneousGroup.homogMuckenhouptConst_def`, `HomogeneousGroup.homogMuckenhouptConst_eq_iSup_group`: the homogeneous Muckenhoupt–Bradley constant $\mathbf{A}_Q(u, v)$ on $(G, N)$.
- `HomogeneousGroup.HoldsTwoWeightHomogHardy`, `HomogeneousGroup.holdsTwoWeightHomogHardy_iff`, `HomogeneousGroup.HoldsTwoWeightHomogHardy.nonneg`, `HomogeneousGroup.HoldsTwoWeightHomogHardy.mono`, `HomogeneousGroup.bestTwoWeightHomogHardyConst`, `HomogeneousGroup.bestTwoWeightHomogHardyConst_def`: the two-weight ball Hardy inequality predicate and best-constant infimum.
- `HomogeneousGroup.holdsTwoWeightHomogHardy_of_lt_top`, `HomogeneousGroup.homogMuckenhouptConst_le_of_holdsTwoWeightHomogHardy`, `HomogeneousGroup.exists_holdsTwoWeightHomogHardy_iff`, `HomogeneousGroup.bestTwoWeightHomogHardyConst_mem_Icc`: Ruzhansky–Verma necessity, sufficiency, characterization (`1 < p ≤ q < ∞`), and best-constant enclosure.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for two-weight Muckenhoupt–Bradley integral Hardy inequality on homogeneous Lie groups. (10 declarations; Ruzhansky & Verma 2019; Muckenhoupt 1972; Bradley 1978)

**Sources**: [Ruzhansky & Suragan 2019](https://doi.org/10.1007/978-3-030-02895-4), *Hardy Inequalities on Homogeneous Groups*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Ruzhansky & Verma 2019](https://doi.org/10.1098/rspa.2018.0310), *Hardy inequalities on metric measure spaces*; [Muckenhoupt 1972](https://doi.org/10.4064/sm-44-1-31-38), *Hardy's inequality with weights*; [Bradley 1978](https://doi.org/10.4153/cmb-1978-071-7), *Hardy Inequalities with Mixed Norms*


