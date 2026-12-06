# Delay Differential

Area `PaperLib.Analysis.DelayDifferential` of DeepMind's PaperLib: 19 modules, 668 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 85 | Foundations for Linear Delay Differential Equations |
| `CharacteristicThreshold` | 31 | Characteristic Threshold and Hopf Crossing for Mean-Field Linear Delay Systems |
| `ExtremalPeriodic` | 61 | Extremal Periodic Witnesses for Linear Delay Differential Equations |
| `FractionalHopf` | 29 | Single-Delay Caputo Fractional Characteristic Quasipolynomials and Hopf Crossings |
| `FractionalLaplaceBridge` | 5 | Laplace Characteristic-Root Instability Bridge for Fractional Delay Equations |
| `FractionalLyapunov` | 40 | Two-Delay Fractional Quasipolynomials and Diagonal-Dominance Lyapunov Stability |
| `FractionalSpectrum` | 9 | Right-Half-Plane Spectral Classification for Single-Delay Caputo Quasipolynomials |
| `FractionalTwoDelay` | 16 | Scalar Two-Delay Caputo Fractional Vector Fields and Concrete Witnesses |
| `FractionalVariationConstants` | 16 | Mittag–Leffler Kernels, Complex Laplace Transforms, and Caputo Variation of Constants |
| `FractionalVolterra` | 46 | Caputo Fractional Delay Derivatives and Volterra Integral Equivalence |
| `FractionalWellPosedness` | 5 | Well-Posedness of Caputo Fractional Delay Differential Equations |
| `LambdaFunction` | 67 | Delay Differential Stability Threshold Function $\Lambda$ and Extremal IVP Profile $\psi_s$ |
| `LambdaStability` | 51 | Sharp $(\Lambda(s), s)$-Stability and Exponential Contraction Decay |
| `LinearHistory` | 42 | Linear History Spaces, Delay Solution Predicates, and Grönwall Bounds |
| `LinearHistoryEvolution` | 15 | Existence, Evolution Families, and Eventual Compactness for Linear Delay Equations |
| `MethodOfSteps` | 23 | Method of Steps and Integral Grönwall Bounds for Constant-Delay Equations |
| `RapidOscillation` | 57 | Generalized $\ell$-Rapid Oscillation and the Constant-$2$ Criterion |
| `ThreeHalvesStability` | 52 | Measurable $3/2$-Stability and Nonoscillatory Convergence |
| `TrapezoidWitness` | 18 | $3$-Periodic Trapezoid Witness for Delay Differential Equations |

### Foundations for Linear Delay Differential Equations

`PaperLib.Analysis.DelayDifferential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/Basic.lean) · 85 public theorems · 6 definitions · 972 lines

Flags: 1 formalization caveat

Core definitions and basic calculus, measurability, uniqueness, and oscillation lemmas for first-order linear delay differential equations $x'(t) + c(t) x(\tau(t)) = 0$ on half-lines $[a, \infty)$ with locally integrable coefficient $c$ and Lebesgue-measurable admissible delay $\tau$.

**Main declarations**

- Minimal delayed argument: `ODE.tauMin`, `ODE.tauMin_def`, `ODE.tauMin_apply`, `ODE.tauMin_le_apply`, `ODE.tauMin_le_self`, `ODE.le_tauMin`, `ODE.bddBelow_image_Ici_mono`, `ODE.tauMin_mono`, `ODE.bddBelow_image_Ici_of_tendsto`, `ODE.tendsto_tauMin_atTop`, `ODE.tendsto_tauMin_iterate_atTop`, `ODE.tauMin_iterate_le_self`, `ODE.tauMin_le_of_le_of_nonneg`, `ODE.tauMin_id`, `ODE.tauMin_sub_const`.
- Admissible delays & thresholds: `ODE.IsAdmissibleDelay`, `ODE.isAdmissibleDelay_def`, `ODE.isAdmissibleDelay_iff`, `ODE.IsAdmissibleDelay.aemeasurable`, `ODE.IsAdmissibleDelay.le_self`, `ODE.IsAdmissibleDelay.tendsto`, `ODE.isAdmissibleDelay_of_measurable`, `ODE.isAdmissibleDelay_of_nullMeasurable`, `ODE.IsAdmissibleDelay.mono_basepoint`, `ODE.HasDelayThreshold`, `ODE.hasDelayThreshold_def`, `ODE.hasDelayThreshold_iff`, `ODE.HasDelayThreshold.bddBelow_rho`, `ODE.HasDelayThreshold.lt_tauMin_rho`, `ODE.HasDelayThreshold.a_lt_tauMin_rho`, `ODE.HasDelayThreshold.a_lt_rho`, `ODE.HasDelayThreshold.mono_rho`, `ODE.exists_hasDelayThreshold`, `ODE.setOf_lt_tauMin_zero_eq`, `ODE.hasDelayThreshold_zero_iff`.
- Locally absolutely continuous functions on rays: `ODE.IsLocallyACOnIci`, `ODE.isLocallyACOnIci_def`, `ODE.isLocallyACOnIci_iff`, `ODE.IsLocallyACOnIci.absolutelyContinuousOnInterval`, `ODE.IsLocallyACOnIci.continuousOn`, `ODE.IsLocallyACOnIci.mono`, `ODE.isLocallyACOnIci_const`, `ODE.isLocallyACOnIci_zero`, `ODE.IsLocallyACOnIci.neg`, `ODE.IsLocallyACOnIci.smul`, `ODE.IsLocallyACOnIci.add`, `ODE.IsLocallyACOnIci.sub`, `ODE.IsLocallyACOnIci.mul`, `ODE.IsLocallyACOnIci.intervalIntegrable_deriv`, `ODE.IsLocallyACOnIci.integral_deriv_eq_sub`, `ODE.IsLocallyACOnIci.ae_differentiableAt`, `ODE.isLocallyACOnIci_of_hasDerivAt_off_countable`, `ODE.isLocallyACOnIci_of_hasDerivAt_off_countable_of_intervalIntegrable`, `ODE.isLocallyACOnIci_of_contDiffOn`.
- Linear delay differential solutions & uniqueness: `ODE.IsLinearDelaySolOn`, `ODE.isLinearDelaySolOn_def`, `ODE.isLinearDelaySolOn_iff`, `ODE.isLinearDelaySolOn_iff_ae_deriv_add_eq_zero`, `ODE.isLinearDelaySolOn_zero`, `ODE.IsLinearDelaySolOn.neg`, `ODE.IsLinearDelaySolOn.smul`, `ODE.IsLinearDelaySolOn.add`, `ODE.IsLinearDelaySolOn.sub`, `ODE.IsLinearDelaySolOn.mono_t₀`, `ODE.IsLinearDelaySolOn.intervalIntegrable_mul_comp`, `ODE.IsLinearDelaySolOn.integral_eq_sub`, `ODE.IsLinearDelaySolOn.abs_sub_le_integral`, `ODE.eqOn_zero_of_eqOn_zero_Icc`, `ODE.eqOn_zero_of_eqOn_zero_Icc_of_nonneg`, `ODE.eqOn_zero_of_eqOn_zero_Icc_of_bddBelow`.
- Oscillation & trichotomy: `ODE.IsOscillatory`, `ODE.isOscillatory_def`, `ODE.isOscillatory_iff`, `ODE.isOscillatory_zero`, `ODE.IsOscillatory.neg`, `ODE.isOscillatory_neg_iff`, `ODE.IsOscillatory.smul`, `ODE.not_isOscillatory_iff_eventually_pos_or_neg`, `ODE.isOscillatory_or_eventually_pos_or_neg`.
- Witnesses: `ODE.isAdmissibleDelay_sub_const`, `ODE.not_isAdmissibleDelay_add_one`, `ODE.hasDelayThreshold_id`, `ODE.not_hasDelayThreshold_const_half`, `ODE.not_isLocallyACOnIci_indicator`, `ODE.isLinearDelaySolOn_exp_neg`, `ODE.isLinearDelaySolOn_sin_half_pi`, `ODE.not_isLinearDelaySolOn_one`, `ODE.isOscillatory_sin`, `ODE.not_isOscillatory_one`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 1995](https://doi.org/10.1007/978-1-4612-4206-2), *Delay Equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Philos 1998](https://doi.org/10.1017/s0308210500027372), *Asymptotic behaviour, nonoscillation and stability in periodic first-order linear delay differential equations*


### Characteristic Threshold and Hopf Crossing for Mean-Field Linear Delay Systems

`PaperLib.Analysis.DelayDifferential.CharacteristicThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/CharacteristicThreshold.lean) · 31 public theorems · 5 definitions · 992 lines

Flags: 2 formalization caveats

