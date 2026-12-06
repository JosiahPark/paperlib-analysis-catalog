# Herz Space

Area `PaperLib.Analysis.HerzSpace` of DeepMind's PaperLib: 12 modules, 386 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Anisotropic` | 39 | Expansive Dilations, Anisotropic Balls, and Step Homogeneous Quasi-Norms |
| `Basic` | 128 | Dyadic Herz Spaces: Shells, Extended Quasi-Seminorms, Completeness, and Embeddings |
| `CentralBMO` | 43 | Central Bounded Mean Oscillation Spaces and Dyadic Central-Ball Oscillations |
| `Density` | 6 | Compact-Support Inclusion and Density in Herz Spaces |
| `HerzMorrey` | 45 | Homogeneous Herz–Morrey Spaces and Fractional Integral Boundedness |
| `Interpolation` | 17 | Herz Space Interpolation, Flett Continuous-Scale Equivalence, and Discrete Young Inequality |
| `LocalIntegration` | 13 | Local Integrability in Herz Spaces |
| `Maximal` | 39 | Hardy–Littlewood and Cube Maximal Operators on Herz Spaces |
| `Mollification` | 7 | Strong Convergence of Smooth Approximate Identities in Herz Spaces |
| `MollifierKernel` | 12 | Mollifier Kernel and Uniform Bounds in Herz Spaces |
| `RieszPotential` | 8 | Li–Yang Riesz Potential Boundedness on Herz Spaces |
| `WienerAmalgam` | 29 | Weighted Wiener Amalgam Spaces on Pseudometric Measure Spaces |

### Expansive Dilations, Anisotropic Balls, and Step Homogeneous Quasi-Norms

`PaperLib.Analysis.HerzSpace.Anisotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Anisotropic.lean) · 39 public theorems · 10 definitions · 863 lines

Flags: 1 formalization caveat

This module develops the foundational geometry of expansive linear dilations on finite-dimensional real normed spaces: expansive dilations equipped with an absorbing open bounded symmetric convex canonical ellipsoid `B_0`, the nested family of dilated balls `B_k = A^k(B_0)` and annular shells `R_k = B_k \ B_{k - 1}` for `k ∈ ℤ`, Haar measure scaling `μ(B_k) = |det A|^k μ(B_0)`, the step homogeneous quasi-norm `ρ_A(x) = |det A|^{j(x)}` associated with the shell decomposition, and the concrete diagonal expansive dilation on `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- `MeasureTheory.ExpansiveDilation`: an invertible linear map `A : E ≃ₗ[ℝ] E` on a finite-dimensional real normed space equipped with a canonical ellipsoid `B_0`, radial expansion factor `r > 1`, doubling step `m ≥ 1`, and `|det A| > 1`.
- `MeasureTheory.ExpansiveDilation.base`, `MeasureTheory.ExpansiveDilation.one_lt_base`: the dilation determinant base `b = |det A| > 1`.
- `MeasureTheory.ExpansiveDilation.ball`, `MeasureTheory.ExpansiveDilation.shell`, `MeasureTheory.ExpansiveDilation.ball_mono`, `MeasureTheory.ExpansiveDilation.ball_add_subset`, `MeasureTheory.ExpansiveDilation.iUnion_ball_eq_univ`, `MeasureTheory.ExpansiveDilation.iInter_ball_eq_singleton_zero`, `MeasureTheory.ExpansiveDilation.iUnion_shell_eq_compl_zero`, `MeasureTheory.ExpansiveDilation.volume_ball`: dilated balls, disjoint annular shells, covering and intersection identities, doubling addition, and Haar measure scaling.
- `MeasureTheory.ExpansiveDilation.shellIndex`, `MeasureTheory.ExpansiveDilation.quasiNorm`, `MeasureTheory.ExpansiveDilation.quasiNorm_map_apply`, `MeasureTheory.ExpansiveDilation.quasiNorm_add_le`, `MeasureTheory.ExpansiveDilation.quasiNorm_sub_ge`: the shell index and step homogeneous quasi-norm with scaling, quasi-triangle, and reverse quasi-triangle inequalities.
- `MeasureTheory.ExpansiveDilation.ofDiagonal`, `MeasureTheory.ExpansiveDilation.ofDiagonal_base`: diagonal expansive dilations on `EuclideanSpace ℝ (Fin d)` with eigenvalues `|λ_i| > 1`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for expansive linear dilations, anisotropic balls, and step homogeneous quasi-norms. (39 declarations; Bownik 2003; Li & Yang 1996)

