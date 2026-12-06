# Radon Transform

Area `PaperLib.Analysis.RadonTransform` of DeepMind's PaperLib: 38 modules, 1,495 public theorems, 172 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelBetaKernel` | 27 | Beta–Arcsine Abel Kernels and Planar Polar Radial Integrals |
| `AbelFunkInversion` | 37 | Abel–Funk Triangle Kernels and Polynomial Abel Inversion Identities |
| `AttenuatedSlice` | 24 | Complex-Attenuated Euclidean Hyperplane-Ray Fourier Slices and Curl-Radial Equations |
| `AttenuatedXRay` | 58 | Forward Beam Transform, Attenuated X-Ray Transform, and Backward Transport |
| `BallPotential` | 30 | Centered Euclidean Ball Chord Parameterization and Explicit Potential |
| `BesselZero` | 42 | Real Bessel Functions of the First Kind, Jacobi--Anger Integrals, and Zeros of $J_0$ |
| `CharacteristicChord` | 51 | Analytical Planar Radon Transforms of Centered and Roto-Translated Ellipses |
| `CircularMean` | 62 | Circular Mean Operators, Bessel Fourier Multipliers, and Two-Radius Pompeiu Injectivity |
| `ConvexChord` | 19 | Complex-Attenuated Chord Integrals and Degree-$0$ Injectivity on Convex Domains |
| `ConvexPotential` | 20 | Complex-Attenuated Solenoidal Injectivity on Bounded Open Convex Domains |
| `DPlane` | 61 | Affine $d$-Planes and the $d$-Plane Radon Transform on $\mathbb{R}^n$ |
| `DPlaneNormal` | 33 | Dual $d$-Plane Transform, Grassmannian Measure, and Normal Operator on $\mathbb{R}^n$ |
| `DiskSVD/Adjoint` | 12 | Weighted Backprojection and Exact Hilbert-Space Adjoint on the Unit Disk |
| `DiskSVD/ChebyshevRidge` | 8 | Chebyshev-II Orthogonality and Ridge Plane-Wave Radon Transform |
| `DiskSVD/CircularHarmonics` | 13 | Orthonormal Real Circular Harmonics on the Planar Unit Circle |
| `DiskSVD/Measures` | 22 | Unit-Disk Domain, Arcsine Weight Measure, and Sinogram Product Measure |
| `DiskSVD/RidgePolynomial` | 11 | Polynomial Ridge Projections and Unit-Disk Radon Eigenfunctions |
| `DiskSVD/Transform` | 13 | Unit-Disk Radon Transform and $L^2$ Continuity |
| `FilteredBackprojection` | 29 | Planar Filtered Backprojection and Radon Inversion |
| `FilteredBackprojectionExt` | 15 | Two-Dimensional Filtered Backprojection Radon Inversion |
| `FunkMultiplier` | 47 | Spherical Funk–Hecke Zonal Mode Multipliers and Even Quadratic Inversion |
| `GaussianInversion` | 64 | Gaussian Planar Radon Inversion, Terzioğlu Duality, and Hyperplane Unification |
| `HyperplaneSlice` | 83 | Hyperplane Radon Transforms, Backprojection Duality, and Fourier Slice Projections |
| `LightRay` | 43 | Weighted Light-Ray Time-Fourier Slices, Leibniz Jet Expansion, and Inductive Uniqueness |
| `NonAbelianRadonTransform/Sharpness` | 26 | Sharpness Counterexamples for Planar Non-Abelian Radon Uniqueness |
| `NormalOperator` | 27 | Planar Radon Normal Operator and Inverse Half-Laplacian |
| `OberlinStein` | 19 | Planar Oberlin–Stein Inequalities, Bounded Radon Operators, and Radial Abel Formulas |
| `OberlinStein/Basic` | 3 | Planar Oberlin–Stein Measure-Theoretic Core Estimates |
| `PaleyWiener` | 20 | One-Dimensional Angular Paley–Wiener Taylor Expansion and Banach $L^1$ Fourier Uniqueness |
| `PlanarProjection` | 148 | Planar Radon Transform, Abel Projection, and Fourier Projection-Slice Duality |
| `RadialRecurrence` | 64 | Polynomial-Weighted Radial Integrals, Hadamard Radial Quotients, and Derivative Recurrences |
| `RadialShell` | 51 | Symmetric Interval Calculus and Archimedes Radial Shell Inversion |
| `RadicalPolynomial` | 53 | Sectional Volume, Polynomial Moments, and Radical-Polynomial Radon Transforms |
| `RealPlanar` | 49 | Real Planar Radon Transform and $L^{4/3} \to L^2$ Bounds |
| `RectangleChord` | 88 | Orthogonal Coordinate Slabs and Analytical Radon Transforms of Centered Rectangles |
| `RigidLine` | 66 | Planar Radon Line Loci, Chord Indicator Integrals, and Roto-Translation Equivariance |
| `SphericalHarmonicSlice` | 11 | Spherical Harmonic Radon Slice Formula and Unified Rodrigues Identity |
| `UltrasphericalSlice` | 46 | Ultraspherical Weight Integrals, Annulus Slice Fubini, and Pairing Uniqueness |

### Beta–Arcsine Abel Kernels and Planar Polar Radial Integrals

`PaperLib.Analysis.RadonTransform.AbelBetaKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/AbelBetaKernel.lean) · 27 public theorems · 1 definitions · 416 lines

This module develops the analytical and measure-theoretic foundations of the singular Abel–Beta kernel $(r^2 - s^2)^{-1/2}$ and planar polar-coordinate radial integration underlying Radon and Funk slice reductions:

1. **Abel–Beta kernel and weighted Beta–arcsine integrals** (`MeasureTheory.abelBetaKernel`): even symmetry $K_{\mathrm{AB}}(r, -s) = K_{\mathrm{AB}}(r, s)$, trigonometric cancellation $(r \cos\theta) K_{\mathrm{AB}}(r, r \sin\theta) = 1$, weighted trigonometric reduction $\int_0^r s^m K_{\mathrm{AB}}(r, s)\,ds = r^m \int_0^{\pi/2} \sin^m\theta\,d\theta$, exact half-interval ($\pi/2$) and symmetric ($\pi$) evaluations, and Lebesgue integrability on $[0, r]$, $(0, r)$, $[-r, r]$, and $(-r, r)$.
2. **Planar polar radial integration and iterated radial derivatives**: polar-coordinate reduction $\int_{\mathbb{R} \times \mathbb{R}} G(p_1^2 + p_2^2)\,dp = 2\pi \int_0^\infty r G(r^2)\,dr$, right half-ray derivative vanishing and compact-support integrability reductions, and the iterated radial derivative identity $\int_{-R}^R \int_{-R}^R F'(s^2 + \rho^2)\,d\rho\,ds = -\pi F(0)$.

**Main declarations**

- `MeasureTheory.abelBetaKernel`, `MeasureTheory.even_abelBetaKernel`, `MeasureTheory.mul_cos_abelBetaKernel_mul_sin`: the Abel–Beta kernel $(r^2 - s^2)^{-1/2}$, its even parity, and its trigonometric cancellation along $s = r \sin\theta$.
- `MeasureTheory.integral_pow_mul_abelBetaKernel`, `MeasureTheory.integral_pow_mul_sub_sq_rpow_neg_half`, `MeasureTheory.integral_abelBetaKernel`, `MeasureTheory.integral_symm_abelBetaKernel`: weighted, half-interval, and symmetric Beta–arcsine integral evaluations.
- `MeasureTheory.integrableOn_Icc_zero_abelBetaKernel`, `MeasureTheory.integrableOn_Ioo_zero_abelBetaKernel`, `MeasureTheory.integrableOn_Icc_symm_abelBetaKernel`, `MeasureTheory.integrableOn_Ioo_symm_abelBetaKernel`: Lebesgue integrability of the Abel–Beta kernel on $[0, r]$, $(0, r)$, $[-r, r]$, and $(-r, r)$.
- `MeasureTheory.integral_prod_radial_eq_two_pi_mul_integral_Ioi`, `MeasureTheory.intervalIntegral_prod_radial_eq_two_pi_mul_intervalIntegral`, `MeasureTheory.integral_iterated_deriv_radial_eq_neg_pi_mul_zero`: planar polar radial integral identities and iterated radial derivative evaluation $-\pi F(0)$.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Quinto 1982](https://doi.org/10.1016/0022-247x(82)90069-5), *Null spaces and ranges for the classical and spherical Radon transforms*


### Abel–Funk Triangle Kernels and Polynomial Abel Inversion Identities

`PaperLib.Analysis.RadonTransform.AbelFunkInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/AbelFunkInversion.lean) · 37 public theorems · 3 definitions · 829 lines

This module formalizes Helgason's iterated Abel–Funk integral transform and inversion identities on $[0, 1]$, unified with `MeasureTheory.abelBetaKernel`:

1. **Scaled and shifted Euler Beta integrals and quadratic substitution** (`MeasureTheory.integral_rpow_mul_sub_rpow`, `MeasureTheory.integral_sub_rpow_mul_sub_rpow`, `MeasureTheory.integral_mul_sq_sub_rpow_mul_sub_sq_rpow`): scaled and shifted real Euler Beta integrals, $u = q^2$ change of variables on $(s, t)$, and evaluation and integrability of the square-substituted Beta kernel $q (q^2 - s^2)^{(n-4)/2} (t^2 - q^2)^{n/2 - 2}$.
2. **Abel–Funk triangle kernels and Tonelli–Fubini reduction** (`MeasureTheory.abelFunkTriangle`, `MeasureTheory.abelFunkKernel0`, `MeasureTheory.abelFunkKernel`, `MeasureTheory.integral_abel_funk_kernel_swap`, `MeasureTheory.abelFunkKernel0_three`): product integrability and Fubini swap on the open triangle $\{(q, \tau) \in \mathbb{R}^2 \mid 0 < \tau < q < t\}$, together with the $n = 3$ factorization in terms of `MeasureTheory.abelBetaKernel`.
3. **Iterated square-variable differentiation and Legendre duplication** (`MeasureTheory.iteratedDerivWithin_integral_mul_sub_sq_pow`, `MeasureTheory.derivWithin_Icc_iteratedDerivWithin_integral_mul_sub_sq_pow`, `MeasureTheory.legendre_duplication_funk_prefactor`): binomial expansion and $m$-fold iterated differentiation within $(-\infty, 1]$ and $[0, 1]$ of the polynomial Abel convolution $s \mapsto \int_0^{\sqrt{s}} \psi(\tau)(s - \tau^2)^m\,d\tau$, and Legendre's duplication identity for the $n$-dimensional Funk inversion prefactor.

**Main declarations**

- `MeasureTheory.integral_rpow_mul_sub_rpow`, `MeasureTheory.integral_sub_rpow_mul_sub_rpow`, `MeasureTheory.integral_mul_sq_sub_rpow_mul_sub_sq_rpow`: scaled and shifted Euler Beta integrals and $u = q^2$ Beta kernel evaluation.
- `MeasureTheory.abelFunkTriangle`, `MeasureTheory.abelFunkKernel0`, `MeasureTheory.abelFunkKernel`, `MeasureTheory.integral_abel_funk_kernel_swap`, `MeasureTheory.abelFunkKernel0_three`: Abel–Funk triangle kernels, Fubini swap, and $n = 3$ `MeasureTheory.abelBetaKernel` factorization.
- `MeasureTheory.iteratedDerivWithin_integral_mul_sub_sq_pow`, `MeasureTheory.derivWithin_Icc_iteratedDerivWithin_integral_mul_sub_sq_pow`, `MeasureTheory.legendre_duplication_funk_prefactor`: polynomial Abel iterated derivatives and Legendre duplication prefactor.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Quinto 1982](https://doi.org/10.1016/0022-247x(82)90069-5), *Null spaces and ranges for the classical and spherical Radon transforms*


### Complex-Attenuated Euclidean Hyperplane-Ray Fourier Slices and Curl-Radial Equations

`PaperLib.Analysis.RadonTransform.AttenuatedSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/AttenuatedSlice.lean) · 24 public theorems · 2 definitions · 931 lines

This module develops the Euclidean Banach-valued angular-frequency Fourier transform `MeasureTheory.angularVectorFourierEuclidean`, the complex-attenuated ray slice `MeasureTheory.attenuatedRaySlice` for degree-$1$ pairs $(f_0, f_1)$, and the complex-attenuated hyperplane/ray Fourier slice identity on orthogonal hyperplanes $H_v = (\mathbb{R} v)^\perp$. Combining the exterior-cone slice relation $|\eta| < \|\xi\|$ with one-dimensional Paley–Wiener real-analytic continuation along radial hyperplane Radon slices yields degree-$0$ $L^1$ uniqueness and the all-frequency Fourier curl and radial identities for compactly supported $L^1$ pairs, together with spatial translation modulation and $[0, 1]$-segment multiplier formulas.

**Main declarations**

- `MeasureTheory.angularVectorFourier1D_complex_eq`: scalar complex compatibility between `angularVectorFourier1D` and `angularFourier1D`.
- `MeasureTheory.angularVectorFourierEuclidean`, `MeasureTheory.attenuatedRaySlice`: Banach-valued Euclidean angular Fourier transform and complex-attenuated ray slice $\int_{\mathbb{R}} e^{i \eta s}(f_0(y + s v) + f_1(y + s v) v)\,ds$.
- `MeasureTheory.integral_orthogonalHyperplane_attenuatedRaySlice`, `MeasureTheory.integral_orthogonalHyperplane_attenuatedRaySlice_proj`: complex-attenuated Euclidean hyperplane/ray Fourier slice identities on $H_v$ and for ambient $\zeta \in \mathbb{R}^n$.
- `MeasureTheory.angularFourierEuclidean_eq_zero_of_attenuatedRaySlice_eq_zero`, `MeasureTheory.ae_eq_zero_of_attenuatedRaySlice_zero_eq_zero`: compactly supported degree-$0$ complex-attenuated slice uniqueness in dimension $n \ge 2$.
- `MeasureTheory.fourier_curl_of_attenuatedRaySlice_eq_zero`, `MeasureTheory.fourier_radial_of_attenuatedRaySlice_eq_zero`: all-frequency Fourier curl and radial relations for compactly supported degree-$1$ pairs in dimension $n \ge 2$.
- `MeasureTheory.angularFourierEuclidean_add_right`, `MeasureTheory.angularFourierEuclidean_segment_integral_of_support_closedBall`: Euclidean Fourier shift and $[0, 1]$-segment multiplier formulas.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Natterer 2001](https://doi.org/10.1088/0266-5611/17/1/309), *Inversion of the attenuated Radon transform*; [Novikov 2002](https://doi.org/10.1007/bf02384507), *An inversion formula for the attenuated X-ray transformation*; [Boman & Strömberg 2004](https://doi.org/10.1007/bf02922067), *Novikov's inversion formula for the attenuated Radon transform - A new approach*


### Forward Beam Transform, Attenuated X-Ray Transform, and Backward Transport

`PaperLib.Analysis.RadonTransform.AttenuatedXRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/AttenuatedXRay.lean) · 58 public theorems · 3 definitions · 880 lines