Spectral uncoupling of the $N$-particle mean-field centering matrix $P_N = I_N - \frac{1}{N} \mathbf{1}\mathbf{1}^\top$, determinant factorization of the characteristic quasipolynomial for $u'(t) = C P_N u(t - \Delta) - \theta u(t)$, and sharp delay-dependent stability and Hopf bifurcation analysis across the critical delay threshold $\Delta_{\mathrm{cr}} = \arccos(\theta / C) / \sqrt{C^2 - \theta^2}$ for $0 < \theta < -C$.

**Main declarations**

- Mean-field centering matrix & eigenbasis: `ODE.meanFieldCenterMatrix`, `ODE.meanFieldCenterMatrix_def`, `ODE.meanFieldCenterMatrix_apply`, `ODE.meanFieldCenterMatrix_mul_self`, `ODE.meanFieldCenterMatrix_mulVec_const`, `ODE.meanFieldCenterMatrix_mulVec_of_sum_eq_zero`, `ODE.meanFieldEigenMatrix`, `ODE.meanFieldEigenMatrix_def`, `ODE.meanFieldEigenMatrix_apply`, `ODE.meanFieldEigenMatrix_col_zero`, `ODE.meanFieldEigenMatrix_col_ne_zero`, `ODE.meanFieldEigenInvMatrix`, `ODE.meanFieldEigenInvMatrix_def`, `ODE.meanFieldEigenInvMatrix_apply`, `ODE.meanFieldEigenMatrix_mul_inv`, `ODE.meanFieldEigenInvMatrix_mul`, `ODE.isUnit_det_meanFieldEigenMatrix`.
- Diagonalization, determinant factorization, and DDE uncoupling: `ODE.meanFieldCenterMatrix_mul_eigenMatrix`, `ODE.meanFieldEigenInvMatrix_mul_center_mul_eigenMatrix`, `ODE.det_meanFieldCharMatrix_eq`, `ODE.uncouple_meanFieldLinearDelay_iff`.
- Scalar delayed characteristic function & critical threshold: `ODE.delayCharFun`, `ODE.delayCharFun_def`, `ODE.delayCharFun_apply`, `ODE.delayCriticalThreshold`, `ODE.delayCriticalThreshold_def`, `ODE.delayCriticalThreshold_pos`.
- Subcritical stability, critical eigenvalues, Hopf transversality, and supercritical instability: `ODE.re_lt_zero_of_delayCharFun_eq_zero_of_lt`, `ODE.delayCharFun_at_critical_eq_zero`, `ODE.delayCharFun_at_critical_conj_eq_zero`, `ODE.re_le_zero_and_eq_zero_iff_at_critical`, `ODE.exists_hopfEigenBranch_at_critical`, `ODE.exists_pos_re_delayCharFun_eq_zero_of_gt`, `ODE.exists_growing_oscillatory_meanFieldLinearDelay_of_gt`.
- Sharpness witnesses: `ODE.re_lt_zero_of_abs_lt`, `ODE.delayCharFun_ne_zero_at_threshold_of_pos`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 1995](https://doi.org/10.1007/978-1-4612-4206-2), *Delay Equations*; [Gu, Kharitonov & Chen 2003](https://doi.org/10.1007/978-1-4612-0039-0), *Stability of Time-Delay Systems*; [Bhalekar 2016](https://doi.org/10.1063/1.4958923), *Stability and bifurcation analysis of a generalized scalar delay differential equation*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*


### Extremal Periodic Witnesses for Linear Delay Differential Equations

`PaperLib.Analysis.DelayDifferential.ExtremalPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/ExtremalPeriodic.lean) · 61 public theorems · 9 definitions · 1,338 lines

Explicit extremal periodic and antiperiodic solutions, coefficients, and delays demonstrating the sharpness of the $(\Lambda(s), s)$ stability boundary and exponential decay criteria for linear delay differential equations $x'(t) + c(t) x(\tau(t)) = 0$.

**Main declarations**

- Part (i) — Extremal $\Lambda(s)$-periodic family ($s \in [1, 2]$): `ODE.extremalPeriodicSol`, `ODE.extremalPeriodicSol_def`, `ODE.extremalPeriodicSol_apply`, `ODE.extremalPeriodicSol_of_mem_left`, `ODE.extremalPeriodicSol_of_mem_right`, `ODE.extremalPeriodicSol_add_period`, `ODE.extremalPeriodicSol_abs_le_one`, `ODE.continuous_extremalPeriodicSol`, `ODE.isLocallyACOnIci_extremalPeriodicSol`, `ODE.isOscillatory_extremalPeriodicSol`, `ODE.not_tendsto_zero_extremalPeriodicSol`, `ODE.extremalPeriodicCoeff`, `ODE.extremalPeriodicCoeff_def`, `ODE.extremalPeriodicCoeff_apply`, `ODE.abs_extremalPeriodicCoeff`, `ODE.locallyIntegrableOn_extremalPeriodicCoeff`, `ODE.extremalPeriodicDelay`, `ODE.extremalPeriodicDelay_def`, `ODE.extremalPeriodicDelay_apply`, `ODE.extremalPeriodicDelay_add_period`, `ODE.monotone_extremalPeriodicDelay`, `ODE.tauMin_extremalPeriodicDelay`, `ODE.isAdmissibleDelay_extremalPeriodicDelay`, `ODE.hasDelayThreshold_extremalPeriodicDelay`, `ODE.sSup_integral_extremalPeriodicDelay`, `ODE.isLinearDelaySolOn_extremalPeriodicSol`, `ODE.isRapidlyOscillating_extremalPeriodicSol`, `ODE.tauMin_extremalPeriodicDelay_two_odd`.
- Part (ii) — Antiperiodic family ($s \in [1, 2]$) and Lillo's profile: `ODE.antiperiodicExtremalSol`, `ODE.antiperiodicExtremalSol_def`, `ODE.antiperiodicExtremalSol_apply`, `ODE.antiperiodicExtremalSol_add_period`, `ODE.antiperiodicExtremalSol_add_two_period`, `ODE.abs_antiperiodicExtremalSol`, `ODE.continuous_antiperiodicExtremalSol`, `ODE.isLocallyACOnIci_antiperiodicExtremalSol`, `ODE.isOscillatory_antiperiodicExtremalSol`, `ODE.not_tendsto_zero_antiperiodicExtremalSol`, `ODE.antiperiodicExtremalDelay`, `ODE.antiperiodicExtremalDelay_def`, `ODE.antiperiodicExtremalDelay_apply`, `ODE.antiperiodicExtremalDelay_add_period`, `ODE.sub_antiperiodicExtremalDelay_mem`, `ODE.isAdmissibleDelay_antiperiodicExtremalDelay`, `ODE.tauMin_antiperiodicExtremalDelay_bounds`, `ODE.hasDelayThreshold_antiperiodicExtremalDelay`, `ODE.sSup_integral_antiperiodicExtremalDelay`, `ODE.antiperiodicExtremalDelay_uniform_bounds`, `ODE.isLinearDelaySolOn_antiperiodicExtremalSol`, `ODE.isRapidlyOscillating_antiperiodicExtremalSol`, `ODE.lilloExtremalSol`, `ODE.lilloExtremalSol_def`, `ODE.lilloExtremalSol_apply`, `ODE.lilloExtremalSol_of_mem_left`, `ODE.lilloExtremalSol_of_mem_mid`, `ODE.lilloExtremalSol_of_mem_right`, `ODE.lilloExtremalSol_eq_integral_mid`, `ODE.lilloExtremalSol_add_one_eq_antiperiodic`, `ODE.isOscillatory_lilloExtremalSol`, `ODE.not_tendsto_zero_lilloExtremalSol`, `ODE.lilloExtremalDelay`, `ODE.lilloExtremalDelay_def`, `ODE.lilloExtremalDelay_apply`, `ODE.isAdmissibleDelay_lilloExtremalDelay`, `ODE.hasDelayThreshold_lilloExtremalDelay`, `ODE.isLinearDelaySolOn_lilloExtremalSol`, `ODE.sSup_integral_lilloExtremalDelay`, `ODE.isRapidlyOscillating_lilloExtremalSol`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Lillo 1969](https://doi.org/10.1016/0022-0396(69)90114-4), *Oscillatory solutions of the equation y′(x) = m(x)y(x − n(x))*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*


### Single-Delay Caputo Fractional Characteristic Quasipolynomials and Hopf Crossings

`PaperLib.Analysis.DelayDifferential.FractionalHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalHopf.lean) · 29 public theorems · 6 definitions · 763 lines

Flags: 4 formalization caveats

