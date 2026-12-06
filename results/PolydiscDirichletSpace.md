# Polydisc Dirichlet Space

Area `PaperLib.Analysis.PolydiscDirichletSpace` of DeepMind's PaperLib: 18 modules, 302 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Polydisc Dirichlet-Type Spaces $\mathcal{D}_{\overline{\alpha}}(\mathbb{D}^n)$ |
| `BlaschkeDirichlet` | 14 | Finite Blaschke Products in One-Dimensional Dirichlet-Type Spaces |
| `HardyEquiv` | 8 | Hardy and One-Dimensional Classical Identifications for Polydisc Dirichlet Spaces |
| `Interpolation` | 41 | Hölder Interpolation for Polydisc Dirichlet-Type Spaces |
| `Multipliers` | 3 | Bounded $H^\infty(\mathbb{D}^n)$ Multipliers on Polydisc Dirichlet Spaces |
| `OneDimMembership` | 11 | One-Dimensional Weighted Area Characterizations of Dirichlet Spaces |
| `PartialDerivShift` | 4 | Partial-Derivative Shift Equivalences on Polydisc Dirichlet Spaces |
| `RationalInner/Basic` | 42 | Multivariate Polynomial Reflection and Rational Inner Functions on $\mathbb{D}^n$ |
| `RationalInner/LevelSetHardy` | 3 | Level-Set $H^q$ Characterization for Rational Inner Functions |
| `RationalInner/PartialDerivH1` | 5 | Partial-Derivative $H^1(\mathbb{D}^n)$ Bound and Exact Norm for Rational Inner Functions |
| `RationalInner/PoissonLp` | 1 | One-Dimensional Poisson Kernel $L^q(\mathbb{T})$ Comparability |
| `RationalInner/Sharpness` | 10 | Symmetric Singular Rational Inner Family and Hypothesis Sharpness |
| `RationalInner/SliceBlaschke` | 19 | Coordinate-Slice Finite Blaschke Decomposition and $L^1$ Derivative Identity |
| `RationalInner/SliceDirichlet` | 2 | Slice Parseval and Coordinate-Weight Dirichlet Membership for Rational Inner Functions |
| `ReproducingKernel` | 4 | Explicit Product-Form Reproducing Kernels on Polydisc Dirichlet Spaces |
| `SliceZeroDist` | 21 | Slice Boundary Zero-Distance, Resultant Lower Bounds, and $H^1$ Level-Set Integrability |
| `TorusParseval` | 5 | Multivariate Polytorus Parseval Identity and $H^2(\mathbb{D}^n)$ Taylor Criterion |
| `WeightedBergman` | 31 | Polydisc Weighted Bergman Spaces and Bergman–Dirichlet Identifications |

### Polydisc Dirichlet-Type Spaces $\mathcal{D}_{\overline{\alpha}}(\mathbb{D}^n)$

