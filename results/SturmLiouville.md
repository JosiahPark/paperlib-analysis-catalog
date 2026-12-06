# Sturm Liouville

Area `PaperLib.Analysis.SturmLiouville` of DeepMind's PaperLib: 25 modules, 721 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Ambarzumyan` | 10 | Ambarzumyan's Inverse Spectral Theorem for Regular Sturm–Liouville Operators |
| `Basic` | 33 | Regular Sturm–Liouville Energy Space, Agmon Inequality, and Spectral Theory |
| `CharacteristicZeros` | 5 | Characteristic-Zero Approximation and Multiplicity Conservation for NSBF Expansions |
| `Defs` | 79 | Three-Coefficient Sturm–Liouville Operators: Definitions, Weighted `L²`, and Maximal Operator |
| `FundamentalSolutions` | 38 | Carathéodory Fundamental Solutions of Regular Sturm–Liouville Equations |
| `HalfLine` | 88 | Half-Line Sturm–Liouville Equations, Wronskians, and Regular Fundamental Pairs |
| `LegendreBessel` | 81 | Divided Spherical Bessel Functions, Bauer–Gegenbauer Integrals, and Legendre–Bessel Series |
| `NeumannBessel` | 58 | Neumann Series of Spherical Bessel Functions for Regular Sturm–Liouville Solutions |
| `NeumannBesselBounds` | 23 | Remainder Estimates and Uniform Convergence for NSBF Expansions |
| `Operator` | 53 | Regular Sturm–Liouville Operators and Weak-to-Classical Regularity |
| `Perturbation` | 17 | Sturm Oscillation, Spectral Simplicity, and Fréchet Differentiability of Eigenvalues |
| `PrincipalEigenvalue` | 15 | Positive Eigenvalue and Eigenfunction of Singular One-Dimensional Sturm–Liouville Operators |
| `Prufer` | 2 | Initial-Value Shooting and Sturm's Oscillation Theorem |
| `PruferComparison` | 6 | Prüfer Root Counting and $L^1$ Phase Comparison |
| `PruferCore` | 41 | Integral Prüfer Polar Coordinates: Core ODE Uniqueness and Phase Representation |
| `SchrodingerKernel` | 30 | One-Dimensional Helmholtz Green's Kernel and Sharp Schrödinger Energy Lower Bounds |
| `SobolevBounds` | 18 | Weighted One-Dimensional Sobolev Bounds and Uniformly Local Potential Estimates |
| `Spectra` | 31 | Regular Sturm–Liouville Boundary-Value Spectra |
| `SpectralAsymptotics` | 18 | Terminal Solutions, Spectral Entirety, and Spatial Zero Finiteness |
| `StripAsymptotics` | 1 | Horizontal-Strip High-Frequency Asymptotics for Sturm–Liouville Solutions |
| `TailVolterra` | 42 | Oscillatory Tail Volterra Integral Equations and Liouville–Green Asymptotics |
| `Transmutation` | 14 | Goursat and Povzner–Levitan Transmutation Kernels |
| `TransmutationIntegral` | 6 | Povzner–Levitan Transmutation Integral Representations |
| `WeightedHardy` | 9 | Power-Weighted One-Dimensional Hardy Inequalities on `(0, 1)` |
| `Witnesses` | 3 | Concrete Spectral Witnesses on `(0, π)` |

### Ambarzumyan's Inverse Spectral Theorem for Regular Sturm–Liouville Operators

`PaperLib.Analysis.SturmLiouville.Ambarzumyan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Ambarzumyan.lean) · 10 public theorems · 0 definitions · 890 lines

This module establishes V. A. Ambarzumyan's inverse spectral theorem (1929) for regular Sturm–Liouville boundary value problems $$-u''(x) + q(x) u(x) = \lambda u(x)$$ on bounded intervals $[a, b]$ ($a < b$) under Neumann boundary conditions $u'(a) = u'(b) = 0$:

1. **Interval Riemann–Lebesgue lemma**: for any real-valued $f \in L^1(a, b)$, $\int_a^b f(x) \cos(\omega x)\,\mathrm{d}x \to 0$ and $\int_a^b f(x) \sin(\omega x)\,\mathrm{d}x \to 0$ as $\lvert\omega\rvert \to \infty$.
2. **Duhamel identity and high-frequency mean-zero law**: if $q \in L^1(a, b)$ admits nontrivial Carathéodory Neumann solutions at $\lambda_n = \bigl(n\pi / (b - a)\bigr)^2$ for all $n \ge 1$, variation of parameters yields $\int_a^b q(x)\,\mathrm{d}x = 0$.
3. **Ground-state Riccati rigidity**: if $q \in L^1(a, b)$ has $\int_a^b q(x)\,\mathrm{d}x \le 0$ and admits a zero-free Carathéodory Neumann solution at $\lambda_0 = 0$, integration by parts on $u_0'(x) / u_0(x)$ forces $u_0' \equiv 0$ and $q = 0$ almost everywhere on $(a, b)$.
4. **Ambarzumyan's theorem in $L^1(a, b)$, $C([a, b])$, and $L^2(a, b)$**: full inverse uniqueness at the free Neumann spectrum, including the iff characterization `eigval Real.pi_pos (Real.pi / 2) (Real.pi / 2) q n = n ^ 2` for all $n \in \mathbb{N}$ if and only if $q = 0$ in `IntervalL2 0 Real.pi`.

**Main declarations**

- `SturmLiouville.tendsto_intervalIntegral_mul_cos_cocompact`, `SturmLiouville.tendsto_intervalIntegral_mul_sin_cocompact`: interval Riemann–Lebesgue limits.
- `SturmLiouville.integral_eq_zero_of_neumann_modes`: high-frequency Neumann modes at $\bigl(n\pi / (b - a)\bigr)^2$ force $\int_a^b q(x)\,\mathrm{d}x = 0$.
- `SturmLiouville.ae_eq_zero_of_ground_neumann_mode`: a zero-free Neumann ground mode at $\lambda_0 = 0$ together with $\int_a^b q(x)\,\mathrm{d}x \le 0$ forces $q = 0$ a.e. on $(a, b)$.
- `SturmLiouville.ambarzumyan_ae_eq_zero`, `SturmLiouville.ambarzumyan_ae_eq_zero_Ioo_pi`, `SturmLiouville.ambarzumyan_eqOn_zero_Icc_pi`: $L^1$ and continuous Ambarzumyan theorems.
- `SturmLiouville.eq_zero_of_neumann_eigval_eq`, `SturmLiouville.eq_zero_of_neumann_eigval_Ioo_pi`, `SturmLiouville.neumann_eigval_Ioo_pi_eq_sq_iff`: variational $L^2$ Ambarzumyan theorems.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Ambarzumyan. (10 declarations; Ambarzumian 1929; Borg 1946; Rundell & Sacks 1992)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Ambarzumian 1929](https://doi.org/10.1007/bf01330827), *Über eine Frage der Eigenwerttheorie*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*; [Rundell & Sacks 1992](https://doi.org/10.1090/s0025-5718-1992-1106979-0), *Reconstruction techniques for classical inverse Sturm-Liouville problems*


### Regular Sturm–Liouville Energy Space, Agmon Inequality, and Spectral Theory

`PaperLib.Analysis.SturmLiouville.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Basic.lean) · 33 public theorems · 17 definitions · 1,472 lines

Flags: 1 formalization caveat

Foundational variational spectral theory for regular Sturm–Liouville operators `L[q] u = -u'' + q u` on a bounded open interval `(a, b) ⊂ ℝ` (`a < b`) with real potential `q ∈ L²(a, b)` and separated boundary conditions `u(a) cos α + u'(a) sin α = 0`, `u(b) cos β + u'(b) sin β = 0` (`α, β ∈ ℝ`):

1. **Separated-boundary Sobolev energy space (`EnergySpace`)**: closed Hilbert subspace `V_{α,β}(a, b) ⊆ W^{1,2}(a, b)` containing `W^{1,2}_0(a, b)`, with compact dense infinite-dimensional embedding `energyValL : EnergySpace hab α β →L[ℝ] L²(a, b)` and continuous representative map `energyRepL : EnergySpace hab α β →L[ℝ] C([a, b], ℝ)`.
2. **One-dimensional Agmon inequality**: pointwise `L^∞([a, b])` control `ũ(x)² ≤ (b - a)⁻¹ ‖u‖²_{L²} + 2 ‖u‖_{L²} ‖u'‖_{L²}` and its `ε`-weighted Young form on `W^{1,2}(a, b)`.
3. **Bilinear form and uniform shifted coercivity**: continuous symmetric bilinear form `slBilinForm hab α β q` on `EnergySpace hab α β`, explicit shift `coerciveShift a b α β R > 0` uniformly over `‖q‖_{L²} ≤ R`, and coercive lower bound `(1 / 2) ‖u‖²_{W^{1,2}} ≤ B_q(u, u) + c₀ ‖u‖²_{L²}`.
4. **Compact coercive spectral sequence, Courant–Fischer min-max, and `L²`-continuity**: nondecreasing divergent eigenvalues `eigval hab α β q : ℕ → ℝ`, eigenfunctions `eigvec hab α β q : ℕ → EnergySpace hab α β`, orthonormal Hilbert basis `eigenBasis hab α β q` of `L²(a, b)`, Courant–Fischer min-max `courantFischer_slBilinForm`, `L²`-continuity `continuous_eigval`, and constant-potential shift `eigval_add_const`.
5. **`W^{2,2}(a, b)` regularity and uniform eigenfunction bound**: lifting weak solutions of `B_q(u, ·) = ⟪f, ·⟫_{L²}` to `W^{2,2}(a, b)` solving `-w'' + q w = f` almost everywhere with separated boundary conditions, and a uniform `W^{2,2}(a, b)` bound for `L²`-normalized eigenfunctions.

