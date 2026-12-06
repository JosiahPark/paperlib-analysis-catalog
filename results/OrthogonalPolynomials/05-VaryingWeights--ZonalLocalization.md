# Orthogonal Polynomials — VaryingWeights – ZonalLocalization

Area `PaperLib.Analysis.OrthogonalPolynomials` of DeepMind's PaperLib: 343 modules, 12,163 public theorems, 1,660 definitions. This file is part 5 of 5 (24 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `VaryingWeights/DiscreteCoulomb` | 41 | Quantized Node Lattices, Constrained Coulomb Equilibrium, and Discrete Coulomb Kernels |
| `VaryingWeights/Equilibrium` | 44 | Varying Exponential Weights, External-Field Equilibrium, and the Gaussian Benchmark |
| `VaryingWeights/Universality` | 26 | Varying-Weight Orthogonal Polynomial Universality: Bulk, Soft Edge, and Discrete Coulomb |
| `Verblunsky` | 38 | Bernstein–Szegő Approximation Measures and Verblunsky's Theorem |
| `WFunction` | 40 | General Interval, Jacobi, and Shifted Jacobi W-Functions |
| `WeightModification` | 66 | Polynomial Weight Modification, Orthonormal Gram–Schmidt Systems, and Raising Matrices |
| `Wilson/Basic` | 52 | Wilson Polynomials: Hypergeometric Form, Orthogonality, and Three-Term Recurrence |
| `Wilson/Completeness` | 16 | Wilson Polynomials: `L²` Completeness and Hilbert Bases |
| `Wilson/Integral` | 25 | Wilson Weight, Exponential Moments, and the Wilson Beta Integral |
| `Zernike` | 63 | Zernike Polynomials on the Unit Disk |
| `Zernike/Defs` | 37 | Generalized Zernike (Disk) Polynomials and Radial Zernike Polynomials |
| `Zernike/DiskBasis` | 31 | Complex Zernike Unit-Disk Basis and $L^2$ Completeness |
| `Zernike/Orthogonality` | 47 | Weighted Disk Orthogonality, Degree Filtration, and Hilbert Basis of Zernike Polynomials |
| `Zernike/Radial` | 36 | Zernike Radial Polynomials |
| `Zernike/Rodrigues` | 25 | Wirtinger Rodrigues Formulas, Weighted Lowering, and Hermite Scaling Limit for Zernike Polynomials |
| `ZernikeFourier` | 20 | Zernike--Hankel Fourier Transform and Uniform Sup-Norm Bounds |
| `ZernikeHankel` | 6 | Hankel and Circular-Aperture Fourier Transforms of Radial Zernike Polynomials |
| `ZernikeHilbertBasis` | 26 | Zernike `L²` Hilbert Basis and Completeness on the Unit Disk |
| `ZernikeRecurrence` | 15 | Explicit Expansions, Rodrigues Formula, and Classical Recurrences for Zernike Radial Polynomials |
| `ZonalGegenbauer` | 41 | Zonal Ultraspherical Polynomials, Normalization Constants, and Jacobi Cesàro Kernels |
| `ZonalLocalization/Basic` | 16 | Canonical Spherical Zonal Polynomials, $\ell^1$ Forward Differences, and Circle Localization |
| `ZonalLocalization/EvenOrder` | 1 | Even-Order $W^{2r,1}$ Spherical Zonal Kernel Localization (`2 ≤ d`) |
| `ZonalLocalization/GeneralOrder` | 1 | General-Order $W^{K,1}$ Spherical Zonal Kernel Localization |
| `ZonalLocalization/ParityKernel` | 13 | Parity-Projected Spherical Zonal Kernels and Concrete `d = 1, 2` Witnesses |

### Quantized Node Lattices, Constrained Coulomb Equilibrium, and Discrete Coulomb Kernels

`PaperLib.Analysis.OrthogonalPolynomials.VaryingWeights.DiscreteCoulomb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/VaryingWeights/DiscreteCoulomb.lean) · 41 public theorems · 11 definitions · 1,402 lines

Flags: 1 formalization caveat

This module develops under standard Lean axioms the discrete counterpart of varying orthogonal polynomial ensembles:

1. **Analytic quantized node densities and midpoint lattices**: quantized node densities on $[0, 1]$ (`MeasureTheory.IsQuantizedNodeDensity`) admitting holomorphic extensions to open neighborhoods of $[0, 1] \subset \mathbb{C}$, the midpoint quantization condition $\int_0^{x_j^{(N)}} \rho(t)\,\mathrm{d}t = \frac{2j + 1}{2N}$ (`MeasureTheory.IsMidpointQuantizedNode`), existence, uniqueness, strict $(0, 1)$ interiority, strict monotonicity, exact cardinality $|\Lambda_N(\rho)| = N$ of the quantized node set (`MeasureTheory.quantizedNodeFinset`), and the explicit uniform density benchmark $\rho \equiv 1$ with $x_j^{(N)} = \frac{2j + 1}{2N}$.
2. **Constrained discrete Coulomb equilibrium**: $(\beta, \rho)$-constrained admissible probability measures (`MeasureTheory.IsConstrainedCoulombAdmissible`) satisfying $\mu \le \beta^{-1} \rho(x)\mathbf{1}_{[0, 1]}(x)\,\mathrm{d}x$, the constrained Coulomb energy functional (`MeasureTheory.constrainedCoulombEnergy`), existence and uniqueness of the global minimizer for $\beta \in (0, 1)$ and continuous $V$ on $[0, 1]$ together with an explicit measurable equilibrium density $0 \le \kappa_V(x) \le \rho(x)/\beta$, emptiness of the admissible class for $\beta > 1$, and the exact uniform equilibrium witness at $\beta = 1/2$, $\rho \equiv 1$, and constant external field $V \equiv c$.
3. **Discrete orthogonal polynomials and discrete Coulomb correlation kernels**: discrete Gram--Schmidt monic orthogonal polynomials (`Polynomial.discreteGramSchmidtMonicPoly`), squared norms (`Polynomial.discreteGramSchmidtNormSq`), and $n$-particle discrete Coulomb kernels (`Polynomial.discreteCoulombKernel`) on finite node sets $\Lambda \subset \mathbb{R}$, with support vanishing, symmetry, diagonal nonnegativity, Cauchy--Schwarz, discrete orthogonality for $n \le |\Lambda|$ under positive weights, polynomial reproduction, $\ell^2(\Lambda)$ projection idempotence, trace $\sum_{x \in \Lambda} \mathsf{k}(x, x) = n$, and the Pauli exclusion / diagonal contraction bound $0 \le \mathsf{k}(x, x) \le 1$.

**Main declarations**

- `MeasureTheory.IsQuantizedNodeDensity`, `MeasureTheory.IsMidpointQuantizedNode`, `MeasureTheory.existsUnique_midpointQuantizedNode`, `MeasureTheory.quantizedNode`, `MeasureTheory.quantizedNode_mem_Ioo`, `MeasureTheory.strictMono_quantizedNode`, `MeasureTheory.quantizedNodeFinset`, `MeasureTheory.card_quantizedNodeFinset`, `MeasureTheory.isQuantizedNodeDensity_const_one`, `MeasureTheory.quantizedNode_const_one`.
- `MeasureTheory.quantizedNodeMeasure`, `MeasureTheory.IsConstrainedCoulombAdmissible`, `MeasureTheory.constrainedCoulombEnergy`, `MeasureTheory.exists_unique_constrainedCoulombEquilibrium`, `MeasureTheory.not_exists_isConstrainedCoulombAdmissible_of_one_lt`, `MeasureTheory.constrainedCoulombEquilibrium_const_half_one`.
- `Polynomial.discreteGramSchmidtMonicPoly`, `Polynomial.discreteGramSchmidtNormSq`, `Polynomial.discreteCoulombKernel`, `Polynomial.discreteCoulombKernel_symm`, `Polynomial.discreteCoulombKernel_diag_nonneg`, `Polynomial.abs_discreteCoulombKernel_le`, `Polynomial.sum_discreteGramSchmidtMonicPoly_mul`, `Polynomial.sum_discreteCoulombKernel_mul_sqrt_eval`, `Polynomial.sum_discreteCoulombKernel_mul_self`, `Polynomial.sum_discreteCoulombKernel_diag`, `Polynomial.discreteCoulombKernel_diag_le_one`.

**Literature-linked results**

- *theorem, close match* — Proves existence, uniqueness, monotonicity of quantized midpoint nodes, and existence/uniqueness of constrained discrete Coulomb equilibrium measures. (22 declarations; Miller, Baik, Kriecherbauer & McLaughlin 2007; Saff & Totik 1997)
- *theorem, close match* — Proves discrete orthogonality, reproducing projection idempotence, trace identities, and diagonal Pauli contraction bounds for discrete Coulomb kernels. (19 declarations; Miller, Baik, Kriecherbauer & McLaughlin 2007; Kuijlaars & Van Assche 1999)

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Stahl & Totik 1992](https://doi.org/10.1017/cbo9780511759420), *General Orthogonal Polynomials*; [Miller, Baik, Kriecherbauer & McLaughlin 2007](https://doi.org/10.1515/9781400837137), *Discrete Orthogonal Polynomials. (AM-164): Asymptotics and Applications (AM-164)*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Kuijlaars & Van Assche 1999](https://doi.org/10.1006/jath.1999.3316), *The Asymptotic Zero Distribution of Orthogonal Polynomials with Varying Recurrence Coefficients*


### Varying Exponential Weights, External-Field Equilibrium, and the Gaussian Benchmark

`PaperLib.Analysis.OrthogonalPolynomials.VaryingWeights.Equilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/VaryingWeights/Equilibrium.lean) · 44 public theorems · 7 definitions · 1,474 lines

This module develops under standard Lean axioms the continuous varying-weight foundation for orthogonal polynomial ensembles $w_n(x) = \mathrm{e}^{-n V(x)}$ on $\mathbb{R}$:

1. **Continuous varying exponential weights and Christoffel--Darboux kernels**: admissible confining potentials (`Polynomial.IsAdmissibleConfiningPotential`), varying exponential weights (`Polynomial.varyingExpWeight`), varying exponential measures (`MeasureTheory.varyingExpMeasure`) with moment finiteness and strict polynomial inner-product positivity, Gram--Schmidt monic and orthonormal polynomial existence, the weighted varying Christoffel--Darboux kernel (`Polynomial.varyingExpKernel`), symmetry, Cauchy--Schwarz, weighted polynomial reproduction, $L^2(\mathbb{R})$ projection idempotence, and the trace identity $\int \mathsf{k}_n(x, x) = n$, together with a flat potential sharpness counterexample ($V = 0$).
2. **External-field equilibrium and the Gaussian--Hermite benchmark**: the regular Saff--Totik Euler--Lagrange equilibrium characterization (`MeasureTheory.IsExternalFieldEquilibrium`), variational minimality and bounded-density uniqueness, and the complete unconditional Gaussian witness $V(x) = x^2 / 2$: $C^\infty$ / real-analytic / strictly convex / admissible regularity, external-field equilibrium of `TauCeti.Probability.semicircleReal 0 1`, exact kernel reduction to `ProbabilityTheory.hermiteKernel`, locally uniform bulk Dyson sine-kernel convergence, and soft-edge Airy-kernel convergence at $x^+ = 2$ with exact edge behavior $\kappa_V(x) \sim \pi^{-1}\sqrt{2 - x}$ ($C = \pi^{-1}$) and exact rescaling constant $c = (\pi C)^{2/3} = 1$.

**Main declarations**