**Sources**: [Bownik 2003](https://doi.org/10.1090/memo/0781), *Anisotropic Hardy spaces and wavelets*; [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Dyadic Herz Spaces: Shells, Extended Quasi-Seminorms, Completeness, and Embeddings

`PaperLib.Analysis.HerzSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Basic.lean) · 128 public theorems · 13 definitions · 1,488 lines

Flags: 5 formalization caveats

This module develops the foundational theory of homogeneous and inhomogeneous dyadic Herz spaces on pseudometric and normed measure spaces: dyadic balls and annular shells, extended sequence and Herz quasi-seminorms, membership predicates, submodule structures, quasi-triangle and Minkowski inequalities, Banach completeness, scale coincidences, power-weighted $L^p$ equivalence, the $\dot{K}_p^{\alpha,q} \cap L^p = K_p^{\alpha,q}$ intersection identity, and monotonicity embeddings in the secondary exponent $q$ and radial weight $\alpha$.

**Main declarations**

- `MeasureTheory.herzBall`, `MeasureTheory.herzShell`, `MeasureTheory.inhomHerzShell`, `MeasureTheory.herzContShell`: dyadic balls, homogeneous/inhomogeneous dyadic shells, and continuous-scale shells, with measurability, pairwise disjointness, covering, and Haar volume bounds.
- `MeasureTheory.eFamLpNorm`, `MeasureTheory.eSeqLpNorm`, `MeasureTheory.eHomHerzNorm`, `MeasureTheory.eInhomHerzNorm`, `MeasureTheory.eInhomHerzShellNorm`, `MeasureTheory.MemHomHerz`, `MeasureTheory.MemInhomHerz`, `MeasureTheory.homHerzSubmodule`, `MeasureTheory.inhomHerzSubmodule`: extended sequence and Herz quasi-seminorms, membership predicates, domain-indicator restriction bridges, quasi-triangle and Minkowski inequalities, and submodule structures.
- `MeasureTheory.cauchy_complete_eHomHerzNorm`, `MeasureTheory.cauchy_complete_eInhomHerzNorm`: Banach completeness of homogeneous and inhomogeneous Herz spaces (`1 ≤ p, q ≤ ∞`).
- `MeasureTheory.eHomHerzNorm_zero_weight_eq_eLpNorm_compl_zero`, `MeasureTheory.eHomHerzNorm_zero_weight_eq_eLpNorm`, `MeasureTheory.eInhomHerzShellNorm_zero_weight_eq_eLpNorm`, `MeasureTheory.memHomHerz_zero_weight_iff_memLp`, `MeasureTheory.memInhomHerz_zero_weight_iff_memLp`, `MeasureTheory.mul_eHomHerzNorm_rpow_le_lintegral`, `MeasureTheory.lintegral_le_mul_eHomHerzNorm_rpow`, `MeasureTheory.memInhomHerz_iff_memHomHerz_and_memLp`, `MeasureTheory.eHomHerzNorm_le_of_exponent_le`, `MeasureTheory.eInhomHerzNorm_le_of_exponent_le`, `MeasureTheory.eInhomHerzNorm_le_of_weight_le`: coincidences, power-weighted $L^p$ equivalence, intersection identity, and parameter embeddings.
- `MeasureTheory.exists_memHomHerz_and_not_memHomHerz_volume`: non-vacuity and non-tautology witnesses for `MemHomHerz` and `MemInhomHerz`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for homogeneous and inhomogeneous dyadic Herz spaces, completeness, and embeddings. (128 declarations; Li & Yang 1996; García-Cuerva & Herrero 1994; Hernández & Yang 1999)

**Sources**: [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [García-Cuerva & Herrero 1994](https://doi.org/10.1112/plms/s3-69.3.605), *A Theory of Hardy Spaces Associated to the Herz Spaces*; [Hernández & Yang 1999](https://doi.org/10.1002/mana.3212050104), *Interpolation of Herz Spaces and Applications*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Central Bounded Mean Oscillation Spaces and Dyadic Central-Ball Oscillations

`PaperLib.Analysis.HerzSpace.CentralBMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/CentralBMO.lean) · 43 public theorems · 4 definitions · 820 lines

Flags: 1 formalization caveat

This module develops the theory of central bounded mean oscillation spaces $C\dot{M}O^q(E, F; \mu)$ on pseudometric and finite-dimensional normed measure spaces with a distinguished origin `0 : E`: the extended central BMO seminorm `MeasureTheory.eCentralBMOSeminorm`, the membership predicate `MeasureTheory.MemCentralBMO`, the submodule structure `MeasureTheory.centralBMOSubmodule`, the embeddings $\mathrm{BMO} \subseteq C\dot{M}O^1$, $\mathrm{BMO}(\mathbb{R}^n) \subseteq C\dot{M}O^q(\mathbb{R}^n)$ ($0 < q < \infty$), $L^\infty \subseteq C\dot{M}O^q$, and $C\dot{M}O^q \subseteq C\dot{M}O^p$ ($0 < p \le q < \infty$), and dyadic logarithmic mean-drift estimates between concentric centered balls $B(0, r)$ and $B(0, s r)$.

**Main declarations**

