# Fock Space

Area `PaperLib.Analysis.FockSpace` of DeepMind's PaperLib: 13 modules, 758 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachFock` | 44 | Planar Weighted Lebesgue Spaces $L_\alpha^p(\mathrm{d}\mu)$ and Banach Fock Spaces $F_\alpha^p$ |
| `BerezinBMO` | 37 | Gaussian Heat and Berezin Transforms on Planar $\mathrm{BMO}$ |
| `BerezinMeasure` | 81 | Planar Lattices and Berezin Transforms of Positive Borel Measures |
| `ExponentialType` | 84 | Entire Functions of Exponential Type and Derivative-Norm Banach Spaces |
| `HarmonicToeplitz` | 21 | Infinite-Order Differential Operators and Harmonic Fock Toeplitz Representations |
| `KernelCalculus` | 70 | Polynomial–Gaussian Fock Kernel Composition Calculus and Wick Contractions |
| `MultiPartialDeriv` | 20 | Multi-Index Partial Derivatives on `ℂᵈ` |
| `OrthogonalBergman` | 69 | Orthogonal Bergman Projection, Minimal-L² Extension, and Model Kernels on Fock Spaces |
| `Polyanalytic` | 72 | Polyanalytic Functions, Fock Raising Operators, and Planar Landau Eigenspaces |
| `ProductFock` | 54 | Multivariate Bargmann–Fock Spaces, Monomial Hilbert Basis, and Parseval Identity |
| `Toeplitz` | 83 | Unbounded Fock Toeplitz Operators, Gaussian Invariant Spaces, and Harmonic Symbols |
| `WeightedComposition` | 38 | Weighted Composition Operators and Complex Symmetry on the Bargmann–Fock Space |
| `WickContraction` | 85 | Holomorphic–Antiholomorphic Polynomials and Gaussian Wick Contractions |

### Planar Weighted Lebesgue Spaces $L_\alpha^p(\mathrm{d}\mu)$ and Banach Fock Spaces $F_\alpha^p$

`PaperLib.Analysis.FockSpace.BanachFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/BanachFock.lean) · 44 public theorems · 14 definitions · 1,471 lines

Flags: 2 formalization caveats

For a Gaussian scale parameter $\alpha > 0$, exponent $p \in (0, \infty]$, and positive Borel measure $\mu$ on $\mathbb{C}$, this module formalizes:

1. **Gaussian-weighted Lebesgue spaces $L_\alpha^p(\mathrm{d}\mu)$**: the weight $w_\alpha(z) = \exp(-\alpha |z|^2 / 2)$, membership `Complex.MemWeightedFockLp`, extended and real-valued norms `Complex.weightedFockLpENorm` and `Complex.weightedFockLpNorm`, and the high-exponent limit $\lim_{p \to \infty} \|f\|_{p, \mu} = \|f\|_{\infty, \mu}$ for finite $\mu$.
2. **Planar Banach Fock spaces $F_\alpha^p$**: membership `Complex.MemFockLp`, normalized Fock norms `Complex.fockAlphaENorm` and `Complex.fockAlphaNorm`, pointwise growth bounds $|f(a) e^{-\alpha |a|^2 / 2}| \le \|f\|_{p, \alpha}$ ($1 \le p \le \infty$), continuous embeddings $F_\alpha^p \subseteq F_\alpha^q \subseteq F_\alpha^\infty$, the high-exponent limit $\lim_{p \to \infty} \|f\|_{p, \alpha} = \|f\|_{\infty, \alpha}$ on $\bigcup_{p \ge 1} F_\alpha^p$, and the complex Banach space structure on `Complex.FockSpaceLp α p` ($1 \le p \le \infty$).
3. **Reproducing kernels, radial dilations, and witnesses**: `Complex.fockRawKernel`, `Complex.fockNormKernelFun` ($\|k_z\|_{p, \alpha} = 1$ and $k_z \to 0$ locally uniformly as $|z| \to \infty$), radial dilations `Complex.fockRadialDilate` mapping $F_\alpha^\infty$ into $F_\alpha^1$, and non-vacuity witnesses separating $F_\alpha^\infty$ from $\bigcup_{p \ge 1} F_\alpha^p$.

**Main declarations**

- `Complex.fockWeightAlpha`, `Complex.fockWeightedAlpha`, `Complex.MemWeightedFockLp`, `Complex.weightedFockLpENorm`, `Complex.weightedFockLpNorm`, `Complex.tendsto_weightedFockLpENorm_atTop`, `Complex.tendsto_weightedFockLpNorm_atTop`
- `Complex.fockAlphaENorm`, `Complex.fockAlphaNorm`, `Complex.MemFockLp`, `Complex.norm_apply_mul_exp_le_fockAlphaNorm`, `Complex.fockAlphaNorm_top_le`, `Complex.MemFockLp.mono`, `Complex.fockAlphaNorm_le_of_le`, `Complex.exists_fockAlphaNorm_le_of_le`, `Complex.tendsto_fockAlphaNorm_atTop_of_memFockLp`, `Complex.FockSpaceLp`, `Complex.FockSpaceLp.instNormedAddCommGroup`, `Complex.FockSpaceLp.instNormedSpace`, `Complex.FockSpaceLp.instCompleteSpace`
- `Complex.fockRawKernel`, `Complex.fockNormKernelFun`, `Complex.memFockLp_fockNormKernelFun`, `Complex.fockAlphaNorm_fockNormKernelFun`, `Complex.tendstoLocallyUniformly_fockNormKernelFun`, `Complex.fockRadialDilate`, `Complex.memFockLp_one_fockRadialDilate`, `Complex.fockAlphaNorm_top_fockRadialDilate_le`, `Complex.memFockLp_const_one`, `Complex.exists_memFockLp_top_not_memFockLp_of_le`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*; [Isralowitz & Zhu 2010](https://doi.org/10.1007/s00020-010-1768-9), *Toeplitz Operators on the Fock Space*


### Gaussian Heat and Berezin Transforms on Planar $\mathrm{BMO}$

`PaperLib.Analysis.FockSpace.BerezinBMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/BerezinBMO.lean) · 37 public theorems · 4 definitions · 1,258 lines

