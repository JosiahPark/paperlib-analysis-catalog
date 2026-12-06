# Conservation Law

Area `PaperLib.Analysis.ConservationLaw` of DeepMind's PaperLib: 26 modules, 776 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnisotropicKernelCalc` | 24 | Stieltjes Measure Representation and Convolution Calculus for Anisotropic Kernels |
| `BarotropicWave` | 64 | One-Dimensional Barotropic Conservation Law Elementary Waves |
| `BesselMultiplier2D` | 13 | Two-Dimensional Bessel-Potential `L²` Fourier Multipliers |
| `BrooksCorey` | 41 | Cubic Buckley–Leverett and Brooks–Corey Fractional Flows |
| `BuckleyLeverett` | 56 | Buckley–Leverett S-Shaped Fractional Flows |
| `CharacteristicFlowCalc` | 22 | One-Dimensional Characteristic Flow Calculus and Transport Tools |
| `ChordTangency` | 36 | External Chord-Tangency Bifurcations for S-Shaped Fractional Flows |
| `CompensatedCompactness` | 10 | Kružkov Sign Approximation and Periodic Weak-$*$ Space-Average Convergence |
| `ContactCoupling` | 43 | Multi-Pressure Contact Coupling and Wave-Type Classification |
| `DeltaLimit` | 36 | Self-Similar Weak and Distributional Convergence to Delta Shocks and Vacuum States |
| `DiffusiveCoord` | 39 | Diffusive Spatial Change of Variables |
| `DivCurl2D` | 3 | Two-Dimensional Murat–Tartar Div–Curl Lemma |
| `DivCurlLp` | 33 | Quantitative Two-Dimensional $L^{p'}$–$W^{-1,p}$ Div–Curl Inequality |
| `JumpFlux` | 56 | Jump-Continuous (Regulated) Fluxes and Continuous Monotone Graph Parametrizations |
| `LinearTransportFlow` | 25 | Linear Transport Characteristic Calculus |
| `LiuAdmissibility` | 56 | Majda–Pego Viscous Stability, Viscous Shock Profiles, and Liu Admissibility |
| `MuratCompactness2D` | 1 | Two-Dimensional Murat Compactness in `H⁻¹(ℝ²)` |
| `NonlinearViscositySystem` | 76 | Commuting Hyperbolic–Viscous Systems and Parabolic Rescaling |
| `NonlocalPicard` | 11 | Global Bielecki Picard Fixed-Point Theory and Maximum Principle for Nonlocal Transport |
| `NonlocalRegularity` | 2 | Uniform $W^{2,\infty}$ Regularity and Existence for Nonlocal Scalar Conservation Laws |
| `NonlocalScalar` | 45 | Nonlocal and Local Scalar Conservation Laws with Anisotropic Kernels |
| `NonlocalUniqueness` | 2 | Characteristic Representation and Classical Uniqueness for Nonlocal Scalar Conservation Laws |
| `NonlocalWellPosedness` | 4 | Global Well-Posedness for Nonlocal Conservation Laws with Non-Locality in Density and Velocity |
| `RiemannInvariant` | 42 | Multi-Dimensional Hyperbolicity, Change of Variables, and Riemann Invariants |
| `VelocityCutoff` | 18 | Clamped and Smoothly Cut-Off Velocities for Scalar Conservation Laws |
| `YoungMeasureCompactness` | 18 | Bounded Young Measures, Weak-Star Precompactness, and Tartar's Regularity Criterion |

### Stieltjes Measure Representation and Convolution Calculus for Anisotropic Kernels

`PaperLib.Analysis.ConservationLaw.AnisotropicKernelCalc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/AnisotropicKernelCalc.lean) · 24 public theorems · 6 definitions · 925 lines

Flags: 1 formalization caveat

This module develops the one-dimensional Stieltjes measure representation and derivative calculus for spatial convolutions against rescaled anisotropic kernels $\eta_\varepsilon(z) = \varepsilon^{-1}\eta(z / \varepsilon)$ satisfying `ConservationLaw.IsAnisotropicKernel`.

**Main declarations**

- `ConservationLaw.anisotropicMeasure`: finite Borel Stieltjes measure $\nu_{\eta,\varepsilon}$ associated with an anisotropic kernel $\eta$ and scale $\varepsilon > 0$.
- `ConservationLaw.isFiniteMeasure_anisotropicMeasure`, `ConservationLaw.anisotropicMeasure_Iic_zero`, `ConservationLaw.anisotropicMeasure_real_univ_le`, `ConservationLaw.anisotropicMeasure_real_Ioi_ae`, `ConservationLaw.integrable_id_anisotropicMeasure`, `ConservationLaw.integral_id_anisotropicMeasure`: structural properties of $\nu_{\eta,\varepsilon}$.
- `ConservationLaw.anisoConv`, `ConservationLaw.spatialConv_eq_anisoConv`: one-dimensional convolution $(f * \eta_\varepsilon)(x) = \int_{\mathbb{R}} f(y)\,\eta_\varepsilon(x - y)\,dy$.
- `ConservationLaw.anisoConv_mem_Icc`, `ConservationLaw.abs_anisoConv_le`, `ConservationLaw.abs_anisoConv_sub_le`: range preservation and $L^\infty$ stability.
- `ConservationLaw.hasDerivAt_anisoConv`, `ConservationLaw.abs_deriv_anisoConv_le`, `ConservationLaw.abs_deriv_anisoConv_sub_le`, `ConservationLaw.abs_deriv_anisoConv_lip`: first-derivative Stieltjes representation and quantitative bounds.
- `ConservationLaw.hasDerivAt_deriv_anisoConv`, `ConservationLaw.abs_deriv2_anisoConv_le`, `ConservationLaw.abs_deriv2_anisoConv_lip`: second-derivative Stieltjes representation and bounds.
- `ConservationLaw.deriv_anisoConv_ge_of_le`, `ConservationLaw.deriv_anisoConv_le_of_ge`: one-sided derivative barrier estimates.
- `ConservationLaw.continuousOn_spatialConv_rescaled`, `ConservationLaw.continuousOn_deriv_spatialConv_rescaled`, `ConservationLaw.continuousOn_deriv2_spatialConv_rescaled`: joint continuity on $[0, T] \times \mathbb{R}$.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*; [Keimer & Pflug 2019](https://doi.org/10.1016/j.jmaa.2019.03.063), *On approximation of local conservation laws by nonlocal conservation laws*


### One-Dimensional Barotropic Conservation Law Elementary Waves

`PaperLib.Analysis.ConservationLaw.BarotropicWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/BarotropicWave.lean) · 64 public theorems · 12 definitions · 981 lines

Flags: 11 formalization caveats

This module develops the general theory of elementary waves (shocks, rarefactions, and contact discontinuities) for one-dimensional barotropic and Cargo–LeRoux-type conservation laws with an arbitrary pressure law $P : \mathbb{R} \to \mathbb{R}$ and derivative $P' : \mathbb{R} \to \mathbb{R}$ on $(0, \infty)$.

**Main declarations**