`PaperLib.Analysis.PolydiscDirichletSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/Basic.lean) · 78 public theorems · 18 definitions · 1,423 lines

Flags: 2 formalization caveats

This module constructs and develops the multivariate Dirichlet-type reproducing kernel Hilbert spaces `Complex.PolydiscDirichletSpace α` ($\mathcal{D}_{\overline{\alpha}}(\mathbb{D}^n)$ for $\overline{\alpha} \in \mathbb{R}^n$) on the open unit polydisc `unitPolydisc n`:

1. **Weights and space structure**: `Complex.polydiscDirichletWeight`, `Complex.PolydiscDirichletSpace`, `Complex.IsotropicPolydiscDirichletSpace`, Taylor series expansion `Complex.PolydiscDirichletSpace.hasSum_taylorCoeff_mul_prod_pow`, and monomials.
2. **Hilbert space and $\ell^2$ isomorphism**: `Complex.PolydiscDirichletSpace.toLpEquiv`, `Complex.PolydiscDirichletSpace.instInnerProductSpace`, `Complex.PolydiscDirichletSpace.instCompleteSpace`, and the canonical orthonormal basis `Complex.PolydiscDirichletSpace.hilbertBasis`.
3. **Reproducing kernel, evaluation, radial dilation, and $\overline{\alpha}$-monotonicity**: `Complex.PolydiscDirichletSpace.reproducingKernel`, `Complex.PolydiscDirichletSpace.evalCLM`, `Complex.PolydiscDirichletSpace.taylorCoeffCLM`, `Complex.PolydiscDirichletSpace.radDil`, and `Complex.PolydiscDirichletSpace.inclusion`.

**Main declarations**

- `Complex.polydiscDirichletWeight`, `Complex.PolydiscDirichletSpace`, `Complex.IsotropicPolydiscDirichletSpace`
- `Complex.PolydiscDirichletSpace.toLpEquiv`, `Complex.PolydiscDirichletSpace.instCompleteSpace`, `Complex.PolydiscDirichletSpace.hilbertBasis`, `Complex.PolydiscDirichletSpace.reproducingKernel`
- `Complex.PolydiscDirichletSpace.evalCLM`, `Complex.PolydiscDirichletSpace.taylorCoeffCLM`, `Complex.PolydiscDirichletSpace.radDil`, `Complex.PolydiscDirichletSpace.inclusion`

**Literature-linked results**

- *theorem, close match* — Proves completeness, l2 isometric equivalence, bounded point evaluation, and weight monotonicity on polydisc Dirichlet spaces. (78 declarations; Kerman & Sawyer 1988; Aleman 1992)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Kerman & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0957062-1), *Carleson measures and multipliers of Dirichlet-type spaces*; [Wu 1999](https://doi.org/10.1006/jfan.1999.3490), *Carleson Measures and Multipliers for Dirichlet Spaces*; [Aleman 1992](https://doi.org/10.1090/s0002-9939-1992-1079693-x), *Hilbert spaces of analytic functions between the Hardy and the Dirichlet space*


### Finite Blaschke Products in One-Dimensional Dirichlet-Type Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.BlaschkeDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/BlaschkeDirichlet.lean) · 14 public theorems · 7 definitions · 1,373 lines

This module computes the exact unweighted $D_1(\mathbb{D})$ Dirichlet norm $\|B\|_{D_1(\mathbb{D})}^2 = 1 + \deg B$ for finite Blaschke products, defines the boundary zero-distance `Complex.blaschkeZeroDist`, establishes the uniform bound $\|B\|_{D_p(\mathbb{D})}^2 \le C(p, N) \varepsilon(B)^{1 - p}$ for $1 \le p < \infty$, and proves that no such uniform bound holds for $0 < p < 1$ whenever $N \ge 1$.

**Main declarations**

- `Complex.tsum_mul_sq_blaschkeProduct_eq_card`
- `Complex.integral_norm_deriv_sq_blaschkeProduct_eq_card`
- `Complex.tsum_dirichlet1_blaschkeProduct_eq`
- `Complex.blaschkeZeroDist`
- `Complex.exists_const_dirichlet_blaschkeProduct_bound`
- `Complex.not_uniform_dirichlet_bound_blaschkeProduct_of_lt_one`

**Literature-linked results**

- *theorem, close match* — Proves exact Dirichlet norm formulas for finite Blaschke products and sharp boundary zero-distance norm bounds. (14 declarations; Girela & Peláez 2006; Stegenga 1980)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Girela & Peláez 2006](https://doi.org/10.1016/j.jfa.2006.04.025), *Carleson measures, multipliers and integration operators for spaces of Dirichlet type*; [Kerman & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0957062-1), *Carleson measures and multipliers of Dirichlet-type spaces*; [Stegenga 1980](https://doi.org/10.1215/ijm/1256047800), *Multipliers of the Dirichlet space*


### Hardy and One-Dimensional Classical Identifications for Polydisc Dirichlet Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.HardyEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/HardyEquiv.lean) · 8 public theorems · 3 definitions · 564 lines

This module establishes the $H^2(\mathbb{D}^n)$ Parseval identity, the canonical isometric identification between `Complex.PolydiscDirichletSpace (0 : Fin n → ℝ)` and `PolydiscHardy 2 n`, and the one-dimensional topological and isometric bridges to `Complex.DiskHardySpace 2` and `Complex.DiskDirichletSpace 2`:

1. **Multivariate $H^2(\mathbb{D}^n)$ Parseval identity**: `PolydiscHardy.hasSum_norm_sq_taylorCoeffCLM`.
2. **Isometric Hardy identification $\mathcal{D}_{\vec{0}}(\mathbb{D}^n) \cong H^2(\mathbb{D}^n)$**: `Complex.PolydiscDirichletSpace.equivPolydiscHardyTwo`, `norm_equivPolydiscHardyTwo`, and `equivDiskHardySpaceTwo`.
3. **One-dimensional unweighted Dirichlet bridge $D^2(\mathbb{D}) \cong D_1(\mathbb{D})$**: `Complex.PolydiscDirichletSpace.equivDiskDirichletSpaceTwo`.

**Main declarations**

- `PolydiscHardy.hasSum_norm_sq_taylorCoeffCLM`
- `Complex.PolydiscDirichletSpace.equivPolydiscHardyTwo`, `Complex.PolydiscDirichletSpace.equivPolydiscHardyTwo_apply_of_mem`, `Complex.PolydiscDirichletSpace.equivPolydiscHardyTwo_symm_apply_of_mem`, `Complex.PolydiscDirichletSpace.norm_equivPolydiscHardyTwo`
- `Complex.PolydiscDirichletSpace.equivDiskHardySpaceTwo`, `Complex.PolydiscDirichletSpace.equivDiskHardySpaceTwo_apply_of_mem`, `Complex.PolydiscDirichletSpace.equivDiskHardySpaceTwo_symm_apply_of_mem`
- `Complex.PolydiscDirichletSpace.equivDiskDirichletSpaceTwo`, `Complex.PolydiscDirichletSpace.equivDiskDirichletSpaceTwo_apply_of_mem`, `Complex.PolydiscDirichletSpace.equivDiskDirichletSpaceTwo_symm_apply_of_mem`

**Literature-linked results**

- *theorem, close match* — Proves multivariate Hardy Parseval identities and isometric identifications across classical Hardy and Dirichlet spaces. (8 declarations; Aleman 1992; Richter 1988)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Aleman 1992](https://doi.org/10.1090/s0002-9939-1992-1079693-x), *Hilbert spaces of analytic functions between the Hardy and the Dirichlet space*; [Richter 1988](https://doi.org/10.2140/pjm.1988.133.151), *Unitary equivalence of invariant subspaces of Bergman and Dirichlet spaces*


### Hölder Interpolation for Polydisc Dirichlet-Type Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/Interpolation.lean) · 41 public theorems · 13 definitions · 1,280 lines

This module develops multi-term Hölder interpolation and parameter-shift inequalities for the polydisc Dirichlet-type spaces `Complex.PolydiscDirichletSpace α` ($\mathcal{D}_{\overline{\alpha}}(\mathbb{D}^n)$):

1. **Weighted Taylor-summability predicate and weight calculus**: `SatisfiesPolydiscDirichletBound`, monotonicity `satisfiesPolydiscDirichletBound_of_le`, negative holomorphic witness `exists_not_satisfiesPolydiscDirichletBound`, and exponential identities for `Complex.polydiscDirichletWeight`.
2. **Multi-term weighted Hölder interpolation**: for convex weights `θ : Fin m → ℝ` (`0 ≤ θ j`, `∑ j, θ j = 1`) and `α = ∑ j, θ j • β j`, `satisfiesPolydiscDirichletBound_sum_smul` and `norm_sq_sum_smul_le_prod_rpow` prove $\|f\|_{\overline{\alpha}}^2 \le \prod_{j} \|f\|_{\overline{\beta}_j}^{2 \theta_j}$, with exact equality on monomials (`norm_sq_monomial_sum_smul_eq_prod_rpow`).
3. **Single-coordinate decomposition and conjugate-exponent bijection**: `sum_inv_smul_single`, `holderChainExponent`, `norm_sq_le_prod_single_of_holderChain`, the general converse `norm_sq_le_prod_single_of_sum_inv_eq_one` with explicit inverse bijection `holderChainInverse` / `holderChainEquiv`, and the isotropic specialization `norm_sq_le_prod_single_isotropic` ($c_i = n$, $p_j = n - j$).
4. **Two-parameter shift interpolation and iterated parameter shifting**: `norm_sq_add_le_of_holder`, the `m`-step iterated shift sequences `iteratedShiftStep`, `iteratedShiftFinal`, `iteratedShiftWeight`, and `iteratedShiftCoeff` (for arbitrary chain length `m` decoupled from the polydisc dimension `n`), `norm_sq_add_le_prod_iteratedShift`, and the uniform complement-coordinate shift bound `norm_sq_add_const_le_prod_complCoordIndicator` via `complCoordIndicator`.

**Main declarations**

- `PaperLib.Analysis.PolydiscDirichletSpace.SatisfiesPolydiscDirichletBound`, `PaperLib.Analysis.PolydiscDirichletSpace.exists_not_satisfiesPolydiscDirichletBound`
- `PaperLib.Analysis.PolydiscDirichletSpace.satisfiesPolydiscDirichletBound_sum_smul`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_sum_smul_le_prod_rpow`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_monomial_sum_smul_eq_prod_rpow`
- `PaperLib.Analysis.PolydiscDirichletSpace.sum_inv_smul_single`, `PaperLib.Analysis.PolydiscDirichletSpace.holderChainExponent`, `PaperLib.Analysis.PolydiscDirichletSpace.holderChainInverse`, `PaperLib.Analysis.PolydiscDirichletSpace.holderChainEquiv`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_le_prod_single_of_holderChain`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_le_prod_single_of_sum_inv_eq_one`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_le_prod_single_isotropic`
- `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_add_le_of_holder`, `PaperLib.Analysis.PolydiscDirichletSpace.iteratedShiftStep`, `PaperLib.Analysis.PolydiscDirichletSpace.iteratedShiftFinal`, `PaperLib.Analysis.PolydiscDirichletSpace.iteratedShiftWeight`, `PaperLib.Analysis.PolydiscDirichletSpace.iteratedShiftCoeff`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_add_le_prod_iteratedShift`, `PaperLib.Analysis.PolydiscDirichletSpace.complCoordIndicator`, `PaperLib.Analysis.PolydiscDirichletSpace.norm_sq_add_const_le_prod_complCoordIndicator`

**Literature-linked results**

- *theorem, close match* — Proves multi-term Holder interpolation and iterated shift-parameter inclusion inequalities on polydisc Dirichlet spaces. (41 declarations; Girela & Peláez 2006; Kerman & Sawyer 1988)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Girela & Peláez 2006](https://doi.org/10.1016/j.jfa.2006.04.025), *Carleson measures, multipliers and integration operators for spaces of Dirichlet type*; [Avetisyan 2004](https://doi.org/10.1016/j.jmaa.2003.11.039), *Continuous inclusions and Bergman type operators in n-harmonic mixed norm spaces on the polydisc*; [Kerman & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0957062-1), *Carleson measures and multipliers of Dirichlet-type spaces*


### Bounded $H^\infty(\mathbb{D}^n)$ Multipliers on Polydisc Dirichlet Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.Multipliers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/Multipliers.lean) · 3 public theorems · 3 definitions · 386 lines

This module proves that every bounded holomorphic function $h \in H^\infty(\mathbb{D}^n)$ (`HInftyAlg (unitPolydisc n)`) acts as a bounded linear multiplication operator on `Complex.PolydiscDirichletSpace α` whenever `∀ i, α i ≤ 0`:

1. **Multiplier norm bound**: `Complex.PolydiscDirichletSpace.exists_multiplier_bound_of_nonpos`.
2. **Multiplier element and operator**: `Complex.PolydiscDirichletSpace.mulHInfinity`, `mulHInfinity_apply_of_mem`, `multiplierCLM`, and `multiplierCLM_apply_of_mem`.

**Main declarations**

- `Complex.PolydiscDirichletSpace.exists_multiplier_bound_of_nonpos`
- `Complex.PolydiscDirichletSpace.mulHInfinity`
- `Complex.PolydiscDirichletSpace.mulHInfinity_apply_of_mem`
- `Complex.PolydiscDirichletSpace.multiplierCLM`
- `Complex.PolydiscDirichletSpace.multiplierCLM_apply_of_mem`

**Literature-linked results**

- *theorem, close match* — Proves boundedness of H-infinity multiplication operators whenever all Dirichlet weight parameters are nonpositive. (3 declarations; Stegenga 1980; Kerman & Sawyer 1988)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Stegenga 1980](https://doi.org/10.1215/ijm/1256047800), *Multipliers of the Dirichlet space*; [Wu 1999](https://doi.org/10.1006/jfan.1999.3490), *Carleson Measures and Multipliers for Dirichlet Spaces*; [Kerman & Sawyer 1988](https://doi.org/10.1090/s0002-9947-1988-0957062-1), *Carleson measures and multipliers of Dirichlet-type spaces*


### One-Dimensional Weighted Area Characterizations of Dirichlet Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.OneDimMembership` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/OneDimMembership.lean) · 11 public theorems · 0 definitions · 735 lines

