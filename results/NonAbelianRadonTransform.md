# Non Abelian Radon Transform

Area `PaperLib.Analysis.NonAbelianRadonTransform` of DeepMind's PaperLib: 3 modules, 143 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EskinUniqueness` | 7 | Eskin's Non-Abelian Radon Uniqueness Theorem and Matrix-Attenuated X-Ray Injectivity |
| `GaugeEquivalence` | 40 | Planar Gauge Equivalence, Rigidity, and Abelian Uniqueness for Non-Abelian Radon Transforms |
| `RayTransport` | 96 | Matrix Ray Transport and the Non-Abelian Radon Transform |

### Eskin's Non-Abelian Radon Uniqueness Theorem and Matrix-Attenuated X-Ray Injectivity

`PaperLib.Analysis.NonAbelianRadonTransform.EskinUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonAbelianRadonTransform/EskinUniqueness.lean) · 7 public theorems · 0 definitions · 433 lines

Flags: **1 megatheorem** (stated, not proved) · 7 results depend on megatheorems

Establishes Eskin's planar non-Abelian Radon uniqueness theorem as a canonical missing-pillar megatheorem across all matrix ranks $n \in \mathbb{N}$, together with its unconditional `@[megatheorem_corollary]` consequences: scattering characterization of planar gauge equivalence, global pointwise uniqueness for pure-Higgs matrix potentials, and injectivity of the planar matrix-attenuated X-ray transform via $(n + 1) \times (n + 1)$ block upper-triangular reduction.

**Megatheorems (literature results taken as axioms)**

- `eskin_planar_nonAbelianRadonTransform_gaugeUnique` — Eskin's Planar Non-Abelian Radon Transform Uniqueness Theorem [Paternain, Salo & Uhlmann 2012; Novikov 2002; Finch & Uhlmann 2001]

**Main declarations**

- `MeasureTheory.eskin_planar_nonAbelianRadonTransform_gaugeUnique`
- `MeasureTheory.planarNonAbelianRadonTransform_eq_iff_isPlanarGaugeEquivalent`, `MeasureTheory.planarNonAbelianRadonTransform_sphere_eq_iff_isPlanarGaugeEquivalent`
- `MeasureTheory.eq_of_planarNonAbelianRadonTransform_zero_zero_eq`, `MeasureTheory.planarNonAbelianRadonTransform_zero_zero_eq_iff`
- `MeasureTheory.eq_of_planarMatrixAttenuatedRayIntegral_eq`, `MeasureTheory.eq_zero_of_planarMatrixAttenuatedRayIntegral_eq_zero`, `MeasureTheory.eq_zero_of_planarMatrixAttenuatedRayIntegral_euclidean_eq_zero`

**Literature-linked results**

- *theorem, exact match* — States Eskin's planar non-Abelian Radon uniqueness theorem asserting that smooth compactly supported connection-plus-Higgs triples with identical scattering data on oriented lines are intertwined by a smooth compactly trivialized gauge transformation. (1 declaration; Paternain, Salo & Uhlmann 2012; Novikov 2002; Finch & Uhlmann 2001)
- *theorem, close match* — Characterizes planar gauge equivalence of smooth compactly supported connection-plus-Higgs triples by equality of their non-Abelian Radon transforms. (1 declaration; Paternain, Salo & Uhlmann 2012; Novikov 2002)
- *theorem, close match* — Formulates the necessary and sufficient scattering characterization of planar gauge equivalence over the unit circle subtype. (1 declaration; Paternain, Salo & Uhlmann 2012; Novikov 2002)
- *theorem, close match* — Deduces global pointwise uniqueness for smooth compactly supported pure-Higgs matrix potentials from Eskin's gauge uniqueness theorem. (1 declaration; Paternain, Salo & Uhlmann 2012; Novikov 2002)
- *theorem, close match* — Establishes that two smooth compactly supported pure-Higgs matrix potentials have equal planar non-Abelian Radon transforms if and only if they are equal. (1 declaration; Paternain, Salo & Uhlmann 2012; Novikov 2002)
- *theorem, close match* — Proves injectivity of the planar matrix-attenuated X-ray transform via block upper-triangular reduction to Eskin's non-Abelian Radon uniqueness theorem. (1 declaration; Paternain, Salo & Uhlmann 2012; Salo & Uhlmann 2011)
- *theorem, close match* — Deduces triviality of the kernel of the planar matrix-attenuated X-ray transform on smooth compactly supported vector sources. (1 declaration; Paternain, Salo & Uhlmann 2012; Salo & Uhlmann 2011)
- *theorem, close match* — Transfers kernel injectivity of the planar matrix-attenuated X-ray transform to Euclidean-space-valued smooth compactly supported vector fields. (1 declaration; Paternain, Salo & Uhlmann 2012; Salo & Uhlmann 2011)

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00039-012-0183-6), *The attenuated ray transform for connections and Higgs fields*; [Novikov 2002](https://doi.org/10.1017/s1474748002000166), *On determination of a gauge field on R^d from its non-Abelian Radon transform along oriented straight lines*; [Finch & Uhlmann 2001](https://doi.org/10.1088/0266-5611/17/4/308), *The x-ray transform for a non-Abelian connection in two dimensions*; [Salo & Uhlmann 2011](https://doi.org/10.4310/jdg/1317758872), *The Attenuated Ray Transform on Simple Surfaces*


### Planar Gauge Equivalence, Rigidity, and Abelian Uniqueness for Non-Abelian Radon Transforms

`PaperLib.Analysis.NonAbelianRadonTransform.GaugeEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonAbelianRadonTransform/GaugeEquivalence.lean) · 40 public theorems · 4 definitions · 1,288 lines