This module formalizes condition $(\mathrm{I}_1)$, the planar Gaussian heat transform $B_\beta \varphi$, and the $t$-Berezin transform $\widetilde{\varphi}_t = B_{\alpha t / 2} \varphi$ for measurable symbols $\varphi : \mathbb{C} \to \mathbb{C}$, together with Gaussian oscillation, $L^\infty$-invariance across scales and modulus, and $C_0(\mathbb{C})$ scale invariance via Gaussian semigroup convolution and Vitali's convergence theorem on $\mathrm{BMO}(\mathbb{C}, \mathrm{d}A)$.

**Main declarations**

- `Complex.SatisfiesConditionI1`, `Complex.HasGaussianHeat`, `Complex.gaussianHeatTransform`, `Complex.berezinFun`, `Complex.berezinFun_two_eq`, `Complex.satisfiesConditionI1_iff_hasGaussianHeat_norm`, `Complex.satisfiesConditionI1_iff_hasGaussianHeat`
- `Complex.bmoSeminorm_norm_le`, `Complex.bmoSeminorm_ofReal_norm_le`, `Complex.memBMO_norm_of_memBMO`, `Complex.memBMO_ofReal_norm_of_memBMO`
- `Complex.exists_gaussianHeat_ball_one_oscillation_bound`, `Complex.hasGaussianHeat_of_memBMO`, `Complex.satisfiesConditionI1_of_memBMO`, `Complex.continuous_gaussianHeatTransform_of_memBMO`, `Complex.continuous_berezinFun_of_memBMO`, `Complex.integrable_norm_sub_gaussianHeatTransform_mul_exp`, `Complex.exists_gaussianHeat_oscillation_bound`, `Complex.exists_norm_gaussianHeatTransform_sub_le`
- `Complex.memLp_top_gaussianHeatTransform_iff_of_memBMO`, `Complex.memLp_top_gaussianHeatTransform_iff_norm_of_memBMO`, `Complex.memLp_top_berezinFun_iff_of_memBMO`, `Complex.memLp_top_berezinFun_iff_norm_of_memBMO`
- `Complex.gaussianHeatTransform_eq_convolution_of_memBMO`, `Complex.tendsto_cocompact_gaussianHeatTransform_iff_of_memBMO`, `Complex.exists_c0_gaussianHeatTransform_iff_of_memBMO`, `Complex.tendsto_cocompact_berezinFun_iff_of_memBMO`, `Complex.exists_c0_berezinFun_iff_of_memBMO`
- `Complex.gaussianHeatTransform_const`, `Complex.berezinFun_const`, `Complex.memBMO_and_memLp_top_and_not_c0_gaussianHeatTransform_const_one`, `Complex.gaussianHeatTransform_exp_neg_norm_sq`, `Complex.memBMO_and_exists_c0_gaussianHeatTransform_exp_neg_norm_sq`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Xia & Zheng 2012](https://doi.org/10.1016/j.jfa.2012.10.003), *Localization and Berezin transform on the Fock space*; [Stroethoff 1992](https://doi.org/10.1307/mmj/1029004449), *Hankel and Toeplitz operators on the Fock space*


### Planar Lattices and Berezin Transforms of Positive Borel Measures

`PaperLib.Analysis.FockSpace.BerezinMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/BerezinMeasure.lean) · 81 public theorems · 6 definitions · 1,471 lines

This module formalizes planar $r$-lattices in $\mathbb{C}$, condition $(\mathrm{M})$, and the extended (`ℝ≥0∞`-valued) and real-valued $t$-Berezin transforms $\widetilde{\mu}_t$ of positive Borel measures $\mu$ on $\mathbb{C}$. It bridges absolutely continuous measures $\mathrm{d}\mu = \varphi\, \mathrm{d}A$ ($\varphi \ge 0$) to condition $(\mathrm{I}_1)$ and `Complex.berezinFun`, and proves the $L^p(\mathbb{C}, \mathrm{d}A)$ / $\ell^p$ and $C_0(\mathbb{C})$ / $c_0$ equivalences between $\widetilde{\mu}_t$, moving ball masses $z \mapsto \mu(B(z, \delta))$, and lattice ball sequences $\{\mu(B(a_k, r))\}_{k=0}^\infty$.

**Main declarations**

- `Complex.IsPlanarLattice`, `Complex.IsPlanarLattice.of_cover_and_disjoint`, `Complex.planarGridLattice`, `Complex.isPlanarLattice_planarGridLattice`, `Complex.exists_tsum_exp_le_of_isPlanarLattice`
- `Complex.SatisfiesConditionM`, `Complex.satisfiesConditionM_iff_norm_exp`, `Complex.satisfiesConditionM_iff_integrable_exp_sub_sq`, `Complex.HasFiniteBerezinMeasure`, `Complex.berezinMeasureENNReal`, `Complex.berezinMeasure`, `Complex.HasFiniteBerezinMeasure.continuous_berezinMeasure`, `Complex.satisfiesConditionM_withDensity_iff_satisfiesConditionI1`, `Complex.berezinMeasure_withDensity_eq_berezinFun`
- `Complex.measure_ball_le_berezinMeasureENNReal`, `Complex.berezinMeasure_memLp_tfae`, `Complex.memLp_berezinMeasure_iff_memLp_measure_ball`, `Complex.memLp_berezinMeasure_iff_memℓp`, `Complex.memLp_berezinMeasure_iff`, `Complex.isFiniteMeasure_of_memℓp_one`
- `Complex.berezinMeasure_c0_tfae`, `Complex.exists_c0_berezinMeasure_iff_tendsto_measure_ball`, `Complex.exists_c0_berezinMeasure_iff_tendsto_lattice`, `Complex.exists_c0_berezinMeasure_iff`
- `Complex.berezinMeasure_dirac`, `Complex.memLp_berezinMeasure_dirac`, `Complex.exists_c0_berezinMeasure_dirac`, `Complex.berezinMeasure_volume`, `Complex.memLp_top_and_not_memLp_and_not_c0_berezinMeasure_volume`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Isralowitz & Zhu 2010](https://doi.org/10.1007/s00020-010-1768-9), *Toeplitz Operators on the Fock Space*; [Xia & Zheng 2012](https://doi.org/10.1016/j.jfa.2012.10.003), *Localization and Berezin transform on the Fock space*


### Entire Functions of Exponential Type and Derivative-Norm Banach Spaces

`PaperLib.Analysis.FockSpace.ExponentialType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/ExponentialType.lean) · 84 public theorems · 12 definitions · 1,221 lines

