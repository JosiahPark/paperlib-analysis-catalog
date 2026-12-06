# Microlocal

Area `PaperLib.Analysis.Microlocal` of DeepMind's PaperLib: 25 modules, 1,037 public theorems, 174 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConormalDistribution` | 85 | Conormal and Paired Conormal Distributions |
| `ConormalSymbol` | 124 | One-Dimensional Polyhomogeneous Conormal Symbols and Stationary Phase |
| `ConormalWaveCalculus` | 26 | Transversal Conormal Geometry, Forward Null Cones, and Oscillatory Pairing |
| `CurvedSaddle` | 26 | Curved Two-Dimensional Hyperbolic-Saddle and Coupled Convolution Stationary Phase |
| `EllipticRegularity` | 40 | Differential Microlocality, Characteristic Sets, and Constant-Coefficient Elliptic Regularity |
| `KernelRelation` | 78 | Schwartz Kernels and Hörmander's Twisted Wave Front Relation |
| `ManifoldDistributions` | 94 | Distributions, Singular Support, and Wavefront Sets on Smooth Manifolds |
| `ManifoldWaveFront` | 26 | Cotangent Cones, Open-Cone Closure Transfer, and Residual Wavefront Calculus |
| `MoyalPolynomial` | 28 | Moyal star product and Weyl quantization on bivariate polynomials |
| `NonstationaryPhase` | 58 | Multidimensional Non-Stationary Phase and WKB Lagrangian Localization |
| `PhaseSpaceMetric` | 39 | Scale-Dependent Phase-Space Metrics, Thickenings, Lattices, and Rapid Decay |
| `Pseudolocal` | 121 | Pseudolocal, Microlocal, and Hypoelliptic Operators and Schwartz Kernels |
| `Pullback/Basic` | 26 | Normal Sets, Cotangent Pullbacks, Parametric Non-Stationary Phase, and Regularization Bridge |
| `Pullback/Hormander` | 13 | Hörmander's Distributional Pullback |
| `Pullback/WaveFrontSet` | 2 | Wavefront Set and Identity Functoriality of Hörmander's Distributional Pullback |
| `QuadraticStationaryPhase` | 16 | Split-Signature Quadratic Stationary Phase on Finite-Dimensional Inner Product Spaces |
| `RescaledFBITransform` | 40 | Rescaled FBI Transform and Coherent-State Inversion |
| `RuzhanskySugimoto/Adjoint` | 5 | Parameterized Adjoint FIOs, Kohn–Nirenberg Identity Base Case, and Zero-Phase Sharpness |
| `RuzhanskySugimoto/Basic` | 22 | Oscillatory FIO Slice, Quantitative Integration by Parts, and Slice Decay |
| `RuzhanskySugimoto/CotlarStein` | 7 | Cotlar–Stein Almost-Orthogonality and Ruzhansky–Sugimoto Global $L^2$-Boundedness |
| `SingularSupport` | 35 | Smooth Local Representations, Singular Support, and Wavefront Projection |
| `SphereStationaryPhase` | 13 | Lambert Cap Stationary and Non-Stationary Phase on Unit Spheres |
| `TauQuantization` | 56 | Interpolated `τ`-Quantization, Jordan–Weyl Symmetrization, and Left-Symbol Reduction |
| `VariableElliptic` | 37 | Variable-Coefficient Differential Operators and Non-Characteristic Microlocal Regularity |
| `WeylCalculus` | 20 | Weyl Calculus: Sobolev Boundedness, Asymptotic Expansion, and `L²` Adjoint Symmetry |

### Conormal and Paired Conormal Distributions

`PaperLib.Analysis.Microlocal.ConormalDistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/ConormalDistribution.lean) · 85 public theorems · 19 definitions · 1,472 lines

Let `Ω` be an open subset of a finite-dimensional real inner product space `E`. Following Hörmander (*The Analysis of Linear Partial Differential Operators III*, §18.2) and Melrose–Uhlmann (*Comm. Pure Appl. Math.* 32 (1979), 483–519), this file develops the intrinsic geometry, symbol classes, distributional spaces, and invariant oscillatory-testing principal symbol calculus of conormal distributions $I^m(N^*Y)$ and paired conormal distributions $I^{p, l}(N^*Y_0, N^*Y_1)$.

**Main declarations**

- `PaperLib.Microlocal.conormalBundleOn`: the punctured conormal bundle $N^*Y \cap (T^*\Omega \setminus 0)$ defined intrinsically via smooth curve tangents along $Y$.
- `PaperLib.Microlocal.IsSubmanifoldChartAt`, `PaperLib.Microlocal.IsCleanSubmanifold`, `PaperLib.Microlocal.IsPairedSubmanifoldChartAt`, `PaperLib.Microlocal.IsCleanPairedSubmanifold`: local smooth single and nested submanifold-straightening charts, instantiated on singletons $\{x_0\}$, affine subspaces $x_0 + W$, and point-in-affine-subspace pairs $(\{x_0\}, x_0 + W_1)$.
- `PaperLib.Microlocal.conormalSymbolOrder`, `PaperLib.Microlocal.IsConormalAmplitude`: Hörmander's symbol order $m + \frac{r+k}{4} - \frac{k}{2}$ and amplitude class $S^{m + n/4 - (n-r)/2}(\mathbb{R}^r \times \mathbb{R}^k)$, with vector-space closure, order monotonicity, constant-amplitude membership at critical order $n/4$, and `TauCeti.HomogeneousSymbol` cutoff bridge.
- `PaperLib.Microlocal.pairedSymbolOrders`, `PaperLib.Microlocal.IsPairedConormalAmplitude`: Melrose–Uhlmann's bi-orders $(M, M') = (p - \frac{n}{4} + \frac{k_1}{2} + \frac{d}{2}, l - \frac{k_1}{2})$ and product-type symbol class $S^{M, M'}(\mathbb{R}^d \times \mathbb{R}^{k_2} \times \mathbb{R}^{k_1})$.
- `PaperLib.Microlocal.IsLocalConormalPiece`, `PaperLib.Microlocal.MemConormalDist`: conormal distributions $T \in I^m(N^*Y)$ on $\Omega$.
- `PaperLib.Microlocal.IsLocalPairedPiece`, `PaperLib.Microlocal.MemPairedConormalDist`, `PaperLib.Microlocal.MemPrototypePairedConormalDist`: paired conormal distributions $T \in I^{p, l}(N^*Y_0, N^*Y_1)$ and prototype class $I^p(N^*Y_0, N^*Y_1) := I^{p, -1/2}(N^*Y_0, N^*Y_1)$ ($d = 0, k_1 = 1, k_2 = \dim E - 1$).
- `PaperLib.Microlocal.conormalTestingExponent`, `PaperLib.Microlocal.IsTransversalPhaseAt`, `PaperLib.Microlocal.HasConormalPrincipalSymbolWithPhase`, `PaperLib.Microlocal.HasConormalPrincipalSymbolAt`: Hörmander's invariant oscillatory-testing principal symbol relation at $(z, \zeta) \in N^*Y$ with asymptotic exponent $-m + \frac{\dim E}{4}$, linearity, uniqueness, quantitative stability bound, Dirac delta base case, and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Invariant oscillatory-testing principal symbol calculus and paired conormal inclusion properties. (85 declarations; Melrose & Uhlmann 1979; Hörmander 1971; Greenleaf & Uhlmann 1993; Phong & Stein 1994)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Melrose & Uhlmann 1979](https://doi.org/10.1002/cpa.3160320403), *Lagrangian Intersection and the Cauchy Problem*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Greenleaf & Uhlmann 1993](https://doi.org/10.1007/bf02096882), *Recovering singularities of a potential from singularities of scattering data*; [Phong & Stein 1994](https://doi.org/10.2307/2118622), *Models of Degenerate Fourier Integral Operators and Radon Transforms*


### One-Dimensional Polyhomogeneous Conormal Symbols and Stationary Phase

`PaperLib.Analysis.Microlocal.ConormalSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/ConormalSymbol.lean) · 124 public theorems · 12 definitions · 1,484 lines

Domain-agnostic 1D conormal microlocal analysis on an arbitrary parameter space `X`: homogeneous, smooth Hörmander, and smooth-remainder polyhomogeneous symbols $S^m_{\mathrm{phg}}(X; \mathbb{R})$ with asymptotic term uniqueness, principal symbols, Cauchy-product algebra, frequency dilation, sign-branch folding, and smooth inverse-composition expansions; punctured 1D conormal bundles and bilateral oscillatory parity folding; exact Fourier reduction and arbitrary-order smooth stationary phase for the 2D hyperbolic saddle $\Phi(u, v) = u v$ on Schwartz space; Banach-valued causal ray FTC, Duhamel variation of constants, and non-vacuity / Gaussian witnesses.

**Main declarations**

- `Microlocal.IsHomogeneous1D`, `Microlocal.IsSymbolOrder1D`, `Microlocal.IsSmoothSymbol1D`, `Microlocal.IsSmoothSymbol1D.mul`, `Microlocal.IsSmoothSymbol1D.comp_mul_left`, `Microlocal.isSmoothSymbol1D_of_isHomogeneous1D`, `Microlocal.isSmoothSymbol1D_rpow_abs`, `Microlocal.isSmoothSymbol1D_rpow_one_add_abs`, `Microlocal.isSmoothSymbol1D_zpow`
- `Microlocal.HasPolyhomogeneousExpansion`, `Microlocal.IsPolyhomogeneous1D`, `Microlocal.principalSymbol`, `Microlocal.HasPolyhomogeneousExpansion.pullback`, `Microlocal.IsPolyhomogeneous1D.pullback`, `Microlocal.HasPolyhomogeneousExpansion.unique_terms`, `Microlocal.HasPolyhomogeneousExpansion.tendsto_principalSymbol`, `Microlocal.HasPolyhomogeneousExpansion.mul`, `Microlocal.HasPolyhomogeneousExpansion.comp_mul_left`, `Microlocal.isSmoothSymbol1D_comp_inv_of_vanish`, `Microlocal.hasPolyhomogeneousExpansion_comp_inv`, `Microlocal.hasPolyhomogeneousExpansion_comp_inv_param`
- `Microlocal.conormalBundle`, `Microlocal.IsAntipodalPair`, `Microlocal.oscillatoryKernel`, `Microlocal.parityFoldSymbol`, `Microlocal.oscillatory_parity_fold`, `Microlocal.HasPolyhomogeneousExpansion.parityFoldSymbol`
- `Microlocal.hyperbolicSaddleIntegral`, `Microlocal.hyperbolicSaddleTerm`, `Microlocal.hyperbolicSaddleIntegral_eq_fourier_scale`, `Microlocal.hasDerivAt_and_contDiffOn_integral_of_dominated`, `Microlocal.hasPolyhomogeneousExpansion_hyperbolicSaddleIntegral`, `Microlocal.principalSymbol_hyperbolicSaddleIntegral`
- `Microlocal.eval_zero_eq_neg_integral_of_causal`, `Microlocal.eval_zero_eq_neg_integral_Ioi_of_causal`, `Microlocal.duhamel_variation_of_constants`, `Microlocal.not_isSymbolOrder1D_exp_abs`, `Microlocal.isSymbolOrder1D_exp_I_sq_and_not_isSmoothSymbol1D`, `Microlocal.exists_isPolyhomogeneous1D_and_not`, `Microlocal.hyperbolicSaddleIntegral_gaussian_principal`

