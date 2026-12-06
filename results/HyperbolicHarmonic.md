# Hyperbolic Harmonic

Area `PaperLib.Analysis.HyperbolicHarmonic` of DeepMind's PaperLib: 9 modules, 392 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryJacobian` | 43 | Hyperbolic Poisson Kernel, Boundary Radon–Nikodym Jacobian, and Dirichlet Problem |
| `EuclideanPoisson` | 8 | Euclidean Poisson Bridge for `genPoissonIntegral 1 (dim E / 2)` |
| `GeneralizedPoisson` | 60 | Generalized Poisson Kernels, Origin Gradients, and Spherical-Cap Extremals |
| `Laplacian` | 97 | The Hyperbolic Laplacian, Möbius Invariance, and Maximum Principle |
| `Mobius` | 46 | Ahlfors–Stoll Möbius Automorphisms on the Real Unit Ball |
| `MobiusExt` | 52 | Involutive Real Unit-Ball Möbius Transformations |
| `PoissonIntegral` | 30 | Invariant (Hyperbolic) Poisson Integral, Regularity, and Möbius Gradient Formula |
| `PoissonKernel` | 48 | Hyperbolic Laplacian, Invariant Poisson Kernel, and Boundary Möbius Measure |
| `PoissonRepresentation` | 8 | Mean-Value Properties, Boundary Uniqueness, and Bounded Poisson Representation |

### Hyperbolic Poisson Kernel, Boundary Radon–Nikodym Jacobian, and Dirichlet Problem

`PaperLib.Analysis.HyperbolicHarmonic.BoundaryJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/BoundaryJacobian.lean) · 43 public theorems · 2 definitions · 1,452 lines

On a finite-dimensional real inner product space `E` of dimension `n = Module.finrank ℝ E`, the hyperbolic Poisson kernel `InnerProductSpace.hyperbolicPoissonKernel` and integral operator `InnerProductSpace.hyperbolicPoissonIntegral` specialize `InnerProductSpace.genPoissonKernel` and `InnerProductSpace.genPoissonIntegral` to `(α, β) = (n - 1, n - 1)`.

**Main declarations**

- `InnerProductSpace.hyperbolicPoissonKernel`, `InnerProductSpace.hyperbolicPoissonIntegral`: the hyperbolic Poisson kernel `P_{n - 1, n - 1}(x, y)` and integral operator against `TauCeti.Probability.uniformSphereMeasure E`, together with `EuclideanSpace ℝ (Fin n)` bridges.
- `InnerProductSpace.genPoissonKernel_realBallMobius_mul`, `InnerProductSpace.hyperbolicPoissonKernel_realBallMobius_mul`: diagonal `(α, α)` and hyperbolic Poisson kernel Möbius cocycle identities.
- `InnerProductSpace.map_withDensity_hyperbolicPoissonKernel_toSphere_volume`, `InnerProductSpace.map_withDensity_hyperbolicPoissonKernel_uniformSphereMeasure`: boundary Radon–Nikodym Jacobian of `realBallMobiusSphere`.
- `InnerProductSpace.integral_hyperbolicPoissonKernel`, `InnerProductSpace.integral_genPoissonKernel_hyperbolic`, `InnerProductSpace.hyperbolicPoissonIntegral_const`, `InnerProductSpace.abs_hyperbolicPoissonIntegral_le`: total mass normalization, constant reproduction, and `L^∞` contraction.
- `InnerProductSpace.integrable_comp_realBallMobiusSphere_mul_genPoissonKernel_iff`, `InnerProductSpace.integral_comp_realBallMobiusSphere_mul_genPoissonKernel`, `InnerProductSpace.hyperbolicPoissonIntegral_comp_realBallMobiusSphere`, `InnerProductSpace.hyperbolicPoissonIntegral_comp_linearIsometryEquiv`: sphere change of variables and Möbius / orthogonal equivariance.
- `InnerProductSpace.contDiffOn_genPoissonIntegral`, `InnerProductSpace.contDiffOn_hyperbolicPoissonIntegral`, `InnerProductSpace.hasFDerivAt_genPoissonIntegral`, `InnerProductSpace.laplacian_genPoissonIntegral`, `InnerProductSpace.hyperbolicLaplacian_genPoissonIntegral`, `InnerProductSpace.isHyperbolicHarmonic_hyperbolicPoissonIntegral`: `C^∞` smoothness, differentiation under the integral sign, and hyperbolic harmonicity.
- `InnerProductSpace.tendsto_uniformly_hyperbolicPoissonIntegral_smul`, `InnerProductSpace.tendsto_hyperbolicPoissonIntegral_nhdsWithin_ball`, `InnerProductSpace.exists_isHyperbolicHarmonic_continuousOn_closedBall_eq`, `InnerProductSpace.eqOn_closedBall_of_isHyperbolicHarmonic_continuousOn`, `InnerProductSpace.eqOn_hyperbolicPoissonIntegral_of_isHyperbolicHarmonic_continuousOn`: uniform radial and boundary convergence, and continuous Dirichlet existence, uniqueness, and representation for `Δ_h`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the hyperbolic Poisson kernel, boundary Radon–Nikodym Jacobian, and Dirichlet problem on the real unit ball. (43 declarations; Stoll 1994; Burgeth 1992)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Burgeth 1992](https://doi.org/10.1007/bf02567058), *A Schwarz Lemma for harmonic and hyperbolic-harmonic functions in higher dimensions*


### Euclidean Poisson Bridge for `genPoissonIntegral 1 (dim E / 2)`

`PaperLib.Analysis.HyperbolicHarmonic.EuclideanPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/EuclideanPoisson.lean) · 8 public theorems · 0 definitions · 329 lines

