# Singular Sturm Liouville

Area `PaperLib.Analysis.SingularSturmLiouville` of DeepMind's PaperLib: 10 modules, 258 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asymptotics` | 8 | High-Energy Duhamel Asymptotics for Singular Sturm–Liouville Solutions |
| `Basic` | 30 | Singular Sturm–Liouville Wronskians, Time-Reversal Duality, and Dirichlet Spectral Theory |
| `Defs` | 69 | Savchuk–Shkalikov Carathéodory Sturm–Liouville Solutions and Fundamental Solutions |
| `GoursatKernel` | 37 | Goursat Transmutation Kernel and `W^{1,2}` Trace Regularity |
| `InverseDirichlet` | 30 | Borg–Marchenko–Hryniv–Mykytyuk Inverse Uniqueness and Zero-Mean Potential Reconstruction |
| `NeumannBesselConvergence` | 5 | Uniform Strip Approximation and Moment Convergence for Sturm–Liouville NSBF |
| `NeumannBesselSeries` | 30 | Neumann Series of Bessel Functions for Sturm–Liouville Solutions |
| `TransmutationOperator` | 32 | Poulsen–Marchenko Transmutation Operator and Transmuted Functions |
| `TransmutationRepresentation` | 8 | Transmutation Volterra Representation and Fundamental-Basis Identification |
| `VolterraSturmLiouville` | 9 | Volterra Sturm–Liouville Equations, Uniqueness, and Carathéodory Equivalence |

### High-Energy Duhamel Asymptotics for Singular Sturm–Liouville Solutions

`PaperLib.Analysis.SingularSturmLiouville.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/Asymptotics.lean) · 8 public theorems · 0 definitions · 1,454 lines

This module establishes uniform high-energy spectral asymptotics for the canonical Savchuk–Shkalikov fundamental solutions `(fundS, fundSQuasi)` and `fundC` of singular Sturm–Liouville equations `-y'' + q(x) y = λ y` on `(0, l)` with distributional potentials `q = σ' ∈ W₂⁻¹(0, l)` represented by real-valued primitives `σ ∈ L²(0, l)`.

**Main declarations**

- `SingularSturmLiouville.duhamel_fundS_sq`: exact trigonometric Duhamel integral representation for `ρ * fundS l σ x (ρ ^ 2) - Complex.sin (ρ * x)` and `fundSQuasi l σ x (ρ ^ 2) - Complex.cos (ρ * x)`.
- `SingularSturmLiouville.norm_mul_fundS_and_quasi_le_exp`: uniform exponential-type bound `O(exp(x |ρ.im|))` on `[0, l]` for `1 ≤ ‖ρ‖`.
- `SingularSturmLiouville.oscillatory_integral_littleO_exp_im`: uniform `o(exp(x |ρ.im|))` Riemann–Lebesgue decay of folded `L²(0, l)` oscillatory integrals on `[0, l]`.
- `SingularSturmLiouville.fundS_and_quasi_littleO_exp_im`, `SingularSturmLiouville.fundC_end_littleO_exp_im`: Savchuk–Shkalikov `o(exp(x |ρ.im|))` high-energy asymptotics for `fundS`, `fundSQuasi`, and `fundC` at the right endpoint.
- `SingularSturmLiouville.norm_mul_fundS_end_ge_exp_im_on_circle`: uniform `(1 / 16) exp(l |ρ.im|)` lower bound and nonvanishing of `fundS l σ l (ρ ^ 2)` on spectral circles `‖ρ‖ = ((N + 1 / 2) * π) / l`.
- `SingularSturmLiouville.tendsto_fundS_and_quasi_neg_sq`, `SingularSturmLiouville.tendsto_fundS_and_quasi_neg_sq_indicator`: imaginary-axis scaling limits along `λ = -y²` (`y → +∞`) for general `σ ∈ L²(0, l)` and discontinuous step primitives.

**Literature-linked results**

- *theorem, close match* — Establishes Duhamel remainder bounds, exponential strip growth control, oscillatory cancellation, and high-energy asymptotics for fundC, fundS, and fundSQuasi. (8 declarations; Eckhardt, Gesztesy, Nichols & Teschl 2013; Hryniv & Mykytyuk 2006)

