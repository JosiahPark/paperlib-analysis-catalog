# Fractional Primitive Equations

Area `PaperLib.Analysis.FractionalPrimitiveEquations` of DeepMind's PaperLib: 14 modules, 375 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbdoLinTan` | 25 | Poiseuille Shear Witnesses and Conditional Abdo–Lin–Tan BKM Continuation Corollaries |
| `ContinuationCriterion` | 26 | Beale–Kato–Majda Continuation, Couette Shear Flows, and Channel Obstructions |
| `HarmonicBounds` | 31 | Canonical Periodic Harmonic-Analytic Megatheorems, Endpoints, and Obstructions |
| `HydrostaticChannel` | 56 | Hydrostatic Periodic Channel Spaces and Beale–Kato–Majda Predicates |
| `KatoPonce` | 25 | Admissible Kato–Ponce Exponents and Periodic Harmonic-Analytic Predicates |
| `KatoPonce/PeriodicDyadic` | 41 | Periodic Littlewood–Paley Dyadic Operators and Maximal Bounds |
| `KatoPonce/PeriodicKatoPonce` | 1 | Periodic Kato–Ponce Fractional Leibniz Inequality on $\mathbb{T}$ |
| `KatoPonce/PeriodicParaproduct` | 11 | Periodic Bony Paraproduct Estimates on $\mathbb{T}$ |
| `KatoPonce/PeriodicSquareFunction` | 9 | Periodic Weighted Littlewood–Paley Square Function Estimates on $\mathbb{T}$ |
| `LeibnizInterpolation` | 23 | Periodic Kato–Ponce Fractional Leibniz and Brezis–Mironescu Interpolation Pillars |
| `PeriodicHilbert/EvenLp` | 8 | Complex-Linear Periodic Hilbert Transform and Even-Integer $L^{2k}$ Bounds |
| `PeriodicHilbert/RieszBounds` | 6 | M. Riesz Periodic Hilbert Transform $L^p(\mathbb{T})$ Boundedness and $L^1$ Obstruction |
| `PeriodicMultiplier` | 108 | Real-Valued Periodic Fourier Multipliers and Fractional Laplacian Calculus |
| `PeriodicSobolev` | 5 | Hardy–Littlewood–Sobolev Critical 1D Periodic Fractional Sobolev Embedding |

### Poiseuille Shear Witnesses and Conditional Abdo–Lin–Tan BKM Continuation Corollaries

`PaperLib.Analysis.FractionalPrimitiveEquations.AbdoLinTan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/AbdoLinTan.lean) · 25 public theorems · 3 definitions · 564 lines

This module pairs a stationary parabolic Poiseuille shear-flow witness family and general-horizon channel-admissibility sharpness obstructions with conditional Beale–Kato–Majda (BKM) continuation corollaries (assuming `AbdoLinTanBKMContinuationStatement`) for the two-dimensional incompressible primitive equations with horizontal fractional dissipation $\nu \Lambda_h^\alpha u$ on the periodic hydrostatic channel $\Omega = \mathbb{T} \times [0, 1]$:

1. **Parabolic Poiseuille shear flow and general-horizon sharpness**: `poiseuilleVelocity`, `poiseuilleVorticity`, and `poiseuilleVertDerivVorticity` construct the stationary zero-mean triple $(z^2 - z + 1/6, 2z - 1, 2)$, proving that none of the three fields is $\mu_\Omega$-almost everywhere zero, and unconditionally verifying admissibility, classical smooth solution, dominated initial norms, strong solution, enhanced regularity, and the BKM criterion; `not_isStrongChannelSolutionOn_const_one` and `not_existsStrongBKMChannelContinuation_const_one` show sharpness of the vertical zero-mean admissibility condition for every horizon $T \ge 0$.
2. **Conditional Abdo–Lin–Tan / Tan–Ye BKM continuation corollaries**: Assuming `AbdoLinTanBKMContinuationStatement` (Abdo–Lin–Tan 2025, `arXiv:2508.12883`; Tan–Ye 2025, `arXiv:2511.02723`), the theorems in the second section derive subset-scoped continuation, direct strong continuation, critical ($\alpha = 1$) and horizontal-Laplacian ($\alpha = 2$) endpoint specializations, and $\mu_\Omega$-a.e. uniqueness among strong solutions satisfying the BKM criterion.

**Main declarations**

- `poiseuilleVelocity`, `poiseuilleVorticity`, `poiseuilleVertDerivVorticity`: stationary parabolic Poiseuille shear profile $(z^2 - z + 1/6, 2z - 1, 2)$ on `UnitAddCircle × ℝ`.
- `not_ae_eq_zero_poiseuilleVelocity`, `not_ae_eq_zero_poiseuilleVorticity`, `not_ae_eq_zero_poiseuilleVertDerivVorticity`, `memVerticalZeroMeanL2_poiseuilleVelocity`, `hasVerticalWeakDerivOnChannel_poiseuilleVelocity`, `hasVerticalWeakDerivOnChannel_poiseuilleVorticity`, `isAdmissibleInitialData_poiseuille`, `isSmoothChannelSolutionOn_poiseuille`, `hasDominatedSmoothInitialNorms_poiseuille`, `isStrongChannelSolutionOn_poiseuille`, `satisfiesEnhancedSolutionRegularity_poiseuille`, `satisfiesBKMCriterionOn_poiseuille`: Poiseuille shear-flow witnesses across all hydrostatic channel predicates.
- `not_isStrongChannelSolutionOn_const_one`, `not_existsStrongBKMChannelContinuation_const_one`: general-$T$ ($T \ge 0$) inadmissibility sharpness obstructions.
- `fractionalPEBKMContinuation_of_subset`, `existsStrongBKMChannelContinuation_of_uniformSmoothBKMBound`, `existsStrongBKMChannelContinuation_critical_one`, `existsStrongBKMChannelContinuation_laplacian_two`, `strongChannelSolution_ae_eq_of_bkm`: conditional corollaries assuming `hBKM : AbdoLinTanBKMContinuationStatement`.

**Literature-linked results**

- *theorem, close match* — Verifies admissibility, classical and strong solution regularity, and Beale-Kato-Majda integrability for Poiseuille shear flows, proves sharpness of vertical zero-mean admissibility, and derives conditional strong continuation and uniqueness consequences from the Beale-Kato-Majda continuation hypothesis for fractionally dissipated primitive equations. (25 declarations; Beale, Kato & Majda 1984; Cao & Titi 2007; Cao, Li & Titi 2015; Cao, Li & Titi 2017)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Cao & Titi 2007](https://doi.org/10.4007/annals.2007.166.245), *Global well-posedness of the three-dimensional viscous primitive equations of large scale ocean and atmosphere dynamics*; [Cao, Li & Titi 2015](https://doi.org/10.1002/cpa.21576), *Global Well-Posedness of the Three-Dimensional Primitive Equations with Only Horizontal Viscosity and Diffusion*; [Beale, Kato & Majda 1984](https://doi.org/10.1007/bf01212349), *Remarks on the breakdown of smooth solutions for the 3-D Euler equations*; [Cao, Li & Titi 2017](https://doi.org/10.1016/j.jfa.2017.01.018), *Strong solutions to the 3D primitive equations with only horizontal dissipation: Near H1 initial data*


### Beale–Kato–Majda Continuation, Couette Shear Flows, and Channel Obstructions

`PaperLib.Analysis.FractionalPrimitiveEquations.ContinuationCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/ContinuationCriterion.lean) · 26 public theorems · 3 definitions · 391 lines