This module establishes the Euclidean Poisson bridge `(α, β) = (1, dim E / 2)` on top of `PaperLib.Analysis.HyperbolicHarmonic.BoundaryJacobian`:

- `InnerProductSpace.genPoissonKernel_one_half_dim_euclideanSpace`: identification of `genPoissonKernel 1 (n / 2)` on `EuclideanSpace ℝ (Fin n)` (`n ≠ 0`) with `n * volume.real (ball 0 1) * TauCeti.ballPoissonKernel n`.
- `InnerProductSpace.harmonicOnNhd_genPoissonKernel_one_half_dim`, `InnerProductSpace.contDiffOn_genPoissonIntegral_one_half_dim`, `InnerProductSpace.harmonicOnNhd_genPoissonIntegral_one_half_dim`: Euclidean harmonicity of `genPoissonKernel 1 (dim E / 2)` on `{y}ᶜ` and `C^∞` smoothness plus Euclidean harmonicity of `genPoissonIntegral 1 (dim E / 2) f` on `Metric.ball (0 : E) 1`.
- `InnerProductSpace.tendsto_genPoissonIntegral_one_half_dim_nhdsWithin_ball`, `InnerProductSpace.tendsto_uniformly_genPoissonIntegral_one_half_dim_smul`: boundary attainment and uniform radial convergence for continuous sphere data `f`.
- `InnerProductSpace.exists_harmonicOnNhd_continuousOn_closedBall_eq_genPoissonIntegral`, `InnerProductSpace.eqOn_genPoissonIntegral_one_half_dim_of_harmonicOnNhd_continuousOn`: continuous Dirichlet existence and representation on `Metric.ball (0 : E) 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`genPoissonKernel_one_half_dim_euclideanSpace`, `harmonicOnNhd_genPoissonKernel_one_half_dim`, `contDiffOn_genPoissonIntegral_one_half_dim`, `harmonicOnNhd_genPoissonIntegral_one_half_dim`, `tendsto_genPoissonIntegral_one_half_dim_nhdsWithin_ball`, `tendsto_uniformly_genPoissonIntegral_one_half_dim_smul`, `exists_harmonicOnNhd_continuousOn_closedBall_eq_genPoissonIntegral`, `eqOn_genPoissonIntegral_one_half_dim_of_harmonicOnNhd_continuousOn`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for identification of the classical Euclidean Poisson kernel and integral within the generalized (alpha, beta)-Poisson family. (8 declarations; Stoll 1994; Bogachev 2007)

**Sources**: [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Generalized Poisson Kernels, Origin Gradients, and Spherical-Cap Extremals

`PaperLib.Analysis.HyperbolicHarmonic.GeneralizedPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/GeneralizedPoisson.lean) · 60 public theorems · 8 definitions · 1,340 lines