Real-valued attenuated X-ray transform and backward transport primitives on `EuclideanSpace ℝ (Fin n)` for arbitrary $n \in \mathbb{N}$:

- `MeasureTheory.beamTransform`, `MeasureTheory.attenuatedXRayTransform`, `MeasureTheory.transportBackward`: forward ray integral, attenuated X-ray transform, backward transport integral, linearity, monotonicity, translation laws, and 2D Radon specialization.
- Transport splitting (`attenuatedXRayTransform_eq_exp_neg_beamTransform_mul_transportBackward_add`) and open/closed convex boundary reductions, plus integrating-factor FTC (`integral_mul_exp_neg_integral_eq`), a priori bound (`transportBackward_le_div`), sharpness (`transportBackward_const`), and unit-ball witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`beamTransform`, `beamTransform_def`, `beamTransform_apply`, `beamTransform_zero`, `beamTransform_neg`, `beamTransform_smul`, `beamTransform_add`, `beamTransform_sub`, `beamTransform_nonneg`, `beamTransform_mono`, `beamTransform_eq_zero_of_forward_vanishes`, `beamTransform_add_smul`, `beamTransform_sub_smul`, `attenuatedXRayTransform`, `attenuatedXRayTransform_def`, `attenuatedXRayTransform_apply`, `attenuatedXRayTransform_zero_right`, `attenuatedXRayTransform_neg`, `attenuatedXRayTransform_smul`, `attenuatedXRayTransform_add`, `attenuatedXRayTransform_sub`, `attenuatedXRayTransform_nonneg`, `attenuatedXRayTransform_mono`, `attenuatedXRayTransform_add_smul`, `attenuatedXRayTransform_sub_smul`, `transportBackward`, `transportBackward_def`, `transportBackward_apply`, `transportBackward_zero`, `transportBackward_neg`, `transportBackward_smul`, `transportBackward_add`, `transportBackward_sub`, `transportBackward_nonneg`, `transportBackward_mono`, `transportBackward_eq_Iio`, `attenuatedXRayTransform_eq_exp_neg_beamTransform_mul_transportBackward_add`, `attenuatedXRayTransform_eq_transportBackward_of_forward_vanishes`, `forall_add_smul_notMem_of_isOpen_convex`, `forall_add_smul_notMem_of_isClosed_convex` …

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Natterer 2001](https://doi.org/10.1088/0266-5611/17/1/309), *Inversion of the attenuated Radon transform*; [Novikov 2002](https://doi.org/10.1007/bf02384507), *An inversion formula for the attenuated X-ray transformation*; [Hamaker, Smith, Solmon & Wagner 1980](https://doi.org/10.1216/rmj-1980-10-1-253), *The divergent beam x-ray transform*


### Centered Euclidean Ball Chord Parameterization and Explicit Potential

`PaperLib.Analysis.RadonTransform.BallPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/BallPotential.lean) · 30 public theorems · 3 definitions · 638 lines

This module specializes the convex-domain complex-attenuated X-ray theory to centered Euclidean balls $B(0, R) \subseteq \mathbb{R}^n$. Chords parallel to a unit vector $v \in \mathbb{R}^n$ are parameterized symmetrically by their orthogonal midpoint $y \in H_v$ ($\|y\| < R$) and arclength parameter $s \in [-L, L]$ with $L = \sqrt{R^2 - \|y\|^2}$. Anchoring the domain scalar potential at the canonical north pole $(R, 0, \dots, 0) \in S(0, R)$ yields explicit closed-ball degree-$0$ injectivity and degree-$1$ solenoidal potential theorems; regularity, line-integral differences, differentiability, sphere vanishing, and potential uniqueness extend to the degenerate radius $R = 0$, whereas $\mathcal{B}_{0, \eta} \equiv 0$ shows that $R > 0$ is sharp for value recovery.

**Main definitions**

- `PaperLib.MeasureTheory.ballChordIntegral`: centered ball chord integral $\mathcal{B}_{R, \eta}(f_0, f_1)(v, y)$.
- `PaperLib.MeasureTheory.ballNorthPole`: canonical boundary north pole $x_{n, R}^{\mathrm{np}} \in \mathbb{R}^n$.
- `PaperLib.MeasureTheory.ballAttenuatedPotential`: centered ball potential $p_{R, \eta}^{\mathrm{ball}}(f_0, f_1)$.

**Main results**

- `PaperLib.MeasureTheory.attenuatedChordIntegral_sub_sqrt_eq_exp_mul_ballChordIntegral`, `PaperLib.MeasureTheory.ballChordIntegral_eq_zero_of_potential`, `PaperLib.MeasureTheory.attenuatedChordIntegral_eq_zero_of_ballChordIntegral_eq_zero`, `PaperLib.MeasureTheory.ballChordIntegral_zero_radius`, `PaperLib.MeasureTheory.exists_continuousOn_closedBall_zero_ballChordIntegral_eq_zero`, `PaperLib.MeasureTheory.eq_zero_on_closedBall_of_ballChordIntegral_zero_eq_zero`: chord gauge shift, equivalence with boundary-to-boundary chords of $B(0, R)$, degenerate-radius sharpness at $R = 0$, and closed-ball degree-$0$ recovery ($n \ge 2$, $R > 0$).
- `PaperLib.MeasureTheory.ballNorthPole_mem_sphere`, `PaperLib.MeasureTheory.continuousOn_ballAttenuatedPotential`, `PaperLib.MeasureTheory.eq_on_closedBall_of_hasFDerivAt_of_eq_on_sphere`, `PaperLib.MeasureTheory.ballAttenuatedPotential_sub_eq_segment_integral`, `PaperLib.MeasureTheory.hasFDerivWithinAt_ballAttenuatedPotential`, `PaperLib.MeasureTheory.hasFDerivAt_ballAttenuatedPotential`, `PaperLib.MeasureTheory.ballAttenuatedPotential_eq_zero_of_mem_sphere`, `PaperLib.MeasureTheory.eq_I_mul_ballAttenuatedPotential_of_ballChordIntegral_eq_zero`, `PaperLib.MeasureTheory.eq_ballAttenuatedPotential_of_hasFDerivAt_of_eq_zero_on_sphere`, `PaperLib.MeasureTheory.ballChordIntegral_eq_zero_iff_exists_potential`: explicit centered ball potential regularity, uniqueness, derivatives, boundary vanishing, and degree-$1$ solenoidal characterization on $\overline{B(0, R)}$.

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; Rudin 1987, *Real and Complex Analysis*


### Real Bessel Functions of the First Kind, Jacobi--Anger Integrals, and Zeros of $J_0$

`PaperLib.Analysis.RadonTransform.BesselZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/BesselZero.lean) · 42 public theorems · 2 definitions · 798 lines

Flags: 1 formalization caveat

This module defines the real-variable Bessel function of the first kind `Real.besselJ` of real order $\nu$ at a real argument $x$, mirroring `TauCeti.Analysis.SpecialFunctions.BesselI`, bridges natural orders to Mathlib's `Complex.besselJ`, establishes the Jacobi--Anger angular character integrals and uniform contraction bound $|J_n(x)| \le 1$, and develops the Sturm--Picone oscillation and ordered positive zero sequence `Real.besselJZero` of $J_0$:

1. **Real Bessel function `Real.besselJ`**: regularized hypergeometric definition, `Real.rpow` representation, bridge `Real.ofReal_besselJ_natCast` to `Complex.besselJ`, power series `Real.hasSum_besselJ` and `Real.hasSum_besselJ_natCast`, parity (`Real.besselJ_natCast_neg`, `Real.even_besselJ_zero`, `Real.odd_besselJ_one`), real analyticity, $C^\infty$ smoothness, continuity, and ladder derivatives $J_0' = -J_1$ and $(x^n J_n)' = x^n J_{n-1}$ ($n \ge 1$).
2. **Jacobi--Anger character integrals**: `Real.integral_jacobiAnger_neg_pi_to_pi`, phase-shifted and unshifted-character forms `Real.integral_jacobiAnger_sub` and `Real.integral_jacobiAnger_phase`, zero-order form `Real.integral_exp_I_mul_cos_sub`, and uniform bound `Real.abs_besselJ_natCast_le_one` ($|J_n(x)| \le 1$).
3. **Bessel ODE, Liouville normal form, Sturm--Picone oscillation, and positive zeros of $J_0$**: zero-order Bessel ODE `Real.besselJ_zero_ode`, Liouville normal form `Real.sqrt_mul_besselJ_zero_liouville_ode`, open- and closed-interval Sturm--Picone zeros, unboundedness and infinitude of positive zeros, isolated and simple positive zeros, finiteness on $(0, R]$, strictly increasing divergent enumeration `Real.besselJZero`, complete positive-zero characterization, and enumeration uniqueness `Real.eq_besselJZero_of_strictMono`.

**Main declarations**

- `Real.besselJ`, `Real.besselJ_eq_rpow_mul`, `Real.ofReal_besselJ_natCast`, `Real.besselJ_zero`, `Real.besselJ_zero_zero`, `Real.hasSum_besselJ`, `Real.hasSum_besselJ_natCast`, `Real.besselJ_natCast_neg`, `Real.even_besselJ_zero`, `Real.odd_besselJ_one`, `Real.analyticAt_besselJ_natCast`, `Real.contDiff_besselJ_natCast`, `Real.continuous_besselJ_natCast`, `Real.hasDerivAt_besselJ_zero`, `Real.deriv_besselJ_zero`, `Real.hasDerivAt_pow_mul_besselJ_natCast`, `Real.deriv_pow_mul_besselJ_natCast`, `Real.hasDerivAt_mul_besselJ_one`
- `Real.integral_jacobiAnger_neg_pi_to_pi`, `Real.integral_jacobiAnger_sub`, `Real.integral_jacobiAnger_phase`, `Real.integral_exp_I_mul_cos_sub`, `Real.abs_besselJ_natCast_le_one`
- `Real.besselJ_zero_ode`, `Real.contDiffOn_sqrt_mul_besselJ_zero`, `Real.sqrt_mul_besselJ_zero_liouville_ode`, `Real.exists_besselJ_zero_mem_Ioo`, `Real.exists_besselJ_zero_mem_Icc`, `Real.not_bddAbove_posZeros_besselJ_zero`, `Real.infinite_posZeros_besselJ_zero`, `Real.eventually_besselJ_zero_ne_zero`, `Real.deriv_besselJ_zero_ne_zero_of_eq_zero`
- `Real.besselJZero`, `Real.strictMono_besselJZero`, `Real.besselJZero_pos`, `Real.besselJ_besselJZero`, `Real.tendsto_besselJZero_atTop`, `Real.besselJ_zero_eq_zero_iff_exists_besselJZero`, `Real.finite_posZeros_besselJ_zero_inter_Ioc`, `Real.eq_besselJZero_of_strictMono`

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Zalcman 1972](https://doi.org/10.1007/bf00250628), *Analyticity and the Pompeiu problem*; [Brown, Schreiber & Taylor 1973](https://doi.org/10.5802/aif.474), *Spectral synthesis and the Pompeiu problem*


### Analytical Planar Radon Transforms of Centered and Roto-Translated Ellipses

`PaperLib.Analysis.RadonTransform.CharacteristicChord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/CharacteristicChord.lean) · 51 public theorems · 6 definitions · 735 lines

Flags: 1 formalization caveat

This module establishes closed-form chord parameterizations, closed- and open-interval slice preimage characterizations, unconditional planar and line Lebesgue integrability, exact Radon transform profiles for centered and roto-translated ellipses, two-dimensional area and one-dimensional projection integrals, circle specializations, and semi-axis positivity sharpness in $\mathbb{R} \times \mathbb{R}$.

**Main declarations**

- `MeasureTheory.planarCenteredEllipse`, `MeasureTheory.planarCenteredOpenEllipse`, `MeasureTheory.planarCenteredEllipse_subset_Icc_prod`, `MeasureTheory.convex_planarCenteredEllipse`, `MeasureTheory.convex_planarCenteredOpenEllipse`: closed and open centered planar ellipses, bounding-box containment, and convexity.
- `MeasureTheory.planarEllipseDirSq`, `MeasureTheory.planarEllipseDirSq_mul_quad_eq`, `MeasureTheory.planarEllipseEntryParam`, `MeasureTheory.planarEllipseExitParam`, `MeasureTheory.planarEllipseExitParam_sub_planarEllipseEntryParam`, `MeasureTheory.planarEllipseEntryParam_eq_planarEllipseExitParam_of_lt_sq`: directional support quadratic, Lagrange completion of the square, guarded chord entry/exit parameters, and exterior coincidence.
- `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredEllipse_of_sq_le`, `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredEllipse_of_lt_sq`, `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredOpenEllipse_of_sq_lt`, `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredOpenEllipse_of_le_sq`: exact closed and open chord preimages along `planarRadonLinePoint`.
- `MeasureTheory.planarEllipseRadonProfile`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredEllipse`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredOpenEllipse`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredOpenEllipse_eq_profile`, `MeasureTheory.planarRadonTransform_indicator_preimage_planarRotoTranslate_planarCenteredEllipse`: analytical Radon profiles of closed, open, and roto-translated planar ellipses.
- `MeasureTheory.integral_planarRadonTransform_indicator_planarCenteredEllipse`, `MeasureTheory.integral_indicator_planarCenteredEllipse`, `MeasureTheory.volume_planarCenteredEllipse`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredEllipse_self`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredEllipse_neg_one_ne`: 1D/2D area integrals $\delta \pi a b$, circle specialization, and semi-axis positivity sharpness.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Circular Mean Operators, Bessel Fourier Multipliers, and Two-Radius Pompeiu Injectivity

`PaperLib.Analysis.RadonTransform.CircularMean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/CircularMean.lean) · 62 public theorems · 8 definitions · 965 lines

This module formalizes the planar circular mean operator on $L^2(\mathbb{C})$, its radial Fourier--Bessel multiplier diagonalization, Zalcman's two-radius $L^2$ Pompeiu injectivity theorem, and Graf's zero-order Bessel eigenmode formula with single- and two-radius counterexamples.

**Main declarations**

- `MeasureTheory.circularTranslateLp`, `MeasureTheory.circularMeanLp`, `MeasureTheory.circularMeanFun`
- `MeasureTheory.circleAverage_fourierChar_eq_besselJ`, `MeasureTheory.besselMultiplierLp`, `MeasureTheory.fourier_circularMeanLp`, `MeasureTheory.circularMeanLp_eq_fourierMultiplierCLM`, `MeasureTheory.circularMeanLp_eq_zero_iff`, `MeasureTheory.fourier_circularMeanFun`, `MeasureTheory.circularMeanFun_eq_integral_fourier`
- `MeasureTheory.IsPompeiuIncommensurable`, `MeasureTheory.eq_zero_of_circularMeanLp_eq_zero`, `MeasureTheory.eq_zero_of_continuous_of_circularMeanFun_ae_eq_zero`, `MeasureTheory.exists_isPompeiuIncommensurable`
- `MeasureTheory.planarBesselMode`, `MeasureTheory.circularMeanFun_planarBesselMode`, `MeasureTheory.exists_continuous_bounded_circularMeanFun_eq_zero`, `MeasureTheory.exists_continuous_bounded_two_radius_circularMeanFun_eq_zero`

**Sources**: [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Zalcman 1972](https://doi.org/10.1007/bf00250628), *Analyticity and the Pompeiu problem*; [Brown, Schreiber & Taylor 1973](https://doi.org/10.5802/aif.474), *Spectral synthesis and the Pompeiu problem*; [Zalcman 1980](https://doi.org/10.1080/00029890.1980.11994985), *Offbeat Integral Geometry*


### Complex-Attenuated Chord Integrals and Degree-$0$ Injectivity on Convex Domains

`PaperLib.Analysis.RadonTransform.ConvexChord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/ConvexChord.lean) · 19 public theorems · 3 definitions · 590 lines