Global Abdo–Lin–Tan Beale–Kato–Majda continuation statement on the periodic hydrostatic channel $\Omega = \mathbb{T} \times [0, 1]$, direct strong-continuation eliminators and BKM integral criterion monotonicity, stationary zero-mean Couette shear-flow witnesses $(z - 1/2, 1, 0)$ for all admissible, classical smooth, strong, and enhanced-regularity channel predicates, and sharp boundary obstructions for constant profiles, negative BKM bounds, and degenerate horizons $T = 0$.

**Main declarations**

- `AbdoLinTanBKMContinuationStatement`, `AbdoLinTanBKMContinuationStatement.exists_strong_continuation`: global Abdo–Lin–Tan Beale–Kato–Majda continuation statement on `Set.univ` and direct strong-continuation eliminator.
- `SatisfiesBKMCriterionOn.mono_bound`, `SatisfiesBKMCriterionOn.mono_time`: upper-bound and subinterval monotonicity of the Beale–Kato–Majda integral criterion.
- `couetteVelocity`, `couetteVorticity`: stationary zero-mean Couette horizontal shear profile $u_{\mathrm{sh}}(x, z) = z - 1/2$ and constant vorticity $\omega_{\mathrm{sh}}(x, z) = 1$.
- `isAdmissibleInitialData_couette`, `isSmoothChannelSolutionOn_couette`, `hasDominatedSmoothInitialNorms_couette`, `isStrongChannelSolutionOn_couette`, `satisfiesEnhancedSolutionRegularity_couette`, `satisfiesBKMCriterionOn_couette`: unconditional Couette shear-flow witnesses across admissible, classical smooth, strong, enhanced-regularity, and BKM predicates.
- `not_memVerticalZeroMeanL2_const_one`, `not_isAdmissibleInitialData_const_one`, `not_satisfiesBKMCriterionOn_neg_bound`, `not_hasUniformSmoothBKMBound_neg_bound`, `not_existsStrongBKMChannelContinuation_zero_const_one`, `not_fractionalPEBKMContinuationFor_zero_horizon`: constant-profile, negative-bound, and zero-horizon boundary obstructions.

**Literature-linked results**

