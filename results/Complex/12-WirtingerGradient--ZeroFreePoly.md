# Complex — WirtingerGradient – ZeroFreePoly

Area `PaperLib.Analysis.Complex` of DeepMind's PaperLib: 910 modules, 28,750 public theorems, 4,356 definitions. This file is part 12 of 12 (16 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WirtingerGradient` | 48 | Coordinate Wirtinger Calculus, Rayleigh-Quotient Gradients, and Unit-Circle Ascent |
| `WirtingerJacobian` | 34 | Coordinate Wirtinger Derivatives, Jacobian Matrices, and Calculus Rules |
| `WirtingerMeanValue` | 15 | Wirtinger Integral Mean Value Theorem and Real-Valued Hermitian Calculus |
| `WirtingerPoincare` | 103 | One-Variable Wirtinger Calculus and Planar Poincaré Integration |
| `WolffDenjoy` | 60 | Denjoy–Wolff Iteration, Wolff's Lemma, and Cowen's Classification |
| `WolffDenjoy/ConformalChart` | 45 | Upper Half-Plane Sectors, Conformal Chart Rigidity, and Hyperbolic Disk Maps |
| `WolffDenjoy/ErgodicRates` | 28 | Quantitative Denjoy–Wolff Rates, Hyperbolic Decay, and Poisson Harnack Bounds |
| `WolffDenjoy/ExtremalRate` | 5 | Extremal Hyperbolic Rates: UHP and Disk Koenigs Criteria |
| `WolffDenjoy/HerglotzRate` | 16 | General Nevanlinna Lifts and the Cruz-Zamorano–Zarvalis UHP Herglotz Criterion |
| `WolffDenjoy/KoenigsSector` | 5 | Koenigs Linearization and Sector Inversion on the Upper Half-Plane |
| `WolffDenjoyStability` | 14 | Stability of Interior Denjoy–Wolff Convergence for Left Iterated Function Systems |
| `ZTransform` | 71 | Bilateral and Unilateral $\mathcal{Z}$-Transforms |
| `ZeroFreeOrder` | 7 | Exponential Representation of Zero-Free Entire Functions of Finite Order |
| `ZeroFreePoly/ConformalMap` | 13 | Explicit Conformal Polynomial Maps into Unit-Interval Neighborhoods |
| `ZeroFreePoly/LogApprox` | 16 | Quantitative Polynomial Approximation of Logarithms of Zero-Free Polynomials |
| `ZeroFreePoly/Neighborhood` | 20 | Complex Unit-Interval Neighborhoods |

### Coordinate Wirtinger Calculus, Rayleigh-Quotient Gradients, and Unit-Circle Ascent

`PaperLib.Analysis.Complex.WirtingerGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WirtingerGradient.lean) · 48 public theorems · 8 definitions · 768 lines

Coordinate Wirtinger differential calculus on `ι → ℂ`, gradients of Hermitian quadratic forms and generalized Rayleigh-quotient logarithms, and unit-circle projected gradient ascent on `(S¹)^ι`:

1. **Coordinate Wirtinger operators**: `Complex.coordWirtingerDeriv`, `Complex.coordConjWirtingerDeriv`, and `Complex.conjWirtingerGrad`, with linearity, Leibniz product rule, quotient rule, and real-scalar chain rule `coordConjWirtingerDeriv_ofReal_comp`.
2. **Real Fréchet differential expansion and directional ascent**: decomposition of `fderiv ℝ f z h` and the real directional identity `Df(z)[h] = 2 ∑ i, Re(conj (∇_{conj z} f(z))_i * h_i)`.
3. **Hermitian quadratic forms and generalized Rayleigh-quotient logarithms**: exact conjugate Wirtinger gradient `∇_{conj z} (zᴴ M z) = M z` and the coordinate gradient of `w ↦ log₂(1 + Re(wᴴ B w) / Re(wᴴ A w))` for Hermitian `B` and positive-definite `A`.
4. **Unit-circle phase projection (`Complex.unitCircleProj`) and projected gradient ascent**: normalization `z / ‖z‖` away from `0`, directional derivative at `μ = 0` along `v_i ↦ unitCircleProj (v_i + μ g_i)` on `(S¹)^ι`, and strict local ascent along `∇_{conj z} f(v)`.
5. **Non-vacuity and sharpness witnesses on `Fin 2`**: explicit non-diagonal complex Hermitian matrices and non-real unit-modulus vectors exhibiting positive Rayleigh-quotient projected ascent, radial stationarity, and necessity of Hermitian symmetry for real-part quadratic forms.

**Main declarations**

- `Complex.coordWirtingerDeriv`, `Complex.coordConjWirtingerDeriv`, `Complex.conjWirtingerGrad`
- `Complex.coordConjWirtingerDeriv_mul`, `Complex.coordConjWirtingerDeriv_div`, `Complex.coordConjWirtingerDeriv_ofReal_comp`
- `Complex.fderiv_apply_eq_sum_coordWirtingerDeriv`, `Complex.fderiv_ofReal_apply_eq_two_mul_sum_re`
- `Complex.differentiable_dotProduct_mulVec`, `Complex.conjWirtingerGrad_dotProduct_mulVec`, `Complex.conjWirtingerGrad_ofReal_re_dotProduct_mulVec`, `Complex.conjWirtingerGrad_log_one_add_rayleigh`
- `Complex.unitCircleProj`, `Complex.norm_unitCircleProj`, `Complex.unitCircleProj_eq_div_norm`, `Complex.hasDerivAt_comp_unitCircleProj`, `Complex.hasDerivAt_comp_unitCircleProj_grad`, `Complex.exists_pos_lt_comp_unitCircleProj_grad`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for coordinate Wirtinger differential calculus, Rayleigh-quotient gradients, and unit-circle projected gradient ascent. (48 declarations; Li & Adali 2010; Horn & Johnson 2012)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Li & Adali 2010](https://doi.org/10.1109/tsp.2010.2077630), *Algorithms for Complex ML ICA and Their Stability Analysis Using Wirtinger Calculus*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Coordinate Wirtinger Derivatives, Jacobian Matrices, and Calculus Rules

`PaperLib.Analysis.Complex.WirtingerJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WirtingerJacobian.lean) · 34 public theorems · 4 definitions · 711 lines

Coordinate Wirtinger partial derivatives, Wirtinger Jacobian matrices, real-coordinate conversion and recovery formulas, product/conjugation/modulus/chain rules (including the multivariate Wirtinger Jacobian matrix chain rule), and concrete evaluation witnesses under standard Lean axioms.

**Main declarations**

