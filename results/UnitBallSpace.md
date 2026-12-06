# Unit Ball Space

Area `PaperLib.Analysis.UnitBallSpace` of DeepMind's PaperLib: 15 modules, 479 public theorems, 95 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Automorphism` | 18 | Biholomorphic Automorphisms and Green's Function of the Open Unit Ball |
| `BesovDirichlet` | 65 | Weighted Bergman and Besov--Dirichlet Hilbert Spaces on the Unit Ball |
| `BlochHigherDerivative` | 4 | Higher-Order Radial Derivative Characterization for $\alpha$-Bloch Functions |
| `BlochZygmund` | 50 | Bloch-Type and Zygmund-Type Banach Spaces on the Open Unit Ball |
| `DruryArveson` | 57 | The Drury–Arveson Space on the Complex Unit Ball |
| `ForelliRudin` | 15 | Forelli--Rudin Kernel and Integral Estimates on the Unit Ball |
| `GeneralFunctionKernel` | 3 | Cauchy--Szegő Test Kernels in General Function Spaces $F(p, q, s)$ |
| `GeneralFunctionSpace` | 32 | General Function Spaces $F(p, q, s)$ on the Open Unit Ball |
| `MixedNormSpace` | 46 | Normal Weights and Mixed-Norm Holomorphic Spaces $H(p, q, \phi)$ |
| `Multiplier` | 32 | Multipliers of Scalar Reproducing Kernel Hilbert Spaces |
| `NormEquivalence` | 33 | Norm Equivalence Between Drury–Arveson and Besov–Dirichlet Spaces |
| `Parseval` | 17 | Multivariate Taylor Expansion and Weighted Parseval Identity on the Unit Ball |
| `RadialDerivative` | 56 | The Open Unit Ball, Holomorphic Logarithms, and the Radial Derivative |
| `RiemannStieltjes` | 26 | Radial Dilations and the Riemann–Stieltjes Integral Operator on the Unit Ball |
| `WeightedMeasure` | 25 | Weighted Bergman Measures and Monomial Moments on the Complex Unit Ball |

### Biholomorphic Automorphisms and Green's Function of the Open Unit Ball

`PaperLib.Analysis.UnitBallSpace.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/Automorphism.lean) · 18 public theorems · 4 definitions · 669 lines

Flags: 2 formalization caveats

Constructs the standard involutive biholomorphic automorphisms $\varphi_a$ (`Complex.unitBallAut`) of the open complex Euclidean unit ball $\mathbb{B}_n \subset \mathbb{C}^n$ (`Complex.unitBall n`), establishes their fundamental algebraic, metric, and regularity identities, defines the pluricomplex/Möbius Green's function $G(z, a) = -\log \|\varphi_a(z)\|$ (`Complex.unitBallGreen`), and proves pseudo-hyperbolic distortion bounds and ball inclusions.

**Main declarations**

- `Complex.unitBallAut`, `Complex.unitBallAut_def`, `Complex.unitBallAut_zero_left`, `Complex.unitBallAut_zero_right`, `Complex.unitBallAut_self`: involutive automorphism $\varphi_a$ of $\mathbb{B}_n$ exchanging $0$ and $a$.
- `Complex.inner_unitBall_ne_one`, `Complex.one_sub_norm_unitBallAut_sq`, `Complex.unitBallAut_mem_unitBall`, `Complex.norm_unitBallAut_symm`, `Complex.unitBallAut_involutive`, `Complex.differentiableOn_unitBallAut`: non-vanishing of $1 - \langle a, z \rangle$, the fundamental identity $1 - \|\varphi_a(z)\|^2 = (1 - \|a\|^2)(1 - \|z\|^2) / \|1 - \langle a, z \rangle\|^2$, invariance of $\mathbb{B}_n$, symmetry $\|\varphi_a(z)\| = \|\varphi_z(a)\|$, involutivity $\varphi_a(\varphi_a(z)) = z$, and holomorphicity on $\mathbb{B}_n$.
- `Complex.unitBallGreen`, `Complex.unitBallGreen_def`, `Complex.unitBallGreen_nonneg`, `Complex.unitBallGreen_symm`, `Complex.unitBallGreen_ge_of_norm_unitBallAut_le`: Möbius/invariant Green's function $G(z, a) = -\log \|\varphi_a(z)\|$, nonnegativity, symmetry, and logarithmic lower bound on pseudo-hyperbolic sublevel sets.
- `Complex.one_sub_norm_sq_ge_of_norm_unitBallAut_le`, `Complex.one_sub_norm_sq_le_of_norm_unitBallAut_le`, `Complex.ball_subset_pseudoHyperbolic_half`: two-sided boundary-distance distortion bounds on pseudo-hyperbolic balls $\|\varphi_a(z)\| \le r < 1$ and inclusion of the Euclidean ball of radius $(1 - \|a\|^2)/4$ centered at $a$ into $\{\|\varphi_a(z)\| \le 1/2\}$.
- `Complex.unitBallAut_fin2_witness`: concrete non-vacuity witness on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves algebraic involution identities, regularity, and pseudohyperbolic distortion bounds for automorphisms of the unit ball. (18 declarations; Duren & Schuster 2004; Drury 1978)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Drury 1978](https://doi.org/10.1090/s0002-9939-1978-0480362-8), *A generalization of von Neumann’s inequality to the complex ball*


### Weighted Bergman and Besov--Dirichlet Hilbert Spaces on the Unit Ball

`PaperLib.Analysis.UnitBallSpace.BesovDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/BesovDirichlet.lean) · 65 public theorems · 14 definitions · 1,482 lines

Constructs the weighted Bergman Hilbert space $L^2_a(\mathbb{B}_n, (1 - \|z\|^2)^s\,\mathrm{d}v(z))$ (`PaperLib.Complex.WeightedBallBergmanSpace`) and the higher-order Besov--Dirichlet Hilbert space $\mathcal{H}_{m,s}(\mathbb{B}_n)$ (`PaperLib.Complex.BesovDirichletSpace`) equipped with the norm $$\|h\|_{m,s}^2 = |h(0)|^2 + \int_{\mathbb{B}_n} |(R^m h)(z)|^2\,(1 - \|z\|^2)^s\,\mathrm{d}v(z)$$ for $m \in \mathbb{N}$ and $s > -1$ on the open Euclidean unit ball `Complex.unitBall n`. Establishes completeness, canonical holomorphic representatives, exact Taylor-series Parseval identities, continuous embedding $\mathcal{H}_{m,s}(\mathbb{B}_n) \hookrightarrow L^2_{a,s}$, reproducing kernel Hilbert space (`RKHS`) structures, and multiplier properties for monomials and coordinate projections on `unitBall n`.

**Main declarations**

