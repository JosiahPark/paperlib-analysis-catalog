# Long Range Quantum Dynamics

Area `PaperLib.Analysis.LongRangeQuantumDynamics` of DeepMind's PaperLib: 11 modules, 216 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 69 | Multidimensional Long-Range Lattice Operators, Elementary Regions, and Restricted Resolvents |
| `CartanSublevel` | 10 | One-Dimensional and Multivariable Holomorphic Cartan Sublevel Measure Bounds |
| `CombesThomas` | 24 | Combes–Thomas Decay, Bad-Free Annulus Stepping, and Riesz Contour Representation |
| `Moments` | 18 | Schrödinger Exponential Bridge, Position Moments, and Unconditional Ballistic Bounds |
| `MultiscaleLDT` | 2 | Multiscale Schur–Cartan Induction for 1D Dynamically-Defined Complexified LDT |
| `MultiscaleLDTCube` | 14 | Cube Covering, Torus-Orbit Volume, Single-Scale Semialgebraic Reduction, and Weighted Perturbation |
| `MultiscaleLDTStep` | 12 | Single-Cube Holomorphic Schur–Cartan Multiscale LDT Step (1D) |
| `MultiscaleLDTThresholds` | 5 | Asymptotic Scale Thresholds for Multiscale Schur–Cartan Large Deviation Estimates |
| `SchurCartanStep` | 26 | Good-Union Decomposition, Schur Complements, Conjugated Cramer Bounds, and Base-Case CT |
| `SemialgebraicLDT` | 29 | Real-Analytic Periodic Functions, Complexified LDT, and Semialgebraic Bad-Set Reduction |
| `SublinearTransport` | 7 | Sublinear Bad-Shift Counts and Logarithmic Quantum Transport |

### Multidimensional Long-Range Lattice Operators, Elementary Regions, and Restricted Resolvents

`PaperLib.Analysis.LongRangeQuantumDynamics.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/Basic.lean) · 69 public theorems · 21 definitions · 1,327 lines

Flags: 3 formalization caveats

Foundations (under standard Lean axioms) for bounded self-adjoint multidimensional long-range lattice Hamiltonians $H = A + V$ on $\ell^2(\mathbb{Z}^d; \mathbb{C})$ (`lp (fun _ : Fin d → ℤ ↦ ℂ) 2`), elementary regions $\mathcal{E}_N^0$ and $\mathcal{E}_N$, restricted Green's functions $G_\Lambda(z)$, the geometric resolvent (Poisson) identity, and strongly good regions $\mathrm{SG}_N$.

**Main declarations**

- **Lattice summability & long-range kernels**: `summable_exp_neg_mul_norm`, `summable_norm_pow_mul_exp_neg_mul_norm`, `IsLongRangeKernel`, `IsTranslationInvariantKernel`, `HasSchurBound`, `longRangeHoppingOp`, `potentialOp`, `longRangeOp`, and their norm, self-adjointness, and spectral-enclosure APIs.
- **Elementary regions**: `CornerCut`, `latticeBox`, `cornerSet`, `centeredElementaryRegions`, `elementaryRegions`, `zero_mem_of_mem_centeredElementaryRegions`, `subset_latticeBox_of_mem_centeredElementaryRegions`, `card_centeredElementaryRegions_le`, `mem_translate_self_of_mem_centeredElementaryRegions`.
- **Restricted resolvents, Poisson identity & strongly good regions**: `latticeSubspaceIncl`, `latticeRestriction`, `restrictedOp`, `greenOp`, `greenEntry`, `norm_greenOp_le`, `norm_greenEntry_le_norm_greenOp`, `latticeRestriction_saResolvent_longRangeOp_eq`, `norm_latticeRestriction_saResolvent_longRangeOp_le`, `saResolvent_longRangeOp_apply_eq_sum_greenEntry`, `IsStronglyGoodRegion`, `badShiftFinset`, and `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Schur boundedness of exponentially decaying kernels, self-adjointness of long-range lattice Hamiltonians, combinatorial bounds on elementary regions, and the geometric resolvent Poisson identity. (69 declarations; Combes & Thomas 1973; Bourgain & Goldstein 2000; Bourgain, Goldstein & Schlag 2002)

