# Elliptic Gamma

Area `PaperLib.Analysis.EllipticGamma` of DeepMind's PaperLib: 10 modules, 315 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 67 | Double and Triple q-Pochhammer Products, Jacobi Theta Product, and Elliptic Gamma Functions |
| `HyperbolicBetaDifference` | 16 | Difference Equations for the Hyperbolic Beta Integral |
| `HyperbolicBetaIntegral` | 13 | Hyperbolic Askey–Wilson Beta Integral |
| `HyperbolicBetaPinching` | 9 | Pole-Pinching Normalization Limit for the Hyperbolic Beta Integral |
| `HyperbolicBetaProportionality` | 1 | Doubly-Periodic Liouville Constancy and Proportionality for the Hyperbolic Beta Integral |
| `HyperbolicGamma` | 41 | Ruijsenaars Hyperbolic Gamma Function |
| `HyperbolicGammaAnalytic` | 24 | Analytic Continuation, Asymptotics, and Residue of the Hyperbolic Gamma Function |
| `Kronecker` | 58 | The Elliptic Kronecker Function, Weierstrass ℘ Product Identity, and Half-Period Basis |
| `OddTheta` | 31 | Additive Odd Jacobi Theta Function, Riemann's Addition Formula, and Appell–Humbert Cocycle |
| `ThetaSpace` | 55 | Theta Spaces, Classical Odd Jacobi Theta Series, and Felder–Schorr Elliptic Interpolation |

### Double and Triple q-Pochhammer Products, Jacobi Theta Product, and Elliptic Gamma Functions