In a real inner product space `E`, the generalized `(α, β)`-Poisson kernel `InnerProductSpace.genPoissonKernel α β x y = (1 - ‖x‖ ^ 2) ^ α / ‖x - y‖ ^ (2 * β)` unifies the classical Euclidean harmonic Poisson kernel `(α, β) = (1, dim E / 2)` and the hyperbolic-harmonic Poisson-Szegő kernel `(α, β) = (dim E - 1, dim E - 1)` on the unit ball `Metric.ball (0 : E) 1`.

**Main declarations**

- `InnerProductSpace.genPoissonKernel`, `InnerProductSpace.genPoissonIntegral`: the generalized `(α, β)`-Poisson kernel and integral against `TauCeti.Probability.uniformSphereMeasure E`, with isometry invariance and the Euclidean harmonic bridge `InnerProductSpace.genPoissonIntegral_one_half_dim_eq_ballPoissonIntegral`.
- `InnerProductSpace.hasFDerivAt_genPoissonIntegral_zero`, `InnerProductSpace.hasGradientAt_genPoissonIntegral_zero`, `InnerProductSpace.gradient_genPoissonIntegral_zero`, `InnerProductSpace.inner_gradient_genPoissonIntegral_zero`: exact Fréchet derivative, gradient, and directional derivative of `genPoissonIntegral α β f` at the origin.
- `InnerProductSpace.sphericalCapExtremalData`, `InnerProductSpace.genPoissonCapExtremal`, `InnerProductSpace.genPoissonOriginGradBound`: spherical-cap `±1` boundary data, its generalized Poisson extension, and the sharp origin gradient bound `D_n(γ, β)`, with `InnerProductSpace.genPoissonCapExtremal_zero`, `InnerProductSpace.integral_inner_openSphericalCap_uniformSphereMeasure`, `InnerProductSpace.gradient_genPoissonCapExtremal_zero`, `InnerProductSpace.norm_gradient_genPoissonCapExtremal_zero`, and `InnerProductSpace.genPoissonCapExtremal_mem_Ioo_of_integral_eq_one`.
- `InnerProductSpace.norm_gradient_genPoissonIntegral_zero_le_of_ae`, `InnerProductSpace.norm_gradient_genPoissonIntegral_zero_le`, `InnerProductSpace.isGreatest_norm_gradient_genPoissonIntegral_zero`, `InnerProductSpace.csSup_norm_gradient_genPoissonIntegral_zero`: sharp origin gradient bound and supremum attainment over measurable `[-1, 1]`-valued boundary data with prescribed origin value.
- `InnerProductSpace.sphericalCapOriginRatio`, `InnerProductSpace.genPoissonOriginGradBound_eq_mul_sphericalCapOriginRatio`, `InnerProductSpace.tendsto_sphericalCapOriginRatio_nhdsGT_zero`: normalized small-cap origin ratio `C_n(γ)` factoring `D_n(γ, β) = β * C_n(γ) * (1 - a ^ 2)` and converging to `1` as `γ → 0⁺`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for generalized (alpha, beta)-Poisson kernels, origin gradients, and spherical-cap extremals on real inner product spaces. (60 declarations; Stoll 1994; Burgeth 1992)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Burgeth 1992](https://doi.org/10.1007/bf02567058), *A Schwarz Lemma for harmonic and hyperbolic-harmonic functions in higher dimensions*


### The Hyperbolic Laplacian, Möbius Invariance, and Maximum Principle

`PaperLib.Analysis.HyperbolicHarmonic.Laplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/Laplacian.lean) · 97 public theorems · 4 definitions · 1,160 lines

On a finite-dimensional real inner product space $E$ of dimension $n = \dim_{\mathbb{R}} E$, the hyperbolic Laplacian of a map $u : E \to F$ into a real normed space $F$ is defined by $\Delta_h u(x) = (1 - \|x\|^2)^2 \Delta u(x) + 2(n - 2)(1 - \|x\|^2)\,Du(x)(x)$. Up to the constant conformal factor $4$, $\Delta_h$ coincides on the open unit ball $B(E) = \mathrm{ball}(0, 1)$ with the Laplace–Beltrami operator of the Poincaré Riemannian metric. When $n = 2$, the drift term $2(n - 2)(1 - \|x\|^2)\,Du(x)(x)$ vanishes identically, so hyperbolic harmonic maps on open subsets of $B(E)$ coincide with Euclidean harmonic maps.

**Main declarations**

- `InnerProductSpace.hyperbolicLaplacian`, `InnerProductSpace.hyperbolicLaplacian_def`, `InnerProductSpace.hyperbolicLaplacian_zero_pt`, `InnerProductSpace.hyperbolicLaplacian_real_eq_gradient`, `InnerProductSpace.hyperbolicLaplacian_eq_sum_orthonormalBasis`, `InnerProductSpace.hyperbolicLaplacian_real_eq_sum_deriv_orthonormalBasis`, `InnerProductSpace.hyperbolicLaplacian_euclideanSpace_eq_sum_deriv`: definition of $\Delta_h$, origin coincidence with $\Delta$, gradient form, and coordinate sums.
- `InnerProductSpace.IsHyperbolicHarmonicAt`, `InnerProductSpace.IsHyperbolicHarmonicOn`, `InnerProductSpace.IsHyperbolicHarmonic`, `InnerProductSpace.isHyperbolicHarmonicOn_iff_forall_isHyperbolicHarmonicAt`, `InnerProductSpace.isHyperbolicHarmonicOn_iff_harmonicOnNhd_of_finrank_eq_two`, `InnerProductSpace.isHyperbolicHarmonic_iff_harmonicOnNhd_of_finrank_eq_two`: germs and open-domain predicates of hyperbolic harmonicity, vector-space closure, dimension-$2$ equivalence with `InnerProductSpace.HarmonicOnNhd`, and higher-dimensional separation witnesses.
- `InnerProductSpace.hyperbolicLaplacian_eq_laplacian_comp_realBallMobius_zero`, `InnerProductSpace.hyperbolicLaplacian_comp_linearIsometryEquiv`, `InnerProductSpace.hyperbolicLaplacian_comp_realBallMobius`, `InnerProductSpace.hyperbolicLaplacian_comp_continuousLinearMap`, `InnerProductSpace.IsHyperbolicHarmonic.comp_linearIsometryEquiv`, `InnerProductSpace.IsHyperbolicHarmonic.comp_realBallMobius`, `InnerProductSpace.IsHyperbolicHarmonic.comp_continuousLinearMap`: origin reduction, orthogonal and Möbius covariance, and continuous linear operator commutation.
- `InnerProductSpace.genPoissonKernel_hyperbolic_eq_pow`, `InnerProductSpace.contDiffOn_genPoissonKernel`, `InnerProductSpace.hyperbolicLaplacian_genPoissonKernel_hyperbolic`, `InnerProductSpace.isHyperbolicHarmonic_genPoissonKernel`: smoothness and $\Delta_h$-harmonicity of the hyperbolic Poisson kernel $P_{n - 1, n - 1}(\cdot, y)$.
- `InnerProductSpace.le_of_hyperbolicLaplacian_nonneg_on_closedBall`, `InnerProductSpace.ge_of_hyperbolicLaplacian_nonpos_on_closedBall`, `InnerProductSpace.eqOn_closedBall_of_hyperbolicLaplacian_eq`, `InnerProductSpace.eqOn_closedBall_of_isHyperbolicHarmonicOn`: weak maximum/minimum principles and Dirichlet uniqueness on concentric subballs $\overline{B(0, R)}$ ($0 < R < 1$).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the hyperbolic Laplace–Beltrami operator, Möbius invariance, and maximum principle on the real unit ball. (97 declarations; Stoll 1994; Beardon 1983)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Ahlfors–Stoll Möbius Automorphisms on the Real Unit Ball

`PaperLib.Analysis.HyperbolicHarmonic.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/Mobius.lean) · 46 public theorems · 3 definitions · 898 lines

