# Very Weak Solution

Area `PaperLib.Analysis.VeryWeakSolution` of DeepMind's PaperLib: 7 modules, 346 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 110 | Very Weak Solutions: Scalar, Normed-Space, and Smooth Spatial Nets |
| `Mollification/Basic` | 54 | Very Weak Solutions: Regularization Scales, Scaled Mollifiers, and Proposition 2.1 |
| `Mollification/SobolevLInfty` | 26 | Very Weak Solutions: Sobolev Embedding and Logarithmic `L^∞` Mollification |
| `OdeNet/Basic` | 44 | Very Weak Solutions: Nonautonomous ODE Nets and Trajectory Moderateness |
| `OdeNet/SmoothFlow` | 11 | Very Weak Solutions: Smooth Characteristic Flow Nets |
| `OdeNet/Stability` | 5 | Very Weak Solutions: Negligible Perturbation Stability and Witnesses |
| `SobolevSymbol` | 96 | Very Weak Solutions: Time-Dependent, Sobolev, and Symbol Nets |

### Very Weak Solutions: Scalar, Normed-Space, and Smooth Spatial Nets

`PaperLib.Analysis.VeryWeakSolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/Basic.lean) · 110 public theorems · 13 definitions · 910 lines

Reusable Layer 3 foundations for Colombeau-style nets `ε ∈ Set.Ioc (0 : ℝ) 1` (and `Ioc 0 ε₀`) across scalar/normed spaces and smooth spatial functions on normed spaces and `ℝⁿ`.

**Main declarations**

- Normed-space nets: `VeryWeakSolution.IsBoundedNetOn`, `VeryWeakSolution.IsBoundedNet`, `VeryWeakSolution.IsModerateNetOn`, `VeryWeakSolution.IsModerateNet`, `VeryWeakSolution.IsNegligibleNetOn`, `VeryWeakSolution.IsNegligibleNet`, `VeryWeakSolution.IsLogModerateNet`, `VeryWeakSolution.IsLogModerateOneAddNet`, `VeryWeakSolution.exp_mul_abs_log_eq_rpow`, `VeryWeakSolution.isModerateNet_exp_mul_norm_of_isLogModerateOneAddNet`, and operator-family lemmas `VeryWeakSolution.IsModerateNet.clm_apply`, `.clm_apply_negligible`, `VeryWeakSolution.IsNegligibleNet.clm_apply_moderate`.
- Smooth spatial nets: `VeryWeakSolution.IsModerateSmoothNet`, `VeryWeakSolution.IsNegligibleSmoothNet`, `VeryWeakSolution.IsLogModerateLInftyNet`, `VeryWeakSolution.isModerateSmoothNet_iff_coordinateDeriv`, `VeryWeakSolution.isNegligibleSmoothNet_iff_coordinateDeriv`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.Basic: Colombeau-style moderate and negligible nets in scalar, normed-space, and continuous-function algebras. (110 declarations; Garetto & Ruzhansky 2014; Oberguggenberger & Kunzinger 1999; Garetto 2005)

**Sources**: [Grosser, Kunzinger, Oberguggenberger & Steinbauer 2001](https://doi.org/10.1007/978-94-015-9845-3), *Geometric Theory of Generalized Functions with Applications to General Relativity*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [Garetto 2005](https://doi.org/10.1007/s10440-005-6700-y), *Topological Structures in Colombeau Algebras: Topological C-tilde-modules and Duality Theory*; [Aragona & Biagioni 1991](https://doi.org/10.1007/bf01906598), *Intrinsic definition of the Colombeau algebra of generalized functions*; [Oberguggenberger & Kunzinger 1999](https://doi.org/10.1002/mana.1999.3212030110), *Characterization of colombeau generalized functions by their pointvalues*


### Very Weak Solutions: Regularization Scales, Scaled Mollifiers, and Proposition 2.1

`PaperLib.Analysis.VeryWeakSolution.Mollification.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/Mollification/Basic.lean) · 54 public theorems · 9 definitions · 1,299 lines