- **Coordinate Wirtinger derivatives and Jacobian matrices**: `Complex.wirtingerCoord`, `Complex.conjWirtingerCoord`, `Complex.wirtingerJacobian`, `Complex.conjWirtingerJacobian`, together with untagged `_def` and `@[simp, grind =]` `_apply` lemmas.
- **Real-coordinate conversion and recovery**: `Complex.wirtingerPartial_eq_deriv_real_sub_I_mul_imag`, `Complex.wirtingerConjPartial_eq_deriv_real_add_I_mul_imag`, `Complex.deriv_realPart_eq_wirtingerPartial_add_wirtingerConjPartial`, `Complex.deriv_imagPart_eq_I_mul_wirtingerPartial_sub_wirtingerConjPartial`, `Complex.wirtingerCoord_eq_deriv_real_sub_I_mul_imag`, `Complex.conjWirtingerCoord_eq_deriv_real_add_I_mul_imag`, `Complex.deriv_realCoord_eq_wirtingerCoord_add_conjWirtingerCoord`, `Complex.deriv_imagCoord_eq_I_mul_wirtingerCoord_sub_conjWirtingerCoord`.
- **Product, conjugation, modulus, and chain rules**: `Complex.wirtingerDeriv_fun_mul`, `Complex.wirtingerDeriv_star_apply`, `Complex.conjWirtingerDeriv_star_apply`, `Complex.wirtingerDeriv_norm_apply`, `Complex.conjWirtingerDeriv_norm_apply`, `Complex.wirtingerCoord_norm`, `Complex.conjWirtingerCoord_norm`, `Complex.wirtingerDeriv_comp_apply`, `Complex.conjWirtingerDeriv_comp_apply`, `Complex.wirtingerCoord_comp`, `Complex.conjWirtingerCoord_comp`, `Complex.wirtingerJacobian_comp`, `Complex.conjWirtingerJacobian_comp`.
- **Concrete non-trivial witnesses**: `Complex.wirtingerPartial_normSq_witness`, `Complex.wirtingerConjPartial_normSq_witness`, `Complex.wirtingerPartial_norm_witness`, `Complex.wirtingerConjPartial_norm_witness`, `Complex.wirtingerJacobian_finTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for coordinate Wirtinger partial derivatives, Wirtinger Jacobian matrices, and multivariate chain rules. (34 declarations; Li & Adali 2010; Hörmander 1973)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Li & Adali 2010](https://doi.org/10.1109/tsp.2010.2077630), *Algorithms for Complex ML ICA and Their Stability Analysis Using Wirtinger Calculus*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*


### Wirtinger Integral Mean Value Theorem and Real-Valued Hermitian Calculus

`PaperLib.Analysis.Complex.WirtingerMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WirtingerMeanValue.lean) · 15 public theorems · 0 definitions · 417 lines

This module extends `TauCeti.Analysis.Complex.Wirtinger.Basic` with:

1. **Integral Wirtinger Mean Value Theorem**: for any real-valued function `φ : V → ℝ` on a complex normed space that is real-differentiable along a segment `[y, x]` with interval-integrable directional derivative, the increment `φ x - φ y` equals twice the real part of the line integral of either Wirtinger derivative `∂(ofReal ∘ φ)` or `\bar∂(ofReal ∘ φ)` along `[y, x]`.
2. **Real inner-product Wirtinger gradients and descent majorization**: when `φ` has a Wirtinger gradient `g : V → V` on a complex inner-product space (`fderiv ℝ φ z v = 2 * (⟪g z, v⟫_ℂ).re`), yielding `φ x - φ y = 2 ∫₀¹ ⟪x - y, g(y + t(x - y))⟫_ℂ.re dt` and quadratic majorization under Lipschitz variation of `g` along the segment.
3. **Complex squared inner-product and radial-composition derivatives**: exact strict Fréchet derivatives and Wirtinger derivatives of `x ↦ ‖⟪a, x⟫_ℂ‖ ^ 2` and `x ↦ ψ (‖⟪a, x⟫_ℂ‖ ^ 2)` on arbitrary complex inner-product spaces (without requiring `InnerProductSpace ℝ V`).
4. **Non-vacuity and sharpness witnesses**: verification on `z ↦ ‖z‖ ^ 2` and non-differentiability of `z ↦ ‖z‖` at `0`.

**Main declarations**

- `Complex.integral_wirtingerDeriv_add_conjWirtingerDeriv_eq_sub`
- `Complex.two_mul_integral_re_conjWirtingerDeriv_eq_sub`
- `Complex.two_mul_integral_re_wirtingerDeriv_eq_sub`
- `Complex.two_mul_integral_re_inner_eq_sub`
- `Complex.le_add_two_re_inner_add_mul_norm_sq`
- `Complex.hasStrictFDerivAt_normSq_inner`, `Complex.fderiv_normSq_inner_apply`
- `Complex.hasFDerivAt_comp_normSq_inner`, `Complex.fderiv_comp_normSq_inner_apply`
- `Complex.conjWirtingerDeriv_ofReal_eq_inner`, `Complex.wirtingerDeriv_ofReal_eq_inner`
- `Complex.conjWirtingerDeriv_ofReal_comp_normSq_inner_apply`, `Complex.wirtingerDeriv_ofReal_comp_normSq_inner_apply`
- `Complex.exists_nontrivial_wirtingerMeanValue_witness`, `Complex.not_differentiableAt_norm_complex_zero`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the integral Wirtinger mean value theorem and real-valued Hermitian differential calculus on complex normed spaces. (15 declarations; Li & Adali 2010; Lang 1999)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Li & Adali 2010](https://doi.org/10.1109/tsp.2010.2077630), *Algorithms for Complex ML ICA and Their Stability Analysis Using Wirtinger Calculus*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*


### One-Variable Wirtinger Calculus and Planar Poincaré Integration

`PaperLib.Analysis.Complex.WirtingerPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WirtingerPoincare.lean) · 103 public theorems · 6 definitions · 811 lines

One-variable holomorphic and antiholomorphic Wirtinger operators `∂_z` and `∂_{\bar z}` for maps from `ℂ` into complex normed spaces and into `ℝ`, uniqueness up to additive constants on preconnected open planar domains, and global `C^2` Poincaré integration on simply connected open planar domains.

**Main declarations**

- `Complex.wirtingerZ`, `Complex.wirtingerBarZ`: one-variable Wirtinger derivatives of maps `f : ℂ → E` into a complex normed space `E`, with Fréchet decomposition, linearity, scalar product rule, Cauchy--Riemann characterizations, smoothness, coordinate projections, and scalar `ℂ → ℂ` algebra, chain, reciprocal, and exponential rules.
- `Complex.realWirtingerZ`, `Complex.realWirtingerBarZ`, `Complex.realWirtingerZZBar`: first- and mixed second-order Wirtinger derivatives of real potentials `P : ℂ → ℝ`, with Levi-form and planar Laplacian (`4 P_{z\bar z} = P_{uu} + P_{vv}`) identities.
- `Complex.eq_add_const_of_realWirtingerZ_eq`, `Complex.eq_add_const_pi_of_realWirtingerZ_eq`: uniqueness up to additive constants on preconnected open subsets of `ℂ`.
- `Complex.exists_contDiffOn_realWirtingerZ_eq`, `Complex.exists_contDiffOn_pi_realWirtingerZ_eq`: global `C^2` planar Poincaré integration on simply connected open subsets of `ℂ`.
- `Complex.realWirtingerZZBar_normSq`, `Complex.not_exists_realWirtingerZ_eq_I_div_two_mul_on_compl_singleton_zero`: quadratic witness and topological obstruction on `ℂ \ {0}` showing sharpness of simple connectedness.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for one-variable Wirtinger operators d_z and d_bar_z and global C^2 planar Poincaré integration. (102 declarations; Range 1986; Krantz 2001)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Range 1986](https://doi.org/10.1007/978-1-4757-1918-5), *Holomorphic Functions and Integral Representations in Several Complex Variables*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*


### Denjoy–Wolff Iteration, Wolff's Lemma, and Cowen's Classification

`PaperLib.Analysis.Complex.WolffDenjoy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy.lean) · 60 public theorems · 7 definitions · 1,419 lines