This module introduces the complex-attenuated chord integral `MeasureTheory.attenuatedChordIntegral` of a degree-$0$/degree-$1$ pair $(f_0, f_1)$ along boundary-to-boundary chords of an arbitrary domain $M \subseteq \mathbb{R}^n$, formulates the domain-level degree-$0$ injectivity predicate `MeasureTheory.IsAttenuatedDeg0Injective` and degree-$1$ solenoidal injectivity predicate `MeasureTheory.IsAttenuatedDeg1SolenoidalInjective`, proves potential gauge invariance along boundary-to-boundary chords, reduces the complex-attenuated ray slice of zero-extended data on an open bounded convex domain to boundary-to-boundary chord integrals, and establishes unconditional degree-$0$ complex-attenuated X-ray injectivity on every bounded open convex domain $M \subseteq \mathbb{R}^n$ in dimension $n \ge 2$, together with positive and negative domain witnesses.

**Main declarations**

- `MeasureTheory.attenuatedChordIntegral`: complex-attenuated chord integral $\int_0^\tau e^{i \eta s}(f_0(x + s v) + f_1(x + s v) v)\,ds$.
- `MeasureTheory.IsAttenuatedDeg0Injective`, `MeasureTheory.IsAttenuatedDeg1SolenoidalInjective`: domain-level degree-$0$ injectivity and degree-$1$ solenoidal ($s$-)injectivity predicates at real frequency $\eta$.
- `MeasureTheory.attenuatedChordIntegral_eq_zero_of_potential`: potential gauge invariance along boundary-to-boundary chords.
- `MeasureTheory.integrable_indicator_of_isOpen_isBounded_continuousOn`, `MeasureTheory.eq_Ioo_csInf_csSup_of_isOpen_bdd_convex`, `MeasureTheory.attenuatedRaySlice_indicator_eq_zero_of_convex`, `MeasureTheory.eq_zero_of_isOpen_ae_eq_zero_continuousAt`: zero-extension $L^1$ integrability, open convex interval characterization, convex line-slice reduction, and pointwise vanishing from almost-everywhere vanishing at continuity points.
- `MeasureTheory.eq_zero_on_closure_of_attenuatedChordIntegral_zero_eq_zero`, `MeasureTheory.isAttenuatedDeg0Injective_of_isOpen_isBounded_convex`: unconditional degree-$0$ complex-attenuated injectivity on bounded open convex domains in dimension $n \ge 2$.
- `MeasureTheory.isAttenuatedDeg0Injective_ball`, `MeasureTheory.not_isAttenuatedDeg0Injective_univ`, `MeasureTheory.exists_nontrivial_potential_kernel_ball`, `MeasureTheory.not_isAttenuatedDeg1SolenoidalInjective_compl_singleton_zero`: positive and negative domain witnesses and nontrivial potential kernel on the unit ball.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Sadiq & Tamasan 2014](https://doi.org/10.1090/s0002-9947-2014-06307-1), *On the range of the attenuated Radon transform in strictly convex sets*; [Stefanov & Uhlmann 2004](https://doi.org/10.1215/s0012-7094-04-12332-2), *Stability estimates for the X-ray transform of tensor fields and boundary rigidity*; [Boman & Strömberg 2004](https://doi.org/10.1007/bf02922067), *Novikov's inversion formula for the attenuated Radon transform - A new approach*


### Complex-Attenuated Solenoidal Injectivity on Bounded Open Convex Domains

`PaperLib.Analysis.RadonTransform.ConvexPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/ConvexPotential.lean) · 20 public theorems · 1 definitions · 990 lines

Flags: 1 formalization caveat

This module constructs `MeasureTheory.attenuatedDomainPotential` on $\overline{M}$ from $(f_0, f_1)$ and a basepoint $x_0$, proves continuity, $f_0 = i \eta p$, the interior closed-triangle $1$-form identity, the segment difference $p(b) - p(a) = \int_0^1 f_1(a + t(b - a))(b - a)\,dt$, Fréchet differentiability $dp = f_1$, boundary vanishing $p|_{\partial M} = 0$, potential uniqueness, and unconditional degree-$1$ solenoidal injectivity on bounded open convex domains ($n \ge 2$).

**Main declarations**

- `MeasureTheory.attenuatedDomainPotential`: domain potential $p_{M, \eta, x_0}(f_0, f_1)$.
- `continuousOn_attenuatedDomainPotential`, `eq_I_mul_attenuatedDomainPotential_of_chord_eq_zero`, `segment_triangle_eq_of_chord_eq_zero`, `attenuatedDomainPotential_sub_eq_segment_integral`, `hasFDerivWithinAt_attenuatedDomainPotential`, `hasFDerivAt_attenuatedDomainPotential`.
- `attenuatedDomainPotential_eq_zero_of_mem_frontier`, `eq_on_closure_of_hasFDerivAt_of_eq_on_frontier`, `exists_potential_of_attenuatedChordIntegral_eq_zero`, `attenuatedChordIntegral_eq_zero_iff_exists_potential`, `isAttenuatedDeg1SolenoidalInjective_of_isOpen_isBounded_convex`, `isAttenuatedDeg1SolenoidalInjective_ball`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Sadiq & Tamasan 2014](https://doi.org/10.1090/s0002-9947-2014-06307-1), *On the range of the attenuated Radon transform in strictly convex sets*; [Stefanov & Uhlmann 2004](https://doi.org/10.1215/s0012-7094-04-12332-2), *Stability estimates for the X-ray transform of tensor fields and boundary rigidity*; [Markoe & Quinto 1985](https://doi.org/10.1137/0516082), *An Elementary Proof of Local Invertibility for Generalized and Attenuated Radon Transforms*


### Affine $d$-Planes and the $d$-Plane Radon Transform on $\mathbb{R}^n$

`PaperLib.Analysis.RadonTransform.DPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DPlane.lean) · 61 public theorems · 12 definitions · 936 lines

This module develops the geometry of affine $d$-planes $\xi = \sigma + x''$ in Euclidean space $\mathbb{R}^n$ (`MeasureTheory.AffineDPlane`) and the $d$-plane Radon transform $R_d f(\xi) = \int_\sigma f(y + x'')\,dy$ (`MeasureTheory.dPlaneTransform` and `MeasureTheory.dPlaneTransformC`), establishing:

1. Canonical parametrization of affine $d$-planes by $d$-dimensional linear subspaces $\sigma \le \mathbb{R}^n$ and orthogonal offsets $x'' \in \sigma^\perp$, together with carrier sets, orthogonal-projection construction, linear-isometry action, translations, dilations, and specialization to hyperplanes ($d = n - 1$).
2. Linearity of the $d$-plane Radon transform, slice integrability for continuous compactly supported functions, and covariance under orthogonal transformations, translations, and nonzero dilations.
3. Exact agreement with the hyperplane Radon transform `MeasureTheory.radonTransform` when $d = n - 1$.
4. The $d$-plane Fourier-slice projection identity via orthogonal subspace decomposition $\mathbb{R}^n \simeq_{\ell i} \sigma \oplus_2 \sigma^\perp$, global injectivity on $C_c(\mathbb{R}^n, \mathbb{R})$ for $0 < d < n$, and a non-vacuity witness for every $d \le n$.

**Main declarations**

- `MeasureTheory.AffineDPlane`, `MeasureTheory.AffineDPlane.carrier`, `MeasureTheory.AffineDPlane.mem_carrier_iff`, `MeasureTheory.AffineDPlane.ofSubmoduleOffset`, `MeasureTheory.AffineDPlane.mapIsometry`, `MeasureTheory.AffineDPlane.translate`, `MeasureTheory.AffineDPlane.scale`, `MeasureTheory.AffineDPlane.ofHyperplane`: affine $d$-planes in $\mathbb{R}^n$ and their geometric operations.
- `MeasureTheory.dPlaneTransform`, `MeasureTheory.dPlaneTransformC`, `MeasureTheory.integrable_dPlane_of_continuous_hasCompactSupport`, `MeasureTheory.dPlaneTransform_zero`, `MeasureTheory.dPlaneTransform_add`, `MeasureTheory.dPlaneTransform_smul`: real and complex $d$-plane Radon transforms, slice integrability, and linearity.
- `MeasureTheory.dPlaneTransform_mapIsometry`, `MeasureTheory.dPlaneTransform_translate`, `MeasureTheory.dPlaneTransform_scale`, `MeasureTheory.dPlaneTransformC_ofHyperplane`, `MeasureTheory.ofReal_dPlaneTransform_ofHyperplane`: Euclidean group and dilation covariance, and hyperplane Radon transform bridge.
- `MeasureTheory.fourier_dPlaneTransformC`, `MeasureTheory.eq_zero_of_dPlaneTransform_eq_zero`, `MeasureTheory.exists_dPlaneTransform_ne_zero`: $d$-plane Fourier-slice identity, global injectivity for $0 < d < n$, and non-vacuity witness.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Dual $d$-Plane Transform, Grassmannian Measure, and Normal Operator on $\mathbb{R}^n$

`PaperLib.Analysis.RadonTransform.DPlaneNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DPlaneNormal.lean) · 33 public theorems · 14 definitions · 1,477 lines

Flags: 1 formalization caveat

This module develops the real Grassmannian $G(n, d)$ of $d$-dimensional linear subspaces of $\mathbb{R}^n$ (`MeasureTheory.GrassmannSubspace`), the canonical $O(n)$-invariant Haar-pushforward probability measure (`MeasureTheory.grassmannMeasure`), the dual $d$-plane Radon transform $R_d^*$ (`MeasureTheory.dualDPlaneTransform`), and the $d$-plane normal operator $R_d^* R_d$ (`MeasureTheory.dPlaneNormal`), establishing:

1. Canonical coordinate $d$-subspace $\sigma_0 \le \mathbb{R}^n$, linear-isometry and $O(n)$ actions on $G(n, d)$, transitivity of the $O(n)$ action, and the canonical projection-induced compact Hausdorff second-countable Borel structure on $G(n, d)$.
2. Construction of `MeasureTheory.grassmannMeasure n d` as the pushforward of normalized Haar measure on $O(n)$, its $O(n)$-invariance, and uniqueness among $O(n)$-invariant probability measures on $G(n, d)$.
3. Linearity, translation covariance, and local support vanishing of the dual $d$-plane transform $R_d^*$ and normal operator $R_d^* R_d$.
4. Helgason's Riesz-potential kernel representation for $0 < d < n$: $$R_d^* R_d f(x) = \frac{\omega_{d-1}}{\omega_{n-1}} \int_{\mathbb{R}^n} f(y) \|x - y\|^{-(n - d)}\,dy = \frac{\omega_{d-1}}{\omega_{n-1}} \int_{\mathbb{R}^n} f(x - y) \|y\|^{-(n - d)}\,dy,$$ $C^\infty$-smoothness of $R_d^* R_d f$ for $f \in C_c^\infty(\mathbb{R}^n, \mathbb{R})$, and a non-vacuity witness for every $0 < d < n$.

**Main declarations**

- `MeasureTheory.GrassmannSubspace`, `MeasureTheory.canonicalDSubspace`, `MeasureTheory.finrank_canonicalDSubspace`, `MeasureTheory.canonicalGrassmannSubspace`, `MeasureTheory.GrassmannSubspace.mapIsometry`, `MeasureTheory.orthogonalGroupLinearIsometryEquiv`, `MeasureTheory.exists_orthogonalGroup_map_canonicalGrassmannSubspace`: real Grassmannian $G(n, d)$ and transitive $O(n)$ action.
- `MeasureTheory.orthogonalGroupHaarMeasure`, `MeasureTheory.grassmannMeasure`, `MeasureTheory.isProbabilityMeasure_grassmannMeasure`, `MeasureTheory.grassmannMeasure_map_mapIsometry`, `MeasureTheory.grassmannMeasure_map_orthogonalGroup`, `MeasureTheory.eq_grassmannMeasure_of_isProbabilityMeasure_of_mapIsometry`, `MeasureTheory.eq_grassmannMeasure_of_isProbabilityMeasure_of_orthogonalGroup`: canonical $O(n)$-invariant probability measure on $G(n, d)$ and its uniqueness.
- `MeasureTheory.dualDPlaneTransform`, `MeasureTheory.dPlaneNormal`, `MeasureTheory.dPlaneNormal_eq_zero_of_forall_inter_nonempty`: dual $d$-plane transform, normal operator, linearity, symmetries, and local vanishing.
- `MeasureTheory.integrable_mul_norm_sub_rpow`, `MeasureTheory.dPlaneNormal_eq_integral_riesz`, `MeasureTheory.dPlaneNormal_eq_integral_sub`, `MeasureTheory.contDiff_dPlaneNormal_of_hasCompactSupport`, `MeasureTheory.exists_dPlaneNormal_ne_zero`: Helgason's Riesz-potential kernel representation, $C^\infty$ smoothing, and non-vacuity.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Weighted Backprojection and Exact Hilbert-Space Adjoint on the Unit Disk

`PaperLib.Analysis.RadonTransform.DiskSVD.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/Adjoint.lean) · 12 public theorems · 1 definitions · 656 lines