- `Polynomial.IsAdmissibleConfiningPotential`, `Polynomial.varyingExpWeight`, `MeasureTheory.varyingExpMeasure`, `MeasureTheory.hasFiniteMoments_varyingExpMeasure`, `Polynomial.isMonicOrthogonalOn_varyingExpWeight`, `Polynomial.varyingExpOrthonormalPoly`, `MeasureTheory.isOrthonormalPolySystem_varyingExpOrthonormalPoly`, `Polynomial.not_isAdmissibleConfiningPotential_zero`, `MeasureTheory.not_hasFiniteMoments_varyingExpMeasure_zero`.
- `Polynomial.varyingExpKernel`, `Polynomial.varyingExpKernel_symm`, `Polynomial.varyingExpKernel_diag_nonneg`, `Polynomial.abs_varyingExpKernel_le`, `Polynomial.integral_varyingExpKernel_mul_sqrt_eval`, `Polynomial.integral_varyingExpKernel_mul_self`, `Polynomial.integral_varyingExpKernel_diag`.
- `MeasureTheory.IsExternalFieldEquilibrium`, `MeasureTheory.externalFieldEnergy_lt_of_isExternalFieldEquilibrium`, `MeasureTheory.eq_of_isExternalFieldEquilibrium`, `Polynomial.isAdmissibleConfiningPotential_half_sq`, `MeasureTheory.isExternalFieldEquilibrium_half_sq_semicircle`, `Polynomial.varyingExpKernel_half_sq_eq_hermiteKernel`, `Polynomial.tendstoUniformlyOn_varyingExpKernel_half_sq_sineKernel`, `Polynomial.tendsto_stdSemicircleDensity_div_sqrt_two_sub`, `Polynomial.tendsto_varyingExpKernel_half_sq_airyKernel`, `Polynomial.tendsto_varyingExpKernel_half_sq_half_pi_scale_ne_airyKernel`.

**Literature-linked results**

- *theorem, close match* — Proves variational minimality and uniqueness of external-field equilibrium measures and establishes the quadratic Hermite/semicircle sine and Airy benchmarks. (8 declarations; Saff & Totik 1997; Deift, Kriecherbauer, McLaughlin et al. 1999; Levin & Lubinsky 2008)
- *theorem, close match* — Establishes moment finiteness, Gram-Schmidt realization, L2 projection idempotence, trace identities, and flat-potential counterexamples for varying exponential weights. (36 declarations; Saff & Totik 1997; Levin & Lubinsky 2001; Deift, Kriecherbauer & McLaughlin 1998)

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Stahl & Totik 1992](https://doi.org/10.1017/cbo9780511759420), *General Orthogonal Polynomials*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Levin & Lubinsky 2001](https://doi.org/10.1007/978-1-4613-0201-8), *Orthogonal Polynomials for Exponential Weights*; [Deift, Kriecherbauer & McLaughlin 1998](https://doi.org/10.1006/jath.1997.3229), *New Results on the Equilibrium Measure for Logarithmic Potentials in the Presence of an External Field*; [Deift, Kriecherbauer, McLaughlin et al. 1999](https://doi.org/10.1002/(sici)1097-0312(199911)52:11<1335::aid-cpa1>3.0.co;2-1), *Uniform asymptotics for polynomials orthogonal with respect to varying exponential weights and applications to universality questions in random matrix theory*; [Levin & Lubinsky 2008](https://doi.org/10.1016/j.aim.2008.06.010), *Universality limits in the bulk for varying measures*


### Varying-Weight Orthogonal Polynomial Universality: Bulk, Soft Edge, and Discrete Coulomb

`PaperLib.Analysis.OrthogonalPolynomials.VaryingWeights.Universality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/VaryingWeights/Universality.lean) · 26 public theorems · 4 definitions · 1,495 lines

Flags: **3 megatheorems** (stated, not proved) · 9 results depend on megatheorems · 1 formalization caveat

This module establishes canonical universality interfaces and supporting potential-theoretic and kernel calculus for continuous varying exponential orthogonal polynomial ensembles $w_n(x) = \mathrm{e}^{-n V(x)}$ on $\mathbb{R}$ and discrete varying orthogonal polynomial / Coulomb-gas ensembles on quantized node lattices $\Lambda_N(\rho) \subset (0, 1)$:

1. **Regular constrained Coulomb equilibria, external-field density uniqueness, and the discrete sine kernel** (proved under standard Lean axioms): the Baik--Kriecherbauer--McLaughlin--Miller finite-band regularity predicate (`PaperLib.MeasureTheory.IsRegularConstrainedCoulombEquilibrium`), compact support and global uniqueness of continuous external-field equilibrium densities (`PaperLib.MeasureTheory.hasCompactSupport_of_isExternalFieldEquilibrium_withDensity`, `PaperLib.MeasureTheory.eq_of_isExternalFieldEquilibrium_withDensity`), the discrete varying Coulomb weight (`PaperLib.Polynomial.discreteCoulombVaryingWeight`), and the $\beta$-rescaled discrete sine kernel (`PaperLib.Polynomial.discreteSineKernel`) with diagonal, off-diagonal, symmetry, joint continuity, and uniform bound properties.
2. **Canonical published universality megatheorems**:
- `PaperLib.Polynomial.levinLubinsky_bulk_universality`: continuous equilibrium density existence, compact-bulk diagonal density convergence, global $O(n)$ diagonal Christoffel--Darboux bound, and locally uniform bulk Dyson sine-kernel universality for $C^2$ admissible confining potentials (Levin--Lubinsky 2008; Totik 2000; Saff--Totik 1997; Deift--Kriecherbauer--McLaughlin 1998).
- `PaperLib.Polynomial.deiftZhou_softEdge_universality`: single-interval support $(x^-, x^+)$, right square-root edge asymptotics $\kappa_V(x) / \sqrt{x^+ - x} \to C_{\mathrm{edge}} > 0$, locally uniform soft-edge Airy-kernel universality at scale $((\pi C_{\mathrm{edge}})^{2/3} n^{2/3})^{-1}$, and uniform bulk-sqrt / right-exponential diagonal Airy barrier for real-analytic strictly convex admissible potentials (Deift--Kriecherbauer--McLaughlin--Venakides--Zhou 1999).
- `PaperLib.VaryingWeights.baikKriecherbauerMcLaughlinMiller_discreteCoulomb_uniform_bulk`: uniform $O(n^{-1})$ microscopic discrete sine-kernel universality over closed unsaturated band subintervals $[a, b] \subset (0, 1)$ on quantized midpoint node lattices in the proportional regime $n_k = \beta N_k$ (Baik--Kriecherbauer--McLaughlin--Miller 2007), yielding uniform band diagonal convergence and single-point bulk universality as `@[megatheorem_corollary]` theorems.
3. **Ergonomic interfaces, pointwise corollaries, and unconditional witnesses**: `@[megatheorem_corollary]` equilibrium-density selector and pointwise bulk/edge limits, paired with an unconditional Gaussian $V(x) = x^2 / 2$ bulk-and-edge universality witness and an explicit aliasing / contraction-failure sharpness counterexample on $s\mathbb{Z}$ at $\beta = 4/5$, $s = 6/5$ proved strictly under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `levinLubinsky_bulk_universality` — Levin--Lubinsky / Totik bulk universality and diagonal Christoffel--Darboux asymptotics [Levin & Lubinsky 2008; Totik 2000; Saff & Totik 1997; Deift, Kriecherbauer & McLaughlin 1998]
- `deiftZhou_softEdge_universality` — Deift--Zhou nonlinear steepest-descent soft-edge Airy universality [Deift, Kriecherbauer, McLaughlin et al. 1999; Deift, Kriecherbauer, McLaughlin et al. 1999; Deift, Kriecherbauer & McLaughlin 1998]
- `baikKriecherbauerMcLaughlinMiller_discreteCoulomb_uniform_bulk` — Baik--Kriecherbauer--McLaughlin--Miller uniform discrete Coulomb bulk universality [Miller, Baik, Kriecherbauer & McLaughlin 2007]

**Main declarations**

- `PaperLib.MeasureTheory.IsRegularConstrainedCoulombEquilibrium`, `PaperLib.MeasureTheory.isRegularConstrainedCoulombEquilibrium_strict_variational`, `PaperLib.MeasureTheory.not_isRegularConstrainedCoulombEquilibrium_of_critical_void_or_saturated`, `PaperLib.MeasureTheory.hasCompactSupport_of_isExternalFieldEquilibrium_withDensity`, `PaperLib.MeasureTheory.eq_of_isExternalFieldEquilibrium_withDensity`.
- `PaperLib.Polynomial.discreteCoulombVaryingWeight`, `PaperLib.Polynomial.discreteSineKernel`, `PaperLib.Polynomial.discreteSineKernel_self`, `PaperLib.Polynomial.discreteSineKernel_of_ne`, `PaperLib.Polynomial.discreteSineKernel_symm`, `PaperLib.Polynomial.continuous_uncurry_discreteSineKernel`, `PaperLib.Polynomial.abs_discreteSineKernel_le`.
- `PaperLib.Polynomial.levinLubinsky_bulk_universality`, `PaperLib.Polynomial.deiftZhou_softEdge_universality`, `PaperLib.VaryingWeights.baikKriecherbauerMcLaughlinMiller_discreteCoulomb_uniform_bulk`.
- `PaperLib.Polynomial.baikKriecherbauerMcLaughlinMiller_discreteCoulomb_diag`, `PaperLib.Polynomial.baikKriecherbauerMcLaughlinMiller_discreteCoulomb_universality`, `PaperLib.Polynomial.varyingExpEquilibriumDensity`, `PaperLib.Polynomial.varyingExpEquilibriumDensity_spec`, `PaperLib.Polynomial.varyingExpEquilibriumDensity_half_sq`, `PaperLib.Polynomial.tendsto_varyingExpKernel_bulk_sineKernel`, `PaperLib.Polynomial.exists_rescaled_varyingExpKernel_diag_le`, `PaperLib.Polynomial.tendsto_varyingExpKernel_softEdge_airyKernel`, `PaperLib.Polynomial.tendsto_discreteCoulombKernel_diag_at_nodeSeq`.
- `PaperLib.Polynomial.gaussian_half_sq_bulk_and_softEdge_universality`, `PaperLib.Polynomial.discreteSineKernel_unmultiplied_aliasing_counterexample`.

**Literature-linked results**

- *theorem, exact match* — States continuous equilibrium density existence, diagonal Christoffel-Darboux asymptotics, global diagonal bounds, and locally uniform bulk sine-kernel universality. (1 declaration; Levin & Lubinsky 2008; Totik 2000; Saff & Totik 1997; Deift, Kriecherbauer & McLaughlin 1998)
- *theorem, exact match* — States single-interval support, square-root edge density decay, locally uniform soft-edge Airy kernel universality, and exponential edge tail bounds. (1 declaration; Deift, Kriecherbauer, McLaughlin et al. 1999; Deift, Kriecherbauer, McLaughlin et al. 1999; Deift, Kriecherbauer & McLaughlin 1998)
- *theorem, exact match* — States uniform O(1/n) bulk discrete sine-kernel universality over closed unsaturated band subintervals on quantized midpoint node lattices (BKMM 2007, Section 2.1 and Chapter 7, Theorem 7.1, Lemmas 7.12-7.13, pp. 185-188). (1 declaration; Miller, Baik, Kriecherbauer & McLaughlin 2007)
- *theorem, close match* — Megatheorem corollary proving uniform diagonal convergence of the proportional-scaling discrete Coulomb correlation kernel on unsaturated equilibrium bands from uniform bulk discrete sine-kernel universality (BKMM 2007, Lemma 7.12, p. 185). (1 declaration; Miller, Baik, Kriecherbauer & McLaughlin 2007)
- *theorem, close match* — Megatheorem corollary proving single-point bulk discrete sine-kernel universality on quantized midpoint node lattices from uniform bulk discrete sine-kernel universality (BKMM 2007, Lemma 7.13, p. 187). (1 declaration; Miller, Baik, Kriecherbauer & McLaughlin 2007)
- *theorem, close match* — Megatheorem corollary packaging regularity, external-field equilibrium, and diagonal/bulk asymptotics for varyingExpEquilibriumDensity. (1 declaration; Levin & Lubinsky 2008; Totik 2000; Saff & Totik 1997)
- *theorem, close match* — Megatheorem corollary identifying the canonical equilibrium density for V(x) = x^2 / 2 with the semicircle density. (1 declaration; Levin & Lubinsky 2008; Saff & Totik 1997)
- *theorem, close match* — Megatheorem corollary extracting locally uniform bulk sine-kernel convergence from Levin-Lubinsky bulk universality. (1 declaration; Levin & Lubinsky 2008; Totik 2000)
- … 5 more in `data/results.jsonl.gz`

**Sources**: [Deift 2000](https://doi.org/10.1090/cln/003), *Orthogonal Polynomials and Random Matrices: A Riemann-Hilbert Approach*; [Stahl & Totik 1992](https://doi.org/10.1017/cbo9780511759420), *General Orthogonal Polynomials*; [Miller, Baik, Kriecherbauer & McLaughlin 2007](https://doi.org/10.1515/9781400837137), *Discrete Orthogonal Polynomials. (AM-164): Asymptotics and Applications (AM-164)*; [Levin & Lubinsky 2008](https://doi.org/10.1016/j.aim.2008.06.010), *Universality limits in the bulk for varying measures*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Deift, Kriecherbauer & McLaughlin 1998](https://doi.org/10.1006/jath.1997.3229), *New Results on the Equilibrium Measure for Logarithmic Potentials in the Presence of an External Field*; [Totik 2000](https://doi.org/10.1006/aama.2000.0698), *Asymptotics for Christoffel Functions with Varying Weights*; [Deift, Kriecherbauer, McLaughlin et al. 1999](https://doi.org/10.1002/(sici)1097-0312(199911)52:11<1335::aid-cpa1>3.0.co;2-1), *Uniform asymptotics for polynomials orthogonal with respect to varying exponential weights and applications to universality questions in random matrix theory*; [Deift, Kriecherbauer, McLaughlin et al. 1999](https://doi.org/10.1002/(sici)1097-0312(199912)52:12<1491::aid-cpa2>3.0.co;2-#), *Strong asymptotics of orthogonal polynomials with respect to exponential weights*


### Bernstein–Szegő Approximation Measures and Verblunsky's Theorem

`PaperLib.Analysis.OrthogonalPolynomials.Verblunsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Verblunsky.lean) · 38 public theorems · 3 definitions · 925 lines