Builds on `PaperLib.Analysis.Complex.AngularDerivative` and `PaperLib.Analysis.Complex.HyperbolicDomain` to develop:

1. Elliptic–non-elliptic Denjoy–Wolff dichotomy and Schwarz contraction at interior fixed points.
2. Horocycles, tangent open discs, and Wolff's lemma on `Metric.ball (0 : ℂ) 1` and `ℍ`.
3. Intrinsic hyperbolic-step criterion for angular derivative `δ < 1`.
4. Absorbing domains, fundamental sets, (under standard Lean axioms) Cowen type uniqueness & iterate invariance, and explicit rational witnesses for all four dynamical types.

**Public declarations** (extracted from source; the module docstring lists none)

`denjoy_wolff_of_not_eqOn_id`, `exists_fixedPt_or_denjoy_wolff_sphere`, `pseudoHyperbolicExpr_map_le_of_fixedPt`, `domainHyperbolicDist_map_lt_of_fixedPt`, `mapsTo_domainHyperbolicBall_of_fixedPt`, `mapsTo_ball_of_map_zero`, `horocycleRegion`, `horocycleRegion_def`, `mem_horocycleRegion_iff`, `horocycleRegion_subset_ball`, `horocycleRegion_mono`, `ball_tangent_eq_horocycleRegion`, `eq_one_sub_mul_of_dist_eq_of_norm_add_eq`, `ball_eq_horocycleRegion_of_tangent`, `mem_horocycleRegion_iff_re_cayley_gt`, `mem_ball_tangent_iff_re_cayley_gt`, `one_sub_mul_mem_horocycleRegion`, `zero_notMem_horocycleRegion_one_half`, `wolff_lemma`, `wolff_lemma_ball`, `uhp_im_le_of_tendsto_cobounded`, `uhp_mapsTo_im_gt`, `uhp_im_lt_of_eq`, `uhp_im_lt_of_rightInv`, `hyperbolicDist_iterate_antitone`, `hasAngularDerivAt_lt_one_iff_exists_le_hyperbolicDist`, `IsAbsorbingDomain`, `isAbsorbingDomain_def`, `isAbsorbingDomain_iff`, `IsAbsorbingDomain.isOpen`, `IsAbsorbingDomain.isConnected`, `IsAbsorbingDomain.nonempty`, `IsAbsorbingDomain.subset`, `IsAbsorbingDomain.mapsTo`, `IsAbsorbingDomain.exists_iterate_mapsTo`, `IsAbsorbingDomain.iterate`, `IsFundamentalSet`, `isFundamentalSet_def`, `isFundamentalSet_iff`, `IsFundamentalSet.isAbsorbingDomain` …

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Denjoy–Wolff iteration on the unit disc, Wolff's horocycle lemma, and Cowen's linear-fractional model classification. (60 declarations; Cowen 1981; Pommerenke 1979; Beardon 1990)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Cowen 1981](https://doi.org/10.1090/s0002-9947-1981-0607108-9), *Iteration and the solution of functional equations for functions analytic in the unit disk*; [Pommerenke 1979](https://doi.org/10.1112/jlms/s2-19.3.439), *On the Iteration of Analytic Functions in a Halfplane, I*; [Beardon 1990](https://doi.org/10.1112/jlms/s2-41.1.141), *Iteration of Contractions and Analytic Maps*


### Upper Half-Plane Sectors, Conformal Chart Rigidity, and Hyperbolic Disk Maps

`PaperLib.Analysis.Complex.WolffDenjoy.ConformalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy/ConformalChart.lean) · 45 public theorems · 4 definitions · 1,092 lines

Builds on `PaperLib.Analysis.Complex.AngularDerivative` and `PaperLib.Analysis.Complex.HyperbolicDomain` to develop:

1. **Upper half-plane sectors & Cayley conformal-chart rigidity**: `Complex.uhpSector`, equivalence between approaching `cobounded ℂ` in `uhpSector c` and approaching `τ ∈ sphere 0 1` in `stolzRegion τ M` under `z ↦ I * (τ + z) / (τ - z)`, and affine rigidity `Complex.aut_uhp_eq_affine_of_tendsto_cobounded` (and its disc-to-UHP corollary).
2. **Hyperbolic disk self-maps, non-tangential orbit convergence, and extremal hyperbolic rate**: `Complex.IsHyperbolicDiskMap`, equivalence with `HasAngularDerivAt`, non-tangential orbit containment `Complex.uhp_orbit_sector_uniform` and `Complex.IsHyperbolicDiskMap.exists_stolzRegion_iterate`, `Complex.HasExtremalHyperbolicRateOn`, `Complex.HasExtremalHyperbolicRate`, basepoint and initial-point independence, and conformal-isometry transfer.

**Main declarations**

- `Complex.uhpSector`, `Complex.uhpSector_def`, `Complex.mem_uhpSector_iff`, `Complex.tendsto_cayley_cobounded_uhpSector`, `Complex.tendsto_invCayley_nhdsWithin_stolzRegion`, `Complex.tendsto_cayley_uhpSector_iff_tendsto_stolzRegion`, `Complex.hasNontangentialLimit_iff_tendsto_uhpSector`.
- `Complex.aut_uhp_eq_affine_of_tendsto_cobounded`, `Complex.biholomorph_ball_uhp_eq_affine_cayley_of_tendsto_cobounded`.
- `Complex.IsHyperbolicDiskMap`, `Complex.isHyperbolicDiskMap_iff_hasAngularDerivAt`, `Complex.uhp_orbit_sector_uniform`, `Complex.IsHyperbolicDiskMap.exists_stolzRegion_iterate`.
- `Complex.HasExtremalHyperbolicRateOn`, `Complex.HasExtremalHyperbolicRate`, `Complex.hasExtremalHyperbolicRateOn_iff_forall`, `Complex.domainHyperbolicDist_eq_of_biholomorph`, `Complex.domainHyperbolicDist_upperHalfPlane_eq`, `Complex.hasExtremalHyperbolicRateOn_iff_of_biholomorph`.

**Literature-linked results**

- *theorem, close match* — Biholomorphic invariance of extremal hyperbolic rates and non-vacuity and identity counterexamples. (45 declarations; Abate 1990; Contreras & Díaz-Madrigal 2005)

**Sources**: [Shapiro 1993](https://doi.org/10.1007/978-1-4612-0887-7), *Composition Operators and Classical Function Theory*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Jarnicki & Pflug 1993](https://doi.org/10.1515/9783110870312), *Invariant Distances and Metrics in Complex Analysis*; [Abate 1990](https://doi.org/10.1007/bf02796148), *The Lindelöf principle and the angular derivative in strongly convex domains*; [Contreras & Díaz-Madrigal 2005](https://doi.org/10.2140/pjm.2005.222.253), *Analytic flows on the unit disk: angular derivatives and boundary fixed points*


### Quantitative Denjoy–Wolff Rates, Hyperbolic Decay, and Poisson Harnack Bounds

`PaperLib.Analysis.Complex.WolffDenjoy.ErgodicRates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy/ErgodicRates.lean) · 28 public theorems · 0 definitions · 1,058 lines