- `ConservationLaw.soundSpeed`, `ConservationLaw.charSpeedOne`, `ConservationLaw.charSpeedThree`: barotropic sound speed $c(\rho) = \sqrt{P'(\rho)}$ and genuine-nonlinearity characteristic speeds $\lambda_1 = u - c(\rho)$ and $\lambda_3 = u + c(\rho)$.
- `ConservationLaw.shockJumpFactor`: the symmetric Hugoniot shock jump factor $(P(\rho_2) - P(\rho_1)) (\rho_1^{-1} - \rho_2^{-1})$, together with positivity, symmetry, and strict monotonicity on $[\rho_0, \infty)$.
- `ConservationLaw.backShockSpeed`, `ConservationLaw.backShockVelocity`, `ConservationLaw.frontShockSpeed`, `ConservationLaw.frontShockVelocity`: 1-shock and 3-shock speeds and post-shock velocities with dual pre-shock and post-shock identities.
- `ConservationLaw.IsCargoLeRouxRH`: three-equation Rankine–Hugoniot jump predicate for the multi-pressure Cargo–LeRoux system, with positive and negative witnesses on $\mathbb{R}$, verification for 1-shocks, contacts, and 3-shocks, and complete classification (`ConservationLaw.isCargoLeRouxRH_classification`).
- `ConservationLaw.strictConvexOn_comp_inv`, `ConservationLaw.sq_mul_deriv_lt_secant_lt_sq_mul_deriv`, `ConservationLaw.backShock_laxEntropy`, `ConservationLaw.frontShock_laxEntropy`: specific-volume convexity $\tau \mapsto P(\tau^{-1})$, secant-slope bounds, and strict Lax entropy inequalities for 1-shocks and 3-shocks.
- `ConservationLaw.rarefactionIntegral`, `ConservationLaw.backWaveCurve`, `ConservationLaw.frontWaveCurve`: combined 1-wave and 3-wave curves, monotonicity, continuity, characteristic monotonicity along rarefactions, boundary limits, and unique intersection (`ConservationLaw.existsUnique_waveCurve_inter`, `ConservationLaw.existsUnique_backWaveCurve_eq`, `ConservationLaw.existsUnique_frontWaveCurve_eq`).

**Sources**: [Lax 1973](https://doi.org/10.1137/1.9781611970562), *Hyperbolic Systems of Conservation Laws and the Mathematical Theory of Shock Waves*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Liu 1975](https://doi.org/10.1016/0022-0396(75)90091-1), *The Riemann problem for general systems of conservation laws*


### Two-Dimensional Bessel-Potential `L²` Fourier Multipliers

`PaperLib.Analysis.ConservationLaw.BesselMultiplier2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/BesselMultiplier2D.lean) · 13 public theorems · 8 definitions · 369 lines

This module defines the three self-adjoint bounded $L^2(\mathbb{R}^2, \mathbb{C})$ Fourier multipliers $T_0, T_1, T_2$ with symbols $(1 + \|\xi\|^2)^{-1/2}$, $\xi_0 (1 + \|\xi\|^2)^{-1/2}$, and $\xi_1 (1 + \|\xi\|^2)^{-1/2}$, proves their algebraic identity $T_0^2 + T_1^2 + T_2^2 = I$ and commutativity $T_1 T_2 = T_2 T_1$, relates them to the Bessel potential $J^{-1}$ on tempered distributions, and establishes Rellich compactness for $T_0$ on uniformly $L^2$-bounded compactly supported sequences converging weakly in $L^2(\mathbb{R}^2, \mathbb{C})$.

**Main declarations**

- `ConservationLaw.besselMultiplier0`, `ConservationLaw.besselMultiplier1`, `ConservationLaw.besselMultiplier2`: the bounded $L^2(\mathbb{R}^2, \mathbb{C})$ Fourier multipliers $T_0, T_1, T_2$.
- `ConservationLaw.inner_besselMultiplier0_left`, `ConservationLaw.inner_besselMultiplier1_left`, `ConservationLaw.inner_besselMultiplier2_left`: self-adjointness on $L^2(\mathbb{R}^2, \mathbb{C})$.
- `ConservationLaw.besselMultiplier1_besselMultiplier2_comm`: commutativity $T_1 T_2 = T_2 T_1$.
- `ConservationLaw.besselMultiplier0_sq_add_besselMultiplier1_sq_add_besselMultiplier2_sq`: the resolution identity $T_0^2 + T_1^2 + T_2^2 = I$.
- `ConservationLaw.toTemperedDistribution_besselMultiplier0`, `ConservationLaw.toTemperedDistribution_besselMultiplier1`, `ConservationLaw.toTemperedDistribution_besselMultiplier2`: distributional characterization of $T_0 = J^{-1}$, $2\pi i T_1 = J^{-1} \partial_0$, and $2\pi i T_2 = J^{-1} \partial_1$.
- `ConservationLaw.tendsto_besselMultiplier0_strong_of_compact_support`: Rellich compactness for $T_0$ on compactly supported weakly convergent sequences in $L^2(\mathbb{R}^2, \mathbb{C})$.

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*; [Nicolaides 1992](https://doi.org/10.1137/0729003), *Direct Discretization of Planar Div-Curl Problems*


### Cubic Buckley–Leverett and Brooks–Corey Fractional Flows

`PaperLib.Analysis.ConservationLaw.BrooksCorey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/BrooksCorey.lean) · 41 public theorems · 5 definitions · 515 lines

Flags: 4 formalization caveats

This module constructs concrete two-phase porous-media fractional flow models on the normalized saturation interval $[0, 1]$ and verifies their S-shaped geometry, smoothness, monotonicity, and chord-tangency sharpness properties under standard Lean axioms:

1. The symmetric cubic Buckley–Leverett flow $f(s) = 3 s^2 - 2 s^3$, providing a canonical S-shaped fractional flow with inflection point $s^* = 1 / 2$, non-vacuity and non-tautology witnesses for `ConservationLaw.IsSShapedFlow`, and an interior sharpness witness at $\Lambda = 1 / 2 \in [0, 1]$ where no interior chord-tangency state exists in $(0, 1 / 2) \cup (1 / 2, 1)$.
2. The quadratic Brooks–Corey fractional flow $f(s) = \frac{s^2 / \mu_w}{s^2 / \mu_w + (1 - s)^2 / \mu_o}$ for positive phase viscosities $\mu_w, \mu_o > 0$, establishing global $C^n$ (including $C^\infty$ and analytic) regularity on $\mathbb{R}$ and existence and uniqueness of the interior inflection point $s^* \in (0, 1)$ (equal to $1 / 2$ when $\mu_w = \mu_o$).
3. The general real-exponent Brooks–Corey water and oil relative permeabilities $k_{rw}(s) = s^{2 / \lambda + 3}$ and $k_{ro}(s) = (1 - s)^2 (1 - s^{2 / \lambda + 1})$ for pore-size distribution index $\lambda > 0$, together with continuity, strict monotonicity, and $[0, 1]$ range bounds of the resulting fractional flow $f_{\mathrm{BC}}$.

**Main declarations**

- `ConservationLaw.cubicBuckleyLeverett`, `ConservationLaw.isSShapedFlow_cubicBuckleyLeverett`, `ConservationLaw.not_isSShapedFlow_id`, `ConservationLaw.chordResidual_cubicBuckleyLeverett_half`, `ConservationLaw.not_exists_chordTangent_cubicBuckleyLeverett_half_left`, `ConservationLaw.not_exists_chordTangent_cubicBuckleyLeverett_half_right`: symmetric cubic Buckley–Leverett model, verification of `ConservationLaw.IsSShapedFlow` at $s^* = 1 / 2$, non-S-shapedness of the identity map, and failure of interior chord tangency at $\Lambda = 1 / 2 \in [0, 1]$.
- `ConservationLaw.quadraticBrooksCoreyFlow`, `ConservationLaw.contDiff_quadraticBrooksCoreyFlow`, `ConservationLaw.existsUnique_isSShapedFlow_quadraticBrooksCoreyFlow`, `ConservationLaw.isSShapedFlow_quadraticBrooksCoreyFlow_same`: quadratic Brooks–Corey fractional flow, global $C^n$ smoothness, unique interior inflection point $s^* \in (0, 1)$ for $\mu_w, \mu_o > 0$, and symmetry $s^* = 1 / 2$ when $\mu_w = \mu_o$.
- `ConservationLaw.brooksCoreyRelPermWater`, `ConservationLaw.brooksCoreyRelPermOil`, `ConservationLaw.brooksCoreyFlow`, `ConservationLaw.continuousOn_brooksCoreyFlow`, `ConservationLaw.strictMonoOn_brooksCoreyFlow`: general real-exponent Brooks–Corey relative permeabilities and fractional flow, continuity, strict monotonicity, and range bounds on $[0, 1]$.

**Sources**: [LeVeque 1992](https://doi.org/10.1007/978-3-0348-8629-1), *Numerical Methods for Conservation Laws*; [Gershenzon, Ritzi, Dominic et al. 2016](https://doi.org/10.1016/j.advwatres.2016.07.022), *Comparison of CO2 trapping in highly heterogeneous reservoirs with Brooks-Corey and van Genuchten type capillary pressure curves*; [Knudsen, Aker & Hansen 2002](https://doi.org/10.1023/a:1015039503551), *Bulk Flow Regimes and Fractional Flow in 2D Porous Media by Numerical Simulations*


### Buckley–Leverett S-Shaped Fractional Flows

`PaperLib.Analysis.ConservationLaw.BuckleyLeverett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/BuckleyLeverett.lean) · 56 public theorems · 4 definitions · 551 lines

Flags: 3 formalization caveats

This module develops the real-analytic and geometric theory of canonical Buckley–Leverett S-shaped fractional flows $f : \mathbb{R} \to \mathbb{R}$ on the normalized saturation interval $[0, 1]$ with an interior inflection point $s^* \in (0, 1)$, establishing derivative monotonicity, convexity/concavity, strict peak slope $f'(s^*) > 1$, unique unit-slope points in $(0, s^*)$ and $(s^*, 1)$, and the unique interior fixed point bracketed strictly between them, under standard Lean axioms.

**Main declarations**

- `ConservationLaw.IsSShapedFlow`: canonical S-shaped fractional flow predicate on $[0, 1]$ with interior inflection point $s^* \in (0, 1)$, uniqueness of $s^*$ (`ConservationLaw.IsSShapedFlow.inflection_unique`), and smooth constructor `ConservationLaw.IsSShapedFlow.of_differentiable`.
- `ConservationLaw.IsSShapedFlow.strictMonoOn_deriv`, `ConservationLaw.IsSShapedFlow.strictAntiOn_deriv`, `ConservationLaw.IsSShapedFlow.deriv2_inflection_eq_zero`, `ConservationLaw.IsSShapedFlow.strictMonoOn`, `ConservationLaw.IsSShapedFlow.strictConvexOn`, `ConservationLaw.IsSShapedFlow.strictConcaveOn`, `ConservationLaw.IsSShapedFlow.one_lt_deriv_inflection`: derivative monotonicity, vanishing of $f''(s^*)$, strict peak slope $f'(s^*) > 1$, strict monotonicity on $[0, 1]$, and strict convexity/concavity on $[0, s^*]$ and $[s^*, 1]$.
- `ConservationLaw.unitSlopeLeft`, `ConservationLaw.unitSlopeRight`, `ConservationLaw.fixedPoint`: unique unit-slope points $s_1^\dagger \in (0, s^*)$ and $s_2^\dagger \in (s^*, 1)$ with $f'(s_i^\dagger) = 1$, unique interior fixed point $s_c \in (0, 1)$ with $f(s_c) = s_c$, strict bracketing $s_1^\dagger < s_c < s_2^\dagger$, super-unit slope $1 < f'(s_c)$, and sign of $f(s) - s$ on $(0, s_c)$ and $(s_c, 1)$.

**Sources**: [LeFloch 2002](https://doi.org/10.1007/978-3-0348-8150-0), *Hyperbolic Systems of Conservation Laws*; [Knudsen, Aker & Hansen 2002](https://doi.org/10.1023/a:1015039503551), *Bulk Flow Regimes and Fractional Flow in 2D Porous Media by Numerical Simulations*; [Karlsen & Risebro 2003](https://doi.org/10.3934/dcds.2003.9.1081), *On the uniqueness and stability of entropy solutions of nonlinear degenerate parabolic equations with rough coefficients*


### One-Dimensional Characteristic Flow Calculus and Transport Tools

`PaperLib.Analysis.ConservationLaw.CharacteristicFlowCalc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/CharacteristicFlowCalc.lean) · 22 public theorems · 4 definitions · 1,029 lines

Flags: 2 formalization caveats

This module develops (under standard Lean axioms) calculus tools for one-dimensional characteristic flows and linear transport equations on $[0, T] \times \mathbb{R}$, supporting fixed-point existence, uniqueness, and $W^{2,\infty}$ regularity estimates for nonlocal and local scalar conservation laws.

**Main declarations**

- `ConservationLaw.integral_gronwall_le`, `ConservationLaw.integral_gronwall_zero`: integral Grönwall inequalities on $[0, T]$ for continuous functions.
- `ConservationLaw.extendTimeLinear`, `ConservationLaw.extendTimeLinear_eq_of_mem`, `ConservationLaw.hasDerivAt_extendTimeLinear`: two-sided linear time extension of a differentiable function from $[0, T] \times \mathbb{R}$ to $\mathbb{R} \times \mathbb{R}$.
- `ConservationLaw.hasDerivAt_of_uniform_limit_c11`: Landau–Kolmogorov uniform-limit differentiation lemma for uniformly $C^{1,1}$ sequences on $[0, T] \times \mathbb{R}$.
- `ConservationLaw.hasDerivAt_comp_char_w2`: chain rule along differentiable characteristic curves for $W^{2,\infty}([0, T] \times \mathbb{R})$ functions.
- `ConservationLaw.charFlow`, `ConservationLaw.charJacobianAt`, `ConservationLaw.charJacobian`: one-dimensional characteristic flow and its exponential Jacobian factor.
- `ConservationLaw.abs_charFlow_sub_le`, `ConservationLaw.continuousOn_charFlow`, `ConservationLaw.abs_charFlow_field_sub_le`: spacetime Lipschitz continuity and two-field perturbation bounds for `charFlow`.
- `ConservationLaw.hasDerivAt_charFlow_space`: exact spatial differentiation of `charFlow`.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*; [Carrillo, Ferreira & Precioso 2012](https://doi.org/10.1016/j.aim.2012.03.036), *A mass-transportation approach to a one dimensional fluid mechanics model with nonlocal velocity*


### External Chord-Tangency Bifurcations for S-Shaped Fractional Flows

`PaperLib.Analysis.ConservationLaw.ChordTangency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/ChordTangency.lean) · 36 public theorems · 3 definitions · 466 lines

Flags: 3 formalization caveats

This module develops the external chord-tangency bifurcation and endpoint degeneration theory for canonical Buckley–Leverett S-shaped fractional flows $f : \mathbb{R} \to \mathbb{R}$ on $[0, 1]$ with interior inflection point $s^* \in (0, 1)$, analyzing solutions to the chord-tangency equation $(s - \Lambda) f'(s) = f(s) - \Lambda$ for external reference states $\Lambda \notin [0, 1]$ and at the boundary parameters $\Lambda \in \{0, 1\}$, under standard Lean axioms.

**Main declarations**

- `ConservationLaw.chordResidual`: chord-tangency residual $R_{f,\Lambda}(s) = (s - \Lambda) f'(s) - (f(s) - \Lambda)$ measuring deviation between the characteristic speed $f'(s)$ and the secant slope $(f(s) - \Lambda) / (s - \Lambda)$ from $(\Lambda, \Lambda)$, together with `ConservationLaw.chordResidual_self`, `ConservationLaw.chordResidual_eq_zero_iff`, and `ConservationLaw.chordResidual_eq_zero_iff_deriv_eq_div`.
- `ConservationLaw.chordTangentLeft`, `ConservationLaw.chordTangentRight`: unique left and right external chord-tangency branches $s_\Lambda^1 \in (0, s^*)$ and $s_\Lambda^2 \in (s^*, 1)$ for $\Lambda < 0 \lor 1 < \Lambda$, satisfying $0 < s_\Lambda^1 < s^* < s_\Lambda^2 < 1$.
- `ConservationLaw.setOf_deriv_eq_div_eq_pair`, `ConservationLaw.setOf_chordResidual_eq_zero_eq_pair`: complete two-branch characterization of the external chord-tangency locus on $(0, 1)$ as $\{s_\Lambda^1, s_\Lambda^2\}$.
- `ConservationLaw.not_exists_chordTangent_zero_left`, `ConservationLaw.existsUnique_chordTangent_zero_right`, `ConservationLaw.not_exists_chordTangent_one_right`, `ConservationLaw.existsUnique_chordTangent_one_left`: boundary degeneration of one chord-tangency branch and unique survival of the complementary interior branch at $\Lambda = 0$ and $\Lambda = 1$.

**Sources**: [LeFloch 2002](https://doi.org/10.1007/978-3-0348-8150-0), *Hyperbolic Systems of Conservation Laws*; [Liu 1975](https://doi.org/10.1016/0022-0396(75)90091-1), *The Riemann problem for general systems of conservation laws*; [Knudsen, Aker & Hansen 2002](https://doi.org/10.1023/a:1015039503551), *Bulk Flow Regimes and Fractional Flow in 2D Porous Media by Numerical Simulations*


### Kružkov Sign Approximation and Periodic Weak-$*$ Space-Average Convergence

`PaperLib.Analysis.ConservationLaw.CompensatedCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/CompensatedCompactness.lean) · 10 public theorems · 3 definitions · 782 lines

This module collects reusable analytic primitives for scalar conservation laws:

1. **Kružkov's smoothed sign approximation**: pointwise inequality `||a| - a * Real.sign b| ≤ 2 |a - b|`, $L^1$ mollified-sign error estimates on any finite-dimensional real normed space with an additive Haar measure (both explicit modulus bound and `sSup` $L^1$-continuity modulus forms), and the weighted integral comparison estimate.
2. **Periodic weak-$*$ space-average convergence**: for a spatially $\mathbb{Z}^d$-periodic bounded measurable function on $(0, \infty) \times \mathbb{R}^d$, rescaled spatial test integrals against a compactly supported continuous unit-mass kernel converge to the integral over $(0, \infty) \times [0, 1)^d$.

**Main declarations**

- `ConservationLaw.abs_sub_mul_sign_le`: pointwise Kružkov sign-approximation inequality.
- `ConservationLaw.integral_abs_sub_mul_mollify_sign_le_of_bound`, `ConservationLaw.integral_abs_sub_mul_mollify_sign_le`: Kružkov's $L^1$ smoothed-sign estimate.
- `ConservationLaw.abs_integral_abs_mul_sub_integral_mul_mollify_le_of_bound`, `ConservationLaw.abs_integral_abs_mul_sub_integral_mul_mollify_le`: weighted Kružkov smoothed-sign comparison estimate.
- `ConservationLaw.unitCube`: the half-open unit periodicity cell $[0, 1)^d$ in `EuclideanSpace ℝ (Fin d)`, with membership, measurability, and volume API lemmas.
- `ConservationLaw.tendsto_rescaled_test_integral_periodic`: periodic weak-$*$ space-average convergence for rescaled compactly supported continuous kernels.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kružkov 1970](https://doi.org/10.1070/sm1970v010n02abeh002156), *First order quasilinear equations in several independent variables*; [Tartar 1983](https://doi.org/10.1007/978-94-009-7189-9_13), *The Compensated Compactness Method Applied to Systems of Conservation Laws*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*


### Multi-Pressure Contact Coupling and Wave-Type Classification

`PaperLib.Analysis.ConservationLaw.ContactCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/ContactCoupling.lean) · 43 public theorems · 5 definitions · 656 lines

This module develops global continuous monotone inverses of the barotropic 1-wave and 3-wave curves (`ConservationLaw.backWaveInv`, `ConservationLaw.frontWaveInv`), multi-pressure contact coupling across a linearly degenerate contact discontinuity, ordering relative to the single-pressure wave-curve intersection density, and complete wave-type classification biconditionals.

**Main declarations**

- `ConservationLaw.backWaveInv`, `ConservationLaw.frontWaveInv`: global continuous strictly monotone inverses of `ConservationLaw.backWaveCurve` and `ConservationLaw.frontWaveCurve` on $(0, \infty)$, with positivity, left/right inverse, monotonicity, continuity, and asymptotic boundary-limit lemmas.
- `ConservationLaw.totalPressure`, `ConservationLaw.contactCurveLeft`, `ConservationLaw.contactCurveRight`: total effective pressure $P(\rho) + q$ and its pullbacks along the left and right wave-curve inverses.
- `ConservationLaw.existsUnique_contactCoupledStates`, `ConservationLaw.existsUnique_contactCoupledPair`: existence and uniqueness of the intermediate velocity and contact-coupled density pair $(\rho_1, \rho_2)$.
- `ConservationLaw.contactCoupled_order_of_gt`, `ConservationLaw.contactCoupled_order_of_lt`, `ConservationLaw.contactCoupled_order_of_eq`: strict bracketing of the contact-coupled densities around the single-pressure wave-curve intersection density $\rho_k$.
- `ConservationLaw.contactCoupled_left_shock_iff`, `ConservationLaw.contactCoupled_left_rarefaction_iff`, `ConservationLaw.contactCoupled_left_const_iff`, `ConservationLaw.contactCoupled_right_shock_iff`, `ConservationLaw.contactCoupled_right_rarefaction_iff`, `ConservationLaw.contactCoupled_right_const_iff`: complete wave-type classification biconditionals for the left 1-wave and right 3-wave.

**Sources**: [Dafermos 2009](https://doi.org/10.1007/978-3-642-04048-1), *Hyperbolic Conservation Laws in Continuum Physics*; [Saurel & Abgrall 1999](https://doi.org/10.1006/jcph.1999.6187), *A Multiphase Godunov Method for Compressible Multifluid and Multiphase Flows*; [Abgrall & Karni 2001](https://doi.org/10.1006/jcph.2000.6685), *Computations of Compressible Multifluids*


### Self-Similar Weak and Distributional Convergence to Delta Shocks and Vacuum States

`PaperLib.Analysis.ConservationLaw.DeltaLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/DeltaLimit.lean) · 36 public theorems · 3 definitions · 1,417 lines