This module develops the multivariate exponential-type class $\mathcal{E}_d$, the derivative-type norms $q_r(U) = \sup_{\alpha \in \mathbb{N}_0^d} |\partial^\alpha U(0)| / r^{|\alpha|}$, and the complex Banach spaces $E_r^{(d)} = \{ U \in \mathcal{O}(\mathbb{C}^d) : q_r(U) < \infty \}$ on $\mathbb{C}^d$, together with their one-variable specializations (`IsExponentialType1`, `derivTypeNorm1`, `conjMirror`) and 1D-to-2D lifting identities.

**Main declarations**

- `Complex.IsExponentialType`, `Complex.IsExponentialType1`, `Complex.isExponentialType1_iff_comp`, `Complex.derivTypeNorm`, `Complex.HasFiniteDerivTypeNorm`, `Complex.derivTypeNorm1`, `Complex.HasFiniteDerivTypeNorm1`, `Complex.derivTypeNorm1_eq_derivTypeNorm`, `Complex.conjMirror`: exponential-type predicates, derivative-type norms $q_r$, and the conjugate-mirror involution $g^*(z) = \overline{g(\overline{z})}$.
- `Complex.ExponentialTypeSpace`, `Complex.exponentialTypeEquivLp`: the Banach space $E_r^{(d)}$ equipped with `NormedAddCommGroup`, `NormedSpace ℂ`, and `CompleteSpace`, together with its surjective linear isometry `ExponentialTypeSpace d r ≃ₗᵢ[ℂ] lp (fun _ : Fin d → ℕ ↦ ℂ) ∞`.
- `Complex.isExponentialType_iff_exists_hasFiniteDerivTypeNorm`, `Complex.isExponentialType1_iff_exists_hasFiniteDerivTypeNorm1`, `Complex.norm_le_derivTypeNorm_mul_exp`, `Complex.hasFiniteDerivTypeNorm_of_exp_bound`, `Complex.derivTypeNorm_le_of_exp_bound`, `Complex.hasFiniteDerivTypeNorm_multiPartialDeriv`, `Complex.derivTypeNorm_multiPartialDeriv_le`, `Complex.hasFiniteDerivTypeNorm_mul`, `Complex.derivTypeNorm_mul_le`, `Complex.taylorPoly`, `Complex.taylorPoly1`, `Complex.derivTypeNorm_sub_taylorPoly_le`, `Complex.tendsto_derivTypeNorm_sub_taylorPoly`: characterization $\mathcal{E}_d = \bigcup_{r > 0} E_r^{(d)}$, differentiation and product estimates, and Taylor-polynomial approximation in $q_s$ for $s > r$.
- `Complex.ExponentialTypeSpace.instNontrivial`, `Complex.not_isExponentialType1_exp_sq`: non-vacuity witness $z \mapsto \exp(\sum_j z_j)$ and negative witness $z \mapsto \exp(z^2)$.