This module defines the weighted spherical backprojection operator `MeasureTheory.radonDiskBackprojection` on $\mathbb{S}^1 \times \mathbb{R}$, proves its $L^1(\mathbb{D})$ integrability via Tonelli and Cauchy–Schwarz, establishes Fubini adjoint duality against $L^2(\mathbb{D})$ functions, and identifies the Hilbert-space adjoint `radonDiskCLM†` almost everywhere on $\mathbb{D}$ with `radonDiskBackprojection`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MeasureTheory.radonDiskBackprojection`: weighted backprojection of a function on $\mathbb{S}^1 \times \mathbb{R}$ by integrating against $(1 - \langle x, \omega \rangle^2)^{-1/2}$.

**Main results**

- `MeasureTheory.radonDiskBackprojection_eq_realDualRadonTransform`: identification with `realDualRadonTransform` of the weighted profile.
- `MeasureTheory.ae_radonDiskBackprojection_congr` and `MeasureTheory.aestronglyMeasurable_radonDiskBackprojection`: a.e. congruence and strong measurability from `radonDiskMeasure` to `diskMeasure`.
- `MeasureTheory.integrableOn_ball_radonDiskBackprojection`: $L^1(\mathbb{D})$ integrability for $g \in L^2(\mathbb{S}^1 \times \mathbb{R}, \mu_{\mathrm{R}, \mathbb{D}})$.
- `MeasureTheory.integral_radonDiskFun_mul_eq_integral_mul_backprojection`: exact Fubini adjoint identity between `radonDiskFun` and `radonDiskBackprojection`.
- `MeasureTheory.radonDiskBackprojection_ae_eq_adjoint`, `MeasureTheory.coeFn_adjoint_radonDiskCLM_toLp`, `MeasureTheory.norm_adjoint_radonDiskCLM_le`, `MeasureTheory.norm_adjoint_radonDiskCLM_apply_le`, and `MeasureTheory.memLp_radonDiskBackprojection`: exact Hilbert-space adjoint identification, operator norm bound $\sqrt{4\pi}$, and $L^2(\mathbb{D})$ regularity.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Quinto 1983](https://doi.org/10.1016/0022-247x(83)90118-x), *Singular value decompositions and inversion methods for the exterior Radon transform and a spherical transform*


### Chebyshev-II Orthogonality and Ridge Plane-Wave Radon Transform

`PaperLib.Analysis.RadonTransform.DiskSVD.ChebyshevRidge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/ChebyshevRidge.lean) · 8 public theorems · 1 definitions · 420 lines

Flags: 1 formalization caveat

This module establishes $L^2(w)$ and $L^2(\nu_1)$ orthogonality for Chebyshev polynomials of the second kind $U_k$, proves their expansion into first-kind Chebyshev polynomials $T_j$, evaluates the circle Funk–Hecke integral for $U_k$, and computes the exact unit-disk Radon transform of Chebyshev-II ridge plane waves $x \mapsto U_k(\langle x, \xi \rangle)$.

**Main declarations**

- `MeasureTheory.integral_radonDiskWeight_mul_chebyshevU`, `MeasureTheory.integral_radonDiskWeight_mul_chebyshevU_radonWeightMeasure1D`, `MeasureTheory.memLp_radonDiskWeight_mul_chebyshevU`, `MeasureTheory.chebyshevUExpansionCoeff`, `MeasureTheory.chebyshevUExpansionCoeff_def`, `MeasureTheory.chebyshevUExpansionCoeff_apply`, `MeasureTheory.chebyshevU_eq_sum_chebyshevT`.
- `MeasureTheory.integral_eval_chebyshevU_inner_mul_harmonic_toSphere`, `MeasureTheory.radonDiskFun_eval_chebyshevU_inner`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Orthonormal Real Circular Harmonics on the Planar Unit Circle

`PaperLib.Analysis.RadonTransform.DiskSVD.CircularHarmonics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/CircularHarmonics.lean) · 13 public theorems · 2 definitions · 416 lines

This module constructs the $L^2(\sigma)$-orthonormal basis `MeasureTheory.circleHarmonic (m : ℤ)` on $\mathbb{S}^1 \subset \mathbb{R}^2$ (where $\sigma = \mathrm{vol}.\mathrm{toSphere}$ has total mass $2\pi$), proves angular evaluation, antipodal parity, and spherical harmonic degree membership, and packages the family as `MeasureTheory.circleHarmonicHilbertBasis`.

**Main declarations**

- `MeasureTheory.circleHarmonic`, `MeasureTheory.circleHarmonic_def`, `MeasureTheory.circleHarmonic_apply`, `MeasureTheory.circleHarmonic_zero`, `MeasureTheory.circleHarmonic_of_pos`, `MeasureTheory.circleHarmonic_of_neg`, `MeasureTheory.circleSphereHomeomorph_coe_eq_unitCircleMap`, `MeasureTheory.circleHarmonic_unitCircleMap`, `MeasureTheory.circleHarmonic_neg_apply`, `MeasureTheory.circleHarmonic_mem_sphericalHarmonicSubmodule`, `MeasureTheory.integral_circleHarmonic_mul_toSphere`, `MeasureTheory.orthonormal_toLp_circleHarmonic`, `MeasureTheory.orthogonal_span_toLp_circleHarmonic_eq_bot`, `MeasureTheory.circleHarmonicHilbertBasis`, `MeasureTheory.circleHarmonicHilbertBasis_apply`.

**Sources**: [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Unit-Disk Domain, Arcsine Weight Measure, and Sinogram Product Measure

`PaperLib.Analysis.RadonTransform.DiskSVD.Measures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/Measures.lean) · 22 public theorems · 5 definitions · 238 lines

This module defines the ambient geometric domains and finite measures for the singular value decomposition of the planar Radon transform on the open unit disk $\mathbb{D} = B(0, 1) \subset \mathbb{R}^2$:

1. The open unit disk `MeasureTheory.unitDiskSet` and its restricted Lebesgue measure `MeasureTheory.diskMeasure` ($\mathrm{vol}(\mathbb{D}) = \pi$), together with `MeasureTheory.volume_sphere_zero`.
2. The chord half-length weight `MeasureTheory.radonDiskWeight` ($w(s) = \sqrt{1 - s^2}$) and the $1$-dimensional arcsine weight measure `MeasureTheory.radonWeightMeasure1D` ($(1 - s^2)^{-1/2}\,ds$ on $(-1, 1)$ with total mass $\pi$).
3. The finite product sinogram measure `MeasureTheory.radonDiskMeasure` on $\mathbb{S}^1 \times \mathbb{R}$ with total mass $2\pi^2$.

**Main declarations**

- `MeasureTheory.unitDiskSet`, `MeasureTheory.unitDiskSet_def`, `MeasureTheory.mem_unitDiskSet_iff`, `MeasureTheory.diskMeasure`, `MeasureTheory.diskMeasure_def`, `MeasureTheory.diskMeasure_univ`, `MeasureTheory.diskMeasure_real_univ`, `MeasureTheory.volume_sphere_zero`.
- `MeasureTheory.radonDiskWeight`, `MeasureTheory.radonDiskWeight_def`, `MeasureTheory.radonDiskWeight_apply`, `MeasureTheory.radonDiskWeight_nonneg`, `MeasureTheory.radonDiskWeight_pos_of_mem_Ioo`, `MeasureTheory.radonDiskWeight_eq_zero_of_one_le_abs`, `MeasureTheory.continuous_radonDiskWeight`.
- `MeasureTheory.radonWeightMeasure1D`, `MeasureTheory.radonWeightMeasure1D_def`, `MeasureTheory.radonWeightMeasure1D_univ`, `MeasureTheory.radonWeightMeasure1D_compl_Ioo`, `MeasureTheory.radonWeightMeasure1D_compl_Icc`, `MeasureTheory.integral_radonWeightMeasure1D`, `MeasureTheory.integral_radonWeightMeasure1D_eq_intervalIntegral`.
- `MeasureTheory.radonDiskMeasure`, `MeasureTheory.radonDiskMeasure_def`, `MeasureTheory.radonDiskMeasure_univ`, `MeasureTheory.radonDiskMeasure_compl_Ioo`, `MeasureTheory.radonDiskMeasure_compl_Icc`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Quinto 1983](https://doi.org/10.1016/0022-247x(83)90118-x), *Singular value decompositions and inversion methods for the exterior Radon transform and a spherical transform*


### Polynomial Ridge Projections and Unit-Disk Radon Eigenfunctions

`PaperLib.Analysis.RadonTransform.DiskSVD.RidgePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/RidgePolynomial.lean) · 11 public theorems · 1 definitions · 591 lines

This module constructs the explicit bivariate polynomial ridge projection `MeasureTheory.zernikeRidgePoly` of total degree at most $k$, proves its integral representation, establishes vanishing on inadmissible harmonic degrees and parities, computes its exact unit-disk Radon image `MeasureTheory.radonDiskFun_eval_zernikeRidgePoly`, and provides concrete non-vacuity witnesses.

**Main declarations**

- `MeasureTheory.zernikeRidgePoly`, `MeasureTheory.zernikeRidgePoly_def`, `MeasureTheory.totalDegree_zernikeRidgePoly_le`, `MeasureTheory.eval_zernikeRidgePoly_eq_integral`, `MeasureTheory.zernikeRidgePoly_zero`, `MeasureTheory.zernikeRidgePoly_add`, `MeasureTheory.zernikeRidgePoly_smul`, `MeasureTheory.eval_zernikeRidgePoly_eq_zero_of_not_admissible`, `MeasureTheory.zernikeRidgePoly_eq_zero_of_not_admissible`, `MeasureTheory.radonDiskFun_eval_zernikeRidgePoly`, `MeasureTheory.circleHarmonic_witness`, `MeasureTheory.zernikeRidgePoly_one_circleHarmonic_one_witness`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Unit-Disk Radon Transform and $L^2$ Continuity

`PaperLib.Analysis.RadonTransform.DiskSVD.Transform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/DiskSVD/Transform.lean) · 13 public theorems · 2 definitions · 469 lines

This module defines the point-level unit-disk Radon transform `MeasureTheory.radonDiskFun` on $B(0, 1) \subset \mathbb{R}^2$, establishes its chord interval-integral representation on $(-1, 1)$, proves the sharp Cauchy–Schwarz $L^2(\mathbb{D}) \to L^2(\mathbb{S}^1 \times \mathbb{R}, \mu_{\mathrm{R}, \mathbb{D}})$ bound with constant $\sqrt{4\pi}$, and constructs the bounded linear operator `MeasureTheory.radonDiskCLM`.

**Main declarations**

- `MeasureTheory.radonDiskFun`, `MeasureTheory.radonDiskFun_def`, `MeasureTheory.radonDiskFun_apply`, `MeasureTheory.radonDiskFun_eq_zero_of_one_le_abs`, `MeasureTheory.ae_radonDiskFun_congr`, `MeasureTheory.aestronglyMeasurable_radonDiskFun`, `MeasureTheory.lintegral_sq_radonDisk_slice_le`, `MeasureTheory.eLpNorm_radonDiskFun_le`, `MeasureTheory.memLp_radonDiskFun`, `MeasureTheory.ae_integrable_radonDiskFun_line`, `MeasureTheory.radonDiskFun_eq_intervalIntegral`.
- `MeasureTheory.radonDiskCLM`, `MeasureTheory.norm_radonDiskCLM_le`, `MeasureTheory.norm_radonDiskCLM_apply_le`, `MeasureTheory.coeFn_radonDiskCLM`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*; [Quinto 1983](https://doi.org/10.1016/0022-247x(83)90118-x), *Singular value decompositions and inversion methods for the exterior Radon transform and a spherical transform*


### Planar Filtered Backprojection and Radon Inversion

`PaperLib.Analysis.RadonTransform.FilteredBackprojection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/FilteredBackprojection.lean) · 29 public theorems · 10 definitions · 855 lines

Real principal-value Hilbert transform, planar Hilbert and filtered backprojection operators, translation and Deans–Helgason directional-derivative intertwining laws for the real planar Radon transform, and Radon's 2D filtered backprojection inversion and injectivity theorems on $C^2_c(\mathbb{R}^2, \mathbb{R})$.

**Main declarations**

- `MeasureTheory.realHilbertTransformPV`, `MeasureTheory.realHilbertTransformPV_eq_folded_integral`, `MeasureTheory.realHilbertTransformPV_translate`, `MeasureTheory.realHilbertTransformPV_even_neg`, `MeasureTheory.realHilbertTransformPV_odd_neg`.
- `MeasureTheory.planarHilbertBackprojection`, `MeasureTheory.planarFilteredBackprojection`, `MeasureTheory.planarFilteredBackprojection_eq_dualRadon`.
- `MeasureTheory.realRadonTransform_translate`, `MeasureTheory.hasDerivAt_realRadonTransform`, `MeasureTheory.deriv_realRadonTransform`, `MeasureTheory.realRadonTransform_inner_gradient`.
- `MeasureTheory.planarFilteredBackprojection_realRadonTransform`, `MeasureTheory.eq_of_realRadonTransform_eq`, `MeasureTheory.exists_contDiff_hasCompactSupport_filteredBackprojection_pos`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*


### Two-Dimensional Filtered Backprojection Radon Inversion

`PaperLib.Analysis.RadonTransform.FilteredBackprojectionExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/FilteredBackprojectionExt.lean) · 15 public theorems · 1 definitions · 902 lines

Develops Fourier-slice inversion and filtered backprojection (FBP) on $\mathbb{R}^2$ (`EuclideanSpace ℝ (Fin 2)`):