This module develops filter-polymorphic measure-theoretic convergence theorems for families of self-similar profiles `w : ι → ℝ → ℝ` concentrating mass on collapsing intervals while converging outside them to two-state Heaviside profiles or three-state vacuum-gap profiles. It establishes one-dimensional weak convergence against continuous compactly supported test functions on `ℝ`, lifts the convergence to two-dimensional spacetime `ℝ × (0, ∞)` via spatial rescaling and dominated convergence, and specializes all spacetime results to Mathlib's bundled test functions `TestFunction Ω ℝ n`.

**Main declarations**

- `ConservationLaw.heavisideStep`, `ConservationLaw.leftVacuumStep`, `ConservationLaw.rightVacuumStep`: canonical two-state Heaviside and three-state vacuum-gap step profiles, together with `_def`, evaluation, positive-time scaling, measurability, boundedness, and `Integrable` API lemmas.
- `ConservationLaw.tendsto_integral_selfSimilar_delta`: one-dimensional weak convergence of a collapsing-layer self-similar family to `heavisideStep` plus a weighted Dirac delta at `σ`.
- `ConservationLaw.tendsto_spacetime_selfSimilar_delta`, `ConservationLaw.tendsto_spacetime_selfSimilar_delta_testFunction`: two-dimensional spacetime distributional convergence along the ray `x = σ * t` against continuous compactly supported functions and `TestFunction Ω ℝ n`.
- `ConservationLaw.tendsto_integral_selfSimilar_leftVacuum_delta`, `ConservationLaw.tendsto_spacetime_selfSimilar_leftVacuum_delta`, `ConservationLaw.tendsto_spacetime_selfSimilar_leftVacuum_delta_testFunction`: one-dimensional and spacetime convergence to a left vacuum gap `(uₗ, ν)` paired with a right delta shock at `ν`.
- `ConservationLaw.tendsto_integral_selfSimilar_delta_rightVacuum`, `ConservationLaw.tendsto_spacetime_selfSimilar_delta_rightVacuum`, `ConservationLaw.tendsto_spacetime_selfSimilar_delta_rightVacuum_testFunction`: symmetric one-dimensional and spacetime convergence to a left delta shock at `ν` paired with a right vacuum gap `(ν, uᵣ)`.
- `ConservationLaw.tendsto_spacetime_selfSimilar_delta_topHat_witness`, `ConservationLaw.tendsto_spacetime_selfSimilar_leftVacuum_delta_witness`, `ConservationLaw.tendsto_spacetime_selfSimilar_delta_rightVacuum_witness`: concrete nontrivial narrowing top-hat witnesses on `ℝ` with nonzero states and nonzero Dirac weight.