**Sources**: [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Combes & Thomas 1973](https://doi.org/10.1007/bf01646473), *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*


### One-Dimensional and Multivariable Holomorphic Cartan Sublevel Measure Bounds

`PaperLib.Analysis.LongRangeQuantumDynamics.CartanSublevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/CartanSublevel.lean) · 10 public theorems · 5 definitions · 1,470 lines

standard Lean axioms Lebesgue measure bounds for sublevel sets of one-dimensional and multivariable separately holomorphic functions via quantile node separation, Lagrange interpolation, iterated `dslope` division, and the Maximum Modulus Principle, together with uniform sublevel measure bounds for non-constant periodic holomorphic functions on a strip.

**Main declarations**

- `MeasureTheory.exists_separated_points_in_measurableSet`
- `Complex.volume_sublevel_holomorphic_one_dim_le`, `Complex.volume_sublevel_holomorphic_one_dim_shifted_le`
- `Complex.volume_sublevel_holomorphic_pi_le`, `Complex.volume_sublevel_holomorphic_pi_shifted_le`
- `Complex.exists_sublevel_bound_of_nonconstant_periodic_holomorphic`, `Complex.exists_sublevel_measure_le_of_nonconstant_periodic_holomorphic`
- `Complex.cartan_one_dim_identity_witness`, `Complex.periodic_cosine_fin_two_sublevel_witness`, `Complex.constant_periodic_sublevel_counterexample`

**Literature-linked results**

- *theorem, close match* — Establishes one-dimensional and multivariable Lebesgue sublevel-set measure bounds for separately holomorphic and periodic holomorphic functions via Lagrange interpolation and the maximum modulus principle. (10 declarations; Bourgain & Goldstein 2000; Bourgain, Goldstein & Schlag 2002; Jitomirskaya, Liu & Shi 2020)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*


### Combes–Thomas Decay, Bad-Free Annulus Stepping, and Riesz Contour Representation

`PaperLib.Analysis.LongRangeQuantumDynamics.CombesThomas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/CombesThomas.lean) · 24 public theorems · 2 definitions · 1,398 lines

Under standard Lean axioms, resolvent and contour-integral toolkit for bounded self-adjoint long-range lattice Hamiltonians $H = A + V$ on $\ell^2(\mathbb{Z}^d; \mathbb{C})$:

1. **Combes–Thomas exponential resolvent decay**: resolvent functional-calculus representation, spectral-distance norm guards, and uniform exponential off-diagonal decay of $(H - z)^{-1}$ via bounded exponential conjugation and Neumann series.
2. **Bad-free radial annulus and weighted Poisson stepping**: 1D pigeonhole on radii of $\mathcal{B}_{N, N_1}$ combined with weighted geometric resolvent stepping and outer-region cutting to deduce stretched-exponential $\ell^2$-tail decay of $(H - (E \pm i \varepsilon))^{-1} \varphi$ from a sublinear bad-shift bound.
3. **Riesz rectangular contour representation**: representation of $e^{-i T H} \varphi$ via the resolvent contour integral over $[-K, K] \times [-\varepsilon, \varepsilon]$.

**Main declarations**

- **Shared lattice, Schur, and asymptotic helpers**: `summable_lp_norm_sq`, `tsum_lp_norm_sq`, `tsum_subtype_mono`, `tsum_subtype_le_univ`, `card_latticeBox_real`, `card_latticeBox_le_three_pow`, `hasSchurBound_of_radial_le`, `tendsto_rpow_mul_exp_neg_zero`.
- **Resolvent guards & Combes–Thomas decay**: `sub_mul_saResolvent_of_notMem_spectrum`, `saResolvent_eq_cfc_of_notMem_spectrum`, `notMem_spectrum_and_norm_saResolvent_le_one_of_im_ge_one`, `notMem_spectrum_and_norm_saResolvent_le_one_of_re_ge`, `exists_combesThomas_bound_longRangeOp`, `combesThomas_tail_sum_sq_le`.
- **Bad-free annulus & resolvent tail bound**: `isStronglyGoodRegion_star_iff`, `badShiftFinset_star_eq`, `exists_badFree_radial_interval`, `exists_resolvent_tail_bound_of_sublinear_badShift_uniform`, `exists_resolvent_tail_bound_of_sublinear_badShift`.
- **Riesz rectangular contour & witnesses**: `continuous_saResolvent_comp`, `schrodingerGroup_eq_rieszContour_op`, `schrodingerGroup_eq_rieszContour`, `schrodingerGroup_rieszContour_witness_zero`, `badShiftFinset_zero_im_one_empty`.