This module proves the one-dimensional weighted area derivative characterizations of `Complex.PolydiscDirichletSpace (fun _ : Fin 1 ↦ a)` for $a \le 2$:

1. **Weighted Bergman derivative characterization ($a < 2$)**: `Complex.satisfiesPolydiscDirichletBound_fin1_iff_integrable_of_lt_two` and `Complex.exists_const_dirichlet1D_norm_sq_equiv` establish $f \in \mathcal{D}_a(\mathbb{D}) \iff f' \in A^2_{1-a}(\mathbb{D})$ with two-sided norm comparability.
2. **Exact unweighted case ($a = 1$)**: `Complex.integrable_norm_deriv_sq_diskAreaMeasure_iff`, `Complex.integral_norm_deriv_sq_diskAreaMeasure_eq_tsum`, and `Complex.tsum_dirichlet1_eq_sum_sq_add_integral` establish $\|f\|_{\mathcal{D}_1}^2 = \|f\|_{H^2}^2 + \int_{\mathbb{D}} |f'|^2 \, dA$.
3. **Boundary endpoint ($a = 2$)**: `Complex.satisfiesPolydiscDirichletBound_two_fin1_iff` proves $f \in \mathcal{D}_2(\mathbb{D}) \iff f' \in H^2(\mathbb{D})$.