**Sources**: [Zheng 2001](https://doi.org/10.1007/978-1-4612-0141-0), *Systems of Conservation Laws*; [Sheng & Zhang 1999](https://doi.org/10.1090/memo/0654), *The Riemann problem for the transportation equations in gas dynamics*; [Chen & Liu 2004](https://doi.org/10.1016/j.physd.2003.09.039), *Concentration and cavitation in the vanishing pressure limit of solutions to the Euler equations for nonisentropic fluids*


### Diffusive Spatial Change of Variables

`PaperLib.Analysis.ConservationLaw.DiffusiveCoord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/DiffusiveCoord.lean) · 39 public theorems · 4 definitions · 472 lines

Flags: 3 formalization caveats

This module defines the scalar diffusive spatial coordinate $$X(x) = \int_0^x d(z)^{-1/2}\,\mathrm{d}z$$ associated with a continuous strictly positive diffusivity profile $d : \mathbb{R} \to [c_0, m]$, establishes its regularity, strict monotonicity, linear growth bounds, global bijectivity, and smooth inverse $X^{-1}$, and constructs the induced componentwise pullback operator $\mathcal{T}(f)_i(x) = f_i(X_i(x))$ together with its algebraic inverse on vector-valued maps $\mathbb{R} \to \mathbb{R}^n$.

**Main declarations**

- `ConservationLaw.diffusiveCoord`: the scalar diffusive coordinate $X(x) = \int_0^x d(z)^{-1/2}\,\mathrm{d}z$.
- `ConservationLaw.hasDerivAt_diffusiveCoord`, `ConservationLaw.deriv_diffusiveCoord`, `ConservationLaw.continuous_diffusiveCoord`: fundamental-theorem differentiability and continuity of $X$.
- `ConservationLaw.strictMono_diffusiveCoord`, `ConservationLaw.diffusiveCoord_bounds_of_le`, `ConservationLaw.tendsto_diffusiveCoord_atTop`, `ConservationLaw.tendsto_diffusiveCoord_atBot`, `ConservationLaw.bijective_diffusiveCoord`: strict monotonicity, linear growth bounds, asymptotic limits at $\pm\infty$, and global bijectivity of $X$.
- `ConservationLaw.diffusiveCoordInv`, `ConservationLaw.strictMono_diffusiveCoordInv`, `ConservationLaw.continuous_diffusiveCoordInv`, `ConservationLaw.hasDerivAt_diffusiveCoordInv`, `ConservationLaw.deriv_diffusiveCoordInv_at`: the smooth strictly increasing inverse $X^{-1}$ and its derivative $(X^{-1})'(X(x)) = d(x)^{1/2}$.
- `ConservationLaw.diffusiveTransform`, `ConservationLaw.diffusiveTransformInv`, `ConservationLaw.diffusiveTransformInv_comp_diffusiveTransform`, `ConservationLaw.diffusiveTransform_comp_diffusiveTransformInv`: the linear componentwise pullback operator $\mathcal{T}$ on $\mathbb{R} \to \mathbb{R}^n$ and its two-sided inverse.
- `ConservationLaw.diffusiveCoord_const`, `ConservationLaw.diffusiveCoordInv_const`, `ConservationLaw.exists_nonconstant_diffusiveCoord_bijective`: explicit constant-diffusivity formulas and a non-constant smooth witness with diffusivity in $[1, 2]$.

**Sources**: [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Bianchini & Bressan 2005](https://doi.org/10.4007/annals.2005.161.223), *Vanishing viscosity solutions of nonlinear hyperbolic systems*; [Karlsen & Risebro 2003](https://doi.org/10.3934/dcds.2003.9.1081), *On the uniqueness and stability of entropy solutions of nonlinear degenerate parabolic equations with rough coefficients*


### Two-Dimensional Murat–Tartar Div–Curl Lemma

`PaperLib.Analysis.ConservationLaw.DivCurl2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/DivCurl2D.lean) · 3 public theorems · 3 definitions · 973 lines

This module proves the two-dimensional Murat–Tartar div–curl lemma for uniformly $L^\infty$-bounded sequences of planar vector fields on an open set $\Omega \subseteq \mathbb{R}^2$ whose distributional divergences are uniformly bounded of order zero on compact subsets of $\Omega$, together with the order-zero bound for nonpositive distributional divergences.

**Main declarations**

- `ConservationLaw.exists_div_orderZero_bound_of_nonneg`: nonpositive distributional divergences of uniformly $L^\infty$-bounded planar vector fields are uniformly bounded of order zero on compacts.
- `ConservationLaw.tendsto_divCurl_pairing_of_weakStar`: two-dimensional Murat–Tartar div–curl lemma against smooth compactly supported test functions $\varphi \in \mathcal{D}(\Omega, \mathbb{R})$.
- `ConservationLaw.tendsto_divCurl_pairing_of_weakStar_integrableOn`: extension of the two-dimensional div–curl limit to all $h \in L^1(\Omega)$ (weak-$*$ convergence in $L^\infty(\Omega)$).

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*; [Tartar 1983](https://doi.org/10.1007/978-94-009-7189-9_13), *The Compensated Compactness Method Applied to Systems of Conservation Laws*; [Nicolaides 1992](https://doi.org/10.1137/0729003), *Direct Discretization of Planar Div-Curl Problems*


### Quantitative Two-Dimensional $L^{p'}$–$W^{-1,p}$ Div–Curl Inequality

`PaperLib.Analysis.ConservationLaw.DivCurlLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/DivCurlLp.lean) · 33 public theorems · 10 definitions · 1,423 lines

Flags: 3 formalization caveats

This module formalizes the planar wedge product `ConservationLaw.planarWedge`, the negative Sobolev distributional divergence bound `ConservationLaw.HasWeakDivNegSobolevBound` and dual seminorms `ConservationLaw.weakDivNegSobolevENorm` / `ConservationLaw.weakDivNegSobolevNorm` on open subsets $\Omega \subseteq \mathbb{R}^2$, and the quantitative two-dimensional $L^{p'}$–$W^{-1,p}$ div–curl inequality of Ghiraldin and Lamy (*Comm. Pure Appl. Math.* **73** (2020), Lemma 4.2): for $1 < p < \infty$ with Hölder conjugate $q = p' \in (1, \infty)$ and compact $K \subseteq \Omega$, there exists $C > 0$ depending only on $(p, q, \Omega, K)$ such that for all vector fields $E, B \in L^2(\mathbb{R}^2; \mathbb{R}^2) \cap L^q(\mathbb{R}^2; \mathbb{R}^2)$ supported in $K$ with $W^{-1,p}(\Omega)$ divergence bounds $M_E, M_B$, $$ \left|\int_{\mathbb{R}^2} E(x) \wedge B(x)\,dx\right| \le C \bigl(\|E\|_{L^q(\mathbb{R}^2)} M_B + \|B\|_{L^q(\mathbb{R}^2)} M_E\bigr). $$

**Main declarations**

- `ConservationLaw.planarWedge`: the alternating planar wedge product $u \wedge v = u_0 v_1 - u_1 v_0$ on `EuclideanSpace ℝ (Fin 2)`, with bilinearity, skew-symmetry, orthogonal-turn identity `ConservationLaw.planarWedge_eq_inner_perp`, and Cauchy–Schwarz bound `ConservationLaw.abs_planarWedge_le_norm_mul_norm`.
- `ConservationLaw.HasWeakDivNegSobolevBound`, `ConservationLaw.weakDivNegSobolevENorm`, `ConservationLaw.weakDivNegSobolevNorm`: negative-order $W^{-1,p}(\Omega)$ distributional divergence bound and seminorm tested against smooth compactly supported functions in $W^{1,q}$.
- `ConservationLaw.exists_abs_integral_planarWedge_le_weakDivNegSobolev`: quantitative planar $L^q$–$W^{-1,p}$ div–curl inequality on $L^2 \cap L^q$ fields supported in $K \subseteq \Omega$.
- `ConservationLaw.exists_abs_integral_planarWedge_le_of_memLp_top`: specialization to compactly supported $L^\infty$ vector fields across all $1 < p < \infty$.
- `ConservationLaw.exists_abs_integral_planarWedge_le_of_two_le`, `ConservationLaw.exists_abs_integral_planarWedge_le_four`: supercritical $q \ge 2$ and $(p = 4/3, q = 4)$ specializations requiring no $L^\infty$ bound.
- `ConservationLaw.integral_planarWedge_smul_right_eq_zero`, `ConservationLaw.exists_smooth_compactSupport_planarWedge_pos`: collinear-vanishing and nondegenerate smooth compactly supported positive-pairing benchmarks.

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Ghiraldin & Lamy 2019](https://doi.org/10.1002/cpa.21868), *Optimal Besov Differentiability for Entropy Solutions of the Eikonal Equation*; [Anzellotti 1983](https://doi.org/10.1007/bf01781073), *Pairings between measures and bounded functions and compensated compactness*


### Jump-Continuous (Regulated) Fluxes and Continuous Monotone Graph Parametrizations

`PaperLib.Analysis.ConservationLaw.JumpFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/JumpFlux.lean) · 56 public theorems · 10 definitions · 1,468 lines

