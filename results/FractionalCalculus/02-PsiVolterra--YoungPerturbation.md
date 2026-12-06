# Fractional Calculus — PsiVolterra – YoungPerturbation

Area `PaperLib.Analysis.FractionalCalculus` of DeepMind's PaperLib: 95 modules, 3,869 public theorems, 423 definitions. This file is part 2 of 2 (19 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PsiVolterra` | 88 | $\psi$-Riemann–Liouville and $\psi$-Caputo Fractional Calculus |
| `RiemannLiouvilleL2` | 80 | Mittag-Leffler $O(\xi^{-2})$ Kernel Bounds and $L^2(0, T; E)$ Riemann–Liouville Sobolev Theory |
| `ScaleCaputo` | 69 | Scale-Function Riemann–Liouville and Caputo Fractional Calculus |
| `SoninLuchko` | 77 | Sonin–Luchko General Fractional Calculus on Finite Intervals |
| `Substantial` | 58 | Fractional Substantial Calculus and Unilateral Laplace Transforms |
| `Tempered` | 54 | Banach-Space Tempered Fractional Calculus and Tempered Gronwall Inequalities |
| `Tempered/ImproperScaling` | 43 | Right-Sided Half-Line Riemann–Liouville Differintegrals and Affine Scaling Laws |
| `Tempered/TemperedCalculus` | 80 | Tempered Fractional Calculus Operators on Intervals and $\mathbb{R}$ |
| `UnitInterval` | 24 | Riemann–Liouville Fractional Integral Operators on $L^2(0, 1)$ |
| `UnitIntervalAsymptotics` | 1 | Power-Law Singular Value Asymptotics for Riemann–Liouville Integration on $L^2(0, 1)$ |
| `UnitIntervalBases` | 10 | Orthonormal Hilbert Bases on $L^2(0, 1)$ |
| `UnitIntervalUpper` | 1 | Power-Law Singular Value Upper Bounds for Riemann–Liouville Integration on $L^2(0, 1)$ |
| `VariableOrder` | 32 | Left-Sided Variable-Order Riemann–Liouville Fractional Calculus |
| `WeightedConformable` | 54 | Weighted Conformable Derivatives and Time-Reparametrization Equivalence |
| `WeightedGeneralized` | 112 | Weighted Generalized Nonsingular-Kernel Fractional Operators and Integration by Parts |
| `WeylDifferintegral` | 38 | Whole-Line Weyl–Riemann–Liouville Fractional Differintegrals and Semigroup Law |
| `WeylFourier` | 23 | Angular Fourier Multipliers and Convolution Intertwining for Weyl Differintegrals |
| `WeylRight` | 55 | Right-Sided Half-Line Weyl Fractional Integrals and Semigroup Law |
| `YoungPerturbation` | 61 | Zero-Quadratic-Variation Perturbations, Scalar Young Integrals, and Young Substitution |

### $\psi$-Riemann–Liouville and $\psi$-Caputo Fractional Calculus

`PaperLib.Analysis.FractionalCalculus.PsiVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/PsiVolterra.lean) · 88 public theorems · 6 definitions · 997 lines

Flags: 1 formalization caveat

Develops left-sided $\psi$-Riemann–Liouville fractional integrals and derivatives and $\psi$-Caputo fractional derivatives with respect to a strictly increasing $C^1$ scale $\psi$ on real normed and Banach spaces $E$, extending `PaperLib.Analysis.SpecialFunctions.RiemannLiouville` and `PaperLib.Analysis.IntegralEquation.Volterra.FractionalGronwall`.

**Main declarations**

- `FractionalCalculus.psiRiemannLiouvilleIntegral`, `FractionalCalculus.PsiRiemannLiouvilleIntegrable`, `FractionalCalculus.psiRiemannLiouvilleDeriv`, `FractionalCalculus.psiCaputoDeriv`, `FractionalCalculus.IsFractionalScale`, `FractionalCalculus.scaleInv`.
- `FractionalCalculus.psiRiemannLiouvilleIntegral_eq_riemannLiouvilleIntegral`, `FractionalCalculus.psiRiemannLiouvilleIntegrable_of_continuousOn`, `FractionalCalculus.norm_psiRiemannLiouvilleIntegral_le`, `FractionalCalculus.continuousOn_psiRiemannLiouvilleIntegral`, `FractionalCalculus.psiRiemannLiouvilleIntegral_sub_rpow`, `FractionalCalculus.psiRiemannLiouvilleIntegral_const`, `FractionalCalculus.psiCaputoDeriv_sub_rpow`, `FractionalCalculus.psiCaputoDeriv_max_zero_sub_rpow_smul`.
- `FractionalCalculus.psiRiemannLiouvilleIntegral_psiRiemannLiouvilleIntegral`, `FractionalCalculus.psiRiemannLiouvilleDeriv_psiRiemannLiouvilleIntegral`, `FractionalCalculus.psiCaputoDeriv_eq_psiRiemannLiouvilleDeriv_sub`, `FractionalCalculus.psiRiemannLiouvilleIntegral_psiCaputoDeriv`, `FractionalCalculus.eqOn_of_psiRiemannLiouvilleIntegral_eqOn_zero`, `FractionalCalculus.psiRiemannLiouvilleDeriv_sub_eqOn_iff_eq_add_psiIntegral`, `FractionalCalculus.psiRiemannLiouvilleDeriv_sub_eq_psiCaputoDeriv`, `FractionalCalculus.psiFractionalGronwall_le`.

**Literature-linked results**

- *theorem, close match* — Change-of-variables conjugacy to classical fractional operators, psi-Gronwall inequalities, and Picard-Bielecki existence and uniqueness for psi-Caputo Volterra equations. (87 declarations; Almeida 2016; Diethelm & Ford 2002)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Almeida 2016](https://doi.org/10.1016/j.cnsns.2016.09.006), *A Caputo fractional derivative of a function with respect to another function*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*


### Mittag-Leffler $O(\xi^{-2})$ Kernel Bounds and $L^2(0, T; E)$ Riemann–Liouville Sobolev Theory

`PaperLib.Analysis.FractionalCalculus.RiemannLiouvilleL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/RiemannLiouvilleL2.lean) · 80 public theorems · 3 definitions · 1,330 lines

Flags: 1 formalization caveat

Develops negative-axis $O(\xi^{-2})$ Mittag-Leffler decay, uniform $L^1$ kernel bounds, causal convolution with $L^1$/$L^2$ Young inequalities on $(0, T)$, and the $L^2(0, T; E)$ Riemann–Liouville fractional Sobolev space $H_\alpha(0, T; E)$ with inverse derivative $\partial_t^\alpha = (J^\alpha)^{-1}$.

**Main declarations**

- `Real.mittagLeffler_self_eq_sub_inv_Gamma`, `Real.exists_abs_mittagLeffler_self_neg_le_div_sq`, `Real.integrableOn_rpow_mul_mittagLeffler_Ioo`, `Real.integrableOn_rpow_mul_abs_mittagLeffler_Ioo`, `Real.exists_integral_rpow_mul_abs_mittagLeffler_le`, `Real.riemannLiouvilleIntegral_rpow_mul_mittagLeffler`, `Real.rpow_mul_mittagLeffler_self_decomp`, `Real.rpow_mul_mittagLeffler_self_two_decomp`.
- `MeasureTheory.causalConv`, `MeasureTheory.norm_causalConv_le_integral_abs_mul`, `MeasureTheory.continuousOn_causalConv_of_continuousOn`, `MeasureTheory.eLpNorm_causalConv_le`, `MeasureTheory.MemLp.causalConv`, `MeasureTheory.IntegrableOn.causalConv`, `MeasureTheory.integral_norm_causalConv_le`, `MeasureTheory.causalConv_assoc_ae`, `MeasureTheory.causalConv_clm_comp`, `MeasureTheory.causalConv_clm_comp_ae`.
- `MeasureTheory.IntegrableOn.riemannLiouvilleIntegral`, `MeasureTheory.integral_norm_riemannLiouvilleIntegral_le`, `MeasureTheory.MemLp.riemannLiouvilleIntegral`, `MeasureTheory.eLpNorm_riemannLiouvilleIntegral_le`, `MeasureTheory.riemannLiouvilleIntegral_comp_ae`, `MeasureTheory.riemannLiouvilleIntegral_eq_zero_ae_iff`, `MeasureTheory.riemannLiouvilleIntegral_inj_ae`.
- `MeasureTheory.MemRLSobolev`, `MeasureTheory.rlDeriv`, `MeasureTheory.rlDeriv_causalConv_ae`, `MeasureTheory.rlDeriv_causalConv_ae_of_memLp`, `MeasureTheory.rlDeriv_clm_comp_ae`, `MeasureTheory.norm_riemannLiouvilleIntegral_le_of_memLp_two`, `MeasureTheory.continuousOn_riemannLiouvilleIntegral_of_memLp_two`, `MeasureTheory.exists_continuousOn_eq_ae_of_memRLSobolev`, `MeasureTheory.memRLSobolev_one_add_iff`.
- `MeasureTheory.memRLSobolev_rpow_div_gamma_smul`, `MeasureTheory.rlDeriv_rpow_div_gamma_smul_ae`, `MeasureTheory.memRLSobolev_rpow_div_gamma`, `MeasureTheory.rlDeriv_rpow_div_gamma_ae`, `MeasureTheory.not_memRLSobolev_const_one`, `MeasureTheory.memRLSobolev_const_one_of_lt_half`.