- `PaperLib.Complex.weightedBallMeasure_pos_of_isOpen`, `PaperLib.Complex.eqOn_unitBall_of_ae_eq_weightedBallMeasure`: positivity of `Complex.weightedBallMeasure` on nonempty open subsets of `Complex.unitBall n` and identity principle from a.e. equality.
- `PaperLib.Complex.weightedBallBergmanSubmodule`, `PaperLib.Complex.WeightedBallBergmanSpace`, `PaperLib.Complex.mem_weightedBallBergmanSubmodule_iff`, `PaperLib.Complex.isClosed_weightedBallBergmanSubmodule`: weighted Bergman submodule and closedness in `L²(weightedBallMeasure n s)` for `-1 < s`.
- `PaperLib.Complex.WeightedBallBergmanSpace`: `representative`, `differentiableOn_representative`, `coeFn_ae_eq_representative`, `memLp_representative`, `eqOn_representative`, `ext`, `of`, `coeFn_of`, `norm_of`, `representative_of`, `inner_eq`, `norm_sq_eq`, `norm_sq_eq_tsum`, `inner_eq_tsum`, `norm_eval_le`, `evalCLM`, `evalCLM_apply`, `instRKHS`, `coe_apply`.
- `PaperLib.Complex.ballTaylorCoeff_iterate_radialDeriv`, `PaperLib.Complex.eqOn_unitBall_of_eq_zero_and_radialDeriv_ae`: radial-derivative Taylor multiplier rule and uniqueness on `Complex.unitBall n` from `h 0` and `radialDeriv^[m] h` a.e.
- `PaperLib.Complex.besovDirichletSubmodule`, `PaperLib.Complex.BesovDirichletSpace`, `PaperLib.Complex.mem_besovDirichletSubmodule_iff`, `PaperLib.Complex.isClosed_besovDirichletSubmodule`: Besov--Dirichlet submodule in `WithLp 2 (ℂ × Lp ℂ 2 (weightedBallMeasure n s))` and completeness for `-1 < s`.
- `PaperLib.Complex.BesovDirichletSpace`: `representative`, `differentiableOn_representative`, `representative_at_zero`, `ae_eq_radialDeriv_representative`, `memLp_radialDeriv_representative`, `eqOn_representative`, `ext`, `of`, `of_fst`, `coeFn_of_snd`, `toRadialDerivBergman`, `norm_sq_eq`, `inner_eq`, `norm_zero_le`, `norm_radialDeriv_le`, `norm_le_abs_zero_add_norm_radialDeriv`, `norm_sq_eq_tsum`, `memLp_representative`, `toBergman`, `norm_toBergman_le`, `toBergman_injective`, `evalCLM`, `evalCLM_apply`, `norm_eval_le`, `instRKHS`, `coe_apply`, `constOne`, `norm_constOne_sq`, `monomial`, `memLp_iterate_radialDeriv_le`, `isMultiplier_monomial`, `isMultiplier_coord`, `exists_nonconst_multiplier`.

**Literature-linked results**

- *theorem, close match* — Proves completeness, exact Taylor-series Parseval identities, RKHS structures, continuous embeddings into weighted Bergman spaces, and monomial and coordinate multiplier properties. (65 declarations; Arveson 1998; Arcozzi, Rochberg & Sawyer 2008)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Arveson 1998](https://doi.org/10.1007/bf02392585), *Subalgebras of C*-algebras III: Multivariable operator theory*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*


### Higher-Order Radial Derivative Characterization for $\alpha$-Bloch Functions

`PaperLib.Analysis.UnitBallSpace.BlochHigherDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/BlochHigherDerivative.lean) · 4 public theorems · 0 definitions · 434 lines

Establishes the Li--Ouyang higher-order radial derivative characterization for $\alpha$-Bloch functions on the open Euclidean unit ball $\mathbb{B}_n \subset \mathbb{C}^n$: for $\alpha > 0$, $m \ge 1$, and $f$ holomorphic on $\mathbb{B}_n$, $f \in \mathcal{B}_{\mu_\alpha}(\mathbb{B}_n)$ if and only if $(1 - \|z\|^2)^{\alpha + m - 1} \|R^m f(z)\|$ is bounded above on $\mathbb{B}_n$.

**Main declarations**

- `Complex.norm_iterate_radialDeriv_le_of_memBlochType_alphaBlochWeight`: forward bound $(1 - \|z\|^2)^{\alpha + m - 1} \|R^m f(z)\| \le C \|f\|_{\mathcal{B}_{\mu_\alpha}}$.
- `Complex.memBlochType_alphaBlochWeight_of_bddAbove_iterate_radialDeriv`: converse implication from boundedness of $(1 - \|z\|^2)^{\alpha + m - 1} \|R^m f(z)\|$ to $\alpha$-Bloch membership.
- `Complex.memBlochType_alphaBlochWeight_iff_bddAbove_iterate_radialDeriv`: Li--Ouyang equivalence.
- `Complex.blochHigherDerivative_fin2_witness`: concrete non-vacuity witness on `EuclideanSpace ℂ (Fin 2)` for $m = 3$, $\alpha = 1$.

**Literature-linked results**

- *theorem, close match* — Proves the Li-Ouyang higher-order radial derivative characterization of alpha-Bloch holomorphic functions on the unit ball. (4 declarations; Stević 2009; Pau & Zhao 2014)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Stević 2009](https://doi.org/10.1016/j.jmaa.2008.12.059), *On a new integral-type operator from the Bloch space to Bloch-type spaces on the unit ball*; [Pau & Zhao 2014](https://doi.org/10.1007/s00020-014-2124-2), *Carleson Measures, Riemann–Stieltjes and Multiplication Operators on a General Family of Function Spaces*


### Bloch-Type and Zygmund-Type Banach Spaces on the Open Unit Ball

`PaperLib.Analysis.UnitBallSpace.BlochZygmund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/BlochZygmund.lean) · 50 public theorems · 12 definitions · 1,273 lines

Flags: 2 formalization caveats

Develops radial weights, Bloch-type and Zygmund-type seminorms and function classes, and the bundled Banach spaces $\mathcal{B}_\mu(\mathbb{B}_n)$ (`PaperLib.Complex.BlochTypeSpace`) and $\mathcal{Z}_\mu(\mathbb{B}_n)$ (`PaperLib.Complex.ZygmundTypeSpace`) on the open Euclidean unit ball `Complex.unitBall n`.

**Main declarations**