Flags: 2 formalization caveats

This module develops the general theory of jump-continuous (regulated) vector-valued functions $\varphi : \mathbb{R} \to E$ and continuous monotone parametrizations of their completed multivalued graphs.

**Main declarations**

- `ConservationLaw.IsJumpContinuous`, `ConservationLaw.leftLimit`, `ConservationLaw.rightLimit`, `ConservationLaw.jumpDiscontSet`: jump-continuity predicate, one-sided limits, and discontinuity set, with `_def`, `_iff`, and continuity characterization lemmas.
- `ConservationLaw.isJumpContinuous_of_continuous`, `ConservationLaw.IsJumpContinuous.neg`, `ConservationLaw.IsJumpContinuous.comp_neg`, `ConservationLaw.IsJumpContinuous.add`, `ConservationLaw.IsJumpContinuous.smul`, `ConservationLaw.IsJumpContinuous.add_shift`: closure properties of jump-continuous functions and their one-sided limits.
- `ConservationLaw.IsJumpContinuous.countable_jumpDiscontSet`: countability of the discontinuity set of a jump-continuous function into any metric space.
- `ConservationLaw.IsJumpContinuous.locallyBounded`: uniform norm bound on every compact interval $[a, b]$.
- `ConservationLaw.IsJumpContinuous.stronglyMeasurable`: strong Borel measurability via pointwise approximation by finite measurable step functions.
- `ConservationLaw.IsJumpGraphParam`: predicate characterizing a 1-Lipschitz monotone coercive continuous parametrization $(b, g)$ of the completed graph of $\varphi$, together with projection lemmas, surjectivity (`IsJumpGraphParam.surjective_b`), and reflection invariance (`IsJumpGraphParam.reflect`).
- `ConservationLaw.exists_continuous_monotone_graph_parametrization`: existence of a continuous monotone graph parametrization with $v - c \le b(v) \le v$, singleton fibers at continuity points, and explicit piecewise-affine interpolation on each jump interval $[a, d]$.
- `ConservationLaw.exists_isJumpContinuous_real`, `ConservationLaw.exists_isJumpContinuous_discontinuous_real`, `ConservationLaw.exists_not_isJumpContinuous_real`, `ConservationLaw.exists_isJumpGraphParam_real`, `ConservationLaw.exists_not_isJumpGraphParam_real`: positive and negative witnesses on $\mathbb{R}$.

**Sources**: [LeFloch 2002](https://doi.org/10.1007/978-3-0348-8150-0), *Hyperbolic Systems of Conservation Laws*; [Bardos, Leroux & Nedelec 1979](https://doi.org/10.1080/03605307908820117), *First order quasilinear equations with boundary conditions*; [Karlsen & Risebro 2003](https://doi.org/10.3934/dcds.2003.9.1081), *On the uniqueness and stability of entropy solutions of nonlinear degenerate parabolic equations with rough coefficients*


### Linear Transport Characteristic Calculus

`PaperLib.Analysis.ConservationLaw.LinearTransportFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/LinearTransportFlow.lean) · 25 public theorems · 1 definitions · 1,403 lines

This module develops (under standard Lean axioms) the complete one-dimensional linear transport characteristic calculus on $[0, T] \times \mathbb{R}$ for the continuity / linear transport equation $$\partial_t u(t, x) + \partial_x\bigl(a(t, x)\,u(t, x)\bigr) = 0, \qquad u(0, x) = u_0(x),$$ via the characteristic representation $$u(t, x) = u_0\bigl(\xi_a(0; t, x)\bigr)\,J_{a,b}(t, x),$$ where $\xi_a$ is `ConservationLaw.charFlow`, $J_{a,b}$ is `ConservationLaw.charJacobian`, and $b = \partial_x a$.

**Main declarations**

- `ConservationLaw.charJacobianAt_pos`, `ConservationLaw.charJacobian_pos`, `ConservationLaw.charJacobianAt_le_exp`, `ConservationLaw.charJacobian_le_exp`: positivity and exponential upper bounds for characteristic Jacobian factors.
- `ConservationLaw.continuousOn_charJacobianAt`, `ConservationLaw.continuousOn_charJacobian`, `ConservationLaw.abs_charJacobianAt_sub_le`, `ConservationLaw.abs_charJacobian_sub_le`, `ConservationLaw.abs_charJacobian_space_sub_le_weighted`: joint continuity, spacetime Lipschitz bounds, and time-weighted spatial Lipschitz bounds for characteristic Jacobians.
- `ConservationLaw.hasDerivAt_charJacobianAt_space`, `ConservationLaw.hasDerivAt_charJacobian_space`: exact spatial derivatives of characteristic Jacobians.
- `ConservationLaw.linearTransportSol`, `ConservationLaw.linearTransportSol_def`, `ConservationLaw.linearTransportSol_apply`, `ConservationLaw.linearTransportSol_zero`, `ConservationLaw.linearTransportSol_comp_charFlow`, `ConservationLaw.linearTransportSol_semigroup`: linear transport characteristic formula and semigroup identities.
- `ConservationLaw.continuousOn_linearTransportSol`, `ConservationLaw.abs_linearTransportSol_le`, `ConservationLaw.abs_linearTransportSol_space_lip_weighted`, `ConservationLaw.abs_linearTransportSol_field_sub_le`: continuity, $L^\infty$ bound, time-weighted spatial Lipschitz bound, and two-field perturbation estimate.
- `ConservationLaw.hasDerivAt_linearTransportSol_space`, `ConservationLaw.continuousOn_deriv_linearTransportSol_space`, `ConservationLaw.abs_deriv_linearTransportSol_space_lip_weighted`, `ConservationLaw.abs_deriv_linearTransportSol_time_lip`: exact spatial derivative, joint continuity, and spatial/temporal Lipschitz bounds for $\partial_x u$.
- `ConservationLaw.hasDerivWithinAt_linearTransportSol_time`: proof that `linearTransportSol` satisfies the linear transport PDE $\partial_t u + a\,\partial_x u + b\,u = 0$ on $[0, T] \times \mathbb{R}$.

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Carrillo, Ferreira & Precioso 2012](https://doi.org/10.1016/j.aim.2012.03.036), *A mass-transportation approach to a one dimensional fluid mechanics model with nonlocal velocity*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*


### Majda–Pego Viscous Stability, Viscous Shock Profiles, and Liu Admissibility

`PaperLib.Analysis.ConservationLaw.LiuAdmissibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/LiuAdmissibility.lean) · 56 public theorems · 11 definitions · 990 lines

Foundational theory for one-dimensional Riemann problems, Majda–Pego strict stability of viscosity matrices, travelling viscous shock profiles, Hugoniot shock curves, Liu's E-condition and its scalar equivalence with Oleinik's chord condition, vanishing-viscosity Riemann admissibility, and local Riemann blowup admissibility for weak solutions of hyperbolic systems of conservation laws.

**Main declarations**