Flags: 1 formalization caveat

Reusable Layer 3 foundations for Colombeau-style regularization by scaled mollifiers, including: regularization scales and the shifted logarithmic scale `(1 + |log ε|)⁻¹`; derivative and support scaling for `ψ_ω`; and Proposition 2.1(i)–(iii) covering regularization of compactly supported distributions, smooth compactly supported functions, and high-order vanishing-moment approximation with the first-moment sharpness counterexample.

**Main declarations**

- Regularization scales: `VeryWeakSolution.IsRegularizationScale`, `VeryWeakSolution.logRegScale`, `VeryWeakSolution.isRegularizationScale_logRegScale`, `VeryWeakSolution.IsRegularizationScale.isModerateNet_inv`, `VeryWeakSolution.isLogModerateOneAddNet_inv_logRegScale`.
- Scaled mollifiers: `VeryWeakSolution.scaledMollifier`, `VeryWeakSolution.mollifyAtScale`, `VeryWeakSolution.tsupport_scaledMollifier_subset`, `VeryWeakSolution.integral_scaledMollifier`, `VeryWeakSolution.iteratedFDeriv_scaledMollifier`, `VeryWeakSolution.coordinateDeriv_scaledMollifier`.
- Distributional & smooth regularization: `VeryWeakSolution.scaledMollifierTestFunction`, `VeryWeakSolution.distributionMollify`, `VeryWeakSolution.norm_iteratedFDeriv_distributionMollify_le`, `VeryWeakSolution.isModerateSmoothNet_distributionMollify`, `VeryWeakSolution.isModerateSmoothNet_mollifyAtScale_of_contDiff`, `VeryWeakSolution.HasVanishingMoments`, `VeryWeakSolution.norm_iteratedFDeriv_mollifyAtScale_sub_le`, `VeryWeakSolution.isNegligibleSmoothNet_mollifyAtScale_sub`, and `VeryWeakSolution.exists_not_mollifyAtScale_sq_bound_of_nonzero_first_moment`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.Mollification.Basic: logarithmic regularization scales, compactly supported smooth mollifiers, and moderate distribution regularization nets. (54 declarations; Garetto & Ruzhansky 2014; Oberguggenberger & Kunzinger 1999; DiPerna & Lions 1989)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [Oberguggenberger & Kunzinger 1999](https://doi.org/10.1002/mana.1999.3212030110), *Characterization of colombeau generalized functions by their pointvalues*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### Very Weak Solutions: Sobolev Embedding and Logarithmic `L^∞` Mollification

`PaperLib.Analysis.VeryWeakSolution.Mollification.SobolevLInfty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/Mollification/SobolevLInfty.lean) · 26 public theorems · 1 definitions · 832 lines

Reusable Layer 3 foundations connecting smooth compactly supported nets to Bessel-potential Sobolev spaces `H^s(E, F)` and `C([0, T], H^s)`, bounded `L^∞` mollification at the logarithmic scale `logRegScale`, and non-vacuity/negative/active witnesses.

**Main declarations**

- Sobolev embedding for uniformly compactly supported nets: `VeryWeakSolution.norm_toBesselPotentialSpaceCLM_le_of_tsupport_subset`, `VeryWeakSolution.IsModerateSmoothNet.isModerateSobolevNet`, `VeryWeakSolution.IsNegligibleSmoothNet.isNegligibleSobolevNet`, `VeryWeakSolution.IsModerateTimeSmoothNet.isModerateTimeSobolevNet`, `VeryWeakSolution.IsNegligibleTimeSmoothNet.isNegligibleTimeSobolevNet`, `VeryWeakSolution.isModerateSobolevNet_distributionMollify`, `VeryWeakSolution.isNegligibleSobolevNet_mollifyAtScale_sub`.
- Bounded `L^∞` logarithmic mollification: `VeryWeakSolution.IsLogModerateOneAddLInftyNet`, `VeryWeakSolution.norm_mollifyAtScale_le_of_norm_le`, `VeryWeakSolution.norm_fderiv_mollifyAtScale_le_of_norm_le`, `VeryWeakSolution.isModerateSmoothNet_mollifyAtScale_of_norm_le`, `VeryWeakSolution.isLogModerateOneAddLInftyNet_fderiv_mollifyAtScale_logRegScale`, `VeryWeakSolution.isLogModerateOneAddLInftyNet_coordDeriv_mollifyAtScale_logRegScale`, `VeryWeakSolution.isModerateNet_exp_mul_norm_fderiv_mollifyAtScale_logRegScale`.
- Witnesses: `VeryWeakSolution.exists_isRegularizationScale_and_not`, `VeryWeakSolution.exists_isLogModerateOneAddLInftyNet_and_not`, `VeryWeakSolution.exists_distributionMollify_delta_witness`, `VeryWeakSolution.exists_heaviside_logRegScale_witness`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.Mollification.SobolevLInfty: Sobolev-to-L^infty embedding bounds and moderate C^infty derivative estimates under distributional mollification. (26 declarations; Garetto & Ruzhansky 2014; DiPerna & Lions 1989; Ambrosio 2004)

**Sources**: [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*


### Very Weak Solutions: Nonautonomous ODE Nets and Trajectory Moderateness

`PaperLib.Analysis.VeryWeakSolution.OdeNet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/OdeNet/Basic.lean) · 44 public theorems · 6 definitions · 1,002 lines