Vector-algebraic, conformal, Jacobian, and gyration theory of the Ahlfors–Stoll involutive Möbius transformations `Real.unitBallMobius` on the open and closed unit balls of a real inner product space `E`, together with the exact real Jacobian determinant on `EuclideanSpace ℝ (Fin n)` and the Möbius–orthogonal composition law.

**Main declarations**

- `Real.mobiusBracketSq`, `Real.unitBallMobius`: the squared Möbius bracket `[a, x]² = 1 - 2⟪a, x⟫_ℝ + ‖a‖² ‖x‖²` and Ahlfors–Stoll Möbius transformation `φ_a(x)` on a real inner product space `E`.
- `Real.mobiusBracketSq_eq`, `Real.mobiusBracketSq_symm`, `Real.mobiusBracketSq_pos`: sum-of-squares identity, symmetry, and strict positivity of `[a, x]²` for `a ∈ ball 0 1` and `x ∈ closedBall 0 1`.
- `Real.norm_unitBallMobius_sq`, `Real.one_sub_norm_unitBallMobius_sq`, `Real.norm_sub_unitBallMobius_sq`, `Real.mobiusBracketSq_unitBallMobius_unitBallMobius`, `Real.norm_sub_unitBallMobius_sq_div`: radial, chordal, bracket, and Poincaré chordal identities.
- `Real.mapsTo_ball_unitBallMobius`, `Real.mapsTo_closedBall_unitBallMobius`, `Real.mapsTo_sphere_unitBallMobius`, `Real.unitBallMobius_unitBallMobius`, `Real.linearIsometryEquiv_unitBallMobius`, `Real.contDiffAt_unitBallMobius_closedBall`, `Real.continuousOn_unitBallMobius_closedBall`, `Real.unitBallMobiusSphere`: domain preservation, involution law, orthogonal equivariance, smoothness, and boundary sphere restriction.
- `Real.hasFDerivAt_unitBallMobius_zero`, `Real.fderiv_unitBallMobius_zero`, `Real.norm_fderiv_unitBallMobius`, `Real.inner_fderiv_unitBallMobius`, `Real.abs_det_fderiv_unitBallMobius`: origin differential, conformal stretch and inner-product preservation, and Euclidean Jacobian determinant.
- `Real.exists_linearIsometryEquiv_unitBallMobius_comp`: Möbius–orthogonal composition (gyration) law `φ_a(φ_z(w)) = φ_{φ_a(z)}(U w)` on `closedBall 0 1`.
- `Real.unitBallMobius_planar_witness`: explicit planar evaluation and Jacobian benchmark on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Ahlfors–Stoll involutive Möbius automorphisms, gyrations, and conformal Jacobian determinants on the real unit ball. (46 declarations; Stoll 1994; Iwaniec & Martin 2001)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*