Definitions, analyticity, critical crossing parameters, imaginary-axis root characterization, and Hopf transversality for the scalar Caputo fractional delay characteristic quasipolynomial $$P_{\alpha, a, b, \tau}(z) = z^\alpha - a - b e^{-z \tau}$$ for fractional order $\alpha \in (0, 1]$, real coefficients $a, b \in \mathbb{R}$, and nonnegative delay $\tau \ge 0$.

**Main declarations**

- `FractionalDelayDifferential.singleDelayCharPoly`, `FractionalDelayDifferential.singleDelayCharPoly_def`, `FractionalDelayDifferential.singleDelayCharPoly_apply`: characteristic quasipolynomial $z^\alpha - a - b e^{-z \tau}$.
- `FractionalDelayDifferential.singleDelayCrossOmegaPow`, `FractionalDelayDifferential.singleDelayCrossOmegaPow_def`, `FractionalDelayDifferential.singleDelayCrossFreq`, `FractionalDelayDifferential.singleDelayCrossFreq_def`, `FractionalDelayDifferential.singleDelayCritCos`, `FractionalDelayDifferential.singleDelayCritCos_def`, `FractionalDelayDifferential.singleDelayCritTau`, `FractionalDelayDifferential.singleDelayCritTau_def`, `FractionalDelayDifferential.singleDelayHopfTauSeq`, `FractionalDelayDifferential.singleDelayHopfTauSeq_def`, `FractionalDelayDifferential.singleDelayHopfTauSeq_apply`, `FractionalDelayDifferential.singleDelayHopfTauSeq_zero`: critical crossing power $\omega_*^\alpha$, crossing frequency $\omega_* > 0$, critical cosine, critical Hopf delay $\tau_* > 0$, and Hopf crossing delay sequence $(\tau_k)_{k \ge 0}$ for $b < -|a|$.
- `FractionalDelayDifferential.singleDelayCharPoly_zero`, `FractionalDelayDifferential.singleDelayCharPoly_zero_delay`, `FractionalDelayDifferential.singleDelayCharPoly_conj`, `FractionalDelayDifferential.analyticOnNhd_singleDelayCharPoly`, `FractionalDelayDifferential.analyticOnNhd_singleDelayCharPoly_im_pos`, `FractionalDelayDifferential.continuousOn_singleDelayCharPoly`, `FractionalDelayDifferential.hasDerivAt_singleDelayCharPoly_of_slitPlane`, `FractionalDelayDifferential.hasDerivAt_singleDelayCharPoly`: algebraic evaluations, conjugate symmetry, analyticity on $\mathrm{Re}(z) > 0$ and $\mathrm{Im}(z) > 0$, continuity on $\mathrm{Re}(z) \ge 0$, and complex derivatives on the slit plane and open right half-plane.
- `FractionalDelayDifferential.singleDelayCrossOmegaPow_pos`, `FractionalDelayDifferential.singleDelayCrossFreq_pos`, `FractionalDelayDifferential.singleDelayCritCos_mem_Ioo`, `FractionalDelayDifferential.singleDelayCritTau_pos`, `FractionalDelayDifferential.singleDelayCritTau_lt_pi_div`: positivity and range bounds $0 < \tau_* < \pi / \omega_*$ for the critical crossing parameters.
- `FractionalDelayDifferential.singleDelayCharPoly_purelyImag_hopfTauSeq`, `FractionalDelayDifferential.singleDelayCharPoly_purelyImag_critTau_eq_zero`, `FractionalDelayDifferential.singleDelayCharPoly_neg_purelyImag_critTau_eq_zero`, `FractionalDelayDifferential.singleDelayCharPoly_purelyImag_eq_zero_iff`, `FractionalDelayDifferential.singleDelayCharPoly_purelyImag_ne_zero_of_lt`, `FractionalDelayDifferential.hopf_transversality_singleDelay_hopfTauSeq`, `FractionalDelayDifferential.hopf_transversality_singleDelay`: complete classification of imaginary-axis crossing roots across $(\tau_k)_{k \ge 0}$, absence of imaginary-axis roots for $0 \le \tau < \tau_*$, and strict Hopf transversality $\mathrm{Re}(-P_\tau / P_z) > 0$.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*; [Kaslik & Sivasundaram 2012](https://doi.org/10.1016/j.cam.2012.03.010), *Analytical and numerical methods for the stability analysis of linear fractional delay differential equations*; [Wang, Wang, Li & Huang 2017](https://doi.org/10.1142/s0218127417502091), *Stability and Hopf Bifurcation of Fractional-Order Complex-Valued Single Neuron Model with Time Delay*


### Laplace Characteristic-Root Instability Bridge for Fractional Delay Equations

`PaperLib.Analysis.DelayDifferential.FractionalLaplaceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalLaplaceBridge.lean) · 5 public theorems · 0 definitions · 688 lines

Connects right-half-plane characteristic roots $\mathrm{Re}(z_0) > 0$ of the scalar two-delay Caputo quasipolynomial `twoDelayCharPoly` to dynamical Lyapunov instability of the zero equilibrium via unilateral Laplace transforms, and packages single-delay instability and diagonal-dominance stability corollaries for $D^\alpha x(t) = a x(t) + b x(t - \tau)$.

**Main declarations**

- `FractionalDelayDifferential.not_isFracEquilibriumLyapunovStable_of_re_pos_eq_zero`: existence of an open right-half-plane root $\mathrm{Re}(z_0) > 0$ of `twoDelayCharPoly` implies failure of Lyapunov stability of the zero equilibrium.
- `FractionalDelayDifferential.not_isFracEquilibriumLyapunovStable_singleDelay_of_re_pos_eq_zero`, `FractionalDelayDifferential.not_isFracEquilibriumLyapunovStable_singleDelay_of_gt`, `FractionalDelayDifferential.not_isFracEquilibriumLyapunovStable_singleDelay_of_critTau_lt`, `FractionalDelayDifferential.isGloballyAsympStable_singleDelay_of_abs_lt`: single-delay dynamical instability and diagonal-dominance global asymptotic stability bridges.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*; [Kaslik & Sivasundaram 2012](https://doi.org/10.1016/j.cam.2012.03.010), *Analytical and numerical methods for the stability analysis of linear fractional delay differential equations*


### Two-Delay Fractional Quasipolynomials and Diagonal-Dominance Lyapunov Stability

`PaperLib.Analysis.DelayDifferential.FractionalLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalLyapunov.lean) · 40 public theorems · 6 definitions · 904 lines

Develops the two-delay spectral quasipolynomial, perturbed two-delay vector fields, uniform higher-order causal smallness, equilibrium Lyapunov and asymptotic stability predicates, and global linear / local nonlinear diagonal-dominance asymptotic stability for scalar two-delay Caputo fractional differential equations of order $\alpha \in (0, 1]$.

**Main declarations**

