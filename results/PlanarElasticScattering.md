# Planar Elastic Scattering

Area `PaperLib.Analysis.PlanarElasticScattering` of DeepMind's PaperLib: 22 modules, 1,083 public theorems, 175 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticRegularity/Helmholtz` | 29 | Analytic Regularity for the Planar Helmholtz and Weak Poisson Equations |
| `AnalyticRegularity/Navier` | 7 | Petrowsky Analytic Regularity and Unique Continuation for Weak Planar Navier–Lamé Solutions |
| `AnalyticRegularity/WeberMeanValue` | 22 | Weber and Biharmonic Mean-Value Identities in the Plane |
| `BettiKupradze` | 86 | Betti Elastodynamic Reciprocity, Poynting Flux, and Kupradze Radiation Theory |
| `CauchyKowalewski` | 22 | Cauchy–Kowalewski Theorem for the Planar Lamé–Navier System |
| `CircularScattering/Basic` | 43 | Polar Modal Boundary Matrices and Multipole Evaluation on Circles |
| `CircularScattering/Unitarity` | 27 | Modal Wronskian Identities, Determinant Nonvanishing, and S-Matrix Unitarity |
| `CylindricalWave/Multipole` | 21 | Cylindrical Multipole Potentials and the Two-Dimensional Helmholtz Equation |
| `CylindricalWave/WeberBessel` | 61 | Cylindrical Weber–Bessel and Hankel Wavefunctions, Recurrences, and Bessel's ODE |
| `CylindricalWave/Wronskian` | 14 | Small-Argument Asymptotics, Lommel Wronskians, and Nonvanishing of Hankel Functions |
| `GunterCalculus` | 127 | Tangential Günter Calculus and Closed-Curve Integration by Parts |
| `HelmholtzDecomposition` | 98 | Planar Helmholtz–Lamé–Clebsch Potential Decomposition and Monochromatic Plane Waves |
| `HerglotzRange` | 28 | Range Characterization of the 2D Scalar Herglotz Adjoint Operator |
| `HerglotzWave` | 64 | Planar Elastic Herglotz Wave Functions and Injectivity |
| `KupradzeTensor` | 76 | Two-Dimensional Helmholtz and Kupradze Fundamental Tensors |
| `LameOperator/Constitutive` | 91 | Isotropic Planar Hooke Constitutive Algebra, Strain Energy, and Compliance Inversion |
| `LameOperator/Differential` | 76 | Planar Partial Derivatives, Linearized Strain, Cauchy Stress, and the Lamé–Navier System |
| `LameOperator/Symbol` | 34 | Kelvin–Christoffel Principal Symbol and Legendre–Hadamard Strong Ellipticity |
| `RellichLemma/BesselODE` | 10 | 1D Bessel ODE Rellich Lyapunov Uniqueness and Radial Flux Conservation |
| `RellichLemma/Kupradze` | 35 | Vector Kupradze–Rellich Uniqueness and Far-Field Pattern Theory |
| `RellichLemma/Scalar` | 29 | Scalar 2D Helmholtz Rellich Lemma and Entire Sommerfeld Uniqueness |
| `RigidCovariance` | 83 | Rigid-Motion Equivariance, Weak Navier–Lamé Equations, and Reflection Diagonalization |

### Analytic Regularity for the Planar Helmholtz and Weak Poisson Equations

`PaperLib.Analysis.PlanarElasticScattering.AnalyticRegularity.Helmholtz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/AnalyticRegularity/Helmholtz.lean) · 29 public theorems · 10 definitions · 714 lines

standard Lean axioms Petrowsky interior real-analyticity and unique continuation for weak solutions of the planar Helmholtz equation `Δ u + c • u = 0` on open subsets `Ω ⊆ EuclideanSpace ℝ (Fin 2)`:

- Bridge between `Laplacian.laplacian` (`Δ`) and `Elasticity.planarScalarLaplacian`.
- Weak Helmholtz predicate `Elasticity.IsWeakHelmholtzOn` with full algebraic, congruence, restriction, continuous linear map, and classical-to-weak API.
- 3D harmonic lift `Elasticity.helmholtzLiftFactor` (`u(x) ↦ g(t) • u(x)` on `Ω × ℝ`), Petrowsky interior real-analyticity (`IsWeakHelmholtzOn.exists_analyticOnNhd_ae_eq`, `IsWeakHelmholtzOn.analyticOnNhd`), unique continuation (`IsWeakHelmholtzOn.ae_eq_zero_of_isPreconnected_of_ae_eq_zero_ball`), and weak Poisson / biharmonic slice analyticity (`analyticOnNhd_of_weak_laplacian_eq_harmonic`).
- Positive and negative non-vacuity witnesses (`isWeakHelmholtzOn_cos_coord_zero`, `not_isWeakHelmholtzOn_const_one`).

**Main declarations**

- `Elasticity.laplacian_eq_planarScalarLaplacian`, `Elasticity.planarScalarLaplacian_ofReal_eq_laplacian`, `Elasticity.planarScalarLaplacian_testFunction_eq_laplacian`
- `Elasticity.IsWeakHelmholtzOn`, `Elasticity.isWeakHelmholtzOn_iff`, `Elasticity.IsWeakHelmholtzOn.of_contDiffOn`, `Elasticity.isWeakHelmholtzOn_zero_iff_weaklyHarmonicOn`
- `Elasticity.helmholtzLiftFactor`, `Elasticity.contDiff_helmholtzLiftFactor`, `Elasticity.deriv_deriv_helmholtzLiftFactor`
- `Elasticity.IsWeakHelmholtzOn.exists_analyticOnNhd_ae_eq`, `Elasticity.IsWeakHelmholtzOn.analyticOnNhd`, `Elasticity.IsWeakHelmholtzOn.ae_eq_zero_of_isPreconnected_of_ae_eq_zero_ball`, `Elasticity.analyticOnNhd_of_weak_laplacian_eq_harmonic`
- `Elasticity.isWeakHelmholtzOn_cos_coord_zero`, `Elasticity.not_isWeakHelmholtzOn_const_one`

**Literature-linked results**

- *theorem, exact match* — Petrowsky interior real-analyticity and unique continuation for weak solutions of Δ u + c u = 0 in the plane. (29 declarations; Morrey & Nirenberg 1957; Garofalo & Lin 1987; Calderon 1958)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Morrey & Nirenberg 1957](https://doi.org/10.1002/cpa.3160100204), *On the analyticity of the solutions of linear elliptic systems of partial differential equations*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*; [Garofalo & Lin 1987](https://doi.org/10.1002/cpa.3160400305), *Unique continuation for elliptic operators: A geometric-variational approach*; [Calderon 1958](https://doi.org/10.2307/2372819), *Uniqueness in the Cauchy Problem for Partial Differential Equations*


### Petrowsky Analytic Regularity and Unique Continuation for Weak Planar Navier–Lamé Solutions

`PaperLib.Analysis.PlanarElasticScattering.AnalyticRegularity.Navier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/AnalyticRegularity/Navier.lean) · 7 public theorems · 3 definitions · 1,096 lines

Unconditional (under standard Lean axioms) interior real-analyticity and unique continuation for distributional solutions of the constant-coefficient planar Navier–Lamé system `L_{λ,μ} u + c u = 0` on open subsets `Ω ⊆ EuclideanSpace ℝ (Fin 2)` under strong ellipticity (`IsPlanarStronglyElliptic lam mu`, i.e. `0 < μ` and `0 < λ + 2 μ`):

- Smooth mollification of weak Navier–Lamé solutions via normalized shrinking bumps, yielding smooth classical solutions on interior balls converging in `L¹` and almost everywhere.
- Unconditional local real-analyticity across all parameter regimes: `λ + μ = 0` (reduction to componentwise `IsWeakHelmholtzOn`), `c = 0` (biharmonic two-radius disk mean-value inversion and weak Poisson slice lift `analyticOnNhd_of_weak_laplacian_eq_harmonic`), and `c ≠ 0 ∧ λ + μ ≠ 0` (Helmholtz–Lamé splitting and two-radius Weber disk mean-value inversion).
- Global gluing to an analytic classical representative, continuous regularity, unique continuation on preconnected open sets, and constant-density `IsWeakKupradzeOn` specializations.

**Main declarations**

- `Elasticity.IsWeakConstNavierEqOn.exists_analyticOnNhd_ae_eq`, `Elasticity.IsWeakConstNavierEqOn.analyticOnNhd`, `Elasticity.IsWeakConstNavierEqOn.ae_eq_zero_of_isPreconnected_of_ae_eq_zero_ball`, `Elasticity.IsWeakConstNavierEqOn.eqOn_zero_of_isPreconnected_of_eqOn_zero_ball`
- `Elasticity.IsWeakKupradzeOn.exists_analyticOnNhd_ae_eq`, `Elasticity.IsWeakKupradzeOn.analyticOnNhd`, `Elasticity.IsWeakKupradzeOn.eqOn_zero_of_isPreconnected_of_eqOn_zero_ball`