Foundations for parameter-dependent nonautonomous ODEs `γ'(t) = F ε t (γ t)` on `[0, T]` in real Banach spaces `E`: time-dependent normed nets, time-dependent logarithmic `L^∞` nets, trajectory moderateness, automatic bi-Lipschitz moderateness, and variational derivative integral laws for `ODE.nonautFlow`.

**Main declarations**

- Time-dependent normed nets and logarithmic `L^∞` nets: `VeryWeakSolution.IsModerateTimeNet`, `VeryWeakSolution.IsNegligibleTimeNet`, `VeryWeakSolution.isModerateTimeNet_iff_sSup`, `VeryWeakSolution.IsLogModerateTimeLInftyNet`, `VeryWeakSolution.IsLogModerateOneAddTimeLInftyNet`, and coordinate partial bridges `VeryWeakSolution.isLogModerateOneAddTimeLInftyNet_fderiv_of_coordinateDeriv`, `VeryWeakSolution.isLogModerateTimeLInftyNet_fderiv_of_coordinateDeriv`.
- Log-Lipschitz ODE trajectory moderateness and bi-Lipschitz moderateness: `VeryWeakSolution.norm_nonautFlow_le`, `VeryWeakSolution.isModerateTimeNet_nonautFlow`, `VeryWeakSolution.isModerateTimeNet_nonautFlow_of_fderiv`, `VeryWeakSolution.isModerateNet_exp_neg_mul_one_add_abs_log`, `VeryWeakSolution.isModerateNet_inv_exp_neg_mul_one_add_abs_log`, `VeryWeakSolution.bilipschitz_nonautFlow_of_isLogModerateOneAddTimeLInftyNet`.
- Variational derivative regularity and integral equations for `ODE.nonautFlow`: `VeryWeakSolution.continuousOn_iteratedFDeriv_nonautFlow`, `VeryWeakSolution.iteratedFDeriv_nonautFlow_init`, `VeryWeakSolution.iteratedFDeriv_nonautFlow_eq_integral`, `VeryWeakSolution.hasDerivAt_iteratedFDeriv_nonautFlow`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.OdeNet.Basic: parameter-dependent nonautonomous ODE nets, log-Lipschitz Jacobian bounds, and moderate flow propagation. (44 declarations; Garetto & Ruzhansky 2014; DiPerna & Lions 1989; Ambrosio 2004; Gronwall 1919)

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Cesari 1959](https://doi.org/10.1007/978-3-662-40368-6), *Asymptotic Behavior and Stability Problems in Ordinary Differential Equations*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Gronwall 1919](https://doi.org/10.2307/1967124), *Note on the Derivatives with Respect to a Parameter of the Solutions of a System of Differential Equations*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*


### Very Weak Solutions: Smooth Characteristic Flow Nets

`PaperLib.Analysis.VeryWeakSolution.OdeNet.SmoothFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/OdeNet/SmoothFlow.lean) · 11 public theorems · 1 definitions · 1,093 lines

Layer 3 theory for `C([0, T], C^∞)`-moderateness of forward and backward nonautonomous ODE characteristic flows `ODE.nonautFlow (F ε) 0 T` and compact-support and Euclidean coordinate-derivative specializations.

**Main declarations**

- Explicit derivative bounds: `VeryWeakSolution.flowDerivBound`, `VeryWeakSolution.isModerateNet_flowDerivBound`, `VeryWeakSolution.norm_iteratedFDeriv_nonautFlow_le_flowDerivBound`.
- Flow `C([0, T], C^∞)`-moderateness: `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow`, `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow_of_spaceTimeSmooth`, `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow_backward`, `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow_of_tsupport_subset`, `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow_backward_of_tsupport_subset`, `VeryWeakSolution.isModerateTimeSmoothNet_nonautFlow_of_coordinateDeriv`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.OdeNet.SmoothFlow: C([0, T], C^infty) moderateness of forward and backward characteristic flows via higher-order Gronwall estimates. (11 declarations; Garetto & Ruzhansky 2014; Ambrosio 2004; DiPerna & Lions 1989; Gronwall 1919)

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Gronwall 1919](https://doi.org/10.2307/1967124), *Note on the Derivatives with Respect to a Parameter of the Solutions of a System of Differential Equations*


### Very Weak Solutions: Negligible Perturbation Stability and Witnesses

`PaperLib.Analysis.VeryWeakSolution.OdeNet.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/OdeNet/Stability.lean) · 5 public theorems · 0 definitions · 1,259 lines