Flags: 1 formalization caveat

This module builds parameter-indexed Bernstein–Szegő approximation measures and proves Verblunsky's bijection between sequences in the open unit disk $\mathbb{D}$ and nontrivial Borel probability measures on the unit circle $\mathbb{T}$, bridging all constructions to the canonical OPUC API (`opucPhi`, `opucPhiStar`, `opucGamma`, `opucNormSq`, `MeasureTheory.bernsteinSzegoMeasure`) from `UnitCircle` and `BernsteinSzego`:

- **Parameter-indexed Bernstein–Szegő approximation measures and moment stabilization**: `MeasureTheory.verblunskyApproxDensity` and `MeasureTheory.verblunskyApproxMeasure`, Cauchy integral orthogonality and downward induction along the inverse Szegő recurrence, infinite support via `MeasureTheory.infinite_support_circleDensityMeasure`, and moment determination and stabilization.
- **Verblunsky's theorem and OPUC bridges**: `MeasureTheory.verblunskyMeasure` and `MeasureTheory.verblunsky_existsUnique` via `TauCeti.herglotzMeasure`, full bridges to `Polynomial.opucPhi`, `Polynomial.opucPhiStar`, `Polynomial.opucGamma`, `Polynomial.opucNormSq`, `MeasureTheory.bernsteinSzegoMeasure`, and `MeasureTheory.verblunskyMeasure_opucGamma`.
- **Real conjugation symmetry, Haar benchmark, and Dirac boundary necessity**: conjugation invariance for real parameters `a : ℕ → ℝ` in `(-1, 1)`, converse reality from real moments, the Haar characterization `verblunskyMeasure 0 = circleHaar`, and Dirac necessity at `‖a₀‖ = 1`.

**Main declarations**

- `MeasureTheory.circleZMoment_circleHaar`, `Polynomial.isCircleMonicOrthogonalSeq_X_pow_circleHaar`, `MeasureTheory.verblunskyApproxDensity`, `MeasureTheory.verblunskyApproxMeasure`, `MeasureTheory.infinite_support_verblunskyApproxMeasure`, `MeasureTheory.isProbabilityMeasure_verblunskyApproxMeasure`, `Polynomial.isCircleMonicOrthogonalUpTo_verblunskyApproxMeasure`, `MeasureTheory.circleZMoment_eq_verblunskyApproxMeasure`, `MeasureTheory.circleZMoment_verblunskyApproxMeasure_stabilize`.
- `MeasureTheory.verblunskyMeasure`, `MeasureTheory.verblunsky_existsUnique`, `MeasureTheory.infinite_support_verblunskyMeasure`, `Polynomial.opucPhi_verblunskyMeasure`, `Polynomial.opucPhiStar_verblunskyMeasure`, `Polynomial.opucGamma_verblunskyMeasure`, `Polynomial.opucNormSq_verblunskyMeasure`, `MeasureTheory.bernsteinSzegoMeasure_verblunskyMeasure`, `MeasureTheory.verblunskyMeasure_opucGamma`.
- `MeasureTheory.map_inv_verblunskyMeasure_ofReal`, `Polynomial.im_verblunskyCoeffOfPoly_eq_zero`, `MeasureTheory.verblunskyMeasure_zero`, `Polynomial.eq_circleHaar_iff_verblunskyCoeffOfPoly`, `Polynomial.eq_dirac_iff_circlePolyInner_X_sub_eq_zero`.

**Sources**: [Grenander & Szego 1958](https://doi.org/10.1525/9780520355408), *Toeplitz Forms and Their Applications*; [Simon 2010](https://doi.org/10.1515/9781400837052), *Szegő's Theorem and Its Descendants*; [Bourgade, Nikeghbali & Rouault 2009](https://doi.org/10.1093/imrn/rnp092), *Circular Jacobi Ensembles and Deformed Verblunsky Coefficients*; [Ephremidze, Janashia & Lagvilava 2008](https://doi.org/10.1007/s00041-008-9051-z), *A Simple Proof of the Matrix-Valued Fejér-Riesz Theorem*


### General Interval, Jacobi, and Shifted Jacobi W-Functions

`PaperLib.Analysis.OrthogonalPolynomials.WFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/WFunction.lean) · 40 public theorems · 3 definitions · 855 lines

Develops orthogonal W-functions (square-root-weighted orthonormal polynomials) on general real intervals, on `[-1, 1]` for Jacobi weights, and on `[0, 1]` for shifted Jacobi weights, together with their `L²` completeness, interior derivative formulas, even-parameter polynomial regularity, odd-parameter endpoint singularity, and boundary-defect identities under standard Lean axioms.

**Main declarations**

- `Polynomial.intervalWFunction`, `Polynomial.intervalWFunction_def`, `Polynomial.intervalWFunction_apply`, `Polynomial.integral_intervalWFunction_mul_eq`, `Polynomial.integral_intervalWFunction_orthonormal`, `Polynomial.integral_deriv_mul_add_integral_deriv_mul_uIoo`, `Polynomial.integral_deriv_mul_add_integral_deriv_mul`, `Polynomial.transpose_derivMatrix_eq_neg_of_uIoo`, `Polynomial.transpose_derivMatrix_eq_neg_of_eq_zero`.
- `Polynomial.jacobiWFunction`, `Polynomial.jacobiWFunction_def`, `Polynomial.jacobiWFunction_apply`, `Polynomial.jacobiWFunction_eq_intervalWFunction`, `Polynomial.continuousOn_jacobiWFunction`, `Polynomial.jacobiWFunction_neg_one_of_pos`, `Polynomial.jacobiWFunction_one_of_pos`, `Polynomial.integral_jacobiWFunction_mul`, `Polynomial.ae_eq_zero_of_forall_integral_jacobiWFunction_eq_zero`, `Polynomial.hasDerivAt_jacobiWFunction_Ioo`.
- `Polynomial.shiftedJacobiWFunction`, `Polynomial.shiftedJacobiWFunction_def`, `Polynomial.shiftedJacobiWFunction_apply`, `Polynomial.shiftedJacobiWFunction_eq_mul_jacobiWFunction`, `Polynomial.continuousOn_shiftedJacobiWFunction`, `Polynomial.shiftedJacobiWFunction_zero_of_pos`, `Polynomial.shiftedJacobiWFunction_one_of_pos`, `Polynomial.integral_shiftedJacobiWFunction_mul`, `Polynomial.ae_eq_zero_of_forall_integral_shiftedJacobiWFunction_eq_zero`, `Polynomial.integral_deriv_shiftedJacobiWFunction_mul`.
- `Polynomial.exists_poly_jacobiWFunction_even`, `Polynomial.exists_poly_shiftedJacobiWFunction_even`, `Polynomial.contDiff_shiftedJacobiWFunction_even`, `Polynomial.analyticAt_shiftedJacobiWFunction_even`, `Polynomial.not_differentiableWithinAt_shiftedJacobiWFunction_zero`, `Polynomial.intervalIntegrable_deriv_jacobiWFunction_mul`, `Polynomial.integral_deriv_jacobiWFunction_add`, `Polynomial.integral_deriv_shiftedJacobiWFunction_add`, `Polynomial.jacobiNormSq_zero_right`, `Polynomial.shiftedJacobiWFunction_zero_right_eval_zero`, `Polynomial.shiftedJacobiWFunction_zero_zero_eval_one`, `Polynomial.integral_deriv_shiftedJacobiWFunction_zero_right_add`, `Polynomial.integral_deriv_shiftedJacobiWFunction_zero_zero_add`, `Polynomial.integral_deriv_shiftedJacobiWFunction_one_zero_witness`.

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Chen, Shen & Wang 2015](https://doi.org/10.1090/mcom3035), *Generalized Jacobi functions and their applications to fractional differential equations*; [Krasikov 2001](https://doi.org/10.1006/jath.2001.3570), *Nonnegative Quadratic Forms and Bounds on Orthogonal Polynomials*


### Polynomial Weight Modification, Orthonormal Gram–Schmidt Systems, and Raising Matrices

`PaperLib.Analysis.OrthogonalPolynomials.WeightModification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/WeightModification.lean) · 66 public theorems · 11 definitions · 1,263 lines

Flags: 2 formalization caveats

Reusable measure-theoretic and orthogonal-polynomial infrastructure extending `PaperLib.Analysis.OrthogonalPolynomials.SturmLiouvilleDarboux` and `PaperLib.NumericalAnalysis.LinearAlgebra.InfiniteBanded`:

1. **Polynomial-positive-definite measures and canonical orthonormal OPs**: `MeasureTheory.IsPolyPosDefMeasure`, constructive Gram–Schmidt orthogonalization `MeasureTheory.monicOrthogonalPolySeq` and orthonormalization `MeasureTheory.orthonormalPolySeq`, degree/leading-coefficient uniqueness, parity symmetry for even measures (`MeasureTheory.IsEvenMeasure`), and explicit positivity criteria for `MeasureTheory.weightedIntervalMeasure` (including the uniform Legendre measure on `(-1, 1)`).
2. **Three-term recurrence and infinite Jacobi matrix**: `MeasureTheory.jacobiRecAlpha`, `MeasureTheory.jacobiRecBeta`, `MeasureTheory.infJacobiMatrix` (`J(w)`), `(1, 1)`-bandedness, symmetry, positivity of `β_n`, the three-term recurrence `X * p_n = β_{n-1} p_{n-1} + α_n p_n + β_n p_{n+1}`, and exact polynomial matrix calculus `⟨q * p_n, p_k⟩ = (q(J))_{k, n}`.
3. **Polynomial weight modification and raising matrices**: `MeasureTheory.modifyMeasureByPoly` (`φ w`), moment/positivity preservation when `φ ≥ 0` a.e. and `φ ≠ 0`, the upper-banded raising matrix `MeasureTheory.raisingMatrix` (`R`) with bandwidths `(0, deg φ)` relating `P(w) = P(φ w) R`, the Cholesky Gram identity `Rᵀ R = Φ`, and the similarity relation `J(φ w) R = R J(w)` (hence `J(φ w) = R J(w) R⁻¹`).