**Literature-linked results**

- *theorem, close match* — Proves Combes-Thomas exponential off-diagonal resolvent decay for long-range lattice Hamiltonians, stretched-exponential tail bounds across bad-free radial annuli, and the rectangular Riesz contour integral representation of the unitary Schrodinger group. (24 declarations; Combes & Thomas 1973; Bourgain & Goldstein 2000; Liu 2022)

**Sources**: [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Combes & Thomas 1973](https://doi.org/10.1007/bf01646473), *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*


### Schrödinger Exponential Bridge, Position Moments, and Unconditional Ballistic Bounds

`PaperLib.Analysis.LongRangeQuantumDynamics.Moments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/Moments.lean) · 18 public theorems · 2 definitions · 866 lines

Flags: 1 formalization caveat

Under standard Lean axioms, dynamical moment theory for bounded self-adjoint multidimensional long-range lattice Hamiltonians $H = A + V$ on $\ell^2(\mathbb{Z}^d; \mathbb{C})$:

1. **Schrödinger exponential bridge & differentiation**: identification of the Borel-PVM unitary Schrödinger group `T.schrodingerGroup hT t` with the Banach-algebra exponential `NormedSpace.exp ((-i * t) • T)` and its strong time derivative `-i • T (T.schrodingerGroup hT t ψ)`.
2. **Spatial position moments & Laplace time-averages**: `positionMoment` $\langle |X|^p \rangle_\varphi(t)$ and `timeAvgPositionMoment` $\langle\langle |X|^p \rangle\rangle_\varphi(T)$, together with unconditional summability, continuity in time, Laplace integrability on $(0, \infty)$ for every $T > 0$, and the unconditional ballistic upper bound $\langle |X|^p \rangle_\varphi(t) \le C_{\mathrm{ball}} (1 + |t|)^p$.

**Main declarations**

- **Schrödinger exponential bridge**: `ContinuousLinearMap.schrodingerGroup_eq_exp`, `ContinuousLinearMap.hasDerivAt_schrodingerGroup`.
- **Position moments & Laplace time-averages**: `positionMoment`, `positionMoment_def`, `positionMoment_zero_state`, `positionMoment_at_zero`, `positionMoment_nonneg`, `timeAvgPositionMoment`, `timeAvgPositionMoment_def`, `timeAvgPositionMoment_zero_state`, `timeAvgPositionMoment_nonneg`.
- **Summability, ballistic bound, continuity & integrability**: `summable_positionMoment_of_longRangeOp`, `exists_ballistic_bound_positionMoment_uniform`, `exists_ballistic_bound_positionMoment`, `continuous_positionMoment_of_longRangeOp`, `integrableOn_timeAvgPositionMoment_of_longRangeOp`, and `[Nontrivial]` zero and positive witnesses (`positionMoment_zero_single_zero`, `timeAvgPositionMoment_zero_single_zero`, `positionMoment_zero_single_one`, `timeAvgPositionMoment_zero_single_one`).

**Literature-linked results**

- *theorem, close match* — Identifies the Borel spectral Schrodinger group with the Banach-algebra exponential and proves unconditional moment summability, continuity, Laplace integrability, and ballistic upper bounds for long-range lattice Hamiltonians. (18 declarations; Combes & Thomas 1973; Jitomirskaya, Liu & Shi 2020; Liu 2022)

**Sources**: [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Combes & Thomas 1973](https://doi.org/10.1007/bf01646473), *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*


### Multiscale Schur–Cartan Induction for 1D Dynamically-Defined Complexified LDT

`PaperLib.Analysis.LongRangeQuantumDynamics.MultiscaleLDT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/MultiscaleLDT.lean) · 2 public theorems · 0 definitions · 1,331 lines