`PaperLib.Analysis.EllipticGamma.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/Basic.lean) · 67 public theorems · 5 definitions · 884 lines

This module builds the multivariable infinite $q$-Pochhammer products $(x; q, t)_\infty$ and $(x; p, q, t)_\infty$, the multiplicative Jacobi theta product $\Theta_p(z) = (z; p)_\infty (p z^{-1}; p)_\infty (p; p)_\infty$, and the Ruijsenaars double and triple elliptic gamma functions $\Gamma(x; q, t)$ and $\Gamma(x; p, q, t)$ directly on top of `TauCeti.qPochhammerInf` and `TauCeti.qTheta`.

**Main declarations**

- `EllipticGamma.qPochhammerInf₂`: double $q$-Pochhammer product $(x; q, t)_\infty = \prod_{m=0}^\infty (x q^m; t)_\infty$, with convergence, double-product expansion `qPochhammerInf₂_eq_tprod_prod`, symmetry `qPochhammerInf₂_comm`, shift laws `qPochhammerInf₂_eq_mul_shift_left` and `qPochhammerInf₂_eq_mul_shift_right`, zero locus `qPochhammerInf₂_eq_zero_iff`, exponential norm bounds, and entirety `differentiable_qPochhammerInf₂`.
- `EllipticGamma.qPochhammerInf₃`: triple $q$-Pochhammer product $(x; p, q, t)_\infty = \prod_{l=0}^\infty (x p^l; q, t)_\infty$, with triple-product expansion, full $S_3$ symmetry in $(p, q, t)$, shift laws in all three bases, zero locus `qPochhammerInf₃_eq_zero_iff`, exponential norm bounds, and entirety `differentiable_qPochhammerInf₃`.
- `EllipticGamma.jacobiThetaProd`: multiplicative Jacobi theta product $\Theta_p(z) = \theta_p(z) \prod_{n=1}^\infty (1 - p^n) = (z; p)_\infty (p z^{-1}; p)_\infty (p; p)_\infty$, with quasi-periodicity `jacobiThetaProd_mul_left`, inversion `jacobiThetaProd_inv`, reflection `jacobiThetaProd_mul_inv`, exact zero set `jacobiThetaProd_eq_zero_iff`, holomorphy on $\mathbb{C} \setminus \{0\}$, and simple zero derivative `hasDerivAt_jacobiThetaProd_one`.
- `EllipticGamma.ellipticGamma₂`: Ruijsenaars double elliptic gamma function $\Gamma(x; q, t) = (q t x^{-1}; q, t)_\infty / (x; q, t)_\infty$, with symmetry `ellipticGamma₂_comm`, shift equations `ellipticGamma₂_shift_left` and `ellipticGamma₂_shift_right`, and reflection law `ellipticGamma₂_reflection`.
- `EllipticGamma.ellipticGamma₃`: second-order (triple) elliptic gamma function $\Gamma(x; p, q, t) = (x; p, q, t)_\infty (p q t x^{-1}; p, q, t)_\infty$, with $S_3$ parameter symmetry, shift equations `ellipticGamma₃_shift_first`, `ellipticGamma₃_shift_second`, `ellipticGamma₃_shift_third` relating it to `ellipticGamma₂`, reflection symmetry `ellipticGamma₃_reflection`, and holomorphy on $\mathbb{C} \setminus \{0\}$.
- `EllipticGamma.exists_jacobiThetaProd_ne_zero_and_eq_zero`, `EllipticGamma.exists_ellipticGamma₂_ne_zero_and_eq_zero`, `EllipticGamma.exists_ellipticGamma₃_ne_zero_and_eq_zero`: domain-authentic positive and negative non-vacuity witnesses on $\mathbb{C}$.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Double and Triple q-Pochhammer Products, Jacobi Theta Product, and Elliptic Gamma Functions. (25 declarations; Ruijsenaars 1997; Felder & Varchenko 2000; Narukawa 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Double and Triple q-Pochhammer Products, Jacobi Theta Product, and Elliptic Gamma Functions. (25 declarations; Ruijsenaars 1997; Felder & Varchenko 2000; Narukawa 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Double and Triple q-Pochhammer Products, Jacobi Theta Product, and Elliptic Gamma Functions. (17 declarations; Ruijsenaars 1997; Felder & Varchenko 2000; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Ruijsenaars 1997](https://doi.org/10.1063/1.531809), *First order analytic difference equations and integrable quantum systems*; [Felder & Varchenko 2000](https://doi.org/10.1006/aima.2000.1951), *The Elliptic Gamma Function and SL(3, Z)⋉Z3*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Difference Equations for the Hyperbolic Beta Integral

`PaperLib.Analysis.EllipticGamma.HyperbolicBetaDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicBetaDifference.lean) · 16 public theorems · 4 definitions · 1,140 lines

This module establishes the division-free kernel, integrability, affine-line holomorphicity, and period difference equations for the univariate hyperbolic beta integral associated with Ruijsenaars' continued hyperbolic gamma function `EllipticGamma.hyperbolicGammaMer` in the modular region $\mathrm{Im}(\omega_1 / \omega_2) > 0$ with $\mathrm{Re}(\omega_1), \mathrm{Re}(\omega_2) > 0$.

**Main declarations**