- *theorem, close match* — Establishes monotonicity of the Beale-Kato-Majda integral criterion, strong-continuation eliminators, unconditional verification on Couette shear flows, and boundary obstructions for non-zero-mean profiles, negative bounds, and zero time horizons. (26 declarations; Beale, Kato & Majda 1984; Cao & Titi 2007; Cao, Li & Titi 2017)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Beale, Kato & Majda 1984](https://doi.org/10.1007/bf01212349), *Remarks on the breakdown of smooth solutions for the 3-D Euler equations*; [Cao & Titi 2007](https://doi.org/10.4007/annals.2007.166.245), *Global well-posedness of the three-dimensional viscous primitive equations of large scale ocean and atmosphere dynamics*; [Cao, Li & Titi 2015](https://doi.org/10.1002/cpa.21576), *Global Well-Posedness of the Three-Dimensional Primitive Equations with Only Horizontal Viscosity and Diffusion*; [Cao, Li & Titi 2017](https://doi.org/10.1016/j.jfa.2017.01.018), *Strong solutions to the 3D primitive equations with only horizontal dissipation: Near H1 initial data*


### Canonical Periodic Harmonic-Analytic Megatheorems, Endpoints, and Obstructions

`PaperLib.Analysis.FractionalPrimitiveEquations.HarmonicBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/HarmonicBounds.lean) · 31 public theorems · 5 definitions · 783 lines

Global periodic harmonic-analytic statements on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) with normalized Haar probability measure, full-space endpoint estimates, unconditional validity on `cosModeSpan`, and sharp parameter and endpoint obstructions.

**Main declarations**

- `cosModeSpan`, `cosMode_one_mem_cosModeSpan`, `not_ae_eq_zero_cosMode_one`: span of $\phi_1$.
- `MRieszPeriodicHilbertStatement`, `periodicHilbertLpBoundednessOn_univ_two`, `periodicHilbertLpBoundedness_cosModeSpan`, `not_periodicHilbertLpBoundednessOn_univ_top`.
- `KenigPonceVegaPeriodicLeibnizStatement`, `periodicKatoPonceLeibniz_cosModeSpan`, `not_periodicKatoPonceLeibnizAt_univ_neg_one`.
- `BrezisMironescuPeriodicGNStatement`, `periodicFractionalGNAt_univ_zero`, `periodicFractionalGagliardoNirenberg_cosModeSpan`, `not_periodicFractionalGNAt_univ_two_one`.
- `HardyLittlewoodPeriodicSobolevStatement`, `HardyLittlewoodPeriodicSobolevStatement.exists_fracLaplacian_bound`, `periodicFractionalSobolevEmbeddingAt_univ_two`, `periodicFractionalSobolevEmbedding_cosModeSpan`, `not_periodicFractionalSobolevEmbeddingAt_univ_one`.

**Literature-linked results**

- *theorem, close match* — Proves L2 endpoint validity, unconditional verification on the fundamental cosine-mode subspace, and sharp endpoint counterexamples at p = 1, p = infinity, and negative orders for the four periodic harmonic-analytic bounds. (31 declarations; Riesz 1928; Kato & Ponce 1988; Kenig, Ponce & Vega 1993; Mironescu & Brezis 2017)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*; [Mironescu & Brezis 2017](https://doi.org/10.1016/j.anihpc.2017.11.007), *Gagliardo-Nirenberg inequalities and non-inequalities: The full story*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*


### Hydrostatic Periodic Channel Spaces and Beale–Kato–Majda Predicates

`PaperLib.Analysis.FractionalPrimitiveEquations.HydrostaticChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/HydrostaticChannel.lean) · 56 public theorems · 21 definitions · 811 lines

Analytic function spaces, slicewise fractional Laplacian regularity, weak vertical derivatives, classical and strong PDE formulations, and Abdo–Lin–Tan Beale–Kato–Majda continuation predicates for the two-dimensional incompressible primitive equations with horizontal fractional dissipation $\nu \Lambda_h^\alpha u$ on the periodic hydrostatic strip $\Omega = \mathbb{T} \times [0, 1]$ (`UnitAddCircle × ℝ` equipped with `channelMeasure`).

**Main declarations**

- `verticalMeasure`, `channelMeasure`: probability measures $\mu_z$ on $[0, 1]$ and $\mu_\Omega = \mu_x \otimes \mu_z$ on $\mathbb{T} \times \mathbb{R}$.
- `deltaMinExponent`: minimal horizontal regularity exponent $\delta_m(\alpha) = \max(\alpha/2, 2(-\alpha^2 - \alpha + 3)/(3 - \alpha))$.
- `horizFracChannel`, `MemHorizFracL2`, `aestronglyMeasurable_horizFracChannel`, `memHorizFracL2_of_le`: slicewise horizontal fractional Laplacian $\Lambda_h^s$, joint slicewise fractional $L^2(\Omega)$ domain $\mathcal{D}_h^s(\Omega)$, joint measurability, and Sobolev inclusion.
- `verticalVelocity`, `MemVerticalZeroMeanL2`, `HasVerticalWeakDerivOnChannel`: hydrostatic vertical velocity recovery $\widetilde{w}[u]$, vertical zero-mean space $\mathsf{H}$, and weak vertical derivative $\partial_z f = g$.
- `IsAdmissibleInitialData`, `IsAdmissibleInitialData.memHorizFracL2_half`, `IsStrongChannelSolutionOn`, `SatisfiesEnhancedSolutionRegularity`, `SatisfiesBKMCriterionOn`: admissible initial data, projected strong channel solutions, enhanced regularity, and the BKM integral criterion.
- `smoothChannelVelocity`, `smoothChannelVorticity`, `smoothChannelVertDerivVorticity`, `IsSmoothChannelSolutionOn`, `HasDominatedSmoothInitialNorms`: descended smooth profiles, classical smooth channel solutions, and initial norm domination.
- `HasUniformSmoothBKMBound`, `ExistsStrongBKMChannelContinuation`, `FractionalPEBKMContinuationFor`, `FractionalPEBKMContinuation`: uniform smooth BKM bounds, strong BKM continuation, and fixed-datum / class-scoped Abdo–Lin–Tan continuation predicates.

**Literature-linked results**