**Sources**: [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Levin 1964](https://doi.org/10.1090/mmono/005), *Distribution of Zeros of Entire Functions*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Infinite-Order Differential Operators and Harmonic Fock Toeplitz Representations

`PaperLib.Analysis.FockSpace.HarmonicToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/HarmonicToeplitz.lean) · 21 public theorems · 1 definitions · 673 lines

This module develops infinite-order differential operators $G(D)h(z) = \sum_{n=0}^\infty \frac{G^{(n)}(0)}{n!} h^{(n)}(z)$ on the one-variable exponential-type spaces $E_r^{(1)}$ and $H(1)$, and proves the differential representation $T_{f + \overline{g}} h = f h + g^*(D) h$ for Fock Toeplitz operators with harmonic exponential-type symbols $f + \overline{g}$ (`f, g, h ∈ H(1)`), together with the non-injectivity witness $T_{\overline{z}} h = h'$ ($T_{\overline{z}} 1 = 0$) on the dense invariant subspace $\mathcal{H}(\mathbb{C})$.

**Main declarations**

- `Complex.infOrderDiff`, `Complex.infOrderDiff_def`, `Complex.infOrderDiff_apply`, `Complex.infOrderDiff_conjMirror_apply`: infinite-order differential operator $G(D)h$ and its conjugate-mirror specialization $g^*(D)h$.
- `Complex.iteratedDeriv_infOrderDiff`, `Complex.differentiable_infOrderDiff`, `Complex.hasFiniteDerivTypeNorm1_infOrderDiff`, `Complex.derivTypeNorm1_infOrderDiff_le`, `Complex.derivTypeNorm1_infOrderDiff_conjMirror_le`, `Complex.isExponentialType1_infOrderDiff`, `Complex.infOrderDiff_sub_left`, `Complex.infOrderDiff_conjMirror_taylorPoly1`: term-by-term differentiation, closure in $E_r^{(1)}$ and $H(1)$, and the quantitative bound `derivTypeNorm1 r (infOrderDiff G h) ≤ exp (r * s) * derivTypeNorm1 s G * derivTypeNorm1 r h`.
- `Complex.fockToeplitz_conj_pow_eq_iteratedDeriv`, `Complex.fockToeplitz_conj_eq_infOrderDiff`, `Complex.fockToeplitz_harmonic_eq`, `Complex.fockToeplitzInvariantLM_harmonic_eq`, `Complex.fockToeplitz_conj_id_eq_deriv`, `Complex.fockToeplitz_conj_id_const_one`: co-analytic monomial and harmonic Toeplitz differential representations and Remark witness.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Engliš 2009](https://doi.org/10.1016/j.jmaa.2009.12.028), *Berezin transform on the harmonic Fock space*; [Berger & Coburn 1987](https://doi.org/10.1090/s0002-9947-1987-0882716-4), *Toeplitz operators on the Segal-Bargmann space*


### Polynomial–Gaussian Fock Kernel Composition Calculus and Wick Contractions

`PaperLib.Analysis.FockSpace.KernelCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/KernelCalculus.lean) · 70 public theorems · 5 definitions · 870 lines

For `m ≤ n`, develops the algebraic and analytic composition calculus of polynomial-weighted model Bargmann–Fock Schwartz kernels `Complex.modelBergmanKernel`, `Complex.modelOrthogonalBergmanKernel`, and `Complex.modelExtensionKernel` on `Fin n → ℂ` using `Complex.fockWickComp`.

**Main declarations**

- `Complex.fockKernelComp`, `Complex.fockMixedKernelComp`, `Complex.fockExtKernelComp`, degree bounds, parity preservation, exact integral convolution formulas, and uniqueness
- Diagonal reductions (`Complex.fockKernelComp_eq_killNormal_diag`, `Complex.fockMixedKernelComp_eq_killNormalRight_diag`, `Complex.fockExtKernelComp_one_left`), factor-moving rules, and normal-variable decomposition formulas
- Tangential coordinate independence factorizations, odd normal vanishing, and full quadratic and cubic Wick contraction tables.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Multi-Index Partial Derivatives on `ℂᵈ`

`PaperLib.Analysis.FockSpace.MultiPartialDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/MultiPartialDeriv.lean) · 20 public theorems · 4 definitions · 533 lines

This module defines the mixed complex partial derivative operator $\partial^\alpha$ (`Complex.multiPartialDeriv`) on `(Fin d → ℂ) → ℂ` and establishes its algebraic, Leibniz, product, dimension-reduction, and Cauchy–Taylor coefficient identities.

**Main declarations**

- `Complex.multiPartialDeriv`, `Complex.multiPartialDeriv_def`, `Complex.multiPartialDeriv_zero`, `Complex.multiPartialDeriv_zero_fun`, `Complex.multiPartialDeriv_single`, `Complex.differentiable_multiPartialDeriv`, `Complex.multiPartialDeriv_add_index`, `Complex.multiPartialDeriv_add`, `Complex.multiPartialDeriv_const_smul`, `Complex.multiPartialDeriv_neg`, `Complex.multiPartialDeriv_sub`, `Complex.multiPartialDeriv_finsetSum`: mixed partial derivatives and linearity/composition.
- `Complex.multiIndexIic`, `Complex.multiPartialDeriv_mul`, `Complex.multiPartialDeriv_prod`, `Complex.multiPartialDeriv_fin_one`, `Complex.multiPartialDeriv_fin_two`, `Complex.multiPartialDeriv_monomial_zero`: multivariate Leibniz rule, separated products, 1D/2D coordinate identities, and monomial evaluation.
- `Complex.multiPartialDeriv_zero_eq_factorial_mul_holomorphicTaylorCoeff`, `Complex.hasSum_multiPartialDeriv_zero`: identification with `Complex.holomorphicTaylorCoeff` and global multivariate Taylor series on `ℂᵈ`.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Levin 1996](https://doi.org/10.1090/mmono/150), *Lectures on entire functions*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Orthogonal Bergman Projection, Minimal-L² Extension, and Model Kernels on Fock Spaces

`PaperLib.Analysis.FockSpace.OrthogonalBergman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/OrthogonalBergman.lean) · 69 public theorems · 16 definitions · 1,066 lines