**Literature-linked results**

- *theorem, close match* — Quadratic negative-axis Mittag-Leffler decay, Young causal convolution bounds on L1/L2, injectivity of Riemann-Liouville integration, and fractional Sobolev properties. (80 declarations; Andersen & Sawyer 1988; Diethelm & Ford 2002)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Andersen & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0930071-4), *Weighted Norm Inequalities for the Riemann-Liouville and Weyl Fractional Integral Operators*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*


### Scale-Function Riemann–Liouville and Caputo Fractional Calculus

`PaperLib.Analysis.FractionalCalculus.ScaleCaputo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/ScaleCaputo.lean) · 69 public theorems · 4 definitions · 1,153 lines

Develops left-sided Riemann–Liouville fractional integrals and Caputo fractional derivatives with respect to a strictly increasing scale function $g : \mathbb{R} \to \mathbb{R}$ on normed and Banach spaces over $\mathbb{R}$, together with the exact Mittag-Leffler eigenfunction calculus and left-half-plane $O(\|z\|^{-3})$ asymptotics of $E_{\alpha, \alpha}(z)$.

**Main declarations**

- `MeasureTheory.scaleRiemannLiouvilleIntegral`, `MeasureTheory.ScaleRiemannLiouvilleIntegrable`, `MeasureTheory.scaleCaputoDeriv`, `MeasureTheory.ScaleCaputoIntegrable`: scale-function Riemann–Liouville integral and Caputo derivative with integrability guards and locality API.
- `MeasureTheory.scaleRiemannLiouvilleIntegral_comp`, `MeasureTheory.scaleCaputoDeriv_comp`, `MeasureTheory.ContinuousOn.scaleRiemannLiouvilleIntegrable`, `MeasureTheory.scaleRiemannLiouvilleIntegral_sub_rpow`, `MeasureTheory.scaleCaputoDeriv_sub_rpow`: Jacobian scale-conjugation identities and power rules.
- `MeasureTheory.scaleRiemannLiouvilleIntegral_scaleRiemannLiouvilleIntegral`, `MeasureTheory.scaleRiemannLiouvilleIntegral_scaleCaputoDeriv`, `MeasureTheory.tendsto_scaleCaputoDeriv_nhdsLT_one`: fractional semigroup law, Volterra right-inverse, and $\gamma \to 1^-$ derivative recovery, with benchmark and sharpness witnesses `MeasureTheory.scaleCaputoDeriv_half_sq_sq`, `MeasureTheory.scaleCaputoDeriv_comp_neg_id_ne`, and `MeasureTheory.scaleRiemannLiouvilleIntegral_scaleCaputoDeriv_const_zero_ne`.
- `MeasureTheory.scaleCaputoDeriv_mittagLefflerOne_sub_rpow`, `MeasureTheory.scaleCaputoDeriv_mittagLefflerOne_rpow`, `MeasureTheory.integral_scaleCaputoKernel_abs_deriv_mittagLefflerOne_neg`, `Real.hasDerivAt_mittagLefflerOne_neg`, `Real.neg_mul_deriv_mittagLefflerOne_neg`, `Real.hasDerivAt_mittagLefflerOne_neg_mul_rpow_comp`: Mittag-Leffler eigenfunction theorem, negative-argument differentiation, and positive-kernel integral of $|(E_\alpha(-r g^\alpha))'|$.
- `Complex.exists_norm_mittagLeffler_self_add_inv_Gamma_le`, `Complex.isBigO_mittagLeffler_self_sub_neg_inv_Gamma`, `Real.exists_abs_mittagLeffler_self_neg_add_inv_Gamma_le`, `Real.exists_abs_mittagLeffler_self_neg_le_div_one_add_sq`, `Real.tendsto_sq_mul_mittagLeffler_self_neg_atTop`: left-half-plane $O(\|z\|^{-3})$ remainder bound and real negative-axis quadratic decay of $E_{\alpha, \alpha}$.

**Literature-linked results**

- *theorem, close match* — Semigroup composition, fundamental inversion, Mittag-Leffler eigenfunctions, and specialization to classical, Hadamard, and Erdélyi-Kober power scales. (69 declarations; Almeida 2016; Butzer, Kilbas & Trujillo 2002)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Almeida 2016](https://doi.org/10.1016/j.cnsns.2016.09.006), *A Caputo fractional derivative of a function with respect to another function*; [Butzer, Kilbas & Trujillo 2002](https://doi.org/10.1016/s0022-247x(02)00066-5), *Mellin transform analysis and integration by parts for Hadamard-type fractional integrals*


### Sonin–Luchko General Fractional Calculus on Finite Intervals

`PaperLib.Analysis.FractionalCalculus.SoninLuchko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/SoninLuchko.lean) · 77 public theorems · 16 definitions · 1,460 lines

Develops Luchko's general fractional calculus with Sonin kernel pairs on finite intervals $[a, b]$ for vector-valued functions in a real normed (or Banach) space $E$ (Sonin 1884; Luchko 2021; Al-Refai and Luchko 2023):

1. Luchko weighted spaces $C_{-1}(a, b]$, $C_{-1}[a, b)$, $C_{-1}(0, \infty)$, $C^1_{-1}(a, b]$, and $C^1_{-1}[a, b)$, together with bridges to `MeasureTheory.MemWeightedContinuousOn`, time-reversal equivalences, integrability, and the fundamental theorem of calculus on $C^1_{-1}$.
2. Laplace convolution $(M_1 * M_2)(t) = \int_0^t M_1(t - \tau) M_2(\tau)\,\mathrm{d}\tau$, commutativity, closure of $C_{-1}(0, L]$ under convolution, Sonin and Luchko kernel pairs (`IsSoninPairOn`, `IsLuchkoPairOn`, `IsLuchkoPair`), the canonical Riemann–Liouville power-law Sonin kernel pair `soninPowerKernel`, and scaled swap symmetry.
3. Left- and right-sided general fractional integrals (`leftGFI`, `rightGFI`), Riemann–Liouville general fractional derivatives (`leftGFDRL`, `rightGFDRL`), and Caputo general fractional derivatives (`leftGFDCaputo`, `rightGFDCaputo`), with exact time-reversal reductions between left- and right-sided operators.
4. Core theorems of finite-interval general fractional calculus (Al-Refai and Luchko 2023): semigroup law, Riemann–Liouville to Caputo relation, first fundamental theorems (RL and Caputo), and second fundamental theorems (RL and Caputo), all proved under standard Lean axioms.

**Main declarations**

- `MeasureTheory.MemLuchkoLeft`, `MeasureTheory.MemLuchkoRight`, `MeasureTheory.MemLuchkoPos`, `MeasureTheory.MemLuchkoC1Left`, `MeasureTheory.MemLuchkoC1Right`.
- `MeasureTheory.laplaceConv`, `MeasureTheory.IsSoninPairOn`, `MeasureTheory.IsLuchkoPairOn`, `MeasureTheory.IsLuchkoPair`, `MeasureTheory.soninPowerKernel`, `MeasureTheory.isLuchkoPair_soninPowerKernel`, `MeasureTheory.IsLuchkoPair.swap_scale`.
- `MeasureTheory.leftGFI`, `MeasureTheory.rightGFI`, `MeasureTheory.leftGFDRL`, `MeasureTheory.rightGFDRL`, `MeasureTheory.leftGFDCaputo`, `MeasureTheory.rightGFDCaputo`.
- `MeasureTheory.leftGFI_leftGFI`, `MeasureTheory.rightGFI_rightGFI`, `MeasureTheory.leftGFDRL_eq_leftGFDCaputo_add`, `MeasureTheory.rightGFDRL_eq_rightGFDCaputo_add`, `MeasureTheory.leftGFDRL_leftGFI`, `MeasureTheory.rightGFDRL_rightGFI`, `MeasureTheory.leftGFDCaputo_leftGFI`, `MeasureTheory.rightGFDCaputo_rightGFI`, `MeasureTheory.leftGFI_leftGFDCaputo`, `MeasureTheory.rightGFI_rightGFDCaputo`, `MeasureTheory.leftGFI_leftGFDRL`, `MeasureTheory.rightGFI_rightGFDRL`.

