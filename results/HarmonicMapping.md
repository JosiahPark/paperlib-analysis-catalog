# Harmonic Mapping

Area `PaperLib.Analysis.HarmonicMapping` of DeepMind's PaperLib: 21 modules, 627 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlessandriniNesi` | 16 | The Alessandrini–Nesi Closed-Disk Harmonic Diffeomorphism Theorem |
| `Basic` | 48 | Planar Harmonic Mappings: Stretch Moduli, Decomposition, Schlicht Disks, and Bloch Seminorm |
| `Bloch` | 29 | Schlicht-Disk Bridges, Classical Bloch's Theorem, and Landau's Theorem |
| `BoundaryDisc` | 16 | Boundary-Distance Ball Inclusion and Harmonic Chordal Lower Bounds |
| `ChoquetCosine` | 2 | Maximum Modulus Principle and Choquet's Cosine Test on the Unit Disk |
| `Colonna` | 23 | Colonna's Harmonic Schwarz--Pick Inequality, Cauchy Estimates, and Scaled Disk Automorphisms |
| `Convolution` | 104 | Canonical Parts, Harmonic Univalent Classes, Convolution, and Elliptic Domains |
| `DiskAreaParseval` | 8 | Disk-Area and Circle-Mean Parseval Identities for Analytic and Harmonic Mappings |
| `Elliptic` | 46 | `(K, K')`-Elliptic, Elliptic Harmonic, and `K`-Quasiregular Harmonic Mappings |
| `Lewy` | 49 | Lewy's Theorem, Planar Harmonic Diffeomorphisms, and Real-Linear Postcomposition |
| `Normal` | 19 | Clunie--Sheil-Small Convexity, Colonna Bloch Identity, and Harmonic Montel Compactness |
| `NormalFamily` | 23 | Harmonic Spherical Derivative, Harmonic Normal Families, and Harmonic Hurwitz Theorem |
| `PartykaSakan` | 19 | Partyka--Sakan Boundary Bi-Lipschitz Theorem and Fourier--Poisson Coefficient Infrastructure |
| `PoissonCircle` | 33 | Complex Planar Poisson Extension, Real Blaschke Factors, and Circle Diffeomorphisms |
| `Quasiconformal` | 51 | Quasiconformal Planar Harmonic Mappings and Holomorphic Dilatation Bounds |
| `RadoCovering` | 6 | Radó's Covering Theorem for Univalent Planar Harmonic Mappings |
| `RadoKneserChoquet` | 4 | The Radó--Kneser--Choquet Theorem on the Unit Disk |
| `Schwarzian` | 70 | Pre-Schwarzian and Schwarzian Derivatives of Planar Harmonic Mappings |
| `ShearTheorem` | 9 | Clunie–Sheil-Small Shear Theorem and Directional Convexity in `ℂ` |
| `StableCoeffBounds` | 7 | Coefficient Bounds for Stable Univalent Planar Harmonic Mappings |
| `StableMapping` | 45 | Normalized, Stable Univalent, and Stable Convex Planar Harmonic Mappings |

### The Alessandrini–Nesi Closed-Disk Harmonic Diffeomorphism Theorem

`PaperLib.Analysis.HarmonicMapping.AlessandriniNesi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/AlessandriniNesi.lean) · 16 public theorems · 5 definitions · 808 lines

Formalizes the $C^1$ closed-disk harmonic diffeomorphism theorem of G. Alessandrini and V. Nesi, *Invertible harmonic mappings, beyond Kneser*, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 8 (2009), 451–468 (see also P. Duren, *Harmonic Mappings in the Plane*, Cambridge Univ. Press, 2004).

**Main declarations**

- `Complex.closedBallJacobianDet`, `Complex.IsClosedBallC1DiffeomorphOn`, `Complex.IsSensePreservingClosedBallC1DiffeomorphOn`.
- `Complex.alessandrini_nesi_closedBall_diffeomorph`, `Complex.isSensePreservingClosedBallC1DiffeomorphOn_iff_det_pos_sphere`, `Complex.isClosedBallC1DiffeomorphOn_iff_det_ne_zero_sphere`.
- `Complex.isSensePreservingClosedBallC1DiffeomorphOn_id`, `Complex.isClosedBallC1DiffeomorphOn_conj_and_not_sensePreserving`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Alessandrini-Nesi closed-disk C1 harmonic diffeomorphism theorem. (16 declarations; Alessandrini & Nesi 2009; Lewy 1936)

**Sources**: [Alessandrini & Nesi 2009](https://doi.org/10.2422/2036-2145.2009.3.03), *Invertible harmonic mappings, beyond Kneser*; [Lewy 1936](https://doi.org/10.1090/s0002-9904-1936-06397-4), *On the non-vanishing of the Jacobian in certain one-to-one mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Planar Harmonic Mappings: Stretch Moduli, Decomposition, Schlicht Disks, and Bloch Seminorm

`PaperLib.Analysis.HarmonicMapping.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Basic.lean) · 48 public theorems · 9 definitions · 752 lines

Flags: 1 formalization caveat

This module develops the core local and geometric API for planar harmonic mappings `f : ℂ → ℂ` on top of `Mathlib`'s harmonic-function theory (`InnerProductSpace.HarmonicAt`, `InnerProductSpace.HarmonicOnNhd`) and scalar Wirtinger calculus (`Complex.planarWirtingerDeriv`, `Complex.planarWirtingerDerivBar`, `Complex.complexJacobian`).

**Main declarations**

- `Complex.maxDirectionalStretch`, `Complex.minDirectionalStretch`: maximal and minimal directional stretch moduli $\Lambda_f(z) = |\partial_z f(z)| + |\partial_{\bar z} f(z)|$ and $\lambda_f(z) = \big||\partial_z f(z)| - |\partial_{\bar z} f(z)|\big|$, together with their angular and unit-sphere extremal characterizations, pointwise lower stretch bound, and evaluations on canonical decompositions $h + \overline{g}$.
- `Complex.harmonicOnNhd_add_conj_of_analyticOnNhd`, `Complex.exists_analyticOnNhd_add_conj_of_harmonicOnNhd_ball`, `Complex.eqOn_of_add_conj_eqOn_ball`: canonical decomposition $f = h + \overline{g}$ of a complex-valued harmonic mapping on an open ball with normalization $g(c) = 0$ and uniqueness on balls.
- `Complex.IsSensePreservingOn`, `Complex.complexJacobian_pos_iff_norm_lt`, `Complex.isSensePreservingOn_iff_complexJacobian_pos`, `Complex.isSensePreservingOn_add_conj_iff`, `Complex.exists_mem_nhds_injOn_of_harmonicAt_complexJacobian_ne_zero`: sense-preserving harmonic mappings and local univalence at points of nonvanishing complex Jacobian.
- `Complex.IsSchlichtDisk`, `Complex.HasSchlichtDisk`: schlicht disks in the image of the unit ball `Metric.ball (0 : ℂ) 1` together with congruence, inclusion, and positive/negative witnesses.
- `Complex.blochSeminorm`, `Complex.IsBlochBoundedBy`: the analytic Bloch seminorm $\sup_{z \in B(0,1)} (1 - |z|^2)|h'(z)|$ and bounded-Bloch predicate with derivative estimates on the unit disk and on `Metric.closedBall (0 : ℂ) (1 / 2)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar harmonic mappings, stretch moduli, schlicht disks, and Bloch seminorms. (48 declarations; Clunie & Sheil-Small 1984; Lewy 1936)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Lewy 1936](https://doi.org/10.1090/s0002-9904-1936-06397-4), *On the non-vanishing of the Jacobian in certain one-to-one mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Schlicht-Disk Bridges, Classical Bloch's Theorem, and Landau's Theorem