**Main declarations**

- `Complex.satisfiesPolydiscDirichletBound_fin1_iff`
- `Complex.lintegral_weightedDiskAreaMeasure_eq_polar`
- `Complex.lintegral_norm_deriv_sq_weightedDiskAreaMeasure_eq_tsum`
- `Complex.satisfiesPolydiscDirichletBound_fin1_iff_integrable_of_lt_two`
- `Complex.exists_const_dirichlet1D_norm_sq_equiv`
- `Complex.integrable_norm_deriv_sq_diskAreaMeasure_iff`
- `Complex.integral_norm_deriv_sq_diskAreaMeasure_eq_tsum`
- `Complex.tsum_dirichlet1_eq_sum_sq_add_integral`
- `Complex.satisfiesPolydiscDirichletBound_two_fin1_iff`

**Literature-linked results**

- *theorem, close match* — Proves weighted Bergman area-derivative characterizations of one-dimensional Dirichlet-type spaces across weight regimes. (11 declarations; Aleman 1992; Girela & Peláez 2006)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Aleman 1992](https://doi.org/10.1090/s0002-9939-1992-1079693-x), *Hilbert spaces of analytic functions between the Hardy and the Dirichlet space*; [Girela & Peláez 2006](https://doi.org/10.1016/j.jfa.2006.04.025), *Carleson measures, multipliers and integration operators for spaces of Dirichlet type*


### Partial-Derivative Shift Equivalences on Polydisc Dirichlet Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.PartialDerivShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/PartialDerivShift.lean) · 4 public theorems · 1 definitions · 509 lines

This module proves that coordinate partial differentiation $\partial_{z_k}$ maps `Complex.PolydiscDirichletSpace α` boundedly into `Complex.PolydiscDirichletSpace (Function.update α k (α k - 2))` and characterizes membership in `Complex.PolydiscDirichletSpace α` via all coordinate partial derivatives:

1. **Taylor coefficient shift**: `holomorphicTaylorCoeff_partialDeriv`.
2. **Bounded partial derivative operator**: `partialDeriv` and `partialDeriv_apply_of_mem`.
3. **Partial-derivative membership equivalence**: `mem_dirichlet_iff_forall_partialDeriv`.

**Main declarations**

- `Complex.PolydiscDirichletSpace.differentiableOn_partialDeriv_unitPolydisc`
- `Complex.PolydiscDirichletSpace.holomorphicTaylorCoeff_partialDeriv`
- `Complex.PolydiscDirichletSpace.partialDeriv`
- `Complex.PolydiscDirichletSpace.partialDeriv_apply_of_mem`
- `Complex.PolydiscDirichletSpace.mem_dirichlet_iff_forall_partialDeriv`

**Literature-linked results**

- *theorem, close match* — Proves Taylor-coefficient shift identities and partial-derivative membership characterizations for polydisc Dirichlet spaces. (4 declarations; Avetisyan 2004; Bickel & Knese 2013)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Avetisyan 2004](https://doi.org/10.1016/j.jmaa.2003.11.039), *Continuous inclusions and Bergman type operators in n-harmonic mixed norm spaces on the polydisc*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*


### Multivariate Polynomial Reflection and Rational Inner Functions on $\mathbb{D}^n$

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/Basic.lean) · 42 public theorems · 4 definitions · 1,175 lines