**Literature-linked results**

- *theorem, exact match* — Associative convolution algebra on Luchko spaces, first and second fundamental theorems of Luchko general fractional calculus, and power/Prabhakar Sonin pair witnesses. (77 declarations; Luchko 2021; Al-Refai & Fernandez 2023; Kochubei 2011)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Schilling, Song & Vondracek 2012](https://doi.org/10.1515/9783110269338), *Bernstein Functions*; [Luchko 2021](https://doi.org/10.3390/math9060594), *General Fractional Integrals and Derivatives with the Sonine Kernels*; [Al-Refai & Fernandez 2023](https://doi.org/10.1016/j.cam.2023.115159), *Generalising the fractional calculus with Sonine kernels via conjugations*; [Kochubei 2011](https://doi.org/10.1007/s00020-011-1918-8), *General Fractional Calculus, Evolution Equations, and Renewal Processes*


### Fractional Substantial Calculus and Unilateral Laplace Transforms

`PaperLib.Analysis.FractionalCalculus.Substantial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/Substantial.lean) · 58 public theorems · 4 definitions · 1,056 lines

Develops the Riemann–Liouville and Caputo fractional substantial calculus with an arbitrary complex tempering parameter $\lambda \in \mathbb{C}$, built on `PaperLib.Analysis.SpecialFunctions.RiemannLiouville` (anchor $a = 0$) and `PaleyWiener.oneSidedLaplace` (`PaperLib.Analysis.LaplaceTransform.PaleyWiener.Basic`).

**Main declarations**

- `MeasureTheory.riemannLiouvilleSubstantialIntegral`: tempered Riemann–Liouville integral, with kernel integral representation, linearity, semigroup laws, and exponential-power evaluations.
- `MeasureTheory.riemannLiouvilleSubstantialDeriv`, `MeasureTheory.riemannLiouvilleSubstantialDerivConj`: direct and conjugated substantial derivatives, equivalence, and `exists_not_riemannLiouvilleSubstantialDeriv_eq_conj`.
- `MeasureTheory.caputoSubstantialDeriv`: Caputo substantial derivative, Caputo–RL relations, counterexample `exists_not_caputoDeriv_eq_riemannLiouvilleDeriv_sub`, and inversion theorems.
- `MeasureTheory.oneSidedLaplace_rpow_sub_one`, `MeasureTheory.oneSidedLaplace_exp_neg_mul`, `MeasureTheory.oneSidedLaplace_causalConv`, `MeasureTheory.oneSidedLaplace_deriv_of_tendsto`, Laplace transforms of fractional substantial operators, and half-plane sharpness counterexample `MeasureTheory.exists_not_oneSidedLaplace_riemannLiouvilleSubstantialIntegral_of_re_nonpos`.

**Literature-linked results**

- *theorem, close match* — Exponential conjugacy to classical fractional operators, semigroup and inversion laws, and exact unilateral shifted-power Laplace transform symbols. (58 declarations; Chen & Deng 2015; Cartea & del-Castillo-Negrete 2007)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Chen & Deng 2015](https://doi.org/10.1137/14097207x), *High Order Algorithms for the Fractional Substantial Diffusion Equation with Truncated Lévy Flights*; [Cartea & del-Castillo-Negrete 2007](https://doi.org/10.1103/physreve.76.041105), *Fluid limit of the continuous-time random walk with general Lévy jump distribution functions*


### Banach-Space Tempered Fractional Calculus and Tempered Gronwall Inequalities

`PaperLib.Analysis.FractionalCalculus.Tempered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/Tempered.lean) · 54 public theorems · 6 definitions · 958 lines

Develops left-sided tempered Riemann–Liouville fractional integrals, first-order tempered differential operators, Caputo tempered fractional derivatives, and Caputo–Dzhrbashyan tempered fractional derivatives on normed and Banach spaces over $\mathbb{R}$ at an arbitrary real anchor $a \in \mathbb{R}$, together with real tempered fractional Gronwall inequalities and Mittag–Leffler bounds: exponential gauge conjugation to untempered Riemann–Liouville and Caputo operators, integrability closure and nontriviality witnesses, linearity, Bochner norm bounds, continuity on compact intervals, the tempered fractional semigroup law, Caputo–Dzhrbashyan $C^1$ agreement, the tempered Caputo–Volterra right-inverse, the exact continuous Volterra equivalence, almost-everywhere and everywhere-pointwise tempered fractional Gronwall resolvent bounds, nondecreasing-forcing Mittag–Leffler bounds for $\rho \ge 0$, and an explicit sharpness counterexample for $\rho < 0$.

**Main declarations**

- `MeasureTheory.temperedRLIntegral`, `MeasureTheory.TemperedRLIntegrable`, `MeasureTheory.temperedFirstDeriv`, `MeasureTheory.temperedCaputoDeriv`, `MeasureTheory.temperedCaputoDzhrbashyanDeriv`: left-sided tempered Riemann–Liouville fractional integral, integrability predicate, first-order tempered differential operator, and Caputo and Caputo–Dzhrbashyan tempered fractional derivatives.
- `MeasureTheory.temperedRLIntegrable_iff_riemannLiouvilleIntegrable`, `MeasureTheory.temperedRLIntegral_eq_exp_smul_riemannLiouvilleIntegral`, `MeasureTheory.temperedRLIntegral_exp_neg_smul`, `MeasureTheory.norm_temperedRLIntegral_le_of_norm_le`, `MeasureTheory.norm_temperedRLIntegral_le`, `MeasureTheory.continuousOn_temperedRLIntegral`, `MeasureTheory.temperedRLIntegral_temperedRLIntegral`: exponential gauge conjugation, norm estimates, continuity on $[a, b]$, and the tempered fractional semigroup identity.
- `MeasureTheory.temperedCaputoDeriv_eq_exp_smul_caputoDeriv`, `MeasureTheory.temperedCaputoDeriv_eq_temperedCaputoDzhrbashyanDeriv`, `MeasureTheory.temperedRLIntegral_temperedCaputoDeriv`, `MeasureTheory.temperedVolterra_iff_temperedCaputoDzhrbashyan`: Caputo gauge conjugation, Caputo–Dzhrbashyan agreement on $C^1([a, b]; E)$, right-inversion, and continuous Volterra equivalence.
- `MeasureTheory.temperedGronwallSeries`, `MeasureTheory.ae_tempered_fractional_gronwall_Ico`, `MeasureTheory.ae_tempered_fractional_gronwall_Ici`, `MeasureTheory.tempered_fractional_gronwall_Icc_of_intervalIntegrable`, `MeasureTheory.tempered_fractional_gronwall_mittagLeffler_Icc`, `MeasureTheory.tempered_fractional_gronwall_mittagLeffler_Ico`, `MeasureTheory.tempered_fractional_gronwall_mittagLeffler_Ici`, `MeasureTheory.exists_not_tempered_fractional_gronwall_mittagLeffler_of_neg_rho`: tempered fractional Gronwall resolvent kernel, almost-everywhere and pointwise Gronwall bounds, Mittag–Leffler bounds for $\rho \ge 0$, and negative-tempering sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Exponential-modulation conjugacy, semigroup and inversion identities, and tempered Mittag-Leffler Gronwall inequalities. (54 declarations; Cartea & del-Castillo-Negrete 2007; Chen & Deng 2015)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cartea & del-Castillo-Negrete 2007](https://doi.org/10.1103/physreve.76.041105), *Fluid limit of the continuous-time random walk with general Lévy jump distribution functions*; [Chen & Deng 2015](https://doi.org/10.1137/14097207x), *High Order Algorithms for the Fractional Substantial Diffusion Equation with Truncated Lévy Flights*


### Right-Sided Half-Line Riemann–Liouville Differintegrals and Affine Scaling Laws

`PaperLib.Analysis.FractionalCalculus.Tempered.ImproperScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/Tempered/ImproperScaling.lean) · 43 public theorems · 3 definitions · 655 lines

Develops two foundational tools for tempered fractional calculus on intervals and $\mathbb{R}$:

1. **Right-sided improper Riemann–Liouville differintegrals on $(x, +\infty)$**: `MeasureTheory.riemannLiouvilleIntegralRightInf` ($I_-^\alpha f(x)$), its integrability predicate `MeasureTheory.RiemannLiouvilleIntegrableRightInf`, the arbitrary-order right-sided derivative `MeasureTheory.riemannLiouvilleDerivRightInfOrder` ($D_-^{n, \nu} f(x)$), algebraic APIs, reflection duality with `MeasureTheory.weylComplexIntegral` and `MeasureTheory.weylComplexDifferintegral`, exponential eigenfunctions, and constant-function non-integrability witnesses.
2. **Affine scaling laws (`t ↦ f (lam * t)`, `0 < lam`)** for iterated derivatives and for all left- and right-sided finite-interval and infinite-interval Riemann–Liouville and Caputo fractional operators.

**Main declarations**

- `MeasureTheory.riemannLiouvilleIntegralRightInf`, `MeasureTheory.RiemannLiouvilleIntegrableRightInf`, `MeasureTheory.riemannLiouvilleDerivRightInfOrder`: right-sided $(x, +\infty)$ Riemann–Liouville fractional integral, integrability predicate, and arbitrary-order fractional derivative.
- `MeasureTheory.riemannLiouvilleIntegralRightInf_eq_integral_Ioi_zero`, `MeasureTheory.riemannLiouvilleIntegralRightInf_comp_neg`, `MeasureTheory.riemannLiouvilleDerivRightInfOrder_comp_neg`: shift representation and reflection duality with whole-line left-sided Weyl operators.
- `MeasureTheory.riemannLiouvilleIntegralRightInf_exp_neg_mul`, `MeasureTheory.riemannLiouvilleDerivRightInfOrder_exp_neg_mul`, `MeasureTheory.not_riemannLiouvilleIntegrableRightInf_const`: exponential eigenfunctions and non-integrability witness for nonzero constants.
- `MeasureTheory.iteratedDeriv_comp_mul_left`, `MeasureTheory.riemannLiouvilleIntegral_comp_mul`, `MeasureTheory.riemannLiouvilleIntegralRight_comp_mul`, `MeasureTheory.riemannLiouvilleIntegralRightInf_comp_mul`, `MeasureTheory.riemannLiouvilleDerivOrder_comp_mul`, `MeasureTheory.riemannLiouvilleDerivRightOrder_comp_mul`, `MeasureTheory.caputoDerivOrder_comp_mul`, `MeasureTheory.caputoDerivRightOrder_comp_mul`, `MeasureTheory.riemannLiouvilleDerivRightInfOrder_comp_mul`: affine scaling laws (`0 < lam`).

**Literature-linked results**

- *theorem, close match* — Affine translation and dilation scaling laws, Lp bounds, semigroup composition, and reflection duality for improper half-line fractional operators. (43 declarations; Andersen & Sawyer 1988; Miller 1975)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Andersen & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0930071-4), *Weighted Norm Inequalities for the Riemann-Liouville and Weyl Fractional Integral Operators*; [Miller 1975](https://doi.org/10.1007/bfb0067098), *The Weyl fractional calculus*


### Tempered Fractional Calculus Operators on Intervals and $\mathbb{R}$

`PaperLib.Analysis.FractionalCalculus.Tempered.TemperedCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/Tempered/TemperedCalculus.lean) · 80 public theorems · 11 definitions · 1,450 lines