- `MeasureTheory.eCentralBMOSeminorm`: the extended central BMO seminorm $\sup_{r > 0} \mu(B(0, r))^{-1/q} \lVert f - f_{B(0, r)} \rVert_{L^q(B(0, r), \mu)}$.
- `MeasureTheory.eLpNorm_sub_setAverage_ball_le_eCentralBMOSeminorm`, `MeasureTheory.eLpNorm_sub_setAverage_herzBall_le_eCentralBMOSeminorm`: $L^q$ oscillation bounds on arbitrary centered balls and dyadic balls `herzBall E k`.
- `MeasureTheory.MemCentralBMO`, `MeasureTheory.centralBMOSubmodule`: membership in $C\dot{M}O^q(E, F; \mu)$ and its submodule structure for $1 \le q$.
- `MeasureTheory.eCentralBMOSeminorm_one_le_bmoSeminorm`, `MeasureTheory.MemCentralBMO.of_memBMO`, `MeasureTheory.exists_eCentralBMOSeminorm_le_mul_bmoSeminorm`, `MeasureTheory.MemCentralBMO.of_memBMO_euclidean`, `MeasureTheory.eCentralBMOSeminorm_le_two_mul_eLpNorm_top`, `MeasureTheory.MemLp.memCentralBMO`, `MeasureTheory.eCentralBMOSeminorm_le_of_le`, `MeasureTheory.MemCentralBMO.of_le`: embeddings $\mathrm{BMO} \subseteq C\dot{M}O^q$, $L^\infty \subseteq C\dot{M}O^q$, and $C\dot{M}O^q \subseteq C\dot{M}O^p$ ($0 < p \le q < \infty$).
- `MeasureTheory.centralBMOLogFactor`, `MeasureTheory.enorm_setAverage_sub_setAverage_ball_le`, `MeasureTheory.enorm_setAverage_ball_div_two_pow_sub_le`, `MeasureTheory.enorm_setAverage_ball_mul_two_pow_sub_le`, `MeasureTheory.enorm_setAverage_ball_sub_setAverage_smul_ball_le`: subset mean-difference bounds and dyadic logarithmic central-ball telescoping inequalities on finite-dimensional real normed spaces equipped with an additive Haar measure.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for central bounded mean oscillation spaces and dyadic central-ball oscillations. (43 declarations; Fu, Lin & Lu 2008; Li & Yang 1996)

**Sources**: [Fu, Lin & Lu 2008](https://doi.org/10.1007/s10114-007-1020-y), *λ-central BMO estimates for commutators of singular integral operators with rough kernels*; [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Compact-Support Inclusion and Density in Herz Spaces

`PaperLib.Analysis.HerzSpace.Density` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Density.lean) · 6 public theorems · 0 definitions · 1,208 lines

This module proves the inclusion and strong norm density of continuous and smooth compactly supported functions `C_c(Ω; F)` and `C_c^∞(Ω; F)` in homogeneous and inhomogeneous dyadic Herz spaces on an open subset `Ω` of a finite-dimensional real normed space `E` equipped with an additive Haar measure `μ`.

**Main declarations**