- `EllipticGamma.hyperbolicBetaKernel`, `EllipticGamma.hyperbolicBetaIntegralVal`, `EllipticGamma.hyperbolicBetaRHS`: division-free integrand, contour integral, and gamma-product right-hand side, together with defining lemmas and `Equiv.Perm (Fin 4)` symmetry.
- `EllipticGamma.integrable_hyperbolicBetaKernel`, `EllipticGamma.differentiableOn_hyperbolicBetaIntegralVal_line`, `EllipticGamma.differentiableOn_hyperbolicBetaRHS_line`: integrability and holomorphicity along affine complex lines.
- `EllipticGamma.sin_four_prod_identity`: four-variable trigonometric sine identity.
- `EllipticGamma.hyperbolicBetaIntegralVal_add_omega₁`, `EllipticGamma.hyperbolicBetaIntegralVal_add_omega₂`, `EllipticGamma.hyperbolicBetaRHS_add_omega₁`, `EllipticGamma.hyperbolicBetaRHS_add_omega₂`: period-shift difference equations.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Difference Equations for the Hyperbolic Beta Integral. (16 declarations; Rains 2010; Spiridonov 2008; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Hyperbolic Askey–Wilson Beta Integral

`PaperLib.Analysis.EllipticGamma.HyperbolicBetaIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicBetaIntegral.lean) · 13 public theorems · 2 definitions · 959 lines

This module formalizes and proves the four-parameter hyperbolic Askey–Wilson beta integral of Ruijsenaars (2003), Stokman (2005), and Sarkissian–Spiridonov (2020) on `EllipticGamma.hyperbolicGamma` and `EllipticGamma.hyperbolicGammaPM` from `PaperLib.Analysis.EllipticGamma.HyperbolicGamma`.

**Main declarations**

- `EllipticGamma.hyperbolicAskeyWilsonIntegrand`, `_def`, `_apply`, `_neg`, `_eq_contour`
- `EllipticGamma.hyperbolicAskeyWilsonRHS`, `_def`
- `EllipticGamma.hyperbolicAskeyWilson_integral`
- `EllipticGamma.integral_hyperbolicAskeyWilsonIntegrand_eq_two_mul_Ioi`, `EllipticGamma.hyperbolicAskeyWilsonIntegrand_scale`, `EllipticGamma.integral_hyperbolicAskeyWilsonIntegrand_scale`, `EllipticGamma.hyperbolicAskeyWilsonRHS_scale`, `EllipticGamma.hyperbolicAskeyWilsonRHS_ne_zero_of_hypotheses`, `EllipticGamma.exists_hyperbolicAskeyWilson_hypotheses`, `EllipticGamma.not_hyperbolicAskeyWilson_of_decay_violated`

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Hyperbolic Askey–Wilson Beta Integral. (13 declarations; Rains 2010; Spiridonov 2008; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Pole-Pinching Normalization Limit for the Hyperbolic Beta Integral

`PaperLib.Analysis.EllipticGamma.HyperbolicBetaPinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicBetaPinching.lean) · 9 public theorems · 1 definitions · 924 lines

This module establishes the pole-pinching normalization limit as $\varepsilon \to 0^+$ that fixes the proportionality constant $C(\omega_1, \omega_2) = 1$ in the hyperbolic Askey--Wilson beta integral.

**Main declarations**

- `EllipticGamma.integrable_sq_div_one_add_sq_sq`, `EllipticGamma.integral_four_sq_div_one_add_sq_sq`: integrability of $u^2 / (1 + u^2)^2$ and evaluation $\int_{\mathbb{R}} \frac{4 u^2}{(1 + u^2)^2}\,du = 2\pi$.
- `EllipticGamma.hyperbolicBetaPinchIntegrand`: pinching integrand at $(\varepsilon, \varepsilon, w_0, w_0)$ with defining formula, applied simp lemma, and evenness.
- `EllipticGamma.tendsto_mul_hyperbolicBeta_pinch`, `EllipticGamma.tendsto_mul_hyperbolicBetaRHS_pinch`: matching pinching limits of $\varepsilon$ times the integral and closed-form product as $\varepsilon \to 0^+$.
- `EllipticGamma.const_eq_one_of_hyperbolicBeta_pinch_eventually`, `EllipticGamma.const_eq_one_of_hyperbolicBeta_proportional`: deduction that any proportionality constant $C$ between the integral and closed-form product satisfies $C = 1$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Pole-Pinching Normalization Limit for the Hyperbolic Beta Integral. (9 declarations; Rains 2010; Spiridonov 2008; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Doubly-Periodic Liouville Constancy and Proportionality for the Hyperbolic Beta Integral

`PaperLib.Analysis.EllipticGamma.HyperbolicBetaProportionality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicBetaProportionality.lean) · 1 public theorems · 3 definitions · 764 lines

This module establishes the global proportionality theorem for the univariate hyperbolic beta integral built from Ruijsenaars' continued hyperbolic gamma function `EllipticGamma.hyperbolicGammaMer` in the modular region $\mathrm{Im}(\omega_1 / \omega_2) > 0$ with $\mathrm{Re}(\omega_1), \mathrm{Re}(\omega_2) > 0$.

**Main declarations**

- `EllipticGamma.exists_const_hyperbolicBetaIntegralVal_eq_mul_rhs`: global proportionality on the convergence domain.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Doubly-Periodic Liouville Constancy and Proportionality for the Hyperbolic Beta Integral. (1 declaration; Rains 2010; Spiridonov 2008; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Ruijsenaars Hyperbolic Gamma Function

`PaperLib.Analysis.EllipticGamma.HyperbolicGamma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicGamma.lean) · 41 public theorems · 8 definitions · 1,414 lines