**Main declarations**

- `MeasureTheory.IsPolyPosDefMeasure`, `MeasureTheory.IsEvenMeasure`, `MeasureTheory.legendreMeasure`, `MeasureTheory.isPolyPosDefMeasure_weightedIntervalMeasure_of_pos`, `MeasureTheory.isPolyPosDefMeasure_chebyshevMeasureT`.
- `MeasureTheory.monicOrthogonalPolySeq`, `MeasureTheory.orthonormalPolySeq`, `MeasureTheory.isOrthonormalPolySystem_orthonormalPolySeq`, `MeasureTheory.eq_of_isOrthonormalPolySystem_of_leadingCoeff_pos`, `MeasureTheory.orthonormalPolySeq_comp_neg_X`.
- `MeasureTheory.jacobiRecAlpha`, `MeasureTheory.jacobiRecBeta`, `MeasureTheory.infJacobiMatrix`, `MeasureTheory.isSymm_infJacobiMatrix`, `MeasureTheory.isBanded_infJacobiMatrix`, `MeasureTheory.X_mul_eq_three_term`, `MeasureTheory.polyInner_mul_eq_evalPoly_infJacobiMatrix`.
- `MeasureTheory.modifyMeasureByPoly`, `MeasureTheory.isPolyPosDefMeasure_modifyMeasureByPoly`, `MeasureTheory.raisingMatrix`, `MeasureTheory.isBanded_raisingMatrix`, `MeasureTheory.poly_eq_sum_raisingMatrix`, `MeasureTheory.modifiedGramMatrix`, `MeasureTheory.transpose_raisingMatrix_mul_self`, `MeasureTheory.infJacobiMatrix_mul_raisingMatrix`, `MeasureTheory.infJacobiMatrix_modifyMeasureByPoly_eq`.

**Sources**: [Gautschi 2004](https://doi.org/10.1093/oso/9780198506720.001.0001), *Orthogonal Polynomials*; [Brezinski 1980](https://doi.org/10.1007/978-3-0348-6558-6), *Padé-Type Approximation and General Orthogonal Polynomials*; [Genest, Tsujimoto, Vinet & Zhedanov 2017](https://doi.org/10.1016/j.jmaa.2017.01.056), *Persymmetric Jacobi matrices, isospectral deformations and orthogonal polynomials*; [Trench 1999](https://doi.org/10.1016/s0024-3795(99)00080-4), *Asymptotic distribution of the spectra of a class of generalized Kac–Murdock–Szegö matrices*


### Wilson Polynomials: Hypergeometric Form, Orthogonality, and Three-Term Recurrence

`PaperLib.Analysis.OrthogonalPolynomials.Wilson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Wilson/Basic.lean) · 52 public theorems · 6 definitions · 1,141 lines

This module develops the algebraic, hypergeometric, and `L²`-orthogonality theory of the four-parameter Wilson polynomials in `Y = x²` for real parameters `a, b, c, d`, built on `PaperLib.Analysis.OrthogonalPolynomials.Wilson.Integral`, `Hypergeometric.terminating4F3One`, and `Hypergeometric.terminatingGeneralized_pfaffSaalschutz`.

**Main declarations**

- Basis: `Polynomial.wilsonBasisPoly`, `Polynomial.eval_wilsonBasisPoly_sq_complex`, `Polynomial.wilsonWeight_add_nat_a`, `Polynomial.wilsonWeight_add_nat_b`.
- Polynomials: `Polynomial.normalizedWilsonPoly`, `Polynomial.wilsonPoly`, `Polynomial.eval_normalizedWilsonPoly_neg_sq`, `Polynomial.degree_normalizedWilsonPoly`, `Polynomial.leadingCoeff_normalizedWilsonPoly`, `Polynomial.exists_sum_normalizedWilsonPoly_of_degree_le`, `Polynomial.eval_normalizedWilsonPoly_eq_terminating4F3One`.
- Orthogonality & norms: `Polynomial.wilsonNormSq`, `Polynomial.wilsonNormSq_eq_gamma`, `Polynomial.wilsonNormSq_succ_div`, `Polynomial.integral_Ioi_normalizedWilsonPoly_mul_of_ne`, `Polynomial.integral_Ioi_normalizedWilsonPoly_sq`, `Polynomial.integral_Ioi_wilsonPoly_sq`.
- Three-term recurrence: `Polynomial.wilsonRecA`, `Polynomial.wilsonRecC`, `Polynomial.wilson_three_term_recurrence_zero`, `Polynomial.wilson_three_term_recurrence`.
- Witnesses: `Polynomial.normalizedWilsonPoly_half_one_witness`, `Polynomial.wilsonNormSq_half_zero_witness`, `Polynomial.wilsonNormSq_half_one_witness`.

**Literature-linked results**

- *theorem, close match* — Proves degree, normalization, and terminating 4F3(1) hypergeometric evaluations for Wilson polynomials via Pfaff-Saalschutz summation. (35 declarations; Wilson 1980; Askey & Wilson 1979)
- *theorem, close match* — Establishes exact L2 orthogonality, Gamma-ratio norm formulas, three-term recurrence relations, and concrete Wilson polynomial witnesses. (17 declarations; Wilson 1980; Odake & Sasaki 2015; Askey & Wilson 1985)

**Sources**: [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Askey & Wilson 1979](https://doi.org/10.1137/0510092), *A Set of Orthogonal Polynomials That Generalize the Racah Coefficients or 6 - j Symbols*; [Askey & Wilson 1985](https://doi.org/10.1090/memo/0319), *Some basic hypergeometric orthogonal polynomials that generalize Jacobi polynomials*; [Odake & Sasaki 2015](https://doi.org/10.1016/j.jat.2014.04.009), *Casoratian identities for the Wilson and Askey–Wilson polynomials*


### Wilson Polynomials: `L²` Completeness and Hilbert Bases

`PaperLib.Analysis.OrthogonalPolynomials.Wilson.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Wilson/Completeness.lean) · 16 public theorems · 4 definitions · 511 lines

This module proves completeness of the four-parameter Wilson polynomials in `Lp ℂ 2 (wilsonMeasure a b c d)` and in the positively scaled spaces `Lp ℂ 2 (ENNReal.ofReal s • wilsonMeasure a b c d)` for real parameters `a, b, c, d > 0` and `s > 0`, building on `PaperLib.Analysis.OrthogonalPolynomials.Wilson.Basic` and an exponential-moment vanishing-moments criterion.

**Main declarations**

- `Polynomial.memLp_eval_sq_wilsonMeasure`, `Polynomial.memLp_normalizedWilsonPoly_sq`, `Polynomial.orthonormalWilsonLp`, `Polynomial.orthonormalWilsonLp_def`, `Polynomial.coeFn_orthonormalWilsonLp`, `Polynomial.orthonormal_orthonormalWilsonLp`, `Polynomial.orthogonal_span_orthonormalWilsonLp_eq_bot`, `Polynomial.dense_span_orthonormalWilsonLp`, `Polynomial.wilsonHilbertBasis`, `Polynomial.coe_wilsonHilbertBasis`, `Polynomial.coeFn_wilsonHilbertBasis`.
- `Polynomial.memLp_normalizedWilsonPoly_sq_smul`, `Polynomial.orthonormalWilsonSmulLp`, `Polynomial.orthonormalWilsonSmulLp_def`, `Polynomial.coeFn_orthonormalWilsonSmulLp`, `Polynomial.orthonormal_orthonormalWilsonSmulLp`, `Polynomial.orthogonal_span_orthonormalWilsonSmulLp_eq_bot`, `Polynomial.wilsonSmulHilbertBasis`, `Polynomial.coe_wilsonSmulHilbertBasis`, `Polynomial.coeFn_wilsonSmulHilbertBasis`.

**Literature-linked results**

- *theorem, close match* — Proves Lp membership, orthonormality, dense linear span, and Hilbert basis completeness of Wilson polynomials via exponential moment integrability. (16 declarations; Wilson 1980; Neretin 2002; Askey & Wilson 1985)

**Sources**: [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Neretin 2002](https://doi.org/10.1070/sm2002v193n07abeh000670), *Beta-integrals and finite orthogonal systems of Wilson polynomials*; [Askey & Wilson 1985](https://doi.org/10.1090/memo/0319), *Some basic hypergeometric orthogonal polynomials that generalize Jacobi polynomials*


### Wilson Weight, Exponential Moments, and the Wilson Beta Integral

`PaperLib.Analysis.OrthogonalPolynomials.Wilson.Integral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Wilson/Integral.lean) · 25 public theorems · 6 definitions · 1,457 lines

This module develops the analytic measure theory and exact normalization integral for the Wilson weight on `(0, ∞)` and `ℝ` with positive real parameters `a, b, c, d > 0`: $$w(x; a, b, c, d) = \frac{1}{2\pi} \left|\frac{\Gamma(a + i x)\,\Gamma(b + i x)\,\Gamma(c + i x)\,\Gamma(d + i x)} {\Gamma(2 i x)}\right|^2.$$

**Main declarations**

- `Polynomial.wilsonWeight`, `Polynomial.wilsonWeight_def`, `Polynomial.wilsonMeasure`, `Polynomial.wilsonMeasure_def`, `Polynomial.wilsonEvenMeasure`, `Polynomial.wilsonEvenMeasure_def`: the Wilson weight and its half-line and even measures.
- `Polynomial.wilsonWeight_nonneg`, `Polynomial.wilsonWeight_zero`, `Polynomial.wilsonWeight_even`, `Polynomial.wilsonWeight_pos`, `Polynomial.wilsonWeight_swap_ab`, `Polynomial.wilsonWeight_swap_bc`, `Polynomial.wilsonWeight_swap_cd`, `Polynomial.wilsonWeight_shift_a`, `Polynomial.continuous_wilsonWeight`, `Polynomial.measurable_wilsonWeight`: algebraic symmetries, shift identity, and regularity.
- `Polynomial.integrable_exp_mul_abs_wilsonEvenMeasure`, `Polynomial.exists_pos_integrable_exp_mul_abs_wilsonEvenMeasure`, `Polynomial.integrable_wilsonWeight`, `Polynomial.integrableOn_Ioi_wilsonWeight`, `Polynomial.integrable_pow_mul_wilsonWeight`, `Polynomial.isFiniteMeasure_wilsonMeasure`, `Polynomial.isFiniteMeasure_wilsonEvenMeasure`: exponential moments, polynomial moments, integrability, and measure finiteness.
- `Polynomial.integral_Ioi_wilsonWeight`, `Polynomial.integral_wilsonWeight`, `Polynomial.integral_Ioi_wilsonWeight_shift_a`: the Wilson beta integral and its Pochhammer parameter-shift ratio.
- `Polynomial.wilsonWeight_pos_witness`, `Polynomial.integral_Ioi_wilsonWeight_half_witness`: non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes continuity, evenness, exponential tail integrability via vertical Stirling asymptotics, parameter-shift identities, and Wilson's exact beta integral. (25 declarations; Wilson 1980; Neretin 2002; Nassrallah & Rahman 1985)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Wilson 1980](https://doi.org/10.1137/0511064), *Some Hypergeometric Orthogonal Polynomials*; [Neretin 2002](https://doi.org/10.1070/sm2002v193n07abeh000670), *Beta-integrals and finite orthogonal systems of Wilson polynomials*; [Nassrallah & Rahman 1985](https://doi.org/10.1137/0516014), *Projection Formulas, a Reproducing Kernel and a Generating Function for q -Wilson Polynomials*


### Zernike Polynomials on the Unit Disk

`PaperLib.Analysis.OrthogonalPolynomials.Zernike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike.lean) · 63 public theorems · 5 definitions · 914 lines