This module develops multivariate polynomial reflection `Complex.mvPolyReflect`, maximum-modulus bounds on $\overline{\mathbb{D}^n}$, Rudin's characterization `Complex.isRationalInner_iff_exists_reflect` of multivariate rational inner functions, and $H^p(\mathbb{D}^n)$ inclusion.

**Main declarations**

- `Complex.mvPolyReflectExp`, `Complex.mvPolyReflect`, `Complex.mvPolyReflect_involutive`, `Complex.mvPolyReflect_add_mul`, `Complex.eval_mvPolyReflect_eq`, `Complex.norm_eval_mvPolyReflect_eq`, `Complex.norm_eval_mvPolyReflect_le_of_nonvanishing`.
- `Complex.IsRationalInner`, `Complex.isRationalInner_iff_exists_reflect`, `Complex.IsRationalInner.norm_le_one`, `Complex.IsRationalInner.satisfiesPolydiscHardyBound`, `Complex.IsRationalInner.toPolydiscHardy`, `Complex.IsRationalInner.norm_toPolydiscHardy_le_one`.

**Literature-linked results**

- *theorem, exact match* — Proves Rudin's reflection representation characterization and Hardy-space inclusion for rational inner functions. (42 declarations; Korányi & Vági 1979; Knese 2011)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Korányi & Vági 1979](https://doi.org/10.1090/s0002-9947-1979-0539914-4), *Rational inner functions on bounded symmetric domains*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*


### Level-Set $H^q$ Characterization for Rational Inner Functions

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.LevelSetHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/LevelSetHardy.lean) · 3 public theorems · 0 definitions · 1,239 lines

This module proves the boundary level-set characterization of $\partial_{z_k}\phi \in H^q(\mathbb{D}^n)$ for all $1 \le q < \infty$ (`Complex.satisfiesPolydiscHardyBound_partialDeriv_rationalInner_iff`), using the two-sided $L^q(\mathbb{T})$ Poisson kernel comparability from `PoissonLp` and the $q = 1$ boundary zero-distance integrability from `SliceZeroDist`.

**Main declarations**

- `Complex.blaschkeZeroDist_eq_sliceBlaschkeZeroDist_of_slice_eq`
- `Complex.lintegral_sliceBlaschkeZeroDist_rpow_eq`
- `Complex.satisfiesPolydiscHardyBound_partialDeriv_rationalInner_iff`

**Literature-linked results**

- *theorem, close match* — Proves the boundary level-set characterization for Lq Hardy membership of partial derivatives of rational inner functions. (3 declarations; Bickel & Knese 2013; Knese 2011)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*


### Partial-Derivative $H^1(\mathbb{D}^n)$ Bound and Exact Norm for Rational Inner Functions

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.PartialDerivH1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/PartialDerivH1.lean) · 5 public theorems · 1 definitions · 731 lines

This module proves that for any rational inner function $\phi = u \, \tilde{p}/p$ on $\mathbb{D}^n$ with $p$ zero-free on $\mathbb{D}^n$ and `IsRelPrime p (mvPolyReflect d p)`, every coordinate partial derivative $\partial_{z_k}\phi$ belongs to $H^1(\mathbb{D}^n)$ (`PolydiscHardy 1 n`) with exact Hardy norm $\|\partial_{z_k}\phi\|_{H^1(\mathbb{D}^n)} = d_k$.

**Main declarations**