Builds on `PaperLib.Analysis.Complex.WolffDenjoy`, `PaperLib.Analysis.Complex.HardySpace.Disk`, and `TauCeti`'s hyperbolic-distance and Poisson integral APIs to establish the (under standard Lean axioms) analytic rate estimates underlying the ergodic theory of holomorphic self-maps of `Metric.ball (0 : ℂ) 1` (in particular, inner functions):

1. **Pairwise hyperbolic contraction**: for every doubly parabolic self-map and every non-automorphism elliptic self-map `g` of `ball 0 1`, `TauCeti.hyperbolicDist (g^[n] z) (g^[n] w) → 0` for all `z, w ∈ ball 0 1`.
2. **Hyperbolic exponential radial decay and summability**: if `g` has boundary angular derivative `δ ∈ (0, 1)` at `p ∈ sphere 0 1`, or more generally `HasCowenType g .hyperbolic`, then `1 - ‖g^[n] z‖` decays geometrically and is summable for every `z ∈ ball 0 1`.
3. **Slow hyperbolic step lower bound**: if the curvature-`-1` hyperbolic steps along an orbit satisfy `2 * TauCeti.hyperbolicDist (g^[n + 1] z₀) (g^[n] z₀) ≤ 1 / n + C / n ^ r` (`r > 1`) eventually, then `1 - ‖g^[n] z‖ ≥ c / n` for all `n ≥ 1` and all `z ∈ ball 0 1`, so `∑ (1 - ‖g^[n] z‖)` diverges.
4. **Hyperbolic Harnack ratio for the Poisson kernel and invariant Poisson integrals**: exact Möbius ratio identity `P_z(ζ) / P_w(ζ) = P_a(σ)`, two-sided exponential hyperbolic Harnack bounds `exp (-2 d) ≤ P_z(ζ) / P_w(ζ) ≤ exp (2 d)`, hyperbolic oscillation bounds for bounded Poisson integrals against `unitCircleMeasure` and `TauCeti.planarPoissonIntegral`, and constancy of `g`-invariant bounded Poisson integrals in the doubly parabolic and non-automorphism elliptic regimes.
5. **Concrete witnesses and sharpness counterexamples** realizing all regimes.

**Main declarations**

- `Complex.hyperbolicDist_iterate_pair_antitone`, `Complex.hyperbolicDist_iterate_tendsto_zero_of_doublyParabolic`, `Complex.hyperbolicDist_iterate_succ_tendsto_zero_of_doublyParabolic`, `Complex.hyperbolicDist_iterate_tendsto_zero_of_tendsto_interior`, `Complex.hyperbolicDist_iterate_tendsto_zero_of_elliptic`.
- `Complex.horocycleRatio_iterate_le_of_hasAngularDerivAt`, `Complex.one_sub_norm_iterate_le_of_hasAngularDerivAt`, `Complex.summable_one_sub_norm_iterate_of_hasAngularDerivAt_lt_one`, `Complex.log_le_two_mul_hyperbolicDist_of_hasCowenModel_hyperbolic`, `Complex.exists_hasAngularDerivAt_lt_one_of_hyperbolic`, `Complex.summable_one_sub_norm_iterate_of_hyperbolic`.
- `Complex.two_mul_hyperbolicDist_zero_le_of_step_bound`, `Complex.one_div_le_one_sub_norm_iterate_of_step_bound`, `Complex.not_summable_one_sub_norm_iterate_of_step_bound`.
- `Complex.poissonKernel_div_eq_poissonKernel_moebius`, `Complex.exp_neg_two_mul_hyperbolicDist_mul_poissonKernel_le`, `Complex.poissonKernel_le_exp_two_mul_hyperbolicDist_mul`, `Complex.abs_poissonKernel_sub_le`, `Complex.integral_poissonKernel_unitCircleMeasure`, `Complex.abs_integral_poissonKernel_mul_sub_le`, `Complex.abs_planarPoissonIntegral_sub_le`, `Complex.integral_poissonKernel_mul_eq_of_comp_eq_of_tendsto_zero`, `Complex.integral_poissonKernel_mul_const_of_doublyParabolic`, `Complex.integral_poissonKernel_mul_const_of_elliptic`.

**Literature-linked results**

- *theorem, close match* — Hyperbolic step contractions, horocycle estimates, orbit summability for hyperbolic maps, and doubly parabolic separation witnesses. (28 declarations; Bourdon, Matache & Shapiro 2005; Contreras, Díaz-Madrigal & Pommerenke 2009)