Defines radial Zernike polynomials `Polynomial.zernikeRadial n m` via `Polynomial.jacobiPoly ℝ 0 (m : ℝ) ((n - m) / 2)` evaluated at `2 * X ^ 2 - 1`, proves their boundary normalizations, degrees, low-order formulas, and `[0, 1]` radial `ρ`-weighted `L²` orthogonality, and constructs the real orthonormal Zernike modes `Polynomial.zernikePolar` and `Polynomial.zernikeDisk` on `Metric.ball (0 : EuclideanSpace ℝ (Fin 2)) 1`, establishing polar and Euclidean `L²` orthonormality, zero pupil mean for non-piston modes, the Parseval / RMS wavefront error identity, and concrete optical aberration and sharpness witnesses.

**Main declarations**

- **Radial**: `Polynomial.zernikeRadial`, `Polynomial.eval_one_zernikeRadial`, `Polynomial.eval_zero_zernikeRadial_of_pos`, `Polynomial.natDegree_zernikeRadial`, `Polynomial.zernikeRadial_zero_zero`..`Polynomial.zernikeRadial_four_zero`, `Polynomial.integral_zernikeRadial_mul_eq_zero`, `Polynomial.integral_zernikeRadial_sq`.
- **Polar**: `Polynomial.zernikeNormConst`, `Polynomial.zernikeAngular`, `Polynomial.integral_zernikeAngular_mul_eq_zero`, `Polynomial.integral_zernikeAngular_sq`, `Polynomial.zernikePolar`, `Polynomial.integral_zernikePolar_mul_eq_zero`, `Polynomial.integral_zernikePolar_mul`.
- **Cartesian & `L²`**: `Polynomial.zernikeDisk`, `Polynomial.zernikeDisk_polarCoord`, `Polynomial.zernikeDisk_eq_complex`, `Polynomial.continuous_zernikeDisk`, `Polynomial.zernikeDisk_zero_zero`..`Polynomial.zernikeDisk_four_zero`, `Polynomial.integral_zernikeDisk_mul_eq_zero`, `Polynomial.integral_zernikeDisk_mul`, `Polynomial.integral_zernikeDisk_eq_zero_of_ne_zero`, `Polynomial.integral_sq_sum_zernikeDisk_eq_sum_sq`, `Polynomial.sqrt_integral_sq_sum_zernikeDisk_eq_sqrt_sum_sq`, `Polynomial.integral_sum_zernikeDisk_eq_of_mem`, `Polynomial.integral_sq_sub_mean_sum_zernikeDisk`.
- **Witnesses**: `Polynomial.zernikeDisk_defocus_spherical_parseval_witness`, `Polynomial.zernikeDisk_zero_zero_pupil_mean_ne_zero`, `Polynomial.zernikeDisk_invalid_index_norm_ne_one`.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*


### Generalized Zernike (Disk) Polynomials and Radial Zernike Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.Zernike.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike/Defs.lean) · 37 public theorems · 3 definitions · 974 lines

Defines the generalized two-variable Zernike (disk) polynomials `Complex.zernikePoly γ m n z`, Wünsche's normalized disk polynomials `Complex.wunscheDiskPoly γ m n z`, and the classical optical radial Zernike polynomials `Real.radialZernikePoly k ν r`, together with their algebraic and phase symmetries, `C^∞` smoothness, Gauss hypergeometric `₂F₁` representations (Wünsche and Dunkl forms via Pfaff's terminating transformation), and global Jacobi polynomial bridges.

**Main declarations**

- `Complex.zernikePoly`, `Complex.zernikePoly_def`, `Complex.zernikePoly_zero_zero`, `Complex.zernikePoly_zero_right`, `Complex.zernikePoly_zero_left`, `Complex.zernikePoly_eq_ascPochhammer_sum`, `Complex.zernikePoly_eq_ascPochhammer_sum_of_gt_neg_one`.
- `Complex.wunscheDiskPoly`, `Complex.wunscheDiskPoly_def`, `Complex.wunscheDiskPoly_zero_zero`, `Complex.wunscheDiskPoly_one`, `Complex.conj_wunscheDiskPoly`, `Complex.wunscheDiskPoly_conj`, `Complex.zernikePoly_eq_ascPochhammer_mul_conj_wunscheDiskPoly`, `Complex.zernikePoly_eq_ascPochhammer_mul_conj_wunscheDiskPoly_of_gt_neg_one`.
- `Real.radialZernikePoly`, `Real.radialZernikePoly_def`, `Real.radialZernikePoly_zero_zero`, `Real.radialZernikePoly_eq_jacobiPoly`, `Real.radialZernikePoly_eval_one`.
- `Complex.zernikePoly_apply_zero`, `Complex.conj_zernikePoly`, `Complex.zernikePoly_conj`, `Complex.conj_zernikePoly_eq_zernikePoly_conj`, `Complex.zernikePoly_mul_exp_I`, `Complex.zernikePoly_of_norm_eq_one`, `Complex.contDiff_zernikePoly`, `Complex.continuous_zernikePoly`.
- `Hypergeometric.ordinaryHypergeometric_neg_natCast_pfaff_one_sub`, `Complex.zernikePoly_eq_ordinaryHypergeometric_one_sub_inv_norm_sq`, `Complex.zernikePoly_eq_ordinaryHypergeometric_one_sub_inv_norm_sq_of_gt_neg_one`, `Complex.zernikePoly_eq_ordinaryHypergeometric_inv_norm_sq`, `Complex.zernikePoly_eq_ordinaryHypergeometric_inv_norm_sq_of_gt_neg_one`.
- `Complex.zernikePoly_eq_jacobiPoly_of_le`, `Complex.zernikePoly_eq_jacobiPoly_of_ge`, `Complex.zernikePoly_eq_jacobiPoly_arg`, `Complex.zernikePoly_eq_jacobiPoly_arg_of_le`, `Complex.zernikePoly_zero_eq_radialZernikePoly`, `Complex.zernikePoly_zero_eq_radialZernikePoly_all`, `Complex.zernikePoly_one_one`.

**Literature-linked results**

- *theorem, close match* — Proves Pfaff hypergeometric transformations, radial Jacobi reductions, and boundary evaluations for radial Zernike polynomials. (11 declarations; Bhatia & Wolf 1954; Kintner 1976; Lakshminarayanan & Fleck 2011)
- *theorem, close match* — Proves conjugation/rotational symmetries, C-infinity smoothness, 2F1 Wunsche and Dunkl representations, and global Jacobi polynomial bridges for complex disk polynomials. (26 declarations; Wünsche 2004; Dunkl & Xu 2001)