- `FractionalDelayDifferential.twoDelayCharPoly`, `FractionalDelayDifferential.twoDelayCharPoly_ne_zero_of_diagDom`: two-delay characteristic quasipolynomial and diagonal-dominance root exclusion.
- `FractionalDelayDifferential.twoDelayPerturbedField`, `FractionalDelayDifferential.IsHigherOrderCausalSmall`: perturbed two-delay vector fields and uniform higher-order smallness.
- `FractionalDelayDifferential.IsFracEquilibriumLyapunovStable`, `FractionalDelayDifferential.IsFracEquilibriumAsympStable`, `FractionalDelayDifferential.IsFracEquilibriumGloballyAsympStable`: equilibrium stability.
- `FractionalDelayDifferential.exists_isGlobalFracDelaySol_bound_and_tendsto_of_diagDom`, `FractionalDelayDifferential.isGloballyAsympStable_of_diagDom`, `FractionalDelayDifferential.isFracEquilibriumAsympStable_of_diagDom`: diagonal-dominance asymptotic stability.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Gu, Kharitonov & Chen 2003](https://doi.org/10.1007/978-1-4612-0039-0), *Stability of Time-Delay Systems*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*; [Kaslik & Sivasundaram 2012](https://doi.org/10.1016/j.cam.2012.03.010), *Analytical and numerical methods for the stability analysis of linear fractional delay differential equations*; [Lakshmikantham 2007](https://doi.org/10.1016/j.na.2007.09.025), *Theory of fractional functional differential equations*


### Right-Half-Plane Spectral Classification for Single-Delay Caputo Quasipolynomials

`PaperLib.Analysis.DelayDifferential.FractionalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalSpectrum.lean) · 9 public theorems · 0 definitions · 879 lines

Complete spectral classification in the closed right half-plane $\mathrm{Re}(z) \ge 0$ for the scalar Caputo fractional delay characteristic quasipolynomial $$P_{\alpha, a, b, \tau}(z) = z^\alpha - a - b e^{-z \tau}$$ of order $\alpha \in (0, 1]$ with real coefficients $a, b \in \mathbb{R}$ and delay $\tau \ge 0$.

**Main declarations**

- `FractionalDelayDifferential.re_cpow_nonneg_of_re_nonneg`, `FractionalDelayDifferential.norm_le_of_singleDelayCharPoly_eq_zero`: $\mathrm{Re}(z^\alpha) \ge 0$ and root norm bound $\|z\| \le (|a| + |b|)^{1/\alpha}$ on $\mathrm{Re}(z) \ge 0$.
- `FractionalDelayDifferential.singleDelayCharPoly_eq_zero_at_zero_of_eq`, `FractionalDelayDifferential.singleDelayCharPoly_abs_lt_lower_bound`, `FractionalDelayDifferential.forall_re_nonneg_singleDelayCharPoly_ne_zero_of_abs_lt`, `FractionalDelayDifferential.forall_re_nonneg_singleDelayCharPoly_ne_zero_of_eq_left`, `FractionalDelayDifferential.exists_pos_real_singleDelayCharPoly_eq_zero_of_gt`: zero root at $b = -a$, uniform sector lower bound and delay-independent stability for $a \le b < -a$ ($a < 0$), and positive real roots for $b > -a$.
- `FractionalDelayDifferential.forall_re_nonneg_singleDelayCharPoly_ne_zero_of_lt`, `FractionalDelayDifferential.exists_re_pos_singleDelayCharPoly_eq_zero_of_gt`: delay-dependent stability on $0 \le \tau < \tau_*$ and open right-half-plane instability on $\tau > \tau_*$ when $b < -|a|$.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Gu, Kharitonov & Chen 2003](https://doi.org/10.1007/978-1-4612-0039-0), *Stability of Time-Delay Systems*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*; [Kaslik & Sivasundaram 2012](https://doi.org/10.1016/j.cam.2012.03.010), *Analytical and numerical methods for the stability analysis of linear fractional delay differential equations*


### Scalar Two-Delay Caputo Fractional Vector Fields and Concrete Witnesses

`PaperLib.Analysis.DelayDifferential.FractionalTwoDelay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalTwoDelay.lean) · 16 public theorems · 3 definitions · 467 lines

Specializes the Banach-space well-posedness theory for Caputo fractional delay differential equations of order $\alpha \in (0, 1]$ from `PaperLib.Analysis.DelayDifferential.FractionalWellPosedness` to scalar nonautonomous and autonomous two-delay nonlinear and affine-linear equations $$({}^C D_{0^+}^\alpha x)(t) = f\bigl(t, x(t), x(t - \tau_1(t)), x(t - \tau_2(t))\bigr),$$ connects the causal Lipschitz hypotheses to `LocallyLipschitzOn`, `LocallyLipschitz`, and `LipschitzWith` on $\mathbb{R} \times \mathbb{R} \times \mathbb{R}$, and provides concrete fractional-order power, delayed exponential, and quadratic finite-time blow-up witnesses under standard Lean axioms.

**Main declarations (in `namespace FractionalDelayDifferential`)**

- `twoDelayNonlinearField`, `twoDelayNonlinearField_def`, `twoDelayNonlinearField_apply`: scalar two-delay nonlinear causal vector field $F(t, x) = f(t, x(t), x(t - \tau_1(t)), x(t - \tau_2(t)))$.
- `isLocallyLipschitzCausalField_twoDelayNonlinearField`, `isLocallyLipschitzCausalField_twoDelayNonlinearField_of_locallyLipschitzOn`, `isLocallyLipschitzCausalField_twoDelayNonlinearField_of_locallyLipschitz`, `isLocallyLipschitzCausalField_autonomous_twoDelay`, `isGloballyLipschitzCausalField_twoDelayNonlinearField_of_lipschitzWith`: local and global Lipschitz causal field criteria for nonautonomous and autonomous two-delay nonlinearities.
- `twoDelayLinearField`, `twoDelayLinearField_def`, `twoDelayLinearField_apply`, `isGloballyLipschitzCausalField_twoDelayLinearField`: scalar nonautonomous affine-linear two-delay field and global Lipschitz causal verification.
- `hasCaputoDerivAt_rpow_pos`, `isGlobalFracDelaySol_exp_delay`, `blowupQuadField`, `blowupQuadField_def`, `blowupQuadField_apply`, `isLocallyLipschitzCausalField_blowupQuadField`, `exists_maximal_isFracDelaySol_blowupQuad`: explicit Caputo fractional power evaluation ($0 < \alpha < 1$), delayed exponential global solution, and finite-time quadratic blow-up witness ($T_{\max} = 1$).

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Lakshmikantham 2007](https://doi.org/10.1016/j.na.2007.09.025), *Theory of fractional functional differential equations*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*


### Mittag–Leffler Kernels, Complex Laplace Transforms, and Caputo Variation of Constants

`PaperLib.Analysis.DelayDifferential.FractionalVariationConstants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalVariationConstants.lean) · 16 public theorems · 0 definitions · 698 lines

Positivity, $L^1(0, \infty)$ integrability, cumulative mass identities, asymptotic decay, right-half-plane complex Laplace transforms of the one- and two-parameter Mittag–Leffler kernels $E_\alpha(-\kappa t^\alpha)$ and $t^{\alpha - 1} E_{\alpha, \alpha}(-\kappa t^\alpha)$, and the variation-of-constants formula for scalar linear-inhomogeneous Caputo fractional differential equations of order $\alpha \in (0, 1]$.

**Main declarations**

- `FractionalDelayDifferential.mittagLefflerOne_neg_rpow_pos`, `FractionalDelayDifferential.rpow_mul_mittagLeffler_self_neg_pos`, `FractionalDelayDifferential.integrableOn_rpow_mul_mittagLeffler_self_neg_Ioi`, `FractionalDelayDifferential.integral_Icc_rpow_mul_mittagLeffler_self_neg`, `FractionalDelayDifferential.mittagLefflerOne_neg_rpow_lt_one`, `FractionalDelayDifferential.integral_Icc_rpow_mul_mittagLeffler_self_neg_lt_inv`, `FractionalDelayDifferential.tendsto_mittagLefflerOne_neg_rpow_atTop`, `FractionalDelayDifferential.tendsto_rpow_mul_mittagLeffler_self_neg_atTop`, `FractionalDelayDifferential.integral_Ioi_rpow_mul_mittagLeffler_self_neg`: positivity, integrability, cumulative mass, and asymptotic decay of Mittag–Leffler kernels.
- `FractionalDelayDifferential.integrableOn_cexp_neg_mul_rpow_mittagLeffler_self`, `FractionalDelayDifferential.integrableOn_cexp_neg_mul_mittagLefflerOne`, `FractionalDelayDifferential.integral_Ioi_cexp_neg_mul_rpow_mittagLeffler_self`, `FractionalDelayDifferential.integral_Ioi_cexp_neg_mul_mittagLefflerOne`, `FractionalDelayDifferential.laplaceTransform_rpow_mul_mittagLeffler_self_neg`, `FractionalDelayDifferential.laplaceTransform_mittagLefflerOne_neg`: right-half-plane complex Laplace transforms of Mittag–Leffler kernels.
- `FractionalDelayDifferential.eq_add_integral_mittagLeffler_of_hasCaputoDerivAt`: variation-of-constants formula for scalar linear-inhomogeneous Caputo equations.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*; [Deng, Li & Lü 2006](https://doi.org/10.1007/s11071-006-9094-0), *Stability analysis of linear fractional differential system with multiple time delays*


### Caputo Fractional Delay Derivatives and Volterra Integral Equivalence

`PaperLib.Analysis.DelayDifferential.FractionalVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalVolterra.lean) · 46 public theorems · 8 definitions · 705 lines

Develops the Banach-space foundational framework for Caputo fractional delay differential equations of order $\alpha \in (0, 1]$ with finite delay $r \ge 0$, $$({}^C D_{0^+}^\alpha x)(t) = F(t, x), \qquad t > 0, \qquad x(t) = \varphi(t), \quad t \in [-r, 0],$$ via the Riemann–Liouville regularized Caputo derivative $({}^C D_{a^+}^\alpha x)(t) = \frac{\mathrm{d}}{\mathrm{d}t}(I_{a^+}^{1-\alpha}(x - x(a)))(t)$ for $\alpha \neq 1$ and $({}^C D_{a^+}^1 x)(t) = x'(t)$ for $\alpha = 1$.

**Main declarations**

