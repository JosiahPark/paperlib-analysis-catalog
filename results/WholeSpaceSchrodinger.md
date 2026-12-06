# Whole Space Schrodinger

Area `PaperLib.Analysis.WholeSpaceSchrodinger` of DeepMind's PaperLib: 7 modules, 139 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EssentialSpectrum` | 29 | Self-Adjointness and Essential Spectrum of Whole-Space Schrödinger Operators |
| `H2Graph` | 47 | The Whole-Space `H²` Laplacian-Graph Hilbert Space |
| `ParabolicConvergence` | 8 | Large-Time Convergence to the Principal Eigenfunction for 1D Linear Parabolic PDEs |
| `PrincipalEigenfunction` | 9 | Principal Eigenfunctions and Eigenvalues of One-Dimensional Whole-Line Schrödinger Operators |
| `PrincipalEigenfunctionCriteria` | 4 | Sufficient Criteria and Exact Witnesses for 1D Whole-Line Principal Eigenpairs |
| `RellichPotential` | 30 | Rellich Compactness of Decaying Potentials and Fredholm Invertibility |
| `SpectralGap` | 12 | Logarithmic Derivative Bounds, Darboux Factorization, and Spectral Gap in 1D |

### Self-Adjointness and Essential Spectrum of Whole-Space Schrödinger Operators

`PaperLib.Analysis.WholeSpaceSchrodinger.EssentialSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/EssentialSpectrum.lean) · 29 public theorems · 6 definitions · 990 lines

This file constructs the complexified unbounded Schrödinger operator `TauCeti.schrodingerPMap δ V` for `-Δ + δ + V` on `Lp ℂ 2 (volume : Measure E)` (`δ : ℝ`, `V ∈ C₀(E, ℝ)`), proves its self-adjointness and essential spectrum `σ_ess(-Δ + δ + V) = [δ, +∞)` via Weyl's theorem, and bridges its kernel back to the real `H²(E)` Fredholm theory.

**Main declarations**

- `TauCeti.freeSchrodingerPMap`, `TauCeti.freeSchrodingerPMap_def`, `TauCeti.isSelfAdjoint_freeSchrodingerPMap`, `TauCeti.mem_freeSchrodingerPMap_domain_iff`, `TauCeti.freeSchrodingerPMap_toTemperedDistribution_apply`: free shifted Laplacian on `L²(E, ℂ)`.
- `TauCeti.mulC0ComplexLpCLM`, `TauCeti.mulC0ComplexLpCLM_ae`, `TauCeti.opNorm_mulC0ComplexLpCLM_le`, `TauCeti.isSelfAdjoint_mulC0ComplexLpCLM`: bounded self-adjoint complex multiplication by `V ∈ C₀(E, ℝ)`.
- `TauCeti.schrodingerPMap`, `TauCeti.schrodingerPMap_def`, `TauCeti.schrodingerPMap_zero`, `TauCeti.schrodingerPMap_domain_eq`, `TauCeti.mem_schrodingerPMap_domain_iff`, `TauCeti.isSelfAdjoint_schrodingerPMap`, `TauCeti.schrodingerPMap_toTemperedDistribution_apply`: self-adjoint perturbed Schrödinger operator `-Δ + δ + V`.
- `TauCeti.nonDiscreteSpectrum_freeSchrodingerPMap`, `TauCeti.realNonDiscreteSpectrum_freeSchrodingerPMap`: free essential spectrum `[δ, +∞)`.
- `TauCeti.isCompactOperator_resolvent_I_sub_freeSchrodingerPMap`, `TauCeti.nonDiscreteSpectrum_schrodingerPMap`, `TauCeti.realNonDiscreteSpectrum_schrodingerPMap`: compact resolvent difference and Weyl's essential spectrum theorem.
- `TauCeti.LaplacianH2Space.injective_realSchrodingerOp_iff_ker_schrodingerPMap_eq_bot`, `TauCeti.LaplacianH2Space.realSchrodingerCLEOfEssentialGap`: kernel bridge and Fredholm invertibility from essential spectral gap.
- `TauCeti.zero_mem_realNonDiscreteSpectrum_schrodingerPMap_zero`, `TauCeti.zero_notMem_realNonDiscreteSpectrum_schrodingerPMap_of_pos`: `δ = 0` vs `δ > 0` threshold witnesses.

**Sources**: [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Persson 1960](https://doi.org/10.7146/math.scand.a-10602), *Bounds for the Discrete Part of the Spectrum of a Semi-Bounded Schrödinger Operator*; [Kato 1951](https://doi.org/10.1090/s0002-9947-1951-0041010-x), *Fundamental properties of Hamiltonian operators of Schrödinger type*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*


### The Whole-Space `H²` Laplacian-Graph Hilbert Space

`PaperLib.Analysis.WholeSpaceSchrodinger.H2Graph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/H2Graph.lean) · 47 public theorems · 12 definitions · 985 lines

