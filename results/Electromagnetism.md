# Electromagnetism

Area `PaperLib.Analysis.Electromagnetism` of DeepMind's PaperLib: 11 modules, 619 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 172 | Three-Dimensional Electromagnetic Vector Calculus and Time-Harmonic Maxwell Equations |
| `BiotSavart` | 57 | Three-Dimensional Magnetic Helicity, Biot–Savart Potentials, and Gauge Invariance |
| `DipoleKernel` | 69 | Electrostatic Dipole Field Kernel and Axial Rotations |
| `HalfSpaceIntegrals` | 11 | Three-Dimensional Lebesgue Half-Space Integrals of Isotropic Rank-2 Tensor Fields |
| `IsotropicTensor` | 76 | Isotropic Rank-2 Tensor Kernels and Orthogonal Equivariance on $\mathbb{R}^3$ |
| `ParametricStokes` | 15 | Parametric Three-Dimensional Stokes Theorems for Vector Fields |
| `Piola` | 41 | Piola Transformations, Transformation Optics, and Boundary Trace Invariance |
| `RadialPushforward` | 69 | Orthogonal Radial-Angular Projectors, Affine Radial Blow-Ups, and Linear Rescalings |
| `SlabTransferMatrix` | 20 | Dielectric Slab and Zero-Thickness Surface Sheet Transfer Matrices |
| `WindingGauge` | 60 | Planar Winding Gauge, Gauge Condition, and Curl Recovery |
| `WindingHelicity` | 29 | Winding Helicity, Angular Winding-Rate Bridge, and Twisted Flux-Rope Witness |

### Three-Dimensional Electromagnetic Vector Calculus and Time-Harmonic Maxwell Equations

`PaperLib.Analysis.Electromagnetism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/Basic.lean) · 172 public theorems · 28 definitions · 1,185 lines

This module develops real and complex three-dimensional vector algebra, cofactor cross-product identities, classical Fr\'echet-derivative curl/divergence/gradient calculus, transverse plane waves, regular electromagnetic media, the $H(\mathrm{curl}; \Omega)$ space, tangential boundary traces, and time-harmonic Maxwell equations (for real dissipative and complex material tensors), together with explicit `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- Carriers and geometry: `Electromagnetism.Vec3R`, `Electromagnetism.Vec3C`, `Electromagnetism.Mat3R`, `Electromagnetism.Mat3C`, `Electromagnetism.stdBasisR`, `Electromagnetism.realToComplexVec`, `Electromagnetism.realToComplexMat`, `Electromagnetism.normSqR`, `Electromagnetism.euclidNormR`, `Electromagnetism.unitRadialNormal`, `Electromagnetism.quadFormR`, `Electromagnetism.hermitianDot`, `Electromagnetism.complexVecNormSq`, `Electromagnetism.norm_hermitianDot_le`.
- Algebraic cofactor identities (over any `[CommRing R]`): `Electromagnetism.mulVec_crossProduct_transpose_mulVec`, `Electromagnetism.transpose_mulVec_crossProduct_mulVec`, `Electromagnetism.mulVec_crossProduct_of_mul_eq_one`, `Electromagnetism.crossProduct_transpose_mulVec_of_mul_eq_one`, `Electromagnetism.crossProduct_self_crossProduct_of_unit_of_ortho`.
- Complex 3D differential calculus: `Electromagnetism.partialDerivC`, `Electromagnetism.grad3DC`, `Electromagnetism.curl3DC`, `Electromagnetism.div3DC`, `Electromagnetism.curlCurl3DC`, `Electromagnetism.curl3DC_smul_field`, `Electromagnetism.curl3DC_grad3DC`, `Electromagnetism.div3DC_curl3DC`.
- Plane waves: `Electromagnetism.planeWavePhase`, `Electromagnetism.planeWaveField`, `Electromagnetism.planeWaveMagneticField`, `Electromagnetism.curl3DC_planeWaveField`, `Electromagnetism.curl3DC_planeWaveMagneticField`, `Electromagnetism.satisfiesFreeSpaceMaxwell_planeWave`.
- Media, $H(\mathrm{curl})$, and Maxwell equations: `Electromagnetism.IsRegularEMMedium`, `Electromagnetism.relPermittivity`, `Electromagnetism.MemHCurl`, `Electromagnetism.tangentialTrace`, `Electromagnetism.SatisfiesComplexMaxwellEquations`, `Electromagnetism.SatisfiesMaxwellEquations`, `Electromagnetism.SatisfiesFreeSpaceMaxwell`, and positive/negative witnesses for every predicate.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for three-dimensional electromagnetic vector calculus and time-harmonic Maxwell equations. (172 declarations; Kirsch & Hettlich 2014; Müller 1969)