For `α > 0` and `m ≤ n`, develops subspace restriction, the vanishing and orthogonal Bergman subspaces, minimal-`L²` holomorphic extension, and explicit model Schwartz kernels on `Complex.MultiBargmannFockSpace α n`.

**Main declarations**

- `Complex.fockSubspaceIncl`, `Complex.fockTangentialProj`, `Complex.fockNormalProj`, `Complex.fockRestrictCLM`
- `Complex.vanishingFockSubmodule`, `Complex.orthogonalFockSubmodule`, `Complex.orthogonalFockProjection`, `Complex.fockExtensionLI`
- `Complex.adjoint_fockRestrictCLM`, `Complex.norm_fockExtensionLI_le`, `Complex.norm_fockExtensionLI_eq_iff`, `Complex.integral_norm_sq_fockExtensionLI_semiclassical`, `Complex.sSup_norm_fockExtensionLI_weight_eq`
- `Complex.multiFockKernel`, `Complex.modelBergmanKernel`, `Complex.modelOrthogonalBergmanKernel`, `Complex.modelExtensionKernel`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Polyanalytic Functions, Fock Raising Operators, and Planar Landau Eigenspaces

`PaperLib.Analysis.FockSpace.Polyanalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/Polyanalytic.lean) · 72 public theorems · 9 definitions · 798 lines

This module develops the one-variable Wirtinger calculus of polyanalytic functions of order $N$, the Fock raising operator $\mathcal{R}_\alpha = \partial_z - \alpha \bar{z}$, the planar Landau (magnetic Laplacian) operator $\widetilde{L}_\alpha = -\partial_z \partial_{\bar{z}} + \alpha \bar{z} \partial_{\bar{z}}$, Weyl phase-translation covariance, and polyanalytic Bargmann--Fock submodules of $L^2(\mathbb{C}, d\mu_\alpha)$:

1. **Scalar Wirtinger operators and mixed symmetry**: the one-variable operators `Complex.dzScalar` ($\partial_z$) and `Complex.dbarScalar` ($\partial_{\bar{z}}$) built on `TauCeti.wirtingerDeriv` and `TauCeti.conjWirtingerDeriv`, iterated operators `Complex.iteratedDz` and `Complex.iteratedDbar`, Leibniz rules, action on `conj`, smoothness preservation on $C^\infty(\mathbb{R}^2, \mathbb{C})$, and mixed second-derivative commutation `Complex.dbarScalar_dzScalar_comm`.
2. **Polyanalytic functions of order $N$**: the predicate `Complex.IsPolyanalytic N F` ($F \in C^\infty$ and $\partial_{\bar{z}}^N F = 0$), exact characterizations at orders $0$ and $1$ (`Complex.isPolyanalytic_one_iff : IsPolyanalytic 1 F ↔ Differentiable ℂ F`), vector-space closure, order monotonicity, polynomial expansions $\sum_{k < N} a_k(z) \bar{z}^k$ with entire coefficients, and strict order separation witnesses.
3. **Fock raising operator, Landau eigenspaces, and Weyl covariance**: the operators `Complex.fockRaisingOp α` and `Complex.landauOp α`, canonical commutation $[\partial_{\bar{z}}, \mathcal{R}_\alpha] = -\alpha I$, exact Landau eigenvalue identity $\widetilde{L}_\alpha (\mathcal{R}_\alpha^r F_0) = \alpha r \mathcal{R}_\alpha^r F_0$ and sharp polyanalytic order $r + 1$ for entire $F_0$, commutation with Weyl phase shifts `Complex.weylShiftFun`, and the submodule hierarchy `Complex.polyanalyticFockSubmodule α N` with `polyanalyticFockSubmodule α 1 = bargmannFockSubmodule α` and strict inclusion at $N = 2$.

**Main declarations**

- Scalar Wirtinger calculus (`Complex`): `dzScalar`, `dbarScalar`, `iteratedDz`, `iteratedDbar`, `dbarScalar_eq_zero_of_differentiableAt`, `dzScalar_eq_deriv_of_differentiableAt`, `contDiff_dzScalar`, `contDiff_dbarScalar`, `dzScalar_conj`, `dbarScalar_conj`, `dbarScalar_dzScalar_comm`.
- Polyanalytic functions (`Complex`): `IsPolyanalytic`, `isPolyanalytic_zero_iff`, `isPolyanalytic_one_iff`, `isPolyanalytic_succ_iff`, `IsPolyanalytic.mono`, `isPolyanalytic_sum_mul_conj_pow`, `isPolyanalytic_two_conj`, `not_isPolyanalytic_one_conj`.
- Raising operator, Landau operator, Weyl shifts, and Fock submodules (`Complex`): `fockRaisingOp`, `landauOp`, `landauOp_eq_neg_fockRaisingOp_dbarScalar`, `dbarScalar_fockRaisingOp`, `dbarScalar_iterate_fockRaisingOp_of_differentiable`, `landauOp_iterate_fockRaisingOp`, `isPolyanalytic_iterate_fockRaisingOp`, `not_isPolyanalytic_iterate_fockRaisingOp_const_one`, `weylShiftFun`, `weylShiftFun_eq_weylTranslation`, `dbarScalar_weylShiftFun`, `fockRaisingOp_weylShiftFun`, `iterate_fockRaisingOp_weylShiftFun`, `landauOp_weylShiftFun`, `isPolyanalytic_weylShiftFun`, `polyanalyticFockSubmodule`, `polyanalyticFockSubmodule_zero`, `polyanalyticFockSubmodule_one_eq_bargmannFockSubmodule`, `polyanalyticFockSubmodule_mono`, `polyanalyticFockSubmodule_one_lt_two`.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Vasilevski 2000](https://doi.org/10.1007/978-3-0348-8403-7_28), *Poly-Fock Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Multivariate Bargmann–Fock Spaces, Monomial Hilbert Basis, and Parseval Identity

`PaperLib.Analysis.FockSpace.ProductFock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/ProductFock.lean) · 54 public theorems · 8 definitions · 1,347 lines