**Literature-linked results**

- *theorem, close match* — Asymptotic symbol uniqueness, Cauchy-product algebra, parity folding, and hyperbolic-saddle stationary phase asymptotics. (124 declarations; Erdélyi 1955; Olver 1974; Fedoryuk 1971; Fujiwara 1991)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Grigis & Sjöstrand 1994](https://doi.org/10.1017/cbo9780511721441), *Microlocal Analysis for Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Olver 1974](https://doi.org/10.1137/0505003), *Error Bounds for Stationary Phase Approximations*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Fedoryuk 1971](https://doi.org/10.1070/rm1971v026n01abeh003813), *The stationary phase method and pseudodifferential operators*; [Fujiwara 1991](https://doi.org/10.1017/s0027763000003780), *The stationary phase method with an estimate of the remainder term on a space of large dimension*


### Transversal Conormal Geometry, Forward Null Cones, and Oscillatory Pairing

`PaperLib.Analysis.Microlocal.ConormalWaveCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/ConormalWaveCalculus.lean) · 26 public theorems · 7 definitions · 1,014 lines

This module extends `PaperLib.Analysis.Microlocal.ConormalDistribution` and `PaperLib.Analysis.Wave.SemilinearWellPosedness` with transversal conormal geometry, forward light-cone submanifold charts, Sobolev-to-distribution oscillatory pairing estimates, and critical-order sharpness lemmas:

1. **Transversal Clean Submanifolds and Paired Bi-Order Matching (standard Lean axioms only)**: `PaperLib.Microlocal.AreTransversalSubmanifolds`, symmetry, conormal-sum inclusion into `PaperLib.Microlocal.conormalBundleOn Ω (Y₁ ∩ Y₂)`, exact matching of Melrose–Uhlmann paired bi-orders `pairedSymbolOrders (r₁ + r₂ - n) (n - r₁) (n - r₂) m₁ (m₂ + n / 4)` with `(conormalSymbolOrder r₁ (n - r₁) m₁, conormalSymbolOrder r₂ (n - r₂) m₂)`, orthogonal hyperplane base case, self-intersection non-transversality, and constant-symbol sharpness excluding `l = -1 / 2` on `ℝ²`.
2. **Spacetime Open Cylinders, Forward Null Cone Submanifold, and Interior Morrey / `L²` Pairing Bounds (standard Lean axioms only)**: `PaperLib.Microlocal.slabOpens`, `PaperLib.Microlocal.obsCylinderOpens`, `PaperLib.Microlocal.innerObsCylinderOpens`, `PaperLib.Microlocal.forwardConeAmbientOpens`, `PaperLib.Microlocal.forwardNullConeSet` with standard Lean axioms smooth straightening chart (`PaperLib.Microlocal.isCleanSubmanifold_forwardNullConeSet`) and null-ray conormal membership (`PaperLib.Microlocal.mem_conormalBundleOn_forwardNullConeSet`), distributional lift `PaperLib.Microlocal.SpacetimeSobolev.toComplexDist`, interior spatial-ball Morrey `L^∞` estimate `PaperLib.Microlocal.exists_interior_morrey_bound_spatialBallOpens`, `L^∞ × L¹` and `L² × L²` oscillatory pairing bounds, and the dispersion phase-shift limit `PaperLib.Microlocal.tendsto_dispersion_phase_shift_half` alongside the `H^s(Spacetime3)` critical-order divergence `PaperLib.Microlocal.not_integrableOn_spacetime_conic_hs_at_critical`.

**Main declarations**

- `PaperLib.Microlocal.AreTransversalSubmanifolds`, `PaperLib.Microlocal.add_mem_conormalBundleOn_inter`, `PaperLib.Microlocal.pairedSymbolOrders_transversal`, `PaperLib.Microlocal.areTransversalSubmanifolds_orthogonal_hyperplanes`, `PaperLib.Microlocal.not_areTransversalSubmanifolds_self`, `PaperLib.Microlocal.isPairedConormalAmplitude_const_half`, `PaperLib.Microlocal.not_isPairedConormalAmplitude_const_neg_half`
- `PaperLib.Microlocal.slabOpens`, `PaperLib.Microlocal.obsCylinderOpens`, `PaperLib.Microlocal.innerObsCylinderOpens`, `PaperLib.Microlocal.forwardConeAmbientOpens`, `PaperLib.Microlocal.forwardNullConeSet`, `PaperLib.Microlocal.finrank_spacetime3`, `PaperLib.Microlocal.isCleanSubmanifold_forwardNullConeSet`, `PaperLib.Microlocal.mem_conormalBundleOn_forwardNullConeSet`
- `PaperLib.Microlocal.SpacetimeSobolev.toComplexDist`, `PaperLib.Microlocal.exists_interior_morrey_bound_spatialBallOpens`, `PaperLib.Microlocal.norm_complexPairing_toComplexDist_phaseCutoff_le_of_tsupport`, `PaperLib.Microlocal.norm_sq_complexPairing_toComplexDist_phaseCutoff_le`, `PaperLib.Microlocal.tendsto_dispersion_phase_shift_half`, `PaperLib.Microlocal.not_integrableOn_spacetime_conic_hs_at_critical`

**Literature-linked results**

- *theorem, close match* — Transversality symmetry, light-cone geometry, and Sobolev oscillatory pairing estimates under standard Lean axioms. (26 declarations; Melrose & Uhlmann 1979; Greenleaf & Uhlmann 1993)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Melrose & Uhlmann 1979](https://doi.org/10.1002/cpa.3160320403), *Lagrangian Intersection and the Cauchy Problem*; [Greenleaf & Uhlmann 1993](https://doi.org/10.1007/bf02096882), *Recovering singularities of a potential from singularities of scattering data*


### Curved Two-Dimensional Hyperbolic-Saddle and Coupled Convolution Stationary Phase

`PaperLib.Analysis.Microlocal.CurvedSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/CurvedSaddle.lean) · 26 public theorems · 6 definitions · 1,477 lines

Two-dimensional stationary-phase expansions for curved semi-linear hyperbolic phases $\Phi(s, \mu) = \mu s - \psi(s)$ and coupled frequency-rescaled convolutions, all with full smooth Hörmander remainders `IsSmoothSymbol1D`.

**Main declarations**

- `Microlocal.schwartzOfCompactSupport`, `Microlocal.contDiff_mul_of_tsupport_subset`, `Microlocal.phaseQuotient`, `Microlocal.phaseQuadRem`, `Microlocal.contDiffOn_integral_mul_scale`, `Microlocal.contDiffOn_phaseQuotient`, `Microlocal.contDiffOn_phaseQuadRem`
- `Microlocal.curvedSaddleIntegral`, `Microlocal.curvedSaddleIntegral_eq_fourier_scale`, `Microlocal.hasPolyhomogeneousExpansion_curvedSaddleIntegral`, `Microlocal.isPolyhomogeneous1D_curvedSaddleIntegral`, `Microlocal.principalSymbol_curvedSaddleIntegral`
- `Microlocal.schwartzDivOfNotMemTsupport`, `Microlocal.tendsto_curvedSaddleIntegral_div_add_I`
- `Microlocal.coupledSaddleIntegral`, `Microlocal.coupledSaddleIntegral_eq_shifted_conv`, `Microlocal.isSmoothSymbol1D_coupledSaddleIntegral`, `Microlocal.hasPolyhomogeneousExpansion_coupledSaddleIntegral`, `Microlocal.isPolyhomogeneous1D_coupledSaddleIntegral`, `Microlocal.principalSymbol_coupledSaddleIntegral`
- `Microlocal.curvedSaddleIntegral_quadratic_principal`, `Microlocal.coupledSaddleIntegral_gaussian_principal`

**Literature-linked results**