**Sources**: [Kirsch & Hettlich 2014](https://doi.org/10.1007/978-3-319-11086-8), *The Mathematical Theory of Time-Harmonic Maxwell's Equations*; [Müller 1969](https://doi.org/10.1007/978-3-662-11773-6), *Foundations of the Mathematical Theory of Electromagnetic Waves*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Nédélec 2001](https://doi.org/10.1007/978-1-4757-4393-7), *Acoustic and Electromagnetic Equations*


### Three-Dimensional Magnetic Helicity, Biot–Savart Potentials, and Gauge Invariance

`PaperLib.Analysis.Electromagnetism.BiotSavart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/BiotSavart.lean) · 57 public theorems · 14 definitions · 1,476 lines

Reusable three-dimensional classical magnetic helicity infrastructure on `Vec3 = EuclideanSpace ℝ (Fin 3)`, including the Biot–Savart kernel and vector potential, agreement with the Coulomb-potential Biot–Savart operator `PaperLib.PDE.biotSavartOp` and solenoidal curl recovery, Gauss linking helicity, self-mutual subdomain decompositions, the Poincaré scalar potential lemma on open convex domains, relative magnetic helicity, gauge invariance on 3D boxes and horizontal slabs, and explicit non-vacuity witnesses.

**Main declarations**

- Biot–Savart kernel and potential: `Electromagnetism.biotSavartKernel`, `Electromagnetism.inner_biotSavartKernel_swap`, `Electromagnetism.biotSavartPotentialOn`, `Electromagnetism.biotSavartPotential`, `Electromagnetism.integrable_biotSavartKernel`, `Electromagnetism.biotSavartPotential_eq_biotSavartOp`, `Electromagnetism.vecCurl_biotSavartPotential`.
- Classical helicity, Gauss linking, and decompositions: `Electromagnetism.classicalHelicity`, `Electromagnetism.gaussLinkingHelicity`, `Electromagnetism.gaussLinkingHelicity_symm`, `Electromagnetism.classicalHelicity_biotSavartOn_eq_gaussLinking`, `Electromagnetism.classicalHelicity_biotSavart_eq_gaussLinking`, `Electromagnetism.gaussLinkingHelicity_finset_decomp`, `Electromagnetism.gaussLinkingHelicity_add_decomp`.
- Relative helicity and gauge invariance on boxes and slabs: `Electromagnetism.relativeHelicity`, `Electromagnetism.poincare_scalarPotential_of_vecCurl_eq_zero`, `Electromagnetism.boxSet`, `Electromagnetism.integral_inner_gradient_eq_zero_of_box`, `Electromagnetism.classicalHelicity_gauge_invariant_box`, `Electromagnetism.relativeHelicity_gauge_invariant_box`, `Electromagnetism.slabBox`, `Electromagnetism.integral_inner_gradient_eq_zero_of_slab`, `Electromagnetism.relativeHelicity_gauge_invariant_slab`.
- Non-vacuity witnesses: `Electromagnetism.exists_nontrivial_gaussLinkingHelicity`, `Electromagnetism.exists_nontrivial_relativeHelicity`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for three-dimensional magnetic helicity, Biot-Savart potentials, and gauge invariance. (57 declarations; Moffatt 1969; Cantarella, DeTurck & Gluck 2001)

**Sources**: [Moffatt 1969](https://doi.org/10.1017/s0022112069000991), *The degree of knottedness of tangled vortex lines*; [Cantarella, DeTurck & Gluck 2001](https://doi.org/10.1063/1.1329659), *The Biot–Savart operator for application to knot theory, fluid dynamics, and plasma physics*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


### Electrostatic Dipole Field Kernel and Axial Rotations

`PaperLib.Analysis.Electromagnetism.DipoleKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/DipoleKernel.lean) · 69 public theorems · 5 definitions · 982 lines

This module develops rank-one orthogonal projections along a vector and the electrostatic dipole field kernel on a general real inner product space, together with its three-dimensional Euclidean specialization and axial rotations about the third coordinate axis.

**Main declarations**