**Main declarations**

- `SturmLiouville.IntervalDomain`, `SturmLiouville.IntervalL2`, `SturmLiouville.IntervalH1`, `SturmLiouville.energySubmodule`, `SturmLiouville.EnergySpace`, `SturmLiouville.energyValL`, `SturmLiouville.energyRepL`, `SturmLiouville.isCompactOperator_energyValL`, `SturmLiouville.denseRange_energyValL`.
- `SturmLiouville.sq_intervalRepresentativeL_le_agmon`, `SturmLiouville.sq_intervalRepresentativeL_le_eps`.
- `SturmLiouville.boundaryPairing`, `SturmLiouville.l2InnerForm`, `SturmLiouville.slBilinForm`, `SturmLiouville.exists_coercive_shift_slBilinForm`, `SturmLiouville.coerciveShift`, `SturmLiouville.isCoercive_slBilinForm_add_coerciveShift`, `SturmLiouville.half_norm_sq_le_slBilinForm_add_coerciveShift`.
- `SturmLiouville.eigval`, `SturmLiouville.eigvec`, `SturmLiouville.eigenBasis`, `SturmLiouville.monotone_eigval`, `SturmLiouville.tendsto_eigval_atTop`, `SturmLiouville.slBilinForm_eigvec`, `SturmLiouville.neg_coerciveShift_le_eigval_zero`, `SturmLiouville.courantFischer_slBilinForm`, `SturmLiouville.continuous_eigval`, `SturmLiouville.eigval_add_const`.
- `SturmLiouville.exists_wkp_two_of_slBilinForm_eq`, `SturmLiouville.exists_norm_wkp_two_le_of_eigenpair`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Basic. (33 declarations; Davies 1995; Agmon 2010; Prüfer 1926; Fulton & Pruess 1994)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*


### Characteristic-Zero Approximation and Multiplicity Conservation for NSBF Expansions

`PaperLib.Analysis.SturmLiouville.CharacteristicZeros` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/CharacteristicZeros.lean) · 5 public theorems · 0 definitions · 1,148 lines

High-imaginary zero-free horizontal strips, trigonometric root-disk separation bounds, and Rouché-based uniform closeness and multiplicity conservation for the characteristic zeros of the Neumann series of spherical Bessel functions (NSBF) approximations $\varphi_N(\rho, L)$ and $S_N(\rho, L)$ relative to $\varphi(\rho, L)$ and $S(\rho, L)$ for regular Sturm–Liouville problems $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$.

**Main declarations**