- *theorem, close match* — 2D curved hyperbolic-saddle stationary phase expansions and coupled convolution estimates with smooth Hormander remainders. (26 declarations; Erdélyi 1955; Olver 1974; Fedoryuk 1971; Fujiwara 1991)

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Olver 1974](https://doi.org/10.1137/0505003), *Error Bounds for Stationary Phase Approximations*; [Fujiwara 1991](https://doi.org/10.1017/s0027763000003780), *The stationary phase method with an estimate of the remainder term on a space of large dimension*; [Fedoryuk 1971](https://doi.org/10.1070/rm1971v026n01abeh003813), *The stationary phase method and pseudodifferential operators*


### Differential Microlocality, Characteristic Sets, and Constant-Coefficient Elliptic Regularity

`PaperLib.Analysis.Microlocal.EllipticRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/EllipticRegularity.lean) · 40 public theorems · 7 definitions · 899 lines

Localized Fourier derivative expansions along directional and iterated directional derivatives, microlocality and pseudolocality of variable-coefficient linear partial differential operators on `𝓓'(Ω, ℂ)`, characteristic sets and ellipticity of constant-coefficient differential operators of arbitrary formal order, and Hörmander's microlocal elliptic regularity theorem `WF(T) ⊆ WF(P(D) T) ∪ Char_m(P, Ω)` together with Laplacian ellipticity and planar characteristic sharpness witnesses.

**Main declarations**

- `Distribution.localFourier_lineDerivOp`, `Distribution.exists_localFourier_iteratedLineDerivOp`: first-order and iterated localized Fourier derivative expansions.
- `Distribution.IsMicrolocallySmoothAt.lineDerivOp`, `Distribution.waveFrontSet_lineDerivOp_subset`, `Distribution.waveFrontSet_iteratedLineDerivOp_subset`, `Distribution.waveFrontSet_smulLeftOnCLM_subset`, `Distribution.waveFrontSet_sum_smulLeftOnCLM_iteratedLineDerivOp_subset`, `Distribution.singularSupport_sum_smulLeftOnCLM_iteratedLineDerivOp_subset`: microlocality and pseudolocality of linear partial differential operators.
- `Distribution.constDiffOp`, `Distribution.constDiffSymbol`, `Distribution.constDiffPrincipalSymbol`, `Distribution.continuous_constDiffPrincipalSymbol`, `Distribution.constDiffPrincipalSymbol_smul`, `Distribution.constDiffCharSet`, `Distribution.smul_mem_constDiffCharSet_iff`, `Distribution.isOpen_diff_constDiffCharSet`, `Distribution.IsConstDiffElliptic`: constant-coefficient differential operators, principal symbols, conic/topological characteristic set properties, and ellipticity.
- `Distribution.waveFrontSet_subset_constDiffOp_union_charSet`, `Distribution.waveFrontSet_constDiffOp_eq`, `Distribution.singularSupport_constDiffOp_eq`, `Distribution.IsSmoothNear.of_constDiffOp`, `Distribution.IsSmoothNear.of_hasSmoothRepOn_constDiffOp`: Hörmander's microlocal elliptic regularity and hypoellipticity theorems.
- `Distribution.constDiffPrincipalSymbol_laplacian`, `Distribution.isConstDiffElliptic_laplacian`, `Distribution.waveFrontSet_laplacian_delta`, `Distribution.constDiffCharSet_lineDeriv_e0`, `Distribution.constDiffCharSet_lineDeriv_e0_nonempty`, `Distribution.not_isConstDiffElliptic_lineDeriv_e0`, `Distribution.lineDeriv_e0_surface_eq_zero`, `Distribution.waveFrontSet_lineDeriv_e0_surface_eq_empty`, `Distribution.waveFrontSet_surface_e0`, `Distribution.waveFrontSet_surface_e0_nonempty`: Laplacian and characteristic sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Localized Fourier derivative decay, differential microlocality, and Hormander microlocal elliptic regularity WF(T) &lt;= WF(P(D) T) U Char_m(P). (40 declarations; Hörmander 1967; Kohn & Nirenberg 1965; Beals & Fefferman 1974)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2005](https://doi.org/10.1007/b138375), *The Analysis of Linear Partial Differential Operators II*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Beals & Fefferman 1974](https://doi.org/10.1002/cpa.3160270102), *Spatially inhomogeneous pseudodifferential operators, I*


### Schwartz Kernels and Hörmander's Twisted Wave Front Relation

`PaperLib.Analysis.Microlocal.KernelRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/KernelRelation.lean) · 78 public theorems · 13 definitions · 1,174 lines

Let $\Omega \subseteq E$ and $O \subseteq D$ be open subsets of finite-dimensional real inner product spaces, and let $W \subseteq \mathrm{WithLp}\;2\;(E \times D)$ be their $L^2$-product open domain $\{p \mid p.\mathrm{fst} \in \Omega \land p.\mathrm{snd} \in O\}$. This module formalizes:

1. **Schwartz kernels of linear operators** (Hörmander I, §5.2): the complex-bilinear tensor test pairing $\varphi \otimes \psi \in \mathcal{D}(W, \mathbb{C})$, the canonical induced operator `Distribution.kernelOperator` mapping $\mathcal{D}(O, \mathbb{C}) \to_{\mathbb{C}} \mathcal{D}'(\Omega, \mathbb{C})$, the predicate `Distribution.IsSchwartzKernel` relating a distribution $K \in \mathcal{D}'(W, \mathbb{C})$ to an operator $A : \mathcal{D}(O, \mathbb{C}) \to \mathcal{D}'(\Omega, \mathbb{C})$, uniqueness of the Schwartz kernel by density of tensor products (`TestFunction.ext_prodSMulCLM`), and closure under vector-space operations.
2. **Hörmander's twisted wave front relation** $\mathrm{WF}'(K)$ and its endpoint projections $\mathrm{WF}'_X(K)$, $\mathrm{WF}'_Y(K)$ (Hörmander I, (8.2.12)–(8.2.13)): $$((x, \xi), (y, \eta)) \in \mathrm{WF}'(K) \iff ((x, y), (\xi, -\eta)) \in \mathrm{WF}(K),$$ together with conic invariance, support projection bounds, and subadditivity.
3. **Canonical benchmark kernels and exact $\mathrm{WF}'(K)$ computations**:
- **Rank-one tensor-product operators** $\psi \mapsto \langle S, \psi \rangle T$, with kernel $T \otimes S$ and microlocal bounds $\mathrm{WF}'_X(T \otimes S) \subseteq \mathrm{WF}(T)$ and $\mathrm{WF}'_Y(T \otimes S) \subseteq \{(y, \eta) \mid (y, -\eta) \in \mathrm{WF}(S)\}$;
- **The identity inclusion** $\psi \mapsto T_\psi$ on $\Omega$, with diagonal surface kernel $K_{\mathrm{id}}$, exact conormal wave front set $\mathrm{WF}(K_{\mathrm{id}}) = \{((x, x), (\xi, -\xi)) \mid x \in \Omega,\; \xi \neq 0\}$, exact cotangent identity relation $\mathrm{WF}'(K_{\mathrm{id}}) = \{((x, \xi), (x, \xi)) \mid x \in \Omega,\; \xi \neq 0\}$, and vanishing boundary projections $\mathrm{WF}'_X(K_{\mathrm{id}}) = \emptyset = \mathrm{WF}'_Y(K_{\mathrm{id}})$;
- **Smooth integral operators** $(A\psi)(x) = \int_O k(x, y)\psi(y)\,dy$ for $k \in C^\infty(W, \mathbb{C})$, with kernel $T_k$, $\mathrm{WF}'(T_k) = \emptyset$, and smooth outputs $\mathrm{WF}(A\psi) = \emptyset$.

**Main declarations**

- `TopologicalSpace.Opens.prodLp`: the $L^2$-product open set in `WithLp 2 (E × D)` over `Ω` and `O`.
- `TestFunction.prodLpMul`: the tensor-product test function $(x, y) \mapsto \varphi(x)\psi(y)$ in $\mathcal{D}(W, \mathbb{C})$.
- `Distribution.kernelOperator`: the $\mathbb{C}$-linear operator $\mathcal{D}(O, \mathbb{C}) \to_{\mathbb{C}} \mathcal{D}'(\Omega, \mathbb{C})$ induced by a distribution $K \in \mathcal{D}'(W, \mathbb{C})$.
- `Distribution.IsSchwartzKernel`, `Distribution.IsSchwartzKernel.unique`: Schwartz kernel relation and uniqueness of the Schwartz kernel.
- `Distribution.twistedWaveFrontRelation`, `Distribution.leftWaveFrontProjection`, `Distribution.rightWaveFrontProjection`: Hörmander's $\mathrm{WF}'(K)$, $\mathrm{WF}'_X(K)$, and $\mathrm{WF}'_Y(K)$.
- `Distribution.isSchwartzKernel_tensorProduct`, `Distribution.twistedWaveFrontRelation_tensorProduct_subset`, `Distribution.leftWaveFrontProjection_tensorProduct_subset`, `Distribution.rightWaveFrontProjection_tensorProduct_subset`: rank-one tensor-product kernel and its twisted wave front bounds.
- `Distribution.identityKernel`, `Distribution.isSchwartzKernel_identityKernel`, `Distribution.waveFrontSet_identityKernel`, `Distribution.twistedWaveFrontRelation_identityKernel`, `Distribution.leftWaveFrontProjection_identityKernel`, `Distribution.rightWaveFrontProjection_identityKernel`: diagonal identity kernel and its exact cotangent relation.
- `Distribution.smoothIntegralOp`, `Distribution.isSchwartzKernel_ofFun_smooth`, `Distribution.twistedWaveFrontRelation_ofFun_eq_empty`, `Distribution.waveFrontSet_smoothIntegralOp_eq_empty`: smoothing integral operators.

**Literature-linked results**

- *theorem, close match* — Twisted wave front composition calculus for Schwartz kernels and smoothness transfer across compactly supported test spaces. (78 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Córdoba & Fefferman 1978)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Córdoba & Fefferman 1978](https://doi.org/10.1080/03605307808820083), *Wave packets and fourier integral operators*


### Distributions, Singular Support, and Wavefront Sets on Smooth Manifolds

`PaperLib.Analysis.Microlocal.ManifoldDistributions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/ManifoldDistributions.lean) · 94 public theorems · 17 definitions · 1,440 lines

This module develops a chart-based theory of complex-valued distributions on smooth boundaryless finite-dimensional Hausdorff manifolds `M` modeled on `I : ModelWithCorners ℝ E H`, built directly upon `Distribution` (`𝓓'(Ω, ℂ)`), `Distribution.singularSupport`, `Distribution.waveFrontSet`, and `TauCeti.CotangentBundle I M`:

1. **Chart test-function transport and smooth compactly supported test functions**:
- `Microlocal.chartTargetOpens I α`: the open target `(extChartAt I α).target : Opens E`.
- `Microlocal.chartPushforwardTest α φ`: extension by zero of `φ ∘ extChartAt I α` from `(extChartAt I α).source` to `M`, proved smooth and compactly supported when `[T2Space M]`.
- `Microlocal.ManifoldTestFun I M`: bundled smooth compactly supported complex-valued test functions on `M`, with `AddCommGroup`, `Module ℂ`, `smulSmooth`, and `ofChartTest`.
2. **Manifold distributions and canonical constructors**:
- `Microlocal.ManifoldDist I M`: `ℂ`-linear functionals `toLinearMap` paired with compatible chart representatives `inChart α : 𝓓'(chartTargetOpens I α, ℂ)`, uniquely determined by `toLinearMap` (`ManifoldDist.ext`).
- `Microlocal.ManifoldDist.smulSmooth`, `Microlocal.ManifoldDist.delta`, and `Microlocal.ManifoldDist.ofContinuousFun`: multiplication by smooth functions, Dirac point masses, and regular distributions induced by continuous functions with respect to a smooth nondegenerate metric volume measure `g.volume`.
3. **Support, singular support, and wavefront set on `CotangentBundle I M`**:
- `Microlocal.chartCovectorToVec`, `Microlocal.ManifoldDist.dsupport`, `Microlocal.ManifoldDist.IsSmoothNear`, `Microlocal.ManifoldDist.singularSupport`, and `Microlocal.ManifoldDist.waveFrontSet`.
- Conicity (`waveFrontSet_subset_punctured`, `isCone_waveFrontSet`), Hörmander's manifold projection theorem (`proj_image_waveFrontSet`), algebraic and smooth-multiplier inclusions, exact computations for `delta` and smooth densities, and `EuclideanSpace ℝ (Fin 2)` witnesses.

**Main declarations**

- `Microlocal.chartTargetOpens`, `Microlocal.chartPushforwardTest`, `Microlocal.ManifoldTestFun`, `Microlocal.ManifoldTestFun.smulSmooth`, `Microlocal.ManifoldTestFun.ofChartTest`.
- `Microlocal.ManifoldDist`, `Microlocal.ManifoldDist.ext`, `Microlocal.ManifoldDist.smulSmooth`, `Microlocal.ManifoldDist.delta`, `Microlocal.chartHaarFactor`, `Microlocal.ManifoldDist.ofContinuousFun`.
- `Microlocal.chartCovectorToVec`, `Microlocal.ManifoldDist.dsupport`, `Microlocal.ManifoldDist.mem_dsupport_iff_forall_nhds`, `Microlocal.ManifoldDist.IsSmoothNear`, `Microlocal.ManifoldDist.singularSupport`, `Microlocal.ManifoldDist.waveFrontSet`.
- `Microlocal.ManifoldDist.waveFrontSet_subset_punctured`, `Microlocal.ManifoldDist.isCone_waveFrontSet`, `Microlocal.ManifoldDist.proj_image_waveFrontSet`, `Microlocal.ManifoldDist.singularSupport_subset_dsupport`, `Microlocal.ManifoldDist.waveFrontSet_smulSmooth_subset`, `Microlocal.ManifoldDist.waveFrontSet_delta`, `Microlocal.ManifoldDist.singularSupport_delta`, `Microlocal.ManifoldDist.dsupport_delta`, `Microlocal.ManifoldDist.waveFrontSet_ofContinuousFun_eq_empty`, `Microlocal.ManifoldDist.singularSupport_ofContinuousFun_eq_empty`.
- `Microlocal.euclideanTwo_smoothConst_waveFrontSet_eq_empty`, `Microlocal.euclideanTwo_delta_waveFrontSet_witness`.