Develops the Sabzikar–Meerschaert–Chen (2015) / Li–Deng–Xu (2019) tempered fractional calculus theory on finite intervals and $\mathbb{R}$, supporting general real/Banach-space functions and real tempering parameter $\lambda \ge 0$ (and $\lambda > 0$ where required for half-line convergence or Fourier tempering):

1. **Left- and right-sided tempered Riemann–Liouville and Caputo operators** on intervals $[a, b]$ and half-lines $(x, +\infty)$:
- `MeasureTheory.temperedIntegralLeft` ($\mathbb{I}_{a+}^{\alpha, \lambda}$),
- `MeasureTheory.temperedIntegralRight` ($\mathbb{I}_{b-}^{\alpha, \lambda}$),
- `MeasureTheory.temperedIntegralRightInf` ($\mathbb{I}_{-}^{\alpha, \lambda}$),
- `MeasureTheory.temperedDerivLeft` ($\mathbb{D}_{a+}^{n, \nu, \lambda}$),
- `MeasureTheory.temperedDerivRight` ($\mathbb{D}_{b-}^{n, \nu, \lambda}$),
- `MeasureTheory.temperedDerivRightInf` ($\mathbb{D}_{-}^{n, \nu, \lambda}$),
- `MeasureTheory.temperedCaputoDerivLeft` (${}^C \mathbb{D}_{a+}^{n, \gamma, \lambda}$),
- `MeasureTheory.temperedCaputoDerivRight` (${}^C \mathbb{D}_{b-}^{n, \gamma, \lambda}$). Includes kernel integral formulas, exponential-conjugation laws, linearity, locality, reflection symmetry ($s \mapsto a + b - s$), $\lambda = 0$ reduction, and affine scaling (`0 < c`).
2. **Tempered Leibniz conjugation formulas and Riemann–Liouville / Caputo Taylor defect identities** on $[a, b]$ and $\mathbb{R}$, together with left/right boundary vanishing reduction and `lambda > 0` / $n \ge 1$ witnesses.
3. **Semigroup laws and tempered left/right fractional inversion** on intervals $[a, b]$ and $(x, +\infty)$.
4. **Whole-line tempered fractional operators and Fourier symbols** (`weylTemperedIntegral`, `temperedPowerKernel`, `weylTemperedDeriv`) with tempered Fourier multiplier symbols $(\lambda + 2\pi i \xi)^{-\alpha}$ and $L^1(\mathbb{R})$ / $H^s(\mathbb{R})$ Sobolev norm equivalence (connecting to `PaperLib.RealFracSobolev`), plus non-vacuity and sharpness witnesses.

**Main declarations**

- `MeasureTheory.temperedIntegralLeft`, `MeasureTheory.temperedIntegralRight`, `MeasureTheory.temperedIntegralRightInf`, `MeasureTheory.temperedDerivLeft`, `MeasureTheory.temperedDerivRight`, `MeasureTheory.temperedDerivRightInf`, `MeasureTheory.temperedCaputoDerivLeft`, `MeasureTheory.temperedCaputoDerivRight`.
- `MeasureTheory.temperedDerivLeft_eq_exp_neg_mul_riemannLiouville`, `MeasureTheory.temperedDerivRight_eq_exp_mul_riemannLiouville`, `MeasureTheory.temperedDerivRightInf_eq_exp_mul_riemannLiouville`: exponential-conjugation theorems reducing tempered operators to untempered Riemann–Liouville operators.
- `MeasureTheory.temperedDerivLeft_eq_temperedCaputoDerivLeft_add_sum`, `MeasureTheory.temperedDerivRight_eq_temperedCaputoDerivRight_add_sum`: tempered Taylor boundary-defect identities.
- `MeasureTheory.temperedIntegralLeft_comp`, `MeasureTheory.temperedIntegralRight_comp`, `MeasureTheory.temperedDerivLeft_temperedIntegralLeft`, `MeasureTheory.exists_temperedIntegralLeft_temperedDerivLeft_two`: tempered semigroups and inversion.
- `MeasureTheory.weylTemperedIntegral`, `MeasureTheory.weylTemperedDeriv`, `MeasureTheory.fourier_weylTemperedIntegral`, `MeasureTheory.memSobolev_iff_memLp_tempered_weight_smul_fourier`: whole-line tempered fractional operators, Fourier symbols, and Sobolev norm equivalence.

**Literature-linked results**

- *theorem, close match* — Semigroup laws, integration-by-parts adjointness, Fourier multiplier symbols on R, and fundamental inversion theorems for tempered fractional operators. (80 declarations; Cartea & del-Castillo-Negrete 2007; Chen & Deng 2015)