This file constructs the whole-space Sobolev space `H²(E)` on a finite-dimensional real inner product space `E` equipped with Lebesgue measure `volume`, endowed with the Laplacian-graph Hilbert structure

**Main declarations**

- `TauCeti.Wkp.laplacianL2`: the weak Laplacian `W^{2,2}(E) →L[ℝ] L²(E)` as the pointwise trace of the weak Hessian.
- `TauCeti.Wkp.laplacianL2_ae`, `TauCeti.Wkp.integral_laplacian_smul_value_eq_laplacianL2`, `TauCeti.Wkp.integral_schwartz_laplacian_mul_value_eq`, `TauCeti.Wkp.laplacianL2_of_contDiff`: distributional and classical identifications of `Wkp.laplacianL2`.
- `TauCeti.Wkp.exists_norm_le_mul_sqrt_value_sq_add_laplacianL2_sq`: Calderón–Zygmund and interpolation equivalence of the `W^{2,2}(E)` norm with the Laplacian-graph norm.
- `TauCeti.LaplacianH2Space`: the Hilbert space `H²(E)` with the Laplacian-graph inner product.
- `TauCeti.LaplacianH2Space.toWkpCLE`: continuous linear equivalence with `W^{2,2}(E)`.
- `TauCeti.LaplacianH2Space.toL2CLM`, `TauCeti.LaplacianH2Space.laplacianCLM`: continuous projections to `L²(E)`.
- `TauCeti.LaplacianH2Space.toZeroAtInftyCLM`, `TauCeti.LaplacianH2Space.exists_sobolevEmbedding_linfty`: Sobolev embedding into `C₀(E, ℝ)` for `finrank ℝ E < 4`.
- `TauCeti.LaplacianH2Space.toBesselH2CLM`: injective continuous real-linear embedding into `H^{2}(E, ℂ)`.
- `TauCeti.LaplacianH2Space.exists_of_contDiff_memLp`: every `C²` function with `f, Δf ∈ L²(E)` lies in `LaplacianH2Space E`.
- `TauCeti.LaplacianH2Space.negLaplacianAddConstCLM`, `TauCeti.LaplacianH2Space.negLaplacianAddConstCLE`: `-Δ + c : LaplacianH2Space E ≃L[ℝ] L²(E)` for `c > 0`.
- `TauCeti.LaplacianH2Space.gaussianH2`: Gaussian non-vacuity witness `x ↦ exp (-‖x‖²)`.