**Literature-linked results**

- *theorem, exact match* — Interior real-analyticity and unique continuation for distributional solutions of the planar Navier-Lamé system L_{λ,μ} u + c u = 0. (7 declarations; Morrey & Nirenberg 1957; Agmon, Douglis & Nirenberg 1964; Calderon 1958)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Morrey & Nirenberg 1957](https://doi.org/10.1002/cpa.3160100204), *On the analyticity of the solutions of linear elliptic systems of partial differential equations*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Calderon 1958](https://doi.org/10.2307/2372819), *Uniqueness in the Cauchy Problem for Partial Differential Equations*


### Weber and Biharmonic Mean-Value Identities in the Plane

`PaperLib.Analysis.PlanarElasticScattering.AnalyticRegularity.WeberMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/AnalyticRegularity/WeberMeanValue.lean) · 22 public theorems · 5 definitions · 919 lines

Under standard Lean axioms, power-series coefficients and circle/disk mean-value identities for planar Helmholtz and biharmonic functions on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Elasticity.weberCircleCoeff`, `Elasticity.weberDiskCoeff`, `Elasticity.summable_weberCircleCoeff`, `Elasticity.summable_weberDiskCoeff`, `Elasticity.contDiff_weberCircleCoeff`, `Elasticity.weberCircleCoeff_pos`, `Elasticity.deriv_mul_deriv_weberCircleCoeff`, `Elasticity.integral_mul_weberCircleCoeff`, `Elasticity.weberDiskCoeff_sub_quad_bound`, `Elasticity.exists_radius_weberDiskCoeff_det_ne_zero`
- `Elasticity.circleAvg`, `Elasticity.circleAvg_zero`, `Elasticity.setAverage_ball_eq_integral_circleAvg`, `Elasticity.circleAvg_eq_weberCircleCoeff_smul`, `Elasticity.setAverage_ball_eq_weberDiskCoeff_smul`, `Elasticity.circleAvg_biharmonic`, `Elasticity.setAverage_ball_biharmonic`

**Literature-linked results**

- *theorem, exact match* — Exact circle and disk mean-value identities for planar Helmholtz and biharmonic functions. (22 declarations; Weber 1869; Morrey & Nirenberg 1957)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*; [Morrey & Nirenberg 1957](https://doi.org/10.1002/cpa.3160100204), *On the analyticity of the solutions of linear elliptic systems of partial differential equations*


### Betti Elastodynamic Reciprocity, Poynting Flux, and Kupradze Radiation Theory

`PaperLib.Analysis.PlanarElasticScattering.BettiKupradze` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/BettiKupradze.lean) · 86 public theorems · 12 definitions · 1,105 lines

Flags: 1 formalization caveat

Pointwise Betti–Green differential identities, monochromatic Poynting energy-flux conservation, longitudinal–transverse radiation impedance projectors, Sommerfeld–Kupradze radiation conditions, Rellich–Kupradze boundary norm splitting, and local optical power balance on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `Elasticity.planarBilinDot`, `Elasticity.bettiCurrentBilin`, `Elasticity.bettiCurrentSesq`, `Elasticity.elasticPowerFlux`, `Elasticity.elasticPoyntingVec`, `Elasticity.planarRealDiv`: complex-bilinear dot pairing, Betti currents, outward elastic power flux, Poynting vector, and real planar divergence.
- `Elasticity.planarBilinDot_bettiCurrentBilin_real`, `Elasticity.planarBilinDot_bettiCurrentSesq_real`, `Elasticity.inner_elasticPoyntingVec_eq_elasticPowerFlux`, `Elasticity.first_betti_identity`, `Elasticity.planarDiv_bettiCurrentSesq`, `Elasticity.planarDiv_bettiCurrentBilin`, `Elasticity.planarDiv_bettiCurrentBilin_eq_zero_of_kupradzeNavierOp`, `Elasticity.planarDiv_bettiCurrentSesq_eq_zero_of_kupradzeNavierOp`, `Elasticity.planarRealDiv_elasticPoyntingVec_eq_zero_of_kupradzeNavierOp`: normal contractions, pointwise first and second Betti–Green identities, and monochromatic flux conservation.
- `Elasticity.longitudinalProj`, `Elasticity.transverseProj`, `Elasticity.radiationImpedanceOp`, `Elasticity.kupradzeTractionResidual`, `Elasticity.radialDerivVec`, `Elasticity.IsKupradzeRadiating`, `Elasticity.isKupradzeRadiating_zero`, `Elasticity.isKupradzeRadiating_of_eq_zero_of_lt_norm`, `Elasticity.exists_ne_zero_isKupradzeRadiating`, `Elasticity.not_isKupradzeRadiating_const`: longitudinal/transverse projections, radiation impedance, outgoing Kupradze residual, radial derivative, and Sommerfeld–Kupradze radiation condition with non-vacuity witnesses.
- `Elasticity.rellich_kupradze_norm_identity`, `Elasticity.eq_zero_and_conormalTraction_eq_zero_of_powerFlux_nonpos`, `Elasticity.elasticPowerFlux_add_eq_neg_im_cross`: exact Rellich–Kupradze boundary norm identity, Rellich boundary uniqueness, and local optical power balance.

**Literature-linked results**

- *theorem, exact match* — Pointwise Betti-Green reciprocity identities, monochromatic Poynting flux conservation, and Rellich-Kupradze boundary norm splitting. (86 declarations; Alves 2002; Hähner 1993; Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Kirsch & Grinberg 2007](https://doi.org/10.1093/acprof:oso/9780199213535.001.0001), *The Factorization Method for Inverse Problems*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*; [Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006](https://doi.org/10.1088/0266-5611/23/1/002), *The factorization method in inverse elastic scattering from penetrable bodies*


### Cauchy–Kowalewski Theorem for the Planar Lamé–Navier System

`PaperLib.Analysis.PlanarElasticScattering.CauchyKowalewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CauchyKowalewski.lean) · 22 public theorems · 14 definitions · 1,318 lines

Unconditional proof under standard Lean axioms of the local real-analytic Cauchy–Kowalewski theorem along a straight line `{x | x 1 = x₀ 1}` for `L_{λ,μ} u + c u = f` on `EuclideanSpace ℝ (Fin 2)` with values in `EuclideanSpace ℂ (Fin 2)`. Under strong ellipticity (`IsPlanarStronglyElliptic lam mu`, i.e. `0 < μ` and `0 < λ + 2 μ`), explicit bivariate power series recursion and an exact binomial majorant yield existence, Holmgren-type real-analytic uniqueness, and sharp counterexamples.

**Main declarations**

- Operator API: `planarPartial_comp_add_left`, `lameNavierOp_comp_add_left`, `conormalTraction_comp_add_left`, `analyticOnNhd_planarPartial`, `analyticOnNhd_lameNavierOp`, `conormalTraction_add`, `conormalTraction_sub`, `lameNavierOp_add`, `lameNavierOp_sub`, `conormalTraction_planarBasis_one_eq_zero_iff`, `conormalTraction_planarBasis_one_eq_iff`.
- Existence & uniqueness: `exists_analytic_cauchyKowalewski_zeroData`, `exists_analytic_cauchyKowalewski_zeroData_at`, `exists_analytic_cauchyKowalewski`, `exists_analytic_cauchyKowalewski_at`, `eqOn_of_cauchyKowalewski_analytic`, `eqOn_of_cauchyKowalewski_analytic_traction`, `eqOn_of_cauchyKowalewski_analytic_at`, `eqOn_of_cauchyKowalewski_analytic_traction_at`.
- Witnesses: `cauchyKowalewski_quadratic_witness`, `exists_nonzero_cauchyKowalewski_zero_mu`, `exists_nonzero_cauchyKowalewski_zero_pWaveModulus`.

**Literature-linked results**

- *theorem, exact match* — Local real-analytic Cauchy-Kowalewski existence and uniqueness along straight lines for the planar Lamé-Navier system under strong ellipticity. (22 declarations; Nirenberg 1972; Morrey & Nirenberg 1957; Calderon 1958)

**Sources**: [Folland 1976](https://doi.org/10.1515/9780691213033), *Introduction to Partial Differential Equations*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Nirenberg 1972](https://doi.org/10.4310/jdg/1214430643), *An abstract form of the nonlinear Cauchy-Kowalewski theorem*; [Morrey & Nirenberg 1957](https://doi.org/10.1002/cpa.3160100204), *On the analyticity of the solutions of linear elliptic systems of partial differential equations*; [Calderon 1958](https://doi.org/10.2307/2372819), *Uniqueness in the Cauchy Problem for Partial Differential Equations*


### Polar Modal Boundary Matrices and Multipole Evaluation on Circles

`PaperLib.Analysis.PlanarElasticScattering.CircularScattering.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CircularScattering/Basic.lean) · 43 public theorems · 15 definitions · 715 lines

Polar orthonormal frame `(r̂(θ), θ̂(θ))`, diagonal parity involution `Σ_3 = diag(1, -1)`, `2 × 2` modal radial–tangential boundary displacement and traction matrices `D_n` and `T_n` (regular `J_n`, outgoing `H_n^{(1)}`, and incoming `H_n^{(2)}`), rigid and cavity modal scattering and transition matrices on a circle of radius `a > 0`, and exact polar multipole displacement and conormal traction evaluations at `x = a • r̂(θ)`.

**Main declarations**

- `Elasticity.polarRadialVec`, `Elasticity.polarTangentialVec`, `Elasticity.parityDiagMat`: polar orthonormal frame on `EuclideanSpace ℝ (Fin 2)` and parity involution `Σ_3 = diag(1, -1)`.
- `Elasticity.modalDispMatrix`, `Elasticity.modalDispReg`, `Elasticity.modalDispOut`, `Elasticity.modalDispIn`, `Elasticity.modalTractionMatrix`, `Elasticity.modalTractionReg`, `Elasticity.modalTractionOut`, `Elasticity.modalTractionIn`: `2 × 2` modal displacement and traction matrices on `|x| = a`.
- `Elasticity.rigidModalSMatrix`, `Elasticity.rigidModalTransitionMatrix`, `Elasticity.cavityModalSMatrix`, `Elasticity.cavityModalTransitionMatrix`: `2 × 2` modal elastic scattering and transition matrices.
- `Elasticity.planarBilinDot_polarRadialVec_helmholtzClebsch_multipole`, `Elasticity.planarBilinDot_polarTangentialVec_helmholtzClebsch_multipole`, `Elasticity.planarBilinDot_polarRadialVec_conormalTraction_multipole`, `Elasticity.planarBilinDot_polarTangentialVec_conormalTraction_multipole`: exact polar multipole displacement and conormal traction evaluations at `x = a • polarRadialVec θ`.

**Literature-linked results**

- *theorem, exact match* — Algebraic symmetry, boundary multipole evaluation, and parity identities for circular elastodynamic modal matrices. (43 declarations; Alves 2002; Hähner 1993)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*


### Modal Wronskian Identities, Determinant Nonvanishing, and S-Matrix Unitarity

`PaperLib.Analysis.PlanarElasticScattering.CircularScattering.Unitarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CircularScattering/Unitarity.lean) · 27 public theorems · 0 definitions · 616 lines

Parity conjugation, regular–outgoing/incoming decompositions, modal Betti–Wronskian symplectic identities, unconditional nonvanishing of rigid and cavity circular scattering determinants for all `n ∈ ℤ`, unique exterior modal solvability, unitarity and parity-reciprocity symmetry of the `2 × 2` modal elastic scattering matrices, and the modal optical theorem.

**Main declarations**

- `Elasticity.modalDispIn_eq_parity_star`, `Elasticity.modalTractionIn_eq_parity_star`, `Elasticity.modalDispReg_eq_half_add`, `Elasticity.modalTractionReg_eq_half_add`, `Elasticity.conjTranspose_modalDispOut_mul_modalTractionOut_sub`, `Elasticity.conjTranspose_modalDispIn_mul_modalTractionIn_sub`, `Elasticity.conjTranspose_modalDispIn_mul_modalTractionOut_sub`: parity conjugation, regular decomposition, and modal Betti–Wronskian symplectic identities.
- `Elasticity.isUnit_modalDispOut`, `Elasticity.det_modalDispOut_ne_zero`, `Elasticity.isUnit_modalTractionOut`, `Elasticity.det_modalTractionOut_ne_zero`, `Elasticity.rigid_modal_scattered_spec`, `Elasticity.existsUnique_rigid_modal_scattered`, `Elasticity.cavity_modal_scattered_spec`, `Elasticity.existsUnique_cavity_modal_scattered`: unconditional determinant nonvanishing and unique exterior modal solvability.
- `Elasticity.rigidModalTransitionMatrix_eq_half_sub_one`, `Elasticity.cavityModalTransitionMatrix_eq_half_sub_one`, `Elasticity.conjTranspose_mul_rigidModalSMatrix`, `Elasticity.rigidModalSMatrix_mul_conjTranspose`, `Elasticity.conjTranspose_mul_cavityModalSMatrix`, `Elasticity.cavityModalSMatrix_mul_conjTranspose`, `Elasticity.parity_star_mul_rigidModalSMatrix`, `Elasticity.transpose_rigidModalSMatrix`, `Elasticity.parity_star_mul_cavityModalSMatrix`, `Elasticity.transpose_cavityModalSMatrix`, `Elasticity.conjTranspose_mul_rigidModalTransitionMatrix`, `Elasticity.conjTranspose_mul_cavityModalTransitionMatrix`: S-matrix unitarity, parity reciprocity, and modal optical theorems.

**Literature-linked results**

- *theorem, exact match* — Nonvanishing of rigid and cavity circular scattering determinants for all modes n ∈ ℤ, unique exterior modal solvability, and S-matrix unitarity. (27 declarations; Alves 2002; Hähner 1993; Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*; [Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006](https://doi.org/10.1088/0266-5611/23/1/002), *The factorization method in inverse elastic scattering from penetrable bodies*


### Cylindrical Multipole Potentials and the Two-Dimensional Helmholtz Equation

`PaperLib.Analysis.PlanarElasticScattering.CylindricalWave.Multipole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CylindricalWave/Multipole.lean) · 21 public theorems · 6 definitions · 502 lines