**Sources**: [Meerschaert & Sikorskii 2011](https://doi.org/10.1515/9783110258165), *Stochastic Models for Fractional Calculus*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Cartea & del-Castillo-Negrete 2007](https://doi.org/10.1103/physreve.76.041105), *Fluid limit of the continuous-time random walk with general Lévy jump distribution functions*; [Chen & Deng 2015](https://doi.org/10.1137/14097207x), *High Order Algorithms for the Fractional Substantial Diffusion Equation with Truncated Lévy Flights*


### Riemann–Liouville Fractional Integral Operators on $L^2(0, 1)$

`PaperLib.Analysis.FractionalCalculus.UnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/UnitInterval.lean) · 24 public theorems · 6 definitions · 819 lines

Flags: 1 formalization caveat

Re-exports the Hilbert space $L^2(0, 1)$ (`MeasureTheory.L2UnitInterval`) and its three orthonormal Hilbert bases (`shiftedLegendreHilbertBasis`, `halfCosHilbertBasis`, `halfSinHilbertBasis`) from `PaperLib.Analysis.FractionalCalculus.UnitIntervalBases`, and develops the left-sided Riemann–Liouville fractional integral operators $J^\kappa$ ($\kappa > 0$) on $L^2(0, 1)$:

- **Kernel & boundedness**: `MeasureTheory.rlKernel` and `MeasureTheory.rlOp`, with operator norm bound $\|J^\kappa\| \le 1 / \Gamma(\kappa + 1)$ (`MeasureTheory.norm_rlOp_le`) via Schur's test and agreement with the pointwise `riemannLiouvilleIntegral` (`MeasureTheory.coeFn_rlOp_eq_riemannLiouvilleIntegral`).
- **Fractional semigroup & compactness**: $J^\alpha \circ J^\beta = J^{\alpha + \beta}$ (`MeasureTheory.rlOp_comp_rlOp`) and compactness of $J^\kappa$ for every $\kappa > 0$ (`MeasureTheory.isCompactOperator_rlOp`) via bounded truncated kernels.
- **Simple and twofold integration**: `MeasureTheory.simpleIntOp` ($J^1$) and `MeasureTheory.twofoldIntOp` ($J^2 = (J^1)^2$), together with the exact Schmidt action $J^1(\mathrm{halfCosHilbertBasis}\ n) = \frac{2}{(2n + 1)\pi}\,\mathrm{halfSinHilbertBasis}\ n$ (`MeasureTheory.simpleIntOp_halfCosHilbertBasis`), exact singular values $a_n(J^1) = \frac{2}{(2n + 1)\pi}$ (`MeasureTheory.singularValue_simpleIntOp`), and injectivity of $J^\kappa$ for all $\kappa > 0$ (`MeasureTheory.rlOp_injective`).

**Main declarations**

- `MeasureTheory.rlKernel`, `MeasureTheory.rlKernel_def`, `MeasureTheory.rlKernel_of_lt`, `MeasureTheory.rlKernel_of_le`.
- `MeasureTheory.rlOp`, `MeasureTheory.coeFn_rlOp`, `MeasureTheory.coeFn_rlOp_eq_riemannLiouvilleIntegral`, `MeasureTheory.norm_rlOp_le`, `MeasureTheory.rlOp_comp_rlOp`, `MeasureTheory.isCompactOperator_rlOp`.
- `MeasureTheory.simpleIntOp`, `MeasureTheory.simpleIntOp_def`, `MeasureTheory.twofoldIntOp`, `MeasureTheory.twofoldIntOp_def`, `MeasureTheory.twofoldIntOp_eq_sq`, `MeasureTheory.coeFn_simpleIntOp`, `MeasureTheory.coeFn_twofoldIntOp`.
- `MeasureTheory.simpleIntOp_halfCosHilbertBasis`, `MeasureTheory.adjoint_simpleIntOp_halfSinHilbertBasis`, `MeasureTheory.singularValue_simpleIntOp`, `MeasureTheory.simpleIntOp_injective`, `MeasureTheory.rlOp_injective`.

**Literature-linked results**

- *theorem, close match* — Hilbert-Schmidt/compactness properties, adjoint identification with right-sided integration, semigroup law, and trigonometric/Legendre basis matrix elements on L2(0, 1). (24 declarations; Edmunds, Evans & Harris 1988; Reade 1985)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Edmunds, Evans & Harris 1988](https://doi.org/10.1112/jlms/s2-37.3.471), *Approximation Numbers of Certain Volterra Integral Operators*; [Reade 1985](https://doi.org/10.1112/blms/17.3.263), *On The Spectrum of the Cesaro Operator*


### Power-Law Singular Value Asymptotics for Riemann–Liouville Integration on $L^2(0, 1)$

`PaperLib.Analysis.FractionalCalculus.UnitIntervalAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/UnitIntervalAsymptotics.lean) · 1 public theorems · 7 definitions · 756 lines

Establishes two-sided power-law asymptotics for the approximation numbers (singular values) of the left-sided Riemann–Liouville fractional integral operator `MeasureTheory.rlOp` ($J^\kappa$, $\kappa > 0$) on `MeasureTheory.L2UnitInterval`: $$c_1 (n + 1)^{-\kappa} \le a_n(J^\kappa) \le c_2 (n + 1)^{-\kappa} \qquad (n \in \mathbb{N})$$ for explicit positive constants $0 < c_1 \le c_2$ depending only on $\kappa$, combining `MeasureTheory.singularValue_rlOp_upper` with the matched lower bound via compactly supported polynomial spline wavelets.

**Main declarations**

- `MeasureTheory.singularValue_rlOp_asymp`: for every $\kappa > 0$, there exist $0 < c_1 \le c_2$ such that $c_1 (n + 1)^{-\kappa} \le a_n(J^\kappa) \le c_2 (n + 1)^{-\kappa}$ for all $n \in \mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Two-sided power-law decay asymptotics for the approximation numbers (singular values) of Riemann-Liouville fractional integration on L2(0, 1). (1 declaration; Edmunds, Evans & Harris 1988; Reade 1985)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Edmunds, Evans & Harris 1988](https://doi.org/10.1112/jlms/s2-37.3.471), *Approximation Numbers of Certain Volterra Integral Operators*; [Reade 1985](https://doi.org/10.1112/blms/17.3.263), *On The Spectrum of the Cesaro Operator*


### Orthonormal Hilbert Bases on $L^2(0, 1)$

`PaperLib.Analysis.FractionalCalculus.UnitIntervalBases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/UnitIntervalBases.lean) · 10 public theorems · 8 definitions · 598 lines

Defines the Lebesgue measure `MeasureTheory.unitIntervalIooMeasure` on $(0, 1)$, the real Hilbert space `MeasureTheory.L2UnitInterval`, and three explicit orthonormal Hilbert bases on $(0, 1)$:

1. Normalized shifted Legendre polynomials (`MeasureTheory.shiftedLegendreHilbertBasis`), agreeing almost everywhere with `Polynomial.probLegendreFun 0 1 n`.
2. Half-integer cosine basis (`MeasureTheory.halfCosFun`, `MeasureTheory.halfCosHilbertBasis`), formed by $t \mapsto \sqrt{2}\cos((n + 1/2)\pi t)$.
3. Half-integer sine basis (`MeasureTheory.halfSinFun`, `MeasureTheory.halfSinHilbertBasis`), formed by $t \mapsto \sqrt{2}\sin((n + 1/2)\pi t)$.

**Main declarations**

- `MeasureTheory.unitIntervalIooMeasure`, `MeasureTheory.L2UnitInterval`.
- `MeasureTheory.shiftedLegendreHilbertBasis`, `MeasureTheory.coeFn_shiftedLegendreHilbertBasis`.
- `MeasureTheory.halfCosFun`, `MeasureTheory.halfCosFun_def`, `MeasureTheory.halfSinFun`, `MeasureTheory.halfSinFun_def`, `MeasureTheory.halfCosHilbertBasis`, `MeasureTheory.coeFn_halfCosHilbertBasis`, `MeasureTheory.halfSinHilbertBasis`, `MeasureTheory.coeFn_halfSinHilbertBasis`.

**Literature-linked results**

- *theorem, close match* — Orthonormality, completeness, and explicit HilbertBasis constructions for shifted Legendre and half-integer cosine/sine families on L2(0, 1). (10 declarations; Edmunds, Evans & Harris 1988; Reade 1985)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Edmunds, Evans & Harris 1988](https://doi.org/10.1112/jlms/s2-37.3.471), *Approximation Numbers of Certain Volterra Integral Operators*; [Reade 1985](https://doi.org/10.1112/blms/17.3.263), *On The Spectrum of the Cesaro Operator*


### Power-Law Singular Value Upper Bounds for Riemann–Liouville Integration on $L^2(0, 1)$

`PaperLib.Analysis.FractionalCalculus.UnitIntervalUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/UnitIntervalUpper.lean) · 1 public theorems · 7 definitions · 1,133 lines

Establishes the upper power-law singular value decay bound $$a_n(J^\kappa) \le C (n + 1)^{-\kappa} \qquad (n \in \mathbb{N})$$ for the left-sided Riemann–Liouville fractional integral operator `MeasureTheory.rlOp` ($J^\kappa$, $\kappa > 0$) on `MeasureTheory.L2UnitInterval`.

**Main declarations**

- `MeasureTheory.singularValue_rlOp_upper`: for every $\kappa > 0$, there exists $C > 0$ such that $((rlOp\ \kappa\ h\kappa).\mathrm{singularValue}\ n : \mathbb{R}) \le C (n + 1)^{-\kappa}$ for all $n \in \mathbb{N}$.

**Literature-linked results**