- Rank-one orthogonal projections: `Electromagnetism.projParallel`, `Electromagnetism.projPerp`, `Electromagnetism.projParallel_add_projPerp`, `Electromagnetism.inner_projParallel_projPerp`, `Electromagnetism.projParallel_idem`, `Electromagnetism.projPerp_idem`, `Electromagnetism.inner_projParallel_symm`, `Electromagnetism.inner_projPerp_symm`, `Electromagnetism.norm_sq_eq_projParallel_add_projPerp`, `Electromagnetism.projParallel_smul`, `Electromagnetism.projPerp_smul`, `Electromagnetism.projParallel_linearIsometryEquiv`, `Electromagnetism.projPerp_linearIsometryEquiv`, `Electromagnetism.norm_projParallel_le_one`, `Electromagnetism.norm_projPerp_le_one`.
- Electrostatic dipole field kernel: `Electromagnetism.dipoleKernel`, `Electromagnetism.dipoleKernel_smul`, `Electromagnetism.dipoleKernel_smul_pos`, `Electromagnetism.dipoleKernel_eq_projPerp_sub_two_projParallel`, `Electromagnetism.dipoleKernel_linearIsometryEquiv`, `Electromagnetism.inner_dipoleKernel_symm`, `Electromagnetism.norm_dipoleKernel`, `Electromagnetism.norm_dipoleKernel_le`, `Electromagnetism.norm_dipoleKernel_le_sqrt_six`, `Electromagnetism.continuousAt_dipoleKernel`, `Electromagnetism.differentiableAt_dipoleKernel`, `Electromagnetism.contDiffAt_dipoleKernel`, `Electromagnetism.dipoleKernelDerivConst`, `Electromagnetism.dipoleKernelDerivConst_pos`, `Electromagnetism.norm_fderiv_dipoleKernel_le`, `Electromagnetism.norm_dipoleKernel_sub_le_of_segment`.
- 3D Euclidean specialization and axial rotations: `Electromagnetism.frobenius_norm_dipoleKernel_three`, `Electromagnetism.zRotation`, `Electromagnetism.zRotation_zero`, `Electromagnetism.zRotation_add`, `Electromagnetism.zRotation_symm`, `Electromagnetism.continuous_zRotation`, `Electromagnetism.hasDerivAt_zRotation_single_zero`, `Electromagnetism.norm_zRotation_single_zero_sub_sq`, `Electromagnetism.inner_zRotation_single_zero_single_two`, `Electromagnetism.norm_zRotation_single_zero_sub_linear_le`, `Electromagnetism.dipoleKernel_single_two_apply_single_two`, `Electromagnetism.dipoleKernel_single_two_apply_single_zero`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for electrostatic dipole field kernels, rank-one projections, and axial rotations. (69 declarations; Nédélec 2001; Hanson & Yakovlev 2002)