Flags: 1 formalization caveat

Unit polar phasors `Elasticity.polarPhasor`, general cylindrical multipole potentials `Elasticity.cylindricalMultipole`, regular and outgoing Helmholtz multipoles `Elasticity.regularHelmholtzMultipole` and `Elasticity.outgoingHelmholtzMultipole`, their explicit radial-tangential Fréchet derivatives, `C^∞` smoothness, and the two-dimensional Helmholtz equation on `EuclideanSpace ℝ (Fin 2) \ {0}`.

**Main declarations**

- `Elasticity.polarPhasor`, `Elasticity.cylindricalMultipole`, `Elasticity.regularHelmholtzMultipole`, `Elasticity.outgoingHelmholtzMultipole`: polar phasor and cylindrical multipole potentials on `EuclideanSpace ℝ (Fin 2)`.
- `Elasticity.norm_polarPhasor`, `Elasticity.polarPhasor_ne_zero`, `Elasticity.star_polarPhasor`, `Elasticity.hasFDerivAt_cylindricalMultipole`, `Elasticity.fderiv_cylindricalMultipole_apply`, `Elasticity.contDiffAt_cylindricalMultipole`: modulus, conjugation, Fréchet derivatives, and `C^m` smoothness on `ℝ^2 \ {0}`.
- `Elasticity.second_partials_cylindricalMultipole_add_sq_eq_zero`, `Elasticity.laplacian_cylindricalMultipole_add_sq_eq_zero`, `Elasticity.contDiffAt_regularHelmholtzMultipole`, `Elasticity.second_partials_regularHelmholtzMultipole_add_sq_eq_zero`, `Elasticity.laplacian_regularHelmholtzMultipole_add_sq_eq_zero`, `Elasticity.contDiffAt_outgoingHelmholtzMultipole`, `Elasticity.second_partials_outgoingHelmholtzMultipole_add_sq_eq_zero`, `Elasticity.laplacian_outgoingHelmholtzMultipole_add_sq_eq_zero`: coordinate second-partial and Laplacian (`Δ`) forms of the 2D Helmholtz equation.

**Literature-linked results**