**Sources**: [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Kintner 1976](https://doi.org/10.1080/713819334), *On the Mathematical Properties of the Zernike Polynomials*; [Lakshminarayanan & Fleck 2011](https://doi.org/10.1080/09500340.2011.554896), *Zernike polynomials: a guide*; [Wünsche 2004](https://doi.org/10.1016/j.cam.2004.04.004), *Generalized Zernike or disc polynomials*; [Dunkl & Xu 2001](https://doi.org/10.1017/cbo9780511565717), *Orthogonal Polynomials of Several Variables*


### Complex Zernike Unit-Disk Basis and $L^2$ Completeness

`PaperLib.Analysis.OrthogonalPolynomials.Zernike.DiskBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike/DiskBasis.lean) · 31 public theorems · 12 definitions · 1,195 lines

This module defines the $L^2$-normalized complex Zernike basis functions $Z_n^m(z)$ on the closed unit disk $\overline{\mathbb{D}} = \{z \in \mathbb{C} : |z| \le 1\}$, proves their global $C^\infty$ smoothness, polar representation, symmetries, unit-disk $L^2$ orthonormality, and completeness as a `HilbertBasis` of $L^2(\overline{\mathbb{D}}, \mathrm{d}A)$:

1. **Admissible Zernike indices and globally smooth disk basis**: `Zernike.Admissible`, `Zernike.Index`, and the polynomial-azimuthal definition `Zernike.basis` $$Z_n^m(z) = \sqrt{\frac{n+1}{\pi}}\, P_n^{|m|}(|z|^2) \cdot \begin{cases} z^m, & m \ge 0, \\ \bar{z}^{|m|}, & m &lt; 0, \end{cases}$$ with global smoothness `Zernike.contDiff_basis`, polar identity `Zernike.basis_circleMap`, conjugation `Zernike.basis_conj`, parity `Zernike.basis_neg`, and rotation equivariance `Zernike.basis_rot`.
2. **Zernike moments**: `Zernike.moment` as the $L^2(\overline{\mathbb{D}})$ inner-product pairing $\int_{\overline{\mathbb{D}}} f(z)\,\overline{Z_n^m(z)}\,\mathrm{d}A(z)$, its polar decomposition `Zernike.moment_eq_circleMap`, rotation equivariance `Zernike.moment_rot`, and conjugate symmetry for real-valued functions `Zernike.moment_conj_of_realValued`.
3. **Unit-disk $L^2$ orthonormality**: `Zernike.integral_conj_basis_mul_basis` and its unconditional form `Zernike.integral_conj_basis_mul_basis_general` via polar Fubini and the shifted Jacobi orthogonality on $[-1, 1]$.
4. **Uniform polynomial density and $L^2$ Hilbert basis**: `Zernike.basisContinuousMap`, `Zernike.basisLp`, Stone–Weierstrass density `Zernike.topologicalClosure_span_basisContinuousMap_eq_top`, trivial orthogonal complement `Zernike.orthogonal_span_basisLp_eq_bot`, and the complete orthonormal Hilbert basis `Zernike.hilbertBasis` with unconditional expansion `Zernike.hasSum_repr`.

**Main declarations**

- `Zernike.Admissible`, `Zernike.admissible_def`, `Zernike.admissible_iff`, `Zernike.admissible_neg`, `Zernike.Index`.
- `Zernike.basis`, `Zernike.basis_def`, `Zernike.basis_apply`, `Zernike.basis_of_not_admissible`, `Zernike.contDiff_basis`, `Zernike.continuous_basis`, `Zernike.basis_circleMap`, `Zernike.basis_conj`, `Zernike.basis_neg`, `Zernike.basis_rot`.
- `Zernike.moment`, `Zernike.moment_def`, `Zernike.moment_eq_circleMap`, `Zernike.moment_rot`, `Zernike.moment_conj_of_realValued`.
- `Zernike.integral_conj_basis_mul_basis`, `Zernike.integral_conj_basis_mul_basis_general`.
- `Zernike.basisContinuousMap`, `Zernike.basisLp`, `Zernike.orthonormal_basisLp`, `Zernike.topologicalClosure_span_basisContinuousMap_eq_top`, `Zernike.orthogonal_span_basisLp_eq_bot`, `Zernike.hilbertBasis`, `Zernike.coe_hilbertBasis`, `Zernike.hasSum_repr`, `Zernike.inner_basisLp_eq_moment`.
- `Zernike.basis_zero_zero`, `Zernike.normSq_basis_zero_zero_integral_eq_one`, `Zernike.basis_one_zero_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Proves smoothness, polar-azimuthal identities, L2 orthonormality on the unit disk, uniform polynomial approximation, and Hilbert basis completeness. (31 declarations; Bhatia & Wolf 1954; Wünsche 2004; Lakshminarayanan & Fleck 2011)

**Sources**: [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Wünsche 2004](https://doi.org/10.1016/j.cam.2004.04.004), *Generalized Zernike or disc polynomials*; [Lakshminarayanan & Fleck 2011](https://doi.org/10.1080/09500340.2011.554896), *Zernike polynomials: a guide*


### Weighted Disk Orthogonality, Degree Filtration, and Hilbert Basis of Zernike Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.Zernike.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike/Orthogonality.lean) · 47 public theorems · 6 definitions · 1,321 lines

Develops the $L^2(\mathbb{D}, (1 - |z|^2)^\gamma\,\mathrm{d}x\,\mathrm{d}y)$ theory of the generalized two-dimensional Zernike (disk) polynomials `Complex.zernikePoly γ m n` for `-1 < γ`:

1. **Unnormalized weighted disk Lebesgue measure** `Complex.zernikeDiskMeasure γ` on `Metric.ball (0 : ℂ) 1` with density `(1 - ‖z‖ ^ 2) ^ γ`, its `π`-rescaling bridge to `Complex.weightedDiskAreaMeasure γ`, exact total mass `π / (γ + 1)`, Bochner and radial `circleAverage` Fubini formulas, and `MemLp` bounds for functions continuous on the closed unit disk.
2. **Exact orthogonality and squared norms**: defines `Complex.zernikeNormSq γ m n`, proves its positivity, symmetry, and Pochhammer quotient form, and establishes `Complex.integral_zernikePoly_mul_conj` and `Complex.integral_wunscheDiskPoly_mul_conj` via angular Fourier orthogonality and radial Jacobi polynomial reduction.
3. **Top homogeneous term, degree filtration, and Hilbert basis completeness**: proves that `Complex.zernikePoly γ m n` differs from $(\gamma + m + 1)_n (\gamma + n + 1)_m \bar{z}^m z^n$ by mixed monomials of total degree strictly below `m + n`, deduces the exact degree-filtration span equality with mixed monomials $\bar{z}^a z^b$, and constructs the complete orthonormal Hilbert basis `Complex.zernikeHilbertBasis hγ` of `MeasureTheory.Lp ℂ 2 (Complex.zernikeDiskMeasure γ)` via the complex Stone–Weierstrass theorem, together with Parseval's identity and $L^2$ uniqueness criteria.

**Main declarations**

- `Complex.zernikeDiskMeasure`, `Complex.zernikeDiskMeasure_def`, `Complex.zernikeDiskMeasure_zero`, `Complex.zernikeDiskMeasure_eq_smul_weightedDiskAreaMeasure`, `Complex.weightedDiskAreaMeasure_eq_smul_zernikeDiskMeasure`, `Complex.zernikeDiskMeasure_univ`, `Complex.zernikeDiskMeasure_real_univ`, `Complex.instIsFiniteMeasureZernikeDiskMeasure`, `Complex.isFiniteMeasure_zernikeDiskMeasure`, `Complex.ae_mem_ball_zernikeDiskMeasure`, `Complex.ae_zernikeDiskMeasure_iff`, `Complex.integral_zernikeDiskMeasure_eq`, `Complex.integral_zernikeDiskMeasure_eq_integral_circleAverage`, `Complex.memLp_zernikeDiskMeasure_of_continuousOn_closedBall`, `Complex.memLp_zernikePoly`, `Complex.memLp_wunscheDiskPoly`.
- `Complex.zernikeNormSq`, `Complex.zernikeNormSq_def`, `Complex.zernikeNormSq_zero_zero`, `Complex.zernikeNormSq_pos`, `Complex.zernikeNormSq_symm`, `Complex.zernikeNormSq_eq_div`, `Complex.integral_zernikePoly_mul_conj`, `Complex.setIntegral_ball_zernikePoly_mul_conj`, `Complex.integral_norm_zernikePoly_sq`, `Complex.integral_wunscheDiskPoly_mul_conj`, `Complex.integral_norm_wunscheDiskPoly_sq`.
- `Complex.zernikePoly_sub_leading_mem_span`, `Complex.zernikePoly_mem_span_conj_pow_mul_pow`, `Complex.conj_pow_mul_pow_mem_span_zernikePoly`, `Complex.span_zernikePoly_le_eq_span_conj_pow_mul_pow`, `Complex.span_range_zernikePoly_eq_span_conj_pow_mul_pow`.
- `Complex.orthonormalZernike`, `Complex.orthonormalZernike_def`, `Complex.integral_orthonormalZernike_mul_conj`, `Complex.orthonormalZernikeLp`, `Complex.orthonormal_orthonormalZernikeLp`, `Complex.orthogonal_span_range_orthonormalZernikeLp_eq_bot`, `Complex.zernikeHilbertBasis`, `Complex.coe_zernikeHilbertBasis`, `Complex.coeFn_zernikeHilbertBasis`, `Complex.hasSum_norm_inner_zernikeHilbertBasis_sq`, `Complex.ae_eq_zero_of_forall_integral_zernikePoly_mul_conj_eq_zero`, `Complex.zernikeNormSq_zero_one_one`, `Complex.integral_norm_zernikePoly_zero_one_one_sq`.

**Literature-linked results**

- *theorem, close match* — Establishes radial-angular integration formulas, exact L2 orthogonality and squared norms, polynomial span completeness, and Hilbert basis uniqueness. (47 declarations; Wünsche 2004; Bhatia & Wolf 1954; Dunkl & Xu 2001)

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Wünsche 2004](https://doi.org/10.1016/j.cam.2004.04.004), *Generalized Zernike or disc polynomials*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Dunkl & Xu 2001](https://doi.org/10.1017/cbo9780511565717), *Orthogonal Polynomials of Several Variables*


### Zernike Radial Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.Zernike.Radial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike/Radial.lean) · 36 public theorems · 3 definitions · 1,009 lines

Flags: 3 formalization caveats

This module defines the Zernike radial polynomials $R_n^{|m|}(X) \in K[X]$ over any commutative ring `K` together with their radial-square factorization $R_n^{|m|}(X) = X^{|m|} P_n^{|m|}(X^2)$ (`Zernike.radialSqPart`), and establishes their foundational algebraic, analytical, and orthogonal-polynomial properties:

1. **Definitions and basic identities**: `Zernike.radialCoeff`, `Zernike.radialSqPart`, `Zernike.radialPoly`, symmetry $R_n^{-m} = R_n^m$, parity $R_n^m(-X) = (-1)^n R_n^m(X)$, boundary value $R_n^m(1) = 1$, base-change functoriality, and exact factorial coefficient equivalence with the standard Zernike formula.
2. **Exact degrees and low-degree witnesses**: `Zernike.natDegree_radialPoly`, `Zernike.degree_radialPoly`, `Zernike.leadingCoeff_radialPoly`, `Zernike.natDegree_radialSqPart`, and explicit forms for $R_0^0, R_1^1, R_2^0, R_3^1$.
3. **Kintner three-term recurrence**: `Zernike.radialPoly_recurrence` holding unconditionally for all $n \ge 2$ and $m \in \mathbb{Z}$.
4. **Classical bridges**: exact shifted Jacobi polynomial representation $R_n^{|m|}(X) = (-1)^{(n-|m|)/2} X^{|m|} P_{(n-|m|)/2}^{(|m|, 0)}(1 - 2X^2)$ (`Zernike.radialPoly_eq_jacobiPoly`), and Janssen's Chebyshev second-kind integral representation `Zernike.eval_radialPoly_eq_integral_chebyshevU`.

**Main declarations**

- `Zernike.radialCoeff`, `Zernike.radialSqPart`, `Zernike.radialPoly`.
- `Zernike.radialPoly_eq_X_pow_mul_sqPart`, `Zernike.radialPoly_neg`, `Zernike.radialPoly_self`, `Zernike.radialPoly_comp_neg_X`, `Zernike.eval_one_radialPoly`, `Zernike.radialCoeff_eq_factorial`.
- `Zernike.degree_radialPoly`, `Zernike.natDegree_radialPoly`, `Zernike.leadingCoeff_radialPoly`, `Zernike.natDegree_radialSqPart`.
- `Zernike.radialPoly_recurrence`, `Zernike.radialPoly_eq_jacobiPoly`, `Zernike.eval_radialPoly_eq_integral_chebyshevU`, `Zernike.radialPoly_eq_polynomial_zernikeRadial`, `Zernike.eval_radialPoly_eq_real_radialZernikePoly`.

**Literature-linked results**

- *theorem, close match* — Proves parity, exact degrees, Kintner's three-term recurrence, Jacobi and Chebyshev integral representations, and bridge identities. (36 declarations; Kintner 1976; Bhatia & Wolf 1954; Lakshminarayanan & Fleck 2011)

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Koekoek, Lesky & Swarttouw 2010](https://doi.org/10.1007/978-3-642-05014-5), *Hypergeometric Orthogonal Polynomials and Their q-Analogues*; [Kintner 1976](https://doi.org/10.1080/713819334), *On the Mathematical Properties of the Zernike Polynomials*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Lakshminarayanan & Fleck 2011](https://doi.org/10.1080/09500340.2011.554896), *Zernike polynomials: a guide*


### Wirtinger Rodrigues Formulas, Weighted Lowering, and Hermite Scaling Limit for Zernike Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.Zernike.Rodrigues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/Zernike/Rodrigues.lean) · 25 public theorems · 0 definitions · 760 lines

This module develops the open-disk Wirtinger differential calculus of generalized two-dimensional Zernike (disk) polynomials `Complex.zernikePoly γ m n` on `Metric.ball (0 : ℂ) 1` and their parabolic scaling contraction to Itô's two-dimensional complex Hermite polynomials `Complex.complexHermitePoly m n`:

1. **Local/open-set iterated planar Wirtinger calculus**: germ invariance of arbitrary iterates `Complex.planarWirtingerDeriv^[k]` and `Complex.planarWirtingerDerivBar^[k]`, preservation of `ContDiffOn ℝ ∞` on open subsets of `ℂ`, iterated commutation `∂_z^m ∂_{\bar z}^n = ∂_{\bar z}^n ∂_z^m` on `C^∞(Ω)`, and open-set iterated Leibniz product rules.
2. **Smoothness and iterated Wirtinger derivatives of radial disk weights**: for every `α : ℝ`, `z ↦ (1 - ‖z‖ ^ 2) ^ α` is `C^∞` on `Metric.ball (0 : ℂ) 1`, with explicit single-step and `k`-th order holomorphic and antiholomorphic Wirtinger derivatives in terms of rising Pochhammer symbols.
3. **Half-Rodrigues, full Wirtinger Rodrigues, and weighted potential lowering identities**: establishes both half-Rodrigues formulas and both operator orders of the full Wirtinger Rodrigues formula on `Metric.ball (0 : ℂ) 1` for all `γ : ℝ` and `m, n : ℕ`, and deduces the first-order weighted potential lowering identities `∂_{\bar z}((1 - ‖z‖^2)^{γ + 1} Z_{m,n}^{γ + 1}(z)) = -(1 - ‖z‖^2)^γ Z_{m, n + 1}^γ(z)` and `∂_z((1 - ‖z‖^2)^{γ + 1} Z_{m,n}^{γ + 1}(z)) = -(1 - ‖z‖^2)^γ Z_{m + 1, n}^γ(z)`.
4. **Parabolic Zernike-to-Hermite scaling contraction**: proves that as `ρ → +∞`, `ρ^{-(m + n)} Z_{m,n}^{ρ^2}(z / ρ)` converges uniformly on every compact subset `K ⊆ ℂ` (and pointwise on `ℂ`) to `Complex.complexHermitePoly m n z`.

**Main declarations**

- `Filter.EventuallyEq.iterate_planarWirtingerDeriv_nhds`, `Filter.EventuallyEq.iterate_planarWirtingerDerivBar_nhds`, `Filter.EventuallyEq.iterate_planarWirtingerDeriv`, `Filter.EventuallyEq.iterate_planarWirtingerDerivBar`, `ContDiffOn.iterate_planarWirtingerDeriv_of_isOpen`, `ContDiffOn.iterate_planarWirtingerDerivBar_of_isOpen`, `Complex.iterate_planarWirtingerDeriv_iterate_planarWirtingerDerivBar_eqOn_of_isOpen`, `Complex.iterate_planarWirtingerDeriv_fun_mul_of_isOpen`, `Complex.iterate_planarWirtingerDerivBar_fun_mul_of_isOpen`.
- `Complex.contDiffAt_one_sub_norm_sq_rpow`, `Complex.contDiffOn_one_sub_norm_sq_rpow`, `Complex.planarWirtingerDeriv_one_sub_norm_sq_rpow`, `Complex.planarWirtingerDerivBar_one_sub_norm_sq_rpow`, `Complex.iterate_planarWirtingerDeriv_one_sub_norm_sq_rpow`, `Complex.iterate_planarWirtingerDerivBar_one_sub_norm_sq_rpow`.
- `Complex.zernikePoly_eq_half_rodrigues_left`, `Complex.zernikePoly_eq_half_rodrigues_right`, `Complex.zernikePoly_eq_rodrigues`, `Complex.zernikePoly_eq_rodrigues_comm`, `Complex.planarWirtingerDerivBar_weight_mul_zernikePoly`, `Complex.planarWirtingerDeriv_weight_mul_zernikePoly`.
- `Complex.tendstoUniformlyOn_zernikePoly_div_pow_complexHermitePoly`, `Complex.tendsto_zernikePoly_div_pow_complexHermitePoly`.

**Literature-linked results**

- *theorem, close match* — Proves parabolic scaling contraction of generalized two-dimensional Zernike disk polynomials to Ito's complex Hermite polynomials. (2 declarations; Itô 1952; Wünsche 2004)
- *theorem, close match* — Develops open-disk Wirtinger differential calculus and proves half and full Rodrigues formulas for generalized Zernike polynomials. (23 declarations; Wünsche 2004; Dunkl & Xu 2001)

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Itô 1952](https://doi.org/10.4099/jjm1924.22.0_63), *Complex Multiple Wiener Integral*; [Wünsche 2004](https://doi.org/10.1016/j.cam.2004.04.004), *Generalized Zernike or disc polynomials*; [Dunkl & Xu 2001](https://doi.org/10.1017/cbo9780511565717), *Orthogonal Polynomials of Several Variables*


### Zernike--Hankel Fourier Transform and Uniform Sup-Norm Bounds

`PaperLib.Analysis.OrthogonalPolynomials.ZernikeFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZernikeFourier.lean) · 20 public theorems · 7 definitions · 1,491 lines

Establishes uniform sup-norm bounds for radial and Cartesian Zernike polynomials on the closed unit disk, defines the complex orthonormal Zernike modes `Polynomial.zernikeComplex` with their global Cartesian polynomial representation and unit-disk `L²` orthonormality, evaluates the exact radial Zernike--Hankel transform against `Real.besselJ`, derives the exact two-dimensional Fourier transforms on the unit disk and scaled apertures `Metric.ball 0 R` together with Bessel and super-exponential factorial/polynomial frequency decay bounds, and records concrete attainment and sharpness witnesses.

**Main declarations**

- **Uniform sup-norm bounds**: `Polynomial.abs_zernikeRadial_le_one`, `Polynomial.abs_zernikeDisk_le`, `Polynomial.abs_zernikeDisk_zero_le`.
- **Complex Zernike modes**: `Polynomial.zernikeComplex`, `Polynomial.zernikeComplex_def`, `Polynomial.zernikeComplex_of_not`, `Polynomial.zernikeComplex_eq`, `Polynomial.zernikeComplex_eq_poly`, `Polynomial.continuous_zernikeComplex`, `Polynomial.norm_zernikeComplex_le`, `Polynomial.integral_zernikeComplex_mul_eq_zero`, `Polynomial.integral_zernikeComplex_mul`.
- **Radial Zernike--Hankel transform**: `Polynomial.integral_zernikeRadial_mul_besselJ`.
- **2D Zernike--Hankel Fourier transform and decay**: `Polynomial.integral_zernikeComplex_mul_cexp`, `Polynomial.integral_zernikeDisk_zero_mul_cexp`, `Polynomial.integral_zernikeDisk_zero_scaled_mul_cexp`, `Polynomial.norm_integral_zernikeDisk_mul_cexp_le`, `Polynomial.norm_integral_zernikeDisk_mul_cexp_le_pow_div_factorial`, `Polynomial.exists_norm_integral_zernikeDisk_mul_cexp_le_rpow`.
- **Witnesses**: `Polynomial.zernikeRadial_two_zero_sup_witness`, `Polynomial.zernikeDisk_fourier_zero_zero_witness`.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*


### Hankel and Circular-Aperture Fourier Transforms of Radial Zernike Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.ZernikeHankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZernikeHankel.lean) · 6 public theorems · 0 definitions · 517 lines

This module establishes the classical zero-order Hankel transform of azimuthally symmetric radial Zernike polynomials $R_{2m}^0(\rho) = P_m^{(0,0)}(2\rho^2 - 1)$ on $[0, 1]$ and the resulting two-dimensional circular-aperture Fourier transform of the normalized radial Zernike modes $Z_{2m}^0(\rho, \theta) = \sqrt{2m + 1}\, R_{2m}^0(\rho)$ (Noll 1976; Born & Wolf; Dai 1996).

**Main declarations**

- `Polynomial.integral_pow_mul_zernikeRadial_zero_of_lt`: vanishing of sub-degree even monomial moments $\int_0^1 \rho^{2j} R_{2m}^0(\rho)\,\rho\,\mathrm{d}\rho = 0$ for $j < m$.
- `Polynomial.integral_pow_mul_zernikeRadial_zero`: exact even monomial moment identity $\int_0^1 \rho^{2(m+s)} R_{2m}^0(\rho)\,\rho\,\mathrm{d}\rho = \frac{((m + s)!)^2}{2\,s!\,(2m + s + 1)!}$ for $m, s \in \mathbb{N}$.
- `Polynomial.integral_zernikeRadial_mul_besselJ_zero`: exact zero-order Hankel transform $\int_0^1 R_{2m}^0(\rho)\, J_0(a\rho)\,\rho\,\mathrm{d}\rho = (-1)^m \frac{J_{2m + 1}(a)}{a}$ for all $m \in \mathbb{N}$ and $a \neq 0$.
- `Polynomial.integral_zernikeRadial_mul_besselJ_zero_at_zero`: zero-frequency limit $\int_0^1 R_{2m}^0(\rho)\, J_0(0)\,\rho\,\mathrm{d}\rho = \frac{1}{2}\delta_{m, 0}$.
- `Polynomial.polarFourierTransform_zernikePolar_zero`: polar two-dimensional aperture Fourier transform $\int_0^1 \int_0^{2\pi} Z_{2m}^0(\rho, \theta) e^{-i 2\pi f_r R \rho \cos(\theta - \phi_f)} \,\mathrm{d}\theta\,\rho\,\mathrm{d}\rho = (-1)^m \sqrt{2m + 1}\, \frac{J_{2m + 1}(2\pi f_r R)}{f_r R}$ for $f_r R \neq 0$.
- `Polynomial.fourierTransform_zernikeDisk_zero`: Cartesian two-dimensional unit-disk Fourier transform $\int_{x \in B(0, 1)} Z_{2m}^0(x)\, e^{-i 2\pi R \langle \xi, x \rangle}\,\mathrm{d}x = (-1)^m \sqrt{2m + 1}\, \frac{J_{2m + 1}(2\pi R \|\xi\|)}{R \|\xi\|}$ for $R \|\xi\| \neq 0$.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*


### Zernike `L²` Hilbert Basis and Completeness on the Unit Disk

`PaperLib.Analysis.OrthogonalPolynomials.ZernikeHilbertBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZernikeHilbertBasis.lean) · 26 public theorems · 13 definitions · 769 lines

Defines `Polynomial.validZernikeIndex`, `Polynomial.ValidZernikeIndex`, and the normalized unit-disk probability measure `Polynomial.zernikeDiskMeasure` on `EuclideanSpace ℝ (Fin 2)`. Embeds `Polynomial.zernikeDisk` into `MeasureTheory.Lp 𝕜 2 Polynomial.zernikeDiskMeasure` over any `[RCLike 𝕜]`, proves orthonormality and `L²` completeness via polynomial-harmonic span closure and Stone--Weierstrass on the closed unit disk, constructs `Polynomial.zernikeDiskHilbertBasis`, and deduces Parseval identities, unit-disk completeness, a plane-wave Fourier Parseval identity, and concrete positive and negative witnesses.

**Main declarations**

- **Valid indices and disk measure**: `Polynomial.validZernikeIndex`, `Polynomial.validZernikeIndex_def`, `Polynomial.validZernikeIndex_iff`, `Polynomial.ValidZernikeIndex`, `Polynomial.zernikeDiskMeasure`, `Polynomial.zernikeDiskMeasure_def`, `Polynomial.zernikeDiskMeasure_univ`, `Polynomial.instIsProbabilityMeasureZernikeDiskMeasure`, `Polynomial.zernikeDiskMeasure_eq_closedBall`, `Polynomial.zernikeDiskMeasure_compl_closedBall`, `Polynomial.ae_zernikeDiskMeasure_iff`, `Polynomial.memLp_zernikeDiskMeasure_iff`, `Polynomial.integral_zernikeDiskMeasure_smul`, `Polynomial.integral_zernikeDiskMeasure`, `Polynomial.integral_zernikeDiskMeasure_rclike`.
- **Zernike `L²` modes and Hilbert basis**: `Polynomial.memLp_zernikeDisk`, `Polynomial.zernikeDiskLp`, `Polynomial.coeFn_zernikeDiskLp`, `Polynomial.orthonormal_zernikeDiskLp`, `Polynomial.zernikeDisk_span_orthogonal_eq_bot`, `Polynomial.zernikeDiskHilbertBasis`, `Polynomial.coe_zernikeDiskHilbertBasis`, `Polynomial.coeFn_zernikeDiskHilbertBasis`.
- **Completeness, Parseval, and witnesses**: `Polynomial.ae_eq_zero_zernikeDiskMeasure_of_forall_integral_mul_eq_zero`, `Polynomial.ae_eq_zero_of_forall_integral_zernikeDisk_mul_eq_zero`, `Polynomial.hasSum_repr_zernikeDisk`, `Polynomial.hasSum_sq_repr_zernikeDisk`, `Polynomial.tsum_sq_repr_zernikeDisk`, `Polynomial.tsum_normSq_fourier_zernikeDisk_eq_one`, `Polynomial.zernikeDisk_parseval_const_one_witness`, `Polynomial.not_validZernikeIndex_two_one`, `Polynomial.not_validZernikeIndex_one_two`.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*


### Explicit Expansions, Rodrigues Formula, and Classical Recurrences for Zernike Radial Polynomials

`PaperLib.Analysis.OrthogonalPolynomials.ZernikeRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZernikeRecurrence.lean) · 15 public theorems · 0 definitions · 571 lines

Establishes the classical explicit binomial expansion (Born and Wolf), Rodrigues differential representation, Chong stopping identities, Prata--Rusch recurrence, Shakibaei--Paramesran recurrence, and Kintner radial-degree recurrence for the radial Zernike polynomials `Polynomial.zernikeRadial`.

**Main declarations**

- `Polynomial.zernikeRadial_eq_sum_choose`, `Polynomial.eval_zernikeRadial_eq_sum_choose`: Born--Wolf alternating binomial expansion.
- `Polynomial.zernikeRadial_rodrigues_poly`, `Polynomial.zernikeRadial_rodrigues_comp_sq`, `Polynomial.eval_zernikeRadial_eq_iteratedDeriv`: polynomial and pointwise Rodrigues differentiation formulas.
- `Polynomial.zernikeRadial_self`, `Polynomial.eval_zernikeRadial_self`, `Polynomial.zernikeRadial_add_two`, `Polynomial.eval_zernikeRadial_add_two`: Chong stopping conditions for $n = m$ and $n = m + 2$.
- `Polynomial.zernikeRadial_prataRusch_cleared`, `Polynomial.zernikeRadial_prataRusch`: Prata--Rusch mixed-index recurrence.
- `Polynomial.zernikeRadial_shakibaeiParamesran`: Shakibaei--Paramesran three-term recurrence.
- `Polynomial.zernikeRadial_kintner_cleared`, `Polynomial.zernikeRadial_kintner`, `Polynomial.zernikeRadial_kintner_singular_witness`: Kintner fixed-azimuthal recurrence and singular-denominator sharpness witness.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Bhatia & Wolf 1954](https://doi.org/10.1017/s0305004100029066), *On the circle polynomials of Zernike and related orthogonal sets*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*


### Zonal Ultraspherical Polynomials, Normalization Constants, and Jacobi Cesàro Kernels

`PaperLib.Analysis.OrthogonalPolynomials.ZonalGegenbauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZonalGegenbauer.lean) · 41 public theorems · 6 definitions · 1,475 lines