### Involutive Real Unit-Ball Möbius Transformations

`PaperLib.Analysis.HyperbolicHarmonic.MobiusExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/MobiusExt.lean) · 52 public theorems · 4 definitions · 1,122 lines

Stoll's involutive real unit-ball Möbius transformations $\varphi_x : E \to E$ on any real inner product space $E$, together with their conformal Euclidean metric scaling, Poincaré ball isometry, sphere-inversion factorization, Jacobian determinant, and second-order Euclidean Laplacian identity at the origin.

**Main declarations**

- `InnerProductSpace.realBallMobiusDenom`, `InnerProductSpace.realBallMobius`: denominator $[x, y]^2 = 1 - 2\langle x, y\rangle + \|x\|^2 \|y\|^2$ and involutive Möbius map $\varphi_x(y) = [x, y]^{-2}(\|y - x\|^2 x - (1 - \|x\|^2)(y - x))$.
- `InnerProductSpace.realBallMobius_eq_alt`, `InnerProductSpace.norm_realBallMobius_sq`, `InnerProductSpace.one_sub_norm_realBallMobius_sq`, `InnerProductSpace.norm_realBallMobius_sub_sq`: Ahlfors linear-numerator form, norm-squared, hyperbolic defect, and chordal-distance identities.
- `InnerProductSpace.realBallMobius_realBallMobius`, `InnerProductSpace.realBallMobiusSphere`, `InnerProductSpace.exists_linearIsometryEquiv_realBallMobius_comp`, `InnerProductSpace.poincareBallMobiusIso`: involutivity, boundary sphere homeomorphism, orthogonal composition factorization, and Poincaré unit-ball isometry.
- `InnerProductSpace.realBallMobius_eq_neg_reflection_inversion`, `InnerProductSpace.inner_fderiv_realBallMobius`, `InnerProductSpace.abs_det_fderiv_realBallMobius`, `InnerProductSpace.laplacian_comp_realBallMobius_zero`: sphere-inversion factorization, conformal Fréchet derivative, absolute Jacobian determinant, and second-order origin Laplacian identity.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Poincaré ball isometry, sphere-inversion factorization, and conformal metric scaling of involutive unit-ball Möbius maps. (52 declarations; Stoll 1994; Axler, Bourdon & Ramey 1992)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*


### Invariant (Hyperbolic) Poisson Integral, Regularity, and Möbius Gradient Formula

`PaperLib.Analysis.HyperbolicHarmonic.PoissonIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/PoissonIntegral.lean) · 30 public theorems · 3 definitions · 820 lines