- *theorem, close match* — Explicit power-law upper bound for the approximation numbers of the Riemann-Liouville fractional integration operator on L2(0, 1). (1 declaration; Edmunds, Evans & Harris 1988; Reade 1985)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Edmunds, Evans & Harris 1988](https://doi.org/10.1112/jlms/s2-37.3.471), *Approximation Numbers of Certain Volterra Integral Operators*; [Reade 1985](https://doi.org/10.1112/blms/17.3.263), *On The Spectrum of the Cesaro Operator*


### Left-Sided Variable-Order Riemann–Liouville Fractional Calculus

`PaperLib.Analysis.FractionalCalculus.VariableOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/VariableOrder.lean) · 32 public theorems · 5 definitions · 413 lines

Develops the left-sided Riemann–Liouville variable-order fractional integral ${}_a^{RL} I_t^{\alpha(\cdot, \cdot)} f(t)$ and fractional derivative ${}_a^{RL} D_t^{\alpha(\cdot, \cdot)} f(t)$ of Almeida, Tavares, and Torres (*The variable-order fractional calculus of variations*, Springer Briefs in Applied Sciences and Technology, Springer, Cham, 2019) for functions `f : ℝ → E` valued in a real normed vector space `E`, together with integrability closure, linearity, monotonicity, continuity-based integrability and strict positivity criteria, constant-order reductions to `MeasureTheory.riemannLiouvilleIntegral` and `MeasureTheory.riemannLiouvilleDeriv`, and non-vacuity / non-tautology witnesses with genuinely non-constant variable order.

**Main declarations**

- `MeasureTheory.variableOrderRLIntegral`, `MeasureTheory.VariableOrderRLIntegrable`, `MeasureTheory.variableOrderRLDeriv`: Bochner left-sided variable-order Riemann–Liouville fractional integral, integrability predicate, and fractional derivative anchored at `a`.
- `MeasureTheory.variableOrderRLIntegrableSubmodule`, `MeasureTheory.variableOrderRLLinearMap`: $\mathbb{R}$-submodule of integrable functions and bundled $\mathbb{R}$-linear evaluation map.
- `MeasureTheory.ContinuousOn.variableOrderRLIntegrable`, `MeasureTheory.variableOrderRLIntegral_pos_of_pos`: integrability and strict positivity for continuous positive variable orders $\alpha(t, \cdot)$ and continuous integrands on $[a, t]$.
- `MeasureTheory.variableOrderRLIntegrable_const_order_iff`, `MeasureTheory.variableOrderRLIntegral_const_order`, `MeasureTheory.variableOrderRLIntegral_one`, `MeasureTheory.variableOrderRLDeriv_const_order`: exact reductions at constant order to `MeasureTheory.riemannLiouvilleIntegral` and `MeasureTheory.riemannLiouvilleDeriv`.
- `MeasureTheory.exists_variableOrderRLIntegrable_nonconst`, `MeasureTheory.exists_not_variableOrderRLIntegrable`: non-vacuity with genuinely non-constant variable order and negative integrability witness.

**Literature-linked results**

- *theorem, close match* — Linearity, constant-order reduction to classical Riemann-Liouville operators, uniform L1/L-infinity bounds, and power-function evaluations. (32 declarations; Samko & Ross 1993; Almeida 2016)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Samko & Ross 1993](https://doi.org/10.1080/10652469308819027), *Integration and differentiation to a variable fractional order*; [Almeida 2016](https://doi.org/10.1016/j.cnsns.2016.09.006), *A Caputo fractional derivative of a function with respect to another function*


### Weighted Conformable Derivatives and Time-Reparametrization Equivalence

`PaperLib.Analysis.FractionalCalculus.WeightedConformable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/WeightedConformable.lean) · 54 public theorems · 6 definitions · 766 lines

Develops the general weighted conformable derivative with weight function $\psi \colon \mathbb{R} \to \mathbb{R}$ for curves $f \colon \mathbb{R} \to E$ valued in a real normed vector space $E$ on top of `FractionalCalculus.KernelDerivative` and the Khalil conformable operator `conformableDeriv`. Includes the right-hand limit definition at $t = 0$, the piecewise extension to $[0, \infty)$, iterated weighted conformable derivatives, fundamental equivalence with classical differentiation via the time reparametrization $\varphi'(t) = \psi(t)^{-1}$, algebraic and calculus rules, the Khalil specialization $\psi(t) = t^{1-\alpha}$, and boundary sharpness at $t = 0$ for $f(t) = \sqrt{t}$ at order $\alpha = 1/2$.

**Main declarations**

- `FractionalCalculus.HasWeightedConformableDerivAt`, `FractionalCalculus.weightedConformableDeriv`: weighted conformable differentiability and derivative operator built from `FractionalCalculus.HasKernelLocalDerivAt` and `FractionalCalculus.kernelLocalDeriv`, together with bridges to `HasDerivAt (fun ε ↦ f (t + ε * ψ t)) f' 0` and `_root_.conformableDeriv`.
- `FractionalCalculus.HasWeightedConformableDerivAtZero`, `FractionalCalculus.weightedConformableDerivAtZero`, `FractionalCalculus.weightedConformableDerivOnIci`: right-hand limit definition at $t = 0$ requiring existence on an open interval $(0, a)$ and convergence as $t \to 0^+$, and the piecewise operator on $[0, \infty)$.
- `FractionalCalculus.iteratedWeightedConformableDeriv`, `FractionalCalculus.iteratedWeightedConformableDeriv_khalil_eq`: $n$-fold iterated weighted conformable derivative and exact agreement with `_root_.iteratedConformableDeriv`.
- `FractionalCalculus.hasWeightedConformableDerivAt_iff_hasDerivAt`, `FractionalCalculus.weightedConformableDeriv_eq_smul_deriv`: equivalence with classical differentiation when $\psi(t) \neq 0$ and unconditional identity $D_\psi f(t) = \psi(t) \cdot f'(t)$.
- `FractionalCalculus.hasWeightedConformableDerivAt_iff_hasDerivAt_comp_inv`, `FractionalCalculus.weightedConformableDeriv_eq_deriv_comp_inv`, `FractionalCalculus.iteratedWeightedConformableDeriv_eq_iteratedDeriv_comp_inv`: first-order and iterated time-reparametrization equivalence $D_\psi^n f(t) = (f \circ \varphi^{-1})^{(n)}(\varphi(t))$.
- `FractionalCalculus.weightedConformableDeriv_const`, `FractionalCalculus.weightedConformableDeriv_add`, `FractionalCalculus.weightedConformableDeriv_sub`, `FractionalCalculus.weightedConformableDeriv_smul`, `FractionalCalculus.weightedConformableDeriv_smul_fun`, `FractionalCalculus.weightedConformableDeriv_mul`, `FractionalCalculus.weightedConformableDeriv_comp`: linearity, Leibniz rules, and chain rule.
- `FractionalCalculus.khalil_reparam_hasDerivAt`, `FractionalCalculus.khalil_reparam_inv_hasDerivAt`, `FractionalCalculus.khalil_conformableDeriv_eq_deriv_comp_inv`, `FractionalCalculus.iteratedConformableDeriv_khalil_eq_iteratedDeriv_comp_inv`: specialization of `conformableDeriv` and `iteratedConformableDeriv` to $\varphi(t) = t^\alpha / \alpha$.
- `FractionalCalculus.weightedConformableDerivAtZero_khalil_sqrt`, `FractionalCalculus.not_weightedConformableDerivAtZero_eq_zero_mul_deriv_sqrt`: boundary sharpness witness showing $T_{1/2}(\sqrt{\cdot})(0^+) = 1/2$ whereas $0^{1/2} (\sqrt{\cdot})'(0) = 0$.

**Literature-linked results**