Flags: 4 formalization caveats

This module develops normalized Beta, Jacobi, and Gegenbauer weight constants, probability-normalized squared $L^2$ Jacobi norms, zonal ultraspherical polynomials $Z_n^b$ unifying dimensions $d \ge 2$ (including $b = 0$ Chebyshev polynomials of the first kind), the index-raising double-integral representation of $Z_n^\lambda$, the singular boundary limit of ultraspherical integrals as $\mu \to 0^+$, and the one-dimensional Jacobi Cesàro $(C, \delta)$ kernel together with its low-degree positivity and threshold sharpness under standard Lean axioms.

**Main declarations**

- `Polynomial.jacobiBetaConst`, `Polynomial.jacobiWeightNormConst`, `Polynomial.gegenbauerWeightConst`, and `Polynomial.normalizedJacobiNormSq`.
- `Polynomial.zonalGegenbauerPoly`, `Polynomial.zonalGegenbauerPoly_eq_gegenbauerPoly`, `Polynomial.zonalGegenbauerPoly_zero_param_succ`, and `MvPolynomial.zonalHarmonic_apply_eq_zonalGegenbauerPoly`.
- `Polynomial.zonalGegenbauerPoly_eq_double_integral` and `Polynomial.tendsto_gegenbauerWeightConst_integral_zero`.
- `Polynomial.jacobiCesaroKernel`, `Polynomial.jacobiCesaroKernel_zero_nonneg`, `Polynomial.jacobiCesaroKernel_one_nonneg`, `Polynomial.exists_jacobiCesaroKernel_neg_of_lt_threshold`, and `Polynomial.exists_jacobiCesaroKernel_neg_of_beta_lt_neg_half`.