- **Riemann data & shock waves**: `ConservationLaw.riemannInitialData`, `ConservationLaw.riemannShockWave`, `ConservationLaw.eVariationOn_riemannInitialData`, `ConservationLaw.riemannShockWave_scale`.
- **Majda–Pego strict stability**: `ConservationLaw.viscousSymbolMatrix`, `ConservationLaw.IsMajdaPegoStrictlyStableAt`, `ConservationLaw.isMajdaPegoStrictlyStableAt_of_commuting`, `ConservationLaw.isMajdaPegoStrictlyStableAt_of_commutingOn`.
- **Viscous shock profiles, Hugoniot curves & Liu admissibility**: `ConservationLaw.IsViscousShockProfile`, `ConservationLaw.IsViscousShockProfile.satisfiesRankineHugoniot`, `ConservationLaw.IsHugoniotCurveAt`, `ConservationLaw.SatisfiesLiuEConditionOnCurve`, `ConservationLaw.satisfiesLiuEConditionOnCurve_scalar_iff_oleinik`, `ConservationLaw.IsVanishingViscosityRiemannAdmissible`, `ConservationLaw.HasLocalRiemannBlowupAt`, `ConservationLaw.IsLiuAdmissibleJump`, `ConservationLaw.IsLiuAdmissibleWeakSolOn`.
- **Positive and negative non-degenerate witnesses** on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Liu 1975](https://doi.org/10.1016/0022-0396(75)90091-1), *The Riemann problem for general systems of conservation laws*; [Majda & Pego 1985](https://doi.org/10.1016/0022-0396(85)90107-x), *Stable viscosity matrices for systems of conservation laws*; [Bianchini & Bressan 2005](https://doi.org/10.4007/annals.2005.161.223), *Vanishing viscosity solutions of nonlinear hyperbolic systems*


### Two-Dimensional Murat Compactness in `H⁻¹(ℝ²)`

`PaperLib.Analysis.ConservationLaw.MuratCompactness2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/MuratCompactness2D.lean) · 1 public theorems · 6 definitions · 1,476 lines

This module establishes the two-dimensional Murat compactness theorem: if a uniformly $L^\infty$- bounded sequence of planar vector fields $(p_r, q_r)$ supported in a common compact set $K \subset \mathbb{R}^2$ converges weak-$*$ to $(p_0, q_0)$ and has distributional divergences uniformly bounded of order zero on $K$, then $T_1 p_r + T_2 q_r \to T_1 p_0 + T_2 q_0$ strongly in $L^2(\mathbb{R}^2, \mathbb{C})$, where $T_1, T_2$ are the Bessel-potential multipliers of order $-1$ with symbols $\xi_0 (1 + \|\xi\|^2)^{-1/2}$ and $\xi_1 (1 + \|\xi\|^2)^{-1/2}$.

**Main declarations**

- `ConservationLaw.tendsto_div_besselNegOne_strong`: two-dimensional Murat compactness in $H^{-1}(\mathbb{R}^2)$ expressed via `besselMultiplier1` and `besselMultiplier2`.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Tartar 1983](https://doi.org/10.1007/978-94-009-7189-9_13), *The Compensated Compactness Method Applied to Systems of Conservation Laws*; [DiPerna 1985](https://doi.org/10.1090/s0002-9947-1985-0808729-4), *Compensated compactness and general systems of conservation laws*; [Nicolaides & Wu 1997](https://doi.org/10.1137/s0036142994277286), *Covolume Solutions of Three-Dimensional Div-Curl Equations*


### Commuting Hyperbolic–Viscous Systems and Parabolic Rescaling

`PaperLib.Analysis.ConservationLaw.NonlinearViscositySystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlinearViscositySystem.lean) · 76 public theorems · 11 definitions · 1,279 lines

Flags: 1 formalization caveat

Foundational linear-algebraic, smoothness, and parabolic-rescaling theory for one-dimensional quasilinear strictly hyperbolic systems with nonlinear artificial viscosity: $$u_t + A(u)\, u_x = \varepsilon \bigl(B(u)\, u_x\bigr)_x.$$

**Main declarations**

- `ConservationLaw.matrixAct`, `ConservationLaw.leftEigMatrix`, `ConservationLaw.rightEigMatrix`: matrix action on `EuclideanSpace ℝ (Fin n)` and biorthogonal left/right eigenvector matrices.
- `ConservationLaw.IsStrictlyHyperbolicMatrixAt`: pointwise strict hyperbolicity, spectral expansion, diagonalization, simultaneous diagonalization for commuting matrices, and explicit inverse for commuting positive viscosity matrices.
- `ConservationLaw.IsStrictlyHyperbolicMatrixOn`, `ConservationLaw.IsPositiveViscosityMatrixOn`, `ConservationLaw.IsCommutingHyperbolicViscousOn`, and `ConservationLaw.exists_uniform_spectralGap_on_compact`: $C^\infty$-smooth matrix fields on open domains and automatic uniform spectral separation on compact subsets.
- `ConservationLaw.IsConservativeFluxJacobianOn`, `ConservationLaw.IsNonlinearViscousSolOn`, `ConservationLaw.parabolicRescale`, `ConservationLaw.spatialDilate`, and scaling laws for `eVariationOn`, `MeasureTheory.distributionalTV`, `eLpNorm`, $-\infty$-asymptotics, PDE equivalence, and parabolic time-continuity.
- Positive and negative non-degenerate witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Bianchini & Bressan 2005](https://doi.org/10.4007/annals.2005.161.223), *Vanishing viscosity solutions of nonlinear hyperbolic systems*; [Majda & Pego 1985](https://doi.org/10.1016/0022-0396(85)90107-x), *Stable viscosity matrices for systems of conservation laws*


### Global Bielecki Picard Fixed-Point Theory and Maximum Principle for Nonlocal Transport

`PaperLib.Analysis.ConservationLaw.NonlocalPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlocalPicard.lean) · 11 public theorems · 3 definitions · 1,150 lines

Flags: 1 formalization caveat

This module establishes the global existence, uniqueness, and exact characteristic maximum principle for the nonlocal transport Picard operator associated with the one-dimensional anisotropic scalar conservation law $$\partial_t u + \partial_x\bigl(V_1\bigl((V_2(u) * \eta_\varepsilon)(t, x)\bigr)\,u\bigr) = 0, \qquad u(0, x) = u_0(x),$$ on $[0, T] \times \mathbb{R}$.

**Main declarations**

- `ConservationLaw.nonlocalVel`, `ConservationLaw.nonlocalDiv`, `ConservationLaw.nonlocalPicardStep`: nonlocal transport velocity, spatial divergence, and characteristic Picard operator with `_def` and `@[simp, grind =]` `_apply` API lemmas.
- `ConservationLaw.nonlocalPicardStep_zero`: initial-value evaluation at $t = 0$.
- `ConservationLaw.nonlocalPicardStep_congr_vel`: congruence of the Picard step when velocities and divergences agree on $[0, T] \times \mathbb{R}$.
- `ConservationLaw.exists_fixedPoint_nonlocalPicard`: global existence of a bounded, continuous, spatially Lipschitz fixed point and uniform convergence of Picard iterates on $[0, T] \times \mathbb{R}$.
- `ConservationLaw.eq_of_fixedPoint_nonlocalPicard`: global uniqueness of bounded continuous spatially Lipschitz fixed points on $[0, T] \times \mathbb{R}$.
- `ConservationLaw.nonlocalPicard_mem_Icc`: exact characteristic MVT maximum principle $u(t, x) \in [\inf u_0, \sup u_0]$ for fixed points of the cut-off / clamped nonlocal Picard operator.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*; [Keimer, Pflug & Spinola 2018](https://doi.org/10.1016/j.jmaa.2018.05.013), *Existence, uniqueness and regularity of multi-dimensional nonlocal balance laws with damping*


### Uniform $W^{2,\infty}$ Regularity and Existence for Nonlocal Scalar Conservation Laws

`PaperLib.Analysis.ConservationLaw.NonlocalRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlocalRegularity.lean) · 2 public theorems · 1 definitions · 1,147 lines

This module proves global existence, uniform $W^{2,\infty}([0, T] \times \mathbb{R})$ regularity bounds independent of the kernel derivative $\eta'$ (depending on $\eta$ solely through an $L^\infty$ bound $M_\eta \ge \|\eta\|_\infty$), and the exact maximum principle $u_\varepsilon(t, x) \in [\inf u^0, \sup u^0]$ for the one-dimensional nonlocal scalar conservation law $$\partial_t u_\varepsilon(t, x) + \partial_x\bigl(V_1\bigl((V_2(u_\varepsilon) * \eta_\varepsilon)(t, x)\bigr)\, u_\varepsilon(t, x)\bigr) = 0, \qquad u_\varepsilon(0, x) = u^0(x),$$ under standard Lean axioms.

**Main declarations**