- `Complex.differentiableOn_partialDeriv_rationalInner`, `Complex.satisfiesPolydiscHardyBound_partialDeriv_rationalInner`, `Complex.partialDerivRationalInnerHardy`, `Complex.partialDerivRationalInnerHardy_apply`, `Complex.norm_partialDerivRationalInnerHardy_eq`, `Complex.iSup_polydiscRadialMean_partialDeriv_rationalInner_eq`.

**Literature-linked results**

- *theorem, close match* — Proves that coordinate partial derivatives of reduced rational inner functions lie in H1 with norm equal to partial degree. (5 declarations; Bickel & Knese 2013; Knese 2011)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*


### One-Dimensional Poisson Kernel $L^q(\mathbb{T})$ Comparability

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.PoissonLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/PoissonLp.lean) · 1 public theorems · 0 definitions · 347 lines

This module proves the two-sided $L^q(\mathbb{T})$ comparability estimate for the unit-disc Poisson kernel (`Complex.exists_const_integral_poissonKernel_rpow_bounds`), showing that for every $1 < q < \infty$, $\int_{\mathbb{T}} P(a, e^{2\pi i\theta})^q\,d\theta$ is bounded above and below by positive multiples of $(1 - |a|)^{1 - q}$ uniformly over $a \in \mathbb{D}$.

**Main declarations**

- `Complex.exists_const_integral_poissonKernel_rpow_bounds`

**Literature-linked results**

- *theorem, close match* — Proves two-sided Lq comparability of the one-dimensional Poisson kernel in terms of boundary distance. (1 declaration; Bickel & Knese 2013; Avetisyan 2004)

**Sources**: [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*; [Avetisyan 2004](https://doi.org/10.1016/j.jmaa.2003.11.039), *Continuous inclusions and Bergman type operators in n-harmonic mixed norm spaces on the polydisc*


### Symmetric Singular Rational Inner Family and Hypothesis Sharpness

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/Sharpness.lean) · 10 public theorems · 1 definitions · 443 lines

This module constructs the canonical Bickel–Pascoe–Sola symmetric denominator $p_n(z) = n - \sum_{j=0}^{n-1} z_j$ (`Complex.bickelPascoeSolaDenom`), proves its irreducibility, nonvanishing on `unitPolydisc n`, and coprimality with its reflection for $n \ge 2$, and establishes sharpness witnesses and counterexamples for multivariate polynomial reflection, `IsRelPrime` in the partial-derivative $H^1(\mathbb{D}^n)$ identity, and `Complex.IsRationalInner`.

**Main declarations**

- `Complex.bickelPascoeSolaDenom`, `Complex.bickelPascoeSolaDenom_ne_zero_unitPolydisc`, `Complex.bickelPascoeSolaDenom_degreeOf`, `Complex.bickelPascoeSolaDenom_isRelPrime`.
- `Complex.bickelPascoeSolaDenom_rationalInner_two`, `Complex.bickelPascoeSolaDenom_rationalInner`, `Complex.bickelPascoeSolaDenom_norm_partialDeriv_eq`, `Complex.norm_partialDeriv_zero_degree_coord`.
- `Complex.not_isRelPrime_one_sub_X_reflect`, `Complex.reflection_and_rationalInner_sharpness`.

**Literature-linked results**

- *theorem, close match* — Proves irreducibility, coprimality with reflection, and counterexample sharpness for singular rational inner functions. (10 declarations; Bickel & Knese 2013; Knese 2011)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*


### Coordinate-Slice Finite Blaschke Decomposition and $L^1$ Derivative Identity

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.SliceBlaschke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/SliceBlaschke.lean) · 19 public theorems · 2 definitions · 949 lines

This module establishes coordinate-slice polynomial splitting `Complex.mvPolySplit`, resultant nonvanishing under `IsRelPrime`, almost-everywhere finite Blaschke factorization along one-dimensional coordinate slices of rational inner functions on $\mathbb{D}^n$, and the exact $L^1(\mathbb{T})$ Blaschke derivative identity.

**Main declarations**

- `Complex.mvPolySplit`, `Complex.polyReflect1D`, `Complex.resultant_mvPolySplit_ne_zero`, `Complex.ae_slice_blaschkeProduct_of_isRelPrime`.
- `Complex.integral_norm_deriv_blaschkeProduct_eq_card`, `Complex.integral_norm_deriv_blaschkeProduct_radial_le`, `Complex.tendsto_integral_norm_deriv_blaschkeProduct`.

**Literature-linked results**

- *theorem, close match* — Proves almost-everywhere finite Blaschke slice decomposition and exact L1 slice derivative degree identities. (19 declarations; Knese 2011; Bickel & Knese 2013)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*


### Slice Parseval and Coordinate-Weight Dirichlet Membership for Rational Inner Functions