**Sources**: [Nédélec 2001](https://doi.org/10.1007/978-1-4757-4393-7), *Acoustic and Electromagnetic Equations*; [Hanson & Yakovlev 2002](https://doi.org/10.1007/978-1-4757-3679-3), *Operator Theory for Electromagnetics*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Müller 1969](https://doi.org/10.1007/978-3-662-11773-6), *Foundations of the Mathematical Theory of Electromagnetic Waves*


### Three-Dimensional Lebesgue Half-Space Integrals of Isotropic Rank-2 Tensor Fields

`PaperLib.Analysis.Electromagnetism.HalfSpaceIntegrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/HalfSpaceIntegrals.lean) · 11 public theorems · 7 definitions · 994 lines

This module proves exact three-dimensional Bochner/Lebesgue half-space integral formulas over `Electromagnetism.halfSpacePos n = {x | 0 < ⟪x, n⟫_ℝ}` for any unit normal vector $n \in \mathbb{R}^3$ and radial profile functions $a, b : \mathbb{R} \to \mathbb{R}$, together with concrete exponential non-vacuity and anisotropy witnesses, under standard Lean axioms.

**Main declarations**

- `Electromagnetism.integrableOn_halfSpacePos_isotropicRankTwoTensor`, `Electromagnetism.integral_halfSpacePos_isotropicRankTwoTensor`: half-space integrability and exact zeroth-moment evaluation $$\int_{\{x \mid \langle x, n \rangle > 0\}} F_{a, b}(x)\, dx = \frac{2 M_0(a) + M_0(b)}{6} I_3.$$
- `Electromagnetism.integrableOn_halfSpacePos_inner_mul_isotropicRankTwoTensor`, `Electromagnetism.integral_halfSpacePos_inner_mul_isotropicRankTwoTensor`: half-space integrability and exact first-moment evaluation $$\int_{\{x \mid \langle x, n \rangle > 0\}} \langle x, n \rangle F_{a, b}(x)\, dx = \frac{3 M_1(a) + M_1(b)}{16} P_\perp(n) + \frac{M_1(a) + M_1(b)}{8} P_\parallel(n).$$
- `Electromagnetism.integral_halfSpacePos_inner_mul_scalarRankTwoTensor`, `Electromagnetism.integral_halfSpacePos_inner_mul_smul_one`: scalar-isotropy reduction to $(M_1(a) / 4) I_3$ when $a = b$.
- `Electromagnetism.integral_halfSpacePos_isotropicRankTwoTensor_exp_neg_witness`, `Electromagnetism.integral_halfSpacePos_inner_mul_scalarRankTwoTensor_exp_neg_witness`, `Electromagnetism.integral_halfSpacePos_inner_mul_isotropicRankTwoTensor_anisotropy_witness`: concrete exponential non-vacuity and genuine anisotropy witnesses on `halfSpacePos (stdBasisVec 2)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for half-space Bochner-Lebesgue integrals of isotropic rank-two tensor fields. (11 declarations; Gilbarg & Trudinger 2001; Nédélec 2001)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Nédélec 2001](https://doi.org/10.1007/978-1-4757-4393-7), *Acoustic and Electromagnetic Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Isotropic Rank-2 Tensor Kernels and Orthogonal Equivariance on $\mathbb{R}^3$

`PaperLib.Analysis.Electromagnetism.IsotropicTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/IsotropicTensor.lean) · 76 public theorems · 9 definitions · 973 lines

Flags: 1 formalization caveat

This module develops three-dimensional $SO(3)$- and $O(3)$-equivariant rank-2 tensor fields $F : \mathbb{R}^3 \to \mathbb{R}^{3 \times 3}$, the canonical radial-normal / tangential projector decomposition of $O(3)$-equivariant tensor kernels, an explicit $SO(3)$-equivariant skew-symmetric sharpness counterexample, and half-space domains and radial moments, proved under standard Lean axioms.

**Main declarations**

- `Electromagnetism.stdBasisVec`: the $i$-th standard basis vector in `EuclideanSpace ℝ (Fin 3)`.
- `Electromagnetism.IsSO3Equivariant`, `Electromagnetism.IsO3Equivariant`, `Electromagnetism.isO3Equivariant_iff_isSO3Equivariant_and_even`, `Electromagnetism.isO3Equivariant_of_isSO3Equivariant_of_isSymm`: rotational and full orthogonal equivariance for rank-2 tensor fields on $\mathbb{R}^3$, showing that $O(3)$ equivariance is equivalent to $SO(3)$ equivariance together with centrosymmetry $F(-x) = F(x)$, and follows from $SO(3)$ equivariance plus matrix symmetry.
- `Electromagnetism.normalProjMatrix`, `Electromagnetism.tangentProjMatrix`, `Electromagnetism.isotropicRankTwoTensor`, `Electromagnetism.isO3Equivariant_isotropicRankTwoTensor`: the rank-1 normal projector $\hat{x} \otimes \hat{x}$, complementary rank-2 tangential projector $I_3 - \hat{x} \otimes \hat{x}$, and canonical isotropic rank-2 tensor field $a(\|x\|) I_3 + (b(\|x\|) - a(\|x\|)) \hat{x} \otimes \hat{x}$, together with projector algebra, trace identities, and a bridge to `Electromagnetism.dipoleKernel`.
- `Electromagnetism.exists_radial_eq_of_isO3Equivariant`, `Electromagnetism.isotropicRankTwoTensor_inj_on_pos`: complete representation theorem for $O(3)$-equivariant rank-2 tensor fields and uniqueness of the radial profiles $(a, b)$ on $(0, \infty)$.
- `Electromagnetism.crossProductMatrix`, `Electromagnetism.isSO3Equivariant_crossProductMatrix`, `Electromagnetism.not_isO3Equivariant_crossProductMatrix`, `Electromagnetism.not_exists_radial_eq_crossProductTensor`: the skew-symmetric cross-product tensor $[x]_\times$, proving that $SO(3)$ equivariance without centrosymmetry or symmetry admits nonzero skew-symmetric fields outside the isotropic radial class.
- `Electromagnetism.halfSpacePos`, `Electromagnetism.radialMoment`: open half-spaces $\{x \mid \langle x, n \rangle > 0\}$ and 3D radial moments $M_k(f)$ used in `PaperLib.Analysis.Electromagnetism.HalfSpaceIntegrals`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for SO(3)- and O(3)-equivariant isotropic rank-two tensor kernels on R3. (76 declarations; Walpole 1984; Nédélec 2001)

**Sources**: [Walpole 1984](https://doi.org/10.1098/rspa.1984.0008), *Fourth-rank tensors of the thirty-two crystal classes: multiplication tables*; [Nédélec 2001](https://doi.org/10.1007/978-1-4757-4393-7), *Acoustic and Electromagnetic Equations*; [Müller 1969](https://doi.org/10.1007/978-3-662-11773-6), *Foundations of the Mathematical Theory of Electromagnetic Waves*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*


### Parametric Three-Dimensional Stokes Theorems for Vector Fields

`PaperLib.Analysis.Electromagnetism.ParametricStokes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/ParametricStokes.lean) · 15 public theorems · 4 definitions · 600 lines

Classical Kelvin–Stokes theorems for vector fields $A : \mathbb{R}^3 \to \mathbb{R}^3$ pulled back along $C^2$ parametrized surfaces in $\mathbb{R}^3$, derived from the exterior calculus of differential $1$-forms on rectangles, spherical zones/caps, and annuli:

- Pullback $1$-form $\sigma^*(A^\flat)$ on $\mathbb{R}^2$ and $\mathbb{C}$, and its exterior derivative identity $\mathrm{d}(\sigma^*(A^\flat))(e_1, e_2) = \langle (\nabla \times A)(\sigma), \partial_1 \sigma \times \partial_2 \sigma \rangle$ via Schwarz symmetry of second Fréchet derivatives (`Electromagnetism.surfacePullbackOneForm`, `Electromagnetism.extDeriv_surfacePullbackOneForm`, `Electromagnetism.complexPullbackOneForm`, `Electromagnetism.extDeriv_complexPullbackOneForm`).
- Parametric Kelvin–Stokes theorem on coordinate rectangles $[a_1, b_1] \times [a_2, b_2]$ (`Electromagnetism.integral2_vecCurl_cross_eq_boundary`) and the two-path homotopy flux formula when vertical boundary velocities vanish (`Electromagnetism.integral_sub_integral_eq_flux_of_homotopy`).
- Spherical-zone and spherical-cap Kelvin–Stokes theorems in geographic latitude–longitude coordinates (`Electromagnetism.sphericalZone_stokes`, `Electromagnetism.sphericalCapUpper_stokes`, `Electromagnetism.sphericalCapLower_stokes`, `Electromagnetism.shiftedSphericalZone_stokes`) and planar-immersed annular Kelvin–Stokes theorem (`Electromagnetism.annulus_vecCurl_eq_boundary`).

**Main declarations**

- `Electromagnetism.surfacePullbackOneForm`, `Electromagnetism.surfacePullbackOneForm_def`, `Electromagnetism.surfacePullbackOneForm_apply`, `Electromagnetism.surfacePullbackOneForm_single`
- `Electromagnetism.extDeriv_surfacePullbackOneForm`
- `Electromagnetism.integral2_vecCurl_cross_eq_boundary`
- `Electromagnetism.integral_sub_integral_eq_flux_of_homotopy`
- `Electromagnetism.sphericalZone_stokes`, `Electromagnetism.sphericalCapUpper_stokes`, `Electromagnetism.sphericalCapLower_stokes`, `Electromagnetism.shiftedSphericalZone_stokes`
- `Electromagnetism.complexPullbackOneForm`, `Electromagnetism.complexPullbackOneForm_def`, `Electromagnetism.complexPullbackOneForm_apply`, `Electromagnetism.complexPullbackOneForm_single`, `Electromagnetism.extDeriv_complexPullbackOneForm`, `Electromagnetism.annulus_vecCurl_eq_boundary`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for parametric Kelvin-Stokes theorems for three-dimensional vector fields. (15 declarations; Cantarella, DeTurck & Gluck 2001; Lindell 2004)