Theory of the invariant (hyperbolic) Poisson integral operator `Real.hyperbolicPoissonIntegral` on the Euclidean unit ball `Metric.ball 0 1` in `EuclideanSpace ℝ (Fin n)`: basic linearity, reproduction of constants, `L^∞` contraction, quasi-measure-preserving boundary transport, Möbius and orthogonal equivariance, parametric differentiation (`ContDiffOn ℝ 2`, Euclidean gradient, and `Δ_h`-harmonicity), and the origin and Möbius gradient representation formulas.

**Main declarations**

- `Real.hyperbolicPoissonIntegral`, `Real.hyperbolicPoissonIntegral_def`, `Real.integrable_hyperbolicPoissonKernel_mul`, `Real.hyperbolicPoissonIntegral_zero`, `Real.hyperbolicPoissonIntegral_zero_apply`, `Real.hyperbolicPoissonIntegral_const`, `Real.hyperbolicPoissonIntegral_add`, `Real.hyperbolicPoissonIntegral_sub`, `Real.hyperbolicPoissonIntegral_neg`, `Real.hyperbolicPoissonIntegral_smul`, `Real.hyperbolicPoissonIntegral_congr_ae`, `Real.abs_hyperbolicPoissonIntegral_le`: definition, integrability, algebraic identities, constant reproduction, and `L^∞` contraction bound.
- `Real.quasiMeasurePreserving_unitBallMobiusSphere`, `Real.integrable_comp_unitBallMobiusSphere`, `Real.hyperbolicPoissonIntegral_comp_unitBallMobius`, `Real.hyperbolicPoissonIntegral_comp_linearIsometryEquiv`: boundary integrability preservation and Möbius and orthogonal equivariance of the hyperbolic Poisson integral.
- `Real.contDiffOn_hyperbolicPoissonIntegral`, `Real.hasGradientAt_hyperbolicPoissonIntegral`, `Real.gradient_hyperbolicPoissonIntegral`, `Real.inner_gradient_hyperbolicPoissonIntegral`, `Real.isHyperbolicHarmonic_hyperbolicPoissonIntegral`: `C²` regularity, differentiation under the integral sign, and hyperbolic harmonicity on `Metric.ball 0 1`.
- `Real.gradient_hyperbolicPoissonIntegral_zero`, `Real.inner_gradient_hyperbolicPoissonIntegral_zero`, `Real.hasGradientAt_comp_unitBallMobius_zero`, `Real.gradient_comp_unitBallMobius_zero`, `Real.gradient_hyperbolicPoissonIntegral_eq_mobius`, `Real.inner_gradient_hyperbolicPoissonIntegral_eq_mobius`, `Real.norm_gradient_hyperbolicPoissonIntegral_zero_le_of_abs_le`, `Real.norm_gradient_hyperbolicPoissonIntegral_le_of_abs_le`: origin gradient, Möbius pullback gradient formula, general interior Möbius gradient representation, and Schwarz–Pick gradient bounds.
- `Real.integral_coord_sq_uniformSphereMeasure`, `Real.hyperbolicPoissonIntegral_coord_zero_fin_three_witness`: spherical coordinate second-moment identity and three-dimensional non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for regularity, L^infty contraction, and Möbius gradient formulas for the invariant hyperbolic Poisson integral on the ball. (30 declarations; Stoll 1994; Burgeth 1992)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Burgeth 1992](https://doi.org/10.1007/bf02567058), *A Schwarz Lemma for harmonic and hyperbolic-harmonic functions in higher dimensions*


### Hyperbolic Laplacian, Invariant Poisson Kernel, and Boundary Möbius Measure

`PaperLib.Analysis.HyperbolicHarmonic.PoissonKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/PoissonKernel.lean) · 48 public theorems · 4 definitions · 1,394 lines

Theory of the Möbius-invariant hyperbolic Laplace–Beltrami operator `Real.hyperbolicLaplacian` (`Δ_h`), hyperbolic harmonic functions `Real.IsHyperbolicHarmonic`, the invariant (hyperbolic) Poisson kernel `Real.hyperbolicPoissonKernel` on the Euclidean unit ball `Metric.ball 0 1` in `EuclideanSpace ℝ (Fin n)`, and the boundary surface-measure pushforward law under the Ahlfors–Stoll Möbius automorphisms `Real.unitBallMobiusSphere`.

**Main declarations**

- `Real.hyperbolicLaplacian`, `Real.hyperbolicLaplacian_def`, `Real.hyperbolicLaplacian_zero_apply`, `Real.hyperbolicLaplacian_fin_two`, `Real.hyperbolicLaplacian_const`, `Real.hyperbolicLaplacian_add`, `Real.hyperbolicLaplacian_sub`, `Real.hyperbolicLaplacian_neg`, `Real.hyperbolicLaplacian_smul`, `Real.hyperbolicLaplacian_congr_of_eventuallyEq`, `Real.hyperbolicLaplacian_norm_sq`: the hyperbolic Laplacian `Δ_h`, its linearity, locality, planar specialization, and action on `‖x‖²`.
- `Real.IsHyperbolicHarmonic`, `Real.isHyperbolicHarmonic_def`, `Real.isHyperbolicHarmonic_iff`, `Real.isHyperbolicHarmonic_const`, `Real.IsHyperbolicHarmonic.contDiffOn`, `Real.IsHyperbolicHarmonic.hyperbolicLaplacian_eq_zero`, `Real.IsHyperbolicHarmonic.add`, `Real.IsHyperbolicHarmonic.sub`, `Real.IsHyperbolicHarmonic.neg`, `Real.IsHyperbolicHarmonic.smul`, `Real.isHyperbolicHarmonic_fin_two_iff_harmonicOnNhd`: hyperbolic harmonic functions on `Metric.ball 0 1`, their real vector-space structure, and equivalence with Euclidean harmonicity in dimension `2`.
- `Real.hyperbolicLaplacian_comp_linearIsometryEquiv`, `Real.laplacian_comp_unitBallMobius_zero`, `Real.hyperbolicLaplacian_comp_unitBallMobius`, `Real.IsHyperbolicHarmonic.comp_linearIsometryEquiv`, `Real.IsHyperbolicHarmonic.comp_unitBallMobius`: orthogonal and Möbius invariance of `Δ_h` and hyperbolic harmonicity, together with the origin-pullback characterization `Δ (u ∘ φ_a) 0 = Δ_h u a`.
- `Real.hyperbolicPoissonKernel`, `Real.hyperbolicPoissonKernel_def`, `Real.hyperbolicPoissonKernel_zero_left`, `Real.hyperbolicPoissonKernel_pos`, `Real.hyperbolicPoissonKernel_nonneg`, `Real.hyperbolicPoissonKernel_linearIsometryEquiv`, `Real.hyperbolicPoissonKernel_unitBallMobius`, `Real.hyperbolicPoissonKernel_unitBallMobius_self`, `Real.contDiffAt_hyperbolicPoissonKernel_left`, `Real.continuous_hyperbolicPoissonKernel_sphere`: the invariant Poisson kernel `P_h(x, ζ) = ((1 - ‖x‖²) / ‖x - ζ‖²) ^ (n - 1)`, its orthogonal and Möbius transformation laws, positivity, and regularity.
- `Real.hasGradientAt_hyperbolicPoissonKernel_zero`, `Real.gradient_hyperbolicPoissonKernel_zero`, `Real.gradient_hyperbolicPoissonKernel_zero_of_one_le`, `Real.laplacian_hyperbolicPoissonKernel_zero`, `Real.hyperbolicLaplacian_hyperbolicPoissonKernel`, `Real.isHyperbolicHarmonic_hyperbolicPoissonKernel`: origin gradient and Laplacian of `P_h(·, ζ)` and full `Δ_h`-harmonicity on `Metric.ball 0 1`.
- `Real.map_withDensity_hyperbolicPoissonKernel_toSphere_volume`, `Real.map_withDensity_hyperbolicPoissonKernel_unitBallMobius`, `Real.integral_hyperbolicPoissonKernel`, `Real.integrable_comp_unitBallMobiusSphere_mul_hyperbolicPoissonKernel_iff`, `Real.integral_comp_unitBallMobiusSphere_mul_hyperbolicPoissonKernel`, `Real.integral_comp_unitBallMobiusSphere`: boundary surface-measure pushforward under `unitBallMobiusSphere`, unit mass of `P_h(a, ·)` against `uniformSphereMeasure`, and spherical change-of-variables formulas.
- `Real.isHyperbolicHarmonic_hyperbolicPoissonKernel_witness`, `Real.not_isHyperbolicHarmonic_norm_sq_fin_three`: three-dimensional non-vacuity and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the Möbius-invariant hyperbolic Laplacian, hyperbolic harmonic functions, invariant Poisson kernel, and boundary Möbius measure. (48 declarations; Stoll 1994; Beardon 1983)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Mean-Value Properties, Boundary Uniqueness, and Bounded Poisson Representation

`PaperLib.Analysis.HyperbolicHarmonic.PoissonRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperbolicHarmonic/PoissonRepresentation.lean) · 8 public theorems · 4 definitions · 1,366 lines