- `SturmLiouville.exists_zero_free_high_im_phiSol`, `SturmLiouville.exists_zero_free_high_im_sinSol`: horizontal strip thresholds $B_0 > 0$ and truncation orders $N_0$ beyond which $\varphi$, $\varphi_N$, $S$, and $S_N$ never vanish.
- `SturmLiouville.exists_nsbfPhi_zeros_close`, `SturmLiouville.exists_nsbfSin_zeros_close`, `SturmLiouville.exists_nsbf_zeros_close`: uniform $\varepsilon$-approximation of all zeros with no extraneous roots, conservation of multiplicity on the compact interior disk, and exact simple-root bijection on the asymptotic tail.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / CharacteristicZeros. (5 declarations; Kravchenko, Navarro & Torba 2017; Pogány & Süli 2009; Fulton & Pruess 1994)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ascher, Mattheij & Russell 1995](https://doi.org/10.1137/1.9781611971231), *Numerical Solution of Boundary Value Problems for Ordinary Differential Equations*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Pogány & Süli 2009](https://doi.org/10.1090/s0002-9939-09-09796-2), *Integral representation for Neumann series of Bessel functions*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*


### Three-Coefficient Sturm–Liouville Operators: Definitions, Weighted `L²`, and Maximal Operator

`PaperLib.Analysis.SturmLiouville.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Defs.lean) · 79 public theorems · 16 definitions · 1,259 lines

This module develops the foundational definitions and basic measure-theoretic, uniformly local $L^1$, weight-neutralizer, and maximal-operator API for three-coefficient Sturm–Liouville differential expressions $$\tau f = \frac{1}{r}\bigl(-(p f')' + q f\bigr)$$ on $\mathbb{R}$ acting in the weighted Hilbert space $L^2_r(\mathbb{R}) = L^2(\mathbb{R}; r\,\mathrm{d}x)$.

**Main declarations**

- **Unit-interval uniformly local $L^1$ space (`MeasureTheory`)**: `MeasureTheory.eUnitUlocL1Norm`, `MeasureTheory.unitUlocL1Norm`, `MeasureTheory.MemUnitUlocL1`, `MeasureTheory.eUnitUlocL1Norm_le_eUlocLpNorm`, `MeasureTheory.eUlocLpNorm_le_two_mul_eUnitUlocL1Norm`, `MeasureTheory.memUnitUlocL1_iff_memUlocLp`, `MeasureTheory.MemUnitUlocL1.of_memLp`, `MeasureTheory.MemUnitUlocL1.posPart`, `MeasureTheory.MemUnitUlocL1.negPart`, `MeasureTheory.MemUnitUlocL1.abs`, `MeasureTheory.unitUlocL1Norm_const`, `MeasureTheory.memUnitUlocL1_const`, `MeasureTheory.not_memUnitUlocL1_id`.
- **Weighted measure and $L^2_r(\mathbb{R})$ (`MeasureTheory.SturmLiouville`)**: `MeasureTheory.SturmLiouville.weightedMeasure`, `MeasureTheory.SturmLiouville.WeightedL2`, `MeasureTheory.SturmLiouville.weightedMeasure_absolutelyContinuous`, `MeasureTheory.SturmLiouville.volume_absolutelyContinuous_weightedMeasure`, `MeasureTheory.SturmLiouville.ae_weightedMeasure_iff_ae_volume`, `MeasureTheory.SturmLiouville.sigmaFinite_weightedMeasure`, `MeasureTheory.SturmLiouville.norm_sq_weightedL2_eq_integral`, `MeasureTheory.SturmLiouville.inner_weightedL2_eq_integral`, `MeasureTheory.SturmLiouville.memLp_two_weightedMeasure_iff`, `MeasureTheory.SturmLiouville.nontrivial_weightedL2`.
- **Coefficient hypotheses and weight neutralizers (`MeasureTheory.SturmLiouville`)**: `MeasureTheory.SturmLiouville.StandardCoeff`, `MeasureTheory.SturmLiouville.LimitPointHyp`, `MeasureTheory.SturmLiouville.LimitPointHyp.mk'`, `MeasureTheory.SturmLiouville.essInf_ofReal_pos_iff`, `MeasureTheory.SturmLiouville.neutralizerSet`, `MeasureTheory.SturmLiouville.volume_neutralizerSet_inv_eq_zero`, `MeasureTheory.SturmLiouville.exists_const_volume_neutralizerSet_lt`.
- **Maximal Sturm–Liouville operator and negative-form cone (`MeasureTheory.SturmLiouville`)**: `MeasureTheory.SturmLiouville.diffExpr`, `MeasureTheory.SturmLiouville.IsMaxDomainRep`, `MeasureTheory.SturmLiouville.ae_differentiableAt_of_locallyAbsolutelyContinuousOn`, `MeasureTheory.SturmLiouville.eq_of_continuous_of_ae_eq`, `MeasureTheory.SturmLiouville.maximalDomain`, `MeasureTheory.SturmLiouville.maximalOp`, `MeasureTheory.SturmLiouville.acRep`, `MeasureTheory.SturmLiouville.quasiDeriv`, `MeasureTheory.SturmLiouville.maximalOp_apply_ae`, `MeasureTheory.SturmLiouville.maximalOp_apply_eq_toLp`, `MeasureTheory.SturmLiouville.mem_maximalOp_domain_iff`, `MeasureTheory.SturmLiouville.negFormCone`.
- **Intended-domain non-vacuity witnesses (`MeasureTheory.SturmLiouville`)**: `MeasureTheory.SturmLiouville.limitPointHyp_one_zero_one`, `MeasureTheory.SturmLiouville.gaussianMemMaximalOpDomain`, `MeasureTheory.SturmLiouville.gaussianMaximalOpDomain_ne_zero`, `MeasureTheory.SturmLiouville.maximalOp_gaussian_apply_ae`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Defs. (79 declarations; Davies 1995; Zettl 1975; Niessen & Zettl 1992; Ikebe & Kato 1962)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Zettl 1975](https://doi.org/10.1216/rmj-1975-5-3-453), *Formally self-adjoint quasi-differential operators*; [Niessen & Zettl 1992](https://doi.org/10.1112/plms/s3-64.3.545), *Singular Sturm-Liouville Problems: The Friedrichs Extension and Comparison of Eigenvalues*; [Ikebe & Kato 1962](https://doi.org/10.1007/bf00253334), *Uniqueness of the self-adjoint extension of singular elliptic differential operators*


### Carathéodory Fundamental Solutions of Regular Sturm–Liouville Equations

`PaperLib.Analysis.SturmLiouville.FundamentalSolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/FundamentalSolutions.lean) · 38 public theorems · 14 definitions · 1,475 lines

Existence, uniqueness, Duhamel integral equation, Wronskian constancy, spectral parity, and reality for Carathéodory ($W^{2,2}(0, L)$) solutions of $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$.

**Main declarations**

- `SturmLiouville.IsCaratheodorySol`, `SturmLiouville.duhamelStep`, `SturmLiouville.cauchyBase`, `SturmLiouville.cauchyPicard`, `SturmLiouville.cauchySol`, `SturmLiouville.cauchySolDeriv`, `SturmLiouville.phiSol`, `SturmLiouville.phiDeriv`, `SturmLiouville.sinSol`, `SturmLiouville.sinDeriv`, `SturmLiouville.termSol`, `SturmLiouville.termDeriv`, `SturmLiouville.expSol`, `SturmLiouville.expDeriv`.
- `SturmLiouville.cauchySol_eq_duhamel`, `SturmLiouville.isCaratheodorySol_cauchySol`, `SturmLiouville.eq_cauchySol_of_isCaratheodorySol`, `SturmLiouville.wronskian_isCaratheodorySol_const`, `SturmLiouville.phiSol_mul_sinDeriv_sub_phiDeriv_mul_sinSol`, `SturmLiouville.cauchySol_neg_rho`, `SturmLiouville.cauchySol_im_eq_zero_of_sq_im_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / FundamentalSolutions. (38 declarations; Borg 1946; Kravchenko, Navarro & Torba 2017; Prüfer 1926)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*


### Half-Line Sturm–Liouville Equations, Wronskians, and Regular Fundamental Pairs

`PaperLib.Analysis.SturmLiouville.HalfLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/HalfLine.lean) · 88 public theorems · 18 definitions · 1,383 lines

This module develops the general theory of complex-valued second-order Sturm–Liouville equations on the half-line $[0, \infty)$: $$-(p(x) u'(x))' - q(x) u(x) = z u(x), \qquad x \in [0, \infty),\; z \in \mathbb{C},$$ with real regular coefficients $p \in C^1([0, \infty))$, $p(x) > 0$, and $q \in C([0, \infty))$.

**Main declarations**

- `SturmLiouville.BoundaryParam`, `SturmLiouville.satisfiesBCZero`, `SturmLiouville.satisfiesBCZero_iff_det_zero`: boundary condition parameter at $x = 0$ (Robin/Neumann $\alpha \in \mathbb{R}$ or Dirichlet $\alpha = \infty$) and its linear, conjugation, and determinantal characterizations.
- `SturmLiouville.IsRegularCoeff`, `SturmLiouville.isRegularCoeff_iff`: regularity predicate $p \in C^1([0, \infty))$, $p > 0$, $q \in C([0, \infty))$ with derivative and continuity projections.
- `SturmLiouville.IsSolOn`, `SturmLiouville.IsSol`, `SturmLiouville.IsSolOn.conj`: quasi-derivative solution predicates on intervals $I \subseteq [0, \infty)$ and $[0, \infty)$, closure under vector-space operations and complex conjugation, and $C^2$ regularity.
- `SturmLiouville.wronskian`, `SturmLiouville.IsSolOn.wronskian_eq`, `SturmLiouville.IsSolOn.eqOn_of_init`, `SturmLiouville.IsSolOn.eq_linear_comb_of_wronskian_ne_zero`, `SturmLiouville.IsSolOn.wronskian_eq_zero_iff_proportional`: weighted Wronskian $\{u, v\} = p(u' v - u v')$, constancy on order-connected intervals, Grönwall Cauchy uniqueness, basis expansion, and linear-dependence dichotomy.
- `SturmLiouville.solIVP`, `SturmLiouville.solIVPDeriv`, `SturmLiouville.isSol_solIVP`, `SturmLiouville.eqOn_solIVP_of_isSol`, `SturmLiouville.exists_isSol_eqOn_of_isSolOn_Ici`, `SturmLiouville.solIVP_conj`, `SturmLiouville.solIVPDeriv_conj`, `SturmLiouville.differentiable_solIVP_param`, `SturmLiouville.differentiable_solIVPDeriv_param`: global Cauchy IVP existence, uniqueness, tail-to-half-line extension, conjugation symmetry, and entire dependence on $z \in \mathbb{C}$.
- `SturmLiouville.regPhi`, `SturmLiouville.regPhiDeriv`, `SturmLiouville.regTheta`, `SturmLiouville.regThetaDeriv`, `SturmLiouville.wronskian_regPhi_regTheta`, `SturmLiouville.eq_smul_regPhi_of_isSol_of_satisfiesBCZero`, `SturmLiouville.IsSolOn.green_identity`, `SturmLiouville.neg_im_mul_regPhiDeriv_mul_conj_regPhi`, `SturmLiouville.neg_im_mul_regThetaDeriv_mul_conj_regTheta`: canonical regular fundamental pair $(\varphi_z, \theta_z)$ with $\{\varphi_z, \theta_z\} \equiv 1$, Green's identity, and the imaginary-part boundary identities.
- `SturmLiouville.isRegularCoeff_one_one`, `SturmLiouville.regPhi_one_one_finite_zero_eq`, `SturmLiouville.regTheta_one_one_finite_zero_eq`, `SturmLiouville.regPhi_one_one_dirichlet_zero_eq`, `SturmLiouville.regTheta_one_one_dirichlet_zero_eq`, `SturmLiouville.wronskian_regPhi_regTheta_one_one`: explicit constant-coefficient example for $p \equiv 1$, $q \equiv 1$ at $z = 0$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / HalfLine. (88 declarations; Niessen & Zettl 1992; Zettl 1975; Ikebe & Kato 1962)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Niessen & Zettl 1992](https://doi.org/10.1112/plms/s3-64.3.545), *Singular Sturm-Liouville Problems: The Friedrichs Extension and Comparison of Eigenvalues*; [Zettl 1975](https://doi.org/10.1216/rmj-1975-5-3-453), *Formally self-adjoint quasi-differential operators*; [Ikebe & Kato 1962](https://doi.org/10.1007/bf00253334), *Uniqueness of the self-adjoint extension of singular elliptic differential operators*


### Divided Spherical Bessel Functions, Bauer–Gegenbauer Integrals, and Legendre–Bessel Series

`PaperLib.Analysis.SturmLiouville.LegendreBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/LegendreBessel.lean) · 81 public theorems · 9 definitions · 1,480 lines

Complex-analytic theory of `Complex.dividedSphericalBesselJ`, parity and entirety of spherical Bessel functions, the half-integer `Complex.besselJ` bridge, Bauer–Gegenbauer Fourier–Legendre integrals, horizontal-strip kernel bounds, and $L^2(-1, 1)$ Legendre–Bessel Parseval series.

**Main declarations**

- `Complex.dividedSphericalBesselJ`, `Complex.mul_dividedSphericalBesselJ`, `Complex.dividedSphericalBesselJ_eq_div`, `Complex.dividedSphericalBesselJ_neg`, `Complex.differentiable_sphericalBesselJReg`, `Complex.differentiable_dividedSphericalBesselJ`, `Complex.sphericalBesselJ_ofReal_eq_sqrt_mul_besselJ`, `Complex.sphericalBesselJ_eq_cpow_mul_besselJ`.
- `Polynomial.integral_exp_mul_legendre`, `Polynomial.integral_cos_mul_legendre_even`, `Polynomial.integral_sin_mul_legendre_odd`, `Polynomial.integral_mul_sphericalBesselJ_zero_mul_legendre_odd`.
- `Complex.norm_cos_mul_le_cosh`, `Complex.norm_sin_mul_le_cosh`, `Complex.norm_mul_sphericalBesselJ_zero_le_cosh`.
- `MeasureTheory.legendreMoment`, `MeasureTheory.legendreFourCoeff`, `MeasureTheory.legendreEvenPart`, `MeasureTheory.legendreOddPart`, `MeasureTheory.legendreEvenProj`, `MeasureTheory.legendreOddProj`, `MeasureTheory.legendreEvenTail`, `MeasureTheory.legendreOddTail`, `MeasureTheory.hasSum_legendreMoment_sq`, `MeasureTheory.tendsto_legendreEvenTail`, `MeasureTheory.tendsto_legendreOddTail`, `MeasureTheory.norm_integral_cos_sub_sum_le`, `MeasureTheory.norm_integral_sin_sub_sum_le`, `MeasureTheory.hasSum_legendre_sphericalBesselJ_even`, `MeasureTheory.hasSum_legendre_sphericalBesselJ_odd`, `MeasureTheory.hasSum_legendre_dividedSphericalBesselJ`, `MeasureTheory.tendstoUniformlyOn_strip_legendre_cos`, `MeasureTheory.norm_integral_cos_le_of_im_ne_zero`, `MeasureTheory.norm_integral_sin_le_of_im_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / LegendreBessel. (81 declarations; Pogány & Süli 2009; Kravchenko, Navarro & Torba 2017)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Pogány & Süli 2009](https://doi.org/10.1090/s0002-9939-09-09796-2), *Integral representation for Neumann series of Bessel functions*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*


### Neumann Series of Spherical Bessel Functions for Regular Sturm–Liouville Solutions

`PaperLib.Analysis.SturmLiouville.NeumannBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/NeumannBessel.lean) · 58 public theorems · 10 definitions · 1,046 lines