- *theorem, close match* — Algebraic and chain rules, antiderivative time-reparametrization equivalence with ordinary derivatives, and specializations to Khalil conformable calculus. (54 declarations; Khalil, Al Horani, Yousef & Sababheh 2014; Abdeljawad 2014; Almeida 2016)

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Podlubny 1999](https://doi.org/10.1016/s0076-5392(99)x8001-5), *Fractional Differential Equations - An Introduction to Fractional Derivatives, Fractional Differential Equations, to Methods of Their Solution and Some of Their Applications*; [Khalil, Al Horani, Yousef & Sababheh 2014](https://doi.org/10.1016/j.cam.2014.01.002), *A new definition of fractional derivative*; [Abdeljawad 2014](https://doi.org/10.1016/j.cam.2014.10.016), *On conformable fractional calculus*; [Almeida 2016](https://doi.org/10.1016/j.cnsns.2016.09.006), *A Caputo fractional derivative of a function with respect to another function*


### Weighted Generalized Nonsingular-Kernel Fractional Operators and Integration by Parts

`PaperLib.Analysis.FractionalCalculus.WeightedGeneralized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/WeightedGeneralized.lean) · 112 public theorems · 10 definitions · 1,481 lines

Weighted generalized nonsingular-kernel fractional integrals and derivatives (Caputo–Fabrizio, Atangana–Baleanu, and weighted Atangana–Baleanu), real interval Sobolev space $H^1(a, b)$, Volterra second-kind representations, two-sided inversion on $C([a, b])$, boundary-free weighted integration by parts, and explicit benchmark and sharpness witnesses.

**Main declarations**

- `MeasureTheory.genFracPhi`, `MeasureTheory.genFracPsi`, `MeasureTheory.genFracMu`, `MeasureTheory.MemIntervalH1`, `MeasureTheory.memIntervalH1_iff_w1p`, `MeasureTheory.memIntervalH1_iff_isInH1Interval_ofReal`, `MeasureTheory.memIntervalH1_iff_absolutelyContinuousOnInterval`, `MeasureTheory.eqOn_zero_Icc_of_integral_mul_contDiff_compactSupport`, `MeasureTheory.leftWeightedRLIntegral`, `MeasureTheory.rightWeightedRLIntegral`, `MeasureTheory.leftWeightedGenFracIntegral`, `MeasureTheory.rightWeightedGenFracIntegral`, `MeasureTheory.leftWeightedGenFracDeriv`, `MeasureTheory.rightWeightedGenFracDeriv`, `MeasureTheory.leftWeightedGenFracDeriv_eq_volterra`, `MeasureTheory.rightWeightedGenFracDeriv_eq_volterra`, `MeasureTheory.leftWeightedGenFracIntegral_leftWeightedGenFracDeriv`, `MeasureTheory.leftWeightedGenFracDeriv_leftWeightedGenFracIntegral`, `MeasureTheory.rightWeightedGenFracIntegral_rightWeightedGenFracDeriv`, `MeasureTheory.rightWeightedGenFracDeriv_rightWeightedGenFracIntegral`, `MeasureTheory.integral_mul_leftWeightedGenFracDeriv`, `MeasureTheory.integral_mul_rightWeightedGenFracDeriv`.

**Literature-linked results**

- *theorem, close match* — Weighted conjugation bridges, Volterra second-kind equivalences, two-sided inversion identities, and weighted fractional integration-by-parts formulas. (112 declarations; Atangana & Băleanu 2016; Al-Refai & Fernandez 2023; Luchko 2021)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Gorenflo, Kilbas, Mainardi & Rogosin 2014](https://doi.org/10.1007/978-3-662-43930-2), *Mittag-Leffler Functions, Related Topics and Applications*; [Atangana & Băleanu 2016](https://doi.org/10.2298/tsci160111018a), *New fractional derivatives with nonlocal and non-singular kernel: Theory and application to heat transfer model*; [Al-Refai & Fernandez 2023](https://doi.org/10.1016/j.cam.2023.115159), *Generalising the fractional calculus with Sonine kernels via conjugations*; [Luchko 2021](https://doi.org/10.3390/math9060594), *General Fractional Integrals and Derivatives with the Sonine Kernels*


### Whole-Line Weyl–Riemann–Liouville Fractional Differintegrals and Semigroup Law

`PaperLib.Analysis.FractionalCalculus.WeylDifferintegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/WeylDifferintegral.lean) · 38 public theorems · 5 definitions · 1,025 lines

Develops the whole-line ($c = -\infty$) Weyl–Riemann–Liouville fractional integral, differintegral, and Caputo derivative on $\mathbb{R}$, together with their basic algebraic and translation symmetries, exponential eigenfunctions, Schwartz-space regularity and Caputo coincidence, and whole-line semigroup composition law across complex orders $\nu \in \mathbb{C}$.

**Main declarations**

- `MeasureTheory.weylComplexIntegral`, `MeasureTheory.weylComplexDifferintegral`, `MeasureTheory.weylComplexCaputoDeriv`, `MeasureTheory.weylComplexCaputoDifferintegral`, `MeasureTheory.WeylComplexIntegrableAt`: whole-line complex-order Weyl operators and integrability predicate.
- `MeasureTheory.weylComplexIntegral_eq_integral_Iio`, `MeasureTheory.weylComplexIntegral_comp_sub`, `MeasureTheory.weylComplexDifferintegral_comp_sub`, `MeasureTheory.weylComplexDifferintegral_cexp_mul`, `MeasureTheory.not_weylComplexIntegrableAt_const_one`: structural identities and witnesses.
- `SchwartzMap.weylComplexIntegrableAt`, `MeasureTheory.contDiff_weylComplexIntegral_schwartz`, `MeasureTheory.weylComplexDifferintegral_eq_caputo_schwartz`, `MeasureTheory.weylComplexDifferintegral_eq_caputoDifferintegral_schwartz`: Schwartz regularity and Riemann–Liouville/Caputo coincidence.
- `MeasureTheory.weylComplexIntegral_semigroup`, `MeasureTheory.weylComplexDifferintegral_comp_of_re_lt_zero`, `MeasureTheory.weylComplexDifferintegral_comp_schwartz`: whole-line semigroup composition.

**Literature-linked results**

- *theorem, close match* — Translation and dilation covariance, causal exponential eigenfunctions, Schwartz-space smoothness, and complex-order Weyl semigroup laws. (38 declarations; Andersen & Sawyer 1988; Miller 1975; Love 1971)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Andersen & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0930071-4), *Weighted Norm Inequalities for the Riemann-Liouville and Weyl Fractional Integral Operators*; [Miller 1975](https://doi.org/10.1007/bfb0067098), *The Weyl fractional calculus*; [Love 1971](https://doi.org/10.1112/jlms/s2-3.2.241), *Fractional Derivatives of Imaginary Order*


### Angular Fourier Multipliers and Convolution Intertwining for Weyl Differintegrals

`PaperLib.Analysis.FractionalCalculus.WeylFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/WeylFourier.lean) · 23 public theorems · 4 definitions · 1,318 lines

Develops the standard ($e^{-i\lambda x}$) and forward-phase ($e^{+i\lambda x}$) angular-frequency Fourier transforms on $\mathbb{R}$, proves the classical $L^1(\mathbb{R})$ and Schwartz-space Weyl–Riemann–Liouville Fourier multiplier identities across all complex orders $\nu \in \mathbb{C}$, and establishes single-Schwartz-factor convolution intertwining for whole-line Weyl fractional integrals and differintegrals.

**Main declarations**

- `MeasureTheory.angularFourier`, `MeasureTheory.angularFourierPos`, `MeasureTheory.angularFourier_def`, `MeasureTheory.angularFourierPos_def`, `MeasureTheory.angularFourierPos_eq_angularFourier_neg`, `MeasureTheory.angularFourier_eq_fourier`, `MeasureTheory.angularFourierPos_eq_fourier`, `MeasureTheory.continuous_angularFourier`, `MeasureTheory.continuous_angularFourierPos`: angular-frequency Fourier conventions, bridges to Mathlib's unit-frequency `𝓕`, and continuity.
- `MeasureTheory.fourier_weyl_multiplier_of_integrable`, `MeasureTheory.angularFourier_weyl_multiplier_of_integrable`, `MeasureTheory.angularFourierPos_weyl_multiplier_of_integrable`, `MeasureTheory.angularFourier_weyl_multiplier_of_integrable_of_re_nonneg`, `MeasureTheory.angularFourierPos_weyl_multiplier_of_integrable_of_re_nonneg`: classical $L^1(\mathbb{R})$ Weyl Fourier multiplier identities across all $\nu \in \mathbb{C}$.
- `MeasureTheory.fourier_weyl_multiplier_schwartz`, `MeasureTheory.angularFourier_weyl_multiplier_schwartz`, `MeasureTheory.angularFourierPos_weyl_multiplier_schwartz`, `MeasureTheory.angularFourier_weyl_multiplier_schwartz_of_re_nonneg`, `MeasureTheory.angularFourierPos_weyl_multiplier_schwartz_of_re_nonneg`: Schwartz-space specializations of the Weyl Fourier multiplier theorems.
- `MeasureTheory.weylComplexIntegral_convolution_schwartz_right`, `MeasureTheory.weylComplexIntegral_convolution_schwartz_left`, `MeasureTheory.weylComplexDifferintegral_convolution_schwartz_right`, `MeasureTheory.weylComplexDifferintegral_convolution_schwartz_left`: single-Schwartz-factor convolution intertwining across all $\nu \in \mathbb{C}$.

**Literature-linked results**

- *theorem, exact match* — Classical L1 and Schwartz-space Fourier multiplier identities and convolution intertwining theorems for whole-line Weyl fractional differintegrals. (23 declarations; Andersen & Sawyer 1988; Miller 1975)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Andersen & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0930071-4), *Weighted Norm Inequalities for the Riemann-Liouville and Weyl Fractional Integral Operators*; [Miller 1975](https://doi.org/10.1007/bfb0067098), *The Weyl fractional calculus*


### Right-Sided Half-Line Weyl Fractional Integrals and Semigroup Law

`PaperLib.Analysis.FractionalCalculus.WeylRight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/WeylRight.lean) · 55 public theorems · 4 definitions · 960 lines