1. **Half-circle polar reduction and Fourier-slice Radon inversion** (`integral_eq_intervalIntegral_unitCircleMap`, `radonTransform_fourier_inversion`, `realRadonTransform_fourier_inversion`).
2. **$C^3_c$ Fourier decay and Hilbert transform of derivatives** (`exists_one_add_norm_pow_mul_norm_fourier_le_of_contDiff`, `deriv_sub_deriv_add_eq_fourier_integral`, `hilbertTransformPV_deriv_eq_fourier`).
3. **Regularity of `realRadonTransform` and 2D Filtered Backprojection** (`hasCompactSupport_realRadonTransform`, `contDiff_realRadonTransform`, `realRadonTransform_filtered_backprojection`, `realRadonTransform_filtered_backprojection_lim`, `exists_realRadonTransform_filtered_backprojection_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`integral_eq_intervalIntegral_unitCircleMap`, `radonTransform_fourier_inversion`, `realRadonTransform_fourier_inversion`, `exists_one_add_norm_pow_mul_norm_fourier_le_of_contDiff`, `integrable_one_add_abs_mul_norm_fourier_of_contDiff_three`, `integrable_abs_mul_norm_fourier_of_contDiff_three`, `deriv_sub_deriv_add_eq_fourier_integral`, `hilbertTransformPV_deriv_eq_fourier`, `hasCompactSupport_realRadonTransform`, `contDiff_realRadonTransform`, `integrable_fourier_euclideanTwo_of_contDiff_three`, `integrable_fourier_ofReal_of_contDiff_three`, `realRadonTransform_filtered_backprojection`, `realRadonTransform_filtered_backprojection_lim`, `exists_realRadonTransform_filtered_backprojection_witness`

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*


### Spherical Funk–Hecke Zonal Mode Multipliers and Even Quadratic Inversion

`PaperLib.Analysis.RadonTransform.FunkMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/FunkMultiplier.lean) · 47 public theorems · 3 definitions · 525 lines

This module formalizes the zonal Legendre polynomial kernel on $[-1, 1]$ via the affine pullback $t \mapsto \widetilde{P}_n\!\left(\frac{1 - t}{2}\right)$ of upstream Mathlib's shifted Legendre polynomials `Polynomial.shiftedLegendre`, the degree-$n$ spherical Funk–Hecke zonal mode multipliers (Legendre moment functionals) $\mathcal{F}_n$ on $[-1, 1]$, their linearity on interval-integrable profiles, their vanishing under opposite reflection parity, and the explicit $\mathbb{R}$-linear isomorphism between even quadratic polynomials $\psi(t) = c_0 + c_2 t^2$ and their Funk moment pairs $(\mathcal{F}_0(\psi), \mathcal{F}_2(\psi))$.

**Main declarations**

- `Polynomial.aeval_add_one_div_two_shiftedLegendre_two`, `Polynomial.aeval_one_sub_div_two_shiftedLegendre_two`, `Polynomial.map_shiftedLegendre_two_comp_half_smul_X_add_one`: closed-form characterizations of the degree-$2$ Legendre polynomial $(3t^2 - 1) / 2$ from `Polynomial.shiftedLegendre`.
- `MeasureTheory.funkModeMultiplier`, `MeasureTheory.funkModeMultiplier_apply`, `MeasureTheory.funkModeMultiplier_zero`, `MeasureTheory.funkModeMultiplier_one`, `MeasureTheory.funkModeMultiplier_two`: degree-$n$ spherical Funk–Hecke zonal mode multipliers on $[-1, 1]$ and their degree-$0$, degree-$1$, and degree-$2$ specializations.
- `MeasureTheory.funkModeMultiplier_add`, `MeasureTheory.funkModeMultiplier_add_of_intervalIntegrable`: linearity of the degree-$n$ Funk–Hecke mode multipliers on interval-integrable profiles.
- `MeasureTheory.funkModeMultiplier_eq_zero_of_even_of_odd_on`, `MeasureTheory.funkModeMultiplier_eq_zero_of_odd_of_even_on`: vanishing of $\mathcal{F}_n(\psi)$ when $n$ and $\psi$ have opposite reflection parity on $[-1, 1]$.
- `MeasureTheory.evenQuadraticPoly`, `MeasureTheory.funkModeMultiplier_zero_evenQuadraticPoly`, `MeasureTheory.funkModeMultiplier_two_evenQuadraticPoly`, `MeasureTheory.funkMomentEvenQuadraticLinearEquiv`: explicit Funk moments, coefficient inversion formulas, and canonical $\mathbb{R}$-linear equivalence for even quadratic polynomials.

**Sources**: [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Quinto 1982](https://doi.org/10.1016/0022-247x(82)90069-5), *Null spaces and ranges for the classical and spherical Radon transforms*


### Gaussian Planar Radon Inversion, Terzioğlu Duality, and Hyperplane Unification

`PaperLib.Analysis.RadonTransform.GaussianInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/GaussianInversion.lean) · 64 public theorems · 2 definitions · 807 lines

This module establishes the closed-form planar Radon transform and Abel--Gaussian product inversion of isotropic radial Gaussians $f_a(x, y) = e^{-a(x^2 + y^2)}$, Terzioğlu's bounded-interval Radon--backprojection duality on $[-R, R]$, and the canonical measure-preserving continuous linear equivalence $\mathbb{R} \times \mathbb{R} \simeq_L[\mathbb{R}] \mathbb{R}^2$ unifying the planar and Euclidean hyperplane Radon and 1D/2D Fourier slice transforms.

**Main declarations**

- `MeasureTheory.planarGaussian`, `MeasureTheory.planarRadonTransform_planarGaussian`, `MeasureTheory.planarGaussian_eq_planarRadonTransform_zero_mul`, `MeasureTheory.injOn_planarRadonTransform_zero_planarGaussian`: isotropic planar Gaussians, exact Gaussian Radon projections, Abel--Gaussian product reconstruction, and parameter injectivity
- `MeasureTheory.truncatedPlanarRadonTransform_mul_eq_intervalIntegral_planarBackprojection`, `MeasureTheory.intervalIntegral_truncatedPlanarRadonTransform_mul_eq`, `MeasureTheory.intervalIntegral_truncatedCylindricalProjection_mul_eq`: Terzioğlu bounded-interval Radon--backprojection duality and vertical-strip specializations
- `MeasureTheory.planarEuclideanEquiv`, `MeasureTheory.measurePreserving_planarEuclideanEquiv`, `MeasureTheory.radonTransform_comp_planarEuclideanEquiv_symm`, `MeasureTheory.angularFourier1D_ofReal_eq`, `MeasureTheory.integrable_planarRadonTransform`, `MeasureTheory.cosineFourierTransform1D_planarRadonTransform`, `MeasureTheory.sineFourierTransform1D_planarRadonTransform`: Euclidean plane identification, hyperplane Radon bridge, Euler trigonometric decomposition of `angularFourier1D`, and the general-angle $L^1(\mathbb{R} \times \mathbb{R})$ 2D Fourier projection-slice theorem

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*


### Hyperplane Radon Transforms, Backprojection Duality, and Fourier Slice Projections

`PaperLib.Analysis.RadonTransform.HyperplaneSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/HyperplaneSlice.lean) · 83 public theorems · 12 definitions · 943 lines

Flags: 1 formalization caveat

This module develops orthogonal hyperplanes $H_\omega = (\mathbb{R}\omega)^\perp \le \mathbb{R}^n$, the measure-preserving orthogonal slice decomposition, the hyperplane Radon transform $R f(\omega, s)$, antipodal symmetry, planar perpendicular line reductions and the open unit-disk chord profile, $L^1$ slice contractivity, the Slice Fubini theorem, spherical backprojection $R^* \varrho$ and adjoint duality, the Fourier slice projection identity in unitary and angular-frequency conventions, and the Radon slice factorization of the continuous ridgelet transform.

**Main declarations**

- `MeasureTheory.orthogonalHyperplane`, `MeasureTheory.orthogonalSliceLinearEquiv`, `MeasureTheory.orthogonalSliceEquiv`, `MeasureTheory.orthogonalSliceMeasurableEquiv`, `MeasureTheory.integral_comp_orthogonalSlice`: orthogonal hyperplane geometry, measure-preserving slice decompositions, and Slice Fubini integration.
- `MeasureTheory.radonTransform`, `MeasureTheory.perpUnit2`, `MeasureTheory.orthogonalHyperplaneEquivReal`, `MeasureTheory.radonTransform_indicator_unitBall_two`, `MeasureTheory.dualRadonTransform`: hyperplane Radon transform, planar unit-disk chord profile, and spherical backprojection duality.
- `MeasureTheory.angularFourier1D`, `MeasureTheory.angularFourierEuclidean`, `MeasureTheory.fourier_radonTransform`, `MeasureTheory.angularFourier1D_radonTransform`, `MeasureTheory.ridgeletTransform`: Fourier slice projection and continuous ridgelet factorization.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Candès & Donoho 1999](https://doi.org/10.1098/rsta.1999.0444), *Ridgelets: a key to higher-dimensional intermittency?*; [Donoho 2000](https://doi.org/10.1137/s0036141098344403), *Orthonormal Ridgelets and Linear Singularities*


### Weighted Light-Ray Time-Fourier Slices, Leibniz Jet Expansion, and Inductive Uniqueness

`PaperLib.Analysis.RadonTransform.LightRay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/LightRay.lean) · 43 public theorems · 2 definitions · 1,205 lines

This module develops 1D time-Fourier slices of weighted light-ray transforms along spatial ray families: Fubini slice formulas, higher $\eta$-derivative Leibniz jet expansions, strong-induction $L^\infty(\mathbb{R} \times X)$ injectivity, $L^1(\mathbb{R})$-dominated infinite-cylinder uniqueness, and 2D Euclidean geodesic segment and continuous tent-cone examples. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.weightedLightRayIntegral`: parameter-shifted weighted light-ray integral $(L_W S)(t) = \int_0^\tau S(t + s, \gamma(s))\,W(s)\,ds$ along a spatial ray $\gamma \colon \mathbb{R} \to X$ with weight $W \colon \mathbb{R} \to \mathbb{C}$ over horizon $\tau \in \mathbb{R}$.
- `PaperLib.MeasureTheory.euclideanTentConeSource`: explicit jointly continuous, compactly supported tent-cone source on $\mathbb{R} \times \mathbb{R}^2$.

**Main results**

- Compact-time support vanishing, $L^1(\mathbb{R})$ integrability, Fubini slice identity, and Leibniz jet formula: `weightedLightRayIntegral_eq_zero_of_notMem_Icc`, `integrable_weightedLightRayIntegral`, `angularFourier1D_weightedLightRayIntegral`, and `iteratedDeriv_angularFourier1D_weightedLightRayIntegral`.
- Strong-induction jet vanishing and weighted light-ray injectivity on bounded measurable and $L^\infty(\mathbb{R} \times X)$ sources: `iteratedDeriv_angularFourier1D_zero_ae_eq_zero_of_weightedLightRayIntegral`, `ae_eq_zero_of_weightedLightRayIntegral_iterated_ae_eq_zero`, `ae_eq_zero_of_weightedLightRayIntegral_ae_eq_zero`, and `ae_eq_zero_of_weightedLightRayIntegral_ae_eq_zero_of_memLp_top`.
- $L^1(\mathbb{R})$-dominated infinite-cylinder Fubini slice identity and measurable/continuous all-frequency uniqueness theorems: `angularFourier1D_weightedLightRayIntegral_of_dom`, `norm_angularFourier1D_slice_le_integral`, `ae_eq_zero_of_weightedLightRayIntegral_ae_eq_zero_of_dom`, `continuous_angularFourier1D_slice_of_dom`, `ae_eq_zero_of_weightedLightRayIntegral_ae_eq_zero_of_dom_continuous`, and `ae_slice_eq_zero_of_weightedLightRayIntegral_ae_eq_zero_of_dom_continuous`.
- 2D Euclidean geodesic segment ray family null-pullback transversality, ray injectivity, and nontriviality of the tent-cone transform: `euclideanSegmentRay_null_pullback`, `ae_eq_zero_of_euclideanSegmentRay_eq_zero`, `eq_zero_of_continuous_of_euclideanSegmentRay_eq_zero`, `euclideanSegmentRay_pos_horizon_measure`, and `not_ae_eq_zero_weightedLightRayIntegral_euclideanTentConeSource`.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Sharpness Counterexamples for Planar Non-Abelian Radon Uniqueness

`PaperLib.Analysis.RadonTransform.NonAbelianRadonTransform.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/NonAbelianRadonTransform/Sharpness.lean) · 26 public theorems · 5 definitions · 956 lines

Establishes all four sharpness counterexamples demonstrating optimality of the hypotheses and gauge-quotiented conclusion of Eskin's planar non-Abelian Radon uniqueness theorem, proved unconditionally under standard Lean axioms:

1. **Non-zero pure-gauge connection**: for rank $n \ge 1$, a nonzero smooth compactly supported pure-gauge connection $(B_1, B_2, 0)$ gauge equivalent to $(0, 0, 0)$ with $S = I_n$ on $\mathbb{R}^2 \times \mathbb{S}^1$.
2. **Single-direction insufficiency**: for rank $n \ge 1$, a nonzero smooth compactly supported pure-Higgs field $(0, 0, A_0)$ not planar gauge equivalent to $(0, 0, 0)$ whose Radon transform along $e_1 = (1, 0)$ is identically $I_n$.
3. **Single-ray $2\pi$ phase wrapping in $\mathrm{SO}(2)$ and $\mathrm{SO}(3)$**: along any $(x_0, \xi_0) \in \mathbb{R}^2 \times \mathbb{S}^1$, a nonnegative smooth compactly supported bump $\varphi$ with $\varphi(x_0) > 0$ and $\int_{\mathbb{R}} \varphi(x_0 + t\xi_0)\,dt = 2\pi$ such that $S(0, 0, \varphi J_k)(x_0, \xi_0) = I_k$ for $k \in \{2, 3\}$.
4. **Non-compact-support failure on $\mathbb{R}^2 \times \mathbb{S}^1$**: the smooth bounded nonzero connection $(A_1, 0, 0)$ with $A_1(x_1, x_2) = \frac{2}{1 + x_1^2} J_2$ whose incoming $\mathrm{SO}(2)$ fundamental matrix exists globally with incoming limit $I_2$ and $S(A_1, 0, 0) \equiv I_2$ everywhere, yet admits no planar or cocompact-decay gauge to $0$.

**Main definitions**

- `PaperLib.MeasureTheory.so2Generator`, `PaperLib.MeasureTheory.so3GeneratorZ`: canonical $2 \times 2$ and $3 \times 3$ skew-symmetric rotation generators $J_2$ and $J_3$.
- `PaperLib.MeasureTheory.arctanConnectionA₁`: smooth bounded non-compactly-supported connection component $A_1(x_1, x_2) = \frac{2}{1 + x_1^2} J_2$.

**Main results**

- `PaperLib.MeasureTheory.so2Generator_transpose`, `PaperLib.MeasureTheory.so2Generator_ne_zero`, `PaperLib.MeasureTheory.norm_so2Generator`, `PaperLib.MeasureTheory.exp_smul_so2Generator`, `PaperLib.MeasureTheory.so3GeneratorZ_transpose`, `PaperLib.MeasureTheory.so3GeneratorZ_ne_zero`, `PaperLib.MeasureTheory.exp_smul_so3GeneratorZ`: skew-symmetry, norms, and matrix exponentials of $J_2$ and $J_3$.
- `PaperLib.MeasureTheory.planarNonAbelianRadonTransform_zero`: triviality of $S(0, 0, 0)$.
- `PaperLib.MeasureTheory.exists_nonzero_pureGauge_planarNonAbelianRadonTransform_eq_one`, `PaperLib.MeasureTheory.exists_nonzero_pureHiggs_horizontal_nonAbelianRadonTransform_eq_one`, `PaperLib.MeasureTheory.exists_nonneg_bump_phaseWrapping_so2_so3`: compactly supported pure-gauge, single-direction, and $2\pi$ phase-wrapping sharpness counterexamples.
- `PaperLib.MeasureTheory.contDiff_arctanConnectionA₁`, `PaperLib.MeasureTheory.arctanConnectionA₁_ne_zero`, `PaperLib.MeasureTheory.norm_arctanConnectionA₁_le`: smoothness, nonvanishing, and boundedness of $A_1$.
- `PaperLib.MeasureTheory.nonCompactSupport_counterexample_hasRayFundamentalMatrix`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_rayFundamentalMatrix_mem_so2`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_tendsto_atBot`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_hasNonAbelianRadonTransform`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_planarNonAbelianRadonTransform_eq_one`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_not_cocompactGauge`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_not_isPlanarGaugeEquivalent_zero_left`, `PaperLib.MeasureTheory.nonCompactSupport_counterexample_not_isPlanarGaugeEquivalent`: non-compact-support counterexample with $S(A_1, 0, 0) \equiv I_2$ and no trivializing gauge.

**Sources**: [Kuchment 2013](https://doi.org/10.1137/1.9781611973297), *The Radon Transform and Medical Imaging*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Novikov 2002](https://doi.org/10.1017/s1474748002000166), *On determination of a gauge field on R^d from its non-Abelian Radon transform along oriented straight lines*; [Zalcman 1982](https://doi.org/10.1112/blms/14.3.241), *Uniqueness and Nonuniqueness for the Radon Transform*


### Planar Radon Normal Operator and Inverse Half-Laplacian

`PaperLib.Analysis.RadonTransform.NormalOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/NormalOperator.lean) · 27 public theorems · 4 definitions · 1,449 lines