Layer 3 stability and separation results for nonautonomous ODE characteristic nets: `C([0, T], E)` and `C([0, T], C^∞)` negligible perturbation stability (`theo_book` uniqueness modulo negligible nets), compact-support specializations, and `[Nontrivial]` Banach-space witnesses separating logarithmic from polynomial spatial Jacobians.

**Main declarations**

- Negligible perturbation stability: `VeryWeakSolution.isNegligibleTimeNet_nonautFlow_sub`, `VeryWeakSolution.isNegligibleTimeSmoothNet_nonautFlow_sub`, `VeryWeakSolution.isNegligibleTimeSmoothNet_nonautFlow_sub_of_tsupport_subset`.
- Non-vacuity and sharpness witnesses: `VeryWeakSolution.exists_logLipschitz_flow_moderate_witness`, `VeryWeakSolution.exists_nonLogLipschitz_flow_not_moderate`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.OdeNet.Stability: negligible perturbation stability and log-Lipschitz versus polynomial moderateness separation witnesses for ODE nets. (5 declarations; Garetto & Ruzhansky 2014; Ambrosio 2004; DiPerna & Lions 1989; Oberguggenberger & Kunzinger 1999)

**Sources**: [Cesari 1959](https://doi.org/10.1007/978-3-662-40368-6), *Asymptotic Behavior and Stability Problems in Ordinary Differential Equations*; [Grosser, Kunzinger, Oberguggenberger & Steinbauer 2001](https://doi.org/10.1007/978-94-015-9845-3), *Geometric Theory of Generalized Functions with Applications to General Relativity*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [Ambrosio 2004](https://doi.org/10.1007/s00222-004-0367-2), *Transport equation and Cauchy problem for BV vector fields*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*; [Oberguggenberger & Kunzinger 1999](https://doi.org/10.1002/mana.1999.3212030110), *Characterization of colombeau generalized functions by their pointvalues*


### Very Weak Solutions: Time-Dependent, Sobolev, and Symbol Nets

`PaperLib.Analysis.VeryWeakSolution.SobolevSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VeryWeakSolution/SobolevSymbol.lean) · 96 public theorems · 14 definitions · 1,243 lines

Reusable Layer 3 foundations for Colombeau-style nets `ε ∈ Set.Ioc (0 : ℝ) 1` across time-dependent smooth spaces `C([0, T], C^∞)` and `C^∞([0, T] × E)`, Bessel-potential Sobolev spaces `H^{s}(E, F)` and `C([0, T], H^s)`, Hörmander symbol classes `S^m_{1,0}` and `C([0, T], S^m_{1,0})`, and non-vacuity/separation witnesses on `[Nontrivial]` carriers.

**Main declarations**

- Time-dependent smooth nets: `VeryWeakSolution.IsModerateTimeSmoothNet`, `VeryWeakSolution.IsNegligibleTimeSmoothNet`, `VeryWeakSolution.IsModerateSpaceTimeSmoothNet`, `VeryWeakSolution.IsNegligibleSpaceTimeSmoothNet`.
- Bessel-potential Sobolev nets: `VeryWeakSolution.IsModerateSobolevNet`, `VeryWeakSolution.IsNegligibleSobolevNet`, `VeryWeakSolution.IsModerateTimeSobolevNet`, `VeryWeakSolution.IsNegligibleTimeSobolevNet`, `VeryWeakSolution.isModerateTimeSobolevNet_iff_sSup`.
- Hörmander symbol nets `S^m_{1,0}`: `VeryWeakSolution.IsModerateSymbolNet`, `VeryWeakSolution.IsNegligibleSymbolNet`, `VeryWeakSolution.IsModerateTimeSymbolNet`, `VeryWeakSolution.IsNegligibleTimeSymbolNet`, `VeryWeakSolution.IsModerateSymbolNet.comp`, `VeryWeakSolution.IsModerateSmoothNet.to_symbolNet`.
- Non-vacuity and separation witnesses on `[Nontrivial]` carriers: `VeryWeakSolution.exists_isModerateNet_and_not`, `VeryWeakSolution.exists_isNegligibleNet_and_not`, `VeryWeakSolution.exists_isLogModerateNet_and_not`, `VeryWeakSolution.exists_isModerateSmoothNet_and_not`, `VeryWeakSolution.exists_isModerateTimeSmoothNet_and_not`, `VeryWeakSolution.exists_isModerateSobolevNet_and_not`, `VeryWeakSolution.exists_isModerateSymbolNet_and_not`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.VeryWeakSolution.SobolevSymbol: time-dependent and Sobolev-valued moderate/negligible symbol classes and regularization algebras for rough PDEs. (96 declarations; Garetto & Ruzhansky 2014; Garetto 2005; Oberguggenberger & Kunzinger 1999)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Garetto & Ruzhansky 2014](https://doi.org/10.1007/s00205-014-0830-1), *Hyperbolic Second Order Equations with Non-Regular Time Dependent Coefficients*; [Garetto 2005](https://doi.org/10.1007/s10440-005-6700-y), *Topological Structures in Colombeau Algebras: Topological C-tilde-modules and Duality Theory*; [Gsponer 2008](https://doi.org/10.1088/0143-0807/30/1/011), *A concise introduction to Colombeau generalized functions and their applications in classical electrodynamics*; [Oberguggenberger & Kunzinger 1999](https://doi.org/10.1002/mana.1999.3212030110), *Characterization of colombeau generalized functions by their pointvalues*