This module completes on top of `PaperLib.Analysis.HyperbolicHarmonic.EuclideanPoisson`:

- **Spherical and Möbius-invariant mean-value properties**: for hyperbolic harmonic functions on `Metric.ball (0 : E) 1`, origin spherical averaging `u 0 = ∫ w, u (r • w) ∂uniformSphereMeasure E` via Haar averaging on `O(dim E)` and the maximum principle for `Δ_h`, followed by Möbius-invariant spherical averaging `u z = ∫ w, u (realBallMobius z (r • w)) ∂uniformSphereMeasure E`.
- **Bounded representation theorems**: `σ^0`-almost everywhere boundary uniqueness for both `genPoissonIntegral 1 (dim E / 2)` and `hyperbolicPoissonIntegral`, bounded `L^∞` Poisson representation for Euclidean harmonic functions via radial dilations and Hilbert weak sequential compactness in `L^2(S^{n - 1}, σ^0)`, and bounded `L^∞` hyperbolic Poisson representation for hyperbolic harmonic functions via `O(dim E)` approximate-identity Haar convolution, the radial integrating-factor derivative bound, Arzelà–Ascoli boundary extension, and Hilbert weak sequential compactness in `L^2(S^{n - 1}, σ^0)`.

**Main declarations**

- `InnerProductSpace.meanValue_origin_of_isHyperbolicHarmonic`, `InnerProductSpace.invariantMeanValue_of_isHyperbolicHarmonic`: origin and Möbius-invariant spherical mean-value properties for `Δ_h`-harmonic functions.
- `InnerProductSpace.ae_eq_of_genPoissonIntegral_one_half_dim_eq`, `InnerProductSpace.exists_genPoissonIntegral_one_half_dim_eq_of_harmonicOnNhd`, `InnerProductSpace.exists_mem_Icc_genPoissonIntegral_one_half_dim_eq_of_harmonicOnNhd`, `InnerProductSpace.ae_eq_of_hyperbolicPoissonIntegral_eq`, `InnerProductSpace.exists_hyperbolicPoissonIntegral_eq_of_isHyperbolicHarmonic`, `InnerProductSpace.exists_mem_Icc_hyperbolicPoissonIntegral_eq_of_isHyperbolicHarmonic`: `σ^0`-a.e. boundary uniqueness and bounded integral representation theorems for Euclidean and hyperbolic harmonic functions on `Metric.ball (0 : E) 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spherical and Möbius-invariant mean-value properties, boundary uniqueness, and bounded Poisson representation of hyperbolic harmonic functions. (8 declarations; Stoll 1994; Burgeth 1992)

**Sources**: [Stoll 2016](https://doi.org/10.1017/cbo9781316341063), *Harmonic and Subharmonic Function Theory on the Hyperbolic Ball*; [Axler, Bourdon & Ramey 1992](https://doi.org/10.1007/978-1-4757-8137-3), *Harmonic Function Theory*; [Stoll 1994](https://doi.org/10.1017/cbo9780511526183), *Invariant Potential Theory in the Unit Ball of Cn*; [Burgeth 1992](https://doi.org/10.1007/bf02567058), *A Schwarz Lemma for harmonic and hyperbolic-harmonic functions in higher dimensions*