Neumann series of spherical Bessel functions (NSBF) representations for the Carathéodory fundamental solutions $\varphi(\rho, x)$, $S(\rho, x)$, $T(\rho, x)$ and their spatial derivatives $\varphi'(\rho, x)$, $S'(\rho, x)$ of regular Sturm–Liouville equations $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$, together with starting-coefficient identities and potential recovery formulas, proved under standard Lean axioms.

**Main declarations**

- `SturmLiouville.nsbfPhiCoeff`, `SturmLiouville.nsbfSinCoeff`, `SturmLiouville.nsbfPhiDerivCoeff`, `SturmLiouville.nsbfSinDerivCoeff`, `SturmLiouville.nsbfTermCoeff`, `SturmLiouville.nsbfPhiPartial`, `SturmLiouville.nsbfSinPartial`, `SturmLiouville.nsbfPhiDerivPartial`, `SturmLiouville.nsbfSinDerivPartial`, `SturmLiouville.nsbfTermPartial`.
- `SturmLiouville.hasSum_phiSol_nsbf`, `SturmLiouville.hasSum_sinSol_nsbf`, `SturmLiouville.hasSum_sinSol_nsbf_of_ne_zero`, `SturmLiouville.hasSum_phiDeriv_nsbf`, `SturmLiouville.hasSum_sinDeriv_nsbf`, `SturmLiouville.hasSum_sinDeriv_nsbf_of_ne_zero`, `SturmLiouville.hasSum_termSol_nsbf`, `SturmLiouville.hasSum_termSol_nsbf_of_ne_zero`, `SturmLiouville.hasSum_termSol_nsbf_centered`, `SturmLiouville.hasSum_termSol_nsbf_centered_of_ne_zero`.
- `SturmLiouville.nsbfPhiCoeff_zero_eq`, `SturmLiouville.nsbfSinCoeff_zero_eq`, `SturmLiouville.nsbfPhiDerivCoeff_zero_eq`, `SturmLiouville.nsbfSinDerivCoeff_zero_eq`, `SturmLiouville.nsbfSinDerivCoeff_zero_eq_deriv`, `SturmLiouville.hasDerivAt_nsbfPhiCoeff_zero`, `SturmLiouville.hasDerivAt_nsbfPhiCoeff_zero_deriv`, `SturmLiouville.eq_div_nsbfPhiCoeff_zero_add_one`, `SturmLiouville.hasDerivAt_mul_nsbfSinCoeff_zero`, `SturmLiouville.hasDerivAt_mul_nsbfSinCoeff_zero_deriv`, `SturmLiouville.eq_div_mul_nsbfSinCoeff_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / NeumannBessel. (58 declarations; Kravchenko, Navarro & Torba 2017; Pogány & Süli 2009; Rundell & Sacks 1992)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ascher, Mattheij & Russell 1995](https://doi.org/10.1137/1.9781611971231), *Numerical Solution of Boundary Value Problems for Ordinary Differential Equations*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Pogány & Süli 2009](https://doi.org/10.1090/s0002-9939-09-09796-2), *Integral representation for Neumann series of Bessel functions*; [Rundell & Sacks 1992](https://doi.org/10.1090/s0025-5718-1992-1106979-0), *Reconstruction techniques for classical inverse Sturm-Liouville problems*


### Remainder Estimates and Uniform Convergence for NSBF Expansions

`PaperLib.Analysis.SturmLiouville.NeumannBesselBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/NeumannBesselBounds.lean) · 23 public theorems · 0 definitions · 688 lines

Horizontal-strip remainder estimates, $\mathrm{Re}\,\rho$-independent real-axis truncation bounds, and horizontal-strip / compact uniform convergence for the Neumann series of spherical Bessel functions (NSBF) approximations $\varphi_N$, $S_N$, $\varphi'_N$, $S'_N$, and $T_N$ of regular Sturm–Liouville equations $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$, proved under standard Lean axioms.

**Main declarations**