- `PaperLib.Complex.IsRadialWeight`, `PaperLib.Complex.isRadialWeight_def`, `PaperLib.Complex.alphaBlochWeight`, `PaperLib.Complex.alphaBlochWeight_def`, `PaperLib.Complex.alphaBlochWeight_apply`, `PaperLib.Complex.isRadialWeight_alphaBlochWeight`: continuous strictly positive radial weights on $[0, 1)$ and the standard $\alpha$-Bloch weight $\mu_\alpha(r) = (1 - r^2)^\alpha$.
- `PaperLib.Complex.blochTypeSeminorm`, `PaperLib.Complex.blochTypeSeminorm_def`, `PaperLib.Complex.zygmundTypeSeminorm`, `PaperLib.Complex.zygmundTypeSeminorm_def`, `PaperLib.Complex.MemBlochType`, `PaperLib.Complex.memBlochType_iff`, `PaperLib.Complex.MemZygmundType`, `PaperLib.Complex.memZygmundType_iff`, `PaperLib.Complex.norm_radialDeriv_le_of_memBlochType`, `PaperLib.Complex.norm_iterate_two_radialDeriv_le_of_memZygmundType`, `PaperLib.Complex.norm_at_zero_le_zygmundTypeSeminorm`: Bloch-type and Zygmund-type seminorms, membership predicates, and pointwise bounds.
- `PaperLib.Complex.BlochTypeSpace`, `PaperLib.Complex.ZygmundTypeSpace`, `PaperLib.Complex.norm_apply_le_of_blochTypeSpace`, `PaperLib.Complex.norm_apply_le_of_zygmundTypeSpace`: bundled complex Banach spaces $\mathcal{B}_\mu(\mathbb{B}_n)$ and $\mathcal{Z}_\mu(\mathbb{B}_n)$ with `AddCommGroup`, `Module ℂ`, `NormedAddCommGroup`, `NormedSpace ℂ`, and `CompleteSpace` instances for radial weights, evaluation/norm/ext API, and uniform local growth bounds on compact subsets of `Complex.unitBall n`.

**Literature-linked results**

- *theorem, close match* — Proves pointwise bounds, vector space closure, compact local growth bounds, and Banach completeness of Bloch-type and Zygmund-type spaces. (50 declarations; Stević 2009; Pau & Zhao 2014)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Stević 2009](https://doi.org/10.1016/j.jmaa.2008.12.059), *On a new integral-type operator from the Bloch space to Bloch-type spaces on the unit ball*; [Stević 2007](https://doi.org/10.1155/2007/28629), *Weighted Composition Operators between Mixed Norm Spaces and Spaces in the Unit Ball*; [Pau & Zhao 2014](https://doi.org/10.1007/s00020-014-2124-2), *Carleson Measures, Riemann–Stieltjes and Multiplication Operators on a General Family of Function Spaces*


### The Drury–Arveson Space on the Complex Unit Ball

`PaperLib.Analysis.UnitBallSpace.DruryArveson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/DruryArveson.lean) · 57 public theorems · 14 definitions · 1,157 lines

Formalizes the Drury–Arveson space $H^2_n$ on the open Euclidean unit ball $\mathbb{B}_n \subset \mathbb{C}^n$ (`Complex.DruryArvesonSpace`):

1. **Combinatorial weights and multinomial kernel expansion**: defines `Complex.druryArvesonWeight n α = (\prod_{j=1}^n \alpha_j!) / (|\alpha|!)`, proves the exact degree-$d$ multinomial identity `Complex.sum_multinomial_monomial_mul_conj`, and deduces the unconditional reproducing-kernel series `Complex.hasSum_monomial_div_druryArvesonWeight` and its diagonal specialization `Complex.hasSum_norm_monomial_sq_div_druryArvesonWeight`.
2. **Hilbert space structure and Taylor realization**: defines `Complex.DruryArvesonSpace n` wrapping $\ell^2(\mathbb{N}^n, \mathbb{C})$, equips it with `AddCommGroup`, `Module ℂ`, `NormedAddCommGroup`, `InnerProductSpace ℂ`, `CompleteSpace`, and the linear isometry `Complex.DruryArvesonSpace.toLpEquiv`, constructs the holomorphic representative `Complex.DruryArvesonSpace.evalFun`, establishes `differentiableOn_evalFun`, `hasSum_evalFun`, `ballTaylorCoeff_evalFun`, `norm_sq_eq_tsum`, `inner_eq_tsum`, `norm_evalFun_le`, reconstruction constructors `ofTaylor` and `mkOfDifferentiableOn`, and the membership criterion `Complex.mem_druryArvesonSpace_iff`.
3. **RKHS instance, exact Szegő kernel, monomials, and multiplier witness**: equips `DruryArvesonSpace n` with `RKHS ℂ (DruryArvesonSpace n) (unitBall n) ℂ`, proves the exact reproducing kernel formulas `kerFun_apply_eval`, `kernel_apply_one`, and `norm_kerFun_eq`, constructs `constOne` and `monomial`, shows coordinate multipliers `z ↦ z_j` are contractions of operator norm `1`, and verifies a concrete non-vacuity witness on `DruryArvesonSpace 2`.

**Main declarations**

- `Complex.druryArvesonWeight`, `Complex.druryArvesonWeight_def`, `Complex.druryArvesonWeight_pos`, `Complex.druryArvesonWeight_le_one`, `Complex.druryArvesonWeight_zero`, `Complex.druryArvesonWeight_single`, `Complex.sum_multinomial_monomial_mul_conj`, `Complex.hasSum_monomial_div_druryArvesonWeight`, `Complex.hasSum_norm_monomial_sq_div_druryArvesonWeight`.
- `Complex.DruryArvesonSpace`, `Complex.DruryArvesonSpace.toLpEquiv`, `Complex.DruryArvesonSpace.evalFun`, `Complex.DruryArvesonSpace.evalFun_def`, `Complex.DruryArvesonSpace.differentiableOn_evalFun`, `Complex.DruryArvesonSpace.hasSum_evalFun`, `Complex.DruryArvesonSpace.ballTaylorCoeff_evalFun`, `Complex.DruryArvesonSpace.norm_sq_eq_tsum`, `Complex.DruryArvesonSpace.inner_eq_tsum`, `Complex.DruryArvesonSpace.norm_evalFun_le`, `Complex.DruryArvesonSpace.ofTaylor`, `Complex.DruryArvesonSpace.mkOfDifferentiableOn`, `Complex.mem_druryArvesonSpace_iff`.
- `Complex.DruryArvesonSpace.instRKHS`, `Complex.DruryArvesonSpace.coe_apply`, `Complex.DruryArvesonSpace.ext_unitBall`, `Complex.DruryArvesonSpace.kerFun_apply_eval`, `Complex.DruryArvesonSpace.kernel_apply_one`, `Complex.DruryArvesonSpace.norm_kerFun_eq`, `Complex.DruryArvesonSpace.constOne`, `Complex.DruryArvesonSpace.monomial`, `Complex.DruryArvesonSpace.isMultiplier_coord`, `Complex.DruryArvesonSpace.opNorm_multiplierOp_coord_eq_one`, `Complex.DruryArvesonSpace.fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Proves multinomial kernel series expansions, completeness, RKHS structure, and Taylor realization of DruryArvesonSpace. (57 declarations; Arveson 1998; Clouâtre & Davidson 2016)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Arveson 1998](https://doi.org/10.1007/bf02392585), *Subalgebras of C*-algebras III: Multivariable operator theory*; [Drury 1978](https://doi.org/10.1090/s0002-9939-1978-0480362-8), *A generalization of von Neumann’s inequality to the complex ball*; [Clouâtre & Davidson 2016](https://doi.org/10.1016/j.aim.2016.02.035), *Duality, convexity and peak interpolation in the Drury–Arveson space*


### Forelli--Rudin Kernel and Integral Estimates on the Unit Ball

`PaperLib.Analysis.UnitBallSpace.ForelliRudin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/ForelliRudin.lean) · 15 public theorems · 2 definitions · 1,466 lines

Flags: 1 formalization caveat

Constructs the complex power kernel $K_{a,\gamma}(z) = (1 - \langle a, z \rangle)^{-\gamma}$ (`Complex.unitBallCauchyKernel`) on the open complex Euclidean unit ball $\mathbb{B}_n \subset \mathbb{C}^n$ (`Complex.unitBall n`), establishes its norm identity, holomorphicity, first and second radial derivatives, and uniform convergence to zero on compact subsets of $\mathbb{B}_n$ as $\|a_i\| \to 1^-$, and proves the classical Forelli--Rudin asymptotic integral bounds on the unit sphere $\mathbb{S}_n$ and unit ball $\mathbb{B}_n$.

**Main declarations**

- `Complex.unitBallCauchyKernel`, `Complex.unitBallCauchyKernel_def`, `Complex.unitBallCauchyKernel_apply`, `Complex.unitBallCauchyKernel_zero_left`, `Complex.unitBallCauchyKernel_zero_right`: complex power kernel $(1 - \langle a, z \rangle)^{-\gamma}$ and basic evaluations.
- `Complex.norm_unitBallCauchyKernel`, `Complex.differentiableOn_unitBallCauchyKernel`, `Complex.radialDeriv_unitBallCauchyKernel`, `Complex.iterate_two_radialDeriv_unitBallCauchyKernel`, `Complex.radialDeriv_unitBallCauchyKernel_self`, `Complex.iterate_two_radialDeriv_unitBallCauchyKernel_self`: norm formula, holomorphicity on $\mathbb{B}_n$, and first and second radial derivatives.
- `Complex.tendsto_norm_unitBallCauchyKernel_zero_uniformlyOn`: uniform convergence of $(1 - \|a_i\|^2)^\delta K_{a_i,\gamma}$ to $0$ on compact subsets of $\mathbb{B}_n$ as $\|a_i\| \to 1^-$.
- `Complex.integrable_norm_one_sub_inner_rpow_sphere`, `Complex.forelliRudin_sphere_integral_le`, `Complex.forelliRudin_ball_integral_le`: sphere integrability and the Forelli--Rudin integral estimates on $\mathbb{S}_n$ and $\mathbb{B}_n$.

**Literature-linked results**

- *theorem, close match* — Proves norm identities, radial derivative formulas, compact boundary decay, and Forelli-Rudin asymptotic integral bounds. (15 declarations; Duren & Schuster 2004; Arcozzi, Rochberg & Sawyer 2008)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*


### Cauchy--Szegő Test Kernels in General Function Spaces $F(p, q, s)$

`PaperLib.Analysis.UnitBallSpace.GeneralFunctionKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/GeneralFunctionKernel.lean) · 3 public theorems · 3 definitions · 858 lines