`PaperLib.Analysis.PolydiscDirichletSpace.RationalInner.SliceDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/RationalInner/SliceDirichlet.lean) · 2 public theorems · 0 definitions · 709 lines

This module proves the coordinate-slice Parseval identity along one-dimensional Cauchy integrals (`slice_parseval_rationalInner`) and deduces membership in the coordinate-weighted polydisc Dirichlet space $\mathcal{D}_{(q; k)}(\mathbb{D}^n)$ from $\partial_{z_k}\phi \in H^q(\mathbb{D}^n)$ for all $0 < q < \infty$, both for explicit reduced reflections (`Complex.satisfiesPolydiscDirichletBound_coordWeight_of_partialDeriv_hardy`) and representation-independently for any `IsRationalInner` function (`Complex.IsRationalInner.satisfiesPolydiscDirichletBound_coordWeight_of_partialDeriv_hardy`).

**Main declarations**

- `Complex.satisfiesPolydiscDirichletBound_coordWeight_of_partialDeriv_hardy`
- `Complex.IsRationalInner.satisfiesPolydiscDirichletBound_coordWeight_of_partialDeriv_hardy`

**Literature-linked results**

- *theorem, close match* — Proves slice Parseval identities and deduces coordinate-weighted polydisc Dirichlet membership from Hq partial-derivative bounds. (2 declarations; Bickel & Knese 2013; Girela & Peláez 2006)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*; [Girela & Peláez 2006](https://doi.org/10.1016/j.jfa.2006.04.025), *Carleson measures, multipliers and integration operators for spaces of Dirichlet type*


### Explicit Product-Form Reproducing Kernels on Polydisc Dirichlet Spaces

`PaperLib.Analysis.PolydiscDirichletSpace.ReproducingKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/ReproducingKernel.lean) · 4 public theorems · 0 definitions · 180 lines

This module proves the factorized product formula for the reproducing kernel `Complex.PolydiscDirichletSpace.reproducingKernel α w z` on `unitPolydisc n`, together with its classical specializations at $\alpha = 0$ (Szegő kernel), $\alpha = -1$ (Bergman kernel), and $\alpha = 1$ (logarithmic unweighted Dirichlet kernel).

**Main declarations**

- `Complex.PolydiscDirichletSpace.reproducingKernel_eq_prod_tsum`
- `Complex.PolydiscDirichletSpace.reproducingKernel_zero_eq_szego`
- `Complex.PolydiscDirichletSpace.reproducingKernel_neg_one_eq_bergman`
- `Complex.PolydiscDirichletSpace.reproducingKernel_one_eq_log`

**Literature-linked results**

- *theorem, close match* — Proves explicit product-form reproducing kernel formulas and classical Szego, Bergman, and unweighted Dirichlet specializations. (4 declarations; Shimorin 2001; Misra, Shyam Roy & Zhang 2013)

**Sources**: [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Shimorin 2001](https://doi.org/10.1023/a:1012453003423), *Reproducing Kernels and Extremal Functions in Dirichlet-Type Spaces*; [Misra, Shyam Roy & Zhang 2013](https://doi.org/10.1090/s0002-9939-2013-11514-5), *Reproducing kernel for a class of weighted Bergman spaces on the symmetrized polydisc*


### Slice Boundary Zero-Distance, Resultant Lower Bounds, and $H^1$ Level-Set Integrability

`PaperLib.Analysis.PolydiscDirichletSpace.SliceZeroDist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/SliceZeroDist.lean) · 21 public theorems · 5 definitions · 1,351 lines

This module defines the coordinate-slice zero-distance `Complex.sliceBlaschkeZeroDist` ($\varepsilon_k(\phi; \zeta')$) and sublevel sets `Complex.sliceSublevelSet` ($\Omega_{k, x}(\phi)$) for rational inner functions $\phi = u\,\tilde{p}/p$ on $\mathbb{D}^n$, proves Borel measurability via Hurwitz's theorem on the nonvanishing resultant locus, bounds the slice resultant in terms of $\varepsilon_k(\phi; \zeta')$, proves $\log|F| \in L^1(\mathbb{T}^\nu)$ for every nonzero multivariate polynomial via Jensen's formula and Tonelli's theorem, and deduces the $p = 1$ level-set integrability $\int_1^\infty x^{-1} m_\nu(\Omega_{k, x}(\phi))\,dx < \infty$.

**Main declarations**

- `Complex.sliceGoodSet`, `Complex.sliceBlaschkeZeros`, `Complex.sliceBlaschkeZeroDist`, `Complex.sliceSublevelSet`
- `Complex.isOpen_sliceGoodSet`, `Complex.ae_mem_sliceGoodSet`, `Complex.measurable_sliceBlaschkeZeroDist`, `Complex.measurableSet_sliceSublevelSet`
- `Complex.abs_eval_resultant_le_sliceBlaschkeZeroDist`
- `Complex.integrable_log_norm_mvPoly_torus`
- `Complex.integrableOn_inv_mul_measure_sliceSublevelSet`
- `Complex.levelset_hardy_char_one`

**Literature-linked results**

- *theorem, close match* — Proves Borel measurability via Hurwitz's theorem, resultant lower bounds, and L1 sublevel measure estimates. (21 declarations; Knese 2011; Bickel & Knese 2013)

**Sources**: [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Knese 2011](https://doi.org/10.5565/publmat_55211_04), *Rational inner functions in the Schur-Agler class of the polydisk*; [Bickel & Knese 2013](https://doi.org/10.1016/j.jfa.2013.08.002), *Inner functions on the bidisk and associated Hilbert spaces*


### Multivariate Polytorus Parseval Identity and $H^2(\mathbb{D}^n)$ Taylor Criterion

`PaperLib.Analysis.PolydiscDirichletSpace.TorusParseval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/TorusParseval.lean) · 5 public theorems · 0 definitions · 434 lines