- Pointwise Caputo derivative & calculus: `FractionalDelayDifferential.caputoDerivRL`, `FractionalDelayDifferential.caputoDerivRL_def`, `FractionalDelayDifferential.caputoDerivRL_one`, `FractionalDelayDifferential.caputoDerivRL_of_ne_one`, `FractionalDelayDifferential.HasCaputoDerivAt`, `FractionalDelayDifferential.hasCaputoDerivAt_def`, `FractionalDelayDifferential.hasCaputoDerivAt_iff`, `FractionalDelayDifferential.hasCaputoDerivAt_one_iff`, `FractionalDelayDifferential.hasCaputoDerivAt_of_ne_one_iff`, `FractionalDelayDifferential.HasCaputoDerivAt.caputoDerivRL_eq`, `FractionalDelayDifferential.HasCaputoDerivAt.congr_of_eqOn`, `FractionalDelayDifferential.hasCaputoDerivAt_of_contDiffOn`, `FractionalDelayDifferential.hasCaputoDerivAt_iff_eq_add_riemannLiouvilleIntegral`.
- Causal and Lipschitz delay vector fields: `FractionalDelayDifferential.IsCausalField`, `FractionalDelayDifferential.isCausalField_def`, `FractionalDelayDifferential.isCausalField_iff`, `FractionalDelayDifferential.IsCausalField.congr`, `FractionalDelayDifferential.IsContinuousCausalField`, `FractionalDelayDifferential.isContinuousCausalField_def`, `FractionalDelayDifferential.isContinuousCausalField_iff`, `FractionalDelayDifferential.IsContinuousCausalField.isCausalField`, `FractionalDelayDifferential.IsContinuousCausalField.continuousOn`, `FractionalDelayDifferential.IsLocallyLipschitzCausalField`, `FractionalDelayDifferential.isLocallyLipschitzCausalField_def`, `FractionalDelayDifferential.isLocallyLipschitzCausalField_iff`, `FractionalDelayDifferential.IsLocallyLipschitzCausalField.isContinuousCausalField`, `FractionalDelayDifferential.IsLocallyLipschitzCausalField.lipschitzOn`, `FractionalDelayDifferential.IsGloballyLipschitzCausalField`, `FractionalDelayDifferential.isGloballyLipschitzCausalField_def`, `FractionalDelayDifferential.isGloballyLipschitzCausalField_iff`, `FractionalDelayDifferential.IsGloballyLipschitzCausalField.isContinuousCausalField`, `FractionalDelayDifferential.IsGloballyLipschitzCausalField.lipschitz`, `FractionalDelayDifferential.IsGloballyLipschitzCausalField.isLocallyLipschitzCausalField`.
- Finite-horizon and global Caputo delay solutions & Volterra equivalences: `FractionalDelayDifferential.IsFracDelaySolOn`, `FractionalDelayDifferential.isFracDelaySolOn_def`, `FractionalDelayDifferential.isFracDelaySolOn_iff`, `FractionalDelayDifferential.IsFracDelaySolOn.continuousOn`, `FractionalDelayDifferential.IsFracDelaySolOn.eqOn_init`, `FractionalDelayDifferential.IsFracDelaySolOn.apply_zero`, `FractionalDelayDifferential.IsFracDelaySolOn.hasCaputoDerivAt`, `FractionalDelayDifferential.IsFracDelaySolOn.mono`, `FractionalDelayDifferential.IsFracDelaySolOn.congr`, `FractionalDelayDifferential.IsGlobalFracDelaySol`, `FractionalDelayDifferential.isGlobalFracDelaySol_def`, `FractionalDelayDifferential.isGlobalFracDelaySol_iff`, `FractionalDelayDifferential.IsGlobalFracDelaySol.continuousOn`, `FractionalDelayDifferential.IsGlobalFracDelaySol.eqOn_init`, `FractionalDelayDifferential.IsGlobalFracDelaySol.apply_zero`, `FractionalDelayDifferential.IsGlobalFracDelaySol.hasCaputoDerivAt`, `FractionalDelayDifferential.IsGlobalFracDelaySol.isFracDelaySolOn`, `FractionalDelayDifferential.IsFracDelaySolOn.eq_add_riemannLiouvilleIntegral`, `FractionalDelayDifferential.isFracDelaySolOn_iff_eq_add_riemannLiouvilleIntegral`, `FractionalDelayDifferential.IsGlobalFracDelaySol.eq_add_riemannLiouvilleIntegral`, `FractionalDelayDifferential.isGlobalFracDelaySol_iff_eq_add_riemannLiouvilleIntegral`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*; [Lakshmikantham 2007](https://doi.org/10.1016/j.na.2007.09.025), *Theory of fractional functional differential equations*


### Well-Posedness of Caputo Fractional Delay Differential Equations

`PaperLib.Analysis.DelayDifferential.FractionalWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/FractionalWellPosedness.lean) · 5 public theorems · 0 definitions · 884 lines

Develops the Banach-space well-posedness theory for Caputo fractional delay differential equations of order $\alpha \in (0, 1]$ with finite delay horizon $r \ge 0$, $$({}^C D_{0^+}^\alpha x)(t) = F(t, x), \qquad t > 0, \qquad x(t) = \varphi(t), \quad t \in [-r, 0],$$ under standard Lean axioms from `PaperLib.Analysis.DelayDifferential.FractionalVolterra` and `PaperLib.Analysis.IntegralEquation.Volterra.FractionalGronwall`.

**Main declarations**

- `FractionalDelayDifferential.eqOn_of_isFracDelaySolOn`: finite-horizon uniqueness.
- `FractionalDelayDifferential.exists_local_isFracDelaySolOn`: local existence via contraction.
- `FractionalDelayDifferential.exists_maximal_isFracDelaySol`: maximal interval & blow-up.
- `FractionalDelayDifferential.eqOn_of_isGlobalFracDelaySol`: global uniqueness.
- `FractionalDelayDifferential.existsUnique_isGlobalFracDelaySol`: global existence & uniqueness.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Lakshmikantham 2007](https://doi.org/10.1016/j.na.2007.09.025), *Theory of fractional functional differential equations*; [Diethelm & Ford 2002](https://doi.org/10.1006/jmaa.2000.7194), *Analysis of Fractional Differential Equations*


### Delay Differential Stability Threshold Function $\Lambda$ and Extremal IVP Profile $\psi_s$

`PaperLib.Analysis.DelayDifferential.LambdaFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/LambdaFunction.lean) · 67 public theorems · 4 definitions · 773 lines

Flags: 1 formalization caveat

Reusable standard Lean axioms analytical infrastructure for the sharp stability–oscillation threshold function $\Lambda(s)$ and its companion extremal profile $\psi_s(t)$ arising in first-order linear delay differential equations with measurable coefficients.

**Main declarations**