- *theorem, exact match* — Smoothness, Helmholtz PDE verification, and Sommerfeld radiation properties of 2D cylindrical multipole potentials. (21 declarations; Weber 1869; Kato 1959)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*; [Kato 1959](https://doi.org/10.1002/cpa.3160120302), *Growth properties of solutions of the reduced wave equation with a variable coefficient*


### Cylindrical Weber–Bessel and Hankel Wavefunctions, Recurrences, and Bessel's ODE

`PaperLib.Analysis.PlanarElasticScattering.CylindricalWave.WeberBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CylindricalWave/WeberBessel.lean) · 61 public theorems · 8 definitions · 876 lines

Flags: 1 formalization caveat

Neumann's integer-order Weber–Bessel function `Real.besselYInt` and cylindrical Hankel functions `Complex.hankelH1Int` and `Complex.hankelH2Int`, together with their harmonic-factorial series summability, `C^∞` smoothness on `(0, ∞)`, reflection symmetries, contiguous derivative and three-term recurrences, and Bessel's differential equation.

**Main declarations**

- `Real.besselYSeriesNat`, `Real.besselYSingularNat`, `Real.besselYNat`, `Real.besselYInt`, `Complex.hankelH1Int`, `Complex.hankelH2Int`: Weber–Bessel and cylindrical Hankel functions.
- `Real.summable_besselYSeriesNat`, `Real.hasSum_besselYSeriesNat`, `Real.contDiff_besselYSeriesNat`, `Real.contDiffAt_besselYNat`, `Real.contDiffAt_besselYInt`, `Complex.contDiffAt_hankelH1Int`, `Complex.contDiffAt_hankelH2Int`: series summability and `C^∞` smoothness on `ℝ` and `(0, ∞)`.
- `Real.hasDerivAt_besselYInt_zero`, `Real.hasDerivAt_besselYInt_sub_div`, `Real.hasDerivAt_besselYInt`, `Real.deriv_besselYInt_eq_sub_div`, `Real.besselYInt_sub_one_add`, `Complex.hasDerivAt_hankelH1Int_sub_div`, `Complex.hasDerivAt_hankelH1Int`, `Complex.deriv_hankelH1Int_eq_sub_div`, `Complex.hankelH1Int_sub_one_add`, `Complex.hasDerivAt_hankelH2Int_sub_div`, `Complex.hasDerivAt_hankelH2Int`, `Complex.deriv_hankelH2Int_eq_sub_div`, `Complex.hankelH2Int_sub_one_add`: contiguous recurrences.
- `Real.sq_mul_deriv_deriv_besselYInt_add`, `Complex.sq_mul_deriv_deriv_hankelH1Int_add`, `Complex.sq_mul_deriv_deriv_hankelH2Int_add`: Bessel's differential equation on `(0, ∞)`.

**Literature-linked results**

- *theorem, exact match* — Harmonic-factorial series summability, C^∞ smoothness on (0, ∞), three-term recurrences, and Bessel ODE verification for Y_n and H_n^{(1,2)}. (61 declarations; Weber 1869)

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*


### Small-Argument Asymptotics, Lommel Wronskians, and Nonvanishing of Hankel Functions

`PaperLib.Analysis.PlanarElasticScattering.CylindricalWave.Wronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/CylindricalWave/Wronskian.lean) · 14 public theorems · 0 definitions · 342 lines

Small-argument logarithmic and pole asymptotics of Neumann's integer-order Weber–Bessel function `Real.besselYInt`, Lommel's Wronskian identities for `(J_n, Y_n)`, `(J_n, H_n^{(1)})`, and `(H_n^{(1)}, H_n^{(2)})`, Hermitian Wronskian imaginary parts, and unconditional strict nonvanishing of `Complex.hankelH1Int`, `Complex.hankelH2Int`, and their derivatives on `(0, ∞)`.

**Main declarations**

- `Real.tendsto_besselYInt_zero_sub_log`, `Real.tendsto_pow_mul_besselYInt_natCast`: small-argument logarithmic (`n = 0`) and pole (`m ≥ 1`) asymptotics as `x → 0⁺`.
- `Real.wronskian_besselJ_besselYInt`, `Real.besselJ_add_one_mul_besselYInt_sub`, `Complex.wronskian_besselJ_hankelH1Int`, `Complex.wronskian_hankelH1Int_hankelH2Int`: Lommel Wronskian identities on `(0, ∞)`.
- `Complex.im_star_hankelH1Int_mul_deriv`, `Complex.im_star_hankelH2Int_mul_deriv`, `Complex.hankelH1Int_ne_zero`, `Complex.norm_hankelH1Int_pos`, `Complex.deriv_hankelH1Int_ne_zero`, `Complex.norm_deriv_hankelH1Int_pos`, `Complex.hankelH2Int_ne_zero`, `Complex.deriv_hankelH2Int_ne_zero`: Hermitian Wronskian pairings and strict nonvanishing on `(0, ∞)`.

**Literature-linked results**

- *theorem, exact match* — Small-argument logarithmic/pole asymptotics of Y_n, Lommel Wronskian identities for (J_n, Y_n) and Hankel pairs, and nonvanishing of H_n^{(1,2)} on (0, ∞). (14 declarations; Weber 1869; Kato 1959)

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*; [Kato 1959](https://doi.org/10.1002/cpa.3160120302), *Growth properties of solutions of the reduced wave equation with a variable coefficient*


### Tangential Günter Calculus and Closed-Curve Integration by Parts

`PaperLib.Analysis.PlanarElasticScattering.GunterCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/GunterCalculus.lean) · 127 public theorems · 11 definitions · 1,302 lines

Skew-symmetric planar Günter matrix `A = [[0, -1], [1, 0]]`, scalar/vector normal and tangential derivatives, the planar Günter boundary operator `M u`, matrix-valued column differential operators, the gradient–Hessian commutator, and closed-curve periodic integration by parts on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `Elasticity.gunterMatrix`, `Elasticity.normalDerivScalar`, `Elasticity.tangentialDerivScalar`, `Elasticity.normalDerivVec`, `Elasticity.tangentialDerivVec`: skew-symmetric Günter rotation matrix and scalar/vector normal and tangential directional derivatives.
- `Elasticity.gunterOp`, `Elasticity.gunterOp_eq_normalDeriv_add_cross_curl_sub_normal_div`, `Elasticity.gunterOp_eq_gunterMatrix_mulVec_tangentialDerivVec`, `Elasticity.conormalTraction_eq_gunter_decomp`: planar Günter differential operator, cross-curl form, tangential-derivative factorization `M u = A (du/ds)`, and conormal traction splitting.
- `Elasticity.matColDiv`, `Elasticity.matNormalDeriv`, `Elasticity.matTangentialDeriv`, `Elasticity.matGunterOp`, `Elasticity.matConormalTraction`, `Elasticity.normalDerivVec_planarGrad_sub_gunterOp`: matrix differential operators, matrix traction splitting, and the gradient–Hessian commutator `∂_n(∇R) - M(∇R) = (ΔR) n`.
- `Elasticity.intervalIntegral_tangentialDerivScalar_mul_eq_neg`, `Elasticity.intervalIntegral_matGunterOp_transpose_mulVec_eq`, `Elasticity.exists_closedCurve_gunter_ibp_witness`: closed-curve periodic integration by parts for scalar fields and Günter matrix operators along `C^1` closed contours with nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Gradient-Hessian commutator identities and closed-curve periodic integration by parts for planar Günter operators. (127 declarations; Alves 2002; Hähner 1993)

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*


### Planar Helmholtz–Lamé–Clebsch Potential Decomposition and Monochromatic Plane Waves

`PaperLib.Analysis.PlanarElasticScattering.HelmholtzDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/HelmholtzDecomposition.lean) · 98 public theorems · 14 definitions · 1,079 lines

Scalar-potential duality, Hodge–Laplace identities, dispersion hierarchy, complete Helmholtz–Lamé–Clebsch equivalence, and monochromatic longitudinal and shear plane-wave modes on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `Elasticity.planarRotGrad`, `Elasticity.planarCurl`, `Elasticity.helmholtzClebschField`, `Elasticity.pWaveSpeed`, `Elasticity.pWaveNumber`, `Elasticity.sWaveSpeed`, `Elasticity.sWaveNumber`: potentials, speeds, and wavenumbers.
- `Elasticity.planarVecLaplacian_eq_grad_div_sub_rotGrad_curl`, `Elasticity.lameNavierOp_eq_grad_div_sub_rotGrad_curl`, `Elasticity.pWaveNumber_lt_sWaveNumber_iff`: Hodge–Laplace and dispersion hierarchy.
- `Elasticity.compressionalPotential`, `Elasticity.shearPotential`, `Elasticity.kupradzeNavierOp_helmholtzClebschField`, `Elasticity.kupradzeNavierOp_helmholtzClebschField_eq_zero_on`, `Elasticity.eq_helmholtzClebschField_potentials_on`, `Elasticity.helmholtz_compressionalPotential_on`, `Elasticity.helmholtz_shearPotential_on`, `Elasticity.eq_potentials_of_helmholtzClebschField_on`: complete planar Helmholtz–Lamé–Clebsch operator intertwining, converse decomposition, and potential uniqueness on open sets.
- `Elasticity.realToComplexVec`, `Elasticity.longitudinalPlaneWave`, `Elasticity.shearPlaneWave`, `Elasticity.kupradzeNavierOp_longitudinalPlaneWave`, `Elasticity.kupradzeNavierOp_shearPlaneWave`, `Elasticity.conormalTraction_longitudinalPlaneWave`, `Elasticity.conormalTraction_shearPlaneWave`: monochromatic plane waves and exact tractions.