This module proves orthogonality of trigonometric monomials on `PolydiscHardyCore.unitCircleMeasure` and `polydiscTorusMeasure n`, the general Parseval identity on `polydiscTorusMeasure n`, the poly-radial $L^2$ Parseval expansion `Complex.polydiscRadialMean_two_eq_tsum`, and the raw holomorphic Taylor-summability characterization `Complex.satisfiesPolydiscHardyBound_two_iff`.

**Main declarations**

- `Complex.integral_circleChar_pow_mul_star_pow`
- `Complex.integral_polydiscTorusMeasure_prod_circleChar_mul_star`
- `Complex.integral_polydiscTorusMeasure_norm_sq_eq_tsum`
- `Complex.polydiscRadialMean_two_eq_tsum`
- `Complex.satisfiesPolydiscHardyBound_two_iff`

**Literature-linked results**

- *theorem, close match* — Proves polytorus Parseval identities, radial L2 expansions, and Taylor-summability criteria for H2 on the polydisc. (5 declarations; Avetisyan 2004; Korányi & Vági 1979)

**Sources**: [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [El-Fallah, Kellay, Mashreghi & Ransford 2014](https://doi.org/10.1017/cbo9781107239425), *A Primer on the Dirichlet Space*; [Avetisyan 2004](https://doi.org/10.1016/j.jmaa.2003.11.039), *Continuous inclusions and Bergman type operators in n-harmonic mixed norm spaces on the polydisc*; [Korányi & Vági 1979](https://doi.org/10.1090/s0002-9947-1979-0539914-4), *Rational inner functions on bounded symmetric domains*


### Polydisc Weighted Bergman Spaces and Bergman–Dirichlet Identifications

`PaperLib.Analysis.PolydiscDirichletSpace.WeightedBergman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PolydiscDirichletSpace/WeightedBergman.lean) · 31 public theorems · 9 definitions · 1,482 lines

Flags: 1 formalization caveat

This module develops normalized weighted polydisc probability measures, a general product-measure Parseval engine on polydisc dilations, the Hilbert space `Complex.PolydiscWeightedBergmanSpace β` for `∀ i, -1 < β i`, and its continuous linear equivalence with `Complex.PolydiscDirichletSpace α` for `∀ i, α i < 0`:

1. **Weighted area probability measures**: `Complex.weightedDiskProbMeasure`, `Complex.polydiscWeightedAreaMeasure`, monomial orthogonality, and product Fubini.
2. **Product Parseval engine**: `Complex.hasSum_norm_sq_dilate_pi` for arbitrary probability product measures supported on `closedBall 0 1` with orthogonal monomials.
3. **Polydisc weighted Bergman spaces**: `Complex.PolydiscWeightedBergmanSpace`, Hilbert space structure, Parseval identity `hasSum_norm_sq`, `memLp_of_summable_bergman`, Wendel/Gamma comparability `exists_bounds_bergmanMonomialWeight`, `equivWeightedBergman`, and 1D bridge `equivDiskWeightedBergmanTwo`.

**Main declarations**

- `Complex.weightedDiskProbMeasure`, `Complex.polydiscWeightedAreaMeasure`, `Complex.hasSum_norm_sq_dilate_pi`, `Complex.PolydiscWeightedBergmanSpace`, `Complex.PolydiscWeightedBergmanSpace.hasSum_norm_sq`, `Complex.PolydiscWeightedBergmanSpace.memLp_of_summable_bergman`, `Complex.PolydiscDirichletSpace.exists_bounds_bergmanMonomialWeight`, `Complex.PolydiscDirichletSpace.equivWeightedBergman`, `Complex.PolydiscDirichletSpace.equivDiskWeightedBergmanTwo`.

**Literature-linked results**

- *theorem, close match* — Proves product Parseval identities on dilations and continuous linear equivalences between negative-weight Dirichlet and Bergman spaces. (31 declarations; Misra, Shyam Roy & Zhang 2013; Aleman 1992)

**Sources**: [Zhu 2012](https://doi.org/10.1007/978-1-4419-8801-0), *Analysis on Fock Spaces*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Misra, Shyam Roy & Zhang 2013](https://doi.org/10.1090/s0002-9939-2013-11514-5), *Reproducing kernel for a class of weighted Bergman spaces on the symmetrized polydisc*; [Avetisyan 2004](https://doi.org/10.1016/j.jmaa.2003.11.039), *Continuous inclusions and Bergman type operators in n-harmonic mixed norm spaces on the polydisc*; [Aleman 1992](https://doi.org/10.1090/s0002-9939-1992-1079693-x), *Hilbert spaces of analytic functions between the Hardy and the Dirichlet space*