Multiscale large deviation theorem (LDT) engine (proved under standard Lean axioms) for 1D long-range lattice Hamiltonians $H_x = A + v(f(\cdot, x))$ driven by a measure-preserving, separately holomorphic, polynomially Lipschitz torus dynamical system with uniform polynomial approximation and sublinear semialgebraic visiting bounds.

**Main declarations**

- **Flagship 1D multiscale complexified LDT**: `exists_multiscale_complexLDT_of_sublinear_and_base`.
- **Non-vacuity witness**: `exists_multiscale_complexLDT_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the multiscale inductive complexified large deviation theorem for one-dimensional long-range lattice Hamiltonians over polynomially Lipschitz torus dynamics under sublinear semialgebraic visiting bounds. (2 declarations; Bourgain & Goldstein 2000; Bourgain, Goldstein & Schlag 2002; Jitomirskaya, Liu & Shi 2020; Liu 2022)

**Sources**: [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*


### Cube Covering, Torus-Orbit Volume, Single-Scale Semialgebraic Reduction, and Weighted Perturbation

`PaperLib.Analysis.LongRangeQuantumDynamics.MultiscaleLDTCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/MultiscaleLDTCube.lean) · 14 public theorems · 0 definitions · 1,467 lines

Under standard Lean axioms, this module develops cube-level, torus-orbit, single-scale analytic-to-semialgebraic, and Diophantine visiting estimates for long-range lattice Hamiltonians:

- Asymptotic comparison and decay-monotonicity lemmas (`exists_poly_lt_exp_rpow`, `exists_mul_rpow_lt_rpow`, `log_le_rpow_div`, `isStronglyGoodRegion_mono_decay`).
- 1D lattice-box cardinality and centered elementary regions (`card_latticeBox_one`, `mem_centeredElementaryRegions_one_iff`).
- Torus Haar orbit-preimage volume bound on `(-1, 2)^b` (`volume_cube_inter_orbit_bad_le`), cocycle translation covariance of `IsStronglyGoodRegion` (`isStronglyGoodRegion_translate_of_dynamics`), and uniform grid cube covering of `[0, 1]^b` (`exists_grid_cube_covering`).
- Uniform single-scale analytic-to-semialgebraic LDT bad-set reduction (`exists_semialgebraic_badSet_of_single_scale`).
- Exponentially-weighted diagonal perturbation on a good union (`greenEntry_goodUnion_perturb`).
- Diophantine sublinear semialgebraic visiting bound (`kronecker_diophantine_sublinear_visiting`).
- Multiscale contraction and covering-volume asymptotic threshold helpers (`exists_thresholds_scales_contraction`, `exists_thresholds_cover_volume`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_poly_lt_exp_rpow`, `exists_mul_rpow_lt_rpow`, `log_le_rpow_div`, `isStronglyGoodRegion_mono_decay`, `card_latticeBox_one`, `mem_centeredElementaryRegions_one_iff`, `volume_cube_inter_orbit_bad_le`, `isStronglyGoodRegion_translate_of_dynamics`, `exists_grid_cube_covering`, `exists_semialgebraic_badSet_of_single_scale`, `greenEntry_goodUnion_perturb`, `kronecker_diophantine_sublinear_visiting`, `exists_thresholds_scales_contraction`, `exists_thresholds_cover_volume`

**Literature-linked results**

- *theorem, close match* — Establishes torus-orbit volume bounds, dyadic cube coverings, single-scale analytic-to-semialgebraic bad-set reductions, weighted diagonal Green's function perturbation estimates, and Diophantine sublinear visiting bounds. (14 declarations; Bourgain & Goldstein 2000; Bourgain 2007; Jitomirskaya, Liu & Shi 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Bourgain 2007](https://doi.org/10.1007/s00039-007-0610-2), *Anderson Localization for Quasi-Periodic Lattice Schrödinger Operators on Z^d, d Arbitrary*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*


### Single-Cube Holomorphic Schur–Cartan Multiscale LDT Step (1D)

`PaperLib.Analysis.LongRangeQuantumDynamics.MultiscaleLDTStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/MultiscaleLDTStep.lean) · 12 public theorems · 1 definitions · 989 lines

Under standard Lean axioms, deterministic and holomorphic single-cube multiscale large-deviation step in 1D, bridging `CartanSublevel`, `SchurCartanStep`, and `SemialgebraicLDT`:

- Complex strip Lipschitz bounds for real-analytic $\mathbb{Z}^b$-periodic potentials via coordinatewise `dslope` and the Maximum Modulus Principle.
- Finite-box operator-matrix bridge identifying `(greenMatrix A V z)_{Λ, Λ}⁻¹` with `greenEntry` and bounding `‖greenOp‖` by `|Λ|` times the uniform entry bound.
- Full 4-block Schur-complement off-diagonal decay reconstruction on `latticeBox 1 N = G ∪ B` from exponential decay on `G` and a lower bound on `‖(schurComp M G B).det‖`.
- Single-cube Cartan + Schur-complement inductive step producing a small-measure bad set `E_bad` inside `cube(x_c, r/3)` off which `‖(schurComp M(x) G B).det‖ ≥ exp (m_low - H_cartan)`.

**Main declarations**

- **Holomorphic strip Lipschitz bound**: `IsRealAnalyticPeriodic.exists_holomorphic_strip_lipschitz`.
- **Finite-box operator-matrix bridge**: `greenMatrix`, `greenMatrix_def`, `greenMatrix_apply`, `det_greenMatrix_ne_zero`, `greenMatrix_inv_eq_greenEntry`, `norm_greenOp_le_card_mul_entry`.
- **4-block Schur-complement reconstruction**: `norm_schurComp_entry_le_of_exp_decay`, `greenEntry_union_le_of_goodUnion_and_schurDet`.
- **Single-cube Schur–Cartan step**: `exists_cube_badSet_of_goodUnion_and_goodPoint`.
- **Non-vacuity witnesses**: `exists_holomorphic_strip_lipschitz_cos_two_pi_witness`, `greenMatrix_zero_inv_witness`, `exists_cube_badSet_const_potential_witness`.

**Literature-linked results**

- *theorem, close match* — Proves holomorphic strip Lipschitz bounds, finite-box inverse-matrix identification with restricted Green's entries, four-block Schur-complement off-diagonal decay reconstruction, and the single-cube Cartan determinant inductive step. (12 declarations; Bourgain & Goldstein 2000; Bourgain, Goldstein & Schlag 2002; Liu 2022)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*


### Asymptotic Scale Thresholds for Multiscale Schur–Cartan Large Deviation Estimates

`PaperLib.Analysis.LongRangeQuantumDynamics.MultiscaleLDTThresholds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/MultiscaleLDTThresholds.lean) · 5 public theorems · 0 definitions · 421 lines

Parameterized asymptotic dominance estimates (proved under standard Lean axioms) used to decouple subscale polynomial growth, exponential prefactors, Cartan complexity bounds, Schur-block operator norm bounds, and stretched-exponential versus subscale-decay comparisons in multiscale Schur–Cartan large deviation arguments.

**Main results**

- `PaperLib.Analysis.LongRangeQuantumDynamics.exists_subscale_poly_rpow_le_rpow`: polynomial subscale growth absorbed by a strict real power gap.
- `PaperLib.Analysis.LongRangeQuantumDynamics.mul_exp_rpow_add_linear_add_one_le`: pointwise exponential prefactor bound for sublinear-plus-linear exponents.
- `PaperLib.Analysis.LongRangeQuantumDynamics.exists_cartan_complexity_le_rpow`: asymptotic power bound on the logarithmic Cartan complexity parameter.
- `PaperLib.Analysis.LongRangeQuantumDynamics.exists_schurBlock_bound_le_exp`: asymptotic stretched-exponential bound for Schur-block operator norm estimates.
- `PaperLib.Analysis.LongRangeQuantumDynamics.exists_exp_rpow_mul_exp_neg_subscale_le_one`: dominance of subscale-rate exponential decay over stretched-exponential growth.

**Literature-linked results**

- *theorem, close match* — Establishes five parameterized asymptotic dominance estimates for multiscale Schur–Cartan large deviation arguments: subscale polynomial growth absorption, exponential prefactor bounds, Cartan complexity bounds, Schur-block operator norm bounds, and subscale exponential decay dominance. (5 declarations; Bourgain, Goldstein & Schlag 2002; Jitomirskaya, Liu & Shi 2020; Liu 2022)

**Sources**: [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*


### Good-Union Decomposition, Schur Complements, Conjugated Cramer Bounds, and Base-Case CT

`PaperLib.Analysis.LongRangeQuantumDynamics.SchurCartanStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/SchurCartanStep.lean) · 26 public theorems · 5 definitions · 1,482 lines