- `SturmLiouville.norm_phiSol_sub_nsbfPhiPartial_le`, `SturmLiouville.norm_sinSol_sub_nsbfSinPartial_le`, `SturmLiouville.norm_mul_sinSol_sub_nsbfSinPartial_le`, `SturmLiouville.norm_phiDeriv_sub_nsbfPhiDerivPartial_le`, `SturmLiouville.norm_sinDeriv_sub_nsbfSinDerivPartial_le`, `SturmLiouville.norm_mul_sinDeriv_sub_nsbfSinDerivPartial_le`, `SturmLiouville.norm_termSol_sub_nsbfTermPartial_le`, `SturmLiouville.norm_mul_termSol_sub_nsbfTermPartial_le`: explicit horizontal-strip truncation remainder bounds via Legendre–Bessel tails.
- `SturmLiouville.tendstoUniformlyOn_strip_nsbfPhiPartial`, `SturmLiouville.tendstoUniformlyOn_isCompact_nsbfPhiPartial`, `SturmLiouville.tendstoUniformlyOn_strip_nsbfSinPartial`, `SturmLiouville.tendstoUniformlyOn_isCompact_nsbfSinPartial`, `SturmLiouville.tendstoUniformlyOn_strip_nsbfPhiDerivPartial`, `SturmLiouville.tendstoUniformlyOn_isCompact_nsbfPhiDerivPartial`, `SturmLiouville.tendstoUniformlyOn_strip_nsbfSinDerivPartial`, `SturmLiouville.tendstoUniformlyOn_isCompact_nsbfSinDerivPartial`, `SturmLiouville.tendstoUniformlyOn_strip_nsbfTermPartial`, `SturmLiouville.tendstoUniformlyOn_isCompact_nsbfTermPartial`: uniform convergence on horizontal strips $|\mathrm{Im}\,\rho| \le B$ and compact subsets of $\mathbb{C}$.
- `SturmLiouville.exists_nsbfPhi_real_remainder_bound`, `SturmLiouville.exists_nsbfPhi_real_remainder_strict_bound`, `SturmLiouville.exists_nsbfSin_real_remainder_bound`, `SturmLiouville.exists_nsbfSin_real_remainder_strict_bound`, `SturmLiouville.exists_nsbfTerm_real_remainder_bound`: $\mathrm{Re}\,\rho$-independent real-axis remainder estimates tending to $0$ as $N \to \infty$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / NeumannBesselBounds. (23 declarations; Kravchenko, Navarro & Torba 2017; Pogány & Süli 2009; Bennewits 1989)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Pogány & Süli 2009](https://doi.org/10.1090/s0002-9939-09-09796-2), *Integral representation for Neumann series of Bessel functions*; [Bennewits 1989](https://doi.org/10.1112/plms/s3-59.2.294), *Spectral Asymptotics for Sturm-Liouville Equations*


### Regular Sturm–Liouville Operators and Weak-to-Classical Regularity

`PaperLib.Analysis.SturmLiouville.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Operator.lean) · 53 public theorems · 18 definitions · 1,482 lines

Flags: 1 formalization caveat

Regular Sturm–Liouville boundary-value problems on `[a, b]` (`a < b`): `-(p u')' + q u = w g`, `u(a) = u(b) = 0`, with continuous `p, w > 0` and `q ≥ 0`.

**Main declarations**

- `SturmLiouville.RegularOperator`, `pMin`, `pMax`, `wMin`, `wMax`, `qMax`, `pInvEssSup_eq`.
- `weightedMeasure`, `WeightedL2`, `IntervalW120`, `l2Equiv`, `inner_weightedL2_eq_integral`, `valueWeightedL`, `isCompactOperator_valueWeightedL`, `denseRange_valueWeightedL`, `injective_valueWeightedL`, `valueWeightedL_ne_zero`, `not_finiteDimensional_weightedL2`.
- `energyForm`, `norm_value_sq_le_interval_sq_mul_norm_gradient_sq`, `isCoercive_energyForm`, `abs_intervalRepresentativeL_sq_le_energyForm`, `norm_intervalRepresentativeL_le_sqrt_energy`, `solutionMap`, `solutionOp`.
- `toWeightedL2`, `constOneWeightedL2`, `exists_quasiDeriv_of_solutionMap`, `isSturmLiouvilleSolOn_of_weakEigenpair`, `contDiffOn_two_of_solutionMap`, `solutionMap_eq_of_quasiDeriv`.
- `nonneg_of_weak_nonneg`, `landscape_pos_Ioo`, `eigenfunction_abs_le_mul_landscape`.
- `constLaplacianOp`, `not_mem_w1p0Submodule_const_one`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Operator. (53 declarations; Davies 1995; Fulton 1977; Walter 1973)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Zettl 1975](https://doi.org/10.1216/rmj-1975-5-3-453), *Formally self-adjoint quasi-differential operators*; [Fulton 1977](https://doi.org/10.1017/s030821050002521x), *Two-point boundary value problems with eigenvalue parameter contained in the boundary conditions*; [Walter 1973](https://doi.org/10.1007/bf01177870), *Regular eigenvalue problems with eigenvalue parameter in the boundary condition*


### Sturm Oscillation, Spectral Simplicity, and Fréchet Differentiability of Eigenvalues

`PaperLib.Analysis.SturmLiouville.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Perturbation.lean) · 17 public theorems · 6 definitions · 1,339 lines

This module bridges the variational spectral theory (`PaperLib.Analysis.SturmLiouville.Basic`) and integral Prüfer oscillation theory (`PaperLib.Analysis.SturmLiouville.Prufer`) for regular Sturm–Liouville operators `L[q] u = -u'' + q u` on `(a, b) ⊂ ℝ` (`a < b`) with `q ∈ L²(a, b)` and separated boundary conditions `u(a) cos α + u'(a) sin α = 0`, `u(b) cos β + u'(b) sin β = 0`:

1. **`W^{2,2}(a, b)` eigenfunction lifts, simplicity, and Sturm oscillation**:
- `eigvecWkp hab α β q n`: canonical `W^{2,2}(a, b)` lift of the `n`-th variational eigenfunction `eigvec hab α β q n`.
- `eigvec_eq_smul_of_slBilinForm_eq`: simplicity of every Sturm–Liouville eigenspace.
- `strictMono_eigval`: strict monotonicity `λ_0(q) < λ_1(q) < ⋯` for every `q ∈ L²(a, b)`.
- `sturm_oscillation`: the continuous representative of `eigvec hab α β q n` has precisely `n` roots in `(a, b)`.
2. **Continuous Fréchet differentiability of eigenvalues on `L²(a, b)`**:
- `eigvalDeriv hab α β q n : StrongDual ℝ (IntervalL2 a b)`: continuous linear functional `h ↦ ∫_a^b φ̃_n(q)(x)² h(x) dx`.
- `hasStrictFDerivAt_eigval`, `hasFDerivAt_eigval`, `continuous_eigvalDeriv`, `contDiff_eigval`: `q ↦ eigval hab α β q n` is continuously Fréchet differentiable (`ContDiff ℝ 1`) on `L²(a, b)` with Fréchet derivative `eigvalDeriv hab α β q n`.

**Main declarations**

- `SturmLiouville.eigvecWkp`, `SturmLiouville.lowerOrder_eigvecWkp`, `SturmLiouville.value_eigvecWkp`, `SturmLiouville.ae_pde_eigvecWkp`, `SturmLiouville.left_bc_eigvecWkp`, `SturmLiouville.right_bc_eigvecWkp`, `SturmLiouville.isSlOdeSolOn_eigvecWkp`.
- `SturmLiouville.eigvec_eq_smul_of_slBilinForm_eq`, `SturmLiouville.strictMono_eigval`, `SturmLiouville.sturm_oscillation`.
- `SturmLiouville.eigvalDeriv`, `SturmLiouville.eigvalDeriv_apply`, `SturmLiouville.hasStrictFDerivAt_eigval`, `SturmLiouville.hasFDerivAt_eigval`, `SturmLiouville.continuous_eigvalDeriv`, `SturmLiouville.contDiff_eigval`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Perturbation. (17 declarations; Prüfer 1926; Fulton & Pruess 1994; Borg 1946)

**Sources**: [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*


### Positive Eigenvalue and Eigenfunction of Singular One-Dimensional Sturm–Liouville Operators

`PaperLib.Analysis.SturmLiouville.PrincipalEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/PrincipalEigenvalue.lean) · 15 public theorems · 9 definitions · 1,306 lines

This module establishes the existence of a positive eigenvalue `λ₁ > 0` and a nontrivial classical eigenfunction `φ₁` for one-dimensional Dirichlet Sturm–Liouville operators

**Main declarations**

- `SturmLiouville.sturmGreenPotential`: the antiderivative `Φ(x) = ∫ s in Ioo 0 x, (P s)⁻¹`.
- `SturmLiouville.sturmGreenKernel`: the symmetric Green's kernel `Φ(min x y) * (Φ(1) - Φ(max x y)) / Φ(1)`.
- `SturmLiouville.exists_pos_eigenvalue_interval`: existence of `λ₁ > 0` and a nontrivial classical eigenfunction `φ₁` continuous on `[0, 1]` and differentiable on `(0, 1)`, with `P · φ₁'` differentiable on `(0, 1)`, solving `(P(x) φ₁'(x))' + λ₁ K(x) φ₁(x) = 0` on `(0, 1)` with `φ₁(0) = φ₁(1) = 0`.
- `SturmLiouville.exists_pos_eigenvalue_dirichlet_unit`: specialization to `P = 1, K = 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / PrincipalEigenvalue. (15 declarations; Davies 1995; Niessen & Zettl 1992; Prüfer 1926)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Niessen & Zettl 1992](https://doi.org/10.1112/plms/s3-64.3.545), *Singular Sturm-Liouville Problems: The Friedrichs Extension and Comparison of Eigenvalues*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*


### Initial-Value Shooting and Sturm's Oscillation Theorem

`PaperLib.Analysis.SturmLiouville.Prufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Prufer.lean) · 2 public theorems · 4 definitions · 732 lines

This module establishes global $L^1$ Carathéodory initial-value shooting and Sturm's oscillation theorem for regular Sturm–Liouville equations under separated boundary conditions.

**Main declarations**

- `SturmLiouville.exists_slOdeSolOn_ivp`: shooting initial-value solver for $L^1$ Sturm–Liouville equations `u'' = (q - λ) u`.
- `SturmLiouville.sturm_oscillation_ode`: Sturm's oscillation theorem showing that the `n`-th eigenfunction of an $L^2$-complete separated-boundary Sturm–Liouville problem has precisely `n` simple interior zeros in `(a, b)`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Prufer. (2 declarations; Prüfer 1926; Fulton 1977; Borg 1946)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ascher, Mattheij & Russell 1995](https://doi.org/10.1137/1.9781611971231), *Numerical Solution of Boundary Value Problems for Ordinary Differential Equations*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*; [Fulton 1977](https://doi.org/10.1017/s030821050002521x), *Two-point boundary value problems with eigenvalue parameter contained in the boundary conditions*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*


### Prüfer Root Counting and $L^1$ Phase Comparison

`PaperLib.Analysis.SturmLiouville.PruferComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/PruferComparison.lean) · 6 public theorems · 0 definitions · 514 lines

This module establishes the Prüfer interior root-counting theorem on `[a, b]` and the weak and strict Sturm–Prüfer phase comparison theorems for $L^1$ Sturm–Liouville equations.

**Main declarations**

- `SturmLiouville.hasExactRoots_of_pruferAngle_bounds`: if the Prüfer angle starts in `[0, π)` and ends in `(mπ, (m + 1)π]`, then the solution has precisely `m` interior zeros in `(a, b)`.
- `SturmLiouville.pruferAngle_le`: weak $L^1$ Prüfer phase comparison theorem.
- `SturmLiouville.pruferAngle_lt_of_open`: strict $L^1$ Prüfer phase comparison under strict inequality a.e. on a nonempty open subinterval.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / PruferComparison. (6 declarations; Prüfer 1926; Niessen & Zettl 1992)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*; [Niessen & Zettl 1992](https://doi.org/10.1112/plms/s3-64.3.545), *Singular Sturm-Liouville Problems: The Friedrichs Extension and Comparison of Eigenvalues*


### Integral Prüfer Polar Coordinates: Core ODE Uniqueness and Phase Representation

`PaperLib.Analysis.SturmLiouville.PruferCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/PruferCore.lean) · 41 public theorems · 6 definitions · 784 lines

This module develops finite interior root-counting predicates, $L^1$ Carathéodory Sturm–Liouville ODE Cauchy uniqueness and eigenvalue simplicity under separated boundary conditions, and integral Prüfer polar coordinates with upward unit-speed transversality at zeros.

**Main declarations**