Develops the right-sided half-line ($b = +\infty$) Weyl fractional integral $(I_-^\alpha f)(x) = \Gamma(\alpha)^{-1} \int_x^\infty (t - x)^{\alpha - 1} f(t)\,\mathrm{d}t$ and its pointwise integrability predicate on normed vector spaces and Banach spaces over $\mathbb{R}$: shift representation on $(0, \infty)$, order-$1$ reduction, linearity, locality on $(x, \infty)$, translation covariance, dilation homogeneity, positivity and monotonicity, exponential eigenfunctions and inverse-power evaluations via Euler's second Beta integral, infrared non-integrability witnesses, the two-point Euler Beta kernel identity on $(x, t)$, the Banach-space Fubini–Beta semigroup law $I_-^\alpha(I_-^\beta f) = I_-^{\alpha + \beta} f$, and the order-lowering differentiation identity $-\frac{\mathrm{d}}{\mathrm{d}x}(I_-^{\alpha + 1} f) = I_-^\alpha f$.

**Main declarations**

- `MeasureTheory.weylIntegralRight`, `MeasureTheory.WeylIntegrableRightAt`, `MeasureTheory.weylIntegrableRightAtSubmodule`, `MeasureTheory.weylIntegralRightLinearMap`: right-sided half-line Weyl fractional integral, pointwise integrability predicate, and bundled $\mathbb{R}$-linear evaluation operator.
- `MeasureTheory.weylIntegrableRightAt_iff_integrableOn_Ioi_zero`, `MeasureTheory.weylIntegralRight_eq_integral_Ioi_zero`, `MeasureTheory.weylIntegralRight_one`, `MeasureTheory.weylIntegrableRightAt_one_iff`, `MeasureTheory.weylIntegralRight_comp_add_right`, `MeasureTheory.weylIntegralRight_comp_mul_left`, `MeasureTheory.weylIntegralRight_nonneg`, `MeasureTheory.weylIntegralRight_mono`: half-line shift representation, order-$1$ specialization, translation/dilation symmetries, and order properties.
- `MeasureTheory.weylIntegrableRightAt_exp_neg_mul`, `MeasureTheory.weylIntegralRight_exp_neg_mul`, `MeasureTheory.weylIntegrableRightAt_exp_neg_mul_iff`, `MeasureTheory.not_weylIntegrableRightAt_const_one`, `MeasureTheory.not_weylIntegrableRightAt_exp_neg_mul_of_nonpos`, `MeasureTheory.weylIntegrableRightAt_sub_rpow_neg_iff`, `MeasureTheory.weylIntegralRight_sub_rpow_neg`: exponential eigenfunctions, inverse-power rules, and sharp infrared divergence witnesses.
- `MeasureTheory.integral_Ioo_sub_rpow_mul_sub_rpow`, `MeasureTheory.weylIntegralRight_semigroup`, `MeasureTheory.weylIntegralRight_semigroup_of_weylIntegrableRightAt`, `MeasureTheory.weylIntegralRight_semigroup_of_nonneg`, `MeasureTheory.hasDerivAt_weylIntegralRight_add_one`: two-point Beta kernel identity, half-line semigroup law, and differentiation formula.

**Literature-linked results**

- *theorem, exact match* — Translation and dilation scaling, decaying-exponential and power evaluations, Fubini Tonelli adjointness with left-sided operators, and Weyl semigroup law. (55 declarations; Andersen & Sawyer 1988; Miller 1975)

**Sources**: [Kilbas, Srivastava & Trujillo 2006](https://doi.org/10.1016/s0304-0208(06)x8001-5), *Theory and Applications of Fractional Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Andersen & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0930071-4), *Weighted Norm Inequalities for the Riemann-Liouville and Weyl Fractional Integral Operators*; [Miller 1975](https://doi.org/10.1007/bfb0067098), *The Weyl fractional calculus*


### Zero-Quadratic-Variation Perturbations, Scalar Young Integrals, and Young Substitution

`PaperLib.Analysis.FractionalCalculus.YoungPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FractionalCalculus/YoungPerturbation.lean) · 61 public theorems · 3 definitions · 1,209 lines

Deterministic pathwise calculus for superposing persistent fractional / Hölder trajectories ($\gamma > 1 / 2$) and Young integrals ($\beta + \gamma > 1$) onto Föllmer pathwise quadratic variation trajectories on compact intervals $[a, b] \subset \mathbb{R}$, proved unconditionally under standard Lean axioms: symmetric midpoint Riemann–Stieltjes sums and the scalar Young integral, vanishing quadratic variation above Hurst exponent $1 / 2$, perturbation invariance of `HasPathwiseQuadVarAlong`, convergence of left and midpoint Riemann–Stieltjes sums, the $C^2$ first-order Young chain rule, associative Young substitution, and $[0, 1]$ positive and critical-threshold witnesses.

**Main definitions**

- `PaperLib.ProbabilityTheory.midpointRiemannSum`: symmetric midpoint Riemann–Stieltjes sum along a finite partition.
- `PaperLib.ProbabilityTheory.scalarYoungIntegral`: scalar pathwise Young integral increment $\int_s^t Y_u\,\mathrm{d}X_u$ defined via `RoughPath.youngIntegral`.

**Main results**

- `PaperLib.ProbabilityTheory.leftItoSum_eq_partitionGermSum_youngGerm`, `PaperLib.ProbabilityTheory.scalarYoungIntegral_add_adjacent`, `PaperLib.ProbabilityTheory.abs_scalarYoungIntegral_sub_mul_sub_le`, `PaperLib.ProbabilityTheory.abs_scalarYoungIntegral_le`: left-sum germ bridge, full Chasles additivity, local sewing remainder bound, and increment estimate.
- `PaperLib.ProbabilityTheory.covariationSum_self_le_of_holder`, `PaperLib.ProbabilityTheory.hasPathwiseQuadVarAlong_const_zero_of_holder`, `PaperLib.ProbabilityTheory.hasPathwiseQuadVarAlong_const_zero_of_holderOnWith`: vanishing pathwise quadratic variation for $\gamma$-Hölder paths with $\gamma > 1 / 2$.
- `PaperLib.ProbabilityTheory.tendsto_covariationSum_of_zero_quadVar_right`, `PaperLib.ProbabilityTheory.HasPathwiseQuadVarAlong.tendsto_clipped_covariationSum_zero`, `PaperLib.ProbabilityTheory.HasPathwiseQuadVarAlong.add_of_tendsto_covariationSum_zero`, `PaperLib.ProbabilityTheory.HasPathwiseQuadVarAlong.add_of_holder`, `PaperLib.ProbabilityTheory.HasPathwiseQuadVarAlong.add_of_holderOnWith`: perturbation invariance of Föllmer pathwise quadratic variation under zero-quadratic-variation shifts.
- `PaperLib.ProbabilityTheory.abs_midpointRiemannSum_sub_leftItoSum_le`, `PaperLib.ProbabilityTheory.tendsto_leftItoSum_scalarYoungIntegral`, `PaperLib.ProbabilityTheory.tendsto_midpointRiemannSum_scalarYoungIntegral`, `PaperLib.ProbabilityTheory.scalarYoungIntegral_deriv_comp`: convergence of left and midpoint Riemann–Stieltjes sums and the $C^2$ first-order Young chain rule.
- `PaperLib.ProbabilityTheory.holder_indefinite_scalarYoungIntegral`, `PaperLib.ProbabilityTheory.holder_mul_on_Icc`, `PaperLib.ProbabilityTheory.scalarYoungIntegral_indefinite_eq_mul`, `PaperLib.ProbabilityTheory.scalarYoungIntegral_indefinite_eq_mul_of_holderOnWith`: indefinite Young integral regularity, Hölder products, and associative Young substitution.
- `PaperLib.ProbabilityTheory.holderOnWith_rpow_three_quarters_unit`, `PaperLib.ProbabilityTheory.hasPathwiseQuadVarAlong_rpow_three_quarters_const_zero`, `PaperLib.ProbabilityTheory.scalarYoungIntegral_rpow_three_quarters_self_zero_one`, `PaperLib.ProbabilityTheory.exists_hasPathwiseQuadVarAlong_id_not_const_zero`: $[0, 1]$ persistent-regime and critical-threshold sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Young's sewing/refinement estimates for `α + β > 1`, convergence of midpoint Riemann-Stieltjes sums to the Young integral, and chain-rule / integration-by-parts identities. (61 declarations; Young 1936; Duncan, Hu & Pasik-Duncan 2000)

**Sources**: [Mishura 2008](https://doi.org/10.1007/978-3-540-75873-0), *Stochastic Calculus for Fractional Brownian Motion and Related Processes*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*; [Duncan, Hu & Pasik-Duncan 2000](https://doi.org/10.1137/s036301299834171x), *Stochastic Calculus for Fractional Brownian Motion I. Theory*