**Literature-linked results**

- *theorem, close match* — Chart-invariance of singular support and wavefront projection together with smooth-multiplier and pullback compatibility on manifolds. (94 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*


### Cotangent Cones, Open-Cone Closure Transfer, and Residual Wavefront Calculus

`PaperLib.Analysis.Microlocal.ManifoldWaveFront` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/ManifoldWaveFront.lean) · 26 public theorems · 4 definitions · 350 lines

This module develops reusable microlocal calculus on punctured cotangent bundles and Euclidean domains:

1. **Punctured cotangent bundles, cotangent cones, and open-cone closure transfer (`namespace TauCeti.CotangentBundle`)**:
- `TauCeti.CotangentBundle.punctured I M`: nonzero covectors `{p : CotangentBundle I M | p.2 ≠ 0}` and `TauCeti.CotangentBundle.IsCone`: subsets of `punctured I M` stable under positive real fiber scaling, closed under intersections, unions, and arbitrary indexed unions.
- `TauCeti.CotangentBundle.closure_inter_open_eq` and `TauCeti.CotangentBundle.closure_iUnion_inter_open_eq_of_equiv`: for any open cone `Γ`, compatibility of an indexed family of refined wavefront sets with a parameter bijection (`A i ∩ Γ = B (e i) ∩ Γ`) transfers through `closure (⋃ i, ·)` to equality on `Γ`.
2. **Hypoellipticity, noncharacteristic cone regularity, and residual wavefront sets (`namespace Distribution`)**:
- `Distribution.singularSupport_subset_iff_forall_isOpen_isSmoothNear` and `Distribution.singularSupport_eq_iff_forall_isOpen_isSmoothNear`: equivalence between singular-support preservation and open-set smoothness propagation.
- `Distribution.singularSupport_eq_of_waveFrontSet_eq`: wavefront equality implies singular-support equality via Hörmander's wavefront projection theorem.
- `Distribution.waveFrontSet_constDiffOp_inter_eq_of_principalSymbol_ne_zero`: nonvanishing of the classical principal symbol on `Γ` yields microlocal hypoellipticity on `Γ`.
- `Distribution.residualWaveFrontSet S T`: the subspace-residual wavefront set `{p ∈ Ω × (E \ {0}) | ∀ W ∈ S, p ∈ (T - W).waveFrontSet}`, proved to be a closed cone in `Ω × (E \ {0})` contained in `T.waveFrontSet` (when `0 ∈ S`), antitone in `S`, empty on `S`, and functorial under microlocal linear operators.

**Main declarations**

- `TauCeti.CotangentBundle.punctured`, `TauCeti.CotangentBundle.IsCone`, `TauCeti.CotangentBundle.isCone_empty`, `TauCeti.CotangentBundle.isCone_punctured`, `TauCeti.CotangentBundle.IsCone.inter`, `TauCeti.CotangentBundle.IsCone.union`, `TauCeti.CotangentBundle.IsCone.iUnion`.
- `TauCeti.CotangentBundle.closure_inter_open_eq`, `TauCeti.CotangentBundle.closure_iUnion_inter_open_eq_of_equiv`, `TauCeti.CotangentBundle.closure_iUnion_eq_of_equiv`.
- `Distribution.singularSupport_subset_iff_forall_isOpen_isSmoothNear`, `Distribution.singularSupport_eq_iff_forall_isOpen_isSmoothNear`, `Distribution.singularSupport_eq_of_waveFrontSet_eq`, `Distribution.waveFrontSet_constDiffOp_inter_eq_of_principalSymbol_ne_zero`.
- `Distribution.residualWaveFrontSet`, `Distribution.residualWaveFrontSet_subset_waveFrontSet_of_zero_mem`, `Distribution.smul_mem_residualWaveFrontSet_iff`, `Distribution.isOpen_diff_residualWaveFrontSet`, `Distribution.residualWaveFrontSet_anti`, `Distribution.residualWaveFrontSet_eq_empty_of_mem`, `Distribution.residualWaveFrontSet_map_subset`.

**Literature-linked results**

- *theorem, close match* — Open-cone closure transfer lemmas for indexed wavefront families and noncharacteristic cone regularity. (26 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*


### Moyal star product and Weyl quantization on bivariate polynomials

`PaperLib.Analysis.Microlocal.MoyalPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/MoyalPolynomial.lean) · 28 public theorems · 7 definitions · 1,459 lines

This module formalizes the Moyal star product `moyalStar ε a b` on bivariate complex polynomials `MvPolynomial (Fin 2) ℂ` (with position variable `X 0` and momentum variable `X 1`) and the corresponding Weyl quantization map `weylPolyOp : MvPolynomial (Fin 2) ℂ →ₗ[ℂ] (𝓢(ℝ, ℂ) →L[ℂ] 𝓢(ℝ, ℂ))` into continuous linear operators on complex Schwartz space.

**Main definitions**

- `Analysis.Microlocal.moyalStar`: the Moyal star product `a ⋆_ε b` on `MvPolynomial (Fin 2) ℂ` with parameter `ε : ℂ`.
- `Analysis.Microlocal.posOp`, `Analysis.Microlocal.momOp`: the position (`x ·`) and momentum (`-i ∂_x`) operators on `𝓢(ℝ, ℂ)`.
- `Analysis.Microlocal.weylPolyOp`: the Weyl quantization linear map from bivariate polynomials to `𝓢(ℝ, ℂ) →L[ℂ] 𝓢(ℝ, ℂ)`.

**Main results**

- `Analysis.Microlocal.moyalStar_assoc`: associativity `(a ⋆_ε b) ⋆_ε c = a ⋆_ε (b ⋆_ε c)`.
- `Analysis.Microlocal.moyalStar_zero`: the classical commutative limit `moyalStar 0 a b = a * b`.
- `Analysis.Microlocal.weylPolyOp_eq_weylQuantizeValue`: agreement of `weylPolyOp p` with the integral Weyl quantization `TauCeti.weylQuantizeValue` for `ε = 1`.
- `Analysis.Microlocal.weylPolyOp_moyalStar`: the composition homomorphism `weylPolyOp (moyalStar 1 a b) = weylPolyOp a ∘L weylPolyOp b`.
- `Analysis.Microlocal.weylPolyOp_linear_pow`: McCoy's theorem for linear combinations `weylPolyOp ((α • X 0 + β • X 1) ^ d) = (α • posOp + β • momOp) ^ d`.

**Literature-linked results**

- *theorem, close match* — Associativity, Groenewold-Moyal commutation relations, and compatibility with integral Weyl quantization. (28 declarations; Moyal 1949; McCoy 1929; Hörmander 1979)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Moyal 1949](https://doi.org/10.1017/s0305004100000487), *Quantum mechanics as a statistical theory*; [McCoy 1929](https://doi.org/10.1090/s0002-9947-1929-1501512-1), *On Commutation Formulas in the Algebra of Quantum Mechanics*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*


### Multidimensional Non-Stationary Phase and WKB Lagrangian Localization

`PaperLib.Analysis.Microlocal.NonstationaryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/NonstationaryPhase.lean) · 58 public theorems · 6 definitions · 854 lines

This module formalizes coordinate-free formal transpose operators along vector fields on finite-dimensional real inner product spaces, multidimensional vector-valued integration by parts, Hörmander's principle of non-stationary phase in high-frequency and semiclassical regimes, and WKB Lagrangian phase-space localization contrasted with stationary-covector non-decay.

**Main declarations**

- `Microlocal.transposeVecFieldOp`, `Microlocal.phaseVectorField`, `Microlocal.nonstationaryPhaseOp`, `Microlocal.oscillatoryPhaseIntegral`: formal transpose operator $D^*_X u = -(\mathrm{tr}\,DX)\,u - Du(X)$, normalized gradient field $X_\phi = \|\nabla \phi\|^{-2} \nabla \phi$, phase operator $L_\phi = -i D^*_{X_\phi}$, and oscillatory integral $I(\phi, u, \omega) = \int_E e^{i\omega\phi(x)} u(x)\,dx$.
- `Microlocal.tsupport_transposeVecFieldOp_subset`, `Microlocal.tsupport_iterate_nonstationaryPhaseOp_subset`, `Microlocal.contDiff_transposeVecFieldOp`, `Microlocal.contDiffOn_phaseVectorField`, `Microlocal.contDiff_iterate_nonstationaryPhaseOp`, `Microlocal.integral_fderiv_apply_smul_eq_integral_transposeVecFieldOp`: support monotonicity, $C^\infty$ stability on open non-stationary domains, and multidimensional integration by parts.
- `Microlocal.oscillatoryPhaseIntegral_eq_inv_pow_smul`, `Microlocal.abs_pow_mul_norm_oscillatoryPhaseIntegral_le`, `Microlocal.norm_oscillatoryPhaseIntegral_inv_le`, `Microlocal.exists_one_add_abs_pow_mul_norm_oscillatoryPhaseIntegral_le`: iterated identity, high-frequency $|\omega|^N$ and semiclassical $O(h^N)$ bounds, and global rapid decay.
- `Microlocal.wkbFourierTransform`, `Microlocal.exists_one_add_abs_pow_mul_norm_wkbFourierTransform_le`, `Microlocal.exists_wkbFourierTransform_sharpness`: WKB oscillatory Fourier transform, rapid decay outside $\nabla \psi(\mathrm{supp}(u))$, and stationary-covector sharpness.

**Literature-linked results**