- `ConservationLaw.exists_nonlocal_w2Infty_solution_uniform`: uniform $W^{2,\infty}([0, T] \times \mathbb{R})$ existence, $\eta'$-independent bounds `HasW2InftyBounds T uε M₀ M₁ M₂`, and exact $[\inf u^0, \sup u^0]$ maximum principle for all anisotropic kernels $\eta$ with $\|\eta\|_\infty \le M_\eta$.
- `ConservationLaw.exists_nonlocal_w2Infty_solution`: single-kernel existence and maximum principle corollary.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Colombo, Crippa & Spinolo 2019](https://doi.org/10.1007/s00205-019-01375-8), *On the Singular Local Limit for Conservation Laws with Nonlocal Fluxes*; [Coclite, Coron, De Nitti et al. 2022](https://doi.org/10.4171/aihpc/58), *A general result on the approximation of local conservation laws by nonlocal conservation laws: The singular limit problem for exponential kernels*; [Keimer & Pflug 2019](https://doi.org/10.1016/j.jmaa.2019.03.063), *On approximation of local conservation laws by nonlocal conservation laws*


### Nonlocal and Local Scalar Conservation Laws with Anisotropic Kernels

`PaperLib.Analysis.ConservationLaw.NonlocalScalar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlocalScalar.lean) · 45 public theorems · 16 definitions · 863 lines

Flags: 6 formalization caveats

This module defines canonical spaces, anisotropic interaction kernels, spatial convolutions, $W^{2,\infty}$ and $W^{3,\infty}_{\mathrm{loc}}$ regularity predicates, and classical solution predicates for the one-dimensional nonlocal scalar conservation law $$\partial_t u_\varepsilon(t, x) + \partial_x\bigl(V_1\bigl((V_2(u_\varepsilon) * \eta_\varepsilon)(t, x)\bigr)\, u_\varepsilon(t, x)\bigr) = 0, \qquad u_\varepsilon(0, x) = u^0(x),$$ and its local counterpart $$\partial_t u(t, x) + \partial_x\bigl((V_1 \circ V_2)(u(t, x))\,u(t, x)\bigr) = 0, \qquad u(0, x) = u^0(x),$$ built on `MeasureTheory.convolution` and `TauCeti.PDE.IsClassicalConservationSolution`.

**Main declarations**

- `ConservationLaw.rescaledKernel`: rescaled kernel $\eta_\varepsilon(x) = \varepsilon^{-1} \eta(x / \varepsilon)$.
- `ConservationLaw.IsAnisotropicKernel`: anisotropic kernel condition requiring $\eta \in L^1(\mathbb{R}) \cap L^\infty(\mathbb{R})$, $\mathrm{supp}(\eta) \subset (-\infty, 0]$, $\int_{\mathbb{R}} \eta = 1$, $\eta \ge 0$, and monotonicity on $(-\infty, 0]$.
- `ConservationLaw.HasFiniteFirstMoment` and `ConservationLaw.firstMoment`: first-moment integrability $\int_{\mathbb{R}} |x|\,\eta(x)\,dx < \infty$ and its value.
- `ConservationLaw.spatialConv`: spatial convolution via `MeasureTheory.convolution`.
- `ConservationLaw.MemW2InftyReal`, `ConservationLaw.MemW3InftyLocReal`, `ConservationLaw.HasW2InftyBounds`, `ConservationLaw.MemW2InftySpacetime`: $W^{2,\infty}$ and $W^{3,\infty}_{\mathrm{loc}}$ regularity predicates on $\mathbb{R}$ and $[0, T] \times \mathbb{R}$.
- `ConservationLaw.initialDataInf`, `ConservationLaw.initialDataSup`, `ConservationLaw.nonlocalSignLower`, `ConservationLaw.nonlocalSignUpper`: initial-data range $[\inf u^0, \sup u^0]$ and combined sign interval $[\lambda_{\min}, \lambda_{\max}]$.
- `ConservationLaw.IsNonlocalConservationSolution` and `ConservationLaw.IsLocalConservationSolution`: classical $W^{2,\infty}([0, T] \times \mathbb{R})$ solution predicates.
- `ConservationLaw.IsLocalConservationSolution.mem_Icc_of_memW2Infty`: maximum principle $u(t, x) \in [\inf u^0, \sup u^0]$ for classical $W^{2,\infty}$ local conservation law solutions, proved along backward characteristics via `ODE.nonautFlow`.
- `ConservationLaw.expKernel`: the exponential anisotropic kernel $\eta_{\exp}(x) = e^x \mathbf{1}_{(-\infty, 0]}(x)$.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Blandin & Goatin 2015](https://doi.org/10.1007/s00211-015-0717-6), *Well-posedness of a conservation law with non-local flux arising in traffic flow modeling*; [Betancourt, Bürger, Karlsen & Tory 2011](https://doi.org/10.1088/0951-7715/24/3/008), *On nonlocal conservation laws modelling sedimentation*; [Aggarwal, Colombo & Goatin 2015](https://doi.org/10.1137/140975255), *Nonlocal Systems of Conservation Laws in Several Space Dimensions*


### Characteristic Representation and Classical Uniqueness for Nonlocal Scalar Conservation Laws

`PaperLib.Analysis.ConservationLaw.NonlocalUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlocalUniqueness.lean) · 2 public theorems · 1 definitions · 758 lines

This module proves the characteristic representation formula and uniqueness of classical $W^{2,\infty}([0, T] \times \mathbb{R})$ solutions of the one-dimensional nonlocal scalar conservation law $$\partial_t u_\varepsilon(t, x) + \partial_x\bigl(V_1\bigl((V_2(u_\varepsilon) * \eta_\varepsilon)(t, x)\bigr)\, u_\varepsilon(t, x)\bigr) = 0, \qquad u_\varepsilon(0, x) = u^0(x),$$ where $V_1, V_2 \in W^{3,\infty}_{\mathrm{loc}}(\mathbb{R})$, $\eta$ is an anisotropic interaction kernel (`ConservationLaw.IsAnisotropicKernel`), and $T, \varepsilon > 0$. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ConservationLaw.IsNonlocalConservationSolution.eq_char_representation`: exact characteristic representation $u(t, x) = u^0(\xi(0; t, x))\,J(t, x)$ for any classical $W^{2,\infty}([0, T] \times \mathbb{R})$ solution along the backward characteristic flow `ConservationLaw.charFlow` and Jacobian `ConservationLaw.charJacobian`.
- `ConservationLaw.IsNonlocalConservationSolution.eqOn`: uniqueness of classical $W^{2,\infty}([0, T] \times \mathbb{R})$ solutions sharing the same initial datum $u^0$, proved via a Grönwall estimate on $D(t) = \sup_{x \in \mathbb{R}} |u_1(t, x) - u_2(t, x)|$.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*; [Goatin & Scialanga 2016](https://doi.org/10.3934/nhm.2016.11.107), *Well-posedness and finite volume approximations of the LWR traffic flow model with non-local velocity*


### Global Well-Posedness for Nonlocal Conservation Laws with Non-Locality in Density and Velocity

`PaperLib.Analysis.ConservationLaw.NonlocalWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/NonlocalWellPosedness.lean) · 4 public theorems · 0 definitions · 422 lines

This module proves (under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`) the global well-posedness and maximum principle theorem for the one-dimensional nonlocal scalar conservation law $$\partial_t u_\varepsilon(t, x) + \partial_x\bigl(V_1\bigl((V_2(u_\varepsilon) * \eta_\varepsilon)(t, x)\bigr)\, u_\varepsilon(t, x)\bigr) = 0, \qquad u_\varepsilon(0, x) = u^0(x)$$ due to Friedrich, Göttlich, Keimer, and Pflug (2022), along with its single-kernel existence corollary and base-case and hypothesis-sharpness theorems.

**Main declarations**

- `ConservationLaw.friedrich_nonlocal_wellPosedness`: global well-posedness and maximum principle (Theorem 2.3 of Friedrich, Göttlich, Keimer, and Pflug, HYP 2022, Springer, pp. 347–357), providing for any $u^0 \in W^{2,\infty}(\mathbb{R})$ with $u^0 \ge 0$, any $V_1, V_2 \in W^{3,\infty}_{\mathrm{loc}}(\mathbb{R})$ satisfying $V_1' \ge 0$ and $V_2' \le 0$ on $[\lambda_{\min}, \lambda_{\max}]$, any $T > 0$, any $\varepsilon > 0$, and any anisotropic kernel $\eta$ bounded by $M_\eta$:
- a unique classical $W^{2,\infty}([0, T] \times \mathbb{R})$ solution $u_\varepsilon$,
- uniform $W^{2,\infty}([0, T] \times \mathbb{R})$ bounds $(M_0, M_1, M_2)$ independent of $\eta'$ and depending on $\eta$ only via $M_\eta \ge \|\eta\|_\infty$, and
- the maximum principle $\inf u^0 \le u_\varepsilon(t, x) \le \sup u^0$.
- `ConservationLaw.friedrich_nonlocal_existence_single`: single-kernel projection yielding existence, uniqueness, and the maximum principle for a fixed anisotropic kernel $\eta$.
- `ConservationLaw.nonlocal_const_wellPosedness`: explicit global existence, uniqueness, and maximum principle for constant initial data $u^0 \equiv c$.
- `ConservationLaw.not_exists_nonlocal_solution_mem_Icc_of_wrong_sign_velocity`: sharpness counterexample showing that dropping the sign assumption $V_1' \ge 0$ (even while keeping $u^0 \in W^{2,\infty}(\mathbb{R})$, $u^0 \ge 0$, $V_1, V_2 \in W^{3,\infty}_{\mathrm{loc}}(\mathbb{R})$, $V_2' \le 0$, and `IsAnisotropicKernel expKernel`) makes it impossible for any classical solution on $[0, 1] \times \mathbb{R}$ to stay within $[\inf u^0, \sup u^0]$.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Bayen, Friedrich, Keimer et al. 2022](https://doi.org/10.1137/20m1366654), *Modeling Multilane Traffic with Moving Obstacles by Nonlocal Balance Laws*; [Keimer & Pflug 2019](https://doi.org/10.1016/j.jmaa.2019.03.063), *On approximation of local conservation laws by nonlocal conservation laws*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*


### Multi-Dimensional Hyperbolicity, Change of Variables, and Riemann Invariants

`PaperLib.Analysis.ConservationLaw.RiemannInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/RiemannInvariant.lean) · 42 public theorems · 9 definitions · 860 lines

This module develops pointwise and multi-dimensional hyperbolicity for first-order quasilinear and conservation systems without strict eigenvalue separation, coordinate transformations of quasilinear systems and eigenstructures, and the relationship between Riemann invariants, sparsity of the transformed right eigenmatrix, and diagonalization of the transformed Jacobian.

**Main declarations**