Proves uniform $F(p, q, s)$ quasi-norm bounds (`Complex.memGeneralFunctionSpace_testKernel`) for normalized Cauchy--Szegő test kernels $$F_a(z) = (1 - \|a\|^2)^{\gamma + 1 - \alpha} (1 - \langle a, z \rangle)^{-\gamma}, \qquad \alpha = \frac{n + 1 + q}{p},$$ on `Complex.unitBall n` for every $\gamma > \max(0, \alpha - 1)$, together with an explicit non-vacuity witness on $\mathbb{B}_2$ (`Complex.generalFunctionSpace_fin2_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`memGeneralFunctionSpace_testKernel`, `memGeneralFunctionSpace_of_bounded_radialDeriv`, `generalFunctionSpace_fin2_witness`

**Literature-linked results**

- *theorem, close match* — Proves uniform F(p, q, s) quasi-norm estimates for normalized Cauchy-Szego test kernels and constructs B_2 witnesses. (3 declarations; Pau & Zhao 2014; Arcozzi, Rochberg & Sawyer 2008)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Pau & Zhao 2014](https://doi.org/10.1007/s00020-014-2124-2), *Carleson Measures, Riemann–Stieltjes and Multiplication Operators on a General Family of Function Spaces*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*


### General Function Spaces $F(p, q, s)$ on the Open Unit Ball

`PaperLib.Analysis.UnitBallSpace.GeneralFunctionSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/GeneralFunctionSpace.lean) · 32 public theorems · 10 definitions · 1,249 lines

Flags: 2 formalization caveats

Möbius-invariant Green-weighted spaces $F(p, q, s)$ on `Complex.unitBall n`: quasi-Banach and Banach space structures, pseudo-hyperbolic half-ball estimates, and Zhang's $\alpha$-Bloch embedding.

**Public declarations** (extracted from source; the module docstring lists none)

`generalFunctionIntegral`, `generalFunctionIntegral_def`, `generalFunctionPreFunctional`, `generalFunctionPreFunctional_def`, `generalFunctionQuasinorm`, `generalFunctionQuasinorm_def`, `MemGeneralFunctionSpace`, `memGeneralFunctionSpace_iff`, `generalFunctionIntegral_nonneg`, `generalFunctionPreFunctional_nonneg`, `generalFunctionQuasinorm_nonneg`, `generalFunctionIntegral_congr`, `generalFunctionPreFunctional_congr`, `generalFunctionQuasinorm_congr`, `memGeneralFunctionSpace_congr`, `memGeneralFunctionSpace_zero`, `generalFunctionQuasinorm_zero`, `memGeneralFunctionSpace_smul`, `generalFunctionQuasinorm_smul`, `memGeneralFunctionSpace_add`, `generalFunctionQuasinorm_add_le`, `isCompact_pseudoHyperbolic_half_ball`, `one_sub_norm_sq_rpow_bounds_of_pseudoHyperbolic_half`, `integral_pseudoHyperbolic_half_ball_bounds`, `norm_blochType_le_of_memGeneralFunctionSpace`, `GeneralFunctionSpace`, `differentiableOn`, `ext`, `of`, `of_apply_of_mem`, `zero_apply`, `add_apply`, `neg_apply`, `smul_apply`, `sub_apply`, `norm_def`, `normedSpaceCoreOfLeOne`, `completeSpace_of_le_one`