- *theorem, close match* — Establishes product-measure properties, joint measurability and monotone Sobolev inclusions for slicewise horizontal fractional Laplacians, hydrostatic vertical velocity identities, and compatibility between smooth and strong channel solutions. (56 declarations; Cao & Titi 2007; Cao, Li & Titi 2015; Cao, Li & Titi 2017; Beale, Kato & Majda 1984)

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Cao & Titi 2007](https://doi.org/10.4007/annals.2007.166.245), *Global well-posedness of the three-dimensional viscous primitive equations of large scale ocean and atmosphere dynamics*; [Cao, Li & Titi 2015](https://doi.org/10.1002/cpa.21576), *Global Well-Posedness of the Three-Dimensional Primitive Equations with Only Horizontal Viscosity and Diffusion*; [Beale, Kato & Majda 1984](https://doi.org/10.1007/bf01212349), *Remarks on the breakdown of smooth solutions for the 3-D Euler equations*; [Cao, Li & Titi 2017](https://doi.org/10.1016/j.jfa.2017.01.018), *Strong solutions to the 3D primitive equations with only horizontal dissipation: Near H1 initial data*


### Admissible Kato–Ponce Exponents and Periodic Harmonic-Analytic Predicates

`PaperLib.Analysis.FractionalPrimitiveEquations.KatoPonce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/KatoPonce.lean) · 25 public theorems · 9 definitions · 401 lines

Flags: 1 formalization caveat

Class-scoped periodic harmonic-analytic predicates and admissible Kato–Ponce Hölder exponent tuples on the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) with normalized Haar probability measure: M. Riesz periodic Hilbert transform $L^p(\mathbb{T})$ boundedness, `IsKatoPonceExponents` with `ENNReal.HolderTriple` characterization, factor-swap symmetry, concrete admissible families, and endpoint exclusions, plus domain-guarded periodic Kato–Ponce fractional Leibniz, Brezis–Mironescu fractional Gagliardo–Nirenberg interpolation, and critical fractional Sobolev embedding predicates.

**Main declarations**

- `PeriodicHilbertLpBoundednessOn`, `PeriodicHilbertLpBoundedness`, `PeriodicHilbertLpBoundedness.mono`: domain-guarded M. Riesz $L^p(\mathbb{T})$ boundedness of the periodic Hilbert transform $\mathcal{H}$.
- `IsKatoPonceExponents`, `IsKatoPonceExponents.holderTriple_first`, `IsKatoPonceExponents.holderTriple_second`, `IsKatoPonceExponents.of_holderTriple`, `isKatoPonceExponents_iff_holderTriple`, `IsKatoPonceExponents.symm`: admissible Kato–Ponce exponent tuples $(r, p_1, q_1, p_2, q_2) \in [0, \infty]^5$ and their Hölder-triple algebra.
- `instIsKatoPonceExponentsTwoTop`, `instIsKatoPonceExponentsTwoFour`, `isKatoPonceExponents_two_top_two`, `isKatoPonceExponents_two_top_of_gt_two`, `isKatoPonceExponents_sub_two_symm`, `not_isKatoPonceExponents_one_target`, `not_isKatoPonceExponents_one_left`, `not_isKatoPonceExponents_two_two_top`: admissible families and sharp endpoint exclusions for `IsKatoPonceExponents`.
- `PeriodicKatoPonceLeibnizAt`, `PeriodicKatoPonceLeibniz`, `PeriodicKatoPonceLeibniz.periodicKatoPonceLeibnizAt`, `PeriodicKatoPonceLeibniz.mono`: domain-guarded periodic Kato–Ponce fractional Leibniz property.
- `PeriodicFractionalGNAt`, `PeriodicFractionalGagliardoNirenberg`, `PeriodicFractionalGagliardoNirenberg.mono`: domain-guarded Brezis–Mironescu periodic fractional Gagliardo–Nirenberg interpolation property.
- `PeriodicFractionalSobolevEmbeddingAt`, `PeriodicFractionalSobolevEmbedding`, `PeriodicFractionalSobolevEmbedding.mono`: domain-guarded critical periodic fractional Sobolev embedding on zero-mean profiles.

**Literature-linked results**

- *theorem, close match* — Characterizes admissible Kato-Ponce exponent tuples via Holder triples, proves factor-swap symmetry and monotonic restriction across profile classes, and establishes admissible exponent families and endpoint exclusions. (25 declarations; Kato & Ponce 1988; Grafakos & Oh 2013; Kenig, Ponce & Vega 1993; Mironescu & Brezis 2017)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Mironescu & Brezis 2017](https://doi.org/10.1016/j.anihpc.2017.11.007), *Gagliardo-Nirenberg inequalities and non-inequalities: The full story*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*


### Periodic Littlewood–Paley Dyadic Operators and Maximal Bounds

`PaperLib.Analysis.FractionalPrimitiveEquations.KatoPonce.PeriodicDyadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/KatoPonce/PeriodicDyadic.lean) · 41 public theorems · 4 definitions · 1,443 lines

Flags: 1 formalization caveat

Periodic Littlewood–Paley dyadic blocks and low-pass projections on the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`), their Poisson-summation convolution representation via inverse Fourier transforms of Schwartz symbols, Young's $L^p(\mathbb{T})$ convolution inequality, and the $L^p(\mathbb{T})$ dyadic maximal inequality for $1 < p \le \infty$.

**Main declarations**

- `dyadicBump`, `dyadicLowPassSymbol`, `dyadicBlockSymbol`: concrete radial smooth bump on $\mathbb{R}$ supported in $[-3/4, 3/4]$ with plateau $[-1/2, 1/2]$, low-pass cutoffs $\Phi_N(\xi) = \varphi(2^{-N}\xi)$, and inhomogeneous Littlewood–Paley blocks $\psi_j$.
- `periodicSchwartzOp`: periodic Fourier multiplier $T_\sigma f(x) = \sum_{k \in \mathbb{Z}} \sigma(k)\widehat{f}(k) e^{2\pi i k x}$ for $\sigma \in \mathcal{S}(\mathbb{R}, \mathbb{C})$.
- `periodicSchwartzOp_eq_integral_fourierInv`, `periodicSchwartzOp_eq_integral_fourierInv_sub`: Poisson-summation convolution formulas on $\mathbb{T}$.
- `eLpNorm_periodicSchwartzOp_le`: Young's inequality $\|T_\sigma f\|_{L^p(\mathbb{T})} \le \|\mathcal{F}^{-1}\sigma\|_{L^1(\mathbb{R})}\|f\|_{L^p(\mathbb{T})}$ for $1 \le p \le \infty$.
- `exists_eLpNorm_iSup_dyadicLowPass_le`, `exists_eLpNorm_iSup_dyadicBlock_le`: dyadic maximal bounds for $\sup_N |S_N f|$ and $\sup_j |\Delta_j f|$ in $L^p(\mathbb{T})$ for all $1 < p \le \infty$.

**Literature-linked results**

- *theorem, close match* — Proves Poisson-summation periodic convolution representations, Young Lp multiplier bounds, and Lp dyadic maximal inequalities for low-pass and Littlewood-Paley block families on the circle. (41 declarations; Grafakos & Oh 2013; Kenig, Ponce & Vega 1993)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*


### Periodic Kato–Ponce Fractional Leibniz Inequality on $\mathbb{T}$

`PaperLib.Analysis.FractionalPrimitiveEquations.KatoPonce.PeriodicKatoPonce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/KatoPonce/PeriodicKatoPonce.lean) · 1 public theorems · 0 definitions · 1,182 lines