This module defines the Ruijsenaars quadratic Bernoulli polynomial $B_{2,2}(z \mid \omega_1, \omega_2)$, the modular upper-half-plane hyperbolic gamma function `PaperLib.EllipticGamma.hyperbolicGamma` ($G(z \mid \omega_1, \omega_2)$) and its symmetric pair product `PaperLib.EllipticGamma.hyperbolicGammaPM`, together with the removable-singularity-free upper branch `PaperLib.EllipticGamma.hyperbolicGammaUpper` and the symmetric two-half-plane Barnes--Ruijsenaars hyperbolic gamma function `PaperLib.EllipticGamma.hyperbolicGammaSymm` ($\gamma^{(2)}(z; \omega_1, \omega_2)$) valid for all non-collinear periods $\mathrm{Im}(\omega_1 / \omega_2) \neq 0$.

**Main declarations**

- `PaperLib.EllipticGamma.bernoulliTwoTwo`: quadratic Bernoulli factor $B_{2,2}(z \mid \omega_1, \omega_2)$ with `bernoulliTwoTwo_def`, `bernoulliTwoTwo_eq_div_add`, `bernoulliTwoTwo_symm`, `bernoulliTwoTwo_sub_sum`, `bernoulliTwoTwo_add_omega₁`, `bernoulliTwoTwo_add_omega₂`, `bernoulliTwoTwo_scale`, and conjugation `bernoulliTwoTwo_star`.
- `PaperLib.EllipticGamma.ne_zero_of_div_im_pos`, `PaperLib.EllipticGamma.ne_zero_of_div_im_ne_zero`, `PaperLib.EllipticGamma.norm_exp_two_pi_I_div_lt_one`, `PaperLib.EllipticGamma.norm_exp_neg_two_pi_I_div_lt_one`: period nonvanishing and modular base bounds inside the open unit disk when $\mathrm{Im}(\omega_1 / \omega_2) > 0$.
- `PaperLib.EllipticGamma.hyperbolicGamma`, `PaperLib.EllipticGamma.hyperbolicGammaPM`: modular upper-half-plane formulation $G(z \mid \omega_1, \omega_2)$ and even product $G_\pm$ with scale invariance, reflection law, midpoint square normalization, sine shift equations, and nonvanishing criteria.
- `PaperLib.EllipticGamma.hyperbolicGammaUpper`, `PaperLib.EllipticGamma.hyperbolicGammaSymm`: removable-singularity upper branch (extended across $0 / 0$ points $-b \omega_1 + (a + 1)\omega_2$ by reflection) and symmetric two-half-plane extension $\gamma^{(2)}(z; \omega_1, \omega_2)$, with period swap, scale invariance, nonvanishing, reflection law, exact midpoint value $1$, complex conjugation, first-order analytic difference equations in both periods, dual-sector asymptotics, and direct comparison bridges to `PaperLib.EllipticGamma.hyperbolicGamma`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Ruijsenaars Hyperbolic Gamma Function. (41 declarations; Ruijsenaars 1997; Ruijsenaars 2000; Felder & Varchenko 2000; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Ruijsenaars 1997](https://doi.org/10.1063/1.531809), *First order analytic difference equations and integrable quantum systems*; [Ruijsenaars 2000](https://doi.org/10.1006/aima.2000.1946), *On Barnes' Multiple Zeta and Gamma Functions*; [Felder & Varchenko 2000](https://doi.org/10.1006/aima.2000.1951), *The Elliptic Gamma Function and SL(3, Z)⋉Z3*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### Analytic Continuation, Asymptotics, and Residue of the Hyperbolic Gamma Function

`PaperLib.Analysis.EllipticGamma.HyperbolicGammaAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/HyperbolicGammaAnalytic.lean) · 24 public theorems · 3 definitions · 948 lines

This module develops the meromorphic continuation `EllipticGamma.hyperbolicGammaMer` of Ruijsenaars' hyperbolic gamma function `EllipticGamma.hyperbolicGamma` for $\mathrm{Im}(\omega_1 / \omega_2) > 0$. It proves holomorphicity outside the pole lattice, nonvanishing away from the pole and zero lattices, reflection and period-shift functional equations, almost-everywhere agreement with `hyperbolicGamma` along complex lines, uniform vertical-strip asymptotics as $\mathrm{Im}(z) \to \pm\infty$ when $\mathrm{Re}(\omega_1), \mathrm{Re}(\omega_2) > 0$, and the exact simple-pole residue at $z = 0$ via Dedekind's eta modular transformation. All proofs use standard Lean axioms only.

**Main declarations**

- `EllipticGamma.hyperbolicGammaPoles`, `EllipticGamma.hyperbolicGammaZeros`: pole and zero lattices with defining, membership, and half-plane avoidance lemmas.
- `EllipticGamma.hyperbolicGammaMer`: analytic continuation removing removable denominator zeros.
- `EllipticGamma.differentiableAt_hyperbolicGammaMer`, `EllipticGamma.differentiableOn_hyperbolicGammaMer`, `EllipticGamma.hyperbolicGammaMer_ne_zero`, `EllipticGamma.hyperbolicGammaMer_reflection`, `EllipticGamma.hyperbolicGammaMer_add_omega₁`, `EllipticGamma.hyperbolicGammaMer_add_omega₂`: holomorphicity, nonvanishing, reflection, and period-shift equations.
- `EllipticGamma.hyperbolicGammaMer_eq_hyperbolicGamma_ae_line`, `EllipticGamma.hyperbolicGammaMer_eq_hyperbolicGamma_ae_vertical`: almost-everywhere coincidence.
- `EllipticGamma.hyperbolicGammaMer_asymptotic_neg`, `EllipticGamma.hyperbolicGammaMer_asymptotic_pos`: uniform vertical-strip asymptotics.
- `EllipticGamma.tendsto_mul_hyperbolicGammaMer_zero`, `EllipticGamma.tendsto_hyperbolicGammaMer_reflection_div_zero`: residue at $0$ and slope at $\omega_1 + \omega_2$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Analytic Continuation, Asymptotics, and Residue of the Hyperbolic Gamma Function. (24 declarations; Ruijsenaars 1997; Felder & Varchenko 2000; Narukawa 2004)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Ruijsenaars 1997](https://doi.org/10.1063/1.531809), *First order analytic difference equations and integrable quantum systems*; [Felder & Varchenko 2000](https://doi.org/10.1006/aima.2000.1951), *The Elliptic Gamma Function and SL(3, Z)⋉Z3*; [Narukawa 2004](https://doi.org/10.1016/j.aim.2003.11.009), *The modular properties and the integral representations of the multiple elliptic gamma functions*


### The Elliptic Kronecker Function, Weierstrass ℘ Product Identity, and Half-Period Basis

`PaperLib.Analysis.EllipticGamma.Kronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/Kronecker.lean) · 58 public theorems · 4 definitions · 1,044 lines