This module establishes the Fourier-multiplier inverse half-Laplacian $(-\Delta)^{-1/2}$, the Riesz-potential representation of the planar Radon normal operator $R^* R$, the 1D and planar Radon–Fourier Plancherel pairing identities, and the exact normal-operator identity $R^* R f = 4\pi (-\Delta)^{-1/2} f$ on $\mathbb{R}^2$, verified on a radial Gaussian witness:

1. **Fourier-multiplier inverse half-Laplacian (`MeasureTheory.invSqrtLaplacian`, `MeasureTheory.invSqrtLaplacianC`)**: defined via the fractional Laplacian symbol $\sigma_{-1/2}(\xi) = (2\pi \|\xi\|)^{-1}$ (`TauCeti.PDE.fractionalLaplacianSymbol`), with unfolding/evaluation lemmas, continuity under $L^1$ symbol-weighted Fourier decay, real-valuedness for real inputs, and `MeasureTheory.fourier_invSqrtLaplacian`.
2. **Real planar Radon normal operator Riesz-potential formula**: bridges `MeasureTheory.realDualRadonTransform` and `MeasureTheory.realRadonTransform` to the $1$-Riesz integral $2 \int_{\mathbb{R}^2} \|x - y\|^{-1} f(y)\,dy$, together with continuity of backprojections of bounded continuous profiles and local integrability of $R^* R f$ for $f \in L^1(\mathbb{R}^2)$.
3. **Plancherel–Radon pairing and $R^* R f = 4\pi (-\Delta)^{-1/2} f$**: proves the 1D Plancherel inner-product bridge `MeasureTheory.integral_mul_conj_eq_integral_fourier`, the planar Radon–Fourier Plancherel identity `MeasureTheory.integral_realRadonTransform_mul_eq_four_pi_mul_integral_fourier`, almost-everywhere and pointwise equality $R^* R f = 4\pi (-\Delta)^{-1/2} f$, and a full non-vacuity and constant-sharpness verification on the radial Gaussian $f(x) = e^{-\|x\|^2}$.

**Main declarations**

- `MeasureTheory.invSqrtLaplacianC`, `MeasureTheory.invSqrtLaplacian`, `MeasureTheory.continuous_invSqrtLaplacian`, `MeasureTheory.fourier_invSqrtLaplacianC`, `MeasureTheory.fourier_invSqrtLaplacian`.
- `MeasureTheory.realDualRadonTransform_realRadonTransform_eq_two_mul_riesz_integral`, `MeasureTheory.continuous_realDualRadonTransform`, `MeasureTheory.locallyIntegrable_realDualRadonTransform_realRadonTransform`.
- `MeasureTheory.integral_mul_conj_eq_integral_fourier`, `MeasureTheory.ae_memLp_two_realRadonTransform_of_memLp_four_thirds`, `MeasureTheory.integral_realRadonTransform_mul_eq_four_pi_mul_integral_fourier`.
- `MeasureTheory.integral_mul_realDualRadonTransform_realRadonTransform_eq`, `MeasureTheory.realDualRadonTransform_realRadonTransform_ae_eq_four_pi_mul_invSqrtLaplacian`, `MeasureTheory.realDualRadonTransform_realRadonTransform_eq_four_pi_mul_invSqrtLaplacian`, `MeasureTheory.exists_gaussian_radon_normal_operator_witness`.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Planar Oberlin–Stein Inequalities, Bounded Radon Operators, and Radial Abel Formulas

`PaperLib.Analysis.RadonTransform.OberlinStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/OberlinStein.lean) · 19 public theorems · 2 definitions · 1,032 lines

This module completes the planar Oberlin–Stein $L^{3/2}(\mathbb{R}^2) \to L^3(\mathbb{S}^1 \times \mathbb{R})$ mapping theorem under standard Lean axioms, constructs the bounded continuous linear operators `MeasureTheory.realRadonCLM` and `MeasureTheory.realDualRadonCLM`, and establishes the radial Abel integral reductions for the real planar Radon and dual Radon transforms:

1. Dual and primal planar Oberlin–Stein `eLpNorm` inequalities, a.e. slice/backprojection integrability, `MemLp` mapping theorems, and $L^{3/2}$–$L^{3/2}$ adjoint duality.
2. Bounded operators `MeasureTheory.realRadonCLM` and `MeasureTheory.realDualRadonCLM`, exact operator-norm equality $\|R\|_{L^{3/2}\to L^3} = \|R^*\|_{L^{3/2}\to L^3}$, and strict positivity via the unit-disk indicator witness.
3. Radial Abel integral formulas for $R(f_{\mathrm{rad}} \circ \|\cdot\|)$ and $R^*(g)$.

**Main declarations**

- `MeasureTheory.exists_eLpNorm_realDualRadonTransform_oberlinStein`, `MeasureTheory.exists_eLpNorm_realRadonTransform_oberlinStein`, `MeasureTheory.ae_integrable_slice_of_memLp_three_halves`, `MeasureTheory.ae_integrable_dual_of_memLp_three_halves`, `MeasureTheory.memLp_realRadonTransform_of_memLp_three_halves`, `MeasureTheory.memLp_realDualRadonTransform_of_memLp_three_halves`, `MeasureTheory.integral_mul_realDualRadonTransform_of_memLp`.
- `MeasureTheory.realRadonCLM`, `MeasureTheory.realDualRadonCLM`, `MeasureTheory.realRadonCLM_ae_eq`, `MeasureTheory.realDualRadonCLM_ae_eq`, `MeasureTheory.integral_mul_realDualRadonCLM`, `MeasureTheory.norm_realRadonCLM_eq_norm_realDualRadonCLM`, `MeasureTheory.realRadonTransform_indicator_unitBall_two`, `MeasureTheory.norm_realRadonCLM_pos`, `MeasureTheory.norm_realDualRadonCLM_pos`.
- `MeasureTheory.realRadonTransform_radial_eq_integral`, `MeasureTheory.realRadonTransform_radial_eq_abel`, `MeasureTheory.realDualRadonTransform_radial_eq_cos`, `MeasureTheory.realDualRadonTransform_radial_even_eq_cos`, `MeasureTheory.realDualRadonTransform_radial_even_eq_abel`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Phong & Stein 1986](https://doi.org/10.1007/bf02392592), *Hilbert integrals, singular integrals, and Radon transforms I*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Planar Oberlin–Stein Measure-Theoretic Core Estimates

`PaperLib.Analysis.RadonTransform.OberlinStein.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/OberlinStein/Basic.lean) · 3 public theorems · 0 definitions · 877 lines

This module proves the (under standard Lean axioms) Drury–Christ extended-nonnegative Lebesgue integral inequalities underlying the planar Oberlin–Stein $L^{3/2} \to L^3$ mapping theorems:

1. `MeasureTheory.lintegral_mul_dualRadon_eq`: Tonelli adjoint duality for nonnegative measurable functions on $\mathbb{R}^2$ and $\mathbb{S}^1 \times \mathbb{R}$.
2. `MeasureTheory.lintegral_cube_dualRadon_le`: dual $L^{3/2}(\mathbb{S}^1 \times \mathbb{R}) \to L^3(\mathbb{R}^2)$ `lintegral` estimate via trilinear Hölder, pairwise planar linear changes of variables, the sine-metric triangle inequality, and 1D Hardy–Littlewood–Sobolev.
3. `MeasureTheory.lintegral_cube_radon_le`: primal $L^{3/2}(\mathbb{R}^2) \to L^3(\mathbb{S}^1 \times \mathbb{R})$ `lintegral` estimate via monotone truncation duality.

**Main declarations**

- `MeasureTheory.lintegral_mul_dualRadon_eq`
- `MeasureTheory.lintegral_cube_dualRadon_le`
- `MeasureTheory.lintegral_cube_radon_le`

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Phong & Stein 1986](https://doi.org/10.1007/bf02392592), *Hilbert integrals, singular integrals, and Radon transforms I*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### One-Dimensional Angular Paley–Wiener Taylor Expansion and Banach $L^1$ Fourier Uniqueness

`PaperLib.Analysis.RadonTransform.PaleyWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/PaleyWiener.lean) · 20 public theorems · 1 definitions · 515 lines

This module develops the one-dimensional angular-frequency Fourier transform `MeasureTheory.angularVectorFourier1D` for functions taking values in a complex normed space $E$, establishes Banach-valued $L^1(V; E)$ Bochner Fourier uniqueness on finite-dimensional real inner product spaces (bridging `Continuous.eq_zero_of_fourier_eq_zero`), and proves one-dimensional compact-support Paley–Wiener analyticity: every integrable function $g \colon \mathbb{R} \to E$ vanishing almost everywhere outside a bounded closed interval $[a, b]$ has a smooth angular-frequency Fourier transform whose Taylor series around every frequency $\eta_0 \in \mathbb{R}$ converges globally on $\mathbb{R}$, yielding jet uniqueness, open-interval uniqueness, and exterior-ray uniqueness.

**Main declarations**

- `MeasureTheory.angularVectorFourier1D`: Banach-valued one-dimensional angular-frequency Fourier transform $\mathcal{F}_t g(\eta) = \int_{\mathbb{R}} e^{-i \eta t} g(t)\,dt$.
- `MeasureTheory.angularVectorFourier1D_complex_eq_integral`, `MeasureTheory.angularVectorFourier1D_eq_fourier`, `MeasureTheory.fourier_eq_angularVectorFourier1D`: scalar complex integral representation and unitary $2\pi$-rescaling bridge.
- `MeasureTheory.ae_eq_zero_of_integrable_of_fourier_eq_zero`, `MeasureTheory.ae_eq_zero_of_integrable_of_angularVectorFourier1D_eq_zero`, `MeasureTheory.eq_zero_of_continuous_of_integrable_of_angularVectorFourier1D_eq_zero`: Banach-valued $L^1$ Bochner Fourier uniqueness on finite-dimensional inner product spaces and on $\mathbb{R}$.
- `MeasureTheory.hasDerivAt_angularVectorFourier1D_of_ae_support_Icc`, `MeasureTheory.iteratedDeriv_angularVectorFourier1D_of_ae_support_Icc`, `MeasureTheory.hasSum_taylor_angularVectorFourier1D_of_ae_support_Icc`: first and iterated moment derivatives and global Taylor series expansion for compactly supported $L^1(\mathbb{R}; E)$ profiles.
- `MeasureTheory.angularVectorFourier1D_eq_zero_of_iteratedDeriv_eq_zero`, `MeasureTheory.angularVectorFourier1D_eq_zero_of_iteratedDeriv_zero_eq_zero`, `MeasureTheory.ae_eq_zero_of_iteratedDeriv_angularVectorFourier1D_zero_eq_zero`, `MeasureTheory.angularVectorFourier1D_eq_zero_of_eqOn_Ioo`, `MeasureTheory.ae_eq_zero_of_angularVectorFourier1D_eqOn_Ioo`, `MeasureTheory.angularVectorFourier1D_eq_zero_of_abs_gt`, `MeasureTheory.ae_eq_zero_of_angularVectorFourier1D_eq_zero_of_abs_gt`: Paley–Wiener jet, open-interval, and exterior-ray uniqueness theorems.
- `MeasureTheory.angularVectorFourier1D_indicator_Icc_zero`, `MeasureTheory.exists_integrable_ae_support_Icc_angularVectorFourier1D_ne_zero`: interval indicator evaluation at frequency zero and `[Nontrivial E]` Banach non-vacuity witness.

**Sources**: [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*


### Planar Radon Transform, Abel Projection, and Fourier Projection-Slice Duality

`PaperLib.Analysis.RadonTransform.PlanarProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/PlanarProjection.lean) · 148 public theorems · 13 definitions · 1,030 lines

This module formalizes the planar Radon transform, the Abel--Radon radial projection, the 1D cosine and sine Fourier transforms, the cylindrical strip projection and directional backprojection operators, their linearity, antipodal symmetry, radial invariance, and parity properties, and the 1D/2D Fourier projection-slice theorem on separable boxes and tensor products.