**Sources**: [Cantarella, DeTurck & Gluck 2001](https://doi.org/10.1063/1.1329659), *The Biot–Savart operator for application to knot theory, fluid dynamics, and plasma physics*; [Lindell 2004](https://doi.org/10.1002/0471723096), *Differential Forms in Electromagnetics*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Piola Transformations, Transformation Optics, and Boundary Trace Invariance

`PaperLib.Analysis.Electromagnetism.Piola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/Piola.lean) · 41 public theorems · 7 definitions · 705 lines

This module develops covariant field pull-backs, contravariant current push-forwards, material tensor push-forwards and pull-backs, the pointwise Piola curl transformation identity (under explicit column curl-freeness, automatically from $C^2$ regularity via Schwarz symmetry, and for constant Jacobians), invariance and bijective equivalence of time-harmonic Maxwell equations (for both real dissipative and general complex material tensors), and tangential boundary trace invariance and spherical radial-angular trace scaling.

**Main declarations**

- Transformation operators: `Electromagnetism.jacobianMat3D`, `Electromagnetism.pullbackField`, `Electromagnetism.pushforwardCurrent`, `Electromagnetism.pushforwardTensor`, `Electromagnetism.pushforwardComplexTensor`, `Electromagnetism.pullbackTensor`, `Electromagnetism.pullbackComplexTensor`.
- Algebraic and round-trip identities: `Electromagnetism.jacobianMat3D_mulVec`, `Electromagnetism.pullbackField_inv`, `Electromagnetism.pushforwardCurrent_inv`, `Electromagnetism.pushforwardTensor_inv`, `Electromagnetism.pushforwardComplexTensor_inv`, `Electromagnetism.pullbackTensor_pushforwardTensor`, `Electromagnetism.pullbackComplexTensor_pushforwardComplexTensor`, `Electromagnetism.quadFormR_pushforwardTensor`, `Electromagnetism.pushforwardTensor_relPermittivity`, `Electromagnetism.pushforward_mulVec_transpose_mulVec`.
- Piola curl identities: `Electromagnetism.grad3DC_comp`, `Electromagnetism.curl3DC_pullbackField`, `Electromagnetism.curl3DC_pullbackField_of_symm`, `Electromagnetism.curl3DC_pullbackField_const`.
- Transformation invariance of Maxwell's equations: `Electromagnetism.satisfiesComplexMaxwellEquations_pullback`, `Electromagnetism.satisfiesComplexMaxwellEquations_pullback_iff`, `Electromagnetism.satisfiesMaxwellEquations_pullback`, `Electromagnetism.satisfiesMaxwellEquations_pullback_iff`.
- Tangential boundary traces: `Electromagnetism.tangentialTrace_pullbackField_of_id`, `Electromagnetism.crossProduct_radial_angular_smul`, `Electromagnetism.tangentialTrace_pullbackField_sphere_scale`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Piola transformations, transformation optics, and boundary trace invariance. (41 declarations; Pendry, Schurig & Smith 2006; Greenleaf, Kurylev, Lassas & Uhlmann 2009)

**Sources**: [Pendry, Schurig & Smith 2006](https://doi.org/10.1126/science.1125907), *Controlling Electromagnetic Fields*; [Greenleaf, Kurylev, Lassas & Uhlmann 2009](https://doi.org/10.1137/080716827), *Cloaking Devices, Electromagnetic Wormholes, and Transformation Optics*; [Nédélec 2001](https://doi.org/10.1007/978-1-4757-4393-7), *Acoustic and Electromagnetic Equations*; [Lindell 2004](https://doi.org/10.1002/0471723096), *Differential Forms in Electromagnetics*


### Orthogonal Radial-Angular Projectors, Affine Radial Blow-Ups, and Linear Rescalings

`PaperLib.Analysis.Electromagnetism.RadialPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/RadialPushforward.lean) · 69 public theorems · 9 definitions · 765 lines

This module develops the 3D orthogonal radial-angular projector algebra, general affine radial blow-up diffeomorphisms $F_{a,b}(y) = (a + b|y|) \hat{y}$, their genuine Fréchet Jacobian matrices, determinants, algebraic inverses, material push-forward tensors, annulus bijectivity, uniform ellipticity bounds, and general isotropic linear rescalings $F_s(y) = s y$.

**Main declarations**

- Outer products and orthogonal radial-angular projectors: `Electromagnetism.vecOuter`, `Electromagnetism.radialProj`, `Electromagnetism.angularProj`, `Electromagnetism.radialProj_transpose`, `Electromagnetism.angularProj_transpose`, `Electromagnetism.radial_angular_transpose`, `Electromagnetism.radialProj_add_angularProj`, `Electromagnetism.radialProj_mul_self`, `Electromagnetism.radialProj_mul_angularProj`, `Electromagnetism.angularProj_mul_radialProj`, `Electromagnetism.angularProj_mul_self`, `Electromagnetism.radial_angular_mul`, `Electromagnetism.quadFormR_radial_angular`, `Electromagnetism.det_radial_angular`, `Electromagnetism.le_quadFormR_radial_angular`, `Electromagnetism.quadFormR_radial_angular_le`.
- General affine radial blow-ups: `Electromagnetism.radialBlowUpMap`, `Electromagnetism.radialBlowUpInv`, `Electromagnetism.radialBlowUpJacobian`, `Electromagnetism.radialBlowUpJacobianInv`, `Electromagnetism.radialBlowUpInv_radialBlowUpMap`, `Electromagnetism.radialBlowUpMap_radialBlowUpInv`, `Electromagnetism.euclidNormR_radialBlowUpMap`, `Electromagnetism.jacobianMat3D_radialBlowUpMap`, `Electromagnetism.det_radialBlowUpJacobian`, `Electromagnetism.radialBlowUpJacobianInv_mul`, `Electromagnetism.pushforward_id_radialBlowUp`, `Electromagnetism.bijOn_radialBlowUpMap_annulus`, `Electromagnetism.isRegularEMMedium_radialBlowUpPushforward`.
- General isotropic linear rescalings: `Electromagnetism.linearRescaleMap`, `Electromagnetism.jacobianMat3D_linearRescaleMap`, `Electromagnetism.det_smul_one_mat3R`, `Electromagnetism.pushforward_const_linearRescale`, `Electromagnetism.pushforwardComplex_const_linearRescale`, `Electromagnetism.pullback_const_linearRescale`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for radial-angular orthogonal projectors and affine radial blow-ups in electromagnetism. (69 declarations; Greenleaf, Kurylev, Lassas & Uhlmann 2009; Pendry, Schurig & Smith 2006)