Deterministic multi-scale linear algebra, Poisson stepping, block Schur-complement calculus, conjugated Cramer off-diagonal decay, perturbative polydisc holomorphy, and arbitrary-dimension base-case diagonal Combes–Thomas resolvent bounds for long-range lattice Hamiltonians.

**Main declarations**

- **Base-case diagonal Neumann + Combes–Thomas (arbitrary dimension)**: `norm_greenOp_and_entry_le_of_diag_lower_bound`.
- **1D good-union decomposition**: `exists_goodUnion_decomp`.
- **Good-union Poisson bounds**: `greenEntry_goodUnion_le`, `norm_greenOp_goodUnion_le`.
- **Good-site distance, Schur complements, & Cramer bounds**: `goodSiteDist`, `goodSiteDist_def`, `goodSiteDist_comm`, `goodSiteDist_self`, `goodSiteDist_triangle`, `goodSiteDist_le_norm`, `abs_goodSiteDist_sub_le_norm`, `norm_sub_card_le_goodSiteDist`, `sumEquivUnion`, `schurComp`, `schurComp_def`, `det_submatrix_union_eq_mul_det_schurComp`, `isUnit_det_schurComp`, `inv_eq_schurComp_blocks`, `schurComp_inv_eq_submatrix_inv`, `norm_det_le_of_entry_le`, `norm_inv_entry_le_of_entry_le`, `norm_det_ge_of_inv_entry_le`, `norm_schurComp_inv_entry_le_of_exp_decay`.
- **Perturbative invertibility & polydisc holomorphy**: `det_ne_zero_of_rowSum_le`, `det_ne_zero_of_diag_perturb_le`, `det_ne_zero_of_perturb_le`, `schurComp_det_holomorphic_on_polydisc`.

**Literature-linked results**

- *theorem, close match* — Establishes arbitrary-dimension base-case diagonal Combes-Thomas bounds, one-dimensional general-cutoff good-union Poisson stepping, Schur-complement determinant factorizations, conjugated Cramer inverse-entry bounds, and general-polydisc holomorphy of Schur determinants. (26 declarations; Liu 2022; Bourgain & Goldstein 2000; Combes & Thomas 1973)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*; [Bourgain 2007](https://doi.org/10.1007/s00039-007-0610-2), *Anderson Localization for Quasi-Periodic Lattice Schrödinger Operators on Z^d, d Arbitrary*; [Bourgain & Goldstein 2000](https://doi.org/10.2307/2661356), *On Nonperturbative Localization with Quasi-Periodic Potential*; [Combes & Thomas 1973](https://doi.org/10.1007/bf01646473), *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*


### Real-Analytic Periodic Functions, Complexified LDT, and Semialgebraic Bad-Set Reduction

`PaperLib.Analysis.LongRangeQuantumDynamics.SemialgebraicLDT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/SemialgebraicLDT.lean) · 29 public theorems · 5 definitions · 1,486 lines

Theory (under standard Lean axioms) bridging real-analytic $\mathbb{Z}^b$-periodic potentials on $\mathbb{R}^b$, dynamically-defined complexified large deviation theorems (LDT), and degree-bounded closed semialgebraic bad-set reductions on $[0, 1]^b$.

**Main declarations**

- `IsRealAnalyticPeriodic`, `isRealAnalyticPeriodic_def`, `isRealAnalyticPeriodic_iff`, `IsRealAnalyticPeriodic.analyticOnNhd`, `IsRealAnalyticPeriodic.periodic`, `IsRealAnalyticPeriodic.continuous`, `IsRealAnalyticPeriodic.contDiff`, `IsRealAnalyticPeriodic.bddAbove_abs`, `IsRealAnalyticPeriodic.exists_forall_abs_le`, `isRealAnalyticPeriodic_const`, `IsRealAnalyticPeriodic.add`, `IsRealAnalyticPeriodic.smul`, `isRealAnalyticPeriodic_cos_two_pi`, `not_isRealAnalyticPeriodic_proj`, `IsRealAnalyticPeriodic.exists_holomorphic_strip_extension`, `IsRealAnalyticPeriodic.exists_mvPolynomial_approx_on_box`, `IsRealAnalyticPeriodic.exists_orbit_mvPolynomial_approx_of_poly`.
- `HasComplexLDT`, `hasComplexLDT_def`, `hasComplexLDT_iff`, `hasComplexLDT_zero_const_two`, `not_hasComplexLDT_zero_zero`.
- `norm_greenEntry_sub_le_norm_greenOp_sub`, `not_bad_approx_of_stronglyGood_of_params`, `stronglyGood_of_not_bad_approx_of_params`, `exists_semialgebraic_badSet_of_hasComplexLDT`.

**Literature-linked results**

- *theorem, close match* — Proves holomorphic strip extension and multivariate Taylor polynomial approximation for real-analytic periodic potentials and reduces complexified large deviation bounds to degree-controlled semialgebraic bad sets. (29 declarations; Bourgain 2007; Bourgain, Goldstein & Schlag 2002; Jitomirskaya, Liu & Shi 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bourgain 2007](https://doi.org/10.1007/s00039-007-0610-2), *Anderson Localization for Quasi-Periodic Lattice Schrödinger Operators on Z^d, d Arbitrary*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*; [Bourgain, Goldstein & Schlag 2002](https://doi.org/10.1007/bf02392795), *Anderson localization for Schrödinger operators on Z2 with quasi-periodic potential*


### Sublinear Bad-Shift Counts and Logarithmic Quantum Transport

`PaperLib.Analysis.LongRangeQuantumDynamics.SublinearTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LongRangeQuantumDynamics/SublinearTransport.lean) · 7 public theorems · 1 definitions · 1,195 lines