- *theorem, close match* — Multidimensional vector-valued integration by parts, rapid non-stationary phase decay, and WKB Lagrangian phase localization. (58 declarations; Hörmander 1971; Erdélyi 1955; Olver 1974; Fujiwara 1991)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Grigis & Sjöstrand 1994](https://doi.org/10.1017/cbo9780511721441), *Microlocal Analysis for Differential Operators*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Olver 1974](https://doi.org/10.1137/0505003), *Error Bounds for Stationary Phase Approximations*; [Fujiwara 1991](https://doi.org/10.1017/s0027763000003780), *The stationary phase method with an estimate of the remainder term on a space of large dimension*


### Scale-Dependent Phase-Space Metrics, Thickenings, Lattices, and Rapid Decay

`PaperLib.Analysis.Microlocal.PhaseSpaceMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/PhaseSpaceMetric.lean) · 39 public theorems · 5 definitions · 568 lines

This module develops foundational geometric and analytic tools for semiclassical and microlocal phase-space analysis: the scale-dependent anisotropic metric $d_R$ on $E \times F$, open anisotropic phase-space thickenings, scaled integer phase-space lattices in $\mathbb{R}^d \times \mathbb{R}^d$, and the rapid decay predicate for parameter-dependent functions.

**Main declarations**

- `Microlocal.phaseSpaceDist`, `Microlocal.phaseSpaceDist_eq_zero_iff`, `Microlocal.phaseSpaceDist_triangle`, `Microlocal.continuous_phaseSpaceDist`: scale-dependent anisotropic metric $d_R((x,\xi),(y,\eta)) = R^{-1/2}\|x-y\| + R^{1/2}\|\xi-\eta\|$ and its metric and continuity properties.
- `Microlocal.phaseSpaceThickening`, `Microlocal.isOpen_phaseSpaceThickening`, `Microlocal.phaseSpaceThickening_phaseSpaceThickening`, `Microlocal.le_phaseSpaceDist_of_notMem_phaseSpaceThickening`: open anisotropic thickenings, nesting under radius addition, and lower bounds on $d_R$ outside thickenings.
- `Microlocal.phaseSpaceLatticePoint`, `Microlocal.phaseSpaceLattice`, `Microlocal.exists_phaseSpaceLatticePoint_dist_le`, `Microlocal.finite_phaseSpaceLattice_inter_of_isBounded`: scaled phase-space lattice $(r^{1/2}\mathbb{Z}^d) \times (r^{-1/2}\mathbb{Z}^d)$, covering radius $2\sqrt{d}$, and local finiteness on bounded sets.
- `Microlocal.IsRapDec`, `Microlocal.isRapDec_add`, `Microlocal.isRapDec_smul`, `Microlocal.isRapDec_mul`, `Microlocal.isRapDec_comp_mul_pos`, `Microlocal.isRapDec_exp_neg`: rapid polynomial decay at infinity and its closure properties.

**Literature-linked results**

- *theorem, close match* — Metric triangle inequalities, lattice covering counts, and uncertainty-principle continuity properties on phase space. (39 declarations; Hörmander 1979; Beals & Fefferman 1974; Córdoba & Fefferman 1978)

**Sources**: [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Beals & Fefferman 1974](https://doi.org/10.1002/cpa.3160270102), *Spatially inhomogeneous pseudodifferential operators, I*; [Córdoba & Fefferman 1978](https://doi.org/10.1080/03605307808820083), *Wave packets and fourier integral operators*


### Pseudolocal, Microlocal, and Hypoelliptic Operators and Schwartz Kernels

`PaperLib.Analysis.Microlocal.Pseudolocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/Pseudolocal.lean) · 121 public theorems · 12 definitions · 1,295 lines

This module develops the hierarchy of local, pseudolocal, microlocal, smoothing, hypoelliptic, and microhypoelliptic operators on distributions `𝓓'(Ω, ℂ)`, together with test-function-level disjoint-support smoothness on `𝓓(Ω, ℂ) → 𝓓'(Ω, ℂ)` and the Schwartz-kernel characterizations `K.IsPseudolocalKernel` (`singsupp(K) ⊆ Δ`) and `K.IsMicrolocalKernel` (`WF'(K) ⊆ Δ_{T^* E}`) on `L²`-product open sets `W : Opens (WithLp 2 (E × E))` (Hörmander, *The Analysis of Linear Partial Differential Operators I*, §§8.1–8.2; *III*, §18.1).

**Main declarations**

- **Distribution-level operator classes (`𝓓'(Ω, ℂ) → 𝓓'(Ω, ℂ)`)**:
- `Distribution.IsLocalOp`: support preservation `∀ T, dsupport (A T) ⊆ dsupport T`, equivalent to preserving open vanishing sets (`Distribution.isLocalOp_iff_isVanishingOn`).
- `Distribution.IsPseudolocalOp`: singular-support preservation `∀ T, (A T).singularSupport ⊆ T.singularSupport`, equivalent to preserving `IsSmoothNear` at every point of `Ω` (`Distribution.isPseudolocalOp_iff_isSmoothNear`).
- `Distribution.IsMicrolocalOp`: wave-front preservation `∀ T, (A T).waveFrontSet ⊆ T.waveFrontSet`, equivalent to preserving `IsMicrolocallySmoothAt` at every nonzero covector over `Ω` (`Distribution.isMicrolocalOp_iff_isMicrolocallySmoothAt`).
- `Distribution.IsSmoothingOp`: global smoothing `∀ T, (A T).singularSupport = ∅`, equivalent on finite-dimensional spaces to `∀ T, (A T).waveFrontSet = ∅` (`Distribution.isSmoothingOp_iff_waveFrontSet_eq_empty`).
- `Distribution.IsHypoellipticOp` and `Distribution.IsMicrohypoellipticOp`: reverse inclusions `T.singularSupport ⊆ (A T).singularSupport` and `T.waveFrontSet ⊆ (A T).waveFrontSet`.
- **Hierarchy implications & operator algebra closure**:
- `Distribution.IsMicrolocalOp.isPseudolocalOp` and `Distribution.IsMicrohypoellipticOp.isHypoellipticOp` (via Hörmander's wavefront projection theorem `Distribution.fst_image_waveFrontSet`), `Distribution.IsSmoothingOp.isMicrolocalOp`, `Distribution.IsSmoothingOp.isPseudolocalOp`, and the two-sided smoothing ideal laws `Distribution.IsSmoothingOp.comp_right` and `Distribution.IsPseudolocalOp.comp_isSmoothingOp`.
- Closure under identity, zero, negation, scalar multiplication, addition, subtraction, finite sums, composition, smooth multipliers `smulLeftOnCLM`, directional and iterated directional derivatives, variable-coefficient linear partial differential operators, and elliptic constant-coefficient differential operators (including the distributional Laplacian).
- **Test-function and Schwartz-kernel pseudolocality & microlocality**:
- `Distribution.MapsTestFunctionsToSmooth`, `Distribution.IsSupportLocalTestOp`, `Distribution.IsDisjointSmoothTestOp`: test-function-level regularity predicates on `𝓓(Ω, ℂ) → 𝓓'(Ω, ℂ)`.
- `Distribution.IsPseudolocalKernel`: off-diagonal smoothness `K.singularSupport ⊆ diagSubmodule E` for `K : 𝓓'(W, ℂ)`.
- `Distribution.IsMicrolocalKernel`: diagonal twisted wave front bound `K.twistedWaveFrontRelation ⊆ {q | q.1 = q.2}` for `K : 𝓓'(W, ℂ)`.
- `Distribution.IsMicrolocalKernel.isPseudolocalKernel`, `Distribution.IsMicrolocalKernel.leftWaveFrontProjection_eq_empty`, `Distribution.IsMicrolocalKernel.rightWaveFrontProjection_eq_empty`, and `Distribution.IsMicrolocalKernel.relComp_subset`: every microlocal Schwartz kernel is off-diagonally smooth, has empty left and right boundary wave front projections `WF'_X(K) = ∅` and `WF'_Y(K) = ∅`, and maps any wave front set `S` into itself under relational composition.
- **Canonical benchmarks & strictness counterexamples**:
- Diagonal `identityKernel W` and smooth integral kernels `ofFun W k volume ⊤` are both microlocal and pseudolocal Schwartz kernels.
- Rank-one smoothing operator `T ↦ (T.complexPairing φ₀) • ofFun Ω 1 volume ⊤` is smoothing, microlocal, and pseudolocal, yet not local (`not_isLocalOp_rankOneSmoothingOp`).
- Identity `id` is local, microlocal, and microhypoelliptic, yet not smoothing on any nonempty open subset of a nontrivial space (`not_isSmoothingOp_id`).
- Planar directional derivative `∂_{e_0}` is local, microlocal, and pseudolocal, yet neither hypoelliptic nor microhypoelliptic (`not_isHypoellipticOp_lineDeriv_e0`).
- Diagonal point-mass kernel `δ_{(x₀, x₀)}` is an off-diagonally smooth pseudolocal kernel whose operator satisfies `IsDisjointSmoothTestOp`, yet is **not** a microlocal kernel and fails `MapsTestFunctionsToSmooth` (`isPseudolocalKernel_delta_diag`, `not_isMicrolocalKernel_delta_diag`).
- Off-diagonal point-mass kernel `δ_{(x₀, y₀)}` (`x₀ ≠ y₀`) is neither a pseudolocal kernel nor disjoint-support smoothing (`not_isPseudolocalKernel_delta_offDiag`).

**Literature-linked results**

- *theorem, close match* — Schwartz-kernel diagonal singular-support and twisted wave-front characterizations of pseudolocal and microlocal operators. (121 declarations; Kohn & Nirenberg 1965; Beals & Fefferman 1974; Hörmander 1967; Hörmander 1979)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Beals & Fefferman 1974](https://doi.org/10.1002/cpa.3160270102), *Spatially inhomogeneous pseudodifferential operators, I*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*


### Normal Sets, Cotangent Pullbacks, Parametric Non-Stationary Phase, and Regularization Bridge

`PaperLib.Analysis.Microlocal.Pullback.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/Pullback/Basic.lean) · 26 public theorems · 5 definitions · 1,135 lines

This module provides the geometric and analytic foundation for Hörmander's distributional pullback:

1. `NormalAndCotangentPullback`: the normal set $N_f(\Omega_1)$ and cotangent pullback $f^*\Lambda$ along smooth maps between open subsets of Hilbert spaces, with conic invariance, monotonicity, congruence, identity, composition functoriality, and submersion/disjointness criteria.
2. `ParametricNonstationaryPhase`: the uniform parametric non-stationary phase decay estimate `Distribution.exists_uniform_oscillatory_decay` on compact subsets where $c_0 (\|\eta\| + \|\xi\|) \le \|(Df(x))^\dagger \eta - \xi\|$.
3. `RegularizationFourierBridge`: normalized radial bump test functions `Distribution.bumpTestFunction` and the Fourier-regularization convergence theorem `Distribution.tendsto_integral_mul_translatePairing_eq_fourier`.

**Main declarations**

- `Distribution.normalSet`, `Distribution.cotangentPullback`: the normal set $N_f(\Omega_1) = \{(f(x), \eta) : x \in \Omega_1,\, \eta \neq 0,\, (Df(x))^\dagger \eta = 0\}$ and cotangent pullback $f^*\Lambda = \{(x, (Df(x))^\dagger \eta) : x \in \Omega_1,\, (f(x), \eta) \in \Lambda\}$.
- `Distribution.exists_uniform_oscillatory_decay`: uniform parametric non-stationary phase decay.
- `Distribution.bumpTestFunction`: normalized smooth radial bump `ρ.normed volume` as a test function on `⊤ : Opens E`.
- `Distribution.tendsto_integral_mul_translatePairing_eq_fourier`: mollifier convergence for oscillatory-Fourier pullback integrals.

**Literature-linked results**

- *theorem, close match* — Conic invariance, functorial composition, and uniform parametric non-stationary phase regularization estimates. (26 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*


### Hörmander's Distributional Pullback

`PaperLib.Analysis.Microlocal.Pullback.Hormander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/Pullback/Hormander.lean) · 13 public theorems · 4 definitions · 951 lines