**Sources**: [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*; [Eckhardt, Gesztesy, Nichols & Teschl 2013](https://doi.org/10.7494/opmath.2013.33.3.467), *Weyl-Titchmarsh theory for Sturm-Liouville operators with distributional potentials*; [Hryniv & Mykytyuk 2006](https://doi.org/10.1016/j.jfa.2006.04.015), *Eigenvalue asymptotics for Sturm–Liouville operators with singular potentials*


### Singular Sturm–Liouville Wronskians, Time-Reversal Duality, and Dirichlet Spectral Theory

`PaperLib.Analysis.SingularSturmLiouville.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/Basic.lean) · 30 public theorems · 2 definitions · 823 lines

Carathéodory Lagrange identity, unit Wronskian, reality and simplicity of Dirichlet eigenvalues, time-reversal duality, single-spectrum isospectral non-uniqueness, gauge non-uniqueness without mean normalization, and exact unperturbed Dirichlet eigenvalues and norming constants for singular Sturm–Liouville equations `-((y' - σ y))' - σ (y' - σ y) - σ² y = λ y` with `σ ∈ L²(0, l)`.

**Main declarations**

- `SingularSturmLiouville.wronskian`, `SingularSturmLiouville.wronskian_sub_eq_mul_integral`, `SingularSturmLiouville.fund_wronskian_eq_one`: modified Wronskian `W(u, v)(x) = u(x) v^[1](x) - u^[1](x) v(x)`, Carathéodory Lagrange identity, and unit fundamental Wronskian `C_σ(x, λ) S_σ^[1](x, λ) - C_σ^[1](x, λ) S_σ(x, λ) = 1`.
- `SingularSturmLiouville.integral_fundS_norm_sq_pos`, `SingularSturmLiouville.im_eq_zero_of_fundS_eq_zero`: strict `L²(0, l)` positivity of `fundS` when `0 < l` and reality (`Im λ = 0`) of all complex zeros of `λ ↦ S_σ(l, λ)`.
- `SingularSturmLiouville.timeRevPotential`, `SingularSturmLiouville.memLp_timeRevPotential`, `SingularSturmLiouville.IsSturmLiouvilleSol.timeRev`, `SingularSturmLiouville.fundS_timeRevPotential_end`, `SingularSturmLiouville.fundC_eq_fundSQuasi_timeRevPotential`, `SingularSturmLiouville.fundC_timeRevPotential_eq_fundSQuasi`, `SingularSturmLiouville.IsDirichletEigenvalueSeq.timeRev`: time-reversed primitive potential `t ↦ -σ(l - t)`, reflection of Carathéodory solutions, and endpoint Wronskian duality.
- `SingularSturmLiouville.isospectral_step_not_ae_eq_add_const`, `SingularSturmLiouville.isospectral_step_counterexample`, `SingularSturmLiouville.isospectral_step_third_counterexample`, `SingularSturmLiouville.isospectral_step_midpoint_ae_eq_add_one`: Dirac step primitives on `(α, l]` with `α ∈ (0, l) \ {l / 2}` witnessing that a single Dirichlet spectrum does not determine `σ ∈ L²(0, l)` even modulo additive constants, contrasted with the symmetric midpoint `α = l / 2`.
- `SingularSturmLiouville.dirichletNormingConstant_pos`, `SingularSturmLiouville.deriv_fundS_mul_fundSQuasi_eq_integral_sq`, `SingularSturmLiouville.dirichletNormingConstant_coe_eq_deriv_mul_fundSQuasi`, `SingularSturmLiouville.dirichletNormingConstant_eq_re_deriv_mul_re_fundSQuasi`, `SingularSturmLiouville.deriv_fundS_ne_zero_of_eq_zero`, `SingularSturmLiouville.fundSQuasi_ne_zero_of_fundS_eq_zero`: strict positivity of Dirichlet norming constants, Wronskian–derivative identity, and simplicity of real Dirichlet eigenvalues.
- `SingularSturmLiouville.not_ae_eq_add_const_of_ne_zero`, `SingularSturmLiouville.gauge_shift_nonuniqueness`: gauge non-uniqueness of `(ν_n, β_n)` on `(0, l]` without mean normalization.
- `SingularSturmLiouville.isDirichletEigenvalueSeq_zero_potential`, `SingularSturmLiouville.not_isDirichletEigenvalueSeq_const_zero`, `SingularSturmLiouville.dirichletNormingConstant_zero_potential`: closed-form Dirichlet eigenvalues `((n + 1) π / l)²` and norming constants `l³ / (2 (n + 1)² π²)` for `σ = 0`.

**Literature-linked results**

- *theorem, close match* — Proves Wronskian conservation, unit Wronskian of (fundC, fundS), gauge-shift non-uniqueness, and explicit zero-potential Dirichlet eigenvalues and norming constants. (30 declarations; Aronszajn 1957; Eckhardt, Gesztesy, Nichols & Teschl 2013)

**Sources**: [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Aronszajn 1957](https://doi.org/10.2307/2372564), *On a Problem of Weyl in the Theory of Singular Sturm-Liouville Equations*; [Eckhardt, Gesztesy, Nichols & Teschl 2013](https://doi.org/10.1112/jlms/jdt041), *Inverse spectral theory for Sturm-Liouville operators with distributional potentials*


### Savchuk–Shkalikov Carathéodory Sturm–Liouville Solutions and Fundamental Solutions

`PaperLib.Analysis.SingularSturmLiouville.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/Defs.lean) · 69 public theorems · 13 definitions · 1,233 lines

This module develops the foundational direct theory of singular Sturm–Liouville differential equations `-y'' + q(x) y = λ y` on a compact interval `[0, l]` (`0 ≤ l`) with distributional potentials `q = σ' ∈ W₂⁻¹(0, l)` represented by real-valued square-integrable primitives `σ ∈ L²(0, l)`. Using the Savchuk–Shkalikov quasi-derivative `y^[1] = y' - σ y`, the equation is formulated as a global first-order linear Carathéodory integral system with `L¹(0, l)` drift coefficients, requiring no smoothness or continuity of `σ`.

**Main declarations**

- `SingularSturmLiouville.IsSturmLiouvilleSol`, `SingularSturmLiouville.isSturmLiouvilleSol_iff`: Carathéodory integral formulation of `(y, y^[1])` on `[0, l]`, with linearity, conjugation, constant-shift, and almost-everywhere congruence APIs.
- `SingularSturmLiouville.eq_of_isSturmLiouvilleSol`, `SingularSturmLiouville.existsUnique_isSturmLiouvilleSol`: global uniqueness and existence on `[0, l]` for every `σ ∈ L²(0, l)`, `λ ∈ ℂ`, and `(y₀, yQ₀) ∈ ℂ²`.
- `SingularSturmLiouville.fundC`, `SingularSturmLiouville.fundCQuasi`, `SingularSturmLiouville.fundS`, `SingularSturmLiouville.fundSQuasi`: canonical fundamental solution pairs with `x = 0` evaluations, unconditional almost-everywhere congruence on `(0, l]`, and linear-combination basis expansions `eq_linear_comb_of_isSturmLiouvilleSol` and `quasi_eq_linear_comb_of_isSturmLiouvilleSol`.
- `SingularSturmLiouville.continuousOn_fundC`, `SingularSturmLiouville.continuousOn_fundS`, `SingularSturmLiouville.differentiable_fundC`, `SingularSturmLiouville.differentiable_fundCQuasi`, `SingularSturmLiouville.differentiable_fundS`, `SingularSturmLiouville.differentiable_fundSQuasi`, `SingularSturmLiouville.fundC_conj`, `SingularSturmLiouville.fundS_conj`, `SingularSturmLiouville.fundC_im_eq_zero`, `SingularSturmLiouville.fundS_im_eq_zero`: joint continuity, entire analyticity in `λ ∈ ℂ`, Schwarz reflection, and real-valuedness on `ℝ`.
- `SingularSturmLiouville.fundS_add_const`, `SingularSturmLiouville.fundSQuasi_add_const`, `SingularSturmLiouville.fundC_add_const`, `SingularSturmLiouville.fundCQuasi_add_const`: gauge transformation laws under `σ ↦ σ + c`.
- `SingularSturmLiouville.fundC_zero_potential`, `SingularSturmLiouville.fundCQuasi_zero_potential`, `SingularSturmLiouville.fundS_zero_potential`, `SingularSturmLiouville.fundS_zero_potential_zero`, `SingularSturmLiouville.fundSQuasi_zero_potential`: trigonometric closed forms for `σ = 0`.
- `SingularSturmLiouville.IsDirichletEigenvalueSeq`, `SingularSturmLiouville.dirichletNormingConstant`: Dirichlet eigenvalue sequence predicate and `L²(0, l)` Dirichlet norming constant functional.

**Literature-linked results**

- *theorem, close match* — Establishes absolute continuity, initial-value and constant-shift identities, and basic nonnegativity and gauge invariance of Dirichlet norming constants. (69 declarations; Eckhardt, Gesztesy, Nichols & Teschl 2013; Hryniv & Mykytyuk 2006)

**Sources**: [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*; [Eckhardt, Gesztesy, Nichols & Teschl 2013](https://doi.org/10.7494/opmath.2013.33.3.467), *Weyl-Titchmarsh theory for Sturm-Liouville operators with distributional potentials*; [Eckhardt, Gesztesy, Nichols & Teschl 2013](https://doi.org/10.1112/jlms/jdt041), *Inverse spectral theory for Sturm-Liouville operators with distributional potentials*; [Hryniv & Mykytyuk 2006](https://doi.org/10.1016/j.jfa.2006.04.015), *Eigenvalue asymptotics for Sturm–Liouville operators with singular potentials*


### Goursat Transmutation Kernel and `W^{1,2}` Trace Regularity

`PaperLib.Analysis.SingularSturmLiouville.GoursatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/GoursatKernel.lean) · 37 public theorems · 4 definitions · 1,403 lines

This module constructs the classical Poulsen–Marchenko Goursat transmutation kernel `K(x, t)` on the characteristic triangle `{(x, t) : 0 ≤ x ≤ l, -x ≤ t ≤ x}` for any complex-valued square-integrable potential `q ∈ L²(0, l)` (`0 ≤ l`).

**Main declarations**

- `SingularSturmLiouville.goursatPicard`: Picard iterates for the characteristic Goursat integral equation.
- `SingularSturmLiouville.continuousOn_goursatPicard`, `SingularSturmLiouville.norm_goursatPicard_le`: joint continuity on `[0, l] × [0, l]` and uniform factorial bounds for `goursatPicard`.
- `SingularSturmLiouville.transmutationGoursat`, `SingularSturmLiouville.continuousOn_transmutationGoursat`, `SingularSturmLiouville.transmutationGoursat_eq`, `SingularSturmLiouville.transmutationGoursat_eq_of_add_le`: Goursat kernel in characteristic coordinates, joint continuity, and Volterra integral equation.
- `SingularSturmLiouville.transmutationKernel`, `SingularSturmLiouville.continuousOn_transmutationKernel`, `SingularSturmLiouville.transmutationKernel_diag_right`, `SingularSturmLiouville.transmutationKernel_diag_left`, `SingularSturmLiouville.transmutationKernel_ofReal`: Poulsen–Marchenko transmutation kernel on the characteristic triangle, boundary traces, and reality for real potentials.
- `SingularSturmLiouville.transmutationDerivKernel`, `SingularSturmLiouville.memLp_transmutationDerivKernel`, `SingularSturmLiouville.transmutationKernel_eq_integral`: explicit `L²(-x, x)` derivative kernel and triangle-Fubini integral representation.
- `SingularSturmLiouville.transmutationKernel_scaled_w1p_re`, `SingularSturmLiouville.transmutationKernel_scaled_w1p_im`, `SingularSturmLiouville.transmutationKernel_scaled_sub_w1p_re`, `SingularSturmLiouville.transmutationKernel_scaled_sub_w1p_im`: `TauCeti.W1p` Sobolev representatives on `(0, 1)` for both direct and reflected horizontal slices.

**Literature-linked results**

- *theorem, close match* — Proves uniform convergence of the Picard series and establishes W^{1,2} trace regularity and continuous potential dependence of the Goursat kernel. (37 declarations; Hryniv & Mykytyuk 2004; Kravchenko, Navarro & Torba 2017)

**Sources**: [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Hryniv & Mykytyuk 2004](https://doi.org/10.1023/b:mpag.0000024658.58535.74), *Transformation Operators for Sturm-Liouville Operators with Singular Potentials*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*


### Borg–Marchenko–Hryniv–Mykytyuk Inverse Uniqueness and Zero-Mean Potential Reconstruction

`PaperLib.Analysis.SingularSturmLiouville.InverseDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/InverseDirichlet.lean) · 30 public theorems · 5 definitions · 1,327 lines

Flags: 2 formalization caveats

This module formalizes the inverse Dirichlet spectral uniqueness theory and canonical zero-mean potential reconstruction for singular Sturm–Liouville equations `-y'' + q(x) y = λ y` on `(0, l)` (`l > 0`) with distributional potentials `q = σ' ∈ W₂⁻¹(0, l)` represented by real-valued primitives `σ ∈ L²(0, l)`, proved unconditionally from standard Lean axioms.

**Main declarations**

- `SingularSturmLiouville.ae_eq_of_ae_eq_add_const_of_integral_eq`: elimination of an additive real constant `c` on `(0, l]` (`l > 0`) from equal interval integrals on `[0, l]`.
- `SingularSturmLiouville.zeroMeanShift`, `SingularSturmLiouville.memLp_zeroMeanShift`, `SingularSturmLiouville.integral_zeroMeanShift_eq_zero`, `SingularSturmLiouville.fundS_zeroMeanShift`, `SingularSturmLiouville.IsDirichletEigenvalueSeq.zeroMeanShift`, `SingularSturmLiouville.dirichletNormingConstant_zeroMeanShift`: zero-mean gauge normalization preserving `L²(0, l)` regularity, `fundS`, Dirichlet eigenvalue sequences, and Dirichlet norming constants.
- `SingularSturmLiouville.const_potential_dirichlet_uniqueness`, `SingularSturmLiouville.dirichlet_data_eq_not_ae_eq_of_ne_zero`, `SingularSturmLiouville.not_ae_eq_const_shift_of_ne_zero`: constant-potential base case and gauge non-uniqueness sharpness counterexamples without mean normalization.
- `SingularSturmLiouville.reconstructDirichletPotential`, `SingularSturmLiouville.reconstructDirichletPotential_of_nonpos`, `SingularSturmLiouville.reconstructDirichletPotential_memLp`, `SingularSturmLiouville.reconstructDirichletPotential_integral_eq_zero`, `SingularSturmLiouville.reconstructDirichletPotential_realizes_spec`, `SingularSturmLiouville.isDirichletEigenvalueSeq_reconstructDirichletPotential`, `SingularSturmLiouville.dirichletNormingConstant_reconstructDirichletPotential`: canonical zero-mean Dirichlet potential selector and its regularity, zero-mean, and spectral realization properties.
- `SingularSturmLiouville.hrynivMykytyuk_dirichlet_uniqueness`: the Borg–Marchenko–Hryniv–Mykytyuk Dirichlet inverse uniqueness theorem on `(0, l)`.
- `SingularSturmLiouville.dirichlet_uniqueness_of_integral_eq`, `SingularSturmLiouville.dirichlet_uniqueness_of_integral_eq_zero`, `SingularSturmLiouville.reconstructDirichletPotential_ae_eq_zeroMeanShift`, `SingularSturmLiouville.reconstructDirichletPotential_ae_eq_sub_mean`, `SingularSturmLiouville.reconstructDirichletPotential_exists_add_const`, `SingularSturmLiouville.reconstructDirichletPotential_ae_eq_of_integral_eq_zero`, `SingularSturmLiouville.hrynivMykytyuk_dirichlet_uniqueness_unit`, `SingularSturmLiouville.dirichlet_uniqueness_unit_of_integral_eq`, `SingularSturmLiouville.reconstructDirichletPotential_unit_exists_add_const`, `SingularSturmLiouville.reconstructDirichletPotential_unit_ae_eq_of_integral_eq_zero`: equal-mean uniqueness, canonical zero-mean reconstruction correctness, and `(0, 1)` specializations.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of zero-mean L^2 potentials from Dirichlet eigenvalues and norming constants and establishes existence of zero-mean potential reconstruction. (30 declarations; Borg 1946; Carlson 1993; Hryniv & Mykytyuk 2004)

**Sources**: [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*; [Hryniv & Mykytyuk 2004](https://doi.org/10.1088/0266-5611/20/5/006), *Half-inverse spectral problems for Sturm–Liouville operators with singular potentials*; [Carlson 1993](https://doi.org/10.1006/jdeq.1993.1102), *Inverse Spectral Theory for Some Singular Sturm-Liouville Problems*


### Uniform Strip Approximation and Moment Convergence for Sturm–Liouville NSBF

`PaperLib.Analysis.SingularSturmLiouville.NeumannBesselConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/NeumannBesselConvergence.lean) · 5 public theorems · 0 definitions · 1,399 lines

This module proves the quantitative convergence theorems for Neumann series of Bessel functions (NSBF) on `[0, l]` with `q ∈ L²((0, l]; ℂ)` (`0 ≤ l`) under standard Lean axioms:

1. `SingularSturmLiouville.tendsto_abs_sub_legendreProj_of_w1p`: uniform convergence `sup_{t ∈ [0, 1]} |q(t) - P_N q(t)| → 0` of shifted Legendre partial sums for every Sobolev function `u ∈ W^{1,2}(0, 1)`.
2. `SingularSturmLiouville.nsbf_uniform_strip_approx` and `SingularSturmLiouville.fund_uniform_strip_approx`: uniform horizontal-strip remainder bounds `‖φ(ρ, x) - φ_N(ρ, x)‖ ≤ ε̃_N(x) sinh(C x) / C` and `‖ρ S(ρ, x) - ρ S_N(ρ, x)‖ ≤ ε̃_N(x) sinh(C x) / C` on `|Im ρ| ≤ C` with `ε̃_N(x) → 0` independent of `C` and `ρ`.
3. `SingularSturmLiouville.nsbfMomentEven_tendsto_half_integral` and `SingularSturmLiouville.nsbfMomentOdd_tendsto_half_integral`: convergence of the normalized even and odd Fourier–Legendre moment partial sums `∑_{m < N} β_{2m}(x) / x` and `∑_{m < N} β_{2m+1}(x) / x` to `(1 / 2) ∫₀ˣ q(t) dt` for `x ∈ (0, l]`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_abs_sub_legendreProj_of_w1p`, `nsbf_uniform_strip_approx`, `fund_uniform_strip_approx`, `nsbfMomentEven_tendsto_half_integral`, `nsbfMomentOdd_tendsto_half_integral`

**Literature-linked results**

- *theorem, close match* — Proves W^{1,p} Legendre projection error bounds, uniform complex-strip approximation of NSBF partial sums, and asymptotic convergence of even and odd NSBF moments. (5 declarations; Kravchenko, Navarro & Torba 2017; Wilkins 1948)

**Sources**: [Walter 1970](https://doi.org/10.1007/978-3-642-86405-6), *Differential and Integral Inequalities*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Wilkins 1948](https://doi.org/10.1090/s0002-9947-1948-0027092-x), *Neumann series of Bessel functions*


### Neumann Series of Bessel Functions for Sturm–Liouville Solutions

`PaperLib.Analysis.SingularSturmLiouville.NeumannBesselSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/NeumannBesselSeries.lean) · 30 public theorems · 4 definitions · 683 lines

This module develops the unconditional Neumann series of Bessel functions (NSBF) representations for solutions of the Sturm–Liouville equation `-y'' + q(x) y = ρ² y` with `q ∈ L²((0, l]; ℂ)` (`0 ≤ l`), proven under standard Lean axioms:

1. Fourier–Legendre moments `nsbfMomentEven` / `nsbfMomentOdd` of the Poulsen–Marchenko transmutation kernel `K(x, t)` and the alternating-sign NSBF coefficients `nsbfCosCoeff` (`(-1)^m β_{2m}(x)`) and `nsbfSinCoeff` (`(-1)^m β_{2m+1}(x)`).
2. Unconditional convergence (`HasSum`) of the NSBF expansions for the transmuted cosine solution `φ(ρ, x)` and the entire sinc solution `S(ρ, x)` (both in `ρ S(ρ, x)` form and in removable- singularity `dslope` form valid at `ρ = 0`), together with the corresponding identities for the Savchuk–Shkalikov fundamental basis `{C, S}` when `q` is real-valued.
3. Exact vanishing of all NSBF coefficients for the zero potential.

**Public declarations** (extracted from source; the module docstring lists none)

`nsbfMomentEven`, `nsbfMomentEven_def`, `nsbfMomentEven_zero_x`, `nsbfMomentOdd`, `nsbfMomentOdd_def`, `nsbfMomentOdd_zero_x`, `nsbfCosCoeff`, `nsbfCosCoeff_def`, `nsbfCosCoeff_zero_x`, `nsbfSinCoeff`, `nsbfSinCoeff_def`, `nsbfSinCoeff_zero_x`, `nsbfMomentEven_eq_integral_div`, `nsbfMomentOdd_eq_integral_div`, `nsbfMomentEven_zero`, `nsbfCosCoeff_zero`, `nsbfMomentOdd_zero`, `nsbfSinCoeff_zero`, `nsbfMomentEven_conj`, `nsbfMomentOdd_conj`, `nsbfCosCoeff_conj`, `nsbfSinCoeff_conj`, `nsbfCosCoeff_im_eq_zero`, `nsbfSinCoeff_im_eq_zero`, `hasSum_transmutedCos_sphericalBesselJ`, `transmutedCos_eq_cos_add_tsum`, `hasSum_mul_transmutedSinc_sphericalBesselJ`, `hasSum_transmutedSinc_sphericalBesselJ`, `hasSum_transmutedSinc_dslope`, `transmutedSinc_eq_sin_div_add_tsum`, `hasSum_fundC_sphericalBesselJ`, `hasSum_mul_fundS_sphericalBesselJ`, `nsbfCosCoeff_zero_potential`, `nsbfSinCoeff_zero_potential`

**Literature-linked results**

- *theorem, close match* — Derives HasSum spherical-Bessel NSBF series representations for fundC and rho * fundS and computes closed-form coefficients for zero potentials. (30 declarations; Wilkins 1948; Kravchenko, Navarro & Torba 2017)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Wilkins 1948](https://doi.org/10.1090/s0002-9947-1948-0027092-x), *Neumann series of Bessel functions*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*


### Poulsen–Marchenko Transmutation Operator and Transmuted Functions

`PaperLib.Analysis.SingularSturmLiouville.TransmutationOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/TransmutationOperator.lean) · 32 public theorems · 4 definitions · 521 lines

This module defines the Poulsen–Marchenko integral transmutation operator `transmutationOperator l q f x = f x + ∫ t in (-x)..x, transmutationKernel l q x t * f t` for complex-valued potentials `q ∈ L²(0, l)` (`0 ≤ l`), together with the transmuted cosine, entire sinc, and monomial functions `φ(ρ, x)`, `S(ρ, x)`, and `χ_j(x)`.

**Main declarations**

- `SingularSturmLiouville.transmutationOperator`, `SingularSturmLiouville.transmutationOperator_def`, `SingularSturmLiouville.transmutationOperator_apply`, `SingularSturmLiouville.transmutationOperator_zero`: integral transmutation operator `T[f]` and left-endpoint evaluation.
- `SingularSturmLiouville.transmutationOperator_zero_fun`, `SingularSturmLiouville.transmutationOperator_const_mul`, `SingularSturmLiouville.transmutationOperator_add`, `SingularSturmLiouville.transmutationOperator_sub`, `SingularSturmLiouville.transmutationOperator_conj`, `SingularSturmLiouville.continuousOn_symmetricIntervalIntegral`, `SingularSturmLiouville.continuousOn_transmutationOperator`: linearity, conjugation symmetry, and continuity on `[0, l]`.
- `SingularSturmLiouville.transmutedCos`, `SingularSturmLiouville.transmutedSinc`, `SingularSturmLiouville.transmutedMonomial`: transmuted cosine, entire sinc, and monomial functions, with continuity, reality, conjugation, and entire analyticity in `ρ`.

**Literature-linked results**

- *theorem, close match* — Proves linearity, conjugacy, real-valuedness on real potentials, and differentiability properties of transmutedCos and transmutedSinc. (32 declarations; Hryniv & Mykytyuk 2004; Gripenberg, Londen & Staffans 1990)

**Sources**: [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*; [Hryniv & Mykytyuk 2004](https://doi.org/10.1023/b:mpag.0000024658.58535.74), *Transformation Operators for Sturm-Liouville Operators with Singular Potentials*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*


### Transmutation Volterra Representation and Fundamental-Basis Identification

`PaperLib.Analysis.SingularSturmLiouville.TransmutationRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/TransmutationRepresentation.lean) · 8 public theorems · 0 definitions · 1,425 lines

This module proves the D'Alembert–Goursat integral transmutation theorem for `SingularSturmLiouville.transmutationOperator`: without differentiating the Goursat kernel `transmutationKernel l q x t` in `x`, a two-variable D'Alembert integral identity and Fubini rearrangements on characteristic triangles show that for every `q ∈ L²(0, l)` (`0 ≤ l`) and every `f ∈ C²([-l, l]; ℂ)`, `T[f]` solves the inhomogeneous Volterra Sturm–Liouville equation `(T[f])'' - q T[f] = T[f'']` on `[0, l]` with initial data `T[f](0) = f(0)` and `(T[f])'(0) = f'(0)`.

**Main declarations**

- `SingularSturmLiouville.transmutationOperator_isVolterraSLSol`: universal D'Alembert–Goursat Volterra Sturm–Liouville equation for `T[f]`.
- `SingularSturmLiouville.isVolterraSLSol_transmutedCos`, `SingularSturmLiouville.isVolterraSLSol_transmutedSinc`, `SingularSturmLiouville.isVolterraSLSol_transmutedMonomial_zero`, `SingularSturmLiouville.isVolterraSLSol_transmutedMonomial_one`, `SingularSturmLiouville.isVolterraSLSol_transmutedMonomial_succ_succ`: Volterra Sturm–Liouville identities for `φ(ρ, x)`, `S(ρ, x)`, and `χ_j(x)`.
- `SingularSturmLiouville.transmutedCos_eq_fundC`, `SingularSturmLiouville.transmutedSinc_eq_fundS`: identification of `transmutedCos` and `transmutedSinc` with `fundC` and `fundS` for real potentials `q ∈ L²(0, l)`.

**Literature-linked results**

- *theorem, close match* — Verifies without differentiating the Goursat kernel that transmutationOperator solves the Volterra Sturm-Liouville equation and proves transmutedCos = fundC and transmutedSinc = fundS. (8 declarations; Hryniv & Mykytyuk 2004; Kravchenko, Navarro & Torba 2017)

**Sources**: [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Hryniv & Mykytyuk 2004](https://doi.org/10.1023/b:mpag.0000024658.58535.74), *Transformation Operators for Sturm-Liouville Operators with Singular Potentials*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*


### Volterra Sturm–Liouville Equations, Uniqueness, and Carathéodory Equivalence

`PaperLib.Analysis.SingularSturmLiouville.VolterraSturmLiouville` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SingularSturmLiouville/VolterraSturmLiouville.lean) · 9 public theorems · 1 definitions · 441 lines

This module develops the inhomogeneous Volterra integral formulation of the Sturm–Liouville equation `-y'' + q(x) y = -g(x)` (equivalently `y'' - q(x) y = g(x)`) on `[0, l]` (`0 ≤ l`) for `q ∈ L²(0, l)`: `y(x) = y₀ + x y₁ + ∫₀ˣ (x - τ) (q(τ) y(τ) + g(τ)) dτ`.

**Main declarations**

- `SingularSturmLiouville.IsVolterraSLSol`, `SingularSturmLiouville.isVolterraSLSol_iff`, `SingularSturmLiouville.isVolterraSLSol_sub_spectral_iff`: inhomogeneous Volterra Sturm–Liouville solution predicate on `[0, l]` and spectral-shift equivalence.
- `SingularSturmLiouville.eq_of_volterra_sl`: uniqueness on `[0, l]` for `q ∈ L²(0, l)` and any interval-integrable forcing `g`.
- `SingularSturmLiouville.isSturmLiouvilleSol_of_isVolterraSLSol`, `SingularSturmLiouville.eq_linear_comb_fund_of_isVolterraSLSol`: conversion from Volterra solutions with real `q ∈ L²(0, l)` to Savchuk–Shkalikov Carathéodory pairs and `{fundC, fundS}` linear combinations.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of Volterra Sturm-Liouville solutions, equivalence with IsSturmLiouvilleSol, and linear-combination representation in terms of (fundC, fundS). (9 declarations; Gripenberg, Londen & Staffans 1990; Amrein, Hinz & Pearson 2005)

**Sources**: [Walter 1970](https://doi.org/10.1007/978-3-642-86405-6), *Differential and Integral Inequalities*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Amrein, Hinz & Pearson 2005](https://doi.org/10.1007/3-7643-7359-8), *Sturm-Liouville Theory*