**Sources**: [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Krylov 2008](https://doi.org/10.1090/gsm/096), *Lectures on Elliptic and Parabolic Equations in Sobolev Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Kato 1951](https://doi.org/10.1090/s0002-9947-1951-0041010-x), *Fundamental properties of Hamiltonian operators of Schrödinger type*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*


### Large-Time Convergence to the Principal Eigenfunction for 1D Linear Parabolic PDEs

`PaperLib.Analysis.WholeSpaceSchrodinger.ParabolicConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/ParabolicConvergence.lean) · 8 public theorems · 7 definitions · 1,419 lines

Asymptotic convergence in `L²(ℝ)`, `L^∞(ℝ)`, `L¹(ℝ)`, and total mass for classical non-negative `C¹_t(L¹_x ∩ H²_x)` solutions of the one-dimensional whole-line linear Schrödinger parabolic Cauchy problem `∂_t u = ∂_x² u + (q(x) - lam) u`, `u(x, 0) = u₀(x)`, where `(lam, φ)` is a normalized positive principal eigenpair of `φ'' + q φ = lam φ` with `q ∈ C(ℝ, ℝ)` tending to `q_inf < lam` at `±∞`:

1. **Classical parabolic solution predicate**: `IsClassicalParabolicSol1D` and its definitional equivalence `isClassicalParabolicSol1D_def`.
2. **Eigenfunction projection conservation**: `IsClassicalParabolicSol1D.integral_mul_eq_init` proves that `∫ φ(x) u(x, t) dx = ∫ φ(x) u₀(x) dx` for all `t ≥ 0`.
3. **Exponential `L²` convergence & stationary uniqueness**: `IsClassicalParabolicSol1D.L2_exp_decay` establishes exponential decay of `‖u(·, t) - K φ‖_{L²(ℝ)}²` with `K := (∫ φ u₀) / (∫ φ²)` using the spectral gap on `φ^⊥`, and `IsClassicalParabolicSol1D.eq_const_mul_of_init_eq` deduces uniqueness for eigenfunction initial data `u₀ = K φ`.
4. **Exponential uniform `L^∞` convergence**: `IsClassicalParabolicSol1D.tendsto_uniform` proves monotonicity of the shifted Dirichlet energy `Q(t)` to bound `‖∂_x(u(·, t) - K φ)‖_{L²}` uniformly in time, and combines it with the 1D Agmon inequality to obtain exponential uniform convergence `|u(x, t) - K φ(x)| ≤ C exp(-μ t)`.
5. **`L¹(ℝ)` and total-mass convergence**: `IsClassicalParabolicSol1D.tendsto_L1` controls the spatial tails via a smooth `C²` quintic cutoff and a differential Gronwall inequality on the outer region where `q - lam ≤ -(lam - q_inf) / 2`, yielding `∫ |u(·, t) - K φ| → 0` and hence `IsClassicalParabolicSol1D.tendsto_mass` (`∫ u(·, t) → K`).
6. **Non-vacuity witness**: `poschlTeller_classicalParabolicSol1D_witness` instantiates `IsClassicalParabolicSol1D` on the exact Pöschl–Teller principal eigenpair.

**Main declarations**

- `WholeSpaceSchrodinger.IsClassicalParabolicSol1D`, `WholeSpaceSchrodinger.isClassicalParabolicSol1D_def`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.integral_mul_eq_init`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.L2_exp_decay`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.eq_const_mul_of_init_eq`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.tendsto_uniform`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.tendsto_L1`, `WholeSpaceSchrodinger.IsClassicalParabolicSol1D.tendsto_mass`, `WholeSpaceSchrodinger.poschlTeller_classicalParabolicSol1D_witness`

**Sources**: [Agmon 1983](https://doi.org/10.1515/9781400853076), *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Simon 1982](https://doi.org/10.1090/s0273-0979-1982-15041-8), *Schrödinger semigroups*; [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*; [Bañuelos & Méndez-Hernández 2000](https://doi.org/10.1006/jfan.2000.3611), *Sharp Inequalities for Heat Kernels of Schrödinger Operators and Applications to Spectral Gaps*


### Principal Eigenfunctions and Eigenvalues of One-Dimensional Whole-Line Schrödinger Operators

`PaperLib.Analysis.WholeSpaceSchrodinger.PrincipalEigenfunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/PrincipalEigenfunction.lean) · 9 public theorems · 5 definitions · 1,431 lines

Flags: 1 formalization caveat

Existence, strict positivity, exponential tail decay, eigenvalue uniqueness, and variational Rayleigh characterization for principal eigenpairs `(lam, φ)` of the one-dimensional whole-line Schrödinger operator `φ ↦ φ'' + q φ` on `ℝ`:

1. **Principal eigenpair predicate & basic properties**: `IsPrincipalEigenpair1D`, `isPrincipalEigenpair1D_def`, `isPrincipalEigenpair1D_iff`, `IsPrincipalEigenpair1D.continuous`, `IsPrincipalEigenpair1D.bounded`, `IsPrincipalEigenpair1D.lt_of_le`, `IsPrincipalEigenpair1D.unique_eigenvalue`, `principalEigenvalue1D`, `principalEigenvalue1D_def`, and `IsPrincipalEigenpair1D.eq_principalEigenvalue1D`.
2. **Birman–Schwinger minimax & Perron–Frobenius existence**: `exists_pos_principalEigenpair1D_of_rayleigh` proves that if `q ∈ C(ℝ, ℝ)` tends to `q_inf` at `±∞` and admits a `C²` trial function `ψ ∈ H²(ℝ) \ {0}` with negative shifted Rayleigh energy `∫ (ψ'(x)² - (q(x) - q_inf) ψ(x)²) dx < 0`, then `principalEigenvalue1D q > q_inf` is attained by a normalized positive principal eigenfunction (`IsPrincipalEigenpair1D`).

**Main declarations**

- `WholeSpaceSchrodinger.IsPrincipalEigenpair1D`, `WholeSpaceSchrodinger.isPrincipalEigenpair1D_def`, `WholeSpaceSchrodinger.isPrincipalEigenpair1D_iff`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.continuous`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.bounded`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.lt_of_le`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.unique_eigenvalue`, `WholeSpaceSchrodinger.principalEigenvalue1D`, `WholeSpaceSchrodinger.principalEigenvalue1D_def`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.eq_principalEigenvalue1D`, `WholeSpaceSchrodinger.exists_pos_principalEigenpair1D_of_rayleigh`

**Sources**: [Agmon 1983](https://doi.org/10.1515/9781400853076), *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations*; [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Levitan & Sargsjan 1975](https://doi.org/10.1090/mmono/039), *Introduction to spectral theory: selfadjoint ordinary differential operators*; [Simon 1982](https://doi.org/10.1090/s0273-0979-1982-15041-8), *Schrödinger semigroups*; [Jensen & Kato 1979](https://doi.org/10.1215/s0012-7094-79-04631-3), *Spectral properties of Schrödinger operators and time-decay of the wave functions*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*


### Sufficient Criteria and Exact Witnesses for 1D Whole-Line Principal Eigenpairs

`PaperLib.Analysis.WholeSpaceSchrodinger.PrincipalEigenfunctionCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/PrincipalEigenfunctionCriteria.lean) · 4 public theorems · 1 definitions · 625 lines

Sufficient conditions on the potential `q : ℝ → ℝ` guaranteeing existence of a normalized positive principal eigenpair `(principalEigenvalue1D q, φ)` with `principalEigenvalue1D q > q_inf`, together with exact Pöschl–Teller positive witnesses and constant-potential non-existence:

1. **Pointwise excess criterion**: `exists_pos_principalEigenpair1D_of_ge` proves that if `q ∈ C(ℝ, ℝ)` tends to `q_inf` at `±∞`, satisfies `q(x) ≥ q_inf` everywhere, and strictly exceeds `q_inf` at some `x₀ ∈ ℝ`, then `principalEigenvalue1D q > q_inf` is attained by a normalized positive principal eigenfunction.
2. **Positive integral criterion**: `exists_pos_principalEigenpair1D_of_integral_pos` proves the classical Simon–Klaus weak-coupling criterion in 1D: if `q - q_inf ∈ L¹(ℝ)` has strictly positive integral `∫ (q(x) - q_inf) dx > 0`, then `principalEigenvalue1D q > q_inf` is attained.
3. **Exact Pöschl–Teller witnesses & constant-potential sharpness**: `poschlTellerPrincipalEigenpair1D` exhibits `(c + 1, x ↦ π⁻¹ sech x)` for `q(x) = c + 2 sech²(x)`, while `not_exists_pos_principalEigenpair1D_const` proves that no constant potential admits a normalized positive principal eigenpair.

**Main declarations**

- `WholeSpaceSchrodinger.exists_pos_principalEigenpair1D_of_ge`, `WholeSpaceSchrodinger.exists_pos_principalEigenpair1D_of_integral_pos`, `WholeSpaceSchrodinger.poschlTellerPrincipalEigenpair1D`, `WholeSpaceSchrodinger.not_exists_pos_principalEigenpair1D_const`

**Sources**: [Agmon 1983](https://doi.org/10.1515/9781400853076), *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations*; [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Jensen & Kato 1979](https://doi.org/10.1215/s0012-7094-79-04631-3), *Spectral properties of Schrödinger operators and time-decay of the wave functions*; [Simon 1982](https://doi.org/10.1090/s0273-0979-1982-15041-8), *Schrödinger semigroups*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*


### Rellich Compactness of Decaying Potentials and Fredholm Invertibility

`PaperLib.Analysis.WholeSpaceSchrodinger.RellichPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/RellichPotential.lean) · 30 public theorems · 5 definitions · 745 lines

This file establishes Rellich compactness of multiplication by continuous potentials vanishing at infinity `V ∈ C₀(E, ℝ)` as operators `TauCeti.LaplacianH2Space E →L[ℝ] L²(E)`, and deduces Fredholmness of index `0` and the invertibility dichotomy for the whole-space Schrödinger operator `-Δ + δ + V` for `δ > 0`.

**Main declarations**

- `SchwartzMap.denseRange_toZeroAtInfty`: `𝓢(E, ℝ)` is uniformly dense in `C₀(E, ℝ)`.
- `TauCeti.mulBoundedContLpCLM`, `TauCeti.mulBoundedContLpCLM_ae`, `TauCeti.opNorm_mulBoundedContLpCLM_le`: bounded multiplication by `V : E →ᵇ ℝ` on `L²(E)`.
- `TauCeti.LaplacianH2Space.mulC0CLM`: multiplication by `V ∈ C₀(E, ℝ)` from `H²(E)` to `L²(E)`, with `_def`, `_ae`, `opNorm_mulC0CLM_le`, and linearity lemmas.
- `TauCeti.LaplacianH2Space.isCompactOperator_mulC0CLM_schwartz`, `TauCeti.LaplacianH2Space.isCompactOperator_mulC0CLM`: Rellich compactness of `mulC0CLM V`.
- `TauCeti.LaplacianH2Space.realSchrodingerOp`: the operator `-Δ + δ + V : H²(E) →L[ℝ] L²(E)`.
- `TauCeti.LaplacianH2Space.isFredholm_realSchrodingerOp`: for `δ > 0`, `realSchrodingerOp δ V` is Fredholm of index `0`.
- `TauCeti.LaplacianH2Space.realSchrodingerCLEOfInjective`: an injective Schrödinger operator with `δ > 0` and `V ∈ C₀(E, ℝ)` is a continuous linear equivalence.
- `TauCeti.LaplacianH2Space.realSchrodingerZeroCLE`, `TauCeti.LaplacianH2Space.injective_realSchrodingerOp_zero`: zero-potential base case.
- `TauCeti.LaplacianH2Space.not_exists_coercive_realSchrodingerOp_zero`, `TauCeti.LaplacianH2Space.not_exists_coercive_realSchrodingerOp_zero_of_subsingleton`: sharpness of `δ > 0` witnessed by dilated Gaussians at `δ = 0, V = 0` (and vanishing `-Δ` in dimension `0`).

**Sources**: [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Birman & Solomjak 1987](https://doi.org/10.1007/978-94-009-4586-9), *Spectral Theory of Self-Adjoint Operators in Hilbert Space*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Persson 1960](https://doi.org/10.7146/math.scand.a-10602), *Bounds for the Discrete Part of the Spectrum of a Semi-Bounded Schrödinger Operator*; [Kato 1972](https://doi.org/10.1007/bf02760233), *Schrödinger operators with singular potentials*; [Jensen & Kato 1979](https://doi.org/10.1215/s0012-7094-79-04631-3), *Spectral properties of Schrödinger operators and time-decay of the wave functions*


### Logarithmic Derivative Bounds, Darboux Factorization, and Spectral Gap in 1D

`PaperLib.Analysis.WholeSpaceSchrodinger.SpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WholeSpaceSchrodinger/SpectralGap.lean) · 12 public theorems · 0 definitions · 965 lines

Spectral gap and ground-state factorization theory for normalized positive principal eigenpairs `(lam, φ)` of the one-dimensional whole-line Schrödinger operator `φ ↦ φ'' + q φ` on `ℝ`:

1. **Logarithmic derivative bound & eigenfunction regularity**: `IsPrincipalEigenpair1D.exists_abs_deriv_le_mul` proves that whenever `q ∈ C(ℝ, ℝ)` tends to `q_inf < lam` at `±∞`, the logarithmic derivative `φ' / φ` is uniformly bounded on `ℝ`. As corollaries we obtain `L²` integrability and positivity (`IsPrincipalEigenpair1D.sq_integrable`, `IsPrincipalEigenpair1D.integral_sq_pos`) as well as `L¹`, `L²`, and vanishing-at-infinity estimates for `φ'` (`IsPrincipalEigenpair1D.deriv_integrable`, `IsPrincipalEigenpair1D.deriv_sq_integrable`, `IsPrincipalEigenpair1D.deriv_tendsto_atTop`, `IsPrincipalEigenpair1D.deriv_tendsto_atBot`).
2. **One-dimensional `H¹` vanishing and Agmon inequality**: `tendsto_zero_of_sq_integrable_of_deriv_sq_integrable` proves that any differentiable `w` with `w, w' ∈ L²(ℝ)` vanishes at `±∞`, and `sq_le_two_mul_sqrt_integral_sq_mul_sqrt_integral_deriv_sq` gives the pointwise Agmon bound `w(x)² ≤ 2 √(∫ w²) √(∫ w'²)`.
3. **Global Darboux / ground-state factorization**: `schrodinger_darboux_identity` establishes the exact identity `∫ (w'² - (q - lam) w²) = ∫ (w' - (φ'/φ) w)²` for every `w` with `w, w' ∈ L²(ℝ)`.
4. **Strict spectral gap on `φ^⊥` & Pöschl–Teller witness**: `exists_spectralGap_of_isPrincipalEigenpair1D` proves the coercive spectral gap `γ ∫ w² ≤ ∫ (w'² - (q - lam) w²)` for all `w` orthogonal to `φ` in `L²(ℝ)`, and `poschlTeller_exists_spectralGap` instantiates it on the exact Pöschl–Teller eigenpair.

**Main declarations**

- `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.exists_abs_deriv_le_mul`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.sq_integrable`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.integral_sq_pos`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.deriv_integrable`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.deriv_sq_integrable`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.deriv_tendsto_atTop`, `WholeSpaceSchrodinger.IsPrincipalEigenpair1D.deriv_tendsto_atBot`, `WholeSpaceSchrodinger.tendsto_zero_of_sq_integrable_of_deriv_sq_integrable`, `WholeSpaceSchrodinger.sq_le_two_mul_sqrt_integral_sq_mul_sqrt_integral_deriv_sq`, `WholeSpaceSchrodinger.schrodinger_darboux_identity`, `WholeSpaceSchrodinger.exists_spectralGap_of_isPrincipalEigenpair1D`, `WholeSpaceSchrodinger.poschlTeller_exists_spectralGap`

**Sources**: [Agmon 1983](https://doi.org/10.1515/9781400853076), *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Hislop & Sigal 1996](https://doi.org/10.1007/978-1-4612-0741-2), *Introduction to Spectral Theory*; [Bañuelos & Méndez-Hernández 2000](https://doi.org/10.1006/jfan.2000.3611), *Sharp Inequalities for Heat Kernels of Schrödinger Operators and Applications to Spectral Gaps*; [Simon 1982](https://doi.org/10.1090/s0273-0979-1982-15041-8), *Schrödinger semigroups*; [Li & Yau 1986](https://doi.org/10.1007/bf02399203), *On the parabolic kernel of the Schrödinger operator*