**Main declarations**

- `MeasureTheory.planarUnitNormal`, `MeasureTheory.planarUnitTangent`, `MeasureTheory.planarRadonLinePoint`, `MeasureTheory.planarRadonTransform`, `MeasureTheory.truncatedPlanarRadonTransform`: planar frame and full/truncated planar Radon transforms
- `MeasureTheory.abelRadonProjection`, `MeasureTheory.truncatedAbelRadonProjection`, `MeasureTheory.cosineFourierTransform1D`, `MeasureTheory.truncatedCosineFourierTransform1D`, `MeasureTheory.sineFourierTransform1D`: Abel--Radon projections and 1D trigonometric Fourier transforms
- `MeasureTheory.cylindricalProjection`, `MeasureTheory.truncatedCylindricalProjection`, `MeasureTheory.planarBackprojection`: vertical strip projections and directional planar backprojection operator
- `MeasureTheory.planarRadonTransform_add_pi_neg`, `MeasureTheory.truncatedPlanarRadonTransform_add_pi_neg`, `MeasureTheory.planarRadonTransform_radial_eq_abelRadonProjection`, `MeasureTheory.fourier_projection_slice_box`, `MeasureTheory.fourier_projection_slice_full`, `MeasureTheory.fourier_projection_slice_tensor`, `MeasureTheory.fourier_projection_slice_full_tensor`: antipodal symmetry, radial Abel reduction, and 1D/2D cosine Fourier projection-slice duality

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Polynomial-Weighted Radial Integrals, Hadamard Radial Quotients, and Derivative Recurrences

`PaperLib.Analysis.RadonTransform.RadialRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RadialRecurrence.lean) · 64 public theorems · 4 definitions · 902 lines

This module formalizes the one-dimensional polynomial-weighted radial and transverse slice integrals arising in the hyperplane-slice reduction of the Radon transform in odd and even dimensions, together with their Fundamental Theorem of Calculus identities, $C^\infty$ smoothness, Hadamard division identities, and higher-order derivative recurrences at the origin:

1. **Odd radial moments and polynomial-weighted radial integrals** (`MeasureTheory.radialMomentIntegral`, `MeasureTheory.radialPolyIntegral`): binomial expansion, `Function.Even` parity, Fundamental Theorem of Calculus $\Psi_0'(s) = -s S(s)$, polynomial derivative recurrence $\Psi_{j+1}'(s) = -2(j + 1)s \Psi_j(s)$, and $C^\infty$ regularity.
2. **Leibniz origin rule and iterated derivative recurrences** (`MeasureTheory.iteratedDeriv_succ_const_mul_self_zero`, `MeasureTheory.iteratedDeriv_even_radialPolyIntegral_zero`): origin evaluation of $(c \cdot s \cdot g(s))^{(m+1)}$, higher-order recurrence $\Psi_{j+1}^{(k+2)}(0) = -2(j + 1)(k + 1)\Psi_j^{(k)}(0)$, and closed-form factorial formula $\Psi_j^{(2j+2)}(0) = (-1)^{j+1}(2j + 1)!\, S(0)$.
3. **Iterated derivative parity, Hadamard radial quotients, and transverse polynomial integrals** (`Function.Even.deriv`, `MeasureTheory.evenRadialQuotient`, `MeasureTheory.evenTransversePolyIntegral`): parity of derivatives and iterated derivatives over normed spaces, Hadamard division $S'(r) = r Q_S(r)$, smooth chain rule for $t \mapsto S(\sqrt{t^2 + \rho^2})$, integration by parts in $\rho$, and closed-form $(2j)$-th origin derivative $\widetilde{\Omega}_j^{(2j)}(0)$.

**Main declarations**

- `MeasureTheory.radialMomentIntegral`, `MeasureTheory.radialPolyIntegral`, `MeasureTheory.radialPolyIntegral_eq_sum_radialMomentIntegral`
- `MeasureTheory.hasDerivAt_radialMomentIntegral`, `MeasureTheory.deriv_radialMomentIntegral`, `MeasureTheory.hasDerivAt_radialPolyIntegral_zero`, `MeasureTheory.hasDerivAt_radialPolyIntegral_succ`, `MeasureTheory.deriv_radialPolyIntegral_zero`, `MeasureTheory.deriv_radialPolyIntegral_succ`, `MeasureTheory.contDiff_radialMomentIntegral`, `MeasureTheory.contDiff_radialPolyIntegral`
- `MeasureTheory.iteratedDeriv_succ_const_mul_self_zero`, `MeasureTheory.iteratedDeriv_two_radialPolyIntegral_zero`, `MeasureTheory.iteratedDeriv_succ_succ_radialPolyIntegral_succ_zero`, `MeasureTheory.iteratedDeriv_radialPolyIntegral_succ_zero`, `MeasureTheory.iteratedDeriv_even_radialPolyIntegral_zero`
- `Function.Even.deriv`, `Function.Odd.deriv`, `Function.Even.deriv_zero`, `Function.Even.iteratedDeriv_even`, `Function.Even.iteratedDeriv_odd`, `Function.Odd.iteratedDeriv_even`, `Function.Odd.iteratedDeriv_odd`, `Function.Even.iteratedDeriv_odd_zero`, `Function.Odd.iteratedDeriv_even_zero`
- `MeasureTheory.evenRadialQuotient`, `MeasureTheory.deriv_eq_mul_evenRadialQuotient`, `MeasureTheory.evenRadialQuotient_eq_div`, `MeasureTheory.contDiff_evenRadialQuotient`, `MeasureTheory.even_evenRadialQuotient`, `MeasureTheory.evenRadialQuotient_eq_zero_of_abs_ge`, `MeasureTheory.hasDerivAt_even_comp_sqrt_sq_add_sq`
- `MeasureTheory.evenTransversePolyIntegral`, `MeasureTheory.even_evenTransversePolyIntegral`, `MeasureTheory.evenTransversePolyIntegral_eq_zero_of_abs_ge`, `MeasureTheory.hasDerivAt_evenTransversePolyIntegral`, `MeasureTheory.deriv_evenTransversePolyIntegral`, `MeasureTheory.contDiff_evenTransversePolyIntegral`, `MeasureTheory.evenTransversePolyIntegral_evenRadialQuotient_succ_eq`, `MeasureTheory.hasDerivAt_evenTransversePolyIntegral_succ`, `MeasureTheory.deriv_evenTransversePolyIntegral_succ`, `MeasureTheory.iteratedDeriv_succ_succ_evenTransversePolyIntegral_succ_zero`, `MeasureTheory.iteratedDeriv_even_evenTransversePolyIntegral_zero`

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*


### Symmetric Interval Calculus and Archimedes Radial Shell Inversion

`PaperLib.Analysis.RadonTransform.RadialShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RadialShell.lean) · 51 public theorems · 3 definitions · 712 lines

This module formalizes the one-dimensional inversion calculi and unit-ball radial extension underlying three-dimensional Funk and Archimedes hat-box Radon inversion:

1. **Symmetric interval folding and left-derivative calculus** (`PaperLib.MeasureTheory.intervalIntegral_symm_eq_zero_to`, `PaperLib.MeasureTheory.derivWithin_Iic_const_mul_symm_intervalIntegral`): folding $\int_{-u}^u M(z)\,dz = \int_0^u (M(z) + M(-z))\,dz$ and differentiating within $(-\infty, u_0]$.
2. **Archimedes radial-shell tail integral and second-derivative inversion** (`PaperLib.MeasureTheory.radialShellTailIntegral`, `PaperLib.MeasureTheory.iteratedDeriv_two_of_intervalIntegral_eq_radialShellTailIntegral`): tail integral $\Psi_{S, R}(s) = 2\pi \int_s^R S(r)\,r\,dr$, improper $(s, \infty)$ reduction, evenness, first derivative $-2\pi S(s) s$, and second-derivative inversion $\Phi''(0) = -2\pi S(0)$ without differentiability of $S$ at $0$.
3. **Radial-shell primitive and truncated $\min(r, s)$ kernel identity** (`PaperLib.MeasureTheory.radialShellPrimitive`, `intervalIntegral_two_pi_mul_min_eq_intervalIntegral_radialShellTailIntegral`): primitive $H_{S, R}(s) = \int_0^s 2\pi S(r) r^2\,dr + s \Psi_{S, R}(s)$ and Fubini-type minimum kernel reduction on $[0, R]$ and $(0, \infty)$.
4. **Unit-ball hat-box radial extension and bounded compact-support integrability** (`PaperLib.MeasureTheory.hatBoxRadialExtension`, `PaperLib.MeasureTheory.integrable_hatBoxRadialExtension`, `PaperLib.MeasureTheory.integrable_indicator_Ioo_mul_comp_div`): proper-space compact-support domination, $L^1(\mathbb{R}^3)$ integrability on the open unit shell $0 < \|x\| < 1$, radial moment $1/3$, and cylindrical slice $L^1(\mathbb{R} \times \mathbb{R})$ integrability.

**Main definitions**

- `PaperLib.MeasureTheory.radialShellTailIntegral`: Archimedes radial-shell tail integral $\Psi_{S, R}(s) = 2\pi \int_s^R S(r)\,r\,dr$.
- `PaperLib.MeasureTheory.radialShellPrimitive`: explicit primitive $H_{S, R}(s) = \int_0^s 2\pi S(r)\,r^2\,dr + s\,\Psi_{S, R}(s)$.
- `PaperLib.MeasureTheory.hatBoxRadialExtension`: unit-shell radial extension $F_g(x) = \mathbf{1}_{(0, 1)}(\|x\|)\,g(x_3 / \|x\|)$ on $\mathbb{R}^3$.

**Main results**

- `intervalIntegral_symm_eq_zero_to`, `hasDerivWithinAt_const_mul_symm_intervalIntegral`, `derivWithin_Iic_const_mul_symm_intervalIntegral`, `derivWithin_Iic_one_inv_two_pi_mul_symm_intervalIntegral`: symmetric interval folding and left-derivative calculus at $u_0 = 1$.
- `radialShellTailIntegral_eq_two_pi_mul_radialPolyIntegral_zero`, `setIntegral_Ioi_eq_intervalIntegral_of_eq_zero_of_lt`, `radialShellTailIntegral_eq_two_pi_mul_setIntegral_Ioi`, `hasDerivAt_radialShellTailIntegral`, `even_radialShellTailIntegral`, `eq_radialShellTailIntegral_of_intervalIntegral_eq`, `iteratedDeriv_two_of_intervalIntegral_eq_radialShellTailIntegral`, `exists_not_differentiableAt_iteratedDeriv_two_radialShellTailIntegral`: tail integral calculus, uniqueness from nonnegative half-line integrals, second-derivative inversion at $0$, and non-differentiable profile sharpness.
- `hasDerivAt_radialShellPrimitive`, `intervalIntegral_radialShellTailIntegral`, `intervalIntegral_two_pi_mul_min_eq_intervalIntegral_radialShellTailIntegral`, `setIntegral_Ioi_two_pi_mul_min_eq_intervalIntegral_radialShellTailIntegral`: primitive FTC evaluation and truncated $\min(r, s)$ kernel identities on $[0, R]$ and $(0, \infty)$.
- `integrable_of_norm_le_of_eq_zero_of_norm_gt`, `integrable_hatBoxRadialExtension`, `setIntegral_Ioi_indicator_Ioo_sq`, `integrable_indicator_Ioo_mul_comp_div`, `not_integrable_indicator_Ioo_mul_const_one`: proper-space compact-support integrability, unit-ball extension $L^1$ integrability, radial moment $1/3$, cylindrical slice $L^1(\mathbb{R} \times \mathbb{R})$ integrability, and compact-support sharpness.

**Sources**: Rudin 1987, *Real and Complex Analysis*


### Sectional Volume, Polynomial Moments, and Radical-Polynomial Radon Transforms

`PaperLib.Analysis.RadonTransform.RadicalPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RadicalPolynomial.lean) · 53 public theorems · 5 definitions · 1,054 lines

Flags: states conjecture(s)

This module develops the real-valued hyperplane sectional volume function $A_K(\xi, t)$ on $\mathbb{R}^n$ (`MeasureTheory.sectionalVolume`), establishes its reflection symmetry, translation equivariance, bridge to the complex hyperplane Radon transform, compact-support and polynomial moment identities, defines polynomially integrable bodies (`MeasureTheory.IsPolynomiallyIntegrable`), radical-polynomial Radon transform bodies (`MeasureTheory.HasRadicalPolynomialRadonTransform`), and the open radical-polynomial sectional conjecture (`MeasureTheory.RadicalPolynomialSectionalConjecture`), and proves explicit closed-form sectional volume formulas, exact polynomial degrees, and affine ellipsoid theorems across all dimensions under standard Lean axioms.

**Main declarations**

- `MeasureTheory.sectionalVolume`, `MeasureTheory.sectionalVolume_def`, `MeasureTheory.sectionalVolume_apply`, `MeasureTheory.sectionalVolume_nonneg`, `MeasureTheory.sectionalVolume_neg`, `MeasureTheory.sectionalVolume_vadd`: hyperplane sectional volume $A_K(\xi, t) = \mathrm{vol}_{n-1}(K \cap (t\xi + \xi^\perp))$ and its symmetries.
- `MeasureTheory.ofReal_sectionalVolume_eq_radonTransform`, `MeasureTheory.sectionalVolume_eq_radonTransform_re`, `MeasureTheory.sectionalVolume_eq_zero_of_lt_sInf`, `MeasureTheory.sectionalVolume_eq_zero_of_sSup_lt`, `MeasureTheory.integrable_sectionalVolume_mul_pow`, `MeasureTheory.integral_sectionalVolume_mul_pow`: Radon transform bridge, bounded support, and the polynomial moment identity $\int_{\mathbb{R}} A_K(\xi, t)\, t^k\, dt = \int_K \langle x, \xi \rangle^k\, dx$.
- `MeasureTheory.IsPolynomiallyIntegrable`, `MeasureTheory.HasRadicalPolynomialRadonTransform`, `MeasureTheory.RadicalPolynomialSectionalConjecture`: predicates for polynomial and radical-polynomial integrability and the open sectional-volume characterization conjecture.
- `MeasureTheory.unitBallSectionFactor`, `MeasureTheory.sectionalVolume_closedBall_zero_one`, `MeasureTheory.sectionalVolume_closedBall_zero_one_odd`, `MeasureTheory.sq_sectionalVolume_closedBall_zero_one`, `MeasureTheory.hasRadicalPolynomialRadonTransform_two_of_isEllipsoid`, `MeasureTheory.isPolynomiallyIntegrable_of_isEllipsoid_odd`: unit-ball and general ellipsoid sectional-volume formulas, exact degrees, and low-dimensional witnesses.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Schneider 2013](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn-Minkowski Theory*; [Koldobsky, Merkurjev & Yaskin 2017](https://doi.org/10.1016/j.aim.2017.09.028), *On polynomially integrable convex bodies*; [Zalcman 1980](https://doi.org/10.1080/00029890.1980.11994985), *Offbeat Integral Geometry*; [Tabachnikov 2008](https://doi.org/10.2140/pjm.2008.235.89), *On algebraically integrable outer billiards*


### Real Planar Radon Transform and $L^{4/3} \to L^2$ Bounds

`PaperLib.Analysis.RadonTransform.RealPlanar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RealPlanar.lean) · 49 public theorems · 8 definitions · 1,083 lines