- `ConservationLaw.IsHyperbolicAt`, `ConservationLaw.IsHyperbolicAt.right_mul_left`, `ConservationLaw.IsHyperbolicAt.isRightEigenpair_col`, `ConservationLaw.IsHyperbolicAt.isLeftEigenpair_row`, `ConservationLaw.IsHyperbolicAt.of_isStrictlyHyperbolicAt`, `ConservationLaw.IsHyperbolicAt.isRealDiagonalizable`, `ConservationLaw.exists_isHyperbolicAt_iff_isRealDiagonalizable`, `ConservationLaw.isHyperbolicAt_tauCeti_iff`: pointwise diagonalizable real hyperbolicity and its bridges with `PaperLib.Analysis.PDE.HyperbolicGTV.IsStrictlyHyperbolicAt`, `Matrix.IsRealDiagonalizable`, and `PaperLib.PDE.IsHyperbolicAt`.
- `ConservationLaw.directionalFlux`, `ConservationLaw.directionalJacobian`, `ConservationLaw.directionalJacobian_eq_jacobianMatrix_directionalFlux`, `ConservationLaw.IsMultiDimHyperbolicAt`, `ConservationLaw.IsMultiDimHyperbolicOn`: directional flux, directional Jacobian matrix, Fréchet linearity identity, and unit-sphere multi-dimensional hyperbolicity.
- `ConservationLaw.transformedJacobian`, `ConservationLaw.transformedRightEig`, `ConservationLaw.transformedLeftEig`, `ConservationLaw.IsHyperbolicAt.changeOfVars`, `ConservationLaw.satisfiesQuasilinearSystem_changeOfVars`: transformed Jacobian and eigenmatrices, invariance of hyperbolicity, and PDE equivalence under state transformations.
- `ConservationLaw.transformedRightEig_jacobianMatrix_eq_zero`, `ConservationLaw.diagonal_of_isRiemannInvariant_offDiag`, `ConservationLaw.diagonal_of_isRiemannInvariant`: sparsity of the transformed right eigenmatrix and simultaneous diagonalization theorems under `PaperLib.PDE.VolpertHyperbolic.IsRiemannInvariantOn`.
- `ConservationLaw.transformedJacobian_eq_zero_of_isRiemannInvariant_fin_two`, `ConservationLaw.exists_not_diag_transformedJacobian_of_isRiemannInvariant_fin_two`, `ConservationLaw.exists_transformedJacobian_ne_zero_of_isRiemannInvariant`: $2 \times 2$ rigidity, $2 \times 2$ off-diagonal non-diagonalization, and $3 \times 3$ same-entry non-vanishing counterexample, together with positive and negative witnesses for `IsHyperbolicAt`, `IsMultiDimHyperbolicAt`, and `IsMultiDimHyperbolicOn`.

**Sources**: [Bressan 2000](https://doi.org/10.1093/oso/9780198507000.001.0001), *Hyperbolic Systems of Conservation Laws*; [Lax 1957](https://doi.org/10.1002/cpa.3160100406), *Hyperbolic systems of conservation laws II*; [Liu 1975](https://doi.org/10.1016/0022-0396(75)90091-1), *The Riemann problem for general systems of conservation laws*


### Clamped and Smoothly Cut-Off Velocities for Scalar Conservation Laws

`PaperLib.Analysis.ConservationLaw.VelocityCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/VelocityCutoff.lean) · 18 public theorems · 4 definitions · 444 lines

This module provides two interval-preserving velocity modification constructions on $\mathbb{R}$ used to localize monotonicity and $W^{3,\infty}_{\mathrm{loc}}$ regularity of velocity functions $V : \mathbb{R} \to \mathbb{R}$ from a compact interval $[a, b]$ to all of $\mathbb{R}$:

1. **Clamped velocity** `ConservationLaw.clampVelocity`: $\xi \mapsto V(\max(a, \min(b, \xi)))$, which agrees with $V$ on $[a, b]$, takes values in $V([a, b])$, and extends monotonicity, uniform bounds, and Lipschitz estimates globally while preserving continuity.
2. **Smooth compactly supported cutoff** `ConservationLaw.smoothVelocityCutoff`: multiplying $V$ by a smooth bump function equal to $1$ on a neighborhood of $[a, b]$, which agrees with $V$ together with all derivatives on $[a, b]$ and maps $W^{3,\infty}_{\mathrm{loc}}(\mathbb{R})$ into the global space $W^{3,\infty}(\mathbb{R})$ (`ConservationLaw.MemW3InftyGlobal`).

**Main declarations**

- `ConservationLaw.clampVelocity`: clamped velocity $\xi \mapsto V(\max(a, \min(b, \xi)))$.
- `ConservationLaw.clampVelocity_eq_of_mem`, `ConservationLaw.clampVelocity_mem_image`, `ConservationLaw.antitone_clampVelocity`, `ConservationLaw.abs_clampVelocity_sub_le`, `ConservationLaw.continuous_clampVelocity`, `ConservationLaw.abs_clampVelocity_le`: agreement, range, monotonicity, Lipschitz, continuity, and uniform bound properties of `clampVelocity`.
- `ConservationLaw.MemW3InftyGlobal`: global $W^{3,\infty}(\mathbb{R})$ regularity predicate (twice continuously differentiable with globally bounded $V, V', V''$ and globally Lipschitz $V''$).
- `ConservationLaw.smoothVelocityCutoff`: smooth compactly supported velocity cutoff equal to $V$ in a neighborhood of $[a, b]$.
- `ConservationLaw.smoothVelocityCutoff_eq_on`, `ConservationLaw.deriv_smoothVelocityCutoff_eq_on`, `ConservationLaw.deriv2_smoothVelocityCutoff_eq_on`, `ConservationLaw.smoothVelocityCutoff_memW3InftyGlobal`: local agreement up to second derivatives on $[a, b]$ and global $W^{3,\infty}(\mathbb{R})$ regularity.

**Sources**: [Holden & Risebro 2011](https://doi.org/10.1007/978-3-642-23911-3), *Front Tracking for Hyperbolic Conservation Laws*; [Keimer & Pflug 2017](https://doi.org/10.1016/j.jde.2017.05.015), *Existence, uniqueness and regularity results on nonlocal balance laws*; [Keimer & Pflug 2019](https://doi.org/10.1016/j.jmaa.2019.03.063), *On approximation of local conservation laws by nonlocal conservation laws*


### Bounded Young Measures, Weak-Star Precompactness, and Tartar's Regularity Criterion

`PaperLib.Analysis.ConservationLaw.YoungMeasureCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ConservationLaw/YoungMeasureCompactness.lean) · 18 public theorems · 4 definitions · 1,465 lines

This module develops the theory of bounded measure-valued functions (`MV(Ω)`) and weak-$*$ sequential precompactness on arbitrary open domains `Ω` in finite-dimensional real normed spaces, building directly on `MeasureTheory.IsYoungMeasure` and `MeasureTheory.youngPairing` from `PaperLib.Analysis.CalculusOfVariations.YoungMeasure`:

1. **Bounded Young measures (`IsBoundedYoungMeasure`)**: defines `MeasureTheory.IsBoundedYoungMeasure μ ν R` as a Young measure `ν : α → Measure ℝ` with `0 ≤ R` and `ν x (Set.Icc (-R) R)ᶜ = 0` for `μ`-a.e. `x`. Proves monotonicity in `R`, closure under Dirac embeddings and continuous pushforwards, `L^∞(μ)` pairing bounds against continuous test functions (`IsBoundedYoungMeasure.ae_memLp_top_youngPairing`), and non-vacuity / non-tautology witnesses on `ℝ`.
2. **Weak-$*$ sequential precompactness (`exists_subseq_tendsto_youngMeasure_of_sigmaFinite`, `exists_subseq_tendsto_youngMeasure`)**: every uniformly bounded sequence of Young measures admits a strictly increasing subsequence converging weak-$*$ in `L^∞` against all continuous test functions `p : ℝ → ℝ` and all `L¹` spatial test functions `h` to a bounded Young measure with the same support radius `R`.
3. **Tartar's regularity characterization (`tendsto_l1loc_iff_isDirac_youngMeasure`, `exists_subseq_tendsto_youngMeasure_dirac`)**: a weak-$*$ Young-measure limit `ν₀` of a uniformly bounded sequence `u_k` is almost everywhere equal to the Dirac mass `δ_{u₀(x)}` if and only if `u_k → u₀` strongly in `L¹_loc(Ω)`.

**Main declarations**

- `MeasureTheory.IsBoundedYoungMeasure`, `MeasureTheory.isBoundedYoungMeasure_iff`, `MeasureTheory.IsBoundedYoungMeasure.isYoungMeasure`, `MeasureTheory.IsBoundedYoungMeasure.nonneg`, `MeasureTheory.IsBoundedYoungMeasure.ae_measure_compl_Icc_eq_zero`, `MeasureTheory.IsBoundedYoungMeasure.mono`, `MeasureTheory.IsBoundedYoungMeasure.dirac`, `MeasureTheory.IsBoundedYoungMeasure.map`, `MeasureTheory.IsBoundedYoungMeasure.ae_memLp_top_youngPairing`, `MeasureTheory.exists_isBoundedYoungMeasure_real`, `MeasureTheory.exists_not_isBoundedYoungMeasure_real`
- `MeasureTheory.exists_subseq_tendsto_youngMeasure_of_sigmaFinite`, `MeasureTheory.exists_subseq_tendsto_youngMeasure`
- `MeasureTheory.tendsto_l1loc_iff_isDirac_youngMeasure`, `MeasureTheory.exists_subseq_tendsto_youngMeasure_dirac`

**Sources**: [Pedregal 1997](https://doi.org/10.1007/978-3-0348-8886-8), *Parametrized Measures and Variational Principles*; [Kinderlehrer & Pedregal 1991](https://doi.org/10.1007/bf00375279), *Characterizations of young measures generated by gradients*; [Kinderlehrer & Pedregal 1992](https://doi.org/10.1137/0523001), *Weak Convergence of Integrands and the Young Measure Representation*; [Kinderlehrer & Pedregal 1994](https://doi.org/10.1007/bf02921593), *Gradient Young measures generated by sequences in Sobolev spaces*