**Literature-linked results**

- *theorem, close match* — Proves quasi-Banach/Banach completeness, pseudohyperbolic half-ball estimates, and embeddings into alpha-Bloch spaces. (32 declarations; Pau & Zhao 2014; Stević 2009)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Pau & Zhao 2014](https://doi.org/10.1007/s00020-014-2124-2), *Carleson Measures, Riemann–Stieltjes and Multiplication Operators on a General Family of Function Spaces*; [Stević 2009](https://doi.org/10.1016/j.jmaa.2008.12.059), *On a new integral-type operator from the Bloch space to Bloch-type spaces on the unit ball*


### Normal Weights and Mixed-Norm Holomorphic Spaces $H(p, q, \phi)$

`PaperLib.Analysis.UnitBallSpace.MixedNormSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/MixedNormSpace.lean) · 46 public theorems · 11 definitions · 1,473 lines

Flags: 3 formalization caveats

Normal radial weights $\phi$ on $[0, 1)$, $L^q$-spherical means $M_q(f, r)$, mixed-norm spaces $H(p, q, \phi)$ (`Complex.MixedNormSpace`), Stević's radial derivative estimate, and Cauchy--Szegő test kernel bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNormalWeight`, `isNormalWeight_def`, `IsNormalWeight.continuousOn`, `IsNormalWeight.pos`, `IsNormalWeight.nonneg`, `IsNormalWeight.isRadialWeight`, `IsNormalWeight.exists_exponents_le_half`, `IsNormalWeight.doubling`, `isNormalWeight_one_sub_rpow`, `sphereMean`, `sphereMean_def`, `sphereMean_nonneg`, `sphereMean_zero_fun`, `sphereMean_const_smul`, `sphereMean_congr`, `sphereMean_mono_of_norm_le`, `sphereMean_add_le`, `continuousOn_sphereMean`, `mixedNormPreFunctional`, `mixedNormPreFunctional_def`, `mixedNormPreFunctional_nonneg`, `mixedNormQuasinorm`, `mixedNormQuasinorm_def`, `mixedNormQuasinorm_nonneg`, `quasinormAddConst`, `quasinormAddConst_eq_one`, `MemMixedNormSpace`, `memMixedNormSpace_iff`, `memMixedNormSpace_zero`, `mixedNormQuasinorm_zero_fun`, `memMixedNormSpace_congr`, `mixedNormQuasinorm_congr`, `memMixedNormSpace_smul`, `mixedNormQuasinorm_const_smul`, `memMixedNormSpace_add`, `mixedNormQuasinorm_add_le`, `monotoneOn_sphereMean`, `norm_apply_le_of_memMixedNormSpace`, `norm_iterate_radialDeriv_le_of_memMixedNormSpace`, `MixedNormSpace` …

**Literature-linked results**

- *theorem, close match* — Proves Stevic's radial derivative bounds, completeness, and Cauchy-Szego test kernel membership in MixedNormSpace. (46 declarations; Stević 2007; Stević 2009)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Stević 2007](https://doi.org/10.1155/2007/28629), *Weighted Composition Operators between Mixed Norm Spaces and Spaces in the Unit Ball*; [Stević 2009](https://doi.org/10.1007/s11202-009-0121-5), *Integral-type operators from a mixed norm space to a bloch-type space on the unit ball*


### Multipliers of Scalar Reproducing Kernel Hilbert Spaces

`PaperLib.Analysis.UnitBallSpace.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/Multiplier.lean) · 32 public theorems · 3 definitions · 286 lines

This module develops the general theory of pointwise multipliers of a complex scalar reproducing kernel Hilbert space `H` over a set `X`, built on Mathlib's `RKHS ℂ H X ℂ` interface:

- the multiplier predicate `RKHS.IsMultiplier` and its unital `ℂ`-algebra closure;
- automatic boundedness of the multiplication operator `RKHS.multiplierOp` on a complete scalar RKHS via the sequential closed graph theorem (`ContinuousLinearMap.ofSeqClosedGraph`), together with its algebraic homomorphism identities;
- the reproducing-kernel adjoint eigenvalue identity `(multiplierOp H hf).adjoint (kerFun H w 1) = (starRingEnd ℂ (f w)) • kerFun H w 1` and the resulting pointwise and uniform norm bounds `‖f w‖ ≤ ‖multiplierOp H hf‖`.

**Main declarations**

- `RKHS.IsMultiplier`, `RKHS.isMultiplier_def`, `RKHS.isMultiplier_iff`, `RKHS.isMultiplier_const`, `RKHS.isMultiplier_zero`, `RKHS.isMultiplier_one`, `RKHS.IsMultiplier.add`, `RKHS.IsMultiplier.sub`, `RKHS.IsMultiplier.neg`, `RKHS.IsMultiplier.smul`, `RKHS.IsMultiplier.mul`, `RKHS.IsMultiplier.pow`, `RKHS.IsMultiplier.mem_of_exists_one`.
- `RKHS.multiplierLinearMap`, `RKHS.multiplierLinearMap_apply_eval`, `RKHS.multiplierOp`, `RKHS.multiplierOp_apply_eval`, `RKHS.multiplierOp_congr`, `RKHS.multiplierOp_const`, `RKHS.multiplierOp_zero`, `RKHS.multiplierOp_one`, `RKHS.multiplierOp_add`, `RKHS.multiplierOp_sub`, `RKHS.multiplierOp_neg`, `RKHS.multiplierOp_smul`, `RKHS.multiplierOp_mul`, `RKHS.multiplierOp_pow`.
- `RKHS.kerFun_ne_zero_of_exists_ne_zero`, `RKHS.adjoint_multiplierOp_kerFun`, `RKHS.norm_le_opNorm_multiplierOp`, `RKHS.norm_le_opNorm_multiplierOp_of_exists_ne_zero`, `RKHS.bddAbove_range_norm_of_isMultiplier`, `RKHS.sSup_range_norm_le_opNorm_multiplierOp`.

**Literature-linked results**

- *theorem, close match* — Proves unital algebra closure, closed-graph boundedness, adjoint reproducing-kernel eigenvalue identities, and norm bounds for multipliers. (34 declarations; Arveson 1998; Clouâtre & Davidson 2016)

**Sources**: [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Arveson 1998](https://doi.org/10.1007/bf02392585), *Subalgebras of C*-algebras III: Multivariable operator theory*; [Drury 1978](https://doi.org/10.1090/s0002-9939-1978-0480362-8), *A generalization of von Neumann’s inequality to the complex ball*; [Clouâtre & Davidson 2016](https://doi.org/10.1016/j.aim.2016.02.035), *Duality, convexity and peak interpolation in the Drury–Arveson space*


### Norm Equivalence Between Drury–Arveson and Besov–Dirichlet Spaces

`PaperLib.Analysis.UnitBallSpace.NormEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/NormEquivalence.lean) · 33 public theorems · 6 definitions · 792 lines