- Threshold functions and special values: `ODE.stabilityLambda`, `ODE.stabilityLambda_def`, `ODE.stabilityLambda_apply`, `ODE.stabilityLambda_two`, `ODE.stabilityLambda_one`, `ODE.stabilityLambda_nine_eighths`, `ODE.stabilitySigma`, `ODE.stabilitySigma_def`, `ODE.stabilitySigma_apply`, `ODE.stabilitySigma_two`, `ODE.stabilitySigma_one`, `ODE.stabilitySigma_nine_eighths`.
- Derivatives, monotonicity, and range: `ODE.hasDerivAt_stabilityLambda`, `ODE.continuousOn_stabilityLambda`, `ODE.strictAntiOn_stabilityLambda`, `ODE.image_stabilityLambda_Icc`, `ODE.two_le_stabilityLambda`, `ODE.two_lt_stabilityLambda`, `ODE.hasDerivAt_stabilitySigma`, `ODE.continuousOn_stabilitySigma`, `ODE.strictAntiOn_stabilitySigma_left`, `ODE.strictMonoOn_stabilitySigma_right`, `ODE.stabilitySigma_nine_eighths_le`, `ODE.stabilitySigma_nine_eighths_lt`.
- Piecewise breakpoint and ordering: `ODE.stabilityCut`, `ODE.stabilityCut_def`, `ODE.stabilityCut_apply`, `ODE.stabilityCut_two`, `ODE.stabilityCut_one`, `ODE.stabilityCut_nine_eighths`, `ODE.stabilityCut_two_eq_stabilityLambda_sub_one`, `ODE.sub_one_lt_stabilityCut`, `ODE.sub_one_le_stabilityCut`, `ODE.stabilityCut_lt_stabilityLambda_sub_one`, `ODE.stabilityCut_le_stabilityLambda_sub_one`, `ODE.stabilityCut_pos`, `ODE.stabilityCut_ordering`.
- Extremal IVP profile $\psi_s$: `ODE.stabilityPsi`, `ODE.stabilityPsi_def`, `ODE.stabilityPsi_two`, `ODE.stabilityPsi_of_le_sub_one`, `ODE.stabilityPsi_of_mem_mid`, `ODE.stabilityPsi_of_ge_cut`, `ODE.stabilityPsi_of_mem_right`, `ODE.stabilityPsi_zero`, `ODE.stabilityPsi_cut`, `ODE.stabilityPsi_endpoint`, `ODE.continuous_stabilityPsi`, `ODE.continuousOn_stabilityPsi`, `ODE.hasDerivAt_stabilityPsi`, `ODE.hasDerivWithinAt_stabilityPsi`, `ODE.strictMono_stabilityPsi`, `ODE.strictMonoOn_stabilityPsi`, `ODE.stabilityPsi_nonneg`, `ODE.stabilityPsi_pos_of_pos`, `ODE.stabilityPsi_le_one`, `ODE.stabilityPsi_lt_one`, `ODE.stabilityPsi_mem_Icc`, `ODE.image_stabilityPsi_Icc`, `ODE.eqOn_stabilityPsi_of_continuousOn_of_hasDerivWithinAt_right`, `ODE.eqOn_stabilityPsi_of_hasDerivWithinAt`, `ODE.eqOn_stabilityPsi_of_continuousOn_of_hasDerivWithinAt`, `ODE.eqOn_stabilityPsi_of_continuousOn_of_hasDerivAt`.
- Concrete and sharpness witnesses: `ODE.stabilityLambda_nine_eighths_gt_two`, `ODE.not_two_lt_stabilityLambda_two`, `ODE.stabilitySigma_nine_eighths_lt_one`, `ODE.stabilitySigma_nine_eighths_lt_two`, `ODE.stabilityPsi_nine_eighths_one_eighth`, `ODE.stabilityPsi_nine_eighths_three_eighths`, `ODE.stabilityPsi_nine_eighths_five_eighths`, `ODE.not_hasDerivWithinAt_id_stabilityPsi_nine_eighths`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Lillo 1969](https://doi.org/10.1016/0022-0396(69)90114-4), *Oscillatory solutions of the equation y′(x) = m(x)y(x − n(x))*


### Sharp $(\Lambda(s), s)$-Stability and Exponential Contraction Decay

`PaperLib.Analysis.DelayDifferential.LambdaStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/LambdaStability.lean) · 51 public theorems · 3 definitions · 1,494 lines

Flags: 1 formalization caveat

Sharp $(\Lambda(s), s)$-stability criterion and quantitative exponential decay for $\ell$-rapidly oscillating solutions of $x'(t) + c(t) x(\tau(t)) = 0$ on $[t_0, \infty)$ with locally integrable $c$ of arbitrary sign and admissible measurable delay $\tau$.

**Main declarations**

- Thresholds & contraction parameters: `ODE.hasDelayThreshold_of_isAdmissibleDelay`, `ODE.hasDelayThreshold_zero_of_isAdmissibleDelay`, `ODE.existsUnique_lambdaContractionParam`, `ODE.lambdaContractionParam`, `ODE.lambdaStrictThreshold`, `ODE.lambdaContractionFactor`.
- $(\Lambda(s), s)$-stability (`\label{thm:dd-lambda-stability}`): `ODE.lambda_contraction_of_param`, `ODE.lambda_contraction_of_le`, `ODE.lambda_contraction`, `ODE.bounded_of_isRapidlyOscillating_of_le`, `ODE.bounded_of_isRapidlyOscillating_of_sSup_le`, `ODE.tendsto_zero_of_isRapidlyOscillating_of_lt`, `ODE.tendsto_zero_of_isRapidlyOscillating_of_sSup_lt`.
- Exponential decay (`\label{thm:dd-exponential-decay}`): `ODE.exp_decay_of_zero_contraction`, `ODE.exp_decay_of_isRapidlyOscillating_lt_two_explicit`, `ODE.exp_decay_of_isRapidlyOscillating_lt_two`, `ODE.exp_decay_of_isRapidlyOscillating_lt_stabilityLambda_explicit`, `ODE.exp_decay_of_isRapidlyOscillating_lt_stabilityLambda`, `ODE.exp_decay_of_isRapidlyOscillating_sSup_lt_stabilityLambda`.
- Witnesses: `ODE.lambdaContractionFactor_two_one`, `ODE.hasDelayThreshold_rapidSawtoothDecayDelay`, `ODE.exp_decay_rapidSawtoothDecaySol`, `ODE.hasDelayThreshold_rapidSawtoothPeriodicDelay`, `ODE.sSup_integral_rapidSawtoothPeriodicCoeff`, `ODE.bounded_rapidSawtoothPeriodicSol`, `ODE.sharpness_boundary_rapidSawtoothPeriodicSol`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Stoffer 2007](https://doi.org/10.1007/s10884-006-9068-4), *Delay Equations with Rapidly Oscillating Stable Periodic Solutions*


### Linear History Spaces, Delay Solution Predicates, and Grönwall Bounds

`PaperLib.Analysis.DelayDifferential.LinearHistory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/LinearHistory.lean) · 42 public theorems · 4 definitions · 732 lines

Flags: 1 formalization caveat

This module defines the continuous history-segment map $x_t \in C([-r, 0], E)$, the solution predicates for nonhomogeneous and homogeneous linear delay differential equations $$x'(t) = L(t) x_t + z(t), \qquad t \ge s,$$ with finite delay $r \ge 0$ and continuous operator family $L : [s, \infty) \to \mathcal{L}(C([-r, 0], E), E)$ over a real Banach space $E$, and proves the integral Grönwall estimate, uniqueness of initial-value solutions, and continuous dependence on the initial history $\phi$ and forcing $z$ (Hale, *Theory of Functional Differential Equations*, Chapters 2 and 6).

**Main declarations**

- History slices: `ODE.historySlice`, `ODE.historySliceBCF`, linearity, norm, and continuity lemmas (`ODE.historySlice_continuousOn`, `ODE.historySlice_continuous`).
- Solution predicates: `ODE.IsNonhomDelaySolOn`, `ODE.IsHomDelaySolOn`, `ODE.isNonhomDelaySolOn_iff_differentiableOn`, and linear closure properties.
- Grönwall bound, uniqueness, and continuous dependence: `ODE.integral_eq_sub_of_isNonhomDelaySolOn`, `ODE.norm_historySlice_le_of_integral_bound`, `ODE.norm_historySlice_le_of_isNonhomDelaySolOn`, `ODE.eqOn_of_isNonhomDelaySolOn`, `ODE.norm_sub_historySlice_le_of_isNonhomDelaySolOn`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 1995](https://doi.org/10.1007/978-1-4612-4206-2), *Delay Equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Philos 1998](https://doi.org/10.1017/s0308210500027372), *Asymptotic behaviour, nonoscillation and stability in periodic first-order linear delay differential equations*


### Existence, Evolution Families, and Eventual Compactness for Linear Delay Equations

`PaperLib.Analysis.DelayDifferential.LinearHistoryEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/LinearHistoryEvolution.lean) · 15 public theorems · 6 definitions · 937 lines

Flags: 2 formalization caveats

This module constructs global solutions on $[s - r, \infty)$ for the nonhomogeneous linear delay differential equation $x'(t) = L(t) x_t + z(t)$ via Picard iteration, bundles the homogeneous solution operator $T(t, s) : C([-r, 0], E) \to_L C([-r, 0], E)$ as a half-line evolution family (`Dynamics.IsHalfLineEvolutionFamily`), establishes exponential growth bounds under uniformly bounded coefficients, and proves eventual compactness of $T(t, s)$ for $t \ge s + r$ when $E$ is finite-dimensional via the Arzelà–Ascoli theorem (Hale, *Theory of Functional Differential Equations*, Chapters 3 and 6).

**Main declarations**

- Global Picard existence and uniqueness: `ODE.nonhomDelaySol`, `ODE.nonhomDelaySol_spec`, `ODE.eqOn_nonhomDelaySol_of_isNonhomDelaySolOn`, `ODE.homDelaySol`, `ODE.homDelaySol_spec`.
- Solution evolution family: `ODE.delayEvolOp`, `ODE.delayEvolOp_apply`, `ODE.delayEvolOp_self`, `ODE.delayEvolOp_comp`, `ODE.delayEvolOp_continuousOn`, `ODE.isHalfLineEvolutionFamily_delayEvolOp`.
- Exponential growth and compactness: `ODE.norm_delayEvolOp_le_exp`, `ODE.exists_exp_bound_delayEvolOp`, `ODE.isCompactOperator_delayEvolOp`.
- Concrete infinite-dimensional witness: `ODE.scalarUnitDelayDecay_witness`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 1995](https://doi.org/10.1007/978-1-4612-4206-2), *Delay Equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Philos 1998](https://doi.org/10.1017/s0308210500027372), *Asymptotic behaviour, nonoscillation and stability in periodic first-order linear delay differential equations*


### Method of Steps and Integral Grönwall Bounds for Constant-Delay Equations

`PaperLib.Analysis.DelayDifferential.MethodOfSteps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/MethodOfSteps.lean) · 23 public theorems · 4 definitions · 1,424 lines