`PaperLib.Analysis.HarmonicMapping.Bloch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Bloch.lean) · 29 public theorems · 4 definitions · 742 lines

Geometric transfer lemmas for schlicht disks and complete proofs of classical Bloch's theorem (1925) with universal radius `3 / 128` and classical Landau's theorem (1926) with sharp univalence radius `1 / (M + √(M² - 1))`, sharp schlicht radius `M * r₀(M)²`, and extremal maps.

**Main declarations**

- Schlicht-disk bridges: `Complex.isSchlichtDisk_of_continuousOn_of_injOn_subdisc`, `Complex.IsSchlichtDisk.mono_radius`, `Complex.HasSchlichtDisk.mono_radius`, `Complex.IsSchlichtDisk.of_comp_scaledDiskAut`, `Complex.HasSchlichtDisk.of_comp_scaledDiskAut`, `Complex.isSchlichtDisk_of_affine_mul`.
- Classical Bloch's theorem: `Complex.classicalBlochConstant`, `Complex.hasSchlichtDisk_classicalBlochConstant_of_differentiableOn_ball`, `Complex.hasSchlichtDisk_classicalBlochConstant_of_differentiableOn_closedBall`, `Complex.exists_pos_forall_hasSchlichtDisk_of_differentiableOn_ball`, `Complex.exists_pos_forall_hasSchlichtDisk_of_differentiableOn_closedBall`.
- Classical Landau's theorem and extremal sharpness: `Complex.classicalLandauRadius`, `Complex.classicalLandauSchlichtRadius`, `Complex.classicalLandauExtremal`, `Complex.injOn_ball_classicalLandauRadius`, `Complex.ball_classicalLandauSchlichtRadius_subset_image`, `Complex.isSchlichtDisk_classicalLandauSchlichtRadius`, and the `classicalLandauExtremal` lemmas.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for schlicht-disk transfer lemmas and classical Bloch and Landau covering bounds. (29 declarations; Chen, Gauthier & Hengartner 2000; Huang 2007)

**Sources**: [Chen, Gauthier & Hengartner 2000](https://doi.org/10.1090/s0002-9939-00-05590-8), *Bloch constants for planar harmonic mappings*; [Huang 2007](https://doi.org/10.1016/j.jmaa.2007.02.087), *Estimates on Bloch constants for planar harmonic mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Boundary-Distance Ball Inclusion and Harmonic Chordal Lower Bounds

`PaperLib.Analysis.HarmonicMapping.BoundaryDisc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/BoundaryDisc.lean) · 16 public theorems · 0 definitions · 601 lines

This module provides two reusable geometric and analytic tools for planar harmonic mappings $F = H + \overline{G}$ and continuous open/injective maps on finite-dimensional real normed spaces:

1. **Boundary-distance ball inclusion** (generalizing the Jordan-curve boundary inclusion step via connectedness and Brouwer's Invariance of Domain from `TauCeti.AlgebraicTopology.Singular.InvarianceOfDomain`): if a continuous map on a closed ball in a proper real normed space has open image on the open ball and sends the bounding sphere outside `Metric.ball (f x) R`, then `Metric.ball (f x) R ⊆ f '' Metric.ball x s`. When the domain is a finite-dimensional real normed space (in particular `ℂ`), injectivity on the open ball automatically supplies openness of the image and yields an open connected preimage domain `Ω = U ∩ f ⁻¹' Metric.ball w₀ R` mapping univalently onto `Metric.ball w₀ R`.
2. **Radial fundamental theorem of calculus and harmonic chordal lower bounds**: for analytic functions `H, G : ℂ → ℂ` on an open or closed disc around `0` with second-derivative sum bounded by `L` and lower distortion at the origin bounded below by `lam ≤ |‖H'(0)‖ - ‖G'(0)‖|`, the harmonic mapping $F = H + \overline{G}$ satisfies the chordal lower bound `(lam - L * s) * ‖z₁ - z₂‖ ≤ ‖F z₁ - F z₂‖` on discs of radius `s ≤ R`, with explicit univalence and half-stretch corollaries guarded against division by zero.

**Main declarations**

- `Complex.ball_subset_image_ball_of_isOpen_image`, `Complex.ball_subset_image_ball_of_continuousOn_of_injOn`, `Complex.exists_open_connected_preimage_ball_of_continuousOn_of_injOn`: boundary-distance ball inclusion and connected univalent preimage of a covered open ball.
- `Complex.abs_norm_sub_norm_mul_le_norm_add_conj_mul`, `Complex.deriv_sub_deriv_zero_eq_radial_integral`, `Complex.norm_deriv_sub_deriv_zero_le_mul_integral`: pointwise lower distortion bound and radial fundamental theorem of calculus for analytic derivatives.
- `Complex.sub_mul_norm_sub_le_norm_add_conj_sub_ball`, `Complex.sub_mul_norm_sub_le_norm_add_conj_sub_closedBall`: chordal lower bounds for harmonic mappings $F = H + \overline{G}$ on open and closed discs.
- `Complex.injOn_add_conj_ball_of_mul_lt`, `Complex.injOn_add_conj_ball_of_lt_div`, `Complex.injOn_add_conj_closedBall_of_mul_lt`, `Complex.injOn_add_conj_closedBall_of_lt_div`, `Complex.half_mul_norm_sub_le_norm_add_conj_sub_ball`, `Complex.half_mul_norm_sub_le_norm_add_conj_sub_ball_of_le_div`, `Complex.half_mul_norm_sub_le_norm_add_conj_sub_closedBall`, `Complex.half_mul_norm_sub_le_norm_add_conj_sub_closedBall_of_le_div`: univalence and half-stretch corollaries on open and closed discs.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for boundary-distance ball inclusion and harmonic chordal lower bounds. (16 declarations; Kalaj & Mateljevic 2006; Knežević & Mateljević 2007)

**Sources**: [Kalaj & Mateljevic 2006](https://doi.org/10.1007/bf02916757), *Inner estimate and quasiconformal harmonic maps between smooth domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Maximum Modulus Principle and Choquet's Cosine Test on the Unit Disk

`PaperLib.Analysis.HarmonicMapping.ChoquetCosine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/ChoquetCosine.lean) · 2 public theorems · 0 definitions · 1,426 lines

This module proves the strict maximum modulus principle and Choquet's nonvanishing Jacobian theorem for complex planar Poisson extensions of orientation-preserving $C^\infty$ circle diffeomorphisms on the open unit disk $\mathbb{D} = \{z \in \mathbb{C} : |z| < 1\}$ under standard Lean axioms:

1. **Maximum modulus principle (`Complex.norm_complexPoissonIntegral_lt_one_of_circleDiffeo`)**: If $\Gamma : \mathrm{Circle} \to \mathrm{Circle}$ is an orientation-preserving $C^\infty$ circle diffeomorphism and $\gamma : \mathbb{C} \to \mathbb{C}$ agrees with $\Gamma$ on the unit circle, then $\|U(z)\| < 1$ for every $z \in \mathbb{D}$, where $U = \mathcal{P}[\gamma]$.
2. **Choquet's cosine test (`Complex.complexJacobian_complexPoissonIntegral_ne_zero`)**: The complex Jacobian $J_U(z) = |U_z(z)|^2 - |U_{\bar z}(z)|^2$ does not vanish at any $z \in \mathbb{D}$. At $z_0 = 0$, a vanishing Jacobian produces a nonzero linear combination $v(w) = \mathrm{Re}(\bar c (U(w) - U(0)))$ with $v(0) = 0$ and $\nabla v(0) = 0$, whose boundary trace $\varphi(t) = r(\cos(\theta(t) - \psi) - \mu)$ ($\mu \in (-1, 1)$) is orthogonal to $1, \cos t, \sin t$ on $[0, 2\pi]$, contradicting the existence of a degree-$1$ trigonometric polynomial matching the two sign changes of $\varphi$. General $z_0 \in \mathbb{D}$ reduce to $0$ via disk Möbius automorphisms.

**Main declarations**

- `Complex.norm_complexPoissonIntegral_lt_one_of_circleDiffeo`: strict unit-disk mapping property $\|U(z)\| < 1$ on $\mathbb{D}$.
- `Complex.complexJacobian_complexPoissonIntegral_ne_zero`: nonvanishing complex Jacobian $J_U(z) \ne 0$ for all $z \in \mathbb{D}$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for maximum modulus principle and Choquet cosine nonvanishing Jacobian test on the disk. (2 declarations; Clunie & Sheil-Small 1984; Lewy 1936)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Lewy 1936](https://doi.org/10.1090/s0002-9904-1936-06397-4), *On the non-vanishing of the Jacobian in certain one-to-one mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*


### Colonna's Harmonic Schwarz--Pick Inequality, Cauchy Estimates, and Scaled Disk Automorphisms

`PaperLib.Analysis.HarmonicMapping.Colonna` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Colonna.lean) · 23 public theorems · 1 definitions · 695 lines

This module proves Colonna's sharp harmonic Schwarz--Pick inequality on the open unit disc via the holomorphic strip Schwarz--Pick inequality (obtained from `TauCeti`'s infinitesimal Schwarz--Pick lemma composed with the strip-to-disc Cayley--exponential conformal map), derives concentric subdisc Cauchy second-derivative estimates for holomorphic components of bounded planar harmonic mappings, and develops the scaled disc automorphism `φ_{r, z₀}(ζ) = r (z₀ + r ζ) / (r + \bar z₀ ζ)` mapping the unit disc conformally onto `Metric.ball (0 : ℂ) r`.