**Sources**: [Greenleaf, Kurylev, Lassas & Uhlmann 2009](https://doi.org/10.1137/080716827), *Cloaking Devices, Electromagnetic Wormholes, and Transformation Optics*; [Pendry, Schurig & Smith 2006](https://doi.org/10.1126/science.1125907), *Controlling Electromagnetic Fields*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Kirsch & Hettlich 2014](https://doi.org/10.1007/978-3-319-11086-8), *The Mathematical Theory of Time-Harmonic Maxwell's Equations*


### Dielectric Slab and Zero-Thickness Surface Sheet Transfer Matrices

`PaperLib.Analysis.Electromagnetism.SlabTransferMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/SlabTransferMatrix.lean) · 20 public theorems · 2 definitions · 380 lines

This module develops the unimodular $2 \times 2$ complex transfer matrix of a homogeneous dielectric slab of thickness $L$ and electric susceptibility $\chi_{\mathrm{lay}}$, the zero-thickness conductive/polarizable surface sheet transfer matrix of surface susceptibility $\chi_s$, their group composition laws, and the zero-thickness thin-layer limit $L \to 0^+$ under the scaling $\chi_{\mathrm{lay}} = \chi_s / L$, proved under standard Lean axioms.

**Main declarations**

- `Electromagnetism.dielectricSlabMatrix`: $2 \times 2$ propagation transfer matrix of a homogeneous dielectric slab of wavenumber $k_0$, thickness $L$, and susceptibility $\chi_{\mathrm{lay}}$, with entrywise `@[simp, grind =]` API lemmas.
- `Electromagnetism.det_dielectricSlabMatrix`, `Electromagnetism.dielectricSlabMatrix_zero_thickness`, `Electromagnetism.dielectricSlabMatrix_add_thickness`, `Electromagnetism.dielectricSlabMatrix_mul_neg_thickness`: unimodularity, zero-thickness identity, thickness additivity, and inverse-thickness cancellation for `dielectricSlabMatrix`.
- `Electromagnetism.surfaceSheetMatrix`, `Electromagnetism.det_surfaceSheetMatrix`, `Electromagnetism.surfaceSheetMatrix_zero`, `Electromagnetism.surfaceSheetMatrix_mul`, `Electromagnetism.surfaceSheetMatrix_inv`, `Electromagnetism.surfaceSheetMatrix_one_one_ne_one`: $2 \times 2$ zero-thickness surface sheet transfer matrix, unimodularity, additive composition law in surface susceptibility, inverse identity, and concrete non-vacuity check.
- `Electromagnetism.tendsto_dielectricSlabMatrix_thinLayer`: entrywise convergence `dielectricSlabMatrix k₀ L (χs / L) → surfaceSheetMatrix k₀ χs` as `L → 0⁺`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for dielectric slab and zero-thickness surface sheet transfer matrices. (20 declarations; Lindell 2004; Pendry, Schurig & Smith 2006)

**Sources**: [Lindell 2004](https://doi.org/10.1002/0471723096), *Differential Forms in Electromagnetics*; [Pendry, Schurig & Smith 2006](https://doi.org/10.1126/science.1125907), *Controlling Electromagnetic Fields*; [Hanson & Yakovlev 2002](https://doi.org/10.1007/978-1-4757-3679-3), *Operator Theory for Electromagnetics*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*


### Planar Winding Gauge, Gauge Condition, and Curl Recovery

`PaperLib.Analysis.Electromagnetism.WindingGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/WindingGauge.lean) · 60 public theorems · 12 definitions · 850 lines

Reusable three-dimensional magnetic helicity infrastructure in the planar winding gauge $\mathbf{A}^W$, connecting the Biot–Savart-type horizontal winding potential to the two-dimensional planar Newtonian kernel `TauCeti.planarNewtonianKernel` on slices $\mathbb{C} \times \{z\}$, establishing the horizontal divergence-free gauge condition $\nabla^\perp \cdot \mathbf{A}^W = 0$, and recovering $\nabla \times \mathbf{A}^W = \mathbf{B}$ for compactly supported $C^2$ divergence-free fields.

**Main declarations**