Develops smooth compactly trivialized $\mathrm{GL}_n(\mathbb{R})$ planar gauge transformations `MeasureTheory.IsIntertwiningPlanarGauge` and planar gauge equivalence `MeasureTheory.IsPlanarGaugeEquivalent` on connection-plus-Higgs triples $(A_1, A_2, A_0)$ on $\mathbb{R}^2$. Establishes equivalence-relation laws, directional gauge covariance, incoming ray intertwining $\Sigma_B(x, \xi) = g(x)\,\Sigma_A(x, \xi)$, scattering invariance $S(B)(x, \xi) = S(A)(x, \xi)$, uniqueness of intertwining gauge transformations, exterior support shrinking to the connection support, pure-Higgs rigidity $A_0 = B_0$, and unconditional planar gauge uniqueness in ranks $n = 0$ and $n = 1$ ($n \le 1$) via $\xi \leftrightarrow -\xi$ parity separation, Fourier-slice inversion, and horizontal Poincaré line integration.

**Main declarations**

- `MeasureTheory.IsIntertwiningPlanarGauge`, `MeasureTheory.IsPlanarGaugeEquivalent`, `MeasureTheory.IsIntertwiningPlanarGauge.planarConnectionHiggsPotential_eq`, `MeasureTheory.IsIntertwiningPlanarGauge.planarConnectionHiggsPotential_mul_eq`.
- `MeasureTheory.isIntertwiningPlanarGauge_one`, `MeasureTheory.IsPlanarGaugeEquivalent.refl`, `MeasureTheory.IsIntertwiningPlanarGauge.symm`, `MeasureTheory.IsPlanarGaugeEquivalent.symm`, `MeasureTheory.IsIntertwiningPlanarGauge.trans`, `MeasureTheory.IsPlanarGaugeEquivalent.trans`, `MeasureTheory.IsIntertwiningPlanarGauge.contDiff_of_contDiff`, `MeasureTheory.IsIntertwiningPlanarGauge.continuous_of_continuous`, `MeasureTheory.IsIntertwiningPlanarGauge.hasCompactSupport_of_hasCompactSupport`.
- `MeasureTheory.IsIntertwiningPlanarGauge.planarRayFundamentalMatrix_eq`, `MeasureTheory.IsIntertwiningPlanarGauge.planarNonAbelianRadonTransform_eq`, `MeasureTheory.IsPlanarGaugeEquivalent.planarNonAbelianRadonTransform_eq`, `MeasureTheory.IsIntertwiningPlanarGauge.eq_planarRayFundamentalMatrix_mul_inv`, `MeasureTheory.IsIntertwiningPlanarGauge.eq_of_continuous_of_hasCompactSupport`.
- `MeasureTheory.IsIntertwiningPlanarGauge.eq_one_of_norm_ge`, `MeasureTheory.IsIntertwiningPlanarGauge.fderiv_eq_zero_of_zero_zero`, `MeasureTheory.IsIntertwiningPlanarGauge.eq_one_of_zero_zero`, `MeasureTheory.IsIntertwiningPlanarGauge.higgs_eq_of_zero_zero`, `MeasureTheory.isPlanarGaugeEquivalent_zero_zero_iff`.
- `MeasureTheory.isPlanarGaugeEquivalent_zero`, `MeasureTheory.isPlanarGaugeEquivalent_one_of_planarNonAbelianRadonTransform_eq`, `MeasureTheory.isPlanarGaugeEquivalent_of_le_one`, `MeasureTheory.isPlanarGaugeEquivalent_iff_of_le_one`.

**Literature-linked results**

- *theorem, close match* — Proves that planar gauge equivalence is an equivalence relation preserving the non-Abelian Radon transform, establishes gauge rigidity for pure-Higgs potentials, and proves rank-one abelian gauge equivalence directly. (40 declarations; Paternain, Salo & Uhlmann 2012; Novikov 2002; Paternain, Salo & Uhlmann 2013)