Complete proof under standard Lean axioms of the Kenig–Ponce–Vega / Grafakos–Oh / Bourgain–Li periodic Kato–Ponce fractional Leibniz inequality on the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) for every order $s > 0$ and every admissible exponent tuple `[IsKatoPonceExponents r p₁ q₁ p₂ q₂]`.

**Main declarations**

- `kenigPonceVega_periodic_katoPonce_leibniz_proof`: pure-proof under standard Lean axioms of `PeriodicKatoPonceLeibnizAt Set.univ s r p₁ q₁ p₂ q₂` for every $s > 0$ and `[IsKatoPonceExponents r p₁ q₁ p₂ q₂]`.

**Literature-linked results**

- *theorem, close match* — Completes the unconditional proof of the periodic Kato-Ponce fractional Leibniz inequality on the unit circle for all positive fractional orders and admissible Holder exponent tuples via Bony paraproduct decomposition and Lp duality. (1 declaration; Kato & Ponce 1988; Kenig, Ponce & Vega 1993; Grafakos & Oh 2013)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*


### Periodic Bony Paraproduct Estimates on $\mathbb{T}$

`PaperLib.Analysis.FractionalPrimitiveEquations.KatoPonce.PeriodicParaproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/KatoPonce/PeriodicParaproduct.lean) · 11 public theorems · 2 definitions · 1,416 lines

Littlewood–Paley paraproduct pairing estimates on the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) against finite trigonometric polynomials: three-factor Hölder bounds, a discrete geometric Schur test, spectral-support projections for products of periodic Schwartz multipliers, and uniform $N$-independent bounds for the low-high, low-diagonal, and high-high Bony paraproduct blocks.

**Main declarations**

- `trigPoly`, `trigPolyFracLaplacian`: finite trigonometric polynomials on `UnitAddCircle` and their spectral fractional Laplacians.
- `exists_lowHigh_pairing_le`: uniform low-high paraproduct pairing bound via the dyadic low-pass maximal function and weighted Littlewood–Paley square functions.
- `integral_zero_zero_pairing_eq_zero`, `exists_zero_low_pairing_le`: vanishing of the $(0, 0)$ mode pairing and uniform Young–Hölder bound for the $(0, 1)$ and $(0, 2)$ diagonal blocks.
- `exists_highHigh_pairing_le`: uniform high-high diagonal paraproduct pairing bound via the discrete geometric Schur test, the dyadic block maximal function, and weighted square functions.

**Literature-linked results**

- *theorem, close match* — Establishes uniform truncation-independent pairing bounds for the low-high, low-diagonal, and high-high Bony paraproduct blocks on the unit circle using dyadic maximal and weighted Littlewood-Paley square functions. (11 declarations; Grafakos & Oh 2013; Kato & Ponce 1988; Kenig, Ponce & Vega 1993)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*


### Periodic Weighted Littlewood–Paley Square Function Estimates on $\mathbb{T}$

`PaperLib.Analysis.FractionalPrimitiveEquations.KatoPonce.PeriodicSquareFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/KatoPonce/PeriodicSquareFunction.lean) · 9 public theorems · 11 definitions · 1,306 lines

Vector-valued Calderón–Zygmund $L^p(\mathbb{R})$ bounds and de Leeuw transference from $\mathbb{R}$ to the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) for dyadically rescaled smooth annular Fourier multipliers, specialized to the fractional-Laplacian weighted Littlewood–Paley family $\eta_t(\xi) = (2\pi|\xi|)^t \psi_1(\xi)$.

**Main declarations**

- `annularSymbol`, `annularSymbol_apply`: dyadically rescaled complex Schwartz symbols $\xi \mapsto \eta(2^{-j}\xi)$ built from a smooth real-valued annularly supported profile $\eta$.
- `exists_eLpNorm_periodicAnnularSquare_le`: uniform periodic square-function estimate $\|\bigl(\sum_{j < N} |T_{\eta(2^{-j}\cdot)} f|^2\bigr)^{1/2}\|_{L^p(\mathbb{T})} \le C \|f\|_{L^p(\mathbb{T})}$ for all $1 < p < \infty$ via Euclidean Calderón–Zygmund theory and de Leeuw transference.
- `weightedDyadicFun`, `weightedDyadicSymbol`, `weightedDyadicSymbol_int_eq`: smooth weighted annular Littlewood–Paley family $\eta_t(2^{-j}\xi) = 2^{-jt}(2\pi|\xi|)^t \psi_{j+1}(\xi)$.
- `periodicSchwartzOp_weightedDyadicSymbol_neg_fracLaplacian`: exact spectral cancellation identity $T_{\eta_{-s}(2^{-j}\cdot)}(\Lambda_h^s g) = 2^{js} \Delta_{j+1} g$.
- `exists_eLpNorm_weightedDyadicSquare_le`: uniform weighted Littlewood–Paley square-function estimate on $\mathbb{T}$ for arbitrary real weight $t \in \mathbb{R}$ and $1 < p < \infty$.