- `MeasureTheory.memInhomHerz_of_hasCompactSupport_continuous`, `MeasureTheory.memHomHerz_of_hasCompactSupport_continuous`: inclusion of `C_c(Ω; F)` into inhomogeneous and homogeneous Herz spaces.
- `MeasureTheory.MemHomHerz.exists_contDiff_hasCompactSupport_norm_sub_lt`, `MeasureTheory.MemHomHerz.exists_continuous_hasCompactSupport_norm_sub_lt`: density of `C_c^∞(Ω; F)` and `C_c(Ω; F)` in `MemHomHerz (μ.restrict Ω) α p q` (`1 ≤ p < ∞`, `1 ≤ q < ∞`, arbitrary `α : ℝ`; under `-(Module.finrank ℝ E : ℝ) / p.toReal < α`, `C_c^∞(Ω; F)` and `C_c(Ω; F)` are genuine subspaces via `memHomHerz_of_hasCompactSupport_continuous`).
- `MeasureTheory.MemInhomHerz.exists_contDiff_hasCompactSupport_norm_sub_lt`, `MeasureTheory.MemInhomHerz.exists_continuous_hasCompactSupport_norm_sub_lt`: unconditional density of `C_c^∞(Ω; F)` and `C_c(Ω; F)` in `MemInhomHerz (μ.restrict Ω) α p q` (`1 ≤ p < ∞`, `1 ≤ q < ∞`, arbitrary `α : ℝ`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for compact-support inclusion and strong density in dyadic Herz spaces. (6 declarations; García-Cuerva & Herrero 1994; Li & Yang 1996)

**Sources**: [García-Cuerva & Herrero 1994](https://doi.org/10.1112/plms/s3-69.3.605), *A Theory of Hardy Spaces Associated to the Herz Spaces*; [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Homogeneous Herz–Morrey Spaces and Fractional Integral Boundedness

`PaperLib.Analysis.HerzSpace.HerzMorrey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/HerzMorrey.lean) · 45 public theorems · 4 definitions · 1,302 lines

This module develops the theory of homogeneous Herz–Morrey spaces $M\dot{K}_{p, q}^{\alpha, \lambda}$ on pseudometric and finite-dimensional normed measure spaces, following Lu, Yang, and Hu, *Herz Type Spaces and Their Application* (Science Press, 2008):

1. **Truncated and Morrey-weighted homogeneous Herz quasi-seminorms**: `MeasureTheory.eHomHerzMorreyTruncNorm` and `MeasureTheory.eHomHerzMorreyNorm`, together with exponent specializations, upper-bound characterizations, dyadic shift reindexing on `Set.Iic k₀`, and shifted-shell Morrey bounds.
2. **Algebraic, order, and submodule API**: almost-everywhere congruence and monotonicity, homogeneity, Minkowski triangle inequality (`1 ≤ p, q`), secondary exponent monotonicity (`0 < q₀ ≤ q₁`), the membership predicate `MeasureTheory.MemHomHerzMorrey`, and the submodule `MeasureTheory.homHerzMorreySubmodule`.
3. **Scale coincidences and Morrey embedding**: the $\lambda = 0$ coincidence $M\dot{K}_{p, q}^{\alpha, 0} = \dot{K}_p^{\alpha, q}$, the $\alpha = 0, p = q$ Morrey embedding $\mathcal{M}^{p, p\lambda} \hookrightarrow M\dot{K}_{p, p}^{0, \lambda}$, and the constant-function witness separating $M\dot{K}_{1, 1}^{0, 1}(\mathbb{R})$ from $\dot{K}_1^{0, 1}(\mathbb{R})$.
4. **Fractional maximal and Riesz potential boundedness**: Hardy–Littlewood–Sobolev boundedness of `MeasureTheory.fractionalMaximalFunction` and `TauCeti.rieszPotential` on homogeneous Herz and homogeneous Herz–Morrey spaces.

**Main declarations**

- `MeasureTheory.eHomHerzMorreyTruncNorm`, `MeasureTheory.eHomHerzMorreyNorm`, `MeasureTheory.MemHomHerzMorrey`, `MeasureTheory.homHerzMorreySubmodule`: truncated and full homogeneous Herz–Morrey extended quasi-seminorms, membership predicate, and submodule.
- `MeasureTheory.eFamLpNorm_iic_shift`, `MeasureTheory.eFamLpNorm_iic_shifted_shell_le`: translation reindexing on `Set.Iic k₀` and shifted-shell upper bound.
- `MeasureTheory.eHomHerzMorreyNorm_zero_morrey_eq_eHomHerzNorm`, `MeasureTheory.memHomHerzMorrey_zero_morrey_iff_memHomHerz`, `MeasureTheory.eHomHerzMorreyNorm_zero_weight_le_eMorreySeminorm`, `MeasureTheory.eHomHerzMorreyNorm_zero_weight_div_le_eMorreySeminorm`, `MeasureTheory.MemMorrey.memHomHerzMorrey`, `MeasureTheory.MemMorrey.memHomHerzMorrey_div`, `MeasureTheory.exists_memHomHerzMorrey_and_not_memHomHerz_volume`: scale coincidences, Morrey embedding, and separating witness.
- `MeasureTheory.exists_eHomHerzNorm_fractionalMaximalFunction_le`, `MeasureTheory.MemHomHerz.fractionalMaximalFunction`, `MeasureTheory.exists_eHomHerzMorreyNorm_rieszPotential_le`, `MeasureTheory.exists_eHomHerzMorreyNorm_fractionalMaximalFunction_le`, `MeasureTheory.MemHomHerzMorrey.rieszPotential`, `MeasureTheory.MemHomHerzMorrey.fractionalMaximalFunction`: fractional maximal and Riesz potential boundedness on homogeneous Herz and Herz–Morrey spaces.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for homogeneous Herz-Morrey spaces and fractional integral boundedness. (45 declarations; Johnson 1973; Lu & Yang 1996)

**Sources**: [Johnson 1973](https://doi.org/10.1112/plms/s3-27.2.290), *Temperatures, Riesz Potentials, and the Lipschitz Spaces of Herz*; [Lu & Yang 1996](https://doi.org/10.4153/cjm-1996-020-4), *Hardy-Littlewood-Sobolev Theorems of Fractional Integration on Herz-Type Spaces and its Applications*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*


### Herz Space Interpolation, Flett Continuous-Scale Equivalence, and Discrete Young Inequality

`PaperLib.Analysis.HerzSpace.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Interpolation.lean) · 17 public theorems · 2 definitions · 1,181 lines

Flags: 1 formalization caveat

This module continues `PaperLib.Analysis.HerzSpace.Basic` with three main results:

1. **Hölder log-convexity interpolation** for homogeneous and inhomogeneous Herz quasi-seminorms and membership predicates across all $0 < p_0, p_1, q_0, q_1 \le \infty$ and $\theta \in [0, 1]$.
2. **Flett continuous-scale Herz quasi-seminorms** against the multiplicative Haar measure `dt / t` (`TauCeti.multHaar`), with two-sided equivalence to the dyadic Herz quasi-seminorms for all $0 < p, q \le \infty$ and $\alpha \in \mathbb{R}$, together with the boundary counterexample showing that replacing `Ioi (1 / 2)` by `Ioi 1` (while keeping `herzBall E 0`) breaks two-sided equivalence.
3. **Discrete geometric convolution boundedness** on $\ell^q(\mathbb{Z})$ for all $0 < a < 1$ and $0 < q \le \infty$, both in `ℝ≥0∞` (`eSeqLpNorm`) and in Mathlib's `lp` spaces.

**Main declarations**

- `MeasureTheory.eHomHerzNorm_le_rpow_mul_rpow`, `MeasureTheory.eInhomHerzShellNorm_le_rpow_mul_rpow`, `MeasureTheory.eInhomHerzNorm_le_rpow_mul_rpow`, `MeasureTheory.MemHomHerz.interpolate`, `MeasureTheory.MemInhomHerz.interpolate`: Hölder log-convexity interpolation.
- `MeasureTheory.eHomHerzContNorm`, `MeasureTheory.eInhomHerzContNorm`, `MeasureTheory.exists_eHomHerzContNorm_equiv`, `MeasureTheory.exists_eInhomHerzContNorm_equiv`, `MeasureTheory.not_exists_eInhomHerzNorm_le_mul_Ioi_one`: Flett continuous-scale Herz quasi-seminorms, two-sided equivalence with dyadic Herz quasi-seminorms, and boundary sensitivity refutation.
- `MeasureTheory.eSeqLpNorm_geom_conv_le`, `MeasureTheory.exists_eSeqLpNorm_geom_conv_le`, `MeasureTheory.exists_memℓp_geom_conv_le`: discrete geometric convolution boundedness on $\ell^q(\mathbb{Z})$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Herz space interpolation, continuous-scale Flett equivalence, and discrete Young bounds. (16 declarations; Hernández & Yang 1999; Hernández & Yang 1998)

**Sources**: [Hernández & Yang 1999](https://doi.org/10.1002/mana.3212050104), *Interpolation of Herz Spaces and Applications*; [Hernández & Yang 1998](https://doi.org/10.1215/ijm/1255985461), *Interpolation of Herz-type Hardy spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*


### Local Integrability in Herz Spaces

`PaperLib.Analysis.HerzSpace.LocalIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/LocalIntegration.lean) · 13 public theorems · 1 definitions · 1,230 lines

This module establishes the sharp local integrability theory for homogeneous and inhomogeneous dyadic Herz spaces on a subset `Ω` of a finite-dimensional real normed space `E` equipped with an additive Haar measure `μ`:

1. **Parameter criterion (`HerzLocIntegrableCond`)**: `α < n * (1 - 1 / p.toReal)` or `α = n * (1 - 1 / p.toReal) ∧ q = 1`, handling `p = (∞ : ℝ≥0∞)` via `p.toReal = 0`.
2. **Inhomogeneous local integrability**: unconditionally for every dimension, `α : ℝ`, `1 ≤ p ≤ ∞`, and `0 < q ≤ ∞`, every compact `K ⊆ Ω` satisfies `∫⁻ x in K, ‖f x‖ₑ ∂μ ≤ C * eInhomHerzNorm`, whence `MemInhomHerz (μ.restrict Ω) α p q f → LocallyIntegrableOn f Ω μ` for open `Ω`.
3. **Homogeneous local integrability (`iff`)**: when `1 ≤ Module.finrank ℝ E`, `IsOpen Ω`, `(0 : E) ∈ Ω`, `Nontrivial F`, `1 ≤ p ≤ ∞`, and `1 ≤ q ≤ ∞`, `(∀ f, MemHomHerz (μ.restrict Ω) α p q f → LocallyIntegrableOn f Ω μ) ↔` `HerzLocIntegrableCond (Module.finrank ℝ E) α p q`. Away from the origin (`(0 : E) ∉ Ω`), local integrability holds unconditionally.
4. **Dimension-`0` erratum (`not_exists_setLIntegral_le_mul_eHomHerzNorm_of_subsingleton`)**: when `Subsingleton E`, every homogeneous shell is empty so `eHomHerzNorm` vanishes identically and no quantitative `L¹(K)` bound holds on any nonempty compact `K ⊆ Ω`.

**Main declarations**

- `MeasureTheory.HerzLocIntegrableCond`: local integrability parameter condition.
- `MeasureTheory.setLIntegral_le_mul_eInhomHerzNorm`, `MeasureTheory.MemInhomHerz.locallyIntegrableOn`, `MeasureTheory.MemInhomHerz.locallyIntegrable`: unconditional inhomogeneous local integrability.
- `MeasureTheory.setLIntegral_le_mul_eHomHerzNorm`, `MeasureTheory.MemHomHerz.locallyIntegrableOn`, `MeasureTheory.MemHomHerz.locallyIntegrable`, `MeasureTheory.MemHomHerz.locallyIntegrableOn_of_notMem`, `MeasureTheory.forall_memHomHerz_imp_locallyIntegrableOn_iff`, `MeasureTheory.not_exists_setLIntegral_le_mul_eHomHerzNorm_of_subsingleton`, `MeasureTheory.exists_memHomHerz_and_locallyIntegrableOn_volume`: homogeneous local integrability characterization, `n = 0` erratum witness, and `[Nontrivial]` positive witness.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for local integrability criteria for homogeneous and inhomogeneous dyadic Herz spaces. (13 declarations; Li & Yang 1996; García-Cuerva & Herrero 1994)

**Sources**: [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [García-Cuerva & Herrero 1994](https://doi.org/10.1112/plms/s3-69.3.605), *A Theory of Hardy Spaces Associated to the Herz Spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Hardy–Littlewood and Cube Maximal Operators on Herz Spaces

`PaperLib.Analysis.HerzSpace.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Maximal.lean) · 39 public theorems · 1 definitions · 1,475 lines

This module develops the axis-parallel cube maximal function on `EuclideanSpace ℝ ι`, shared dyadic-shell and three-zone Herz norm estimates, and the Li–Yang / Drihem Hardy–Littlewood maximal boundedness theorems on homogeneous and inhomogeneous Herz spaces:

1. **Shared dyadic-shell and three-zone Herz machinery**: exact Haar shell measure, local `AE` strong measurability from finite Herz norm, `L¹`-on-shell Hölder bounds, and general three-zone (`eHomHerzNorm_le_of_three_zone`) and core-tail (`eInhomHerzNorm_le_of_core_tail`) reduction principles.
2. **Axis-parallel cube maximal function** `MeasureTheory.cubeMaximalFunction` on `EuclideanSpace ℝ ι`, with its supremum/measurability API and two-sided pointwise comparison against `TauCeti.maximalFunction`.
3. **Hardy–Littlewood maximal boundedness** (`thm:herz-maximal`): boundedness of `TauCeti.uncenteredMaximalFunction`, `TauCeti.maximalFunction`, and `MeasureTheory.cubeMaximalFunction` on `eHomHerzNorm`, `eInhomHerzNorm`, `MemHomHerz`, and `MemInhomHerz` for $1 < p < \infty$, $0 < q \le \infty$, and $-n/p < \alpha < n(1 - 1/p)$.

**Main declarations**

- `MeasureTheory.cubeMaximalFunction`: axis-parallel cube maximal function on `EuclideanSpace ℝ ι`, with `MeasureTheory.cubeMaximalFunction_def`, `MeasureTheory.setLAverage_le_cubeMaximalFunction`, `MeasureTheory.cubeMaximalFunction_le`, `MeasureTheory.lt_cubeMaximalFunction_iff`, `MeasureTheory.lowerSemicontinuous_cubeMaximalFunction`, `MeasureTheory.measurable_cubeMaximalFunction`, `MeasureTheory.mul_maximalFunction_le_cubeMaximalFunction`, and `MeasureTheory.cubeMaximalFunction_le_mul_maximalFunction`.
- `MeasureTheory.exists_eHomHerzNorm_uncenteredMaximalFunction_le`, `MeasureTheory.exists_eInhomHerzNorm_uncenteredMaximalFunction_le`, `MeasureTheory.exists_eHomHerzNorm_maximalFunction_le`, `MeasureTheory.exists_eInhomHerzNorm_maximalFunction_le`, `MeasureTheory.exists_eHomHerzNorm_cubeMaximalFunction_le`, `MeasureTheory.exists_eInhomHerzNorm_cubeMaximalFunction_le`: Hardy–Littlewood maximal boundedness on homogeneous and inhomogeneous Herz spaces.
- `MeasureTheory.MemHomHerz.uncenteredMaximalFunction`, `MeasureTheory.MemInhomHerz.uncenteredMaximalFunction`, `MeasureTheory.MemHomHerz.maximalFunction`, `MeasureTheory.MemInhomHerz.maximalFunction`, `MeasureTheory.MemHomHerz.cubeMaximalFunction`, `MeasureTheory.MemInhomHerz.cubeMaximalFunction`: membership preservation corollaries.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Hardy-Littlewood and cube maximal operators on dyadic Herz spaces. (39 declarations; Li & Yang 1996; Lu & Yang 1996)

**Sources**: [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [Lu & Yang 1996](https://doi.org/10.4153/cjm-1996-020-4), *Hardy-Littlewood-Sobolev Theorems of Fractional Integration on Herz-Type Spaces and its Applications*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Strong Convergence of Smooth Approximate Identities in Herz Spaces

`PaperLib.Analysis.HerzSpace.Mollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/Mollification.lean) · 7 public theorems · 0 definitions · 728 lines

This module proves the well-definedness, Herz space membership, and strong norm convergence of smooth approximate identities `herzMollifier J ε ⋆ (Ω.indicator f)` in both homogeneous and inhomogeneous dyadic Herz spaces on an arbitrary open subset `Ω` of a finite-dimensional real normed space `E` equipped with an additive Haar measure `μ`.

**Main declarations**

- `MeasureTheory.MemHomHerz.convolutionExists_mollifier`, `MeasureTheory.MemHomHerz.memHomHerz_mollifier`, `MeasureTheory.MemHomHerz.tendsto_eHomHerzNorm_mollifier_sub`: well-definedness, membership, and strong `eHomHerzNorm` convergence (`ε → 0⁺`) of `herzMollifier J ε ⋆ (Ω.indicator f)` for `1 ≤ p < ∞`, `1 ≤ q < ∞`, `-(Module.finrank ℝ E : ℝ) / p.toReal < α`, and `HerzLocIntegrableCond (Module.finrank ℝ E) α p q` (handling both `n ≥ 1` and `n = 0`).
- `MeasureTheory.MemInhomHerz.convolutionExists_mollifier`, `MeasureTheory.MemInhomHerz.memInhomHerz_mollifier`, `MeasureTheory.MemInhomHerz.tendsto_eInhomHerzNorm_mollifier_sub`: unconditional well-definedness, membership, and strong `eInhomHerzNorm` convergence (`ε → 0⁺`) of `herzMollifier J ε ⋆ (Ω.indicator f)` for all `α : ℝ`, `1 ≤ p < ∞`, and `1 ≤ q < ∞`.
- `MeasureTheory.exists_mollifier_and_memHomHerz_witness`: `[Nontrivial]` non-vacuity witness on `ℝ` exhibiting a smooth compactly supported unit mollifier and a nonzero homogeneous/inhomogeneous Herz function satisfying all hypotheses of `thm:herz-mollification`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for strong norm convergence of smooth approximate identities in Herz spaces. (7 declarations; Li & Yang 1996; García-Cuerva & Herrero 1994)

**Sources**: [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [García-Cuerva & Herrero 1994](https://doi.org/10.1112/plms/s3-69.3.605), *A Theory of Hardy Spaces Associated to the Herz Spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Mollifier Kernel and Uniform Bounds in Herz Spaces

`PaperLib.Analysis.HerzSpace.MollifierKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/MollifierKernel.lean) · 12 public theorems · 1 definitions · 1,470 lines

This module defines the `L¹`-normalized dilated mollifier `herzMollifier` and proves its fundamental support, regularity, normalization, and uniform operator norm bounds on homogeneous and inhomogeneous dyadic Herz spaces.

**Main declarations**

- `MeasureTheory.herzMollifier`, `MeasureTheory.herzMollifier_def`, `MeasureTheory.herzMollifier_apply`: `L¹`-normalized dilation `ε⁻¹ ^ finrank ℝ E * J (ε⁻¹ • x)`.
- `MeasureTheory.tsupport_herzMollifier_subset`, `MeasureTheory.HasCompactSupport.herzMollifier`, `MeasureTheory.Continuous.herzMollifier`, `MeasureTheory.ContDiff.herzMollifier`, `MeasureTheory.herzMollifier_nonneg`, `MeasureTheory.integral_herzMollifier_eq_one`, `MeasureTheory.eLpNorm_herzMollifier_one`: basic properties of `herzMollifier`.
- `MeasureTheory.eHomHerzNorm_mollifier_le`, `MeasureTheory.eInhomHerzNorm_mollifier_le`, `MeasureTheory.eInhomHerzNorm_mollifier_le_of_pos`: uniform operator bounds for convolution with `herzMollifier J ε` (`0 < ε` in the homogeneous case; `0 < ε < 1 / 4` in the inhomogeneous case), and boundedness for every `0 < ε` in the inhomogeneous case.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for L1-normalized dilated mollifier kernels and uniform Herz estimates. (12 declarations; Li & Yang 1996; García-Cuerva & Herrero 1994)

**Sources**: [Li & Yang 1996](https://doi.org/10.1215/ijm/1255986021), *Boundedness of some sublinear operators on Herz spaces*; [García-Cuerva & Herrero 1994](https://doi.org/10.1112/plms/s3-69.3.605), *A Theory of Hardy Spaces Associated to the Herz Spaces*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Li–Yang Riesz Potential Boundedness on Herz Spaces

`PaperLib.Analysis.HerzSpace.RieszPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/RieszPotential.lean) · 8 public theorems · 0 definitions · 845 lines

This module establishes the Li–Yang Hardy–Littlewood–Sobolev Riesz potential boundedness theorem (`thm:herz-riesz-potential`(i)) on homogeneous and inhomogeneous Herz spaces over a nontrivial finite-dimensional real normed space `E` equipped with an additive Haar measure `μ`:

- Boundedness of `TauCeti.rieszPotential` and its Banach-valued Bochner-integral realization `x ↦ ∫ y, ‖x - y‖ ^ (lam - finrank ℝ E) • f y ∂μ` from $\dot{K}_p^{\alpha, q_0}$ to $\dot{K}_{p^*}^{\alpha, q_1}$ and from $K_p^{\alpha, q_0}$ to $K_{p^*}^{\alpha, q_1}$ for $0 < \lambda < n$, $1 < p < n / \lambda$, $1 / p^* = 1 / p - \lambda / n$, $0 < q_0 \le q_1 \le \infty$, and $\lambda - n / p < \alpha < n - n / p$.

**Main declarations**

- `MeasureTheory.exists_eHomHerzNorm_rieszPotential_le`, `MeasureTheory.exists_eInhomHerzNorm_rieszPotential_le`, `MeasureTheory.exists_eHomHerzNorm_integral_rieszKernel_le`, `MeasureTheory.exists_eInhomHerzNorm_integral_rieszKernel_le`, `MeasureTheory.MemHomHerz.rieszPotential`, `MeasureTheory.MemInhomHerz.rieszPotential`, `MeasureTheory.MemHomHerz.integral_rieszKernel`, `MeasureTheory.MemInhomHerz.integral_rieszKernel`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Li-Yang Hardy-Littlewood-Sobolev Riesz potential boundedness on Herz spaces. (8 declarations; Lu & Yang 1996; Johnson 1973)

**Sources**: [Lu & Yang 1996](https://doi.org/10.4153/cjm-1996-020-4), *Hardy-Littlewood-Sobolev Theorems of Fractional Integration on Herz-Type Spaces and its Applications*; [Johnson 1973](https://doi.org/10.1112/plms/s3-27.2.290), *Temperatures, Riesz Potentials, and the Lipschitz Spaces of Herz*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*


### Weighted Wiener Amalgam Spaces on Pseudometric Measure Spaces

`PaperLib.Analysis.HerzSpace.WienerAmalgam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HerzSpace/WienerAmalgam.lean) · 29 public theorems · 4 definitions · 997 lines

This module defines the weighted local $L^p$-average profile, the extended weighted Wiener amalgam quasi-seminorm, the membership predicate, and the real-valued weighted amalgam quasi-seminorm on pseudometric measure spaces, and establishes their core real-variable API: zero/degenerate-exponent behavior, almost-everywhere congruence and monotonicity, scalar homogeneity, Minkowski and quasi-triangle inequalities, ball-indicator upper bounds, the weighted Wiener amalgam H\"older inequality under local $A_p$-pairing bounds, and non-vacuity witnesses on $(\mathbb{R}, dx)$.

**Main declarations**

- `MeasureTheory.weightedLocalLpAvg`: local $w$-weighted $L^p$ average on open balls $B(x, t)$: $x \mapsto \nu_w(B(x, t))^{-1/p} \lVert f \rVert_{L^p(B(x, t), \nu_w)}$ with $\nu_w = w\,d\mu$.
- `MeasureTheory.eWeightedAmalgamNorm`: extended weighted Wiener amalgam quasi-seminorm $\lVert f \rVert_{W(L^p(w), L^q(v))_t} = \lVert \text{local avg} \rVert_{L^q(v\,d\mu)}$.
- `MeasureTheory.MemWeightedAmalgam`, `MeasureTheory.weightedAmalgamNorm`: membership predicate and finite real-valued weighted amalgam quasi-seminorm.
- `MeasureTheory.eWeightedAmalgamNorm_add_le`, `MeasureTheory.eWeightedAmalgamNorm_add_le'`: Minkowski triangle inequality ($1 \le p, q$) and general quasi-triangle inequality.
- `MeasureTheory.eWeightedAmalgamNorm_indicator_ball_le`, `MeasureTheory.eWeightedAmalgamNorm_indicator_ball_le_rpow`: upper bounds on ball indicators.
- `MeasureTheory.lintegral_mul_le_eWeightedAmalgamNorm`: weighted Wiener amalgam H\"older inequality on constant-ball-measure pseudometric spaces under a local $A_p$ pairing condition.
- `MeasureTheory.exists_memWeightedAmalgam_and_not_memWeightedAmalgam`: non-vacuity and non-triviality witness on $(\mathbb{R}, dx)$ with unit weights.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for weighted Wiener amalgam spaces on pseudometric measure spaces. (29 declarations; Feichtinger & Weisz 2006; Cordero & Nicola 2007; Cordero & Nicola 2007)

**Sources**: [Feichtinger & Weisz 2006](https://doi.org/10.1017/s0305004106009273), *Wiener amalgams and pointwise summability of Fourier transforms and Fourier series*; [Cordero & Nicola 2007](https://doi.org/10.1016/j.jfa.2007.09.015), *Metaplectic representation on Wiener amalgam spaces and applications to the Schrödinger equation*; [Cordero & Nicola 2007](https://doi.org/10.1002/mana.200610585), *Strichartz estimates in Wiener amalgam spaces for the Schrödinger equation*; [Li, Yang & Huang 2022](https://doi.org/10.1007/978-981-19-6788-7), *Real-Variable Theory of Hardy Spaces Associated with Generalized Herz Spaces of Rafeiro and Samko*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