Establishes the continuous linear equivalence and exact two-sided norm inequalities between `Complex.DruryArvesonSpace n` ($H^2_n$) and `Complex.BesovDirichletSpace n m₀ (k₀ : ℝ)` ($\mathcal{H}_{m_0, k_0}(\mathbb{B}_n)$) whenever $2m_0 = n + k_0$.

**Main declarations**

- `Complex.mul_factorial_div_factorial_add_le_one`, `Complex.inv_factorial_succ_le_pow_mul_factorial_div`: factorial ratio bounds.
- `Complex.besovDirichletWeight`, `Complex.besovDirichletWeight_def`, `Complex.besovDirichletWeight_pos`, `Complex.besovDirichletWeight_zero`, `Complex.besovDirichletWeight_ne_zero`, `Complex.besovDirichletWeight_of_ne_zero`, `Complex.besovDirichletSpace_norm_sq_eq_tsum`, `Complex.besovDirichletWeight_zero_dim`, `Complex.div_factorial_mul_druryArvesonWeight_le_besovDirichletWeight`, `Complex.besovDirichletWeight_le_mul_druryArvesonWeight`: Besov–Dirichlet sequence weight, Parseval identity, and weight comparisons.
- `Complex.UnitBallSpace.instFactNegOneLtNatCast`, `Complex.daLowerConst`, `Complex.daLowerConst_def`, `Complex.daUpperConst`, `Complex.daUpperConst_def`, `Complex.daLowerConst_pos`, `Complex.daUpperConst_pos`, `Complex.daLowerConst_le_daUpperConst`: equivalence constants.
- `Complex.druryArvesonToBesovDirichlet`, `Complex.druryArvesonToBesovDirichlet_apply_eval`, `Complex.besovDirichletToDruryArveson`, `Complex.besovDirichletToDruryArveson_apply_eval`, `Complex.druryArvesonEquivBesovDirichlet`, `Complex.druryArvesonEquivBesovDirichlet_apply`, `Complex.druryArvesonEquivBesovDirichlet_symm_apply`, `Complex.druryArvesonEquivBesovDirichlet_apply_eval`, `Complex.druryArvesonEquivBesovDirichlet_symm_apply_eval`, `Complex.representative_druryArvesonEquivBesovDirichlet`, `Complex.evalFun_druryArvesonEquivBesovDirichlet_symm`, `Complex.norm_druryArvesonToBesovDirichlet_le`, `Complex.norm_besovDirichletToDruryArveson_le`, `Complex.norm_besovDirichlet_le_norm_druryArveson`, `Complex.norm_druryArveson_le_besovDirichlet`, `Complex.exists_norm_druryArveson_equiv_besovDirichlet`: continuous linear equivalence and two-sided norm inequalities.
- `Complex.exists_besovParams_of_dim`, `Complex.mem_druryArvesonSpace_iff_besovDirichlet`, `Complex.isMultiplier_druryArveson_iff_besovDirichlet`, `Complex.druryArveson_equiv_besovDirichlet_fin2_witness`: parameter existence, function-space and multiplier equivalence, and a concrete strict non-vacuity witness on $\mathbb{C}^2$.

**Literature-linked results**

- *theorem, close match* — Proves two-sided factorial ratio inequalities and continuous linear isomorphism between DruryArvesonSpace and BesovDirichletSpace. (33 declarations; Arveson 1998; Arcozzi, Rochberg & Sawyer 2008)

**Sources**: [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Arveson 1998](https://doi.org/10.1007/bf02392585), *Subalgebras of C*-algebras III: Multivariable operator theory*; [Arcozzi, Rochberg & Sawyer 2008](https://doi.org/10.1016/j.aim.2008.03.001), *Carleson measures for the Drury–Arveson Hardy space and other Besov–Sobolev spaces on complex balls*


### Multivariate Taylor Expansion and Weighted Parseval Identity on the Unit Ball

`PaperLib.Analysis.UnitBallSpace.Parseval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/Parseval.lean) · 17 public theorems · 2 definitions · 840 lines

Develops the multivariate Taylor coefficient operator `Complex.ballTaylorCoeff` on the open Euclidean unit ball `Metric.ball (0 : EuclideanSpace ℂ (Fin n)) 1`, proves the exact weighted $L^2$-Parseval identity and inner-product polarization against `Complex.weightedBallMeasure n s` ($s > -1$) via homogeneous polynomial expansion and monotone convergence, establishes kernel-weight summability and holomorphic reconstruction from weighted $\ell^2$ Taylor data, and supplies a concrete non-vacuity witness on $\mathbb{C}^2$.

**Main declarations**

- `Complex.ballTaylorCoeff`, `Complex.ballTaylorCoeff_def`, `Complex.ballTaylorCoeff_zero_fun`, `Complex.ballTaylorCoeff_zero_index`, `Complex.ballTaylorCoeff_congr`, `Complex.hasSum_ballTaylorCoeff`, `Complex.existsUnique_hasSum_ball_monomial`, `Complex.ballTaylorCoeff_add`, `Complex.ballTaylorCoeff_sub`, `Complex.ballTaylorCoeff_const_smul`, `Complex.ballTaylorCoeff_monomial`: multivariate Taylor coefficients and global monomial expansion on `Metric.ball (0 : EuclideanSpace ℂ (Fin n)) 1`.
- `Complex.lintegral_norm_sq_weightedBallMeasure_eq_tsum`, `Complex.memLp_weightedBallMeasure_iff_summable`, `Complex.integral_norm_sq_weightedBallMeasure_eq_tsum`, `Complex.integral_conj_mul_weightedBallMeasure_eq_tsum`: exact weighted $L^2$-Parseval identity, $L^2$-membership criterion, and inner-product polarization.
- `Complex.summable_norm_monomial_sq_div_monomialWeight`, `Complex.differentiableOn_tsum_of_summable_mul_monomialWeight`, `Complex.exists_nontrivial_weightedBallMeasure_fin_two`: diagonal Bergman kernel summability, holomorphic reconstruction from weighted $\ell^2$ Taylor data, and a non-vacuity witness on $\mathbb{C}^2$.

**Literature-linked results**

- *theorem, close match* — Proves exact weighted L^2 Parseval identities, inner-product polarization, and holomorphic reconstruction from weighted l^2 Taylor coefficients. (17 declarations; Zhu 2007; Arveson 1998)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Agler & McCarthy 2002](https://doi.org/10.1090/gsm/044), *Pick Interpolation and Hilbert Function Spaces*; [Arveson 1998](https://doi.org/10.1007/bf02392585), *Subalgebras of C*-algebras III: Multivariable operator theory*


### The Open Unit Ball, Holomorphic Logarithms, and the Radial Derivative

`PaperLib.Analysis.UnitBallSpace.RadialDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/RadialDerivative.lean) · 56 public theorems · 5 definitions · 882 lines