**Literature-linked results**

- *theorem, close match* — Proves periodic annular Littlewood-Paley square-function Lp bounds via Euclidean vector-valued Calderon-Zygmund theory and transference, together with spectral fractional-Laplacian cancellation identities. (9 declarations; Grafakos & Oh 2013; Kenig, Ponce & Vega 1993)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*


### Periodic Kato–Ponce Fractional Leibniz and Brezis–Mironescu Interpolation Pillars

`PaperLib.Analysis.FractionalPrimitiveEquations.LeibnizInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/LeibnizInterpolation.lean) · 23 public theorems · 1 definitions · 458 lines

Canonical periodic harmonic-analytic results on the one-dimensional unit torus $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) with normalized Haar probability measure, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Base cases (under standard Lean axioms)**:
- `modeSpan`: real linear span $\mathcal{E}_n = \{c\,\phi_n : c \in \mathbb{R}\}$ of any cosine mode $\phi_n(x) = \cos(2\pi n x)$.
- `periodicKatoPonceLeibniz_modeSpan`: unconditional periodic Kato–Ponce fractional Leibniz rule on `modeSpan n` for every nonzero mode $n \ne 0$.
- `periodicKatoPonceLeibnizAt_univ_zero_of_two_le`: unconditional full-space $s = 0$ Kato–Ponce base case for admissible exponents with target $r \ge 2$ and constant $C = 1$.
- `periodicFractionalGNAt_univ_self`: unconditional full-space $j = m \ne 0$, $p = 2$ endpoint of periodic fractional Gagliardo–Nirenberg interpolation with constant $C = 1$.
- `periodicFractionalGagliardoNirenberg_modeSpan`: unconditional Brezis–Mironescu interpolation on `modeSpan n` for every nonzero mode $n \ne 0$.
2. **Kenig–Ponce–Vega / Grafakos–Oh / Bourgain–Li periodic Kato–Ponce theorem**: `kenigPonceVega_periodic_katoPonce_leibniz` and its unconditional corollaries `kenigPonceVegaPeriodicLeibnizStatement`, `periodicKatoPonceLeibniz_of_subset`, `periodicKatoPonceLeibnizAt_two_top_two`, `periodicKatoPonceLeibnizAt_two_four`, `periodicKatoPonceLeibnizAt_two_top_of_gt_two`, `periodicKatoPonceLeibnizAt_sub_two_symm`, `periodicKatoPonceLeibnizAt_symm`, and `exists_lpNorm_circleFracLaplacian_sq_le`.
3. **Brezis–Mironescu periodic fractional Gagliardo–Nirenberg theorem**: `brezisMironescu_periodic_fractional_gn`, proved unconditionally via smooth dyadic frequency localization (`PaperLib.Analysis.Fourier.PeriodicDyadic`), twice summation by parts for kernel decay, the Hardy–Littlewood maximal inequality (`PaperLib.Analysis.HarmonicAnalysis.hlMaximal_strong_lp`), and Hedberg pointwise optimization, together with its corollaries `brezisMironescuPeriodicGNStatement`, `periodicFractionalGagliardoNirenberg_of_subset`, `periodicFractionalGNAt_of_nonneg`, `periodicFractionalGNAt_midpoint`, and `periodicFractionalGNAt_one_two`.

**Main declarations**

- `modeSpan`, `modeSpan_def`, `mem_modeSpan_iff`, `modeSpan_one_eq_cosModeSpan`, `cosMode_mem_modeSpan`: cosine-mode real linear spans $\mathcal{E}_n$.
- `periodicKatoPonceLeibniz_modeSpan`, `periodicKatoPonceLeibnizAt_univ_zero_of_two_le`, `periodicFractionalGNAt_univ_self`, `periodicFractionalGagliardoNirenberg_modeSpan`: base-case witness theorems complementing `HarmonicBounds`.
- `kenigPonceVega_periodic_katoPonce_leibniz`: unconditional theorem for the periodic Kato–Ponce fractional Leibniz inequality.
- `kenigPonceVegaPeriodicLeibnizStatement`, `periodicKatoPonceLeibniz_of_subset`, `periodicKatoPonceLeibnizAt_two_top_two`, `periodicKatoPonceLeibnizAt_two_four`, `periodicKatoPonceLeibnizAt_two_top_of_gt_two`, `periodicKatoPonceLeibnizAt_sub_two_symm`, `periodicKatoPonceLeibnizAt_symm`, `exists_lpNorm_circleFracLaplacian_sq_le`: consequences of the periodic Kato–Ponce theorem.
- `brezisMironescu_periodic_fractional_gn`: unconditional theorem for Brezis–Mironescu periodic fractional Gagliardo–Nirenberg interpolation.
- `brezisMironescuPeriodicGNStatement`, `periodicFractionalGagliardoNirenberg_of_subset`, `periodicFractionalGNAt_of_nonneg`, `periodicFractionalGNAt_midpoint`, `periodicFractionalGNAt_one_two`: consequences of the Brezis–Mironescu theorem.

**Literature-linked results**

- *theorem, close match* — Establishes single-mode and endpoint base cases together with the full periodic Kato-Ponce fractional Leibniz theorem and the Brezis-Mironescu periodic fractional Gagliardo-Nirenberg interpolation theorem on the unit circle. (23 declarations; Kato & Ponce 1988; Kenig, Ponce & Vega 1993; Grafakos & Oh 2013; Mironescu & Brezis 2017)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Mironescu & Brezis 2017](https://doi.org/10.1016/j.anihpc.2017.11.007), *Gagliardo-Nirenberg inequalities and non-inequalities: The full story*; [Kenig, Ponce & Vega 1993](https://doi.org/10.1002/cpa.3160460405), *Well-posedness and scattering results for the generalized Korteweg-de Vries equation via the contraction principle*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*


### Complex-Linear Periodic Hilbert Transform and Even-Integer $L^{2k}$ Bounds

`PaperLib.Analysis.FractionalPrimitiveEquations.PeriodicHilbert.EvenLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/PeriodicHilbert/EvenLp.lean) · 8 public theorems · 5 definitions · 813 lines