**Literature-linked results**

- *theorem, exact match* — Hodge-Laplace identities, dispersion hierarchy, and complete Helmholtz-Lamé-Clebsch equivalence for time-harmonic planar Navier-Lamé solutions. (98 declarations; Alves 2002; Hähner 1993; Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*; [Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006](https://doi.org/10.1088/0266-5611/23/1/002), *The factorization method in inverse elastic scattering from penetrable bodies*


### Range Characterization of the 2D Scalar Herglotz Adjoint Operator

`PaperLib.Analysis.PlanarElasticScattering.HerglotzRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/HerglotzRange.lean) · 28 public theorems · 6 definitions · 1,465 lines

Kirsch–Grinberg range characterization `z ∈ D ↔ ϕ_z ∈ Range(H_k^*)` for the formal `L²` adjoint of the two-dimensional scalar Herglotz wave operator on bounded regular open domains `D ⊆ ℝ²` with connected complement:

1. **Herglotz adjoint operator & plane-wave test functions**: `Elasticity.planeWaveTest2D`, `Elasticity.scalarHerglotzAdjoint`, continuity in the angle variable, and the Fubini `L²` adjoint pairing identity `Elasticity.integral_conj_scalarHerglotzAdjoint_mul` against `Elasticity.scalarHerglotzWave`.
2. **Rotation-invariant ball average & interior characterization (`z ∈ D → ϕ_z ∈ Range(H_k^*)`)**: `Elasticity.ballBesselAvg2D`, rotational/translational reduction `Elasticity.scalarHerglotzAdjoint_indicator_ball`, positivity of the real part for small radii `Elasticity.ballBesselAvg2D_ne_zero_of_le`, and interior membership `Elasticity.planeWaveTest2D_mem_range_scalarHerglotzAdjoint_of_mem`.
3. **2D Helmholtz volume potential & exterior characterization (`ϕ_z ∈ Range(H_k^*) → z ∈ D`)**: `Elasticity.outgoingHelmholtzFundSol2D`, `Elasticity.helmholtzVolumePotential2D`, exterior `C²` and real-analytic regularity (`Elasticity.contDiffOn_helmholtzVolumePotential2D`, `Elasticity.analyticOnNhd_helmholtzVolumePotential2D`), homogeneous Helmholtz equation on `(closure D)ᶜ` (`Elasticity.helmholtz_helmholtzVolumePotential2D`), Sommerfeld/Rellich far-field decay (`Elasticity.tendsto_sqrt_norm_helmholtzVolumePotential2D_sub_fundSol`), exterior coincidence with the fundamental solution via Rellich's lemma and real-analytic continuation (`Elasticity.helmholtzVolumePotential2D_eq_fundSol_of_ae_eq`), logarithmic singularity blow-up versus uniform `L²` potential boundedness, and the full iff range theorem `Elasticity.planeWaveTest2D_mem_range_scalarHerglotzAdjoint_iff`.
4. **Concrete non-vacuity and sharpness witnesses**: positive interior witness at `0 ∈ B(0, 1)`, negative exterior witness at `(2, 0) ∉ B(0, 1)`, and sharpness witness at `k = 0`.

**Main declarations**

- `Elasticity.planeWaveTest2D`, `Elasticity.scalarHerglotzAdjoint`, `Elasticity.integral_conj_scalarHerglotzAdjoint_mul`: 2D plane-wave test functions, formal Herglotz adjoint operator, and `L²` adjoint duality.
- `Elasticity.ballBesselAvg2D`, `Elasticity.scalarHerglotzAdjoint_indicator_ball`, `Elasticity.ballBesselAvg2D_ne_zero_of_le`, `Elasticity.planeWaveTest2D_mem_range_scalarHerglotzAdjoint_of_mem`: rotation-invariant disk average and interior range inclusion.
- `Elasticity.outgoingHelmholtzFundSol2D`, `Elasticity.helmholtzVolumePotential2D`, `Elasticity.contDiffOn_helmholtzVolumePotential2D`, `Elasticity.analyticOnNhd_helmholtzVolumePotential2D`, `Elasticity.helmholtz_helmholtzVolumePotential2D`, `Elasticity.tendsto_sqrt_norm_helmholtzVolumePotential2D_sub_fundSol`, `Elasticity.helmholtzVolumePotential2D_eq_fundSol_of_ae_eq`, `Elasticity.planeWaveTest2D_mem_range_scalarHerglotzAdjoint_iff`: 2D outgoing Helmholtz volume potential, exterior Rellich/analytic continuation, and the Kirsch–Grinberg iff range theorem.
- `Elasticity.planeWaveTest2D_mem_range_ball_zero_witness`, `Elasticity.planeWaveTest2D_not_mem_range_ball_two_witness`, `Elasticity.planeWaveTest2D_zero_waveNumber_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Kirsch-Grinberg range characterization z ∈ D ↔ ϕ_z ∈ Range(H_k*) on bounded regular planar domains with connected complement. (28 declarations; Kirsch 1998; Colton & Kress 2001)

**Sources**: [Kirsch & Grinberg 2007](https://doi.org/10.1093/acprof:oso/9780199213535.001.0001), *The Factorization Method for Inverse Problems*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kirsch 1998](https://doi.org/10.1088/0266-5611/14/6/009), *Characterization of the shape of a scattering obstacle using the spectral data of the far field operator*; [Colton & Kress 2001](https://doi.org/10.1002/mma.277), *On the denseness of Herglotz wave functions and electromagnetic Herglotz pairs in Sobolev spaces*


### Planar Elastic Herglotz Wave Functions and Injectivity

`PaperLib.Analysis.PlanarElasticScattering.HerglotzWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/HerglotzWave.lean) · 64 public theorems · 7 definitions · 1,335 lines

Theory of 2D scalar and elastic Herglotz wave functions on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`, built from `longitudinalPlaneWave` and `shearPlaneWave` in `HelmholtzDecomposition`:

- Unit-circle frame `unitCircleDir θ = (cos θ, sin θ)`, `unitCircleTan θ = (-sin θ, cos θ)`, and phase prefactor `herglotzPrefactor = exp(-i π / 4)`.
- Scalar Herglotz waves `scalarHerglotzWave k g x = ∫_0^{2π} e^{i k ⟨d(θ), x⟩} g(θ) dθ`: linearity, entire real power series of infinite radius `⊤`, `AnalyticOnNhd`, `ContDiff`, coordinate partial derivatives, and the planar Helmholtz equation `(Δ + k²) v = 0`.
- standard Lean axioms `L¹` Fourier uniqueness on `(0, 2π]` via `span_fourier_closure_eq_top` and dominated convergence on closed sets, yielding unconditional `L¹` ball-injectivity of `scalarHerglotzWave` for `k ≠ 0` without Bessel zeros or Jacobi–Anger expansions.
- Planar elastic Herglotz waves `herglotzWave2D lam mu rho omega gp gs`: explicit integral form, coordinate reduction to `scalarHerglotzWave`, linearity, entire real-analyticity and `C^n` regularity, exact divergence/curl decoupling of `(gp, gs)`, Kupradze–Navier PDE `K_{λ,μ,ρ,ω} u_g = 0`, unique continuation, sharp `iff` ball-injectivity, bundled `L²` operator `herglotzWave2DLp`, and explicit non-vacuity/sharpness witnesses (`k = 0`, `ω = 0`).

**Main declarations**

- `Elasticity.unitCircleDir`, `Elasticity.unitCircleTan`, `Elasticity.norm_unitCircleDir`, `Elasticity.unitCircleDir_periodic`, `Elasticity.herglotzPrefactor`.
- `Elasticity.scalarHerglotzWave`, `Elasticity.scalarHerglotzSeries`, `Elasticity.hasFPowerSeriesOnBall_scalarHerglotzWave`, `Elasticity.analyticOnNhd_scalarHerglotzWave`, `Elasticity.contDiff_scalarHerglotzWave`, `Elasticity.planarPartial_scalarHerglotzWave`, `Elasticity.planarScalarLaplacian_scalarHerglotzWave`, `Elasticity.helmholtz_scalarHerglotzWave`.
- `Elasticity.ae_eq_zero_of_forall_fourier_integral_eq_zero`, `Elasticity.scalarHerglotzWave_eq_zero_of_eqOn_ball`, `Elasticity.ae_eq_zero_of_scalarHerglotzWave_eq_zero`, `Elasticity.scalarHerglotzWave_eqOn_zero_ball_iff`.
- `Elasticity.herglotzWave2D`, `Elasticity.herglotzWave2D_eq_explicit_integral`, `Elasticity.herglotzWave2D_apply`, `Elasticity.analyticOnNhd_herglotzWave2D`, `Elasticity.contDiff_herglotzWave2D`, `Elasticity.planarDiv_herglotzWave2D`, `Elasticity.planarCurl_herglotzWave2D`, `Elasticity.kupradzeNavierOp_herglotzWave2D`, `Elasticity.herglotzWave2D_eq_zero_of_eqOn_ball`, `Elasticity.ae_eq_zero_of_herglotzWave2D_eqOn_zero_ball`, `Elasticity.herglotzWave2D_eqOn_zero_ball_iff`.
- `Elasticity.herglotzWave2DLp`, `Elasticity.eq_of_herglotzWave2DLp_eqOn_ball`, `Elasticity.injective_herglotzWave2DLp`.
- `Elasticity.exists_herglotzWave2D_nonzero_solution`, `Elasticity.exists_herglotzWave2D_shear_nonzero_solution`, `Elasticity.scalarHerglotzWave_zero_waveNumber_not_injective`, `Elasticity.herglotzWave2D_zero_freq_not_injective`.

**Literature-linked results**

- *theorem, exact match* — Helmholtz/Navier-Lamé solvability, Fourier-Bessel modal expansion, and injectivity of 2D scalar and elastic Herglotz wave operators. (64 declarations; Colton & Kress 2001; Alves 2002; Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kirsch & Grinberg 2007](https://doi.org/10.1093/acprof:oso/9780199213535.001.0001), *The Factorization Method for Inverse Problems*; [Colton & Kress 2001](https://doi.org/10.1002/mma.277), *On the denseness of Herglotz wave functions and electromagnetic Herglotz pairs in Sobolev spaces*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006](https://doi.org/10.1088/0266-5611/23/1/002), *The factorization method in inverse elastic scattering from penetrable bodies*


### Two-Dimensional Helmholtz and Kupradze Fundamental Tensors

`PaperLib.Analysis.PlanarElasticScattering.KupradzeTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/KupradzeTensor.lean) · 76 public theorems · 5 definitions · 1,415 lines

Two-dimensional outgoing Helmholtz fundamental solution `γ_k(x, y) = (i / 4) H_0^{(1)}(k ‖x - y‖)`, Kupradze fundamental displacement tensor `E(x, y) = μ⁻¹ γ_{k_s}(x, y) I_2 + (ρ ω^2)⁻¹ ∇_x ∇_x (γ_{k_s}(x, y) - γ_{k_p}(x, y))` for the time-harmonic planar Navier system, its column-wise divergence, conormal traction splitting in Günter form, off-diagonal Navier PDE satisfaction, and second-order Hessian–Günter commutator identities for smooth difference kernels on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Elasticity.planarHessian`, `Elasticity.gunterMatrix_mul_symm_mul_gunterMatrix`: planar Hessian matrix, difference-kernel translation/reflection rules, higher-order Schwarz Laplacian commutators, and skew-rotation conjugation `A H A = H - (tr H) I_2` for symmetric `2 × 2` matrices.
- `Elasticity.helmholtzFundSol`, `Elasticity.helmholtzFundSol_symm`, `Elasticity.contDiffAt_helmholtzFundSol_left`, `Elasticity.planarScalarLaplacian_helmholtzFundSol_add_sq_eq_zero`: 2D outgoing Helmholtz fundamental solution, symmetry, `C^∞` smoothness, and off-diagonal Helmholtz PDE in both variables.
- `Elasticity.kupradzeTensorOfPotentials`, `Elasticity.kupradzeDiffPotential`, `Elasticity.kupradzeTensor`, `Elasticity.kupradzeTensor_symm`, `Elasticity.isSymm_kupradzeTensor`, `Elasticity.contDiffAt_kupradzeTensor_left`: general potential-generated and Hankel Kupradze fundamental tensors, symmetries, and `C^∞` smoothness.
- `Elasticity.matColDiv_kupradzeTensorOfPotentials`, `Elasticity.matConormalTraction_kupradzeTensorOfPotentials`, `Elasticity.kupradzeNavierOp_col_kupradzeTensorOfPotentials`, `Elasticity.matColDiv_kupradzeTensor`, `Elasticity.matConormalTraction_kupradzeTensor`, `Elasticity.matConormalTraction_kupradzeTensor_right`, `Elasticity.kupradzeNavierOp_col_kupradzeTensor`, `Elasticity.gunterMatrix_mul_kupradzeTensor_mul_gunterMatrix`: column-wise divergence, Günter conormal traction decomposition, Navier PDE away from the diagonal, and `A E A` reduction.
- `Elasticity.normalDerivVec_planarGrad_right_sub_gunterOp`, `Elasticity.gunterOp_planarGrad_outer_sub_comm`, `Elasticity.matGunterOp_normalDerivScalar_sub_comm`, `Elasticity.normalDerivVec_planarGrad_left_add_tangentialDerivVec_vecMul`: smooth difference-kernel Günter commutators and Helmholtz/Kupradze instantiations.

**Literature-linked results**

- *theorem, exact match* — Symmetry, off-diagonal Navier-Lamé solvability, singularity structure, and Kupradze radiation condition for the 2D Kupradze tensor. (76 declarations; Alves 2002; Hähner 1993; Weber 1869)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Kirsch & Grinberg 2007](https://doi.org/10.1093/acprof:oso/9780199213535.001.0001), *The Factorization Method for Inverse Problems*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*


### Isotropic Planar Hooke Constitutive Algebra, Strain Energy, and Compliance Inversion

`PaperLib.Analysis.PlanarElasticScattering.LameOperator.Constitutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/LameOperator/Constitutive.lean) · 91 public theorems · 15 definitions · 711 lines

Constitutive algebraic foundations of planar isotropic linear elasticity on `Matrix (Fin 2) (Fin 2) ℂ`:

1. Symmetric, skew-symmetric, and trace-free deviatoric parts (`Elasticity.symPart`, `Elasticity.skewPart`, `Elasticity.devPart`), Frobenius Hermitian inner product and squared norm (`Elasticity.frobeniusInner`, `Elasticity.frobeniusNormSq`), and trace–deviatoric Pythagoras;
2. Planar Hooke constitutive map (`Elasticity.hookeTensor`), elastic moduli (`Elasticity.bulkModulusPlanar`, `Elasticity.pWaveModulus`), strain energy (`Elasticity.strainEnergySesq`, `Elasticity.strainEnergyDensity`), sharp **iff** coercivity (`Elasticity.IsPlanarEnergyCoercive`), strong ellipticity predicate (`Elasticity.IsPlanarStronglyElliptic`), Frobenius bounds, and explicit compliance inversion (`Elasticity.complianceTensor`).

**Main declarations**

- `Elasticity.symPart`, `Elasticity.skewPart`, `Elasticity.devPart`, `Elasticity.frobeniusInner`, `Elasticity.frobeniusNormSq`: `2 × 2` symmetric, skew-symmetric, and trace-free deviatoric parts and Frobenius Hermitian inner product / squared norm.
- `Elasticity.hookeTensor`, `Elasticity.bulkModulusPlanar`, `Elasticity.pWaveModulus`, `Elasticity.strainEnergySesq`, `Elasticity.strainEnergyDensity`, `Elasticity.complianceTensor`, `Elasticity.hookeTensorSymmRestrict`: planar Hooke constitutive map, elastic moduli, sesquilinear/quadratic strain energy, and explicit compliance inverse.
- `Elasticity.IsPlanarEnergyCoercive`, `Elasticity.IsPlanarStronglyElliptic`, `Elasticity.strainEnergyDensity_pos_forall_iff`, `Elasticity.bijective_hookeTensor_restrict_isSymm_iff`: constitutive positivity regimes, sharp iff coercivity, and iff compliance bijectivity on symmetric `2 × 2` tensors.

**Literature-linked results**

- *theorem, close match* — Orthogonal matrix decompositions, Hooke-compliance inversion identities, and strain-energy coercivity bounds. (91 declarations; Agmon, Douglis & Nirenberg 1964; Alves 2002)

**Sources**: [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*


### Planar Partial Derivatives, Linearized Strain, Cauchy Stress, and the Lamé–Navier System

`PaperLib.Analysis.PlanarElasticScattering.LameOperator.Differential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/LameOperator/Differential.lean) · 76 public theorems · 15 definitions · 624 lines

Differential calculus and field-operator foundations of planar isotropic linear elasticity on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`:

1. Coordinate partial derivatives (`Elasticity.planarPartial`) with calculus rules, conjugation equivariance, Schwarz symmetry (`ContDiffAt.planarPartial_comm`), and Euclidean `Fin 2` constructors (`Elasticity.planarVecMk`, `Elasticity.planarRealVecMk`);
2. Planar gradient, Laplacians, Jacobian, strain, divergence, Cauchy stress, conormal traction, Lamé–Navier and Kupradze–Navier operators (`Elasticity.lameNavierOp`, `Elasticity.kupradzeNavierOp`), and the pointwise stress-divergence identity.

**Main declarations**

- `Elasticity.planarBasis`, `Elasticity.planarPartial`, `ContDiffAt.planarPartial_comm`, `Elasticity.planarVecMk`, `Elasticity.planarRealVecMk`: planar Euclidean partial-derivative and `Fin 2` coordinate API.
- `Elasticity.planarGrad`, `Elasticity.planarScalarLaplacian`, `Elasticity.dispJacobian`, `Elasticity.strainTensor`, `Elasticity.planarDiv`, `Elasticity.cauchyStress`, `Elasticity.conjPlanarVec`, `Elasticity.conormalTraction`, `Elasticity.planarVecLaplacian`, `Elasticity.lameNavierOp`, `Elasticity.kupradzeNavierOp`, `Elasticity.sum_planarPartial_cauchyStress_eq_lameNavierOp`: planar kinematic/stress operators, Lamé–Navier and Kupradze–Navier operators, and the stress-divergence theorem.

**Literature-linked results**

- *theorem, close match* — Divergence-of-stress identity, curl/div reformulation, and smoothness properties of the planar Lamé-Navier operator. (76 declarations; Agmon, Douglis & Nirenberg 1964; Alves 2002)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*


### Kelvin–Christoffel Principal Symbol and Legendre–Hadamard Strong Ellipticity

`PaperLib.Analysis.PlanarElasticScattering.LameOperator.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/LameOperator/Symbol.lean) · 34 public theorems · 4 definitions · 418 lines

Symbolic and spectral foundations for the planar isotropic Lamé–Navier operator `-L_{λ,μ}` on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`:

- Counterclockwise orthogonal covector rotation (`Elasticity.orthogVec`);
- Real `2 × 2` Kelvin–Christoffel principal symbol matrix (`Elasticity.kelvinChristoffelSymbol`) and its complexified vector action (`Elasticity.kelvinChristoffelAction`);
- Exact trace, determinant, longitudinal and transverse eigenvector identities, explicit rank-one inverse formula (`Elasticity.kelvinChristoffelSymbolInv`), and sharp **iff** uniform invertibility (`Elasticity.isUnit_kelvinChristoffelSymbol_forall_ne_zero_iff`);
- Longitudinal–transverse diagonalization of the Hermitian quadratic form, sharp two-sided Gårding–Legendre–Hadamard bounds, and sharp **iff** Legendre–Hadamard strong ellipticity (`Elasticity.legendreHadamard_pos_forall_iff`).

**Main declarations**

- `Elasticity.orthogVec`: counterclockwise `90°` orthogonal vector `ξ^⊥ = (-ξ_1, ξ_0)`.
- `Elasticity.kelvinChristoffelSymbol`, `Elasticity.kelvinChristoffelAction`, `Elasticity.kelvinChristoffelSymbolInv`: Kelvin–Christoffel principal symbol, complexified action, and explicit rank-one inverse formula.
- `Elasticity.trace_kelvinChristoffelSymbol`, `Elasticity.det_kelvinChristoffelSymbol`, `Elasticity.kelvinChristoffelSymbol_mul_self_vec`, `Elasticity.kelvinChristoffelSymbol_mul_orthogVec`, `Elasticity.kelvinChristoffelSymbol_inv_eq`, `Elasticity.isUnit_kelvinChristoffelSymbol_forall_ne_zero_iff`: spectral identities, explicit symbol inversion, and sharp iff uniform invertibility.
- `Elasticity.inner_kelvinChristoffelAction_eq`, `Elasticity.re_inner_kelvinChristoffelAction_eq`, `Elasticity.min_mul_le_re_inner_kelvinChristoffelAction`, `Elasticity.re_inner_kelvinChristoffelAction_le_max_mul`, `Elasticity.legendreHadamard_pos_forall_iff`: Hermitian quadratic-form diagonalization, sharp Gårding–Legendre–Hadamard inequalities, and sharp iff strong ellipticity.

**Literature-linked results**

- *theorem, exact match* — Explicit eigenvalues μ‖ξ‖² and (λ + 2μ)‖ξ‖², symbol inversion, and Legendre-Hadamard strong ellipticity of -L_{λ,μ}. (34 declarations; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*


### 1D Bessel ODE Rellich Lyapunov Uniqueness and Radial Flux Conservation

`PaperLib.Analysis.PlanarElasticScattering.RellichLemma.BesselODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/RellichLemma/BesselODE.lean) · 10 public theorems · 1 definitions · 559 lines

Unconditional (under standard Lean axioms) 1D Bessel ODE uniqueness theorems without Hankel asymptotics:

1. Liouville-transformed Lyapunov monotonicity (`Elasticity.besselODE_real_eq_zero_of_integral_tendsto_zero`, `Elasticity.besselODE_eq_zero_of_integral_tendsto_zero`, `Elasticity.besselODE_eq_zero_of_sqrt_tendsto_zero`);
2. Radial energy flux (`Elasticity.besselFlux`), flux conservation (`Elasticity.besselFlux_eq_const`), and zero-flux radiating uniqueness (`Elasticity.besselODE_eq_zero_of_radiation_of_origin_flux`).

**Main declarations**

- `Elasticity.besselODE_real_eq_zero_of_integral_tendsto_zero`, `Elasticity.besselODE_eq_zero_of_integral_tendsto_zero`, `Elasticity.besselODE_eq_zero_of_sqrt_tendsto_zero`: 1D Bessel ODE Rellich uniqueness under integral and pointwise `r^{1/2}` decay.
- `Elasticity.besselFlux`, `Elasticity.besselFlux_def`, `Elasticity.besselFlux_radiation_norm_sq`, `Elasticity.hasDerivAt_besselFlux_eq_zero`, `Elasticity.besselFlux_eq_const`, `Elasticity.besselODE_eq_zero_of_radiation_of_origin_flux`: radial flux conservation and zero-flux radiating uniqueness.

**Literature-linked results**

- *theorem, exact match* — Unconditional 1D Bessel ODE Rellich Lyapunov uniqueness and radial flux conservation without Hankel asymptotics. (10 declarations; Kato 1959)

**Sources**: [Olver 1974](https://doi.org/10.1016/c2013-0-11254-8), *Asymptotics and Special Functions*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kato 1959](https://doi.org/10.1002/cpa.3160120302), *Growth properties of solutions of the reduced wave equation with a variable coefficient*


### Vector Kupradze–Rellich Uniqueness and Far-Field Pattern Theory

`PaperLib.Analysis.PlanarElasticScattering.RellichLemma.Kupradze` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/RellichLemma/Kupradze.lean) · 35 public theorems · 5 definitions · 1,230 lines

Far-field polarization, orthogonal P/S far-field recovery, asymptotic far-field pattern uniqueness, exterior vector Kupradze–Rellich uniqueness, and entire Kupradze-radiating Navier uniqueness on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`.

**Main declarations**

- `Elasticity.IsLongitudinalPolarized`, `Elasticity.IsTransversePolarized`, `Elasticity.isLongitudinalPolarized_iff_eq_longitudinalProj`, `Elasticity.isTransversePolarized_iff_eq_transverseProj`, `Elasticity.isLongitudinalPolarized_iff_exists_smul`, `Elasticity.isTransversePolarized_iff_exists_smul`, `Elasticity.longitudinalProj_add_eq_left_of_polarized`, `Elasticity.transverseProj_add_eq_right_of_polarized`, `Elasticity.add_eq_zero_iff_of_polarized`: far-field polarization and orthogonal P/S recovery.
- `Elasticity.HasKupradzeFarField`, `Elasticity.HasModeFarField`, `Elasticity.HasKupradzeFarField.zero`, `Elasticity.HasKupradzeFarField.add`, `Elasticity.HasKupradzeFarField.sub`, `Elasticity.HasModeFarField.hasKupradzeFarField_add`, `Elasticity.hasKupradzeFarField_of_bigO_rpow_neg_three_halves`, `Elasticity.HasKupradzeFarField.unique_on_sphere`, `Elasticity.HasKupradzeFarField.tendsto_sqrt_mul_norm_of_add_eq_zero`: asymptotic Kupradze far-field expansions, uniqueness, and zero-far-field decay.
- `Elasticity.eq_zero_exterior_of_kupradzeNavierOp_of_sqrt_tendsto_zero`, `Elasticity.eq_zero_exterior_of_kupradzeNavierOp_of_zero_farField`, `Elasticity.eq_exterior_of_kupradzeNavierOp_of_farField_eq`, `Elasticity.eq_zero_exterior_of_kupradzeNavierOp_of_hasModeFarField_zero`: exterior vector Kupradze–Rellich uniqueness.
- `Elasticity.eq_zero_of_entire_kupradzeNavierOp_of_isKupradzeRadiating`: entire Kupradze-radiating Navier uniqueness on `ℝ²`.

**Literature-linked results**

- *theorem, exact match* — Orthogonal P/S far-field recovery, asymptotic far-field uniqueness, exterior Kupradze-Rellich uniqueness, and entire radiating Navier uniqueness. (37 declarations; Hähner 1993; Alves 2002; Kato 1959)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kirsch & Grinberg 2007](https://doi.org/10.1093/acprof:oso/9780199213535.001.0001), *The Factorization Method for Inverse Problems*; [Isakov 1998](https://doi.org/10.1007/978-1-4899-0030-2), *Inverse Problems for Partial Differential Equations*; [Hähner 1993](https://doi.org/10.1093/imamat/51.3.201), *A uniqueness theorem in inverse scattering of elastic waves*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*; [Charalambopoulos, Kirsch, Anagnostopoulos et al. 2006](https://doi.org/10.1088/0266-5611/23/1/002), *The factorization method in inverse elastic scattering from penetrable bodies*; [Kato 1959](https://doi.org/10.1002/cpa.3160120302), *Growth properties of solutions of the reduced wave equation with a variable coefficient*


### Scalar 2D Helmholtz Rellich Lemma and Entire Sommerfeld Uniqueness

`PaperLib.Analysis.PlanarElasticScattering.RellichLemma.Scalar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/RellichLemma/Scalar.lean) · 29 public theorems · 5 definitions · 966 lines