Flags: 1 formalization caveat

Reusable theory under standard Lean axioms for constant-delay retarded differential equations $q'(t) = F(q(t), q(t - \Delta))$ on real normed and Banach spaces:

1. **Integral Grönwall inequality** for bounded interval-integrable functions (`ODE.norm_le_exp_of_le_add_integral`, `ODE.abs_le_exp_of_le_add_integral`), proved via iterated Picard integration without requiring continuity.
2. **Global solution predicate and uniqueness** (`ODE.IsDelayDiffSolOn`, `ODE.isDelayDiffSolOn_def`, `ODE.isDelayDiffSolOn_iff`, `ODE.IsDelayDiffSolOn.eqOn_history`, `ODE.IsDelayDiffSolOn.continuousOn`, `ODE.IsDelayDiffSolOn.hasDerivWithinAt`, `ODE.IsDelayDiffSolOn.hasDerivAt_of_pos`, `ODE.IsDelayDiffSolOn.integral_eq_sub`, `ODE.eqOn_of_isDelayDiffSolOn`).
3. **Method-of-steps global existence, uniqueness, and nonnegativity**: subdividing each delay step $[k \Delta, (k + 1) \Delta]$ into subintervals of length $\delta = \Delta / m$ with $K \delta \le 1 / 2$ via `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt₀` (`ODE.exists_isDelayDiffSolOn`, `ODE.exists_unique_isDelayDiffSolOn`, `ODE.delayDiffSol`, `ODE.delayDiffSol_def`, `ODE.delayDiffSol_of_lt`, `ODE.delayDiffSol_spec`, `ODE.delayDiffSol_isDelayDiffSolOn`, `ODE.delayDiffSol_unique`), plus componentwise nonnegativity preservation on `Fin N → ℝ` (`ODE.isDelayDiffSolOn_nonneg`).
4. **Delayed integral perturbation convergence** on `Fin N → ℝ` under both uniform history convergence (`ODE.tendstoUniformlyOn_delayIntegral_of_uniform_history`) and pointwise history convergence with bounded drift via dominated convergence (`ODE.tendstoUniformlyOn_delayIntegral_of_pointwise_history`).
5. **Non-vacuity witnesses**: exponential solution (`ODE.isDelayDiffSolOn_exp`), cooperative nonnegativity (`ODE.isDelayDiffSolOn_nonneg_cooperative_witness`), and uniform perturbation convergence (`ODE.tendstoUniformlyOn_delayIntegral_const_perturbation_witness`).

**Main declarations**

- Integral Grönwall bounds: `ODE.norm_le_exp_of_le_add_integral`, `ODE.abs_le_exp_of_le_add_integral`.
- Solution predicate & calculus: `ODE.IsDelayDiffSolOn`, `ODE.isDelayDiffSolOn_def`, `ODE.isDelayDiffSolOn_iff`, `ODE.IsDelayDiffSolOn.eqOn_history`, `ODE.IsDelayDiffSolOn.continuousOn`, `ODE.IsDelayDiffSolOn.hasDerivWithinAt`, `ODE.IsDelayDiffSolOn.hasDerivAt_of_pos`, `ODE.IsDelayDiffSolOn.integral_eq_sub`, `ODE.eqOn_of_isDelayDiffSolOn`.
- Method-of-steps well-posedness & nonnegativity: `ODE.exists_isDelayDiffSolOn`, `ODE.exists_unique_isDelayDiffSolOn`, `ODE.delayDiffSol`, `ODE.delayDiffSol_def`, `ODE.delayDiffSol_of_lt`, `ODE.delayDiffSol_spec`, `ODE.delayDiffSol_isDelayDiffSolOn`, `ODE.delayDiffSol_unique`, `ODE.isDelayDiffSolOn_nonneg`.
- Perturbation convergence: `ODE.tendstoUniformlyOn_delayIntegral_of_uniform_history`, `ODE.tendstoUniformlyOn_delayIntegral_of_pointwise_history`.
- Concrete witnesses: `ODE.isDelayDiffSolOn_exp`, `ODE.isDelayDiffSolOn_nonneg_cooperative_witness`, `ODE.tendstoUniformlyOn_delayIntegral_const_perturbation_witness`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Diekmann, van Gils, Verduyn Lunel & Walther 1995](https://doi.org/10.1007/978-1-4612-4206-2), *Delay Equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Wen, Yu & Wang 2008](https://doi.org/10.1016/j.jmaa.2008.05.007), *Generalized Halanay inequalities for dissipativity of Volterra functional differential equations*


### Generalized $\ell$-Rapid Oscillation and the Constant-$2$ Criterion

`PaperLib.Analysis.DelayDifferential.RapidOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/RapidOscillation.lean) · 57 public theorems · 10 definitions · 1,424 lines

Generalized $\ell$-rapid oscillation with respect to $|c|$ and the constant-$2$ stability criterion for first-order linear delay differential equations $x'(t) + c(t) x(\tau(t)) = 0$ on half-lines $[a, \infty)$ with locally integrable sign-changing coefficient $c$ and admissible delay $\tau$. Also provides shared zero-bracket and iterated-contraction helpers reused for sharper stability criteria.

**Main declarations**

- Shared zero-bracket and contraction helpers: `ODE.exists_zero_bracket_of_abs_gt`, `ODE.bounded_of_zero_contraction`, `ODE.tendsto_zero_of_zero_contraction`.
- Rapid oscillation predicates: `ODE.HasOscillationSpeedThreshold`, `ODE.hasOscillationSpeedThreshold_def`, `ODE.hasOscillationSpeedThreshold_iff`, `ODE.HasOscillationSpeedThreshold.nonneg`, `ODE.HasOscillationSpeedThreshold.isOscillatory`, `ODE.HasOscillationSpeedThreshold.integral_le`, `ODE.HasOscillationSpeedThreshold.mono_threshold`, `ODE.HasOscillationSpeedThreshold.mono_ell`, `ODE.HasOscillationSpeedThreshold.neg`, `ODE.hasOscillationSpeedThreshold_neg_iff`, `ODE.HasOscillationSpeedThreshold.smul`, `ODE.IsRapidlyOscillating`, `ODE.isRapidlyOscillating_def`, `ODE.isRapidlyOscillating_iff`, `ODE.isRapidlyOscillating_iff_exists_threshold`, `ODE.IsRapidlyOscillating.nonneg`, `ODE.IsRapidlyOscillating.isOscillatory`, `ODE.HasOscillationSpeedThreshold.isRapidlyOscillating`, `ODE.IsRapidlyOscillating.mono_basepoint`, `ODE.IsRapidlyOscillating.mono_ell`, `ODE.IsRapidlyOscillating.neg`, `ODE.isRapidlyOscillating_neg_iff`, `ODE.IsRapidlyOscillating.smul`.
- Nonpositive-coefficient rapid oscillation: `ODE.hasOscillationSpeedThreshold_of_nonpos`, `ODE.isRapidlyOscillating_of_nonpos`, `ODE.isRapidlyOscillating_sSup_of_nonpos`.
- Constant-$2$ stability criterion: `ODE.rapid_oscillation_contraction`, `ODE.bounded_of_isRapidlyOscillating`, `ODE.tendsto_zero_of_isRapidlyOscillating`.
- Active, boundary, and negative witnesses: `ODE.rapidSawtoothDecaySol`, `ODE.rapidSawtoothDecaySol_def`, `ODE.rapidSawtoothDecaySol_apply`, `ODE.rapidSawtoothDecayCoeff`, `ODE.rapidSawtoothDecayCoeff_def`, `ODE.rapidSawtoothDecayCoeff_apply`, `ODE.rapidSawtoothDecayDelay`, `ODE.rapidSawtoothDecayDelay_def`, `ODE.rapidSawtoothDecayDelay_apply`, `ODE.abs_rapidSawtoothDecayCoeff`, `ODE.locallyIntegrableOn_rapidSawtoothDecayCoeff`, `ODE.isAdmissibleDelay_rapidSawtoothDecayDelay`, `ODE.isLocallyACOnIci_rapidSawtoothDecaySol`, `ODE.isLinearDelaySolOn_rapidSawtoothDecaySol`, `ODE.isRapidlyOscillating_rapidSawtoothDecaySol`, `ODE.tendsto_rapidSawtoothDecaySol_atTop`, `ODE.rapidSawtoothPeriodicSol`, `ODE.rapidSawtoothPeriodicSol_def`, `ODE.rapidSawtoothPeriodicSol_apply`, `ODE.rapidSawtoothPeriodicCoeff`, `ODE.rapidSawtoothPeriodicCoeff_def`, `ODE.rapidSawtoothPeriodicCoeff_apply`, `ODE.rapidSawtoothPeriodicDelay`, `ODE.rapidSawtoothPeriodicDelay_def`, `ODE.rapidSawtoothPeriodicDelay_apply`, `ODE.abs_rapidSawtoothPeriodicCoeff`, `ODE.locallyIntegrableOn_rapidSawtoothPeriodicCoeff`, `ODE.isAdmissibleDelay_rapidSawtoothPeriodicDelay`, `ODE.isLocallyACOnIci_rapidSawtoothPeriodicSol`, `ODE.isLinearDelaySolOn_rapidSawtoothPeriodicSol`, `ODE.isRapidlyOscillating_rapidSawtoothPeriodicSol`, `ODE.not_tendsto_rapidSawtoothPeriodicSol_atTop`, `ODE.not_isRapidlyOscillating_sin`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Stoffer 2007](https://doi.org/10.1007/s10884-006-9068-4), *Delay Equations with Rapidly Oscillating Stable Periodic Solutions*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Lillo 1969](https://doi.org/10.1016/0022-0396(69)90114-4), *Oscillatory solutions of the equation y′(x) = m(x)y(x − n(x))*


### Measurable $3/2$-Stability and Nonoscillatory Convergence

`PaperLib.Analysis.DelayDifferential.ThreeHalvesStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/ThreeHalvesStability.lean) · 52 public theorems · 2 definitions · 1,474 lines