**Sources**: [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Xu 2000](https://doi.org/10.1112/s0024609300007001), *Funk-Hecke Formula for Orthogonal Polynomials on Spheres and on Balls*; [Askey 1972](https://doi.org/10.2748/tmj/1178241523), *Positive Jacobi polynomial sums*; [Askey & Gasper 1976](https://doi.org/10.2307/2373813), *Positive Jacobi Polynomial Sums, II*


### Canonical Spherical Zonal Polynomials, $\ell^1$ Forward Differences, and Circle Localization

`PaperLib.Analysis.OrthogonalPolynomials.ZonalLocalization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZonalLocalization/Basic.lean) · 16 public theorems · 1 definitions · 712 lines

Defines canonical spherical zonal polynomials `Polynomial.sphereZonalPoly d m t` across all sphere dimensions `1 ≤ d` ($\mathbb{S}^d \subset \mathbb{R}^{d+1}$), develops $\ell^1$ forward-difference bounds for rescaled $W^{j,1}$ cutoffs, and proves the $W^{K,1}$ localized zonal kernel bound in dimension `d = 1` via iterated Abel summation.

**Main declarations**

- `Polynomial.sphereZonalPoly`, `Polynomial.sphereZonalPoly_def`, `Polynomial.sphereZonalPoly_one`, `Polynomial.sphereZonalPoly_of_two_le`, `Polynomial.sphereZonalPoly_zero_deg`, `Polynomial.zonalHarmonic_eq_sphereZonalPoly`, `Polynomial.sphereZonalPoly_neg`, `Polynomial.sphereZonalPoly_eval_one_pos`, `Polynomial.abs_sphereZonalPoly_le_eval_one`, `Polynomial.sphereZonalPoly_eval_one_le_rpow`.
- `Polynomial.integrable_iteratedDeriv_of_eq_zero_outside`, `Polynomial.abs_tsum_sphereZonalPoly_trivial_le`.
- `Polynomial.sum_abs_comp_div_le`, `Polynomial.sum_abs_fwdDiff_one_comp_div_le`, `Polynomial.tsum_abs_comp_div_le`, `Polynomial.tsum_abs_fwdDiff_one_comp_div_le`.
- `Polynomial.abs_tsum_sphereZonalPoly_one_le`.

**Literature-linked results**

- *theorem, close match* — Proves zonal harmonic identifications, pointwise bounds, l1 forward-difference estimates for rescaled cutoffs, and the circle (d = 1) localized zonal kernel bound. (16 declarations; Dai & Xu 2013; Narcowich, Petrushev & Ward 2006; Petrushev & Xu 2008)

**Sources**: [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Narcowich, Petrushev & Ward 2006](https://doi.org/10.1137/040614359), *Localized Tight Frames on Spheres*; [Petrushev & Xu 2008](https://doi.org/10.1007/s00365-007-0678-9), *Localized Polynomial Frames on the Ball*


### Even-Order $W^{2r,1}$ Spherical Zonal Kernel Localization (`2 ≤ d`)

`PaperLib.Analysis.OrthogonalPolynomials.ZonalLocalization.EvenOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZonalLocalization/EvenOrder.lean) · 1 public theorems · 0 definitions · 472 lines

Proves the $\ell^1$ Gegenbauer difference-operator recursion `iterate_gegenbauerDiffOp_l1_aux` and the $W^{2r,1}$ localized spherical zonal kernel bound `Polynomial.abs_tsum_sphereZonalPoly_even_le` for all dimensions `2 ≤ d` and all orders `2 * r` with `1 ≤ r`.

**Main declarations**

- `Polynomial.abs_tsum_sphereZonalPoly_even_le`: uniform $W^{2r,1}$ localization bound for `2 ≤ d` and `1 ≤ r`.

**Literature-linked results**

- *theorem, close match* — Proves the uniform W^{2r,1} localized spherical zonal kernel bound for all dimensions d >= 2 via iterated Gegenbauer difference operators. (1 declaration; Narcowich, Petrushev & Ward 2006; Dai & Xu 2013; Petrushev & Xu 2008)

**Sources**: [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Narcowich, Petrushev & Ward 2006](https://doi.org/10.1137/040614359), *Localized Tight Frames on Spheres*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Petrushev & Xu 2008](https://doi.org/10.1007/s00365-007-0678-9), *Localized Polynomial Frames on the Ball*


### General-Order $W^{K,1}$ Spherical Zonal Kernel Localization

`PaperLib.Analysis.OrthogonalPolynomials.ZonalLocalization.GeneralOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZonalLocalization/GeneralOrder.lean) · 1 public theorems · 3 definitions · 878 lines

Constructs a fixed smooth compactly supported mollifier `stdBump` from `TauCeti.exists_contDiff_plateau`, proves the $W^{K+1,1}$ and $W^{K-1,1}$ approximation estimates for the mollified cutoff `η_ε` (`ε = 1 / (N * θ)`), and establishes the uniform $W^{K,1}$ spherical zonal kernel bound `Polynomial.abs_tsum_sphereZonalPoly_le` for EVERY sphere dimension `1 ≤ d` and EVERY regularity order `1 ≤ K` (even and odd).

**Main declarations**

- `Polynomial.abs_tsum_sphereZonalPoly_le`: uniform $W^{K,1}$ localized zonal kernel bound for all `1 ≤ d` and `1 ≤ K`.

**Literature-linked results**

- *theorem, close match* — Establishes the uniform W^{K,1} localized spherical zonal kernel bound across all sphere dimensions 1 &lt;= d and all positive regularity orders K >= 1. (1 declaration; Narcowich, Petrushev & Ward 2006; Ivanov, Petrushev & Xu 2009; Dai & Xu 2013)

**Sources**: [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Narcowich, Petrushev & Ward 2006](https://doi.org/10.1137/040614359), *Localized Tight Frames on Spheres*; [Ivanov, Petrushev & Xu 2009](https://doi.org/10.1007/s00209-008-0469-4), *Sub-exponentially localized kernels and frames induced by orthogonal expansions*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*


### Parity-Projected Spherical Zonal Kernels and Concrete `d = 1, 2` Witnesses

`PaperLib.Analysis.OrthogonalPolynomials.ZonalLocalization.ParityKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OrthogonalPolynomials/ZonalLocalization/ParityKernel.lean) · 13 public theorems · 1 definitions · 388 lines

Defines `Polynomial.sphereParityZonalKernel`, establishes its finite-sum truncation and parity-averaging identity, proves the uniform $W^{K,1}$ localization bound `Polynomial.abs_sphereParityZonalKernel_le` on `[-1, 1]` under standard Lean axioms, and provides concrete `d = 1` and `d = 2` positive and sharpness witnesses.

**Main definitions**

- `Polynomial.sphereParityZonalKernel`: parity-projected spherical zonal kernel on `[-1, 1]`.

**Main results**

- `Polynomial.sphereParityZonalKernel_eq_sum`, `Polynomial.sphereParityZonalKernel_eq_average`: finite-sum truncation and parity-averaging identity for compactly supported cutoffs.
- `Polynomial.abs_sphereParityZonalKernel_le`: uniform $W^{K,1}$ localized zonal kernel bound on `[-1, 1]` for `1 ≤ d`, `1 ≤ K`, and `I ≤ 1`.
- `Polynomial.sphereZonalPoly_one_eval_cos`, `Polynomial.sphereZonalPoly_two_eval_one`, `Polynomial.sphereZonalPoly_two_two`, `Polynomial.zonalHarmonic_fin_three_two_witness`: explicit `d = 1` and `d = 2` evaluations.
- `Polynomial.exists_cutoff_sphereParityZonalKernel_one_pos_sharp`, `Polynomial.exists_cutoff_sphereParityZonalKernel_two_pos_sharp`, `Polynomial.not_abs_sphereZonalPoly_le_eval_one_zero`, `Polynomial.not_abs_sphereZonalPoly_le_eval_one_outside_Icc`, `Polynomial.not_sum_abs_fwdDiff_one_comp_div_le_zero`: rate and hypothesis sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves parity-averaging identities, uniform W^{K,1} localization bounds for parity-projected zonal kernels, and d = 1, 2 sharpness witnesses. (13 declarations; Narcowich, Petrushev & Ward 2006; Gia & Mhaskar 2008; Dai & Xu 2013)

**Sources**: [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Dunkl & Xu 2014](https://doi.org/10.1017/cbo9781107786134), *Orthogonal Polynomials of Several Variables*; [Narcowich, Petrushev & Ward 2006](https://doi.org/10.1137/040614359), *Localized Tight Frames on Spheres*; [Gia & Mhaskar 2008](https://doi.org/10.1137/060678555), *Localized Linear Polynomial Operators and Quadrature Formulas on the Sphere*; [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*