For `α : ℝ` and `d : ℕ`, this module constructs the product Gaussian probability measure `Complex.gaussianPiMeasure α d` on `Fin d → ℂ` and formalizes the multivariate Bargmann–Fock Hilbert space `Complex.MultiBargmannFockSpace α d` of square-integrable entire functions:

1. **Product Gaussian measure and moments**: for `0 < α`, `gaussianPiMeasure α d` is a Borel probability measure positive on nonempty open sets, monomials lie in `L²`, and exact pairwise Gaussian moments hold by product integration.
2. **Completeness, Hilbert space API, and orthogonal projection**: `multiBargmannFockSubmodule α d` is a closed complex subspace of `Lp ℂ 2 (gaussianPiMeasure α d)` with unique entire representatives, yielding the complex Hilbert space `MultiBargmannFockSpace α d`, its `FunLike` coercion, and the orthogonal projection `multiBargmannFockProjection α d`.
3. **Orthonormal monomial Hilbert basis, Parseval identity, and exponential-type embedding**: the normalized monomials `multiFockMonomial α d` form an orthonormal `HilbertBasis` (`multiFockMonomialBasis α d`), with Taylor inner products via `Complex.holomorphicTaylorCoeff`, the Parseval Taylor identity, and the exponential-type `L²` norm bound.

**Main declarations**

- `Complex.gaussianPiMeasure`, `Complex.gaussianPiMeasure_def`, `Complex.gaussianPiMeasure_univ`, `Complex.instIsProbabilityMeasureGaussianPiMeasure`, `Complex.isOpenPosMeasure_gaussianPiMeasure`, `Complex.instIsOpenPosMeasureGaussianPiMeasure`, `Complex.memLp_monomial_gaussianPiMeasure`, `Complex.integral_conj_monomial_mul_monomial_gaussianPiMeasure`
- `Complex.multiBargmannFockSubmodule`, `Complex.mem_multiBargmannFockSubmodule_iff`, `Complex.memLp_conj_zero_gaussianPiMeasure`, `Complex.toLp_conj_zero_notMem_multiBargmannFockSubmodule`, `Complex.isClosed_multiBargmannFockSubmodule`, `Complex.MultiBargmannFockSpace`, `Complex.MultiBargmannFockSpace.ofEntire`, `Complex.multiBargmannFockProjection`, `Complex.inner_multiBargmannFockProjection_right`, `Complex.multiBargmannFockProjection_of_mem`, `Complex.norm_sq_eq_norm_projection_sq_add_norm_sub_projection_sq`
- `Complex.multiFockMonomial`, `Complex.orthonormal_multiFockMonomial`, `Complex.integral_conj_monomial_mul_fock_eq`, `Complex.MultiBargmannFockSpace.inner_multiFockMonomial_left`, `Complex.orthogonal_span_multiFockMonomial_eq_bot`, `Complex.multiBargmannFockProjection_eq_of_inner_monomial_eq`, `Complex.multiFockMonomialBasis`, `Complex.topologicalClosure_span_multiFockMonomial`, `Complex.MultiBargmannFockSpace.hasSum_holomorphicTaylorCoeff_norm_sq`, `Complex.norm_le_exp_of_holomorphicTaylorCoeff_bound`, `Complex.memLp_gaussianPiMeasure_of_holomorphicTaylorCoeff_bound`, `Complex.MultiBargmannFockSpace.norm_ofEntire_le_exp_of_holomorphicTaylorCoeff_bound`, `Complex.MultiBargmannFockSpace.norm_ofEntire_le_exp_of_holomorphicTaylorCoeff_bound_one`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Unbounded Fock Toeplitz Operators, Gaussian Invariant Spaces, and Harmonic Symbols