- `SturmLiouville.HasExactRoots`, `SturmLiouville.HasAtMostRoots`, `SturmLiouville.HasAtLeastRoots`: finite root-counting predicates on an open interval `(a, b)`.
- `SturmLiouville.IsSlOdeSolOn`, `SturmLiouville.isSlOdeSolOn_of_wkp_two`: Carathéodory Sturm–Liouville equation `-u'' + q u = λ u` for $L^1$ potentials and its bridge from `TauCeti.Wkp` weak solutions.
- `SturmLiouville.eqOn_zero_of_isSlOdeSolOn_left`, `SturmLiouville.eqOn_zero_of_isSlOdeSolOn_right`, `SturmLiouville.eq_smul_of_isSlOdeSolOn_leftBC`: forward and backward $L^1$ Cauchy uniqueness and eigenvalue simplicity under separated boundary conditions.
- `SturmLiouville.pruferRadius`, `SturmLiouville.pruferAngle`, `SturmLiouville.continuousOn_pruferAngle`, `SturmLiouville.pruferAngle_polar_eq`, `SturmLiouville.hasDerivWithinAt_pruferAngle_of_sin_eq_zero`: integral Prüfer polar representation and upward unit-speed crossing at zeros.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / PruferCore. (41 declarations; Prüfer 1926; Walter 1973)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*; [Walter 1973](https://doi.org/10.1007/bf01177870), *Regular eigenvalue problems with eigenvalue parameter in the boundary condition*


### One-Dimensional Helmholtz Green's Kernel and Sharp Schrödinger Energy Lower Bounds

`PaperLib.Analysis.SturmLiouville.SchrodingerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/SchrodingerKernel.lean) · 30 public theorems · 3 definitions · 1,484 lines

Exact $L^t(\mathbb{R})$ calculus of the 1D free Helmholtz / Yukawa Green's kernel $K_\kappa(x) = (2\kappa)^{-1} e^{-\kappa |x|}$, the Birman–Schwinger Young–Hölder bilinear convolution inequality for $K_\kappa$, regularity and integration-by-parts theory of the Helmholtz integral solution $u = K_\kappa * h$ on $\mathbb{R}$, and sharp Thirring–Davies lower bounds for 1D Schrödinger quadratic forms $\int_{\mathbb{R}} (|f'|^2 + q |f|^2)$ with $q \in L^s(\mathbb{R})$.

**Main declarations**

- `MeasureTheory.helmholtzKernel1D`, `MeasureTheory.integral_exp_neg_mul_abs`, `MeasureTheory.lintegral_exp_neg_mul_abs`, `MeasureTheory.eLpNorm_exp_neg_mul_abs`, `MeasureTheory.eLpNorm_exp_neg_mul_abs_top`, `MeasureTheory.memLp_exp_neg_mul_abs`, `MeasureTheory.eLpNorm_helmholtzKernel1D`, `MeasureTheory.eLpNorm_helmholtzKernel1D_top`, `MeasureTheory.memLp_helmholtzKernel1D`.
- `MeasureTheory.lintegral_mul_lconvolution_helmholtzKernel1D_le`.
- `MeasureTheory.helmholtzSolve1D`, `MeasureTheory.helmholtzSolveDeriv1D`, `MeasureTheory.hasDerivAt_helmholtzSolve1D`, `MeasureTheory.locallyAbsolutelyContinuousOn_helmholtzSolveDeriv1D`, `MeasureTheory.ae_hasDerivAt_helmholtzSolveDeriv1D`, `MeasureTheory.memLp_helmholtzSolve1D`, `MeasureTheory.memLp_helmholtzSolveDeriv1D`, `MeasureTheory.integral_norm_sq_helmholtzSolve1D`, `MeasureTheory.integral_conj_mul_eq_helmholtzForm`, `MeasureTheory.eq_helmholtzSolve1D_of_second_deriv`, `MeasureTheory.helmholtzSolve1D_young_bound`.
- `MeasureTheory.lintegral_mul_norm_sq_le_energy`, `MeasureTheory.integrable_abs_mul_norm_sq_of_memLp`, `MeasureTheory.integral_abs_mul_norm_sq_le_energy`.
- `MeasureTheory.schrodinger_energy_lower_bound_of_one_lt`, `MeasureTheory.schrodinger_energy_lower_bound_one`, `MeasureTheory.schrodinger_energy_lower_bound_top`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / SchrodingerKernel. (30 declarations; Davies 1995; Laptev & Weidl 2000; Frank 2009; Ikebe & Kato 1962)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Laptev & Weidl 2000](https://doi.org/10.1007/bf02392782), *Sharp Lieb-Thirring inequalities in high dimensions*; [Frank 2009](https://doi.org/10.1007/s00220-009-0759-7), *A Simple Proof of Hardy-Lieb-Thirring Inequalities*; [Ikebe & Kato 1962](https://doi.org/10.1007/bf00253334), *Uniqueness of the self-adjoint extension of singular elliptic differential operators*


### Weighted One-Dimensional Sobolev Bounds and Uniformly Local Potential Estimates

`PaperLib.Analysis.SturmLiouville.SobolevBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/SobolevBounds.lean) · 18 public theorems · 0 definitions · 1,490 lines

This module establishes weighted one-dimensional Sobolev $L^\infty$ interpolation inequalities, local interval sup-norm estimates, two-sided vanishing sequences for continuous $L^2(\mathbb{R})$ functions, and relative form bounds for uniformly local $L^1$ potentials needed in the regularity and spectral theory of three-coefficient Sturm–Liouville operators.

**Main declarations**

- `MeasureTheory.SturmLiouville.exists_seq_tendsto_zero_of_memLp_two`: two-sided vanishing sequence in `[n, n + 1]` for continuous $L^2(\mathbb{R})$ functions.
- `MeasureTheory.SturmLiouville.norm_sq_sub_norm_sq_eq_integral`, `MeasureTheory.SturmLiouville.norm_sq_le_of_locallyAC_interval_inv_p`, `MeasureTheory.SturmLiouville.norm_sq_le_eps_of_memLp_top_interval`, `MeasureTheory.SturmLiouville.sSup_norm_sq_Icc_le_eps`: local interval weighted Sobolev bounds.
- `MeasureTheory.SturmLiouville.rpow_sub_rpow_le_of_locallyAC`, `MeasureTheory.SturmLiouville.norm_le_of_memLp_top_inv_p`, `MeasureTheory.SturmLiouville.memLp_top_of_memLp_top_inv_p`, `MeasureTheory.SturmLiouville.eLpNorm_top_le_of_memLp_top_inv_p`, `MeasureTheory.SturmLiouville.tendsto_cocompact_zero_of_memLp_top_inv_p`, `MeasureTheory.SturmLiouville.norm_le_of_memLp_eta_inv_p`, `MeasureTheory.SturmLiouville.memLp_top_of_memLp_eta_inv_p`, `MeasureTheory.SturmLiouville.eLpNorm_top_le_of_memLp_eta_inv_p`, `MeasureTheory.SturmLiouville.tendsto_cocompact_zero_of_memLp_eta_inv_p`, `MeasureTheory.SturmLiouville.exists_norm_top_sq_le_energy`: global weighted Sobolev $L^\infty$ interpolation, vanishing at infinity, and unified energy bounds.
- `MeasureTheory.SturmLiouville.exists_ray_negPart_bound_right`, `MeasureTheory.SturmLiouville.exists_ray_negPart_bound_left`, `MeasureTheory.SturmLiouville.exists_global_negPart_form_bound`: ray and global relative form bounds for negative parts of uniformly local $L^1$ potentials.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / SobolevBounds. (18 declarations; Davies 1995; Agmon 2010; Muckenhoupt 1972)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*


### Regular Sturm–Liouville Boundary-Value Spectra