**Main declarations**

- `Complex.one_sub_norm_sq_mul_norm_deriv_le_four_mul_div_pi_of_abs_re_le`, `Complex.norm_deriv_le_four_mul_div_pi_of_abs_re_le`: sharp Schwarz--Pick derivative bounds for holomorphic maps from the open unit disc into a vertical strip `|Re Φ| ≤ C`.
- `Complex.one_sub_norm_sq_mul_norm_deriv_add_le_four_mul_div_pi`, `Complex.norm_deriv_add_norm_deriv_le_four_mul_div_pi`, `Complex.one_sub_norm_sq_mul_norm_wirtinger_add_le_four_mul_div_pi`, `Complex.norm_planarWirtingerDeriv_add_norm_bar_le_four_mul_div_pi`: Colonna's sharp harmonic Schwarz--Pick inequality on `Metric.ball (0 : ℂ) 1`, both in canonical `h + conj g` form and in intrinsic `InnerProductSpace.HarmonicOnNhd` / Wirtinger form.
- `Complex.norm_deriv_deriv_le_of_norm_deriv_le_closedBall`, `Complex.norm_deriv_deriv_le_four_mul_of_norm_deriv_le_half`, `Complex.norm_deriv_add_norm_deriv_le_sixteen_mul_div_three_pi`, `Complex.norm_deriv_deriv_add_le_one_hundred_twenty_eight_mul_div_three_pi`: concentric subdisc Cauchy second-derivative estimates and their quantitative `1 / 2` and `1 / 4` specializations.
- `Complex.scaledDiskAut`, `Complex.scaledDiskAut_def`, `Complex.scaledDiskAut_apply`, `Complex.scaledDiskAut_zero`, `Complex.add_conj_mul_ne_zero_of_mem_closedBall`, `Complex.scaledDiskAut_mem_ball`, `Complex.mapsTo_scaledDiskAut_ball`, `Complex.bijOn_scaledDiskAut_ball`, `Complex.hasDerivAt_scaledDiskAut`, `Complex.analyticOnNhd_scaledDiskAut_ball`, `Complex.deriv_scaledDiskAut`, `Complex.norm_deriv_scaledDiskAut`, `Complex.norm_deriv_scaledDiskAut_zero`, `Complex.one_sub_norm_sq_mul_norm_deriv_scaledDiskAut`: scaled disc automorphisms of `Metric.ball (0 : ℂ) r` with bijectivity, analyticity, and Poincaré distortion identities.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Colonna harmonic Schwarz-Pick inequality, Cauchy estimates, and disk automorphisms. (23 declarations; Chen, Gauthier & Hengartner 2000; Kalaj 2016)

**Sources**: [Chen, Gauthier & Hengartner 2000](https://doi.org/10.1090/s0002-9939-00-05590-8), *Bloch constants for planar harmonic mappings*; [Kalaj 2016](https://doi.org/10.5186/aasfm.2016.4126), *Heinz-Schwarz inequalities for harmonic mappings in the unit ball*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Canonical Parts, Harmonic Univalent Classes, Convolution, and Elliptic Domains

`PaperLib.Analysis.HarmonicMapping.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Convolution.lean) · 104 public theorems · 12 definitions · 967 lines

Canonical choice-free analytic and co-analytic parts of planar harmonic mappings on `Metric.ball (0 : ℂ) 1`, the second complex dilatation, the Clunie--Sheil-Small normalized classes ($\mathcal{S}_H$, $\mathcal{S}_H^0$, $\mathcal{K}_H$, $\mathcal{K}_H^0$), harmonic convolution via Hadamard products, and Euclidean-isometry-invariant open elliptic domains in `ℂ`.

**Main declarations**

- `Complex.harmonicAnalyticPart`, `Complex.harmonicCoanalyticPart`: radial Wirtinger integrals recovering the unique analytic and co-analytic components `(h, g)` (`g 0 = 0`) of `f = h + conj g` on `Metric.ball (0 : ℂ) 1`.
- `Complex.secondComplexDilatation`: `ω_f(z) = conj (∂_{\bar z} f(z)) / ∂_z f(z)` (`= g'(z) / h'(z)` on decomposed maps), satisfying `‖ω_f(z)‖ < 1` for sense-preserving maps.
- `Complex.IsHarmonicSchlicht`, `Complex.IsHarmonicSchlichtZero`, `Complex.IsConvexHarmonic`, `Complex.IsConvexHarmonicZero`: normalized univalent and convex harmonic mapping classes on `Metric.ball (0 : ℂ) 1`, with hierarchy, decomposed characterizations, open/connected image theorems, congruence, and benchmark witnesses.
- `Complex.harmonicConv`: harmonic convolution `(h * H) + conj (g * G)` built from `Complex.hadamardProd`, preserving harmonicity on `Metric.ball (0 : ℂ) 1`, commuting and associating on the unit disc, squaring Taylor coefficients under self-convolution, and preserving origin normalization (`(f \widetilde{*} F)(0) = 0`, `J_{f \widetilde{*} F}(0) = 1`) on `IsHarmonicSchlichtZero`.
- `Complex.openAxisEllipseAt`, `Complex.IsOpenEllipse`: centered axis-aligned open ellipses and Euclidean-invariant open elliptic domains in `ℂ`, with translated-disc linear image identities, openness, nonemptiness, boundedness, strict convexity, convexity, and benchmark witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for canonical decompositions, harmonic univalent convolution classes, and elliptic domains. (104 declarations; Clunie & Sheil-Small 1984; Silverman 1998; Greiner 2004)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Silverman 1998](https://doi.org/10.1006/jmaa.1997.5882), *Harmonic Univalent Functions with Negative Coefficients*; [Greiner 2004](https://doi.org/10.1007/bf03321057), *Geometric Properties of Harmonic Shears*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Disk-Area and Circle-Mean Parseval Identities for Analytic and Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.DiskAreaParseval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/DiskAreaParseval.lean) · 8 public theorems · 0 definitions · 453 lines

This module proves circle-mean and disk-area Parseval identities for complex-analytic functions on the open unit ball `Metric.ball (0 : ℂ) 1`, together with their area-Jacobian consequences for harmonic mappings `f = h + conj g` and radial derivatives `z * h' - conj (z * g')`.

**Main declarations**

- `Complex.hasSum_circleMean_sq_of_analyticOnNhd_ball`: circle-mean Parseval identity on `0 < ρ < 1` relating `(2 * π)⁻¹ ∫_0^{2π} ‖F (circleMap 0 ρ θ)‖^2` to `∑' k, ‖a_k‖^2 * ρ^(2k)`.
- `Complex.integrableOn_norm_sq_ball_of_analyticOnNhd`, `Complex.hasSum_diskArea_norm_sq_of_analyticOnNhd_ball`, `Complex.setIntegral_ball_norm_sq_eq_tsum`: integrability and disk-area Parseval identity `π⁻¹ ∫_{B(0,r)} ‖F z‖^2 = ∑' k, ‖a_k‖^2 / (k + 1) * r^(2*(k+1))` for `0 ≤ r < 1`.
- `Complex.hasSum_diskArea_complexJacobian_add_conj`, `Complex.setIntegral_ball_complexJacobian_add_conj`: disk-area integral of `complexJacobian` for canonical harmonic decompositions `h + conj g`.
- `Complex.hasSum_diskArea_complexJacobian_radialDeriv`, `Complex.setIntegral_ball_complexJacobian_radialDeriv`: disk-area integral of `complexJacobian` for `z * deriv h z - conj (z * deriv g z)`, yielding the `(n + 1)^3` weight.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for disk-area and circle-mean Parseval identities for analytic and harmonic mappings. (8 declarations; Duren 2004; Clunie & Sheil-Small 1984)