Flags: 2 formalization caveats

Foundational API for holomorphic function spaces on the open Euclidean unit ball $\mathbb{B}_n = \{z \in \mathbb{C}^n : \|z\| < 1\}$:

1. Unit ball carrier `Complex.unitBall n` in `EuclideanSpace ℂ (Fin n)` with openness, convexity, connectedness, and simple connectedness.
2. Holomorphic logarithm branches on simply connected open domains in complex normed spaces (`Complex.exists_differentiableOn_eqOn_exp_comp_of_isSimplyConnected`), uniqueness on preconnected sets (`Complex.eqOn_of_exp_eqOn_of_eq`), and canonical `Complex.unitBallLog` and real-exponent powers `Complex.unitBallRpow` on `Complex.unitBall n`.
3. Radial derivative operator $R f(z) = Df(z)(z) = \sum_{j=1}^n z_j \partial_j f(z)$ (`Complex.radialDeriv`), exponential-slice bridge $(R^m f)(z) = (d/du)^m|_{u=0} f(e^u z)$, iterated Leibniz rule, and diagonal action on monomials and multivariate Taylor coefficients.

**Main declarations**

- `Complex.unitBall`, `Complex.unitBall_def`, `Complex.mem_unitBall_iff`, `Complex.isOpen_unitBall`, `Complex.convex_unitBall`, `Complex.zero_mem_unitBall`, `Complex.nonempty_unitBall`, `Complex.isConnected_unitBall`, `Complex.isSimplyConnected_unitBall`: open Euclidean unit ball in `EuclideanSpace ℂ (Fin n)`.
- `Complex.exists_differentiableOn_eqOn_exp_comp_of_isSimplyConnected`, `Complex.eqOn_of_exp_eqOn_of_eq`, `Complex.existsUnique_differentiableOn_eqOn_exp_comp_unitBall`, `Complex.unitBallLog`, `Complex.unitBallLog_def`, `Complex.differentiableOn_unitBallLog`, `Complex.exp_unitBallLog`, `Complex.unitBallLog_zero`, `Complex.eqOn_unitBallLog_of_exp_eqOn`, `Complex.unitBallRpow`, `Complex.unitBallRpow_def`, `Complex.differentiableOn_unitBallRpow`, `Complex.norm_unitBallRpow_eq`, `Complex.unitBallRpow_zero`, `Complex.unitBallRpow_natCast`, `Complex.unitBallRpow_neg_one`, `Complex.unitBallRpow_add`, `Complex.unitBallRpow_sub`: holomorphic logarithms and canonical real-exponent powers on `Complex.unitBall n`.
- `Complex.radialDeriv`, `Complex.radialDeriv_def`, `Complex.radialDeriv_apply`, `Complex.radialDeriv_eq_sum_partialDeriv`, `Complex.radialDeriv_eq_sum_directionalDeriv`, `Complex.radialDeriv_zero_fun`, `Complex.radialDeriv_const`, `Complex.radialDeriv_at_zero`, `Complex.iterate_radialDeriv_at_zero`, `Complex.radialDeriv_add`, `Complex.radialDeriv_sub`, `Complex.radialDeriv_neg`, `Complex.radialDeriv_const_smul`, `Complex.radialDeriv_const_mul`, `Complex.radialDeriv_mul`, `Complex.radialDeriv_congr`, `Complex.iterate_radialDeriv_congr`, `Complex.differentiableOn_radialDeriv`, `Complex.differentiableOn_iterate_radialDeriv`, `Complex.iterate_radialDeriv_add`, `Complex.iterate_radialDeriv_sub`, `Complex.iterate_radialDeriv_const_smul`, `Complex.iterate_radialDeriv_const_mul`, `Complex.iterate_radialDeriv_const`, `Complex.hasDerivAt_comp_exp_smul`, `Complex.iteratedDeriv_comp_exp_smul`, `Complex.iteratedDeriv_comp_exp_smul_zero`, `Complex.iterate_radialDeriv_mul`, `Complex.radialDeriv_monomial`, `Complex.iterate_radialDeriv_monomial`, `Complex.holomorphicTaylorCoeff_iterate_radialDeriv`: radial derivative operator, exponential-slice bridge, Leibniz rule, and Taylor multiplier law.
- `Complex.radialDeriv_fin2_monomial_witness`, `Complex.unitBallLog_two_add_coord0_witness`: concrete non-vacuity witnesses on `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of holomorphic logarithm branches, exponential-slice identities, and iterated Leibniz rules for radialDeriv. (56 declarations; Duren & Schuster 2004; Stević 2009)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Paulsen & Raghupathi 2016](https://doi.org/10.1017/cbo9781316219232), *An Introduction to the Theory of Reproducing Kernel Hilbert Spaces*; [Stević 2009](https://doi.org/10.1016/j.jmaa.2008.12.059), *On a new integral-type operator from the Bloch space to Bloch-type spaces on the unit ball*


### Radial Dilations and the Riemann–Stieltjes Integral Operator on the Unit Ball

`PaperLib.Analysis.UnitBallSpace.RiemannStieltjes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/RiemannStieltjes.lean) · 26 public theorems · 4 definitions · 826 lines

Foundational API for radial dilations and the holomorphic Riemann–Stieltjes operator $$L_g f(z) = \int_0^1 R f(tz)\,g(tz)\,\frac{dt}{t}$$ on the open Euclidean unit ball $\mathbb{B}_n \subset \mathbb{C}^n$:

1. Radial dilation `Complex.radialDilate r f z = f (r • z)` for $r \in \mathbb{R}$, preservation of holomorphicity on $\mathbb{B}_n$ for $|r| \le 1$, commutation with iterated radial derivatives $R^m(f_r)(z) = (R^m f)(rz)$, and uniform convergence $R^m(f_r) \to R^m f$ on compact subsets of $\mathbb{B}_n$ as $r \to 1^-$.
2. Desingularized Riemann–Stieltjes integrand `Complex.riemannStieltjesIntegrand f g z t = (∑ j, z_j ∂_j f(tz)) g(tz)` (smooth across $t = 0$ and satisfying $t \cdot \mathrm{integrand}(f, g, z, t) = R f(tz)\,g(tz)$) and operator `Complex.riemannStieltjesOp g f z = ∫ t in 0..1, riemannStieltjesIntegrand f g z t`.
3. Algebra of `Complex.riemannStieltjesOp`: equivalence with the singular integral $\int_0^1 R f(tz)\,g(tz)\,\frac{dt}{t}$, vanishing at $0$, $\mathbb{C}$-linearity in $f$, annihilation of constants, preservation of holomorphicity on $\mathbb{B}_n$, and the fundamental radial-derivative identities $R(L_g f) = (Rf)\,g$ and $R^2(L_g f) = (R^2 f)\,g + (Rf)(Rg)$.
4. Concrete non-vacuity witness on monomials in `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `Complex.radialDilate`, `Complex.radialDilate_def`, `Complex.radialDilate_apply`, `Complex.radialDilate_zero_fun`, `Complex.radialDilate_add`, `Complex.radialDilate_sub`, `Complex.radialDilate_const_smul`, `Complex.radialDilate_at_zero`, `Complex.differentiableOn_radialDilate`, `Complex.iterate_radialDeriv_radialDilate`, `Complex.tendsto_iterate_radialDeriv_radialDilate_uniformlyOn`: radial dilations on `unitBall n`, commutation with `radialDeriv^[m]`, and compact-set uniform convergence as `r → 1⁻`.
- `Complex.riemannStieltjesIntegrand`, `Complex.riemannStieltjesIntegrand_def`, `Complex.riemannStieltjesIntegrand_apply`, `Complex.mul_riemannStieltjesIntegrand`, `Complex.riemannStieltjesOp`, `Complex.riemannStieltjesOp_def`, `Complex.riemannStieltjesOp_apply`, `Complex.riemannStieltjesOp_eq_intervalIntegral_div`, `Complex.riemannStieltjesOp_at_zero`, `Complex.riemannStieltjesOp_add_right`, `Complex.riemannStieltjesOp_sub_right`, `Complex.riemannStieltjesOp_const_smul_right`, `Complex.riemannStieltjesOp_zero_right`, `Complex.riemannStieltjesOp_const_right`, `Complex.differentiableOn_riemannStieltjesOp`, `Complex.radialDeriv_riemannStieltjesOp`, `Complex.iterate_two_radialDeriv_riemannStieltjesOp`: Riemann–Stieltjes integral operator on `unitBall n`, holomorphicity, and first- and second-order radial derivative identities.
- `Complex.riemannStieltjesOp_fin2_monomial_witness`: concrete non-vacuity witness on monomials in `EuclideanSpace ℂ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Proves holomorphicity preservation, commutation with radial derivatives, compact convergence under dilations, and integrand smoothness. (26 declarations; Pau & Zhao 2014; Stević 2009)

**Sources**: [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Pau & Zhao 2014](https://doi.org/10.1007/s00020-014-2124-2), *Carleson Measures, Riemann–Stieltjes and Multiplication Operators on a General Family of Function Spaces*; [Stević 2009](https://doi.org/10.1016/j.jmaa.2008.12.059), *On a new integral-type operator from the Bloch space to Bloch-type spaces on the unit ball*; [Stević 2009](https://doi.org/10.1007/s11202-009-0121-5), *Integral-type operators from a mixed norm space to a bloch-type space on the unit ball*


### Weighted Bergman Measures and Monomial Moments on the Complex Unit Ball

`PaperLib.Analysis.UnitBallSpace.WeightedMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/UnitBallSpace/WeightedMeasure.lean) · 25 public theorems · 5 definitions · 694 lines

Constructs the normalized Euclidean volume probability measure `Complex.normalizedBallVolume n` and the standard weighted Bergman measure $\mathrm{d}v_s(z) = (1 - \|z\|^2)^s\,\mathrm{d}v(z)$ (`Complex.weightedBallMeasure n s`, $s > -1$) on `Metric.ball (0 : EuclideanSpace ℂ (Fin n)) 1`. Establishes exact monomial moments `Complex.monomialWeight n s α` via dimension induction and the Euler Beta--Gamma identity, deduces the exact Euclidean ball volume $\pi^n / n!$, finiteness for $s > -1$, unitary invariance, and monomial orthogonality under unitary coordinate rotations.

**Main declarations**

- `Complex.normalizedBallVolume`, `Complex.normalizedBallVolume_def`, `Complex.volume_euclideanComplex_ball_eq`, `Complex.isProbabilityMeasure_normalizedBallVolume`, `Complex.instIsProbabilityMeasureNormalizedBallVolume`, `Complex.ae_mem_ball_normalizedBallVolume`: normalized volume probability measure on the unit ball in $\mathbb{C}^n$.
- `Complex.weightedBallMeasure`, `Complex.weightedBallMeasure_def`, `Complex.weightedBallMeasure_zero`, `Complex.ae_mem_ball_weightedBallMeasure`, `Complex.lintegral_weightedBallMeasure_eq`, `Complex.integral_weightedBallMeasure_eq`, `Complex.weightedBallMeasure_univ`, `Complex.isFiniteMeasure_weightedBallMeasure`, `Complex.instIsFiniteMeasureWeightedBallMeasure`, `Complex.aestronglyMeasurable_weightedBallMeasure_of_continuousOn`, `Complex.measurePreserving_normalizedBallVolume_of_linearIsometryEquiv`, `Complex.measurePreserving_weightedBallMeasure_of_linearIsometryEquiv`: weighted Bergman measure on the unit ball, density reduction formulas, finiteness for $s > -1$, and unitary invariance.
- `Complex.monomialWeight`, `Complex.monomialWeight_def`, `Complex.monomialWeight_pos`, `Complex.monomialWeight_zero_alpha`, `Complex.lintegral_norm_monomial_sq_volume_ball`, `Complex.lintegral_norm_monomial_sq_weightedBallMeasure`, `Complex.memLp_monomial_weightedBallMeasure`, `Complex.integrable_norm_monomial_sq_weightedBallMeasure`, `Complex.integral_norm_monomial_sq_weightedBallMeasure`, `Complex.integrable_monomial_mul_conj_weightedBallMeasure`, `Complex.integral_monomial_mul_conj_ball_eq_zero`, `Complex.integral_monomial_mul_conj_weightedBallMeasure_eq_zero`: exact monomial moments and orthogonality.

**Literature-linked results**

- *theorem, close match* — Proves exact Euler Beta-Gamma monomial moments, ball volume pi^n / n!, finiteness for s > -1, and unitary orthogonality. (25 declarations; Duren & Schuster 2004; Lieb & Loss 2001)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Zhu 2007](https://doi.org/10.1090/surv/138), *Operator Theory in Function Spaces*; [Duren & Schuster 2004](https://doi.org/10.1090/surv/100), *Bergman Spaces*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*