This module constructs Hörmander's distributional pullback $f^*T \in \mathcal{D}'(\Omega_1, \mathbb{C})$ of a complex distribution $T \in \mathcal{D}'(\Omega_2, \mathbb{C})$ along a smooth map $f : \Omega_1 \to \Omega_2$ satisfying the wavefront transversality condition `Disjoint (normalSet f Ω₁) T.waveFrontSet`, and establishes its fundamental properties.

**Main declarations**

- `Distribution.pullback`: Hörmander's distributional pullback $f^*T \in \mathcal{D}'(\Omega_1, \mathbb{C})$ under `Disjoint (normalSet f Ω₁) T.waveFrontSet`.
- `Distribution.tendsto_complexPairing_pullback_mollifier`, `Distribution.complexPairing_pullback_eq_integral`, `Distribution.eq_pullback_of_tendsto_mollifier`: smooth mollifier limit characterization, localized oscillatory-Fourier integral representation, and uniqueness of `pullback`.
- `Distribution.pullback_zero`, `Distribution.pullback_add`, `Distribution.pullback_smul`, `Distribution.pullback_neg`, `Distribution.pullback_sub`: linearity of `pullback`.
- `Distribution.restrictCLM_pullback`, `Distribution.dsupport_pullback_subset`, `Distribution.inter_dsupport_pullback_subset`, `Distribution.pullback_ofFun_contDiffOn`: open restriction, support bound, and compatibility with smooth functions.

**Literature-linked results**

- *theorem, close match* — Local oscillatory-Fourier integrability, finite-order continuity, and linearity of distributional pullbacks. (13 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*


### Wavefront Set and Identity Functoriality of Hörmander's Distributional Pullback

`PaperLib.Analysis.Microlocal.Pullback.WaveFrontSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/Pullback/WaveFrontSet.lean) · 2 public theorems · 0 definitions · 814 lines

This module establishes the wavefront set upper bound and identity invariance of Hörmander's distributional pullback `Distribution.pullback`:

1. **Wavefront set inclusion**: under `Disjoint (normalSet f Ω₁) T.waveFrontSet`, the wavefront set of the pullback `f^* T` is contained in the cotangent pullback `cotangentPullback f Ω₁ T.waveFrontSet`: `(pullback hf hf_maps T hdisj).waveFrontSet ⊆ cotangentPullback f Ω₁ T.waveFrontSet`.
2. **Identity invariance**: `pullback` along the identity map on `Ω₁` equals `T` (`Distribution.pullback_id`).

**Main declarations**

- `Distribution.waveFrontSet_pullback_subset`: `(pullback hf hf_maps T hdisj).waveFrontSet ⊆ cotangentPullback f Ω₁ T.waveFrontSet`.
- `Distribution.pullback_id`: `pullback contDiffOn_id mapsTo_id T _ = T`.

**Literature-linked results**

- *theorem, close match* — Wavefront set upper inclusion WF(f*T) &lt;= f*(WF(T)) and identity-map invariance of Hormander's distributional pullback. (2 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*


### Split-Signature Quadratic Stationary Phase on Finite-Dimensional Inner Product Spaces

`PaperLib.Analysis.Microlocal.QuadraticStationaryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/QuadraticStationaryPhase.lean) · 16 public theorems · 2 definitions · 769 lines

This module develops the exact Plancherel--Fresnel Fourier representation and quantitative leading-term stationary phase asymptotics for split-signature quadratic forms $q(u, w) = \frac{1}{2}(\|w\|^2 - \|u\|^2)$ on the Hilbert direct sum `WithLp 2 (Em × Ep)` of two finite-dimensional real inner product spaces.

**Main declarations**

- `Microlocal.splitQuadraticPhase`, `Microlocal.splitQuadraticIntegral`: the split-signature quadratic phase $q(u, w) = (\|w\|^2 - \|u\|^2) / 2$ on `WithLp 2 (Em × Ep)` and its oscillatory integral $\int e^{i \lambda q(z)} f(z)\,dz$, with basic algebraic and $L^1$ triangle bounds.
- `Microlocal.splitQuadraticIntegral_eq_fourier_of_integrable`, `Microlocal.splitQuadraticIntegral_eq_fourier`: exact Fresnel--Fourier dual representation of `splitQuadraticIntegral f lam` for $\lambda > 0$ when $f$ is continuous with $f, \mathcal{F} f$ integrable, and in particular for Schwartz amplitudes $f \in \mathcal{S}(E_- \oplus_2 E_+, \mathbb{C})$.
- `Microlocal.exists_norm_splitQuadraticIntegral_sub_leading_le`: uniform $O(\lambda^{-(N+1)/2})$ remainder bound around the leading stationary-phase term $(2\pi / \lambda)^{N/2} e^{i \pi (d_+ - d_-) / 4} f(0)$ for compactly supported $C^{N+2}$ amplitudes ($N = \dim E_- + \dim E_+$), linear in the $C^{N+2}$ jet norm bound $A$.
- `Microlocal.exists_splitQuadraticIntegral_bump_asymptotics`: smooth compactly supported bump witness with $f(0) = 1$ exhibiting exact non-vanishing $\lambda^{-N/2}$ leading decay.

**Literature-linked results**

- *theorem, close match* — Exact Plancherel-Fresnel Fourier identity and quantitative stationary phase remainder asymptotics. (16 declarations; Hörmander 1971; Erdélyi 1955; Olver 1974; Fujiwara 1991)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Olver 1974](https://doi.org/10.1137/0505003), *Error Bounds for Stationary Phase Approximations*; [Fujiwara 1991](https://doi.org/10.1017/s0027763000003780), *The stationary phase method with an estimate of the remainder term on a space of large dimension*


### Rescaled FBI Transform and Coherent-State Inversion

`PaperLib.Analysis.Microlocal.RescaledFBITransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/RescaledFBITransform.lean) · 40 public theorems · 5 definitions · 1,256 lines

This module develops the scale-dependent modified Fourier–Bros–Iagolnitzer (FBI) transform $T_R$ at spatial scale $R > 0$ on an arbitrary finite-dimensional real inner product space $E$:

- `Microlocal.fbiNormConst`: the exact $L^2$-unitary normalization constant $C_R = R^{-d/4} 2^{-d/2} \pi^{-3d/4}$ for dimension $d = \mathrm{finrank}_{\mathbb{R}} E$.
- `Microlocal.coherentState`: the Gaussian coherent state $\phi_{x,\xi}(y) = \exp(-i\langle \xi, x - y\rangle - \|x - y\|^2 / (2R))$.
- `Microlocal.rescaledFBITransform`: the rescaled FBI transform $T_R f(x, \xi) = C_R \int_E \overline{\phi_{x,\xi}(y)}\, f(y)\, dy$.
- `Microlocal.rescaledFBIAdjoint`: the formal adjoint transform $T_R^* F(y) = C_R \int_{E \times E} \phi_{x,\xi}(y)\, F(x, \xi)\, dx\, d\xi$.
- `Microlocal.eLpNorm_rescaledFBITransform_eq`, `Microlocal.rescaledFBILp`, `Microlocal.adjoint_comp_rescaledFBILp`, `Microlocal.rescaledFBIAdjoint_rescaledFBITransform`: $L^2(E) \to L^2(E \times E)$ isometry, $T_R^* T_R = \mathrm{Id}_{L^2(E)}$, pointwise Fourier inversion, and the explicit Bargmann coherent-state overlap kernel linked to `Microlocal.phaseSpaceDist`.

**Main declarations**

- `Microlocal.fbiNormConst`: unitary scaling factor $R^{-d/4} 2^{-d/2} \pi^{-3d/4}$.
- `Microlocal.coherentState`: normalized-amplitude phase-space Gaussian $\phi_{x,\xi}$.
- `Microlocal.rescaledFBITransform`: integral operator $T_R$.
- `Microlocal.rescaledFBIAdjoint`: adjoint integral operator $T_R^*$.
- `Microlocal.rescaledFBILp`: linear isometry $T_R : L^2(E) \to_{\mathrm{li}} L^2(E \times E)$.

**Literature-linked results**

- *theorem, close match* — Plancherel-Gaussian coherent-state inversion and isometric L^2 wave-packet phase-space localization. (40 declarations; Wunsch & Zworski 2000; Bony & Schapira 1976; Córdoba & Fefferman 1978)

**Sources**: [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Grigis & Sjöstrand 1994](https://doi.org/10.1017/cbo9780511721441), *Microlocal Analysis for Differential Operators*; [Wunsch & Zworski 2000](https://doi.org/10.1090/s0002-9947-00-02751-3), *The FBI transform on compact C-infinity manifolds*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*; [Córdoba & Fefferman 1978](https://doi.org/10.1080/03605307808820083), *Wave packets and fourier integral operators*


### Parameterized Adjoint FIOs, Kohn–Nirenberg Identity Base Case, and Zero-Phase Sharpness

`PaperLib.Analysis.Microlocal.RuzhanskySugimoto.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/RuzhanskySugimoto/Adjoint.lean) · 5 public theorems · 0 definitions · 576 lines

This module establishes the parameterized adjoint and integrated FIO $L^2$-boundedness proposition `Microlocal.exists_fioAdjoint_L2_bound_Icc`, verifies the identity under standard Lean axioms base case `Microlocal.fioOscillatoryOp_neg_inner_one` for $\phi(y, \xi) = -\langle y, \xi \rangle$ and $A \equiv 1$, and provides sharpness under standard Lean axioms witnesses showing that the global phase non-degeneracy hypothesis cannot be dropped (`\phi \equiv 0`).

**Main declarations**

- `Microlocal.exists_fioAdjoint_L2_bound_Icc`: uniform $L^2$ operator-norm bound on `[0, T]` for parameterized adjoint FIOs `K^*(t, s)`, their adjoints `K(t, s)`, operator-norm continuity of `s ↦ K(t, s)` on `[0, T]`, and the integrated FIO bound for `∫ s in 0..t, K(t, s) (u s)`.
- `Microlocal.fioOscillatoryOp_neg_inner_one`: identity operator recovery for `φ(y, ξ) = -⟪y, ξ⟫_ℝ`, `A ≡ 1`.
- `Microlocal.not_fio_nondegeneracy_zero_phase`, `Microlocal.exists_testFunction_not_memLp_fioFourierSlice_zero_phase`, `Microlocal.not_bddAbove_fioOscillatoryOp_zero_phase_cutoff`: sharpness in Lean with standard axioms witnesses at `φ ≡ 0` for `0 < n`.