This module develops the elliptic Kronecker function $\phi(u, z) = \frac{[u + z]\,[0]'}{[u]\,[z]}$ attached to the additive odd Jacobi theta function `EllipticGamma.oddTheta`, together with its scaling, antisymmetry, symmetry, quasi-periodicity, simple pole residue $1$ at $z = 0$, Fay's trisecant addition identity, its product identity $\phi(u, z)\phi(-u, z) = \wp(z) - \wp(u)$ with Mathlib's Weierstrass $\wp$ function `PeriodPair.weierstrassP`, and the odd half-period basis $(\varphi_1, \varphi_2, \varphi_3)$ used in elliptic Lax operators.

**Main declarations**

- `EllipticGamma.kroneckerPhi`: the elliptic Kronecker function $\phi_{r,\tau}(u, z) = [u + z] [0]' / ([u] [z])$, with defining formula `kroneckerPhi_def`, symmetry `kroneckerPhi_comm`, scaling reduction `kroneckerPhi_scale`, joint negation `kroneckerPhi_neg`, quasi-periodicity in both arguments (`kroneckerPhi_add_period_snd`, `kroneckerPhi_add_quasiPeriod_snd`, `kroneckerPhi_add_period_fst`, `kroneckerPhi_add_quasiPeriod_fst`), zero locus `kroneckerPhi_eq_zero_iff`, holomorphy away from the period lattice (`analyticAt_kroneckerPhi`, `differentiableAt_kroneckerPhi`), simple pole residue `tendsto_mul_kroneckerPhi_zero`, and Fay's addition identity `kroneckerPhi_fay_addition`.
- `EllipticGamma.kroneckerPhi_one_mul_kroneckerPhi_neg`, `EllipticGamma.kroneckerPhi_mul_kroneckerPhi_neg`, `EllipticGamma.kroneckerPhi_mul_kroneckerPhi_neg_smul`: the Weierstrass $\wp$ product identity $\phi(u, z)\phi(-u, z) = \wp(z) - \wp(u)$ for unit and scaled period lattices.
- `EllipticGamma.kroneckerHalf₁`, `EllipticGamma.kroneckerHalf₂`, `EllipticGamma.kroneckerHalf₃`: the three half-period basis functions $\varphi_1(z) = \phi(r/2, z)$, $\varphi_2(z) = e^{\pi i z / r} \phi(r(1+\tau)/2, z)$, and $\varphi_3(z) = e^{\pi i z / r} \phi(r\tau/2, z)$, with non-lattice half-period lemmas, scale reductions, oddness (`kroneckerHalf₁_neg`, `kroneckerHalf₂_neg`, `kroneckerHalf₃_neg`), exact quasi-periodicity signs `(+, -, -)` and `(-, -, +)`, unit residues at $z = 0$, and Weierstrass $\wp$ square identities.
- `EllipticGamma.exists_kroneckerPhi_ne_zero_and_eq_zero`, `EllipticGamma.exists_kroneckerHalf_ne_zero_and_eq_zero`, `EllipticGamma.kroneckerPhi_fay_addition_witness`, `EllipticGamma.kroneckerPhi_weierstrassP_witness`: non-vacuity and non-tautology witnesses at $(r, \tau) = (1, i)$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in The Elliptic Kronecker Function, Weierstrass ℘ Product Identity, and Half-Period Basis. (25 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in The Elliptic Kronecker Function, Weierstrass ℘ Product Identity, and Half-Period Basis. (25 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in The Elliptic Kronecker Function, Weierstrass ℘ Product Identity, and Half-Period Basis. (8 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)

**Sources**: [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Zagier 1991](https://doi.org/10.1007/bf01245085), *Periods of modular forms and Jacobi theta functions*; [Kaneko & Zagier 1995](https://doi.org/10.1007/978-1-4612-4264-2_6), *A Generalized Jacobi Theta Function and Quasimodular Forms*; [Shimura 1977](https://doi.org/10.1007/bf01391466), *On the periods of modular forms*


### Additive Odd Jacobi Theta Function, Riemann's Addition Formula, and Appell–Humbert Cocycle

`PaperLib.Analysis.EllipticGamma.OddTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/OddTheta.lean) · 31 public theorems · 4 definitions · 1,108 lines

This module develops the additive odd Jacobi theta function $[u] = q^{u^2 / r - u} \Theta_p(q^{2u})$ with $p = e^{-2\pi i / \tau}$ and $q = e^{-\pi i / (r \tau)}$ for scale $r \in \mathbb{C}^\times$ and modular parameter $\tau \in \mathbb{H}$, together with its modular identification via `TauCeti.qTheta_exp_neg_one_div`, entirety, simple zero lattice $r \mathbb{Z} + r \tau \mathbb{Z}$, quasi-periodicity, Riemann's three-term addition identity, and the multivariable Appell–Humbert $1$-cocycle and lattice action on $\mathbb{C}^M \times \mathbb{C}$.

**Main declarations**

- `EllipticGamma.oddTheta`: additive odd Jacobi theta function $[u]$ parameterized by $(r, \tau)$, with defining formula `oddTheta_def`, scaling reduction `oddTheta_scale`, modular bridge `oddTheta_eq_qTheta` (via `TauCeti.qTheta_exp_neg_one_div`), entirety `differentiable_oddTheta`, simple zero derivative `hasDerivAt_oddTheta_zero` and `deriv_oddTheta_zero_ne_zero`, oddness `oddTheta_neg`, quasi-periodicity `oddTheta_add_period` and `oddTheta_add_quasiPeriod`, and exact zero lattice `oddTheta_eq_zero_iff`.
- `EllipticGamma.oddTheta_riemann_addition`: Riemann's three-term addition identity `[u+v][u-v][w+z][w-z] = [u+w][u-w][v+z][v-z] - [u+z][u-z][v+w][v-w]` for all $u, v, w, z \in \mathbb{C}$ when $r \ne 0$ and $\mathrm{Im} \tau > 0$.
- `EllipticGamma.latticeShift`, `EllipticGamma.appellHumbertCocycle`, `EllipticGamma.appellHumbertAction`: lattice translation $n r + m r \tau \in \mathbb{C}^M$, Appell–Humbert $1$-cocycle $e_{n r + m r \tau}(x) = (-1)^{n^T N n} (-e^{\pi i \tau})^{m^T N m} e^{\frac{2\pi i}{r} m^T (N x + \xi)}$, and group action on $\mathbb{C}^M \times \mathbb{C}$, with normalization `appellHumbertCocycle_zero`, nonvanishing `appellHumbertCocycle_ne_zero`, inversion `appellHumbertCocycle_neg`, exact $1$-cocycle identity `appellHumbertCocycle_add`, group action associativity `appellHumbertAction_add`, and lattice quasi-periodicity bridge `oddTheta_add_lattice`.
- `EllipticGamma.exists_oddTheta_ne_zero_and_eq_zero`, `EllipticGamma.exists_appellHumbertCocycle_ne_one_and_eq_one`: domain-authentic positive and negative non-vacuity witnesses on $\mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Additive Odd Jacobi Theta Function, Riemann's Addition Formula, and Appell–Humbert Cocycle. (25 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Additive Odd Jacobi Theta Function, Riemann's Addition Formula, and Appell–Humbert Cocycle. (6 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)

**Sources**: [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Zagier 1991](https://doi.org/10.1007/bf01245085), *Periods of modular forms and Jacobi theta functions*; [Kaneko & Zagier 1995](https://doi.org/10.1007/978-1-4612-4264-2_6), *A Generalized Jacobi Theta Function and Quasimodular Forms*; [Shimura 1977](https://doi.org/10.1007/bf01391466), *On the periods of modular forms*


### Theta Spaces, Classical Odd Jacobi Theta Series, and Felder–Schorr Elliptic Interpolation

`PaperLib.Analysis.EllipticGamma.ThetaSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/EllipticGamma/ThetaSpace.lean) · 55 public theorems · 7 definitions · 1,351 lines

This module develops the normalized period lattice $\Gamma_\tau = \mathbb{Z} + \mathbb{Z}\tau$ and its multiplicative characters, the classical half-integer odd Jacobi theta series $\theta_1(z \mid \tau)$ (`jacobiOddSeries`) and its proportionality to `oddTheta 1 τ` and `TauCeti.qTheta`, and the Hermite–Mumford / Felder–Schorr space $\Theta_n(\chi)$ (`thetaSpace`) of degree-$n$ entire theta functions with character $\chi$, establishing elliptic Lagrange interpolation, uniqueness, and the Riemann–Roch dimension formulas.

**Main declarations**

- `EllipticGamma.periodLattice`, `EllipticGamma.mkPeriodLatticeChar`: the additive subgroup $\Gamma_\tau = \mathbb{Z} + \mathbb{Z}\tau \le \mathbb{C}$, coordinate uniqueness for $\mathrm{Im}\,\tau \ne 0$, bridge to `UpperHalfPlane.periodPair`, and character constructor on generators $1$ and $\tau$.
- `EllipticGamma.jacobiOddSeries`: the classical half-integer odd Jacobi theta series $-\sum_{n \in \mathbb{Z}} e^{\pi i (n + 1/2)^2 \tau + 2\pi i (n + 1/2)(z + 1/2)}$, with closed identification with `jacobiTheta₂`, entirety, oddness, quasi-periodicity, nonzero proportionality to `oddTheta 1 τ` and `TauCeti.qTheta`, exact zero lattice $\Gamma_\tau$, simple zero at $0$, and `EllipticDynamicalRMatrix.IsOddRiemannTheta` instance theorem.
- `EllipticGamma.thetaSpace`: the $\mathbb{C}$-submodule $\Theta_n(\chi)$ of entire functions transforming with character $\chi$ and degree $n$ along $\Gamma_\tau$, together with theta-product membership theorems.
- `EllipticGamma.eq_of_mem_thetaSpace_of_eval_eq`, `EllipticGamma.thetaLagrangeBasis`, `EllipticGamma.thetaSpaceEvalEquiv`, `EllipticGamma.finiteDimensional_thetaSpace`, `EllipticGamma.finrank_thetaSpace`: Felder–Schorr elliptic interpolation uniqueness, explicit Lagrange basis functions, evaluation linear equivalence $\Theta_n(\chi) \simeq_{\mathbb{C}} \mathbb{C}^n$, exact dimension formulas, and sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Theta Spaces, Classical Odd Jacobi Theta Series, and Felder–Schorr Elliptic Interpolation. (25 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Theta Spaces, Classical Odd Jacobi Theta Series, and Felder–Schorr Elliptic Interpolation. (25 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)
- *theorem, close match* — Theorems proved under standard Lean axioms in Theta Spaces, Classical Odd Jacobi Theta Series, and Felder–Schorr Elliptic Interpolation. (5 declarations; Zagier 1991; Kaneko & Zagier 1995; Shimura 1977)

**Sources**: [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Zagier 1991](https://doi.org/10.1007/bf01245085), *Periods of modular forms and Jacobi theta functions*; [Kaneko & Zagier 1995](https://doi.org/10.1007/978-1-4612-4264-2_6), *A Generalized Jacobi Theta Function and Quasimodular Forms*; [Shimura 1977](https://doi.org/10.1007/bf01391466), *On the periods of modular forms*