Pure-proof under standard Lean axioms of Liu's multidimensional logarithmic quantum dynamical upper bound for bounded self-adjoint long-range lattice Hamiltonians $H = A + V$ on $\ell^2(\mathbb{Z}^d; \mathbb{C})$: combining Combes–Thomas vertical-edge decay, bad-free radial annulus stepping on horizontal edges, and the Riesz rectangular contour representation of $e^{-i T H} \varphi$ to show that sublinear bad-shift counts $\#\mathcal{B}_{N, N_1}(c_2, \sigma_1, H, E + i \varepsilon) \le N^{1 - \delta}$ imply $\langle\langle |X|^p \rangle\rangle_\varphi(T) \le (\log T)^{p/\delta + \varepsilon}$ and $\langle |X|^p \rangle_\varphi(T) \le (\log T)^{p/\delta + \varepsilon}$ for all sufficiently large $T$.

**Main declarations**

- `sublinear_badShift_implies_logarithmic_transport_small_uniform`
- `global_logarithmic_transport_of_eventually_uniform`
- `sublinear_badShift_implies_logarithmic_transport_uniform`
- `exists_logarithmic_transport_bound_of_sublinear_badShift_uniform`
- `sublinear_badShift_implies_logarithmic_transport`
- `exists_logarithmic_transport_bound_of_sublinear_badShift`
- `logarithmic_transport_witness_zero`

**Literature-linked results**

- *theorem, close match* — Proves that sublinear bad-shift counts in complexified energies imply polylogarithmic quantum transport upper bounds for instantaneous and time-averaged position moments of multidimensional long-range lattice Hamiltonians. (7 declarations; Jitomirskaya, Liu & Shi 2020; Liu 2022; Combes & Thomas 1973)

**Sources**: [Cycon, Froese, Kirsch & Simon 1987](https://doi.org/10.1007/978-3-540-77522-5), *Schrödinger Operators*; [Teschl 2009](https://doi.org/10.1090/gsm/099), *Mathematical Methods in Quantum Mechanics*; [Jitomirskaya, Liu & Shi 2020](https://doi.org/10.1007/s00039-020-00530-8), *Anderson localization for multi-frequency quasi-periodic operators on Z^d*; [Liu 2022](https://doi.org/10.2140/apde.2022.15.2061), *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*; [Combes & Thomas 1973](https://doi.org/10.1007/bf01646473), *Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators*