**Sources**: [Shapiro 1993](https://doi.org/10.1007/978-1-4612-0887-7), *Composition Operators and Classical Function Theory*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Bourdon, Matache & Shapiro 2005](https://doi.org/10.1215/ijm/1258138025), *On convergence to the Denjoy-Wolff point*; [Contreras, Díaz-Madrigal & Pommerenke 2009](https://doi.org/10.1090/s0002-9947-09-04873-9), *Second angular derivatives and parabolic iteration in the unit disk*


### Extremal Hyperbolic Rates: UHP and Disk Koenigs Criteria

`PaperLib.Analysis.Complex.WolffDenjoy.ExtremalRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy/ExtremalRate.lean) · 5 public theorems · 0 definitions · 861 lines

Builds on `PaperLib.Analysis.Complex.WolffDenjoy.ConformalChart`, `PaperLib.Analysis.Complex.WolffDenjoy.HerglotzRate`, and `PaperLib.Analysis.Complex.WolffDenjoy.KoenigsSector` to establish the Koenigs linearization characterization of extremal hyperbolic rates (Cruz-Zamorano–Zarvalis):

1. **Cruz-Zamorano–Zarvalis UHP Koenigs Criterion** (`Complex.uhp_extremalRate_iff_koenigs_nontangentialLimit`): via local inversion of the canonical Koenigs map `Ψ` in sectors `uhpSector M` and Nevanlinna rigidity (`λ`-commuting Pick functions are `z ↦ b * z` for `b > 0`), *any* holomorphic Koenigs linearizer `H : {w | 0 < w.im} → {w | 0 < w.im}` (`H (f w) = lam * H w`) satisfies `∃ L ≠ 0, ∀ c > 0, Tendsto (fun w ↦ H w / w) (cobounded ℂ ⊓ 𝓟 (uhpSector c)) (𝓝 L)` if and only if `f` has an extremal hyperbolic rate.
2. **Unit-disc Koenigs transfer and concrete witnesses**: `Complex.disk_koenigs_extremalRate_iff_nontangentialLimit`, `Complex.witness_isHyperbolicDiskMap_and_extremalRate`, `Complex.uhp_extremalRate_witness_two_mul`, and `Complex.uhp_not_extremalRate_witness_add_one`.

**Main declarations**

- `Complex.uhp_extremalRate_iff_koenigs_nontangentialLimit`.
- `Complex.disk_koenigs_extremalRate_iff_nontangentialLimit`.
- `Complex.witness_isHyperbolicDiskMap_and_extremalRate`, `Complex.uhp_extremalRate_witness_two_mul`, `Complex.uhp_not_extremalRate_witness_add_one`.

**Literature-linked results**

- *theorem, close match* — Equivalence between extremal hyperbolic escape rates and nontangential limits of Koenigs intertwining quotients. (5 declarations; Contreras & Díaz-Madrigal 2005; Abate 1998)

**Sources**: [Shapiro 1993](https://doi.org/10.1007/978-1-4612-0887-7), *Composition Operators and Classical Function Theory*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Contreras & Díaz-Madrigal 2005](https://doi.org/10.2140/pjm.2005.222.253), *Analytic flows on the unit disk: angular derivatives and boundary fixed points*; [Abate 1998](https://doi.org/10.1007/bf02819453), *The Julia-Wolff-Carathéodory theorem in polydisks*


### General Nevanlinna Lifts and the Cruz-Zamorano–Zarvalis UHP Herglotz Criterion

`PaperLib.Analysis.Complex.WolffDenjoy.HerglotzRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy/HerglotzRate.lean) · 16 public theorems · 0 definitions · 1,038 lines

Builds on `PaperLib.Analysis.Complex.WolffDenjoy.ConformalChart` and `PaperLib.Probability.FreeConvolution.NevanlinnaMeasure` to develop:

1. **General Nevanlinna measure lift** (`Complex.sigmaFinite_of_integrable_inv_one_add_sq`, `Complex.nevanlinna_withDensity_eq`, `Complex.existsUnique_nevanlinna_of_pick_infinite`): extends `ProbabilityTheory.existsUnique_nevanlinna_of_pick` to Borel measures `ν` on `ℝ` with `Integrable (fun t ↦ (1 + t ^ 2)⁻¹) ν` via `ν = ρ.withDensity (fun t ↦ ENNReal.ofReal (1 + t ^ 2))`.
2. **Nevanlinna slope extraction, sector orbits, and distance–height comparison**: `Complex.uhp_exists_nevanlinna_of_tendsto_slope`, `Complex.uhp_tendsto_cobounded_iterate_of_tendsto_slope`, `Complex.uhp_im_eq_of_nevanlinna`, `Complex.uhp_mul_im_le_im`, `Complex.uhp_abs_dist_sub_log_im_le`, `Complex.uhp_orbit_im_ratio_tendsto`.
3. **Cruz-Zamorano–Zarvalis UHP Herglotz Criterion** (`Complex.uhp_extremalRate_iff_integrable_log`, `Complex.uhp_hasExtremalHyperbolicRateOn_iff_integrable_log`): equivalence between the extremal hyperbolic rate on `{w : ℂ | 0 < w.im}` and logarithmic integrability `Integrable (fun t ↦ Real.log (1 + |t|)) μ`, proved via Tonelli (`lintegral_tsum`) and sharp two-sided bounds on `∑' n, (1 + t ^ 2) / |t - w_n| ^ 2`.

**Main declarations**

- `Complex.sigmaFinite_of_integrable_inv_one_add_sq`, `Complex.nevanlinna_withDensity_eq`, `Complex.existsUnique_nevanlinna_of_pick_infinite`.
- `Complex.uhp_exists_nevanlinna_of_tendsto_slope`, `Complex.uhp_im_eq_of_nevanlinna`, `Complex.uhp_mul_im_le_im`, `Complex.uhp_tendsto_cobounded_iterate_of_tendsto_slope`, `Complex.uhp_abs_dist_sub_log_im_le`, `Complex.uhp_orbit_im_ratio_tendsto`.
- `Complex.sum_range_pow_le`, `Complex.nat_find_pow_gt_le`, `Complex.integrable_log_one_add_abs_iff_lintegral`, `Complex.uhp_extremalRate_iff_integrable_log`, `Complex.uhp_hasExtremalHyperbolicRateOn_iff_integrable_log`.

**Literature-linked results**

- *theorem, close match* — Nevanlinna integral representation of Pick functions and logarithmic integrability criterion for extremal hyperbolic rates. (16 declarations; Sarason 1988; Fan 1986)