`PaperLib.Analysis.SturmLiouville.Spectra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Spectra.lean) · 31 public theorems · 4 definitions · 955 lines

Boundary-value eigenpairs and spectra for the regular Sturm–Liouville equation $-y'' + q(x) y = \lambda y$ on $[0, L]$ with real-valued potential $q \in L^2(0, L)$ under Dirichlet–Dirichlet and Neumann–Dirichlet boundary conditions, proved under standard Lean axioms.

**Main declarations**

- Reality of derivatives for real $\rho^2$: `SturmLiouville.cauchySolDeriv_im_eq_zero_of_sq_im_eq_zero`, `SturmLiouville.phiDeriv_im_eq_zero_of_sq_im_eq_zero`, `SturmLiouville.sinDeriv_im_eq_zero_of_sq_im_eq_zero`, `SturmLiouville.termDeriv_im_eq_zero_of_sq_im_eq_zero`.
- Regular boundary-value spectra: `SturmLiouville.IsDirichletDirichletEigenpair`, `SturmLiouville.IsDirichletDirichletEigenvalue`, `SturmLiouville.IsNeumannDirichletEigenpair`, `SturmLiouville.IsNeumannDirichletEigenvalue`.
- Characteristic-function equivalences and eigenspace simplicity: `SturmLiouville.isDirichletDirichletEigenpair_sinSol`, `SturmLiouville.eq_smul_sinSol_of_isDirichletDirichletEigenpair`, `SturmLiouville.isDirichletDirichletEigenvalue_iff_sinSol_eq_zero`, `SturmLiouville.isDirichletDirichletEigenvalue_iff_termSol_zero_eq_zero`, `SturmLiouville.isNeumannDirichletEigenpair_phiSol`, `SturmLiouville.eq_smul_phiSol_of_isNeumannDirichletEigenpair`, `SturmLiouville.isNeumannDirichletEigenvalue_iff_phiSol_eq_zero`.
- Reality of eigenvalues and endpoint non-vanishing: `SturmLiouville.im_eq_zero_of_isDirichletDirichletEigenvalue`, `SturmLiouville.im_eq_zero_of_isNeumannDirichletEigenvalue`, `SturmLiouville.im_sq_eq_zero_of_sinSol_end_eq_zero`, `SturmLiouville.im_sq_eq_zero_of_phiSol_end_eq_zero`, `SturmLiouville.sinDeriv_end_ne_zero_of_sinSol_end_eq_zero`, `SturmLiouville.phiDeriv_end_ne_zero_of_phiSol_end_eq_zero`, `SturmLiouville.sinSol_end_ne_zero_of_phiSol_end_eq_zero`.
- Right-endpoint normalization and spectral multiplier: `SturmLiouville.isCaratheodorySol_with_termDeriv`, `SturmLiouville.phiSol_eq_phiDeriv_end_mul_termSol`, `SturmLiouville.inv_phiDeriv_end_eq_termSol_zero`, `SturmLiouville.termSol_zero_ne_zero_of_phiSol_end_eq_zero`, `SturmLiouville.phiDeriv_end_im_eq_zero_of_phiSol_end_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Spectra. (31 declarations; Borg 1946; Fulton 1977; Walter 1973; Fulton & Pruess 1994)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Borg 1946](https://doi.org/10.1007/bf02421600), *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe: Bestimmung der Differentialgleichung durch die Eigenwerte*; [Simon 1999](https://doi.org/10.2307/121061), *A New Approach to Inverse Spectral Theory, I. Fundamental Formalism*; [Gesztesy & Simon 2000](https://doi.org/10.2307/2661393), *A New Approach to Inverse Spectral Theory, II. General Real Potentials and the Connection to the Spectral Measure*; [Fulton 1977](https://doi.org/10.1017/s030821050002521x), *Two-point boundary value problems with eigenvalue parameter contained in the boundary conditions*; [Walter 1973](https://doi.org/10.1007/bf01177870), *Regular eigenvalue problems with eigenvalue parameter in the boundary condition*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*


### Terminal Solutions, Spectral Entirety, and Spatial Zero Finiteness

`PaperLib.Analysis.SturmLiouville.SpectralAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/SpectralAsymptotics.lean) · 18 public theorems · 0 definitions · 1,368 lines

Reflection properties of the right-endpoint Dirichlet fundamental solution $T(\rho, x)$, entire dependence of Carathéodory fundamental solutions and their derivatives on $\rho \in \mathbb{C}$, and finiteness of spatial zero sets of nontrivial Carathéodory solutions on $[0, L]$, proved under standard Lean axioms.

**Main declarations**

- `SturmLiouville.isCaratheodorySol_termSol`, `SturmLiouville.termSol_right`, `SturmLiouville.termDeriv_right`, `SturmLiouville.termSol_zero_eq_neg_sinSol_right`, `SturmLiouville.termSol_neg_rho`, `SturmLiouville.termSol_im_eq_zero_of_sq_im_eq_zero`.
- `SturmLiouville.differentiable_cauchySol`, `SturmLiouville.differentiable_cauchySolDeriv`, `SturmLiouville.differentiable_phiSol`, `SturmLiouville.differentiable_sinSol`, `SturmLiouville.differentiable_phiDeriv`, `SturmLiouville.differentiable_sinDeriv`, `SturmLiouville.differentiable_termSol`, `SturmLiouville.differentiable_termDeriv`, `SturmLiouville.differentiable_expSol`, `SturmLiouville.differentiable_expDeriv`.
- `SturmLiouville.finite_zero_set_of_isCaratheodorySol`, `SturmLiouville.ae_ne_zero_of_isCaratheodorySol`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / SpectralAsymptotics. (18 declarations; Bennewits 1989; Fulton & Pruess 1994; Simon 1999; Gesztesy & Simon 2000)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Bennewits 1989](https://doi.org/10.1112/plms/s3-59.2.294), *Spectral Asymptotics for Sturm-Liouville Equations*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*; [Simon 1999](https://doi.org/10.2307/121061), *A New Approach to Inverse Spectral Theory, I. Fundamental Formalism*; [Gesztesy & Simon 2000](https://doi.org/10.2307/2661393), *A New Approach to Inverse Spectral Theory, II. General Real Potentials and the Connection to the Spectral Measure*


### Horizontal-Strip High-Frequency Asymptotics for Sturm–Liouville Solutions

`PaperLib.Analysis.SturmLiouville.StripAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/StripAsymptotics.lean) · 1 public theorems · 0 definitions · 385 lines

Uniform horizontal-strip high-frequency asymptotic estimates for the canonical left-endpoint Carathéodory fundamental solutions $\varphi(\rho, x)$ and $S(\rho, x)$ of $-y'' + q(x) y = \rho^2 y$ on $[0, L]$ for real-valued $q \in L^2(0, L)$, proved under standard Lean axioms.

**Main declarations**

- `SturmLiouville.exists_strip_asymptotic_phiSol_sinSol`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / StripAsymptotics. (1 declaration; Bennewits 1989; Kravchenko, Navarro & Torba 2017; Fulton & Pruess 1994)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Bennewits 1989](https://doi.org/10.1112/plms/s3-59.2.294), *Spectral Asymptotics for Sturm-Liouville Equations*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*


### Oscillatory Tail Volterra Integral Equations and Liouville–Green Asymptotics

`PaperLib.Analysis.SturmLiouville.TailVolterra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/TailVolterra.lean) · 42 public theorems · 9 definitions · 1,281 lines

This module develops the Neumann-series solvability, $C^2$ regularity, half-line asymptotics, and holomorphic parameter dependence for oscillatory tail Volterra integral equations on $[x_0, \infty)$ and their Liouville–Green (WKB) specialization: $$\psi(x) = g(x) + \int_{y \in (x, \infty)} K(x, y)\,\rho(y)\,\psi(y)\,dy, \qquad x \ge x_0,$$ and, for $K_{\mathrm{LG}}(x, y) = (2i)^{-1}\bigl(1 - e^{-2i\Xi(x)} e^{2i\Xi(y)}\bigr)$ with real phase $\Xi' = \xi > 0$, $$\psi(x) = 1 + \int_{y \in (x, \infty)} K_{\mathrm{LG}}(x, y)\,\rho(y)\,\psi(y)\,dy, \qquad x \ge x_0.$$

**Main declarations**

- `SturmLiouville.tailVolterraOp`, `SturmLiouville.tailVolterraIter`, `SturmLiouville.tailVolterraSol`, `SturmLiouville.IsTailVolterraSolOn`: tail Volterra operator, Neumann iterates, Neumann-series solution, and bounded continuous solution predicate on $[x_0, \infty)$.
- `SturmLiouville.norm_tailVolterraIter_le`, `SturmLiouville.summable_tailVolterraIter`, `SturmLiouville.tendstoUniformlyOn_tailVolterraIter`, `SturmLiouville.isTailVolterraSolOn_tailVolterraSol`, `SturmLiouville.IsTailVolterraSolOn.eqOn_Ici`, `SturmLiouville.existsUnique_isTailVolterraSolOn`, `SturmLiouville.norm_tailVolterraSol_le`, `SturmLiouville.tendsto_tailVolterraSol_sub_zero`: simplex bounds, uniform convergence, existence and uniqueness, exponential bound, and decay.
- `SturmLiouville.lgKernel`, `SturmLiouville.norm_lgKernel_le`, `SturmLiouville.lgVolterraSol`, `SturmLiouville.lgVolterraSolDeriv`, `SturmLiouville.lgVolterraSolDeriv₂`, `SturmLiouville.isTailVolterraSolOn_lgVolterraSol`, `SturmLiouville.eqOn_lgVolterraSol_of_isTailVolterraSolOn`, `SturmLiouville.hasDerivWithinAt_lgVolterraSol`, `SturmLiouville.hasDerivWithinAt_lgVolterraSolDeriv`, `SturmLiouville.lgVolterraSol_ode`, `SturmLiouville.tendsto_lgVolterraSol_one`, `SturmLiouville.isLittleO_lgVolterraSolDeriv`, `SturmLiouville.tendsto_lgVolterraSolDeriv_div_xi`: Liouville–Green specialization, $C^2$ derivatives, modulated ODE, and WKB asymptotics.
- `SturmLiouville.differentiable_tailVolterraSol_affine`, `SturmLiouville.differentiable_lgVolterraSol_affine`, `SturmLiouville.differentiable_lgVolterraSolDeriv_affine`: entire holomorphic dependence for affine perturbations $\rho_z(y) = \rho_0(y) + z\rho_1(y)$.
- `SturmLiouville.isTailVolterraSolOn_lgVolterraSol_exp_neg`, `SturmLiouville.tendsto_lgVolterraSol_exp_neg_one`, `SturmLiouville.lgVolterraSol_exp_neg_ode`, `SturmLiouville.exists_lgVolterraSol_exp_neg_ne_one`: concrete non-vacuity witness on $[0, \infty)$ with $\Xi(x) = x$ and $\rho(y) = e^{-y}$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / TailVolterra. (42 declarations; Olver 1961; Bennewits 1989)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Olver 1961](https://doi.org/10.1017/s0305004100035945), *Error bounds for the Liouville–Green (or WKB) approximation*; [Bennewits 1989](https://doi.org/10.1112/plms/s3-59.2.294), *Spectral Asymptotics for Sturm-Liouville Equations*


### Goursat and Povzner–Levitan Transmutation Kernels

`PaperLib.Analysis.SturmLiouville.Transmutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Transmutation.lean) · 14 public theorems · 5 definitions · 1,095 lines