Flags: 1 formalization caveat

Unconditional proofs under standard Lean axioms of the 2D planar scalar Helmholtz Rellich lemma and entire Sommerfeld-radiating uniqueness, built on polar coordinates and angular Fourier modes:

1. Polar coordinate map (`Elasticity.polarPt`), angular Fourier modes (`Elasticity.angularMode`), scalar radial derivative (`Elasticity.radialDerivScalar`), polar Laplacian identity (`Elasticity.polar_laplacian_eq`), modal Bessel reduction (`Elasticity.angularMode_besselODE`), and Fourier zero-mode uniqueness (`Elasticity.eq_zero_of_angularMode_eq_zero`);
2. 2D exterior scalar Helmholtz Rellich uniqueness (`Elasticity.eq_zero_exterior_of_helmholtz_of_sqrt_tendsto_zero`) and entire Sommerfeld uniqueness (`Elasticity.eq_zero_of_entire_helmholtz_of_sommerfeld`);
3. Non-vacuity and sharpness witnesses (`Elasticity.helmholtz_sommerfeld_zero_witness`, `Elasticity.planeWave_helmholtz_nondecay_witness`, `Elasticity.harmonic_decay_nonzero_witness`).

**Main declarations**

- `Elasticity.polarPt`, `Elasticity.angularMode`, `Elasticity.radialDerivScalar`, `Elasticity.polar_laplacian_eq`, `Elasticity.contDiffOn_angularMode`, `Elasticity.hasDerivAt_angularMode`, `Elasticity.angularMode_besselODE`, `Elasticity.eq_zero_of_angularMode_eq_zero`: polar coordinates, angular Fourier modes, and modal Bessel reduction.
- `Elasticity.eq_zero_exterior_of_helmholtz_of_sqrt_tendsto_zero`, `Elasticity.eq_zero_of_entire_helmholtz_of_sommerfeld`: 2D exterior scalar Rellich uniqueness and entire Sommerfeld uniqueness.
- `Elasticity.helmholtz_sommerfeld_zero_witness`, `Elasticity.planeWave_helmholtz_nondecay_witness`, `Elasticity.harmonic_decay_nonzero_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Unconditional 2D planar scalar Helmholtz Rellich lemma and entire Sommerfeld-radiating uniqueness via angular mode decomposition. (29 declarations; Kato 1959; Weber 1869)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kress 1999](https://doi.org/10.1007/978-1-4612-0559-3), *Linear Integral Equations*; [Kato 1959](https://doi.org/10.1002/cpa.3160120302), *Growth properties of solutions of the reduced wave equation with a variable coefficient*; [Weber 1869](https://doi.org/10.1007/bf01447384), *Ueber die Integration der partiellen Differentialgleichung ∂²u/∂x² + ∂²u/∂y² + k²u = 0*


### Rigid-Motion Equivariance, Weak Navier–Lamé Equations, and Reflection Diagonalization

`PaperLib.Analysis.PlanarElasticScattering.RigidCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/PlanarElasticScattering/RigidCovariance.lean) · 83 public theorems · 14 definitions · 1,086 lines