**Sources**: [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### `(K, K')`-Elliptic, Elliptic Harmonic, and `K`-Quasiregular Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.Elliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Elliptic.lean) · 46 public theorems · 4 definitions · 791 lines

This module develops the theory of planar `(K, K')`-elliptic mappings (Finn--Serrin 1958), `(K, K')`-elliptic harmonic mappings, `K`-quasiregular harmonic mappings, and `K`-quasiconformal harmonic mappings on planar domains `Ω ⊆ ℂ`:

1. **Operator norm and stretch factorization**: proves `‖fderiv ℝ f z‖ = maxDirectionalStretch f z` and the pointwise identity `maxDirectionalStretch f z * minDirectionalStretch f z = complexJacobian f z` when `‖∂_{\bar z} f z‖ ≤ ‖∂_z f z‖`.
2. **Elliptic and quasiregular harmonic predicates**: defines `Complex.IsEllipticOn`, `Complex.IsEllipticHarmonicOn`, `Complex.IsQuasiregularHarmonicOn`, and `Complex.IsQuasiconformalHarmonicOn`, bridges almost-everywhere differential inequalities on open domains to pointwise inequalities for $C^1$ and harmonic maps, and proves the full equivalences between `K`-quasiregular harmonic, `(K, 0)`-elliptic harmonic, and analytic `K`-quasiregular (`Complex.IsKQuasiregularOn`) / `K`-quasiconformal (`Complex.IsQuasiconformalHomeomorphOn`) mappings.
3. **Chen--Ponnusamy (2020) characterization (Lemma H)**: proves the sharp algebraic bound `‖∂_{\bar z} f z‖ ≤ ((K - 1) / (K + 1)) * ‖∂_z f z‖ + √K' / (K + 1)` and maximal-stretch transfer `maxDirectionalStretch f z ≤ K * lam + √K'` under `minDirectionalStretch f z ≤ lam`, together with the full converse equivalence for sense-preserving $C^1$ mappings.
4. **Non-holomorphic positive and negative witnesses**: verifies all predicates on `Complex.affineBeltramiMap` (`‖c‖ < 1`) and refutes them on `conj` and the zero map.

**Main declarations**

- `Complex.norm_fderiv_eq_maxDirectionalStretch`, `Complex.maxDirectionalStretch_mul_minDirectionalStretch_eq_complexJacobian`: operator-norm and stretch-determinant identities.
- `Complex.IsEllipticOn`, `Complex.IsEllipticHarmonicOn`, `Complex.IsQuasiregularHarmonicOn`, `Complex.IsQuasiconformalHarmonicOn`: definitions, projections, monotonicity, open-domain `a.e.`-to-pointwise bridges, and full equivalences with `IsKQuasiregularOn` and `IsQuasiconformalHomeomorphOn`.
- `Complex.norm_planarWirtingerDerivBar_le_of_norm_fderiv_sq_le`, `Complex.maxDirectionalStretch_le_mul_minDirectionalStretch_add_sqrt`, `Complex.exists_isEllipticOn_iff_contDiffOn`: Chen--Ponnusamy (2020) characterization of `(K, K')`-elliptic $C^1$ mappings.
- `Complex.isEllipticHarmonicOn_affineBeltramiMap`, `Complex.isQuasiconformalHarmonicOn_affineBeltramiMap`, `Complex.not_isEllipticOn_conj`, `Complex.not_isEllipticHarmonicOn_zero`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar (K, K')-elliptic, elliptic harmonic, and K-quasiregular harmonic mappings. (46 declarations; Kalaj & Mateljevic 2006; Tam & Wan 1998)

**Sources**: [Kalaj & Mateljevic 2006](https://doi.org/10.1007/bf02916757), *Inner estimate and quasiconformal harmonic maps between smooth domains*; [Tam & Wan 1998](https://doi.org/10.2140/pjm.1998.182.359), *On quasiconformal harmonic maps*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*


### Lewy's Theorem, Planar Harmonic Diffeomorphisms, and Real-Linear Postcomposition

`PaperLib.Analysis.HarmonicMapping.Lewy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Lewy.lean) · 49 public theorems · 6 definitions · 947 lines

This module proves Lewy's 1936 theorem under standard Lean axioms—every locally injective planar harmonic mapping has nonvanishing complex Jacobian—and develops planar harmonic diffeomorphisms between open subsets of `ℂ` together with planar real-linear operators `T_{α, β}(w) = α w + β \bar w` and their postcomposition invariance laws.

**Main declarations**

- `Complex.IsLocallyUnivalentAt`, `Complex.IsLocallyUnivalentOn`: local injectivity at a point and on a subset of `ℂ`, with open-ball characterizations, germ invariance, monotonicity, and positive/negative witnesses.
- `Complex.complexJacobian_ne_zero_of_harmonicAt_of_isLocallyUnivalentAt`, `Complex.isLocallyUnivalentAt_iff_complexJacobian_ne_zero`, `Complex.isLocallyUnivalentOn_iff_forall_complexJacobian_ne_zero`: Lewy's theorem and the exact characterization of local univalence of planar harmonic mappings by `complexJacobian f z ≠ 0`.
- `Complex.planarRealLinear`, `Complex.planarRealLinearEquiv`, `Complex.det_planarRealLinear`, `Complex.complexJacobian_planarRealLinear_comp`, `Complex.isSensePreservingOn_planarRealLinear_comp`: planar `ℝ`-linear endomorphisms and automorphisms `w ↦ α * w + β * conj w`, their real determinant and Wirtinger derivatives, explicit inverse formula, and postcomposition formulas for harmonicity, complex Jacobians, and sense-preservation.
- `Complex.IsHarmonicDiffeomorphOn`, `Complex.isHarmonicDiffeomorphOn_of_bijOn`, `Complex.IsHarmonicDiffeomorphOn.toDiffeomorph`, `Complex.isHarmonicDiffeomorphOn_planarRealLinear_comp`, `Complex.isHarmonicDiffeomorphOn_sub_const`: planar harmonic `C^∞` diffeomorphisms between open sets in `ℂ`, automatic upgrade of harmonic bijections to `C^∞` diffeomorphisms with nonvanishing complex Jacobian, bundled smooth manifold diffeomorphism extraction, and invariance under invertible real-linear postcomposition and translation.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Lewy's nonvanishing Jacobian theorem and planar harmonic diffeomorphisms. (49 declarations; Lewy 1936; Alessandrini & Nesi 2009)

**Sources**: [Lewy 1936](https://doi.org/10.1090/s0002-9904-1936-06397-4), *On the non-vanishing of the Jacobian in certain one-to-one mappings*; [Alessandrini & Nesi 2009](https://doi.org/10.2422/2036-2145.2009.3.03), *Invertible harmonic mappings, beyond Kneser*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*


### Clunie--Sheil-Small Convexity, Colonna Bloch Identity, and Harmonic Montel Compactness

`PaperLib.Analysis.HarmonicMapping.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Normal.lean) · 19 public theorems · 4 definitions · 633 lines

Flags: 2 formalization caveats

This module develops four reusable pillars of planar harmonic mapping theory on top of `PaperLib.Analysis.HarmonicMapping.{Basic,Elliptic}`, `PaperLib.Analysis.UnivalentFunctions.CloseToConvex`, `PaperLib.Analysis.Complex.UnivalentDistortion.ConvexUnivalence`, and `TauCeti`'s hyperbolic-length, polar-integration, and harmonic gradient-estimate libraries:

1. **Clunie--Sheil-Small convex-analytic univalence corollary (1984)**: specializes `Complex.injOn_add_conj_of_convex_image` to `h ∈ Complex.IsConvexOfOrder α` for `0 ≤ α` (`Complex.injOn_add_conj_ball_of_isConvexOfOrder`).
2. **Planar harmonic Bloch seminorm and Colonna's hyperbolic Lipschitz theorem (1989)**: defines `Complex.harmonicBlochSeminorm`, `Complex.IsHarmonicBlochBoundedBy`, `Complex.hyperbolicLipschitzSeminorm`, and `Complex.IsHyperbolicLipschitzWith` on `Metric.ball (0 : ℂ) 1`, and proves that for every `C¹` (in particular harmonic) planar mapping `f`, the Bloch seminorm $\sup_{z \in \mathbb{D}} (1 - |z|^2)\Lambda_f(z)$ coincides with the hyperbolic Lipschitz seminorm $\sup_{z \neq \xi \in \mathbb{D}} |f(z) - f(\xi)| / \mathcal{Q}(z, \xi)$ with respect to `TauCeti.hyperbolicDist` (`Complex.harmonicBlochSeminorm_eq_hyperbolicLipschitzSeminorm`).
3. **Montel's compactness and selection theorem for planar harmonic mappings**: proves equicontinuity, compact-open relative compactness (`Complex.isCompact_closure_range_of_isLocallyBoundedOn_harmonicOnNhd`), the equivalence with `TauCeti.IsLocallyBoundedOn`, and sequential locally uniform extraction with harmonic limit (`Complex.exists_subseq_tendstoLocallyUniformlyOn_harmonicOnNhd`).
4. **Polar Jacobian area formulas**: proves the polar integral formula for `complexJacobian` on closed balls and on open balls (`Complex.setIntegral_complexJacobian_closedBall`, `Complex.setIntegral_complexJacobian_ball`).

**Main declarations**

- `Complex.injOn_add_conj_ball_of_isConvexOfOrder`: Clunie--Sheil-Small univalence theorem for sense-preserving harmonic mappings whose analytic part belongs to `Complex.IsConvexOfOrder α` (`0 ≤ α`).
- `Complex.harmonicBlochSeminorm`, `Complex.IsHarmonicBlochBoundedBy`, `Complex.hyperbolicLipschitzSeminorm`, `Complex.IsHyperbolicLipschitzWith`, `Complex.isHarmonicBlochBoundedBy_iff_isHyperbolicLipschitzWith`, `Complex.harmonicBlochSeminorm_eq_hyperbolicLipschitzSeminorm`: planar harmonic Bloch seminorm and Colonna's hyperbolic Lipschitz characterization.
- `Complex.equicontinuousOn_of_isLocallyBoundedOn_harmonicOnNhd`, `Complex.isCompact_closure_range_of_isLocallyBoundedOn_harmonicOnNhd`, `Complex.isCompact_closure_range_iff_isLocallyBoundedOn_harmonicOnNhd`, `Complex.harmonicOnNhd_complex_of_tendstoLocallyUniformlyOn`, `Complex.exists_subseq_tendstoLocallyUniformlyOn_harmonicOnNhd`: harmonic Montel normal-family theorems.
- `Complex.setIntegral_complexJacobian_closedBall`, `Complex.setIntegral_complexJacobian_ball`: polar complex-Jacobian area integrals on closed and open discs.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Clunie-Sheil-Small convexity, Colonna Bloch identities, and harmonic Montel compactness. (19 declarations; Clunie & Sheil-Small 1984; Chen, Gauthier & Hengartner 2000)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Chen, Gauthier & Hengartner 2000](https://doi.org/10.1090/s0002-9939-00-05590-8), *Bloch constants for planar harmonic mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Harmonic Spherical Derivative, Harmonic Normal Families, and Harmonic Hurwitz Theorem

`PaperLib.Analysis.HarmonicMapping.NormalFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/NormalFamily.lean) · 23 public theorems · 5 definitions · 1,168 lines

This module develops normal-family theory for planar harmonic mappings `ℂ → ℂ`, building on `Complex.maxDirectionalStretch`, `Complex.IsSensePreservingOn`, and `Complex.riemannSphereMap`.

**Main declarations**

- `Complex.harmonicSphericalDeriv`, `Complex.harmonicSphericalDeriv_add_conj`, `Complex.harmonicSphericalDeriv_eq_sphericalDeriv`, `Complex.harmonicSphericalDeriv_comp_affine`, `Complex.harmonicSphericalDeriv_conj`, `Complex.norm_fderiv_riemannSphereMap_comp_le_harmonicSphericalDeriv`: the harmonic spherical derivative `Λ_f(z) / (1 + ‖f z‖^2)`, its decomposed formula `(‖h'‖ + ‖g'‖) / (1 + ‖f‖^2)`, coincidence with `Complex.sphericalDeriv` for holomorphic functions, affine rescaling and conjugation laws, and chordal derivative bound.
- `Complex.IsHarmonicNormalFamilyOn`, `Complex.isHarmonicNormalFamilyOn_conj_iff`, `Complex.harmonicOnNhd_of_tendstoLocallyUniformlyOn_complex`, `Complex.harmonicOnNhd_of_tendstoLocallyUniformlyOn_riemannSphereMap`, `Complex.isHarmonicNormalFamilyOn_of_bounded_harmonicSphericalDeriv`, `Complex.bounded_harmonicSphericalDeriv_of_isHarmonicNormalFamilyOn_of_differentiableOn`, `Complex.exists_subseq_marty_harmonic_entire_of_eventually`: spherical normality of sequences of planar harmonic mappings, closedness of harmonicity under locally uniform convergence, Marty's criterion (Deng–Ponnusamy–Qiao 2020) including the holomorphic necessity converse, and Cantor-diagonal exhaustion on `ℂ`.
- `Complex.hurwitz_exists_zero_of_isSensePreservingOn`, `Complex.hurwitz_iff_clusterPt_zero_of_isSensePreservingOn`: Hurwitz's theorem for locally uniformly convergent sequences of sense-preserving harmonic mappings (Duren 2004).
- `Complex.isHarmonicNormalFamilyOn_id`, `Complex.not_isHarmonicNormalFamilyOn_nat_mul`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for harmonic spherical derivative, normal families, and harmonic Hurwitz theorems. (23 declarations; Chen, Gauthier & Hengartner 2000; Huang 2007)

**Sources**: [Chen, Gauthier & Hengartner 2000](https://doi.org/10.1090/s0002-9939-00-05590-8), *Bloch constants for planar harmonic mappings*; [Huang 2007](https://doi.org/10.1016/j.jmaa.2007.02.087), *Estimates on Bloch constants for planar harmonic mappings*; [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*


### Partyka--Sakan Boundary Bi-Lipschitz Theorem and Fourier--Poisson Coefficient Infrastructure

`PaperLib.Analysis.HarmonicMapping.PartykaSakan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/PartykaSakan.lean) · 19 public theorems · 2 definitions · 1,079 lines

This module develops analytic power-series and Fourier--Poisson coefficient infrastructure on the unit disk, positive and hypothesis-sharpness witnesses, and the boundary bi-Lipschitz theorem for $K$-quasiconformal harmonic self-mappings of the unit disk due to Partyka and Sakan (2007) and Kalaj (2008), proved directly under standard Lean axioms.

**Main declarations**

- `Complex.partykaSakanLowerBound`, `Complex.partykaSakanUpperBound`: quantitative boundary derivative lower bound $2^{5(1 - K^2)/2} / (K^2 + K - 1)^K$ and upper bound $K^{3K} 2^{5(K - K^{-1})/2}$ for $K \ge 1$, together with normalization at $K = 1$ and order estimates.
- `Complex.hasFPowerSeriesOnBall_ofScalars_of_forall_mem_ball_hasSum`, `Complex.analyticOnNhd_of_forall_mem_ball_hasSum`, `Complex.iteratedDeriv_eq_factorial_mul_of_hasSum`, `Complex.eq_coeff_of_hasSum_ball`: scalar power-series analyticity and coefficient uniqueness on open disks `Metric.ball 0 R`.
- `Complex.fourierCoeffOn_eq_of_circleAverage_poissonKernel_eq_add_conj`, `Complex.nat_abs_mul_norm_fourierCoeffOn_le`: exact Fourier--Poisson identification for harmonic decompositions $h + \overline{g}$ represented by the Poisson integral of a continuous boundary map, and integration-by-parts bounds for absolutely continuous periodic boundary data.
- `Complex.exists_partykaSakan_boundary_id`, `Complex.not_exists_partykaSakan_boundary_two_mul_id`, `Complex.not_exists_partykaSakan_boundary_scaledDiskAut_neg_half`: base-case and hypothesis-sharpness witnesses verifying the role of both the unit-disk self-map condition and the origin normalization $f(0) = 0$.
- `Complex.partykaSakan_quasiconformalHarmonic_boundary_biLipschitz`: boundary homeomorphism extension, Poisson representation, absolute continuity, and almost-everywhere bi-Lipschitz boundary derivative estimates for $K$-quasiconformal harmonic self-mappings of `Metric.ball 0 1` fixing `0`.
- `Complex.norm_add_conj_series_coeffs_le_of_isQuasiconformalHarmonicOn_ball`: coefficient bound $|a_n|, |b_n| \le \mathrm{upperBound}(K) / n$ for $K$-quasiconformal harmonic self-mappings $f = h + \overline{g}$ of the unit disk with $h(0) = g(0) = 0$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Partyka-Sakan boundary bi-Lipschitz theorem and Fourier-Poisson coefficient bounds. (17 declarations; Manojlovic 2009; Knežević & Mateljević 2007; Kalaj 2007)
- *theorem, exact match* — Partyka-Sakan boundary homeomorphism extension, Poisson representation, absolute continuity, and almost-everywhere bi-Lipschitz boundary derivative bounds for K-quasiconformal harmonic self-mappings of the unit disk. (1 declaration; Manojlovic 2009; Knežević & Mateljević 2007; Kalaj 2007)
- *theorem, close match* — Fourier-Poisson Taylor coefficient upper bound |a_n|, |b_n| &lt;= C(K)/n deduced from Partyka-Sakan boundary bi-Lipschitz regularity. (1 declaration; Manojlovic 2009; Knežević & Mateljević 2007)

**Sources**: [Manojlovic 2009](https://doi.org/10.2298/fil0901085m), *Bi-lipschicity of quasiconformal harmonic mappings in the plane*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Complex Planar Poisson Extension, Real Blaschke Factors, and Circle Diffeomorphisms

`PaperLib.Analysis.HarmonicMapping.PoissonCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/PoissonCircle.lean) · 33 public theorems · 4 definitions · 1,337 lines

This module develops three reusable complex-analytic and topological ingredients for planar harmonic mappings on the unit disk $\mathbb{D} = \{z \in \mathbb{C} : |z| < 1\}$:

1. **Complex planar Poisson extension (`Complex.complexPoissonIntegral`)**: extending a complex-valued function $\gamma : \mathbb{C} \to \mathbb{C}$ from the unit circle $S(0, 1) = \{\zeta \in \mathbb{C} : |\zeta| = 1\}$ into the open unit disk $\mathbb{D}$ via componentwise planar Poisson averages (`TauCeti.planarPoissonIntegral`), keeping $\gamma$ unchanged outside $\mathbb{D}$. For continuous boundary data on $S(0, 1)$, the extension is harmonic on $\mathbb{D}$, continuous on $\overline{B}(0, 1)$, unique among functions harmonic on $\mathbb{D}$ and continuous on $\overline{B}(0, 1)$, and expands absolutely summable Laurent series $\sum_{n \in \mathbb{Z}} c_n \zeta^n$ on $S(0, 1)$ into the harmonic power series $c_0 + \sum_{n \ge 1} c_n z^n + \sum_{n \ge 1} c_{-n} \overline{z}^n$ on $\mathbb{D}$.
2. **Real Blaschke factors (`Complex.realBlaschke`)**: the disk automorphisms $b_r(z) = (z - r) / (1 - r z)$ for $r \in (-1, 1)$, their unit-circle unimodularity, complex derivative $b_r'(z) = (1 - r^2) / (1 - r z)^2$, angular derivative $e^{it} b_r'(e^{it}) / b_r(e^{it}) = (1 - r^2) / (1 - 2 r \cos t + r^2)$, and smooth strictly increasing $2\pi$-equivariant angle lift $\vartheta : \mathbb{R} \to \mathbb{R}$.
3. **Orientation-preserving $C^\infty$ circle diffeomorphisms (`Complex.IsOrientationPreservingCircleDiffeo`)**: maps $\Gamma : \mathrm{Circle} \to \mathrm{Circle}$ admitting a $C^\infty$ lift $\theta : \mathbb{R} \to \mathbb{R}$ with $\theta'(t) > 0$ and $\theta(t + 2\pi) = \theta(t) + 2\pi$, together with continuity, bijectivity, homeomorphism realization, loop degree $1$, positive/negative witnesses, and a smooth degree-one positive-angular-velocity criterion.

**Main declarations**

- `Complex.complexPoissonIntegral`, `Complex.complexPoissonIntegral_def`, `Complex.complexPoissonIntegral_apply_of_mem_ball`, `Complex.complexPoissonIntegral_apply_of_not_mem_ball`, `Complex.complexPoissonIntegral_eq_self_of_mem_sphere`, `Complex.re_complexPoissonIntegral_of_mem_ball`, `Complex.im_complexPoissonIntegral_of_mem_ball`: complex planar Poisson extension on the unit disk and pointwise evaluation lemmas.
- `Complex.complexPoissonIntegral_congr_sphere`, `Complex.eqOn_closedBall_complexPoissonIntegral`, `Complex.complexPoissonIntegral_const`, `Complex.re_mul_complexPoissonIntegral`: congruence, preservation of constants, and complex-rotation real-part formula.
- `Complex.harmonicOnNhd_complexPoissonIntegral`, `Complex.continuousOn_complexPoissonIntegral`, `Complex.eqOn_closedBall_of_harmonicOnNhd_of_continuousOn`: existence and uniqueness of the complex Dirichlet problem on the unit disk.
- `Complex.complexPoissonIntegral_zpow`, `Complex.complexPoissonIntegral_eq_tsum_of_hasSum_laurent`: Poisson extension of integer powers on $S(0, 1)$ and absolutely summable Laurent series.
- `Complex.realBlaschke`, `Complex.realBlaschke_def`, `Complex.realBlaschke_apply`, `Complex.one_sub_ofReal_mul_ne_zero`, `Complex.norm_realBlaschke_eq_one`, `Complex.differentiableAt_realBlaschke`, `Complex.deriv_realBlaschke`, `Complex.exp_mul_deriv_div_realBlaschke`, `Complex.exists_contDiff_lift_realBlaschke`: real Blaschke factors, unimodularity, derivative formulas, and smooth $2\pi$-equivariant lifts.
- `Complex.IsOrientationPreservingCircleDiffeo`, `Complex.isOrientationPreservingCircleDiffeo_def`, `Complex.isOrientationPreservingCircleDiffeo_iff`, `Complex.IsOrientationPreservingCircleDiffeo.continuous`, `Complex.IsOrientationPreservingCircleDiffeo.bijective`, `Complex.IsOrientationPreservingCircleDiffeo.toHomeomorph`, `Complex.IsOrientationPreservingCircleDiffeo.degree_expLoop`, `Complex.isOrientationPreservingCircleDiffeo_id`, `Complex.not_isOrientationPreservingCircleDiffeo_const`, `Complex.continuous_of_contDiff_comp_circleExp`, `Complex.isOrientationPreservingCircleDiffeo_of_degree_one_of_angularVelocity_pos`: orientation-preserving smooth circle diffeomorphisms and degree-one angular-velocity criterion.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for planar Poisson extension, real Blaschke factors, and circle diffeomorphisms. (33 declarations; Duren 2004; Pommerenke 1992)

**Sources**: [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*


### Quasiconformal Planar Harmonic Mappings and Holomorphic Dilatation Bounds

`PaperLib.Analysis.HarmonicMapping.Quasiconformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Quasiconformal.lean) · 51 public theorems · 2 definitions · 655 lines

This module develops the theory of the holomorphic (second complex) dilatation and sense-preserving $K$-quasiconformal planar harmonic mappings `f : ℂ → ℂ` on top of `PaperLib.Analysis.HarmonicMapping.Basic` and `Mathlib`'s complex Schwarz lemma.

**Main declarations**

- `Complex.harmonicDilatation`: the holomorphic (second complex) dilatation $\omega_f(z) = \overline{\partial_{\bar z} f(z)} / \partial_z f(z)$, satisfying `‖harmonicDilatation f z‖ = ‖beltramiCoeff f z‖` and evaluating to `deriv g z / deriv h z` on canonical decompositions `h + conj g`.
- `Complex.analyticOnNhd_harmonicDilatation`, `Complex.differentiableOn_harmonicDilatation`: holomorphicity and complex analyticity of `harmonicDilatation f` on any open set where `f` is harmonic and sense-preserving.
- `Complex.IsKQuasiconformalHarmonicOn`: sense-preserving $K$-quasiconformal harmonic mappings on `U : Set ℂ`, together with monotonicity in the domain and dilatation parameter, open-set congruence, equivalence with the holomorphic-dilatation bound `‖harmonicDilatation f z‖ ≤ beltramiEccentricity K` and with the directional stretch bound `maxDirectionalStretch f z ≤ K * minDirectionalStretch f z`, and canonical decomposition on open balls.
- `Complex.norm_harmonicDilatation_le_mul_norm_of_bar_zero`, `Complex.IsKQuasiconformalHarmonicOn.norm_harmonicDilatation_le_mul_norm`, `Complex.IsKQuasiconformalHarmonicOn.norm_bar_le_mul_norm`, `Complex.IsSensePreservingOn.norm_harmonicDilatation_le_norm`, `Complex.IsSensePreservingOn.norm_bar_le_norm`: Schwarz-type dilatation bounds on the unit disc `Metric.ball (0 : ℂ) 1` when `∂_{\bar z} f(0) = 0`, covering all eccentricity bounds including both $K$-quasiconformal (`k = beltramiEccentricity K < 1`) and general sense-preserving (`k = 1`) harmonic mappings, together with decomposed derivative forms and nonlinear sharpness/separation witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for quasiconformal planar harmonic mappings and holomorphic dilatation bounds. (51 declarations; Kalaj 2007; Tam & Wan 1998; Kalaj & Mateljevic 2006)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Tam & Wan 1998](https://doi.org/10.2140/pjm.1998.182.359), *On quasiconformal harmonic maps*; [Kalaj & Mateljevic 2006](https://doi.org/10.1007/bf02916757), *Inner estimate and quasiconformal harmonic maps between smooth domains*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Radó's Covering Theorem for Univalent Planar Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.RadoCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/RadoCovering.lean) · 6 public theorems · 0 definitions · 1,454 lines

This module proves **Radó's covering theorem** for injective planar harmonic mappings (and quantitative Heinz-type boundary angle / Fourier estimates): an injective harmonic mapping from an open disc `Metric.ball c r` (`0 < r`) into `ℂ` cannot be surjective onto `ℂ`.

**Main declarations**

- `Complex.heinz_boundary_angle_lower_bound`: Heinz's quantitative boundary Fourier-moment contradiction for continuous degree-one circle lifts `θ : ℝ → ℝ` satisfying `θ (t + 2 * π) = θ t + 2 * π`, `∫_0^{2π} cos(θ t) = 0`, `∫_0^{2π} sin(θ t) = 0`, `0 ≤ ∫_0^{2π} sin(θ t) sin t ≤ π / 200`, and `‖∫_0^{2π} cos(θ t) exp(t * I)‖ ≤ π / 200`.
- `Complex.nonempty_compl_image_ball_of_harmonicOnNhd_injOn`: an injective harmonic mapping on `Metric.ball (0 : ℂ) 1` omits at least one complex value.
- `Complex.ne_univ_image_ball_of_harmonicOnNhd_injOn`: `f '' Metric.ball 0 1 ≠ Set.univ`.
- `Complex.nonempty_compl_image_ball_of_harmonicOnNhd_injOn_of_pos`, `Complex.ne_univ_image_ball_of_harmonicOnNhd_injOn_of_pos`: scaled versions on any open disc `Metric.ball c r` with `0 < r`.
- `Complex.not_harmonicOnNhd_injOn_univ`: no map on `Metric.ball (0 : ℂ) 1` (or `Metric.ball c r` with `0 < r`) is simultaneously harmonic, injective, and surjective onto `ℂ`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Rado covering theorem and quantitative Heinz-type univalent harmonic bounds. (6 declarations; Clunie & Sheil-Small 1984; Kalaj & Mateljevic 2006)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Kalaj & Mateljevic 2006](https://doi.org/10.1007/bf02916757), *Inner estimate and quasiconformal harmonic maps between smooth domains*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### The Radó--Kneser--Choquet Theorem on the Unit Disk

`PaperLib.Analysis.HarmonicMapping.RadoKneserChoquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/RadoKneserChoquet.lean) · 4 public theorems · 0 definitions · 967 lines

This module proves the Radó--Kneser--Choquet theorem for orientation-preserving $C^\infty$ circle diffeomorphisms on the open unit disk $\mathbb{D} = \{z \in \mathbb{C} : |z| < 1\}$ under standard Lean axioms, building on `PaperLib.Analysis.HarmonicMapping.ChoquetCosine`:

1. **Disk Radó--Kneser--Choquet theorem (`Complex.bijOn_complexPoissonIntegral_ball`, `Complex.isSensePreservingOn_complexPoissonIntegral_ball`, `Complex.isHarmonicDiffeomorphOn_complexPoissonIntegral_ball`)**: Properness of $U|_{\mathbb{D}} : \mathbb{D} \to \mathbb{D}$ together with nonvanishing complex Jacobian (`Complex.complexJacobian_complexPoissonIntegral_ne_zero`) makes $U|_{\mathbb{D}}$ a covering map over the convex disk $\mathbb{D}$, hence a bijection; radial boundary degree $+1$ forces $J_U > 0$ on $\mathbb{D}$, so $U$ is a sense-preserving harmonic $C^\infty$ diffeomorphism of $\mathbb{D}$ onto $\mathbb{D}$.
2. **Normalized convex harmonic mappings (`Complex.isConvexHarmonicZero_planarRealLinear_sub_zero`)**: Postcomposing $U - U(0)$ with an orientation-preserving real-linear map $T(w) = \alpha w + \beta \bar w$ ($|\beta| < |\alpha|$) yields an element of $\mathcal{K}_H^0$.

**Main declarations**

- `Complex.bijOn_complexPoissonIntegral_ball`: global bijectivity $U(\mathbb{D}) = \mathbb{D}$.
- `Complex.isSensePreservingOn_complexPoissonIntegral_ball`: sense-preservation $J_U(z) > 0$ on $\mathbb{D}$.
- `Complex.isHarmonicDiffeomorphOn_complexPoissonIntegral_ball`: full harmonic $C^\infty$ diffeomorphism property on $\mathbb{D}$.
- `Complex.isConvexHarmonicZero_planarRealLinear_sub_zero`: membership in $\mathcal{K}_H^0$ after real-affine normalization.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Rado-Kneser-Choquet harmonic diffeomorphism theorem on the unit disk. (4 declarations; Clunie & Sheil-Small 1984; Alessandrini & Nesi 2009)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Alessandrini & Nesi 2009](https://doi.org/10.2422/2036-2145.2009.3.03), *Invertible harmonic mappings, beyond Kneser*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*


### Pre-Schwarzian and Schwarzian Derivatives of Planar Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.Schwarzian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/Schwarzian.lean) · 70 public theorems · 7 definitions · 1,403 lines

Flags: 2 formalization caveats · states conjecture(s)

This module develops the harmonic pre-Schwarzian `Complex.harmonicPreSchwarzian` ($P_f = \partial_z J_f / J_f$) and harmonic Schwarzian `Complex.harmonicSchwarzian` ($S_f = \partial_z P_f - P_f^2 / 2$) of locally univalent planar harmonic mappings `f : ℂ → ℂ`, including germ invariance, conjugation invariance, decomposed formulas in terms of $h$ and $\omega$, holomorphic reduction, nondegenerate real-linear postcomposition invariance, the holomorphic precomposition chain rules, the harmonic Schwarzian norm `Complex.harmonicSchwarzianNorm`, the harmonic inner radius `Complex.harmonicInnerRadius`, and the two canonical open conjectures.

**Main declarations**

- `Complex.harmonicPreSchwarzian`, `Complex.harmonicSchwarzian`: harmonic pre-Schwarzian and Schwarzian derivatives, with `_def`, `_apply`, germ invariance, and conjugation invariance.
- `Complex.harmonicPreSchwarzian_add_conj_eq`, `Complex.harmonicSchwarzian_add_conj_eq`, `Complex.harmonicPreSchwarzian_eq_of_eqOn_add_conj`, `Complex.harmonicSchwarzian_eq_of_eqOn_add_conj`: decomposed formulas via $h$ and $\omega$.
- `Complex.harmonicPreSchwarzian_of_analyticAt`, `Complex.harmonicSchwarzian_of_analyticAt`: holomorphic reduction to `logDeriv (deriv f)` and `TauCeti.schwarzian f`.
- `Complex.harmonicPreSchwarzian_planarRealLinear_comp`, `Complex.harmonicSchwarzian_planarRealLinear_comp`, `Complex.harmonicPreSchwarzian_add_const_mul_conj`, `Complex.harmonicSchwarzian_add_const_mul_conj`, `Complex.harmonicPreSchwarzian_comp_analyticAt`, `Complex.harmonicSchwarzian_comp_analyticAt`: real-linear postcomposition invariance and holomorphic precomposition chain rules.
- `Complex.harmonicSchwarzianNorm`, `Complex.harmonicInnerRadius`, `Complex.harmonicInnerRadius_congr_moebius`, `Complex.harmonicInnerRadius_le_innerRadius`, `Complex.harmonicInnerRadius_ball_zero_one_le_two`: harmonic Schwarzian norm and inner radius.
- `Complex.HarmonicInnerRadiusBallEqThreeHalvesConjecture`, `Complex.HarmonicSchwarzianHomeomorphExtensionConjecture`, `Complex.injOn_of_harmonicSchwarzianHomeomorphExtensionConjecture`: open conjectures and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pre-Schwarzian and Schwarzian derivatives and inner radius of planar harmonic mappings. (70 declarations; Chuaqui, Duren & Osgood 2003; Chuaqui, Duren & Osgood 2007; Hernández & Martín 2013)
- *conjecture, close match* — Open Hernandez-Martin conjecture asserting that the harmonic Schwarzian inner radius of univalence of the open unit disk equals 3/2. (1 declaration; Hernández & Martín 2013; Chuaqui, Duren & Osgood 2003)
- *conjecture, close match* — Open conjecture asserting that every locally univalent harmonic mapping on the open unit disk with harmonic Schwarzian norm at most 3/2 extends to a self-homeomorphism of the Riemann sphere. (1 declaration; Hernández & Martín 2013; Chuaqui, Duren & Osgood 2007)

**Sources**: [Chuaqui, Duren & Osgood 2003](https://doi.org/10.1007/bf02788793), *The Schwarzian derivative for harmonic mappings*; [Chuaqui, Duren & Osgood 2007](https://doi.org/10.1017/s0305004107000394), *Schwarzian derivative criteria for valence of analytic and harmonic mappings*; [Hernández & Martín 2013](https://doi.org/10.1007/s12220-013-9413-x), *Pre-Schwarzian and Schwarzian Derivatives of Harmonic Mappings*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Clunie–Sheil-Small Shear Theorem and Directional Convexity in `ℂ`

`PaperLib.Analysis.HarmonicMapping.ShearTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/ShearTheorem.lean) · 9 public theorems · 3 definitions · 745 lines