Complex-linear lift of the periodic Hilbert transform $\mathcal{H}$ to a contraction on $L^2(\mathbb{T}, \mathbb{C})$ (`complexHilbertLp`), its Fourier-basis characterization, almost-everywhere agreement with `circleHilbertTransform` on real $L^2(\mathbb{T})$ profiles, $L^2(\mathbb{T})$ skew-adjointness, and Marcel Riesz's even-integer $L^{2k}(\mathbb{T}, \mathbb{C})$ bound $\|\mathcal{H}_{\mathbb{C}} P\|_{L^{2k}} \le 4 \cdot 4^k \|P\|_{L^{2k}}$ for complex trigonometric polynomials.

**Main declarations**

- `hilbertTransformSymbol_neg_eq_neg`: oddness $\sigma_{\mathcal{H}}(-k) = -\sigma_{\mathcal{H}}(k)$ of the periodic Hilbert transform symbol.
- `complexHilbertLp`, `complexHilbertLp_def`: complex-linear lift of the periodic Hilbert transform to `Lp ℂ 2 haarAddCircle →L[ℂ] Lp ℂ 2 haarAddCircle` and its spectral characterization.
- `norm_complexHilbertLp_le_one`: $L^2(\mathbb{T}, \mathbb{C})$ contraction bound `‖complexHilbertLp‖ ≤ 1`.
- `fourierCoeff_complexHilbertLp`, `complexHilbertLp_fourierLp`: Fourier-coefficient and trigonometric eigenmode actions of `complexHilbertLp`.
- `complexHilbertLp_ofReal_ae_eq`: almost-everywhere agreement of `complexHilbertLp` with `circleHilbertTransform` on real $L^2(\mathbb{T})$ profiles.
- `integral_circleHilbertTransform_mul_eq_neg`: $L^2(\mathbb{T})$ skew-adjointness $\int_{\mathbb{T}} (\mathcal{H} f) g = -\int_{\mathbb{T}} f (\mathcal{H} g)$.
- `eLpNorm_trigPoly_hilbert_le`: even-integer $L^{2k}(\mathbb{T}, \mathbb{C})$ bound for complex trigonometric polynomials ($k \ge 1$).

**Literature-linked results**

- *theorem, close match* — Proves Fourier-mode characterization, real-profile compatibility, L2 skew-adjointness, and Marcel Riesz's even-integer Lp norm bound for the periodic Hilbert transform on complex trigonometric polynomials. (8 declarations; Riesz 1928)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*


### M. Riesz Periodic Hilbert Transform $L^p(\mathbb{T})$ Boundedness and $L^1$ Obstruction

`PaperLib.Analysis.FractionalPrimitiveEquations.PeriodicHilbert.RieszBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/PeriodicHilbert/RieszBounds.lean) · 6 public theorems · 1 definitions · 724 lines

Density extension of the even-integer $L^{2k}$ bounds from `PeriodicHilbert.EvenLp`, Riesz–Thorin interpolation for $2 \le p < \infty$, $L^p$–$L^{p'}$ duality transfer to $1 < p < 2$, the unconditional (under standard Lean axioms) M. Riesz periodic Hilbert transform boundedness theorems on $L^p(\mathbb{T})$ ($1 < p < \infty$), and the sharp $L^1(\mathbb{T})$ endpoint obstruction.

**Main declarations**

- `mRiesz_periodicHilbertLpBoundednessOn`: `PeriodicHilbertLpBoundednessOn Set.univ p` for $1 < p < \infty$.
- `mRiesz_periodicHilbertLpBoundedness`: `PeriodicHilbertLpBoundedness ℱ` for every profile class $\mathcal{F}$.
- `mRieszPeriodicHilbertStatement`: unconditional proof of `MRieszPeriodicHilbertStatement`.
- `memLp_circleHilbertTransform`: $\mathcal{H} f \in L^p(\mathbb{T})$ for $f \in \mathcal{D}(\mathcal{H}) \cap L^p(\mathbb{T})$, $1 < p < \infty$.
- `exists_lpNorm_circleHilbertTransform_le`: explicit reflexive $L^p(\mathbb{T})$ norm bound for $\mathcal{H}$.
- `not_periodicHilbertLpBoundednessOn_univ_one`: failure of $L^1(\mathbb{T})$ boundedness of $\mathcal{H}$ on `Set.univ`.

**Literature-linked results**

- *theorem, close match* — Establishes Marcel Riesz's reflexive Lp boundedness theorem for the periodic Hilbert transform on the unit circle for 1 &lt; p &lt; infinity via Riesz-Thorin interpolation and duality, together with the sharp L1 unboundedness obstruction. (6 declarations; Riesz 1928)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*


### Real-Valued Periodic Fourier Multipliers and Fractional Laplacian Calculus

`PaperLib.Analysis.FractionalPrimitiveEquations.PeriodicMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/PeriodicMultiplier.lean) · 108 public theorems · 16 definitions · 1,452 lines

Flags: 3 formalization caveats