Layer 3 infrastructure for distributional planar elastodynamics and Euclidean rigid-motion covariance on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℂ (Fin 2)`:

- Weak Navier–Lamé equations: `testVec`, `singleTestVec`, `IsWeakNavierEqOn`, `IsWeakConstNavierEqOn`, `IsWeakKupradzeOn`, `isWeakNavierEqOn_iff_single`, `IsWeakConstNavierEqOn.shift_coeff`, `isWeakConstNavierEqOn_add_of_coupled`, `integral_planarBilinDot_lameNavierOp_testVec`, `isWeakNavierEqOn_of_contDiffOn`, `ae_eq_of_isWeakNavierEqOn_of_contDiffOn`, `eq_of_isWeakNavierEqOn_of_contDiffOn`.
- Rigid-motion equivariance: `orthogMatrix`, `complexifyOrthog`, `rigidPreimage`, `rigidPullback`, `rigidPushforwardScalarTest`, `rigidPushforwardTest`, `measurePreserving_rigidMap`, `dispJacobian_rigidPullback`, `planarDiv_rigidPullback`, `cauchyStress_rigidPullback`, `conormalTraction_rigidPullback`, `lameNavierOp_rigidPullback`, `kupradzeNavierOp_rigidPullback`, `isWeakNavierEqOn_rigidPullback_iff`.
- Reflection diagonalization & witnesses: `reflectionSymbolMatrix`, `reflectionSymbolMatrix_sq`, `kelvinChristoffelSymbol_eq_reflection_mul_diag`, `isWeakKupradzeOn_longitudinalPlaneWave`, `not_isWeakKupradzeOn_const`.

**Public declarations** (extracted from source; the module docstring lists none)

`testVec`, `singleTestVec`, `contDiff_testVec`, `hasCompactSupport_testVec`, `tsupport_testVec_subset`, `continuousOn_lameNavierOp`, `lameNavierOp_eq_zero_of_notMem_tsupport`, `tsupport_lameNavierOp_subset`, `integrable_planarBilinDot_of_loc`, `integrable_planarBilinDot_testVec`, `integrable_planarBilinDot_lameNavierOp_testVec`, `IsWeakNavierEqOn`, `IsWeakConstNavierEqOn`, `IsWeakKupradzeOn`, `isWeakNavierEqOn_iff_single`, `isWeakNavierEqOn_zero`, `IsWeakNavierEqOn.add`, `IsWeakNavierEqOn.smul`, `IsWeakNavierEqOn.neg`, `IsWeakNavierEqOn.sub`, `IsWeakNavierEqOn.mono`, `IsWeakNavierEqOn.congr_ae`, `IsWeakConstNavierEqOn.shift_coeff`, `isWeakConstNavierEqOn_add_of_coupled`, `integral_planarBilinDot_lameNavierOp_testVec`, `isWeakNavierEqOn_of_contDiffOn`, `ae_eq_of_isWeakNavierEqOn_of_contDiffOn`, `eq_of_isWeakNavierEqOn_of_contDiffOn`, `orthogMatrix`, `complexifyOrthog`, `planarBilinDot_complexifyOrthog`, `rigidPreimage`, `rigidPullback`, `rigidPullback_symm`, `measurePreserving_rigidMap`, `_root_.ContDiffAt.rigidPullback`, `_root_.ContDiffOn.rigidPullback`, `_root_.AnalyticAt.rigidPullback`, `_root_.AnalyticOnNhd.rigidPullback`, `_root_.ContinuousOn.rigidPullback` …

**Literature-linked results**

- *theorem, close match* — Euclidean rigid-motion covariance of classical and weak planar Navier-Lamé equations and reflection diagonalization. (83 declarations; Agmon, Douglis & Nirenberg 1964; Alves 2002)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Alves 2002](https://doi.org/10.1093/imamat/67.1.1), *On the far-field operator in elastic obstacle scattering*