This module develops directional convexity `Complex.IsConvexInDirection` in the complex plane and proves the **Clunie–Sheil-Small shear theorem** for locally univalent sense-preserving harmonic mappings on the open unit disc `Metric.ball (0 : ℂ) 1`.

**Main declarations**

- `Complex.IsConvexInDirection`, `Complex.isConvexInDirection_iff`, `Complex.isConvexInDirection_def`: convexity of a planar set `S : Set ℂ` in direction `u : ℂ`, meaning every segment joining two points of `S` whose difference is a real multiple of `u` lies inside `S`.
- `Complex.convex_iff_forall_sphere_isConvexInDirection`: a planar set is convex over `ℝ` if and only if it is convex in every unit direction `u ∈ Metric.sphere (0 : ℂ) 1`.
- `Complex.shearTheorem_horizontal`: horizontal (`u = 1`) Clunie–Sheil-Small shear theorem for sense-preserving harmonic mappings `f = h + \overline{g}` on `Metric.ball (0 : ℂ) 1`.
- `Complex.shearTheorem`: general directional Clunie–Sheil-Small shear theorem for any unit direction `u : ℂ` (`‖u‖ = 1`), relating `f = h + \overline{g}` to `h - u ^ 2 * g`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Clunie-Sheil-Small shear theorem and directional convexity in the plane. (9 declarations; Clunie & Sheil-Small 1984; Greiner 2004; Driver & Duren 1999)