Real-valued periodic Fourier multiplier calculus on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) with normalized Haar probability measure: $\ell^2$ and $\ell^1$ multiplier domains, deterministic jointly-Borel $L^2(\mathbb{T})$ Fourier synthesis, the periodic fractional Laplacian $\Lambda_h^s$ bridged to `TauCeti`, the periodic Hilbert transform $\mathcal{H}$, the spectral horizontal derivative $\partial_x$, trigonometric eigenmodes, and an explicit $L^2(\mathbb{T})$ multiplier-domain separation witness.

**Main declarations**

- `circleFourierCoeff`, `MemCircleMultiplierDomain`, `SummableCircleMultiplier`, `circlePartialSum`, `circleTailEnergy`, `circleSubseqIndex`, `circleL2Synth`, `circleMultiplier`, `measurable_circleL2Synth`, `measurable_circleMultiplier_prod`, `aestronglyMeasurable_circleMultiplier_prod`: periodic Fourier coefficients, domains, and deterministic jointly-Borel multiplier synthesis.
- `fracLaplacianSymbol`, `fracLaplacianSymbol_eq_sqrtNegLaplacianSymbol_rpow`, `sq_fracLaplacianSymbol_one_eq_neg_laplacianSymbol`, `circleFracLaplacian`: fractional Laplacian.
- `hilbertTransformSymbol`, `circleHilbertTransform`, `horizDerivSymbol`, `circleHorizDeriv`: periodic Hilbert transform $\mathcal{H}$ and spectral horizontal derivative $\partial_x$.
- `cosMode`, `sinMode`, `exists_memLp_two_not_memCircleMultiplierDomain_fracLaplacian_one`: trigonometric eigenmodes and $L^2(\mathbb{T})$ domain-separation witness.

**Literature-linked results**

- *theorem, close match* — Proves Parseval identities, joint Borel measurability of L2 Fourier synthesis, agreement of the periodic fractional Laplacian with TauCeti, spectral calculus of the periodic Hilbert transform and horizontal derivative, and trigonometric eigenmode evaluations. (108 declarations; Riesz 1928; Mironescu & Brezis 2017; Kato & Ponce 1988)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*; [Mironescu & Brezis 2017](https://doi.org/10.1016/j.anihpc.2017.11.007), *Gagliardo-Nirenberg inequalities and non-inequalities: The full story*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*


### Hardy–Littlewood–Sobolev Critical 1D Periodic Fractional Sobolev Embedding

`PaperLib.Analysis.FractionalPrimitiveEquations.PeriodicSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalPrimitiveEquations/PeriodicSobolev.lean) · 5 public theorems · 6 definitions · 699 lines

Pure-proof under standard Lean axioms of the critical one-dimensional periodic fractional Sobolev embedding on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ (`UnitAddCircle`) with normalized Haar probability measure: for every $q \ge 2$ and every zero-mean profile $f \in L^2(\mathbb{T}) \cap \mathcal{D}(\Lambda_h^{1/2 - 1/q})$, one has $f \in L^q(\mathbb{T})$ with $$ \|f\|_{L^q(\mathbb{T})} \le C_q \|\Lambda_h^{1/2 - 1/q} f\|_{L^2(\mathbb{T})}. $$ The case $q = 2$ follows from Parseval's identity (`periodicFractionalSobolevEmbeddingAt_univ_two`). For $q > 2$, we set $s = 1/2 - 1/q \in (0, 1/2)$, express the symmetric Fourier partial sums $S_N f$ as periodic convolutions against the truncated periodic Riesz kernel $K_{s, N}$, prove the uniform bound $|K_{s, N}(t)| \le C_s |t|^{s - 1}$ on $[-1/2, 1/2] \setminus \{0\}$ via the mean value theorem and Abel summation by parts, dominate $|S_N f|$ by the Euclidean Riesz potential `TauCeti.rieszPotential`, invoke `TauCeti.exists_eLpNorm_rieszPotential_le`, and pass to the limit $N \to \infty$ using $L^2$-convergence of Fourier series and `eLpNorm_le_of_tendstoInMeasure`.

**Main declarations**

- `hardyLittlewood_periodicFractionalSobolevEmbeddingAt`: critical periodic fractional Sobolev embedding at any fixed exponent $q \ge 2$ on `Set.univ`.
- `hardyLittlewood_periodicFractionalSobolevEmbedding`: critical periodic fractional Sobolev embedding on any profile class $\mathcal{F}$.
- `hardyLittlewoodPeriodicSobolevStatement`: unconditional proof under standard Lean axioms of `HardyLittlewoodPeriodicSobolevStatement`.
- `exists_lpNorm_circleFracLaplacian_sobolev_bound`: nonzero-order critical periodic fractional Sobolev bound $\|\Lambda_h^s g\|_{L^q(\mathbb{T})} \le C \|\Lambda_h^{s + 1/2 - 1/q} g\|_{L^2}$ for $s > 0$ and $q \ge 2$ without a zero-mean hypothesis.
- `memLp_of_memCircleMultiplierDomain_sobolev`: $L^q(\mathbb{T})$ membership corollary for zero-mean profiles in $L^2(\mathbb{T}) \cap \mathcal{D}(\Lambda_h^{1/2 - 1/q})$.

**Literature-linked results**

- *theorem, close match* — Proves the critical one-dimensional periodic fractional Sobolev embedding from zero-mean H^(1/2 - 1/q) into Lq on the unit circle for all finite q >= 2 via summation-by-parts kernel bounds and domination by the Euclidean Riesz potential. (5 declarations; Mironescu & Brezis 2017; Di Nezza, Palatucci & Valdinoci 2011)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Mironescu & Brezis 2017](https://doi.org/10.1016/j.anihpc.2017.11.007), *Gagliardo-Nirenberg inequalities and non-inequalities: The full story*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*