- Horizontal plane coordinates and angular winding rate: `Electromagnetism.horizProj`, `Electromagnetism.slabVec`, `Electromagnetism.horizVec`, `Electromagnetism.slabVecCLE`, `Electromagnetism.planarAngle`, `Electromagnetism.planarAngle_eq_arctan`, `Electromagnetism.planarAngleRate`, `Electromagnetism.planarAngleRate_symm`, `Electromagnetism.hasDerivAt_planarAngle`, `Electromagnetism.hasDerivAt_liftedPlanarAngle`, `Electromagnetism.integral_planarAngleRate_eq_sub_of_lift`.
- Winding kernel and winding vector potential: `Electromagnetism.windingKernel`, `Electromagnetism.inner_windingKernel_swap`, `Electromagnetism.windingPotentialOn`, `Electromagnetism.windingPotential`, `Electromagnetism.planarDiv`, `Electromagnetism.sliceNewtonianPotential`, `Electromagnetism.windingPotential_eq_newtonianDeriv`, `Electromagnetism.planarDiv_windingPotential_eq_zero`, `Electromagnetism.vecCurl_windingPotential_eq_self`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar winding gauge, gauge-fixing kernels, and curl recovery. (60 declarations; Cantarella, DeTurck & Gluck 2001; Moffatt 1969; Vishniac & Cho 2001)

**Sources**: [Cantarella, DeTurck & Gluck 2001](https://doi.org/10.1063/1.1329659), *The Biot–Savart operator for application to knot theory, fluid dynamics, and plasma physics*; [Moffatt 1969](https://doi.org/10.1017/s0022112069000991), *The degree of knottedness of tangled vortex lines*; [Vishniac & Cho 2001](https://doi.org/10.1086/319817), *Magnetic Helicity Conservation and Astrophysical Dynamos*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Galdi 1994](https://doi.org/10.1007/978-1-4757-3866-7), *An Introduction to the Mathematical Theory of the Navier-Stokes Equations*


### Winding Helicity, Angular Winding-Rate Bridge, and Twisted Flux-Rope Witness

`PaperLib.Analysis.Electromagnetism.WindingHelicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Electromagnetism/WindingHelicity.lean) · 29 public theorems · 8 definitions · 1,025 lines

Reusable three-dimensional magnetic helicity infrastructure for the planar winding helicity $H^W$ on horizontal slabs $\mathbb{R}^2 \times (z_0, z_1)$, establishing its potential representation $H^W_{S_1, S_2}(\mathbf{B}_1, \mathbf{B}_2) = \int_{\Omega_1} \langle \mathbf{A}^W_{S_2}(\mathbf{B}_2), \mathbf{B}_1 \rangle$, exchange symmetry, bilinearity, equivalence with the field-line angular winding rate $\frac{\mathrm{d}\theta}{\mathrm{d}z} B_z(\mathbf{x}) B_z(\mathbf{y})$, and a smooth, compactly supported, divergence-free twisted flux-rope witness with strictly positive winding helicity.

**Main declarations**

- Winding helicity and potential representation: `Electromagnetism.windingHelicityOn`, `Electromagnetism.windingHelicityMutual`, `Electromagnetism.windingHelicitySlab`, `Electromagnetism.slabDomain`, `Electromagnetism.integrableOn_windingKernel_slab_of_continuous_hasCompactSupport`, `Electromagnetism.windingHelicityMutual_eq_integral_windingPotential`.
- Symmetry, bilinearity, and $\frac{\mathrm{d}\theta}{\mathrm{d}z}$ bridge: `Electromagnetism.integral_inner_windingPotential_symm`, `Electromagnetism.windingHelicityMutual_add_left`, `Electromagnetism.windingHelicityMutual_add_right`, `Electromagnetism.windingHelicityMutual_smul_left`, `Electromagnetism.windingHelicityMutual_smul_right`, `Electromagnetism.fieldLineTangent`, `Electromagnetism.bz_smul_fieldLineTangent`, `Electromagnetism.inner_windingKernel_eq_planarAngleRate`, `Electromagnetism.windingHelicityMutual_eq_integral_planarAngleRate`, `Electromagnetism.windingHelicityMutual_eq_integral_fieldLineTangent`.
- Twisted flux-rope witness: `Electromagnetism.twistedFluxRopeField`, `Electromagnetism.contDiff_twistedFluxRopeField`, `Electromagnetism.spatialDiv_twistedFluxRopeField_eq_zero`, `Electromagnetism.exists_nontrivial_windingGauge_fluxRope`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for winding helicity, angular winding-rate representations, and flux-rope invariants. (29 declarations; Moffatt 1969; Cantarella, DeTurck & Gluck 2001; Vishniac & Cho 2001)

**Sources**: [Moffatt 1969](https://doi.org/10.1017/s0022112069000991), *The degree of knottedness of tangled vortex lines*; [Cantarella, DeTurck & Gluck 2001](https://doi.org/10.1063/1.1329659), *The Biot–Savart operator for application to knot theory, fluid dynamics, and plasma physics*; [Vishniac & Cho 2001](https://doi.org/10.1086/319817), *Magnetic Helicity Conservation and Astrophysical Dynamos*; [Arnold & Khesin 1998](https://doi.org/10.1007/b97593), *Topological Methods in Hydrodynamics*; [Lindell 2004](https://doi.org/10.1002/0471723096), *Differential Forms in Electromagnetics*