**Sources**: [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00039-012-0183-6), *The attenuated ray transform for connections and Higgs fields*; [Novikov 2002](https://doi.org/10.1017/s1474748002000166), *On determination of a gauge field on R^d from its non-Abelian Radon transform along oriented straight lines*; [Finch & Uhlmann 2001](https://doi.org/10.1088/0266-5611/17/4/308), *The x-ray transform for a non-Abelian connection in two dimensions*; [Paternain, Salo & Uhlmann 2013](https://doi.org/10.1093/imrn/rnt228), *On the Range of the Attenuated Ray Transform for Unitary Connections*


### Matrix Ray Transport and the Non-Abelian Radon Transform

`PaperLib.Analysis.NonAbelianRadonTransform.RayTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonAbelianRadonTransform/RayTransport.lean) · 96 public theorems · 16 definitions · 1,317 lines

Flags: 3 formalization caveats

Develops the two-parameter matrix ray propagator `MeasureTheory.rayPropagator`, incoming ray fundamental matrix `MeasureTheory.rayFundamentalMatrix`, and non-Abelian Radon transform `MeasureTheory.nonAbelianRadonTransform` for real $n \times n$ matrix potentials along oriented rays $s \mapsto x + s\xi$ in a real normed space $E$, with connection-plus-Higgs, planar, pure-Higgs, and $(n + 1) \times (n + 1)$ block upper-triangular specializations.

**Main declarations**

- `MeasureTheory.rayPropagator`, `MeasureTheory.HasRayFundamentalMatrix`, `MeasureTheory.rayFundamentalMatrix`, `MeasureTheory.HasNonAbelianRadonTransform`, `MeasureTheory.nonAbelianRadonTransform`, `MeasureTheory.connectionHiggsPotential`, `MeasureTheory.planarConnectionHiggsPotential`, `MeasureTheory.planarRayFundamentalMatrix`, `MeasureTheory.planarNonAbelianRadonTransform`, `MeasureTheory.pureHiggsPotential`.
- `MeasureTheory.hasDerivAt_rayPropagator`, `MeasureTheory.rayPropagator_eq_one_add_integral`, `MeasureTheory.norm_rayPropagator_le_exp`, `MeasureTheory.eq_of_matrix_ode_ivp`, `MeasureTheory.eqOn_Icc_of_matrix_ode_ivp`, `MeasureTheory.rayPropagator_mul`, `MeasureTheory.rayPropagator_inv`, `MeasureTheory.rayPropagator_shift`, `MeasureTheory.rayPropagator_eq_exp_of_smul_on_uIcc`, `MeasureTheory.rayFundamentalMatrix_shift_eq_rayPropagator`, `MeasureTheory.nonAbelianRadonTransform_eq_rayPropagator`, `MeasureTheory.eq_rayFundamentalMatrix_of_ode_tendsto_atBot`, `MeasureTheory.hasNonAbelianRadonTransform_shift_and_eq`, `MeasureTheory.nonAbelianRadonTransform_duhamel`, `MeasureTheory.norm_nonAbelianRadonTransform_duhamel_remainder_le`.
- `MeasureTheory.rayPropagator_mem_specialOrthogonalGroup`, `MeasureTheory.rayFundamentalMatrix_mem_specialOrthogonalGroup`, `MeasureTheory.nonAbelianRadonTransform_mem_specialOrthogonalGroup`, `MeasureTheory.blockUpperTriangularMatrix`, `MeasureTheory.blockUpperPotential`, `MeasureTheory.matrixAttenuatedRayIntegral`, `MeasureTheory.planarMatrixAttenuatedRayIntegral`, `MeasureTheory.rayFundamentalMatrix_blockUpperPotential_shift`, `MeasureTheory.nonAbelianRadonTransform_blockUpperPotential`.

**Literature-linked results**

- *theorem, close match* — Proves ODE uniqueness, cocycle identities, compact-support ray stabilization, Duhamel perturbation bounds, orthogonal-group preservation for skew potentials, and block upper-triangular scattering formulas. (96 declarations; Novikov 2002; Paternain, Salo & Uhlmann 2012; Finch & Uhlmann 2001)

**Sources**: [Helgason 1980](https://doi.org/10.1007/978-1-4757-1463-0), *The Radon Transform*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Novikov 2002](https://doi.org/10.1017/s1474748002000166), *On determination of a gauge field on R^d from its non-Abelian Radon transform along oriented straight lines*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00039-012-0183-6), *The attenuated ray transform for connections and Higgs fields*; [Salo & Uhlmann 2011](https://doi.org/10.4310/jdg/1317758872), *The Attenuated Ray Transform on Simple Surfaces*; [Finch & Uhlmann 2001](https://doi.org/10.1088/0266-5611/17/4/308), *The x-ray transform for a non-Abelian connection in two dimensions*