This module develops the foundational theory of the real-valued planar Radon transform $R$ and dual backprojection $R^*$ on $\mathbb{R}^2$ (`EuclideanSpace ℝ (Fin 2)`), equipped with the product measure $\sigma \otimes \mathrm{vol}$ on $\mathbb{S}^1 \times \mathbb{R}$:

1. Real planar Radon transform `MeasureTheory.realRadonTransform`, dual `MeasureTheory.realDualRadonTransform`, product measure `MeasureTheory.radonMeasure2`, exact evaluation $\sigma(\mathbb{S}^1) = 2\pi$, angular parametrization `MeasureTheory.unitCircleMap`, bridges to complex `radonTransform`/`dualRadonTransform`, orthogonal equivariance, dilation scaling, a.e. congruence and measurability, and adjoint duality.
2. Planar $L^{4/3}(\mathbb{R}^2) \to L^2(\mathbb{S}^1 \times \mathbb{R})$ bound via the exact Tonelli–polar identity $\|R f\|_{L^2}^2 = 2 \int f \cdot I_1 f$ and Hardy–Littlewood–Sobolev.

**Main declarations**

- `MeasureTheory.realRadonTransform`, `MeasureTheory.realDualRadonTransform`, `MeasureTheory.radonMeasure2`, `MeasureTheory.unitCircleMap`, `MeasureTheory.toSphere_volume_two_univ`.
- `MeasureTheory.lintegral_sq_radonTransform_eq_two_mul_rieszPotential`, `MeasureTheory.exists_eLpNorm_realRadonTransform_l43_to_l2`.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Phong & Stein 1986](https://doi.org/10.1007/bf02392592), *Hilbert integrals, singular integrals, and Radon transforms I*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Orthogonal Coordinate Slabs and Analytical Radon Transforms of Centered Rectangles

`PaperLib.Analysis.RadonTransform.RectangleChord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RectangleChord.lean) · 88 public theorems · 10 definitions · 960 lines

Flags: 2 formalization caveats

This module develops the affine line-slice geometry, chord parameterizations, directional support criteria, planar and line-slice Lebesgue integrability, closed-form Radon transform branches, area and projection integrals, open-rectangle boundary behavior, and roto-translation equivariance for closed and open orthogonal coordinate slabs and centered axis-aligned rectangles in $\mathbb{R} \times \mathbb{R}$.

**Main declarations**

- `MeasureTheory.planarVerticalBand`, `MeasureTheory.planarHorizontalBand`, `MeasureTheory.planarOpenVerticalBand`, `MeasureTheory.planarOpenHorizontalBand`, `MeasureTheory.planarCenteredRect`, `MeasureTheory.planarCenteredOpenRect`, `MeasureTheory.convex_planarCenteredRect`, `MeasureTheory.convex_planarCenteredOpenRect`: closed/open slabs, centered closed/open rectangles, compactness, openness, convexity, and volume.
- `MeasureTheory.preimage_planarRadonLinePoint_planarVerticalBand_of_sin_ne_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarOpenVerticalBand_of_sin_ne_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarVerticalBand_of_sin_eq_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarOpenVerticalBand_of_sin_eq_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarHorizontalBand_of_cos_ne_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarOpenHorizontalBand_of_cos_ne_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarHorizontalBand_of_cos_eq_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarOpenHorizontalBand_of_cos_eq_zero`: exact Radon line preimages for closed and open slabs at oblique and axis-parallel angles.
- `MeasureTheory.planarRectObliqueEntryParam`, `MeasureTheory.planarRectObliqueExitParam`, `MeasureTheory.planarRectEntryParam`, `MeasureTheory.planarRectExitParam`, `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredRect_of_ne_zero`, `MeasureTheory.preimage_planarRadonLinePoint_planarCenteredOpenRect_of_ne_zero`, `MeasureTheory.planarRectObliqueExitParam_sub_entryParam`, `MeasureTheory.planarRectObliqueEntryParam_le_exitParam_iff`, `MeasureTheory.nonempty_preimage_planarCenteredRect_iff`: unclamped oblique and clamped total entry/exit parameters, unconditional rectangle preimages, trapezoidal chord difference, and directional support $|p| \le a|\cos\theta| + b|\sin\theta|$.
- `MeasureTheory.planarRadonTransform_indicator_planarCenteredRect`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredRect_of_sin_eq_zero`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredRect_of_cos_eq_zero`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredRect_of_oblique`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredRect_of_gt_support`, `MeasureTheory.planarRadonTransform_indicator_planarCenteredOpenRect`, `MeasureTheory.planarRadonTransform_indicator_preimage_planarRotoTranslate_planarCenteredRect`: master closed-form Radon evaluation, all four piecewise branches, open-rectangle agreement and boundary sharpness, 1D projection integral $4\delta a b$, and roto-translation equivariance.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Solmon 1976](https://doi.org/10.1016/0022-247x(76)90008-1), *The X-ray transform*


### Planar Radon Line Loci, Chord Indicator Integrals, and Roto-Translation Equivariance

`PaperLib.Analysis.RadonTransform.RigidLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/RigidLine.lean) · 66 public theorems · 6 definitions · 816 lines

This module develops the affine line geometry, compact-support and finite-sum properties, chord indicator evaluations, and Euclidean rigid-motion (roto-translation) equivariance of the planar Radon transform `MeasureTheory.planarRadonTransform` on $\mathbb{R} \times \mathbb{R}$:

1. **Planar Radon line locus and arc-length isometry**: `MeasureTheory.planarRadonLine`, implicit normal-equation and Euclidean inner-product characterizations, isometric arc-length displacement along `MeasureTheory.planarRadonLinePoint`, compact-support preservation of line slices and sinogram profiles, finite-sum and list-sum linearity, and exact chord-interval indicator formulas over $[s_1, s_2]$, $(s_1, s_2)$, and $\emptyset$.
2. **Planar roto-translations and Radon equivariance**: `MeasureTheory.planarRotoTranslate` and its inverse `MeasureTheory.planarRotoTranslateInv`, bundled equivalences and homeomorphisms, Euclidean distance and Lebesgue volume preservation, exact action on `planarRadonLinePoint`, and full roto-translation, translation, and rotation equivariance of `planarRadonTransform`.

**Main declarations**

- `MeasureTheory.planarRadonLine`, `MeasureTheory.mem_planarRadonLine_iff`, `MeasureTheory.dist_planarEuclideanEquiv_planarRadonLinePoint`, `MeasureTheory.isometry_planarEuclideanEquiv_planarRadonLinePoint`: planar Radon line locus, normal-equation characterization, and Euclidean arc-length isometry.
- `MeasureTheory.hasCompactSupport_planarRadonLinePoint_comp`, `MeasureTheory.hasCompactSupport_planarRadonTransform`, `MeasureTheory.planarRadonTransform_finset_sum`, `MeasureTheory.planarRadonTransform_list_sum`, `MeasureTheory.planarRadonTransform_indicator_of_preimage_eq_Icc`, `MeasureTheory.planarRadonTransform_indicator_of_preimage_eq_Ioo`, `MeasureTheory.planarRadonTransform_indicator_of_preimage_eq_empty`: compact-support sinogram properties, finite-sum linearity, and chord indicator Radon formulas.
- `MeasureTheory.planarRotoTranslate`, `MeasureTheory.planarRotoTranslateInv`, `MeasureTheory.planarRotoTranslateEquiv`, `MeasureTheory.planarRotoTranslateHomeomorph`, `MeasureTheory.measurePreserving_planarRotoTranslate`: planar roto-translation frame, inverse, homeomorphism, and two-dimensional Lebesgue measure preservation.
- `MeasureTheory.planarRotoTranslate_planarRadonLinePoint`, `MeasureTheory.planarRadonTransform_comp_planarRotoTranslate`, `MeasureTheory.planarRadonTransform_translate`, `MeasureTheory.planarRadonTransform_rotate`: exact Radon line transformation and rigid-motion equivariance of `planarRadonTransform`.

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 1965](https://doi.org/10.1007/bf02391776), *The Radon transform on Euclidean spaces, compact two-point homogeneous spaces and Grassmann manifolds*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*


### Spherical Harmonic Radon Slice Formula and Unified Rodrigues Identity

`PaperLib.Analysis.RadonTransform.SphericalHarmonicSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/SphericalHarmonicSlice.lean) · 11 public theorems · 9 definitions · 1,480 lines

Flags: 1 formalization caveat

This module defines the dimension-uniform normalized Gegenbauer/Chebyshev polynomial family $P_l^{(n)}$, proves its unified Rodrigues identity across all dimensions $n \ge 2$, establishes Natterer's spherical harmonic slice identity for the hyperplane Radon transform, and proves the spherical harmonic completeness vanishing criterion on $\mathbb{R}^n$ ($n \ge 2$).

**Main declarations**

- `Polynomial.normalizedGegenbauerPoly` (`_def`, `_of_three_le`, `_of_le_two`, `_zero`), `Polynomial.eval_one_normalizedGegenbauerPoly`, `Polynomial.eval_normalizedGegenbauerPoly_two_cos`, `Polynomial.exists_rodrigues_normalizedGegenbauerPoly`.
- `MeasureTheory.sphericalRadialCoeff` (`_def`, `_apply`), `MeasureTheory.integral_radonTransform_mul_sphericalHarmonic`, `MeasureTheory.eq_zero_of_forall_sphericalRadialCoeff_eq_zero`.

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Ludwig 1966](https://doi.org/10.1002/cpa.3160190105), *The Radon transform on Euclidean space*; [Davison 1981](https://doi.org/10.1080/01630568108816093), *A singular value decomposition for the Radon transform in n-dimensional Euclidean space*


### Ultraspherical Weight Integrals, Annulus Slice Fubini, and Pairing Uniqueness

`PaperLib.Analysis.RadonTransform.UltrasphericalSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RadonTransform/UltrasphericalSlice.lean) · 46 public theorems · 2 definitions · 850 lines

This module develops Ultraspherical weight rescaling, spherical annulus slice Fubini identities on `(-r, r)` and `[-1, 1]`, continuous pairing uniqueness, even folding identities, and `k = 1` specializations to `MeasureTheory.abelBetaKernel`. All results are proved unconditionally under standard Lean axioms:

- **Ultraspherical weight Beta evaluations and linear rescaling** (`PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow`, `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow_eq_mul_Gamma_div`, `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow_mul_div`): symmetric Ultraspherical Beta evaluations on `(-r, r)` in both Legendre-duplicated and Euler Beta ratio forms, radical power identities, bounded measurable integrability, and linear rescaling `z = r * α`.
- **Spherical annulus slice domain and Fubini reduction** (`PaperLib.MeasureTheory.annulusSliceSet`, `PaperLib.MeasureTheory.annulusSliceIntegrand`, `PaperLib.MeasureTheory.integral_Ioo_integral_Ioo_max_annulus_sub_sq_rpow`): horizontal slice integrals, product integrability, and two-dimensional Fubini identities on `{(z, r) ∈ ℝ × ℝ | 1 / 2 < r < 1 ∧ |z| < r}`.
- **Ultraspherical pairing uniqueness, even folding, and `k = 1` specialization** (`PaperLib.MeasureTheory.eqOn_Icc_of_integral_one_sub_sq_rpow_mul_eq`, `PaperLib.MeasureTheory.mul_pow_integral_one_sub_sq_rpow_even`, `PaperLib.MeasureTheory.annulusSliceIntegrand_one`): pointwise uniqueness on `[-1, 1]` from continuous test-function pairing, even-function folding identities, and `k = 1` bridges to `MeasureTheory.abelBetaKernel`.

**Main definitions**

- `PaperLib.MeasureTheory.annulusSliceSet`: the open spherical annulus slice region `{(z, r) ∈ ℝ × ℝ | 1 / 2 < r ∧ r < 1 ∧ |z| < r}`.
- `PaperLib.MeasureTheory.annulusSliceIntegrand`: the indicator-weighted integrand `1_{Ω_ann}(z, r) * r ^ (-(k - 1)) * (r ^ 2 - z ^ 2) ^ ((k - 2) / 2) * g (z / r)`.

**Main results**

- `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow`, `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow_eq_mul_Gamma_div`, `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow_mul_div`: symmetric Ultraspherical Beta evaluations and linear rescaling `z = r * α` on `(-r, r)`.
- `PaperLib.MeasureTheory.integral_annulusSliceIntegrand_fst`, `PaperLib.MeasureTheory.integrable_annulusSliceIntegrand`, `PaperLib.MeasureTheory.integral_integral_Ioi_abs_annulus_sub_sq_rpow`, `PaperLib.MeasureTheory.integral_Ioo_integral_Ioo_max_annulus_sub_sq_rpow`: spherical annulus slice integrability and two-dimensional Fubini reductions.
- `PaperLib.MeasureTheory.eqOn_Icc_of_integral_one_sub_sq_rpow_mul_eq`, `PaperLib.MeasureTheory.mul_pow_integral_one_sub_sq_rpow_even`: continuous test-function uniqueness on `[-1, 1]` and even folding identities.
- `PaperLib.MeasureTheory.annulusSliceIntegrand_one`, `PaperLib.MeasureTheory.integral_Ioo_sub_sq_rpow_one_eq_pi`, `PaperLib.MeasureTheory.intervalIntegrable_abelBetaKernel_one_mul`: `k = 1` specializations and bridges to `MeasureTheory.abelBetaKernel`.

**Sources**: [Whittaker & Watson 1996](https://doi.org/10.1017/9781009004091), *A Course of Modern Analysis*; Rudin 1987, *Real and Complex Analysis*