**Literature-linked results**

- *theorem, close match* — Parameterized adjoint FIO L^2-boundedness, Kohn-Nirenberg unit amplitude identity, and zero-phase sharpness counterexamples. (5 declarations; Ruzhansky & Sugimoto 2006; Asada & Fujiwara 1978; Calderón & Vaillancourt 1972)

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Ruzhansky & Sugimoto 2006](https://doi.org/10.1080/03605300500455958), *Global L 2-Boundedness Theorems for a Class of Fourier Integral Operators*; [Asada & Fujiwara 1978](https://doi.org/10.4099/math1924.4.299), *On some oscillatory integral transformations in L2(Rn)*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Oscillatory FIO Slice, Quantitative Integration by Parts, and Slice Decay

`PaperLib.Analysis.Microlocal.RuzhanskySugimoto.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/RuzhanskySugimoto/Basic.lean) · 22 public theorems · 5 definitions · 988 lines

This module defines the oscillatory $y$-slice integral `Microlocal.fioFourierSlice` and the $(2\pi)^{-n}$-normalized Fourier integral operator `Microlocal.fioOscillatoryOp` on $\mathbb{R}^n$, develops quantitative non-stationary phase integration by parts and coordinate-derivative slice estimates, and proves rapid decay $(1 + \|\xi\|)^{-(2n+1)}$ and global frequency integrability of `fioFourierSlice φ A u` on smooth compactly supported test functions `u`.

**Main declarations**

- `Microlocal.fioFourierSlice`, `Microlocal.fioOscillatoryOp`: oscillatory $y$-slice integral and Fourier integral operator with $x$-independent amplitude $A(y, \xi)$ and real phase $\phi(y, \xi)$.
- `Microlocal.exists_norm_integral_cexp_phase_mul_le`: quantitative $N$-fold non-stationary phase integration-by-parts bound on `CoordinateSpace n`.
- `Microlocal.exists_one_add_norm_pow_mul_norm_fioFourierSlice_le`: rapid decay of `fioFourierSlice φ A u` of order $(1 + \|\xi\|)^{-(2n+1)}$.
- `Microlocal.integrable_fioFourierSlice`: global frequency integrability of `fioFourierSlice φ A u`.

**Literature-linked results**

- *theorem, close match* — Quantitative integration by parts and rapid frequency decay for oscillatory FIO slices on test functions. (22 declarations; Ruzhansky & Sugimoto 2006; Asada & Fujiwara 1978; Calderón & Vaillancourt 1972)

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Ruzhansky & Sugimoto 2006](https://doi.org/10.1080/03605300500455958), *Global L 2-Boundedness Theorems for a Class of Fourier Integral Operators*; [Asada & Fujiwara 1978](https://doi.org/10.4099/math1924.4.299), *On some oscillatory integral transformations in L2(Rn)*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Cotlar–Stein Almost-Orthogonality and Ruzhansky–Sugimoto Global $L^2$-Boundedness

`PaperLib.Analysis.Microlocal.RuzhanskySugimoto.CotlarStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/RuzhanskySugimoto/CotlarStein.lean) · 7 public theorems · 8 definitions · 994 lines

This module decomposes `Microlocal.fioOscillatoryOp` into unit-scale phase-space pieces `Microlocal.fioPieceOp` with kernels `Microlocal.fioPieceKernel`, establishes off-diagonal non-stationary phase decay for `T_ν† ∘ T_μ` and `T_ν ∘ T_μ†`, sums the series via the Cotlar–Stein almost-orthogonality lemma, and proves the (under standard Lean axioms) Ruzhansky–Sugimoto (2006) global $L^2$-boundedness theorem `Microlocal.exists_fioOscillatoryOp_L2_bound`.

**Main declarations**

- `Microlocal.fioPieceKernel`, `Microlocal.fioPieceOp`: unit-scale lattice-localized piece kernels and `L²(ℝⁿ)` integral operators.
- `Microlocal.norm_two_bump_oscillatory_integral_le`: two-bump oscillatory integral decay.
- `Microlocal.norm_adjoint_fioPieceOp_comp_le`, `Microlocal.norm_fioPieceOp_comp_adjoint_le`: Schur-test bounds for `T_ν† ∘ T_μ` and `T_ν ∘ T_μ†`.
- `Microlocal.exists_hasSum_fioPieceOp`: Cotlar–Stein convergence of `∑ ν, T_ν` and `∑ ν, T_ν†`.
- `Microlocal.exists_fioOscillatoryOp_L2_bound`: Ruzhansky–Sugimoto (2006) global $L^2$ boundedness theorem.

**Literature-linked results**

- *theorem, close match* — Off-diagonal non-stationary kernel decay and Cotlar-Stein global L^2-boundedness for Ruzhansky-Sugimoto FIOs. (7 declarations; Ruzhansky & Sugimoto 2006; Asada & Fujiwara 1978; Calderón & Vaillancourt 1972; Tolsa 1998)

**Sources**: [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Ruzhansky & Sugimoto 2006](https://doi.org/10.1080/03605300500455958), *Global L 2-Boundedness Theorems for a Class of Fourier Integral Operators*; [Asada & Fujiwara 1978](https://doi.org/10.4099/math1924.4.299), *On some oscillatory integral transformations in L2(Rn)*; [Tolsa 1998](https://doi.org/10.1515/crll.1998.087), *Cotlar's inequality without the doubling condition and existence of principal values for the Cauchy integral of measures*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Smooth Local Representations, Singular Support, and Wavefront Projection

`PaperLib.Analysis.Microlocal.SingularSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/SingularSupport.lean) · 35 public theorems · 5 definitions · 648 lines

Smooth local representations and singular support of complex distributions on open subsets of finite-dimensional real inner product spaces, complex pairing transfer, smooth local multipliers, open restriction, Dirac point-mass singular support, and Hörmander's wavefront projection theorem `Prod.fst '' T.waveFrontSet = T.singularSupport` via spherical cone covers and dual-lattice Fourier synthesis.

**Main declarations**

- `TestFunction.smulLeftOnCLM`, `Distribution.smulLeftOnCLM`: smooth local multipliers on test functions `𝓓(Ω, F)` and complex distributions `𝓓'(Ω, ℂ)`.
- `Distribution.HasSmoothRepOn`, `Distribution.IsSmoothNear`, `Distribution.singularSupport`: smooth local representations, local smoothness near a point, and singular support.
- `Distribution.HasSmoothRepOn.exists_complexPairing_eq_integral`, `Distribution.isOpen_diff_singularSupport`, `Distribution.singularSupport_conj`, `Distribution.mem_singularSupport_smulLeftOnCLM_iff`, `Distribution.singularSupport_restrictCLM`, `Distribution.singularSupport_ofFun_eq_empty`, `Distribution.singularSupport_delta`: topological, algebraic, conjugation, multiplier, restriction, and Dirac properties of singular support.
- `Distribution.hasSmoothRepOn_of_rapidDecay_localFourier`, `Distribution.fst_image_waveFrontSet_subset_singularSupport`, `Distribution.fst_image_waveFrontSet`, `Distribution.waveFrontSet_eq_empty_iff_singularSupport_eq_empty`, `Distribution.singularSupport_ofFun_one_map_subtype_of_ne_top`: dual-lattice Fourier synthesis, Hörmander's wavefront projection theorem, and subspace surface measure examples.

**Literature-linked results**

- *theorem, close match* — Dirac point-mass singular support and Hormander's wavefront projection theorem via dual-lattice Fourier synthesis. (35 declarations; Hörmander 1971; Duistermaat & Hörmander 1972; Bony & Schapira 1976)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Treves 1980](https://doi.org/10.1007/978-1-4684-8780-0), *Introduction to Pseudodifferential and Fourier Integral Operators*; [Hörmander 1971](https://doi.org/10.1007/bf02392052), *Fourier integral operators. I*; [Bony & Schapira 1976](https://doi.org/10.5802/aif.601), *Propagation des singularités analytiques pour les solutions des équations aux dérivées partielles*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Lambert Cap Stationary and Non-Stationary Phase on Unit Spheres

`PaperLib.Analysis.Microlocal.SphereStationaryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/SphereStationaryPhase.lean) · 13 public theorems · 5 definitions · 1,225 lines

Flags: 1 formalization caveat

This module develops stationary and non-stationary phase asymptotics for linear height functions on unit spheres and products of unit spheres $S(F_-) \times S(F_+)$ via the Lambert azimuthal cap parameterization, which straightens $\zeta \mapsto \langle \theta, \zeta \rangle$ into the exact quadratic form $1 - \|u\|^2 / 2$ while preserving chordal distance $\|\Phi(u) - \theta\| = \|u\|$.

**Main declarations**

- `Microlocal.lambertSphereCap`, `Microlocal.lambertSphereCapPoint`, `Microlocal.exists_orthogonal_linearIsometry`: the Lambert azimuthal sphere cap parameterization $\Phi_{\theta, U}(u) = (1 - \|u\|^2 / 2)\theta + \sqrt{1 - \|u\|^2 / 4}\,U(u)$, exact height and chordal-norm identities, and existence of orthogonal tangent linear isometries $\mathbb{R}^m \hookrightarrow (\mathbb{R}\theta)^\perp \subseteq F$.
- `Microlocal.integral_toSphere_coe_eq_lambertSphereCap`, `Microlocal.integral_toSphere_eq_lambertSphereCap`: exact surface-measure change-of-variables formula on the spherical cap $\{\langle \theta, \zeta \rangle > 1 / 2\}$ with Jacobian weight $(1 - \|u\|^2 / 4)^{(m - 2) / 2}$.
- `Microlocal.exists_sphereProd_heightDiff_stationaryPhase`, `Microlocal.exists_sphereProd_heightDiff_stationaryPhase_neg`: quantitative leading-order stationary phase asymptotics with $O(\lambda^{-(d + n + 1) / 2})$ remainder for $\langle \theta, \zeta \rangle - \langle \omega, \sigma \rangle$ on $S(F_-) \times S(F_+)$ around both $(\theta, \omega)$ and $(-\theta, -\omega)$.
- `Microlocal.exists_sphere_height_nonstationary_bound`: uniform $O((1 + |\lambda|)^{-k})$ non-stationary decay for spherical height integrals localized near any $\zeta_0 \neq \pm \theta$.

**Literature-linked results**

- *theorem, close match* — Chordal isometry identities, Jacobian smoothness, and stationary/non-stationary phase asymptotics on products of spheres. (13 declarations; Erdélyi 1955; Olver 1974; Fujiwara 1991)

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Erdélyi 1955](https://doi.org/10.1137/0103002), *Asymptotic Representations of Fourier Integrals and the Method of Stationary Phase*; [Olver 1974](https://doi.org/10.1137/0505003), *Error Bounds for Stationary Phase Approximations*; [Fujiwara 1991](https://doi.org/10.1017/s0027763000003780), *The stationary phase method with an estimate of the remainder term on a space of large dimension*


### Interpolated `τ`-Quantization, Jordan–Weyl Symmetrization, and Left-Symbol Reduction

`PaperLib.Analysis.Microlocal.TauQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/TauQuantization.lean) · 56 public theorems · 9 definitions · 723 lines