`PaperLib.Analysis.FockSpace.Toeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/Toeplitz.lean) · 83 public theorems · 12 definitions · 1,107 lines

This module connects the derivative-norm exponential-type Banach spaces `E_r^{(d)}` (`PaperLib.Analysis.FockSpace.ExponentialType`) and the multivariate and planar Bargmann–Fock Hilbert spaces (`PaperLib.Analysis.FockSpace.ProductFock`, `PaperLib.Analysis.SeipSamplingInterpolation.BargmannFock`), and develops unbounded Toeplitz operators on the planar Bargmann–Fock space $\mathcal{F}^2(\mathbb{C})$:

1. **Exponential-type `L²` embeddings and Parseval bounds**: every `U ∈ E_r^{(d)}` belongs to `L²(ℂ^d, μ_{α,d})` with `‖U‖_{F_α^2(ℂ^d)} ≤ exp (d * r^2 / (2 * α)) * q_r(U)`, specializing at `α = 1` and in dimension `d = 1`.
2. **Planar Bargmann–Fock orthogonal projection**: `bargmannFockProjection α` from `L²(ℂ, μ_α)` onto `BargmannFockSpace α` with adjointness, idempotence, and uniqueness by monomial inner products.
3. **Unbounded Fock Toeplitz operators and Gaussian invariant spaces**: the domain `InFockToeplitzDom φ h` (`fockToeplitzDom φ`), action `fockToeplitz φ h hh = P(φ h)`, the Gaussian growth spaces $\mathcal{D}_c$ (`MemFockGrowth c`), the symbol algebra $\mathrm{Sym}(\mathbb{C}) = \bigcap_{c > 0} \mathcal{D}_c$ (`IsFockSymbol`, `fockSymbolSubmodule`), and the dense invariant subspace $\mathcal{H}(\mathbb{C}) = (\bigcup_{0 < c < 1/2} \mathcal{D}_c) \cap \mathcal{O}(\mathbb{C})$ (`MemFockInvariantSpace`, `fockInvariantSubmodule`), together with finite products `fockToeplitzProd` and their unique continuous zero-extension characterization `FockToeplitzProdEqZeroOnFock`.

**Main declarations**

- `Complex.HasFiniteDerivTypeNorm.memLp_gaussianPiMeasure`, `Complex.HasFiniteDerivTypeNorm1.memLp_gaussianPlanarMeasure`, `Complex.IsExponentialType1.memLp_gaussianPlanarMeasure`, `Complex.MultiBargmannFockSpace.norm_ofEntire_le_exp_mul_derivTypeNorm`, `Complex.MultiBargmannFockSpace.norm_ofEntire_le_exp_mul_derivTypeNorm_one`, `Complex.BargmannFockSpace.norm_ofEntire_le_exp_mul_derivTypeNorm1`
- `Complex.instHasOrthogonalProjectionBargmannFockSubmodule`, `Complex.bargmannFockProjection`, `Complex.inner_bargmannFockProjection_right`, `Complex.bargmannFockProjection_toLp`, `Complex.bargmannFockProjection_of_mem`, `Complex.bargmannFockProjection_eq_of_inner_monomial_eq`
- `Complex.InFockToeplitzDom`, `Complex.fockToeplitzDom`, `Complex.fockToeplitz`, `Complex.fockToeplitz_apply`, `Complex.fockToeplitz_of_entire`, `Complex.MemFockGrowth`, `Complex.IsFockSymbol`, `Complex.fockSymbolSubmodule`, `Complex.exp_mul_norm_le_exp_sq`, `Complex.IsExponentialType1.isFockSymbol`, `Complex.isFockSymbol_harmonic`, `Complex.not_isFockSymbol_exp_sq`, `Complex.MemFockInvariantSpace`, `Complex.fockInvariantSubmodule`, `Complex.topologicalClosure_fockInvariantSubmodule`, `Complex.not_memFockInvariantSpace_exp_half_sq`, `Complex.fockToeplitz_mem_fockInvariantSubmodule`, `Complex.fockToeplitzInvariantLM`, `Complex.fockToeplitzProd`, `Complex.FockToeplitzProdEqZeroOnFock`, `Complex.fockToeplitzProdEqZeroOnFock_iff`

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Berger & Coburn 1987](https://doi.org/10.1090/s0002-9947-1987-0882716-4), *Toeplitz operators on the Segal-Bargmann space*; [Isralowitz & Zhu 2010](https://doi.org/10.1007/s00020-010-1768-9), *Toeplitz Operators on the Fock Space*; [Stroethoff 1992](https://doi.org/10.1307/mmj/1029004449), *Hankel and Toeplitz operators on the Fock space*


### Weighted Composition Operators and Complex Symmetry on the Bargmann–Fock Space

`PaperLib.Analysis.FockSpace.WeightedComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/WeightedComposition.lean) · 38 public theorems · 8 definitions · 1,251 lines

This module develops bounded weighted composition operators $W_{\psi, \varphi} h = \psi \cdot (h \circ \varphi)$ and affine-exponential conjugations on the planar Bargmann–Fock Hilbert space `Complex.BargmannFockSpace α` for arbitrary `α > 0`, culminating in the Hai–Khoi characterization of $C$-symmetric weighted composition operators and their affine-exponential eigenfunctions:

1. **Weighted composition symbols and closed-graph boundedness**: the symbol predicate `Complex.IsFockWeightedCompSymbol`, operator construction `Complex.fockWeightedComp` via `ContinuousLinearMap.ofSeqClosedGraph`, operator predicate `Complex.IsFockWeightedCompOp`, reproducing-kernel adjoints, composition laws, pointwise growth bounds on symbols, and the exact characterization of bounded affine-exponential symbols (`Complex.isFockWeightedCompSymbol_affine_exp_iff`).
2. **Affine-exponential conjugations on `BargmannFockSpace α`**: admissible parameters `Complex.IsFockConjParams`, the antiunitary involution `Complex.fockConj` constructed via Lebesgue area preservation, its `IsConjugation` verification, and its explicit action on reproducing kernels `Complex.fockKernel`.
3. **Hai–Khoi characterization and eigenfunctions**: the exact characterization `Complex.isCSymmetric_fockConj_fockWeightedComp_iff` of when `fockWeightedComp α ψ φ hψφ` is `fockConj α hp`-symmetric, polynomial-exponential eigenvectors `Complex.fockAffineEigenvec` with explicit eigenvalues, and nontrivial concrete positive and negative witnesses.

**Main declarations**

- `Complex.IsFockWeightedCompSymbol`, `Complex.isFockWeightedCompSymbol_def`, `Complex.isFockWeightedCompSymbol_iff`, `Complex.fockWeightedComp`, `Complex.fockWeightedComp_apply`, `Complex.fockWeightedComp_congr`, `Complex.fockWeightedComp_id`, `Complex.fockWeightedComp_const_zero`, `Complex.IsFockWeightedCompOp`, `Complex.isFockWeightedCompOp_def`, `Complex.isFockWeightedCompOp_iff`, `Complex.isFockWeightedCompOp_fockWeightedComp`, `Complex.eq_fockWeightedComp_of_isFockWeightedCompOp`, `Complex.isFockWeightedCompSymbol_of_isFockWeightedCompOp`, `Complex.adjoint_fockWeightedComp_fockKernel`, `Complex.adjoint_fockWeightedComp_fockKernel_apply`, `Complex.isFockWeightedCompSymbol_comp`, `Complex.fockWeightedComp_comp`, `Complex.norm_mul_exp_le_of_isFockWeightedCompSymbol`, `Complex.isFockWeightedCompSymbol_affine_exp`, `Complex.isFockWeightedCompSymbol_affine_exp_iff`.
- `Complex.IsFockConjParams`, `Complex.isFockConjParams_def`, `Complex.isFockConjParams_iff`, `Complex.fockConj`, `Complex.fockConj_apply`, `Complex.isConjugation_fockConj`, `Complex.fockConj_fockKernel`.
- `PaperLib.InnerProductSpace.IsConjugation.isCSymmetric_fock_iff_intertwine_fockKernel`, `Complex.isCSymmetric_fockConj_fockWeightedComp_iff`, `Complex.fockAffineEigenvec`, `Complex.fockAffineEigenvec_apply`, `Complex.fockAffineEigenvec_ne_zero`, `Complex.fockWeightedComp_fockAffineEigenvec`, `Complex.exists_nontrivial_fockConj_and_isCSymmetric_weightedComp`.

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Garcia, Mashreghi & Ross 2018](https://doi.org/10.1007/978-3-319-78247-8), *Finite Blaschke Products and Their Connections*; [Le 2014](https://doi.org/10.1112/blms/bdu046), *Normal and isometric weighted composition operators on the Fock space*; [Hai & Khoi 2015](https://doi.org/10.1016/j.jmaa.2015.08.069), *Complex symmetry of weighted composition operators on the Fock space*


### Holomorphic–Antiholomorphic Polynomials and Gaussian Wick Contractions

`PaperLib.Analysis.FockSpace.WickContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FockSpace/WickContraction.lean) · 85 public theorems · 15 definitions · 1,056 lines

Develops the polynomial carrier `MvPolynomial (Complex.FockKernelVar n) ℂ` on `ℂ^n × ℂ^n`, its evaluation map `Complex.evalFockPoly` with injectivity, coordinate/parity/projection endomorphisms, the exact 1D Bargmann–Fock Gaussian Wick moment identity, and the multi-dimensional algebraic Wick contraction bilinear operator `Complex.fockWickComp`.

**Main declarations**

- `Complex.FockKernelVar`, `Complex.fockKernelVarEquiv`, `Complex.evalFockPoly`, `Complex.evalFockPoly_injective`, `Complex.evalFockPoly_eq_iff`
- `Complex.fockPolyReZ`, `Complex.fockPolyImZ`, `Complex.fockPolyReW`, `Complex.fockPolyImW`, `Complex.fockPolyNeg`, `Complex.fockPolySwap`, `Complex.fockPolyLift`, `Complex.fockPolyKillNormalLeft`, `Complex.fockPolyKillNormalRight`
- `Complex.integrable_pow_mul_conj_pow_exp_wick`, `Complex.integral_pow_mul_conj_pow_exp_wick`
- `Complex.wickPoly1D`, `Complex.evalFockPoly_wickPoly1D`, `Complex.fockWickComp`, `Complex.totalDegree_fockWickComp_le`, `Complex.integrable_and_integral_fockWickComp`, `Complex.fockPolyNeg_fockWickComp`, factor-moving rules, and `fockWickComp_one_*` contractions.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