Construction, continuity, boundary values, and $L^2(-x, x)$ slice square-integrability of the Goursat transmutation kernel $H(\xi, \eta)$, the Povzner–Levitan transmutation kernel $K(x, t) = H((x + t) / 2, (x - t) / 2)$, and its spatial derivative kernel $\Gamma(x, t)$ for regular Sturm–Liouville equations $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$.

**Main declarations**

- `SturmLiouville.goursatPicard`, `SturmLiouville.goursatKernel`, `SturmLiouville.povznerLevitanKernel`, `SturmLiouville.povznerLevitanDerivKernel`.
- `SturmLiouville.abs_goursatPicard_le`, `SturmLiouville.abs_goursatKernel_le`, `SturmLiouville.continuousOn_goursatKernel`, `SturmLiouville.goursatKernel_eq`, `SturmLiouville.povznerLevitanKernel_diag`, `SturmLiouville.povznerLevitanKernel_antiDiag`, `SturmLiouville.continuousOn_povznerLevitanKernel`.
- `SturmLiouville.memLp_povznerLevitanKernel_slice`, `SturmLiouville.memLp_povznerLevitanDerivKernel_slice`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Transmutation. (14 declarations; Kravchenko, Navarro & Torba 2017; Rundell & Sacks 1992; Simon 1999)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Rundell & Sacks 1992](https://doi.org/10.1090/s0025-5718-1992-1106979-0), *Reconstruction techniques for classical inverse Sturm-Liouville problems*; [Simon 1999](https://doi.org/10.2307/121061), *A New Approach to Inverse Spectral Theory, I. Fundamental Formalism*


### Povzner–Levitan Transmutation Integral Representations

`PaperLib.Analysis.SturmLiouville.TransmutationIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/TransmutationIntegral.lean) · 6 public theorems · 2 definitions · 1,469 lines

Exact Povzner–Levitan transmutation integral representations for the Carathéodory fundamental solutions $\varphi(\rho, x)$ and $S(\rho, x)$ and their spatial derivatives $\varphi'(\rho, x)$ and $S'(\rho, x)$ of regular Sturm–Liouville equations $-y'' + q(x) y = \rho^2 y$ with real-valued $q \in L^2(0, L)$, proved under standard Lean axioms via Picard–d'Alembert Fubini iteration and the integrated Goursat kernel identity.

**Main declarations**

- `SturmLiouville.continuousOn_cauchySolDeriv`, `SturmLiouville.cauchySol_eq_add_integral_cauchySolDeriv`.
- `SturmLiouville.phiSol_eq_transmutation`, `SturmLiouville.sinSol_eq_transmutation`.
- `SturmLiouville.phiDeriv_eq_transmutation`, `SturmLiouville.sinDeriv_eq_transmutation`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / TransmutationIntegral. (6 declarations; Kravchenko, Navarro & Torba 2017; Simon 1999; Gesztesy & Simon 2000)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Gripenberg, Londen & Staffans 1990](https://doi.org/10.1017/cbo9780511662805), *Volterra Integral and Functional Equations*; [Kravchenko, Navarro & Torba 2017](https://doi.org/10.1016/j.amc.2017.07.006), *Representation of solutions to the one-dimensional Schrödinger equation in terms of Neumann series of Bessel functions*; [Simon 1999](https://doi.org/10.2307/121061), *A New Approach to Inverse Spectral Theory, I. Fundamental Formalism*; [Gesztesy & Simon 2000](https://doi.org/10.2307/2661393), *A New Approach to Inverse Spectral Theory, II. General Real Potentials and the Connection to the Spectral Measure*


### Power-Weighted One-Dimensional Hardy Inequalities on `(0, 1)`

`PaperLib.Analysis.SturmLiouville.WeightedHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/WeightedHardy.lean) · 9 public theorems · 1 definitions · 956 lines

This module establishes the one-dimensional power-weighted Hardy inequality on `(0, 1)` for exponents `0 ≤ α < 1`, together with its unweighted `L²(0, 1)` and `L∞(0, 1)` Sobolev corollaries and the corresponding `L∞` and `L²` Poincaré bounds on `(0, L)` for functions vanishing at an endpoint.

**Main declarations**

- `MeasureTheory.hardyConstAlpha`: the sharp power-weighted Hardy constant `4 / (1 - α) ^ 2`.
- `MeasureTheory.integrableOn_rpow_sub_two_mul_sq`: integrability of `x ^ (α - 2) * u x ^ 2` on `(0, 1)` when `0 ≤ α < 1`, `u 0 = 0`, and `x ^ α * u' x ^ 2` is integrable on `(0, 1)`.
- `MeasureTheory.integral_rpow_sub_two_mul_sq_le_weighted_hardy`: the power-weighted Hardy inequality `∫ x in Ioo 0 1, x ^ (α - 2) * u x ^ 2 ≤` `(4 / (1 - α) ^ 2) * ∫ x in Ioo 0 1, x ^ α * u' x ^ 2`.
- `MeasureTheory.integral_sq_le_weighted_hardy`: unweighted `L²(0, 1)` bound `∫ x in Ioo 0 1, u x ^ 2 ≤ (4 / (1 - α) ^ 2) * ∫ x in Ioo 0 1, x ^ α * u' x ^ 2`.
- `MeasureTheory.one_sub_mul_sq_le_integral_rpow_mul_sq_of_right_zero`: weighted `L∞` bound `(1 - α) * u x ^ 2 ≤ ∫ t in Ioo 0 1, t ^ α * u' t ^ 2` when `u 1 = 0`.
- `MeasureTheory.sq_le_mul_integral_sq_of_left_zero` and `MeasureTheory.integral_sq_le_sq_mul_integral_sq_of_left_zero`: `L∞` and `L²` Poincaré bounds on `(0, L)` for functions vanishing at `0`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / WeightedHardy. (9 declarations; Muckenhoupt 1972; Sinnamon & Stepanov 1996; Frank 2009)

**Sources**: [Mitrinović 1970](https://doi.org/10.1007/978-3-642-99970-3), *Analytic Inequalities*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Muckenhoupt 1972](https://doi.org/10.1090/s0002-9947-1972-0293384-6), *Weighted norm inequalities for the Hardy maximal function*; [Sinnamon & Stepanov 1996](https://doi.org/10.1112/jlms/54.1.89), *The Weighted Hardy Inequality: New Proofs and the Case p = 1*; [Frank 2009](https://doi.org/10.1007/s00220-009-0759-7), *A Simple Proof of Hardy-Lieb-Thirring Inequalities*


### Concrete Spectral Witnesses on `(0, π)`

`PaperLib.Analysis.SturmLiouville.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SturmLiouville/Witnesses.lean) · 3 public theorems · 0 definitions · 568 lines

Exact eigenvalues and eigenvalue Fréchet derivatives for the zero-potential Sturm–Liouville operator `L[0] u = -u''` on `(0, π)` under Dirichlet (`α = β = 0`) and Neumann (`α = β = π / 2`) boundary conditions, proved via `TauCeti.Wkp` smooth lifting, integration by parts, `eigenBasis` completeness, and `sturm_oscillation`.

**Main declarations**

- `SturmLiouville.dirichlet_eigval_Ioo_pi`: `eigval Real.pi_pos 0 0 0 n = (n + 1) ^ 2`.
- `SturmLiouville.dirichlet_eigvalDeriv_Ioo_pi`: explicit `L²(0, π)` Fréchet derivative of the `n`-th Dirichlet eigenvalue at `q = 0`.
- `SturmLiouville.neumann_eigval_Ioo_pi`: `eigval Real.pi_pos (Real.pi / 2) (Real.pi / 2) 0 n = n ^ 2`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SturmLiouville / Witnesses. (3 declarations; Ambarzumian 1929; Prüfer 1926; Fulton & Pruess 1994)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Davies 1995](https://doi.org/10.1017/cbo9780511623721), *Spectral Theory and Differential Operators*; [Ambarzumian 1929](https://doi.org/10.1007/bf01330827), *Über eine Frage der Eigenwerttheorie*; [Prüfer 1926](https://doi.org/10.1007/bf01206624), *Neue Herleitung der Sturm-Liouvilleschen Reihenentwicklung stetiger Funktionen*; [Fulton & Pruess 1994](https://doi.org/10.1006/jmaa.1994.1429), *Eigenvalue and Eigenfunction Asymptotics for Regular Sturm-Liouville Problems*