**Sources**: [Mashreghi 2009](https://doi.org/10.1017/cbo9780511814525), *Representation Theorems in Hardy Spaces*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Koosis 1988](https://doi.org/10.1017/cbo9780511566196), *The Logarithmic Integral I*; [Sarason 1988](https://doi.org/10.1080/17476938808814282), *Angular derivatives via hilbert space*; [Fan 1986](https://doi.org/10.2140/pjm.1986.121.67), *The angular derivative of an operator-valued analytic function*


### Koenigs Linearization and Sector Inversion on the Upper Half-Plane

`PaperLib.Analysis.Complex.WolffDenjoy.KoenigsSector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoy/KoenigsSector.lean) · 5 public theorems · 0 definitions · 1,117 lines

Builds on `PaperLib.Analysis.Complex.WolffDenjoy.HerglotzRate` to establish:

1. **Koenigs Linearizer `Ψ(w) = lim_{n→∞} f^[n] w / lam ^ n` under logarithmic integrability**: `Complex.uhp_koenigs_linearizer_spec` and `Complex.uhp_exists_koenigs_of_extremalRate` prove that when `f : {w | 0 < w.im} → {w | 0 < w.im}` has slope `lam > 1` in every `uhpSector c` and satisfies the extremal rate (`Integrable (fun t ↦ Real.log (1 + |t|)) μ`), the normalized iterates converge locally uniformly on `{w | 0 < w.im}` to a holomorphic Koenigs linearizer `Ψ` with `w.im ≤ (Ψ w).im`, `Ψ (f w) = lam * Ψ w`, and `Ψ w / w → 1` in every `uhpSector c`.
2. **Cauchy Derivative Control and Banach Local Inversion in Sectors**: `Complex.uhp_koenigs_deriv_close_one` and `Complex.uhp_koenigs_local_inv` show `‖deriv Ψ w - 1‖ ≤ 1 / 4` on `U_M = uhpSector (2 * M) ∩ {R_M < w.im}` and construct a holomorphic local inverse `Function.invFunOn Ψ U_M` on `uhpSector M ∩ {R'_M < z.im}` intertwining multiplication by `lam` with `f`.

**Main declarations**

- `Complex.exists_im_ge_of_eventually_cobounded_uhpSector`.
- `Complex.uhp_koenigs_linearizer_spec`, `Complex.uhp_exists_koenigs_of_extremalRate`.
- `Complex.uhp_koenigs_deriv_close_one`, `Complex.uhp_koenigs_local_inv`.

**Literature-linked results**

- *theorem, close match* — Existence, angular derivative normalization, and local invertibility of Koenigs linearizers in sectors under extremal escape rates. (5 declarations; Bourdon, Matache & Shapiro 2005; Abate & Raissy 2014)

**Sources**: [Shapiro 1993](https://doi.org/10.1007/978-1-4612-0887-7), *Composition Operators and Classical Function Theory*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Bourdon, Matache & Shapiro 2005](https://doi.org/10.1215/ijm/1258138025), *On convergence to the Denjoy-Wolff point*; [Abate & Raissy 2014](https://doi.org/10.1007/s10231-013-0341-y), *Wolff–Denjoy theorems in nonsmooth convex domains*


### Stability of Interior Denjoy–Wolff Convergence for Left Iterated Function Systems

`PaperLib.Analysis.Complex.WolffDenjoyStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/WolffDenjoyStability.lean) · 14 public theorems · 1 definitions · 527 lines

Develops left-composition iterated function systems (`Complex.leftIFS`) of holomorphic self-maps of the open unit disc `Metric.ball (0 : ℂ) 1` and proves the Christodoulou–Short stability theorem for interior Denjoy–Wolff fixed points under standard Lean axioms, using hyperbolic geometry and the generalized Schwarz lemma rather than normal families:

1. **Left iterated function systems (`Complex.leftIFS`)**: definition (`leftIFS`, `leftIFS_def`, `leftIFS_zero`, `leftIFS_succ`), invariance and holomorphicity (`leftIFS_mapsTo`, `leftIFS_differentiableOn`), tail-splitting and block composition identities (`leftIFS_add`, `leftIFS_split`, `leftIFS_split_range`, `leftIFS_block_comp`), constant-sequence specialization (`leftIFS_const`), and Möbius conjugation equivariance (`leftIFS_conj_mobiusInvolution`).
2. **Christodoulou–Short stability theorem (`Complex.tendstoLocallyUniformlyOn_leftIFS_of_fixedPt_of_not_isEllipticAut`)**: if `F n → f` locally uniformly on `Metric.ball (0 : ℂ) 1` where `f` and all `F n` are holomorphic self-maps of `ball 0 1`, `f` fixes `z₀ ∈ ball 0 1`, and `¬ IsEllipticAut f`, then `leftIFS F` converges locally uniformly on `ball 0 1` to the constant `z₀`.
3. **Positive and negative sharpness witnesses**: explicit rational/linear contraction sequence `F n z = (1 / 2 + 1 / (n + 4)) * z` converging to `z ↦ z / 2` (`tendstoLocallyUniformlyOn_leftIFS_witness`), and the elliptic automorphism `id` illustrating failure of constant-limit convergence when `IsEllipticAut f` holds (`not_tendstoLocallyUniformlyOn_leftIFS_id`).

**Public declarations** (extracted from source; the module docstring lists none)

`leftIFS`, `leftIFS_def`, `leftIFS_zero`, `leftIFS_succ`, `leftIFS_mapsTo`, `leftIFS_differentiableOn`, `leftIFS_add`, `leftIFS_split`, `leftIFS_split_range`, `leftIFS_block_comp`, `leftIFS_const`, `leftIFS_conj_mobiusInvolution`, `tendstoLocallyUniformlyOn_leftIFS_of_fixedPt_of_not_isEllipticAut`, `tendstoLocallyUniformlyOn_leftIFS_witness`, `not_tendstoLocallyUniformlyOn_leftIFS_id`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for left-composition iterated function systems on the unit disc and the Christodoulou–Short stability theorem for interior Denjoy–Wolff fixed points. (14 declarations; Christodoulou & Short 2021; Beardon 1990)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Christodoulou & Short 2021](https://doi.org/10.5186/aasfm.2021.4621), *Stability of the Denjoy-Wolff theorem*; [Beardon 1990](https://doi.org/10.1112/jlms/s2-41.1.141), *Iteration of Contractions and Analytic Maps*


### Bilateral and Unilateral $\mathcal{Z}$-Transforms

`PaperLib.Analysis.Complex.ZTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/ZTransform.lean) · 71 public theorems · 6 definitions · 835 lines

This module develops the complex-analytic theory of bilateral and unilateral $\mathcal{Z}$-transforms on `ℂ` via `TauCeti.HasLaurentSeriesOnAnnulus`, Cauchy's circle-integral coefficient formula, and the circle residue theorem: discrete signals and causal convolution, bilateral and unilateral transform predicates, Laurent correspondence, uniqueness and contour/residue inversion, linearity, automatic absolute summability, left shift, causal convolution, standard impulse and rational transform pairs, positive-power obstruction, and concrete witnesses.

**Main declarations**

- `Complex.unitImpulse`, `Complex.unitStep`, `Complex.causalExt`, `Complex.causalConv`
- `Complex.HasBilateralZTransformOn`, `Complex.HasUnilateralZTransformOn`
- `Complex.hasBilateralZTransformOn_iff_hasLaurentSeriesOnAnnulus`, `Complex.hasUnilateralZTransformOn_iff_bilateral`, `Complex.hasUnilateralZTransformOn_iff_hasLaurentSeriesOnAnnulus`
- `Complex.HasBilateralZTransformOn.eq_of_eqOn`, `Complex.HasUnilateralZTransformOn.eq_of_eqOn`, `Complex.HasUnilateralZTransformOn.eq_of_forall_gt`
- `Complex.HasBilateralZTransformOn.eq_circleIntegral`, `Complex.HasUnilateralZTransformOn.eq_circleIntegral`, `Complex.HasBilateralZTransformOn.eq_sum_residue`, `Complex.HasUnilateralZTransformOn.eq_sum_residue`, `Complex.HasUnilateralZTransformOn.eq_sum_residue_of_pos`
- `Complex.HasUnilateralZTransformOn.summable_norm`, `Complex.HasUnilateralZTransformOn.shift_one`, `Complex.HasUnilateralZTransformOn.shift_one_of_zero`, `Complex.HasUnilateralZTransformOn.causalConv`
- `Complex.hasBilateralZTransformOn_unitImpulse_add`, `Complex.hasUnilateralZTransformOn_unitImpulse_sub`, `Complex.hasUnilateralZTransformOn_unitImpulse`, `Complex.not_exists_hasUnilateralZTransformOn_zpow`, `Complex.hasUnilateralZTransformOn_inv_sub_pow`, `Complex.hasUnilateralZTransformOn_mul_inv_sub_pow`, `Complex.hasUnilateralZTransformOn_inv_sub`, `Complex.hasUnilateralZTransformOn_mul_inv_sub`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for bilateral and unilateral Z-transforms via Laurent series on annuli and Cauchy residue inversion. (71 declarations; Conway 1978; Gamelin 2001)

**Sources**: [Williamson 1999](https://doi.org/10.1007/978-1-4471-0541-1), *Discrete-time Signal Processing*; [Ablowitz & Fokas 2003](https://doi.org/10.1017/cbo9780511791246), *Complex Variables*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Gamelin 2001](https://doi.org/10.1007/978-0-387-21607-2), *Complex Analysis*


### Exponential Representation of Zero-Free Entire Functions of Finite Order

`PaperLib.Analysis.Complex.ZeroFreeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/ZeroFreeOrder.lean) · 7 public theorems · 0 definitions · 425 lines

By Borel–Carathéodory bounds for entire logarithms (`Differentiable.isBigO_of_cexp_isBigO`) and the polynomial Liouville growth theorem (`Differentiable.exists_eq_polynomial_eval_of_isLittleO_pow`), every zero-free entire function `f : ℂ → ℂ` of growth order strictly below `d + 1` admits a global exponential representation `f z = Complex.exp (P.eval z)` for a complex polynomial `P` of degree at most `d`.

**Main declarations**

- `Differentiable.exists_eq_polynomial_eval_of_isBigO_exp_rpow`: if `H : ℂ → ℂ` is entire and `Complex.exp ∘ H =O[cobounded ℂ] (fun z ↦ Real.exp (‖z‖ ^ p))` with `0 ≤ p < d + 1`, then `H` is a complex polynomial of degree at most `d`.
- `Differentiable.exists_eq_cexp_polynomial_eval_of_isBigO_exp_rpow`: zero-free entire functions of growth order `< d + 1` equal `Complex.exp (P.eval z)` with `P.natDegree ≤ d`.
- `Differentiable.exists_eq_cexp_quadratic_of_norm_le_exp_sq`, `Differentiable.exists_eq_cexp_quadratic_of_norm_le_exp_sq_of_map_zero`: quadratic exponential representation `Complex.exp (a₀ + a₁ * z + a₂ * z ^ 2)` (and `a₀ = 0` when `f 0 = 1`) under Gaussian-type growth `‖f z‖ ≤ C * Real.exp (A * ‖z‖ ^ 2)`.
- `Differentiable.exists_eq_cexp_quadratic_of_line_norm_le_exp_sq`: multivariate complex quadratic exponential representation `f z = Complex.exp (c₀ + L z + B z z)` on any complex normed space `E` from slice-wise order-2 bounds along lines `w ↦ f (w • v)`.
- `Complex.exists_entire_zeroFree_not_cexp_quadratic`, `Complex.exists_entire_bounded_exp_sq_not_cexp`: sharpness witnesses showing that neither the order-2 growth bound (`z ↦ Complex.exp (z ^ 3)`) nor the nonvanishing hypothesis (`z ↦ z`) can be dropped.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for exponential representation of zero-free entire functions of finite order via Borel–Carathéodory and Liouville bounds. (7 declarations; Conway 1978; Lang 1999)

**Sources**: [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Lang 1999](https://doi.org/10.1007/978-1-4757-3083-8), *Complex Analysis*


### Explicit Conformal Polynomial Maps into Unit-Interval Neighborhoods

`PaperLib.Analysis.Complex.ZeroFreePoly.ConformalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/ZeroFreePoly/ConformalMap.lean) · 13 public theorems · 16 definitions · 1,092 lines

Given `δ > 0`, this module constructs an explicit rational univariate polynomial `Complex.intervalConformalPoly δ : ℚ[X]`, a rational target parameter `Complex.intervalConformalTarget δ : ℚ` inside `(0, 1)`, a degree parameter `Complex.intervalConformalDeg δ : ℕ`, and a radial scale parameter `Complex.intervalConformalScale δ : ℕ` (`2 * (N - 1)^2`), proving:

- `(Complex.intervalConformalPoly δ).eval 0 = 0` (`Complex.intervalConformalPoly_eval_zero`);
- `(Complex.intervalConformalPoly δ).eval (Complex.intervalConformalTarget δ) = 1` (`Complex.intervalConformalPoly_eval_target`);
- for every `w : ℂ` with `‖w‖ ≤ 1`, `((Complex.intervalConformalPoly δ).map (algebraMap ℚ ℂ)).eval w ∈ Complex.unitIntervalNbhd δ` (`Complex.intervalConformalPoly_mapsTo`);
- `1 - Complex.intervalConformalTarget δ ≥ (Complex.intervalConformalScale δ : ℝ)⁻¹` (`Complex.one_sub_intervalConformalTarget_ge`);
- quantitative exponential-in-`1/δ` bounds on `intervalConformalDeg` and `intervalConformalScale`.

**Main declarations**

- `Complex.intervalConformalPoly`, `Complex.intervalConformalTarget`, `Complex.intervalConformalDeg`, `Complex.intervalConformalScale`.
- `Complex.intervalConformalPoly_coeff_zero`, `Complex.intervalConformalPoly_eval_zero`, `Complex.intervalConformalTarget_pos`, `Complex.intervalConformalTarget_lt_one`, `Complex.one_sub_intervalConformalTarget_ge`, `Complex.intervalConformalPoly_eval_target`, `Complex.intervalConformalPoly_natDegree_le`, `Complex.intervalConformalDeg_pos`, `Complex.intervalConformalScale_pos`, `Complex.intervalConformalDeg_le`, `Complex.intervalConformalScale_le`, `Complex.intervalConformalScale_ge`, `Complex.intervalConformalPoly_mapsTo`.

**Literature-linked results**

- *theorem, close match* — Normalization, target evaluation, unit-disk mapping into the delta-neighborhood, and exponential degree bounds. (13 declarations; Barvinok 2016; Saff & Varga 1976)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Phillips 2003](https://doi.org/10.1007/b97417), *Interpolation and Approximation by Polynomials*; [Walsh 1935](https://doi.org/10.1090/coll/020), *Interpolation and Approximation by Rational Functions in the Complex Domain*; [Barvinok 2016](https://doi.org/10.1007/s10208-014-9243-7), *Computing the Permanent of (Some) Complex Matrices*; [Saff & Varga 1976](https://doi.org/10.1137/0507028), *Zero-Free Parabolic Regions for Sequences of Polynomials*


### Quantitative Polynomial Approximation of Logarithms of Zero-Free Polynomials

`PaperLib.Analysis.Complex.ZeroFreePoly.LogApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/ZeroFreePoly/LogApprox.lean) · 16 public theorems · 5 definitions · 1,171 lines

Given a univariate polynomial `g : ℂ[X]` of degree at most `n` normalized by `g(0) = 1` that has no zeros in the open `δ`-neighborhood `Complex.unitIntervalNbhd δ` of `[0, 1] ⊂ ℂ`, this module constructs an explicit degree parameter `K = Complex.zeroFreeApproxDeg n δ ε` (`exp(O(1/δ)) * (1 + log(n / min ε 1))`) and multivariate rational polynomials `Complex.zeroFreeApproxCoeffPoly K δ`, `Complex.zeroFreeApproxDerivPoly K δ : MvPolynomial (Fin K) ℚ` of total degree at most `K` approximating `log g(1)` within additive error `ε` from either the first `K` coefficients `(g.coeff 1, ..., g.coeff K)` or derivatives `(g'(0), ..., g^(K)(0))`.

**Main declarations**

- `Complex.zeroFreeApproxDeg`: truncation order `K(n, δ, ε) : ℕ`, with `Complex.zeroFreeApproxDeg_eq_zero_left` and exponential bound `Complex.zeroFreeApproxDeg_le`.
- `Complex.zeroFreeApproxCoeffPoly`, `Complex.zeroFreeApproxDerivPoly`: multivariate rational polynomials in `Fin K → ℚ`, with `Complex.zeroFreeApproxCoeffPoly_totalDegree_le` and `Complex.zeroFreeApproxDerivPoly_totalDegree_le`.
- `Complex.norm_branchLog_sub_zeroFreeApproxCoeffPoly_le`, `Complex.exists_branchLog_norm_sub_zeroFreeApproxCoeffPoly_le`: complex branch-log approximation from coefficients `g.coeff 1..K`.
- `Complex.norm_branchLog_sub_zeroFreeApproxDerivPoly_le`, `Complex.exists_branchLog_norm_sub_zeroFreeApproxDerivPoly_le`: complex branch-log approximation from iterated derivatives at `0`.
- `Complex.abs_log_sub_zeroFreeApproxCoeffPoly_le`, `Complex.abs_log_sub_zeroFreeApproxDerivPoly_le`: real-polynomial positivity and real logarithm approximation on `[0, 1]`.
- `Complex.zeroFreeApprox_quadratic_witness` and `Complex.exists_not_zeroFreeApprox_without_zeroFree`: positive domain-authentic quadratic benchmark and sharpness witness demonstrating necessity of zero-freeness.

**Literature-linked results**

- *theorem, close match* — Quantitative error estimates and degree bounds for polynomial logarithm approximations away from complex roots. (16 declarations; Barvinok 2016; Saff & Varga 1976)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Phillips 2003](https://doi.org/10.1007/b97417), *Interpolation and Approximation by Polynomials*; [Barvinok 2016](https://doi.org/10.1007/s10208-014-9243-7), *Computing the Permanent of (Some) Complex Matrices*; [Saff & Varga 1976](https://doi.org/10.1137/0507028), *Zero-Free Parabolic Regions for Sequences of Polynomials*


### Complex Unit-Interval Neighborhoods

`PaperLib.Analysis.Complex.ZeroFreePoly.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Complex/ZeroFreePoly/Neighborhood.lean) · 20 public theorems · 2 definitions · 217 lines

This module develops the real unit interval `[0, 1]` embedded in `ℂ` (`Complex.unitInterval`) and its open `δ`-neighborhood `Complex.unitIntervalNbhd δ = {z : ℂ | infDist z unitInterval < δ}`:

- Exact nearest-point Euclidean distance formula (`Complex.infDist_unitInterval_eq`) and modulus bound (`Complex.norm_le_one_add_of_infDist_unitInterval_le`).
- Openness, convexity, monotonicity, and simple connectedness (`Complex.isOpen_unitIntervalNbhd`, `Complex.convex_unitIntervalNbhd`, `Complex.isSimplyConnected_unitIntervalNbhd`).

**Main declarations**

- `Complex.unitInterval`, `Complex.unitInterval_def`, `Complex.mem_unitInterval_iff`, `Complex.zero_mem_unitInterval`, `Complex.one_mem_unitInterval`, `Complex.ofReal_mem_unitInterval`, `Complex.nonempty_unitInterval`, `Complex.convex_unitInterval`.
- `Complex.unitIntervalNbhd`, `Complex.unitIntervalNbhd_def`, `Complex.mem_unitIntervalNbhd_iff`, `Complex.infDist_unitInterval_eq`, `Complex.norm_le_one_add_of_infDist_unitInterval_le`, `Complex.isOpen_unitIntervalNbhd`, `Complex.convex_unitIntervalNbhd`, `Complex.unitInterval_subset_unitIntervalNbhd`, `Complex.zero_mem_unitIntervalNbhd`, `Complex.one_mem_unitIntervalNbhd`, `Complex.ofReal_mem_unitIntervalNbhd`, `Complex.unitIntervalNbhd_mono`, `Complex.mem_unitIntervalNbhd_of_infDist_le`, `Complex.isSimplyConnected_unitIntervalNbhd`.

**Literature-linked results**

- *theorem, close match* — Exact Euclidean inf-distance formula, convexity, monotonicity, and simple connectedness of unit-interval neighborhoods. (20 declarations; Barvinok 2016; Saff & Varga 1976)

**Sources**: [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Conway 1973](https://doi.org/10.1007/978-1-4615-9972-2), *Functions of One Complex Variable*; [Barvinok 2016](https://doi.org/10.1007/s10208-014-9243-7), *Computing the Permanent of (Some) Complex Matrices*; [Saff & Varga 1976](https://doi.org/10.1137/0507028), *Zero-Free Parabolic Regions for Sequences of Polynomials*