**Sources**: [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Greiner 2004](https://doi.org/10.1007/bf03321057), *Geometric Properties of Harmonic Shears*; [Driver & Duren 1999](https://doi.org/10.1006/jmaa.1999.6544), *Harmonic Shears of Regular Polygons by Hypergeometric Functions*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Coefficient Bounds for Stable Univalent Planar Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.StableCoeffBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/StableCoeffBounds.lean) · 7 public theorems · 0 definitions · 254 lines

Flags: 2 results depend on megatheorems

This module formalizes Hernández and Martín's sharp Taylor coefficient theorem for stable harmonic univalent (SHU) mappings $f = h + \overline{g} \in \mathcal{S}^0_{\mathcal{H}}$ (`Complex.IsStableHarmonicUnivalent`), together with unconditional base cases ($n \le 2$), radial Koebe sharpness, and hypothesis-sharpness counterexamples under standard Lean axioms.

**Main declarations**

- `Complex.IsStableHarmonicUnivalent.taylorCoeff_norm_add_norm_le`, `Complex.IsStableHarmonicUnivalent.coeff_bounds`: `@[megatheorem_corollary]` forms of Hernández–Martín Theorem 8.1, proving $\big||a_n| - |b_n|\big| \le \max\{|a_n|, |b_n|\} \le |a_n| + |b_n| \le n$ for every $n \in \mathbb{N}$ via Theorem 3.1 (`Complex.IsStableHarmonicUnivalent.isSchlicht_add_smul`) and de Branges' theorem (`Complex.norm_iteratedDeriv_zero_div_factorial_le_of_isSchlicht`).
- `Complex.IsStableHarmonicUnivalent.taylorCoeff_norm_add_norm_le_of_le_two`, `Complex.IsStableHarmonicUnivalent.coeff_bounds_of_le_two`: unconditional base cases ($n \le 2$) proved under standard Lean axioms.
- `Complex.coeff_bounds_koebeFun`: exact sharpness of all inequalities in Hernández–Martín Theorem 8.1 at the Koebe function `Complex.koebeFun`, proved under standard Lean axioms.
- `Complex.not_isStableHarmonicUnivalent_add_three_mul_sq`, `Complex.not_isStableHarmonicUnivalent_two_mul_id`: hypothesis-sharpness counterexamples under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Hernandez-Martin sharp Taylor coefficient bounds for stable harmonic univalent maps. (5 declarations; Hernández & Martín 2013; Clunie & Sheil-Small 1984)
- *theorem, close match* — Hernandez-Martin sharp Taylor coefficient sum estimate |a_n| + |b_n| &lt;= n for normalized stable harmonic univalent mappings. (1 declaration; Hernández & Martín 2013; Clunie & Sheil-Small 1984)
- *theorem, close match* — Hernandez-Martin sharp coefficient inequality |a_n| - |b_n| &lt;= max(|a_n|, |b_n|) &lt;= |a_n| + |b_n| &lt;= n for normalized stable harmonic univalent mappings. (1 declaration; Hernández & Martín 2013; Clunie & Sheil-Small 1984)

**Sources**: [Hernández & Martín 2013](https://doi.org/10.1007/s12220-013-9413-x), *Pre-Schwarzian and Schwarzian Derivatives of Harmonic Mappings*; [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Normalized, Stable Univalent, and Stable Convex Planar Harmonic Mappings

`PaperLib.Analysis.HarmonicMapping.StableMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicMapping/StableMapping.lean) · 45 public theorems · 3 definitions · 1,191 lines

This module formalizes normalized harmonic mappings $\mathcal{H}_0$, stable harmonic univalent mappings (SHU), and stable harmonic convex mappings (SHC) on the open unit disc `Metric.ball (0 : ℂ) 1`, proving the main structural, coefficient, growth, and covering theorems of Hernández and Martín (2013) under standard Lean axioms.

**Main declarations**

- `Complex.IsNormalizedHarmonic`: canonical $\mathcal{H}_0$ normalization $f = h + \overline{g}$ on `Metric.ball (0 : ℂ) 1` with $h, g$ analytic, $h(0) = g(0) = 0$, $h'(0) = 1$, and $g'(0) = 0$.
- `Complex.IsStableHarmonicUnivalent`: normalized sense-preserving harmonic maps $f = h + \overline{g}$ such that $h + \mu\overline{g}$ is univalent on `Metric.ball (0 : ℂ) 1` for every $|\mu| = 1$.
- `Complex.IsStableHarmonicConvex`: normalized sense-preserving harmonic maps $f = h + \overline{g}$ such that $h + \mu\overline{g}$ is univalent with convex image on `Metric.ball (0 : ℂ) 1` for every $|\mu| = 1$.
- `Complex.isStableHarmonicUnivalent_add_conj_iff_forall_ball`, `Complex.isStableHarmonicUnivalent_add_conj_iff_forall_sphere`, `Complex.IsStableHarmonicUnivalent.isSchlicht_add_smul`: Hernández–Martín Theorem 3.1.
- `Complex.isStableHarmonicConvex_add_conj_iff_forall_sphere`, `Complex.isStableHarmonicConvex_add_conj_iff_forall_ball`, `Complex.IsStableHarmonicConvex.isConvexAnalytic_add_smul`: Hernández–Martín Theorem 5.1.
- `Complex.IsStableHarmonicConvex.taylorCoeff_norm_add_norm_le_one`, `Complex.IsStableHarmonicConvex.coeff_bounds`: Hernández–Martín Proposition 8.2.
- `Complex.IsStableHarmonicUnivalent.norm_bounds`, `Complex.IsStableHarmonicUnivalent.ball_quarter_subset_image`, `Complex.IsStableHarmonicUnivalent.quarter_le_koebeRadius`, `Complex.IsStableHarmonicConvex.norm_bounds`, `Complex.IsStableHarmonicConvex.ball_half_subset_image`, `Complex.IsStableHarmonicConvex.half_le_koebeRadius`: Hernández–Martín Proposition 8.3.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for normalized, stable univalent, and stable convex planar harmonic mappings. (45 declarations; Hernández & Martín 2013; Clunie & Sheil-Small 1984)

**Sources**: [Hernández & Martín 2013](https://doi.org/10.1007/s12220-013-9413-x), *Pre-Schwarzian and Schwarzian Derivatives of Harmonic Mappings*; [Clunie & Sheil-Small 1984](https://doi.org/10.5186/aasfm.1984.0905), *Harmonic univalent functions*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