This module establishes the measurable $3/2$-stability criterion and nonoscillatory convergence theory for first-order linear delay differential equations $x'(t) + c(t) x(\tau(t)) = 0$ on half-lines $[t_0, \infty)$ with locally integrable nonnegative coefficient $c \ge 0$ and admissible measurable delay $\tau$.

**Main declarations**

- Delay-iterate and guarded `sSup` integral helpers: `ODE.tauMin_iterate_two_le_self`, `ODE.le_of_le_tauMin_iterate_two`, `ODE.tauMin_le_of_hasDelayThreshold`, `ODE.integral_tau_nonneg`, `ODE.integral_tau_abs_eq`, `ODE.image_integral_tau_abs_eq`, `ODE.integral_tau_le_sSup`, `ODE.nonneg_sSup_integral_tau`, `ODE.sSup_integral_tau_le`, `ODE.tendsto_integral_Ici_shift`.
- Measurable $3/2$-stability criterion for oscillatory solutions: `ODE.threeHalves_contraction_of_le`, `ODE.threeHalves_contraction`, `ODE.threeHalves_contraction_abs`, `ODE.threeHalves_bounded_of_le`, `ODE.threeHalves_bounded`, `ODE.threeHalves_tendsto_zero_of_lt`, `ODE.threeHalves_tendsto_zero`, `ODE.threeHalves_tendsto_zero_abs`.
- Nonoscillatory monotonicity and divergence-to-zero criterion: `ODE.antitoneOn_tendsto_of_eventually_pos`, `ODE.monotoneOn_tendsto_of_eventually_neg`, `ODE.eventually_monotone_tendsto_of_not_isOscillatory`, `ODE.tendsto_zero_of_not_isOscillatory`, `ODE.tendsto_zero_of_threeHalves_lt`, `ODE.tendsto_zero_of_sSup_threeHalves_lt`, `ODE.tendsto_zero_of_sSup_abs_threeHalves_lt`.
- Active and sharpness witnesses: `ODE.hasDelayThreshold_sub_one`, `ODE.isLinearDelaySolOn_sub_one_tendsto_zero`, `ODE.isLinearDelaySolOn_exp_exp_neg`, `ODE.not_isOscillatory_exp_exp_neg`, `ODE.tendsto_integral_exp_neg`, `ODE.tendsto_exp_exp_neg_ne_zero`, `ODE.myshkisThreeHalvesSol`, `ODE.myshkisThreeHalvesSol_def`, `ODE.myshkisThreeHalvesSol_apply`, `ODE.myshkisThreeHalvesDelay`, `ODE.myshkisThreeHalvesDelay_def`, `ODE.myshkisThreeHalvesDelay_apply`, `ODE.myshkisThreeHalvesSol_of_mem_left`, `ODE.myshkisThreeHalvesSol_of_mem_right`, `ODE.myshkisThreeHalvesSol_add_five_halves`, `ODE.myshkisThreeHalvesSol_add_five`, `ODE.myshkisThreeHalvesSol_abs_le_one`, `ODE.continuous_myshkisThreeHalvesSol`, `ODE.isLocallyACOnIci_myshkisThreeHalvesSol`, `ODE.isOscillatory_myshkisThreeHalvesSol`, `ODE.not_tendsto_zero_myshkisThreeHalvesSol`, `ODE.myshkisThreeHalvesDelay_add_five_halves`, `ODE.monotone_myshkisThreeHalvesDelay`, `ODE.tauMin_myshkisThreeHalvesDelay`, `ODE.isAdmissibleDelay_myshkisThreeHalvesDelay`, `ODE.hasDelayThreshold_myshkisThreeHalvesDelay`, `ODE.isLinearDelaySolOn_myshkisThreeHalvesSol`, `ODE.integral_myshkisThreeHalvesDelay_le`, `ODE.sSup_integral_myshkisThreeHalvesDelay`.

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*; [Yorke 1970](https://doi.org/10.1016/0022-0396(70)90132-4), *Asymptotic stability for one dimensional differential-delay equations*; [Philos 1998](https://doi.org/10.1017/s0308210500027372), *Asymptotic behaviour, nonoscillation and stability in periodic first-order linear delay differential equations*


### $3$-Periodic Trapezoid Witness for Delay Differential Equations

`PaperLib.Analysis.DelayDifferential.TrapezoidWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DelayDifferential/TrapezoidWitness.lean) · 18 public theorems · 3 definitions · 602 lines

Explicit $3$-periodic trapezoid solution $\check{x}_2$, sign-changing coefficient $\check{c}_2$, and delay $\check{\tau}_2$ showing that the rapid-oscillation threshold $\ell < 2$ and $\ell < \Lambda(s)$ cannot be relaxed even under uniform two-step lag and $L^1$ mass bounds.

**Main declarations**

- `ODE.trapezoidPeriodicSol`, `ODE.trapezoidPeriodicSol_def`, `ODE.trapezoidPeriodicSol_apply`
- `ODE.trapezoidPeriodicCoeff`, `ODE.trapezoidPeriodicCoeff_def`, `ODE.trapezoidPeriodicCoeff_apply`, `ODE.abs_trapezoidPeriodicCoeff_le_one`, `ODE.locallyIntegrableOn_trapezoidPeriodicCoeff`
- `ODE.trapezoidPeriodicDelay`, `ODE.trapezoidPeriodicDelay_def`, `ODE.trapezoidPeriodicDelay_apply`, `ODE.monotone_trapezoidPeriodicDelay`, `ODE.tauMin_trapezoidPeriodicDelay`, `ODE.isAdmissibleDelay_trapezoidPeriodicDelay`, `ODE.hasDelayThreshold_trapezoidPeriodicDelay`, `ODE.sSup_integral_trapezoidPeriodicDelay`, `ODE.trapezoidPeriodicDelay_uniform_bounds`
- `ODE.isLinearDelaySolOn_trapezoidPeriodicSol`, `ODE.isRapidlyOscillating_trapezoidPeriodicSol`, `ODE.not_tendsto_zero_trapezoidPeriodicSol`, `ODE.not_exp_decay_trapezoidPeriodicSol`

**Sources**: [Hale & Verduyn Lunel 1993](https://doi.org/10.1007/978-1-4612-4342-7), *Introduction to Functional Differential Equations*; [Györi & Ladas 1991](https://doi.org/10.1093/oso/9780198535829.001.0001), *Oscillation Theory of Delay Differential Equations*; [Stoffer 2007](https://doi.org/10.1007/s10884-006-9068-4), *Delay Equations with Rapidly Oscillating Stable Periodic Solutions*; [Lillo 1969](https://doi.org/10.1016/0022-0396(69)90114-4), *Oscillatory solutions of the equation y′(x) = m(x)y(x − n(x))*; [Yoneyama 1987](https://doi.org/10.1016/0022-247x(87)90171-5), *On the 3/2 stability theorem for one-dimensional delay-differential equations*