Evaluating a phase-space symbol `a(x, ξ)` along the interpolated chord `(1 - τ) x + τ y` embeds left Kohn–Nirenberg quantization (`τ = 0`) and right quantization (`τ = 1`) into a one-parameter family `Op_τ(a)` whose midpoint `τ = 1 / 2` is Hermann Weyl's symmetric quantization `a^w(x, D)`. This module establishes oscillatory-integral formulas, exact invariance on spatial and frequency multipliers, Jordan–Weyl symmetrization on coupled linear position-momentum observables, and exact reduction of compactly supported `S^m_{1,0}` symbols to uniform left Kohn–Nirenberg symbols `a.ofTau τ ha` and `a.ofWeyl ha`.

**Main declarations**

- `TauCeti.tauAmplitude`, `TauCeti.tauQuantizeValue`, `TauCeti.weylQuantizeValue`: `τ`-interpolated phase-space amplitudes, `τ`-quantization, and midpoint Weyl quantization.
- `TauCeti.tauQuantizeValue_eq_smul_oscillatoryIntegral`, `TauCeti.weylQuantizeValue_eq_smul_oscillatoryIntegral`, `TauCeti.tauQuantizeValue_zero`, `TauCeti.tauQuantizeValue_one`, `TauCeti.tauQuantizeValue_const`, `TauCeti.tauQuantizeValue_comp_snd`, `TauCeti.tauQuantizeValue_comp_fst`, `TauCeti.tauQuantizeValue_inner_mul_inner`, `TauCeti.weylQuantizeValue_inner_mul_inner`, `TauCeti.exists_tauQuantizeValue_inner_mul_inner_ne`: oscillatory representations, multiplier invariance, Jordan–Weyl symmetrization, and `τ`-separation witness.
- `TauCeti.Symbol.ofTau`, `TauCeti.Symbol.ofWeyl`, `TauCeti.Symbol.isUniform_ofTau`, `TauCeti.Symbol.isUniform_ofWeyl`, `TauCeti.Symbol.spatialDeriv_ofTau`, `TauCeti.Symbol.frequencyDeriv_ofTau`, `TauCeti.Symbol.ofTau_zero`, `TauCeti.Symbol.ofTau_one`, `TauCeti.Symbol.quantizeSchwartzValue_ofTau`, `TauCeti.Symbol.quantizeSchwartzValue_ofWeyl`: uniform Kohn–Nirenberg left symbols of `Op_τ(a)` and `a^w(x, D)` and exact operator reduction on Schwartz space.

**Literature-linked results**

- *theorem, close match* — Oscillatory integral invariance, Jordan-Weyl symmetrization laws, and compact-symbol left-symbol reduction formulas. (56 declarations; Hörmander 1979; Moyal 1949; Kohn & Nirenberg 1965; Boulkhemair 1999)

**Sources**: [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Moyal 1949](https://doi.org/10.1017/s0305004100000487), *Quantum mechanics as a statistical theory*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Boulkhemair 1999](https://doi.org/10.1006/jfan.1999.3423), *L2 Estimates for Weyl Quantization*


### Variable-Coefficient Differential Operators and Non-Characteristic Microlocal Regularity

`PaperLib.Analysis.Microlocal.VariableElliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/VariableElliptic.lean) · 37 public theorems · 6 definitions · 1,223 lines

Variable-coefficient linear partial differential operators on `𝓓'(Ω, ℂ)` over open subsets `Ω` of finite-dimensional real inner product spaces, spatially varying principal symbols and conic characteristic sets, Hörmander's variable-coefficient non-characteristic microlocal regularity theorem `WF(T) ⊆ WF(P(x, D) T) ∪ Char_m(P, Ω)` via parametric smooth cutoff families and uniform dual-lattice Fourier decay, variable-coefficient elliptic regularity and hypoellipticity, directional-derivative conormal specialization, and anisotropic elliptic and degenerate characteristic-jump witnesses on `ℝ²`.

**Main declarations**

- `PaperLib.Distribution.varDiffOp`, `PaperLib.Distribution.varDiffPrincipalSymbol`, `PaperLib.Distribution.varDiffCharSet`, `PaperLib.Distribution.IsVarDiffEllipticOn`: variable-coefficient linear partial differential operators, order-`m` principal symbols, characteristic sets, and ellipticity on open domains `Ω`.
- `PaperLib.Distribution.varDiffOp_const`, `PaperLib.Distribution.varDiffPrincipalSymbol_const`, `PaperLib.Distribution.varDiffCharSet_const`, `PaperLib.Distribution.varDiffPrincipalSymbol_smul`, `PaperLib.Distribution.continuousOn_varDiffPrincipalSymbol`, `PaperLib.Distribution.smul_mem_varDiffCharSet_iff`, `PaperLib.Distribution.isOpen_diff_varDiffCharSet`, `PaperLib.Distribution.waveFrontSet_varDiffOp_subset`, `PaperLib.Distribution.singularSupport_varDiffOp_subset`: constant-coefficient compatibility, fiber homogeneity, relative closedness of the characteristic set, microlocality, and pseudolocality.
- `PaperLib.Distribution.waveFrontSet_subset_varDiffOp_union_charSet`: Hörmander's variable-coefficient non-characteristic microlocal regularity theorem.
- `PaperLib.Distribution.waveFrontSet_varDiffOp_eq`, `PaperLib.Distribution.singularSupport_varDiffOp_eq`, `PaperLib.Distribution.IsSmoothNear.of_varDiffOp`, `PaperLib.Distribution.IsSmoothNear.of_hasSmoothRepOn_varDiffOp`, `PaperLib.Distribution.varDiffCharSet_lineDeriv`, `PaperLib.Distribution.waveFrontSet_subset_lineDerivOp_union_orthogonal`: variable-coefficient elliptic wavefront equality, hypoellipticity, and directional-derivative orthogonal propagation bound.
- `PaperLib.Distribution.varDiffPrincipalSymbol_anisotropicLaplacian`, `PaperLib.Distribution.isVarDiffEllipticOn_anisotropicLaplacian`, `PaperLib.Distribution.waveFrontSet_anisotropicLaplacian_delta`, `PaperLib.Distribution.varDiffCharSet_mulCoord_lineDeriv_e0`, `PaperLib.Distribution.not_isVarDiffEllipticOn_mulCoord_lineDeriv_e0`: non-constant elliptic and degenerate characteristic-jump witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Hormander variable-coefficient non-characteristic wavefront regularity, elliptic regularity, and characteristic sharpness witnesses. (37 declarations; Kohn & Nirenberg 1965; Beals & Fefferman 1974; Hörmander 1967; Hörmander 1979)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Kohn & Nirenberg 1965](https://doi.org/10.1002/cpa.3160180121), *An algebra of pseudo-differential operators*; [Beals & Fefferman 1974](https://doi.org/10.1002/cpa.3160270102), *Spatially inhomogeneous pseudodifferential operators, I*; [Hörmander 1967](https://doi.org/10.1007/bf02392081), *Hypoelliptic second order differential equations*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*


### Weyl Calculus: Sobolev Boundedness, Asymptotic Expansion, and `L²` Adjoint Symmetry

`PaperLib.Analysis.Microlocal.WeylCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Microlocal/WeylCalculus.lean) · 20 public theorems · 5 definitions · 844 lines

Building on the left-symbol reduction `a.ofTau τ ha` and `a.ofWeyl ha`, this module establishes `L²` Calderón–Vaillancourt boundedness and Bessel-potential Sobolev continuity `H^{s + m} → H^s` for Weyl operators, the full Taylor–Fourier asymptotic expansion `a.ofTau τ ha ~ ∑ k, (-i τ)^k / k! · (∂_x · ∂_ξ)^k a` with uniform remainders in `S^{m - N}_unif`, and exact `L²` adjoint reflection `⟨Op_τ(a) u, v⟩ = ⟨u, Op_{1 - τ}(a†) v⟩` yielding formal `L²` self-adjointness of Hermitian Weyl symbols alongside a concrete Kohn–Nirenberg asymmetry witness.

**Main declarations**

- `TauCeti.Symbol.exists_weylQuantizeOrderZeroLp`, `TauCeti.Symbol.exists_weylQuantizeOrderZero`, `TauCeti.Symbol.exists_weylQuantizeSobolev`: `L²` Calderón–Vaillancourt and `H^{s + m} → H^s` boundedness of Weyl operators.
- `TauCeti.Symbol.tauTerm`, `TauCeti.Symbol.coefficient_tauTerm`, `TauCeti.Symbol.tauRemainder`, `TauCeti.Symbol.isUniform_tauRemainder`, `TauCeti.Symbol.ofTau_eq_sum_tauTerm_add_tauRemainder`, `TauCeti.Symbol.isAsymptoticSum_ofTau`, `TauCeti.Symbol.ofWeyl_eq_add_sub_add_tauRemainder_two`: recursive and closed word-sum asymptotic terms, uniform remainders, asymptotic sum in `S^m_{1,0}`, and second-order Weyl shift expansion.
- `TauCeti.Symbol.integral_inner_tauQuantizeValue_adjoint`, `TauCeti.Symbol.integral_inner_weylQuantizeValue_adjoint`, `TauCeti.Symbol.integral_inner_weylQuantizeValue_selfAdjoint`, `TauCeti.Symbol.im_integral_inner_weylQuantizeValue_selfAdjoint`, `TauCeti.Symbol.exists_im_integral_inner_quantizeSchwartzValue_ne_zero_and_weyl_eq_zero`: interpolated `L²` adjoint reflection, exact Weyl formal self-adjointness, and Kohn–Nirenberg asymmetry witness.

**Literature-linked results**

- *theorem, close match* — Calderon-Vaillancourt L^2-boundedness, Bessel Sobolev continuity H^(s+m) -> H^s, and L^2 formal adjoint symmetry for Weyl operators. (20 declarations; Hörmander 1979; Boulkhemair 1999; Calderón & Vaillancourt 1972; Calderón & Vaillancourt 1971)

**Sources**: [Lerner 2010](https://doi.org/10.1007/978-3-7643-8510-1), *Metrics on the Phase Space and Non-Selfadjoint Pseudo-Differential Operators*; [Shubin 1987](https://doi.org/10.1007/978-3-642-96854-9), *Pseudodifferential Operators and Spectral Theory*; [Grigis & Sjöstrand 1994](https://doi.org/10.1017/cbo9780511721441), *Microlocal Analysis for Differential Operators*; [Hörmander 1979](https://doi.org/10.1002/cpa.3160320304), *The Weyl calculus of pseudo-differential operators*; [Boulkhemair 1999](https://doi.org/10.1006/jfan.1999.3423), *L2 Estimates for Weyl Quantization*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


