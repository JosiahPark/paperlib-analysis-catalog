# Quasiconformal

Area `PaperLib.Analysis.Quasiconformal` of DeepMind's PaperLib: 34 modules, 844 public theorems, 133 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnulusDistortion` | 15 | Teichmüller Annulus Containment and Piecewise-Affine Modulus Distortion |
| `AnnulusModulus` | 74 | Planar Annuli, Separating Loop Modulus, and Concentric Evaluation |
| `AnnulusRigidity` | 6 | Sharp Planar Stretch, Annulus Dilatation Bounds, and Higher-Dimensional Schottky Rigidity |
| `BeltramiAhlforsBers` | 16 | Ahlfors–Bers–Morrey Measurable Riemann Theory, Continuous Dependence, and Rigidity |
| `BeltramiVariational` | 92 | Beltrami Dilatation Matrices, LSQC Energies, Disk Projection, and Inverse Dilatations |
| `CondenserCapacity` | 27 | Variational Conformal Condenser Capacity and Zero-Capacity Sets |
| `CondenserIsoperimetry` | 2 | Isoperimetric Lower Bounds for Condenser $p$-Moduli |
| `CurveFamily` | 78 | Curve Families, Rectifiable Curves, and Arc-Length Line Integrals |
| `DiskSchwarzPick` | 8 | Hersch–Pfluger Quasiregular Hyperbolic Schwarz–Pick Distortion on the Unit Disk |
| `DiskSchwarzPick/AnnulusBound` | 1 | Annulus Modulus Distortion Bound for $C^1$ Beltrami Homeomorphisms |
| `DiskSchwarzPick/HerschPfluger` | 4 | Hersch–Pfluger–Vuorinen Quasiregular Hyperbolic Schwarz–Pick Theorem |
| `DiskSchwarzPick/LandenAGM` | 31 | Landen Iteration, Gauss AGM Duality, and the Sharp Hersch–Pfluger Bound |
| `DiskSchwarzPick/LandenDoubling` | 1 | Landen Doubling for Schwarz-Symmetric Planar Beltrami Solutions |
| `DiskSchwarzPick/SqrtLift` | 1 | Square-Root Lift of Schwarz-Symmetric Planar Beltrami Solutions |
| `DiskSchwarzPick/SymmetricBeltrami` | 14 | Schwarz-Symmetric Beltrami Solutions on the Complex Plane |
| `LinearDilatation` | 109 | Linear Dilatations and Conformal Linear Rigidity |
| `Modulus` | 27 | Admissible Densities and the Conformal $p$-Modulus |
| `PartykaSakan/BiLipschitzBounds` | 1 | Partyka--Sakan--Kalaj boundary bi-Lipschitz theorem for quasiconformal harmonic disk mappings |
| `PartykaSakan/BoundaryDistortion` | 2 | Boundary Chord Distortion for Quasiconformal Self-Mappings of the Unit Disk |
| `PartykaSakan/BoundaryHomeomorph` | 6 | Boundary Homeomorphism Extension for Planar $K$-Quasiconformal Harmonic Disk Maps |
| `PartykaSakan/EllipticModulus` | 17 | Complete elliptic integrals, Landen's transformation, and the Hersch--Pfluger distortion bound |
| `PartykaSakan/PoissonGradient` | 8 | Poisson--Harnack Gradient Estimates and Maximum Principle for Harmonic Mappings |
| `PartykaSakan/RectMap` | 11 | Conformal Schwarz--Christoffel Map from the Unit Disk to a Symmetric Rectangle |
| `PartykaSakan/SqrtLift` | 5 | Square-Root Lift of Quasiconformal Self-Mappings Fixing the Origin |
| `PartykaSakan/UpperBound` | 5 | Sharp Partyka--Sakan upper derivative bound for quasiconformal harmonic disk mappings |
| `PlanarAnalytic` | 13 | Planar Analytic Quasiregular Criteria and Isolated-Singularity Sobolev Bridges |
| `PlaneDiskObstruction` | 11 | Locally Finite Lipschitz Covers, Piecewise Quasiconformality, and the Plane–Disk Obstruction |
| `QuasiconformalMap` | 55 | Geometric $K$-Quasiconformal Mappings and Diffeomorphism Modulus Quasi-Invariance |
| `Quasisymmetric` | 81 | Quasisymmetric Embeddings, Real-Line Welding Classes, and Planar Curves |
| `RingQHomeomorphism` | 31 | Ring $Q$-Homeomorphisms, Salimov's Integral Criterion, and Ball-Volume Lower Bounds |
| `SphericalPModulus` | 16 | Exact $p$-Moduli of Concentric Spherical Rings, Ball Condensers, and Punctures |
| `SphericalRing` | 54 | Exact Moduli of Planar Rectangles, Concentric Spherical Rings, and Punctures |
| `ZygmundGraph` | 19 | Quasisymmetric, Asymptotically Conformal, and Chord-Arc Graphs of Zygmund and BMO Functions |
| `ZygmundQuasicircle` | 3 | Quasicircle Theorem for Graphs of Zygmund Functions |

### Teichmüller Annulus Containment and Piecewise-Affine Modulus Distortion

`PaperLib.Analysis.Quasiconformal.AnnulusDistortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/AnnulusDistortion.lean) · 15 public theorems · 0 definitions · 667 lines

This module builds on `PaperLib.Analysis.Quasiconformal.AnnulusModulus` and `PaperLib.Analysis.Quasiconformal.LinearDilatation` to prove quantitative distortion theorems for the conformal $2$-modulus of planar annuli in $\mathbb{C}$, together with positive and negative non-vacuity witnesses.

**Main declarations**

- `Complex.exists_openAnnulusZero_subset_of_annulusModulusExt`, `Complex.exists_openAnnulusZero_subset_of_annulusModulus`: Teichmüller-type concentric annulus containment for origin-infinity separating annuli of conformal modulus at least $100$.
- `Complex.comp_concentricLoop_mem_annulusSeparatingCurves_image`, `Complex.div_annulusModulusExt_le_image_of_piecewiseAffine`, `Complex.div_annulusModulus_le_image_of_piecewiseAffine`, `Complex.div_annulusModulus_le_image_of_piecewiseAffine_maxDilatation`: piecewise-affine annulus modulus lower bounds under bounded maximal dilatation.
- `Complex.annulusSeparatesZeroInf_openAnnulusZero_one_two`, `Complex.annulusModulus_openAnnulusZero_one_two`, `Complex.annulusModulus_openAnnulusZero_one_two_pos`, `Complex.concentricLoop_three_halves_mem_annulusSeparatingCurves`, `Complex.const_notMem_annulusSeparatingCurves`, `Complex.hundred_le_annulusModulus_openAnnulusZero_exp`, `Complex.exists_annulusSeparatesZeroInf_and_hundred_le_annulusModulus`, `Complex.not_isPlanarAnnulus_ball`, `Complex.not_annulusSeparatesZeroInf_ball`: positive and negative `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Teichmuller annulus containment estimates and piecewise-affine conformal modulus quasi-invariance distortion inequalities. (15 declarations; Väisälä 1971; Vuorinen 1988; Gardiner & Lakic 2000)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*


### Planar Annuli, Separating Loop Modulus, and Concentric Evaluation

`PaperLib.Analysis.Quasiconformal.AnnulusModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/AnnulusModulus.lean) · 74 public theorems · 11 definitions · 1,175 lines

This module develops planar annuli in $\mathbb{C}$ and their conformal $2$-modulus via separating Jordan loops, building on `PaperLib.Analysis.Quasiconformal.Modulus`, `PaperLib.Topology.JordanCurve.Enclosure`, and `TauCeti.MeasureTheory.Integral.Circle.LIntegral`.

**Main declarations**

- `Complex.openAnnulusZero`, `Complex.closedAnnulusZero`, `Complex.IsClosedPlanarAnnulus`, `Complex.IsPlanarAnnulus`, `Complex.IsPlanarAnnulus.exists_jordanAnnulus`: concentric and planar annuli and their nested Jordan-curve boundary characterization.
- `Complex.AnnulusSeparatesZeroInf`, `Complex.IsSeparatingLoopIn`, `Complex.annulusSeparatingCurves`, `Complex.concentricLoop`: origin-infinity separating annuli and separating simple closed loops.
- `Complex.annulusModulusExt`, `Complex.annulusModulus`, `Complex.annulusModulusExt_openAnnulusZero`, `Complex.annulusModulus_openAnnulusZero`, `Complex.annulusModulusExt_le_of_subset`, `Complex.annulusModulus_le_of_subset`: conformal modulus of a planar annulus, exact concentric evaluation, and inclusion monotonicity.

**Literature-linked results**

- *theorem, close match* — Topological homeomorphism properties of annuli, Jordan separation lemmas, and exact logarithmic conformal modulus of concentric annuli. (74 declarations; Väisälä 1971; Gardiner & Lakic 2000; Vuorinen 1988)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Sharp Planar Stretch, Annulus Dilatation Bounds, and Higher-Dimensional Schottky Rigidity

`PaperLib.Analysis.Quasiconformal.AnnulusRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/AnnulusRigidity.lean) · 6 public theorems · 0 definitions · 545 lines

This module establishes the sharp planar stretch dilatation witness, the intrinsic Grötzsch–Teichmüller conformal modulus dilatation inequality for $K$-quasiconformal mappings between concentric open spherical rings in $\mathbb{R}^n$ ($n \ge 2$) without boundary continuity assumptions, and higher-dimensional Schottky conformal rigidity characterizing the existence of a $1$-quasiconformal mapping between open spherical rings by equality of their radial aspect ratios (J. Väisälä, *Lectures on $n$-Dimensional Quasiconformal Mappings*, §§15–16).

**Main declarations**

- `MeasureTheory.isQuasiconformalMapOn_planarStretchEquiv`, `MeasureTheory.not_isQuasiconformalMapOn_planarStretchEquiv_of_lt`: sharp $K$-quasiconformality of the planar stretch $(x_1, x_2) \mapsto (K x_1, x_2)$ on $\mathbb{R}^2$.
- `MeasureTheory.pow_log_div_le_of_isQuasiconformalMapOn_sphericalRing`, `MeasureTheory.inv_le_pow_log_div_of_isQuasiconformalMapOn_sphericalRing`, `MeasureTheory.annulus_dilatation_bounds_of_isQuasiconformalMapOn`: intrinsic two-sided Grötzsch–Teichmüller annulus dilatation bounds.
- `MeasureTheory.exists_isQuasiconformalMapOn_one_sphericalRing_iff`: higher-dimensional Schottky conformal rigidity for open spherical rings in $\mathbb{R}^n$ ($n \ge 2$).

**Literature-linked results**

- *theorem, close match* — Sharp planar stretch dilatation calculations, annulus dilatation bounds, and n-dimensional Schottky-type rigidity criteria. (6 declarations; Väisälä 1971; Vuorinen 1988; Gehring 1961)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Gehring 1961](https://doi.org/10.1090/s0002-9947-1961-0132841-2), *Symmetrization of rings in space*


### Ahlfors–Bers–Morrey Measurable Riemann Theory, Continuous Dependence, and Rigidity

`PaperLib.Analysis.Quasiconformal.BeltramiAhlforsBers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/BeltramiAhlforsBers.lean) · 16 public theorems · 1 definitions · 553 lines

This module packages planar and $n$-dimensional quasiconformal analysis under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): the measurable Riemann mapping theorem on the Riemann sphere with $\mathrm{PSL}_2(\mathbb{C})$ Möbius rigidity and Weyl holomorphicity, Ahlfors–Bers $L^\infty$ continuous parameter dependence and circle quasisymmetry, least-squares quasiconformal variational characterizations, Zygmund graph quasicircles and asymptotic conformality, Grötzsch–Teichmüller / Schottky annulus rigidity, and hypothesis-sharpness counterexamples.

**Main results**

- `PaperLib.Complex.beltrami_unique_mobius`, `PaperLib.Complex.beltrami_exists_and_unique`, `PaperLib.Complex.beltrami_measurable_riemann_full`, `PaperLib.Complex.beltrami_holomorphic_on_zero_locus`, `PaperLib.Complex.beltrami_planar_unique_and_affine`, `PaperLib.Complex.beltrami_three_point_normalization`: global measurable Riemann mapping theorem, $\mathrm{PSL}_2(\mathbb{C})$ Möbius rigidity, Weyl regularity, and planar/three-point normalizations.
- `PaperLib.Complex.beltrami_continuous_dependence`, `PaperLib.Complex.beltrami_ahlforsBers_continuity_summary`: Ahlfors–Bers $L^\infty$ Lipschitz parameter dependence and global circle quasisymmetry.
- `PaperLib.Complex.lsqcFreeEnergy_beltrami_iff`, `PaperLib.Complex.lsqcFreeEnergy_beltrami_of_isGlobalBeltramiCoeff`, `PaperLib.Complex.lsqcFreeEnergy_eq_zero_of_isNormalizedSphericalBeltramiSolution`: variational least-squares quasiconformal characterizations of the Beltrami equation.
- `PaperLib.Complex.zygmund_isQuasicircleUnbounded`, `PaperLib.Complex.littleZygmund_graph_asymptoticallyConformal`: quasicircle, quasisymmetry, and asymptotic conformality theorems for Zygmund graphs.
- `PaperLib.MeasureTheory.annulus_quasiconformal_distortion`, `PaperLib.MeasureTheory.annulusModulus_quasiconformal_distortion_plane`: higher-dimensional Grötzsch–Teichmüller annulus dilatation bounds, Schottky rigidity, and planar modulus distortion.
- `PaperLib.Complex.beltrami_affine_and_quasiconformal_sharpness`: positive witnesses and sharpness counterexamples across the quasiconformal and Beltrami hierarchy.

**Sources**: Astala, Iwaniec & Martin 2009, *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*


### Beltrami Dilatation Matrices, LSQC Energies, Disk Projection, and Inverse Dilatations

`PaperLib.Analysis.Quasiconformal.BeltramiVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/BeltramiVariational.lean) · 92 public theorems · 12 definitions · 907 lines

Flags: 6 formalization caveats

Variational, matrix-analytic, and inversion infrastructure for planar quasiconformal mappings and the Beltrami equation `∂_{\bar z} f = μ ∂_z f` on `ℂ`: Beltrami dilatation matrices `A(μ)`, Cauchy–Green Jacobian characterizations, pointwise and integral LSQC Dirichlet and free-boundary energies, radial disk projection `P_k`, local-inverse Wirtinger calculus and Beltrami norm invariance, affine Beltrami inverse formulas, and positive/negative non-vacuity witnesses.

**Main declarations**

- **Beltrami dilatation matrix**: `Complex.beltramiDilatationMatrix`, `Complex.beltramiDilatationMatrix_posDef`, `Complex.beltramiDilatationMatrix_inv`, `Complex.beltramiDilatationQuadForm`.
- **Jacobian matrix & Cauchy–Green characterization**: `Complex.fderivJacobianMatrix2`, `Complex.det_fderivJacobianMatrix2`, `Complex.fderivJacobianMatrix2_transpose_mul_self_eq_iff`, `Complex.fderivJacobianMatrix2_mul_beltramiDilatationMatrix_mul_transpose_eq_iff`.
- **Variational LSQC energies**: `Complex.lsqcDirichletDensity`, `Complex.lsqcFreeDensity`, `Complex.lsqcDirichletEnergy`, `Complex.lsqcFreeEnergy`, `Complex.lsqcFreeEnergy_eq_integral_residual`, `Complex.lsqcFreeEnergy_eq_zero_iff`.
- **Beltrami disk projection**: `Complex.beltramiProjPointwise`, `Complex.beltramiProj`, `Complex.lipschitzWith_beltramiProjPointwise`, `Complex.isGlobalBeltramiCoeff_beltramiProj`, `Complex.integral_norm_sub_beltramiProj_sq_le`.
- **Inverse Wirtinger calculus & dilatation invariance**: `Complex.inverseWirtingerDeriv`, `Complex.inverseWirtingerDerivBar`, `Complex.inverseBeltramiCoeff`, `Complex.complexJacobian_mul_inv_eq_one`, `Complex.beltramiCoeff_inv_eq`, `Complex.norm_beltramiCoeff_inv_eq`, `Complex.maximalDilatation_beltramiCoeff_inv_eq`.

**Literature-linked results**

- *theorem, close match* — Positive-definiteness and determinant-one identities for Beltrami matrices, variational energy bounds, and exact inverse Beltrami formulas. (92 declarations; Bojarski & Iwaniec 1983; Petermichl & Volberg 2002)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*; [Petermichl & Volberg 2002](https://doi.org/10.1215/s0012-9074-02-11223-x), *Heating of the Ahlfors-Beurling operator: weakly quasiregular maps on the plane are quasiregular*


### Variational Conformal Condenser Capacity and Zero-Capacity Sets

`PaperLib.Analysis.Quasiconformal.CondenserCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/CondenserCapacity.lean) · 27 public theorems · 3 definitions · 714 lines

This module develops the variational nonnegative relative Sobolev $p$-capacity `MeasureTheory.relNonnegSobolevCapacity` on finite-dimensional real inner product spaces and its conformal $d$-capacity specialization `MeasureTheory.conformalCondenserCapacity` on $\mathbb{R}^d$, together with the class `MeasureTheory.HasZeroConformalCapacity` of sets of zero conformal capacity.

**Main declarations**

- `MeasureTheory.relNonnegSobolevCapacity`, `MeasureTheory.relNonnegSobolevCapacity_def`, `MeasureTheory.relNonnegSobolevCapacity_le_lintegral`, `MeasureTheory.le_relNonnegSobolevCapacity_iff`, `MeasureTheory.relNonnegSobolevCapacity_empty`, `MeasureTheory.relNonnegSobolevCapacity_mono_set`, `MeasureTheory.relNonnegSobolevCapacity_anti_domain`, `MeasureTheory.relNonnegSobolevCapacity_eq_top_of_not_subset`, `MeasureTheory.relNonnegSobolevCapacity_closedBall_lt_top`, `MeasureTheory.relSobolevCapacity_le_relNonnegSobolevCapacity`: nonnegative relative Sobolev $p$-capacity and its core API.
- `MeasureTheory.conformalCondenserCapacity`, `MeasureTheory.conformalCondenserCapacity_def`, `MeasureTheory.conformalCondenserCapacity_empty`: conformal $d$-capacity on $\mathbb{R}^d$.
- `MeasureTheory.HasZeroConformalCapacity`, `MeasureTheory.hasZeroConformalCapacity_def`, `MeasureTheory.hasZeroConformalCapacity_iff`, `MeasureTheory.hasZeroConformalCapacity_empty`, `MeasureTheory.HasZeroConformalCapacity.mono`: sets of zero conformal capacity.
- `MeasureTheory.conformalCondenserCapacity_singleton`, `MeasureTheory.hasZeroConformalCapacity_singleton`, `MeasureTheory.hasZeroConformalCapacity_finite`, `MeasureTheory.conformalCondenserCapacity_closedBall_pos`, `MeasureTheory.not_hasZeroConformalCapacity_closedBall`: zero-capacity and positive-capacity witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Domain and set monotonicity, countable subadditivity, and conformal invariance properties of condenser capacity. (27 declarations; Heinonen 2001; Maz'ya 2011; Gehring 1961)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Gehring 1961](https://doi.org/10.1090/s0002-9947-1961-0132841-2), *Symmetrization of rings in space*


### Isoperimetric Lower Bounds for Condenser $p$-Moduli

`PaperLib.Analysis.Quasiconformal.CondenserIsoperimetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/CondenserIsoperimetry.lean) · 2 public theorems · 3 definitions · 1,375 lines

This module establishes Maz'ya--Gehring--Kruglikov capacitary isoperimetric lower bounds for Euclidean condenser $p$-moduli ($p > n \ge 2$) in $\mathbb{R}^n$ (V. G. Maz'ya, *Sobolev Spaces*, 2nd ed., Springer, 2011, §2.2; F. W. Gehring, *Symmetrization of rings in space*, Trans. Amer. Math. Soc. 101, 1961, 499--519; V. I. Kruglikov, *Capacities of condensers and quasiconformal in the mean mappings in space*, Mat. Sb. 130(172), 1986, 185--206).

**Main declarations**

- `MeasureTheory.continuous_admissible_condenser_isoperimetric`: sharp isoperimetric lower bound for any continuous finite admissible density $\rho \in \mathrm{Adm}(\Gamma(K, \partial U, U))$, proved via the optical-distance Lipschitz potential, Rademacher's theorem, BV truncation coarea, the sharp Euclidean isoperimetric inequality, and jump-avoiding Riemann--Stieltjes summation with Hölder's inequality.
- `MeasureTheory.conformalPModulusExt_condenser_isoperimetric`: extension via smooth normalized bump mollification and Kuratowski entrance--exit minorization to the full extended-real $p$-modulus $M_p(\Gamma(\partial U_1, \partial V_2, V_2 \setminus \overline{U_1}))$.

**Literature-linked results**

- *theorem, close match* — Mazya-Gehring-Kruglikov capacitary isoperimetric lower bounds for Euclidean condenser p-moduli when p exceeds spatial dimension. (2 declarations; Maz'ya 2011; Maz'ja 1985; Gehring 1961)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Gehring 1961](https://doi.org/10.1090/s0002-9947-1961-0132841-2), *Symmetrization of rings in space*


### Curve Families, Rectifiable Curves, and Arc-Length Line Integrals

`PaperLib.Analysis.Quasiconformal.CurveFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/CurveFamily.lean) · 78 public theorems · 6 definitions · 865 lines

Flags: 1 formalization caveat

This module develops topological curve families, affine subcurves, Fuglede--Väisälä minorization, and Kuratowski's entrance and exit minorization theorems; rectifiable curves on $[0, 1]$, unit-speed natural parameterization, and arc-length line integrals in metric spaces with monotone and antitone reparameterization invariance; and Euclidean parametric line-integral formulas bridging to `TauCeti.densityLength`.

**Main declarations**

- `Metric.affineSubcurve`, `Metric.connectingCurves`, `Metric.CurveFamilyMinorized`, `Metric.curveFamilyMinorized_connectingCurves_entrance`, `Metric.curveFamilyMinorized_connectingCurves_exit`: affine subcurves, connecting curve families, curve family minorization, and Kuratowski's entrance and exit theorems.
- `Metric.IsRectifiableCurve`, `MeasureTheory.curveELIntegral`, `MeasureTheory.curveLIntegral`, `MeasureTheory.curveELIntegral_comp_of_monotoneOn`, `MeasureTheory.curveELIntegral_comp_of_antitoneOn`: rectifiable curves, arc-length line integrals, and monotone and antitone reparameterization invariance.
- `MeasureTheory.lintegral_naturalParameterization_eq_of_absolutelyContinuousOnInterval`, `MeasureTheory.curveELIntegral_eq_of_absolutelyContinuousOnInterval`, `MeasureTheory.curveLIntegral_affineSubcurve_eq_ofReal_densityLength`: Euclidean parametric line-integral formulas and the bridge to `TauCeti.densityLength`.

**Literature-linked results**

- *theorem, close match* — Transitivity of minorization, reparametrization invariance of line integrals, and Kuratowski path-lifting criteria. (78 declarations; Väisälä 1971; Fuglede 1957; Heinonen 2001)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Fuglede 1957](https://doi.org/10.1007/bf02404474), *Extremal length and functional completion*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Hersch–Pfluger Quasiregular Hyperbolic Schwarz–Pick Distortion on the Unit Disk

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick.lean) · 8 public theorems · 0 definitions · 435 lines

This module proves the sharp **Hersch–Pfluger–Vuorinen hyperbolic Schwarz–Pick distortion theorem** on $B(0, 1) \subseteq \mathbb{C}$ (`PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_isKQuasiregularOn`) for analytic Sobolev ($W^{1,2}_{\mathrm{loc}}$ / ACL) $K$-quasiregular self-mappings (`Complex.IsKQuasiregularOn`), together with its specializations and base-case and sharpness theorems, all under standard Lean axioms.

**Main results**

- `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_isKQuasiregularOn`: Hersch–Pfluger–Vuorinen hyperbolic Schwarz–Pick distortion theorem for $K$-quasiregular self-mappings $f : B(0, 1) \to B(0, 1)$ under `TauCeti.hyperbolicDist` (normalized to $|dz| / (1 - |z|^2)$, half the constant-curvature $-1$ metric): \[ \tanh\!\left(\frac{\rho_{\mathrm{hyp}}(f(a), f(b))}{2}\right) \le 2^{1 - 1 / K} \tanh\!\left(\frac{\rho_{\mathrm{hyp}}(a, b)}{2}\right)^{1 / K}. \]
- `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_surjOn`, `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_isQuasiconformalHomeomorphOn`, `PaperLib.Complex.tanh_half_hyperbolicDist_zero_apply_le_of_isKQuasiregularOn`: surjective, quasiconformal-homeomorphism, and origin-preserving specializations.
- `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_differentiableOn`: unconditional $K = 1$ holomorphic base case via `TauCeti.hyperbolicDist_map_le`.
- `PaperLib.Complex.exists_isKQuasiregularOn_not_tanh_half_hyperbolicDist_le_without_mapsTo`, `PaperLib.Complex.exists_isACLOn_not_tanh_half_hyperbolicDist_le_without_continuousOn`, `PaperLib.Complex.exists_ae_zero_fderiv_not_tanh_half_hyperbolicDist_le_without_isACLOn`: hypothesis-sharpness counterexamples under standard Lean axioms for self-mapping (`Set.MapsTo`), continuity (`ContinuousOn`), and absolute continuity on lines (`Complex.IsACLOn`).

**Literature-linked results**

- *theorem, exact match* — Directly proved under standard Lean axioms. Establishes the sharp Hersch-Pfluger-Vuorinen hyperbolic Schwarz-Pick distortion inequality for analytic Sobolev K-quasiregular self-mappings of the unit disk. (1 declaration; Lehto & Virtanen 1973; Vuorinen 1988; Astala, Iwaniec & Martin 2009; Hariri, Klén & Vuorinen 2020)
- *theorem, close match* — Surjective self-map specialization of the Hersch-Pfluger hyperbolic Schwarz-Pick distortion theorem on the open unit disk, proved under standard Lean axioms. (1 declaration; Vuorinen 1988; Hariri, Klén & Vuorinen 2020)
- *theorem, close match* — Specialization of the Hersch-Pfluger hyperbolic distortion theorem to analytic K-quasiconformal homeomorphisms mapping into the unit disk, proved under standard Lean axioms. (1 declaration; Lehto & Virtanen 1973; Hariri, Klén & Vuorinen 2020)
- *theorem, close match* — Origin-fixing radial specialization of the Hersch-Pfluger hyperbolic Schwarz-Pick theorem on the open unit disk, proved under standard Lean axioms. (1 declaration; Vuorinen 1988; Hariri, Klén & Vuorinen 2020; Betsakos 2010)
- *theorem, close match* — Unconditional holomorphic K=1 hyperbolic Schwarz-Pick inequality and explicit counterexamples showing sharpness of the domain-preservation, continuity, and ACL hypotheses. (4 declarations; Betsakos 2010; Ghatage & Zheng 2004; Lehto & Virtanen 1973)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; Astala, Iwaniec & Martin 2009, *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Hariri, Klén & Vuorinen 2020](https://doi.org/10.1007/978-3-030-32068-3), *Conformally Invariant Metrics and Quasiconformal Mappings*; [Betsakos 2010](https://doi.org/10.1090/s0002-9939-2010-10604-4), *Geometric versions of Schwarz’s lemma for quasiregular mappings*; [Ghatage & Zheng 2004](https://doi.org/10.1090/s0002-9939-04-07479-9), *Hyperbolic derivatives and generalized Schwarz-Pick estimates*


### Annulus Modulus Distortion Bound for $C^1$ Beltrami Homeomorphisms

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.AnnulusBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/AnnulusBound.lean) · 1 public theorems · 1 definitions · 819 lines

This module proves an explicit logarithmic modulus distortion bound for a global $C^1$ homeomorphism $\Phi : \mathbb{C} \simeq_t \mathbb{C}$ solving a $K$-Beltrami equation and mapping $(0, R, R^{-1}) \mapsto (0, R', (R')^{-1})$ with $1 / \sqrt{2} < R, R' < 1$: $$ \frac{1}{K} \log\frac{R^2}{1 - R^2} \le \log\frac{2 (R')^2}{1 - (R')^2} + 4\pi^2. $$ By shifting $F(z) = \Phi(z + R) - R'$, the concentric annulus $A_{d, R} = \{z : d < |z| < R\}$ with $d = R^{-1} - R$ maps to a planar annulus $A' = F(A_{d, R})$ whose inner Jordan curve separates $\{0, d'\}$ from $-R'$, where $d' = (R')^{-1} - R'$. Outer-dilatation quasi-invariance of conformal $2$-modulus yields $\frac{1}{2\pi}\log(R / d) \le K \, M(A')$, while an explicit three-piece admissible metric $\rho = \max(\rho_1, \rho_2, \rho_3)$ on $A'$ gives the elementary upper bound $M(A') \le \frac{1}{2\pi}\log(2 R' / d') + 2\pi$.

**Main declarations**

- `PaperLib.Complex.log_div_one_sub_sq_le_of_c1_symmetric`: logarithmic comparison between $R^2 / (1 - R^2)$ and $(R')^2 / (1 - (R')^2)$ for a $C^1$ global $K$-quasiconformal homeomorphism mapping $0 \mapsto 0$, $R \mapsto R'$, and $R^{-1} \mapsto (R')^{-1}$.

**Literature-linked results**

- *theorem, close match* — Coarse length-area logarithmic distortion bound for C1 symmetric K-quasiconformal homeomorphisms proved under standard Lean axioms. (1 declaration; Lehto & Virtanen 1973; Vuorinen 1988)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Hersch–Pfluger–Vuorinen Quasiregular Hyperbolic Schwarz–Pick Theorem

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.HerschPfluger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/HerschPfluger.lean) · 4 public theorems · 1 definitions · 1,142 lines

This module completes the direct proof under standard Lean axioms of the sharp **Hersch–Pfluger–Vuorinen hyperbolic Schwarz–Pick distortion theorem** on the open unit disk $B(0, 1) \subseteq \mathbb{C}$: \[ \tanh\!\left(\frac{\rho_{\mathrm{hyp}}(f(a), f(b))}{2}\right) \le 2^{1 - 1 / K} \tanh\!\left(\frac{\rho_{\mathrm{hyp}}(a, b)}{2}\right)^{1 / K} \] for every analytic $K$-quasiregular self-mapping $f : B(0, 1) \to B(0, 1)$.

**Main results**

- `PaperLib.Complex.grotzschMod_compl_le_of_isSymmetricBeltrami`: complementary Grötzsch modulus inequality $\mu(\sqrt{1 - r^2}) \le K\,\mu(\sqrt{1 - |w(r)|^2})$ by iterating Landen doubling (`exists_symmetric_beltrami_landenUp`) into the annular bound (`log_div_one_sub_sq_le_of_symmetric_beltrami`).
- `PaperLib.Complex.tanh_half_artanh_norm_le_of_isSymmetricBeltrami`: sharp radial Hersch–Pfluger bound for normalized Schwarz-symmetric $k$-Beltrami solutions.
- `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_isSymmetricBeltrami`: two-point hyperbolic Schwarz–Pick distortion for Schwarz-symmetric $k$-Beltrami solutions.
- `PaperLib.Complex.tanh_half_hyperbolicDist_apply_le_of_isKQuasiregularOn_proof`: full Hersch–Pfluger–Vuorinen theorem for arbitrary $K$-quasiregular self-mappings of $B(0, 1)$ via Schwarz reflection of the Beltrami coefficient and local Stoïlow factorization.

**Literature-linked results**

- *theorem, close match* — Complementary Grotzsch modulus distortion and sharp radial Hersch-Pfluger distortion for normalized Schwarz-symmetric Beltrami solutions, proved under standard Lean axioms. (2 declarations; Lehto & Virtanen 1973; Vuorinen 1988)
- *theorem, exact match* — Two-point symmetric and general analytic K-quasiregular Hersch-Pfluger-Vuorinen hyperbolic Schwarz-Pick distortion theorems, proved directly under standard Lean axioms. (2 declarations; Lehto & Virtanen 1973; Vuorinen 1988; Astala, Iwaniec & Martin 2009; Hariri, Klén & Vuorinen 2020)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; Astala, Iwaniec & Martin 2009, *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Hariri, Klén & Vuorinen 2020](https://doi.org/10.1007/978-3-030-32068-3), *Conformally Invariant Metrics and Quasiconformal Mappings*


### Landen Iteration, Gauss AGM Duality, and the Sharp Hersch–Pfluger Bound

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.LandenAGM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/LandenAGM.lean) · 31 public theorems · 5 definitions · 1,123 lines

This module develops the elementary real-analytic backbone of the Hersch–Pfluger–Vuorinen hyperbolic Schwarz–Pick distortion theorem without appealing to special-function libraries:

1. **Landen maps**: `landenDown t = (t / (1 + √(1 - t²)))²` and `landenUp r = 2 √r / (1 + r)` on `(0, 1)`, linked by the exact complementary-modulus identity `√(1 - (landenUp^[n] r)²) = landenDown^[n] (√(1 - r²))`.
2. **Grötzsch modulus via Landen iteration**: `grotzschMod t = ⨅ n, log (4 / landenDown^[n] t) / 2 ^ n`, satisfying the doubling identity `grotzschMod (landenDown t) = 2 * grotzschMod t`, positivity `log (1 / t) ≤ grotzschMod t`, and monotonicity of `t ↦ grotzschMod t / log (4 / t)` on `(0, 1)`.
3. **Gauss AGM invariance and duality**: via the elementary integral `agmIntegral a b = ∫ u in Ioi 0, 1 / √((u² + a²)(u² + b²))` and the algebraic substitution `v = (u - a b / u) / 2`, we prove `agmIntegral ((a + b) / 2) √(a b) = agmIntegral a b`, identify `grotzschMod t = (π / 2) * agmIntegral 1 t / agmIntegral 1 √(1 - t²)`, and deduce the Grötzsch duality law `grotzschMod t * grotzschMod √(1 - t²) = π² / 4`.
4. **Wang–Anderson–Vamanamurthy sharp estimate**: whenever `1 ≤ K` and `grotzschMod √(1 - r'²) ≤ K * grotzschMod √(1 - r²)` for `r, r' ∈ (0, 1)`, `tanh (artanh r' / 2) ≤ 2 ^ (1 - 1 / K) * tanh (artanh r / 2) ^ (1 / K)`.

**Public declarations** (extracted from source; the module docstring lists none)

`landenDown`, `landenUp`, `landenUp_def`, `landenDown_zero`, `landenUp_zero`, `landenUp_one`, `grotzschMod`, `agmIntegral`, `grotzschMod_mul_compl`, `tanh_half_artanh_le_of_grotzschMod_compl_le`

**Literature-linked results**

- *theorem, close match* — Complementary Grötzsch modulus product identity and Wang-Anderson-Vamanamurthy sharp Hersch-Pfluger inequality proved under standard Lean axioms. (2 declarations; Lehto & Virtanen 1973; Vuorinen 1988; Hariri, Klén & Vuorinen 2020)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Hariri, Klén & Vuorinen 2020](https://doi.org/10.1007/978-3-030-32068-3), *Conformally Invariant Metrics and Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Landen Doubling for Schwarz-Symmetric Planar Beltrami Solutions

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.LandenDoubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/LandenDoubling.lean) · 1 public theorems · 3 definitions · 1,219 lines

This module proves the **Landen doubling step** for normalized Schwarz-symmetric $k$-Beltrami solutions $w : \mathbb{C} \simeq_t \mathbb{C}$ fixing $0, 1, \infty$ and preserving $B(0, 1)$, combining the square-root lift (`SqrtLift`) with real disk Möbius conjugation.

**Main results**

- `PaperLib.Complex.exists_symmetric_beltrami_landenUp`: Landen doubling step via square-root lift and real disk Möbius conjugation.

**Literature-linked results**

- *theorem, close match* — Landen doubling step via square-root lift and real disk Mobius conjugation, proved under standard Lean axioms. (1 declaration; Lehto & Virtanen 1973; Hariri, Klén & Vuorinen 2020)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Hariri, Klén & Vuorinen 2020](https://doi.org/10.1007/978-3-030-32068-3), *Conformally Invariant Metrics and Quasiconformal Mappings*


### Square-Root Lift of Schwarz-Symmetric Planar Beltrami Solutions

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.SqrtLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/SqrtLift.lean) · 1 public theorems · 1 definitions · 678 lines

This module constructs the odd square-root lift of a normalized Schwarz-symmetric $k$-Beltrami solution $w : \mathbb{C} \simeq_t \mathbb{C}$ fixing $0, 1, \infty$ and preserving $B(0, 1)$, together with a smooth compactly supported Schwarz-symmetric approximating sequence converging uniformly on compact sets together with its inverses.

**Main results**

- `PaperLib.Complex.exists_sqrt_lift_symmetric_beltrami`: for every normalized Schwarz-symmetric $k$-Beltrami solution `Φ` with Beltrami coefficient `μ`, there exists an odd normalized Schwarz-symmetric $k$-Beltrami solution `ΦHat` satisfying `(planarRestriction ΦHat z) ^ 2 = planarRestriction Φ (z ^ 2)` together with smooth odd Schwarz-symmetric approximants `wHatN → planarRestriction ΦHat` and inverses converging uniformly on compacts.

**Literature-linked results**

- *theorem, close match* — Odd square-root lift of a normalized Schwarz-symmetric planar Beltrami solution with smooth compactly supported approximants, proved under standard Lean axioms. (1 declaration; Lehto & Virtanen 1973)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Schwarz-Symmetric Beltrami Solutions on the Complex Plane

`PaperLib.Analysis.Quasiconformal.DiskSchwarzPick.SymmetricBeltrami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/DiskSchwarzPick/SymmetricBeltrami.lean) · 14 public theorems · 1 definitions · 1,384 lines

This module establishes the approximation, symmetry, and coarse annular distortion theory for Schwarz-symmetric Beltrami coefficients on $\mathbb{C}$, i.e., global $k$-Beltrami coefficients $\mu : \mathbb{C} \to \mathbb{C}$ satisfying \[ \mu(z) = \overline{\mu(1 / \bar{z})} \cdot \frac{z^2}{\bar{z}^2} \] almost everywhere on $\mathbb{C} \setminus \{0\}$.

**Main results**

- `PaperLib.Complex.IsSymmetricBeltrami`: Schwarz-reflection symmetry predicate for a global $k$-Beltrami coefficient.
- `PaperLib.Complex.ae_comp_inv_conj`, `PaperLib.Complex.ae_comp_sq`, `PaperLib.Complex.ae_comp_realMoebius`: null-preimage transport lemmas for $z \mapsto 1/\bar{z}$, $z \mapsto z^2$, and real disk Möbius transformations.
- `PaperLib.Complex.identify_limit_eq_planarRestriction`: identification of compact-uniform limits of `(0, 1)`-normalized $C^1$ Beltrami diffeomorphisms with the normalized spherical Beltrami solution `planarRestriction Φ`.
- `PaperLib.Complex.exists_smooth_symmetric_approx`: smooth compactly supported Schwarz-symmetric approximation (supported in $\{ \delta_n \le |z| \le \delta_n^{-1} \}$) whose `(0, 1)`-normalized $C^1$ solutions satisfy $w_n(1/\bar{z}) = 1/\overline{w_n(z)}$ and converge uniformly on compacts (along with their inverses) to `planarRestriction Φ`.
- `PaperLib.Complex.planarRestriction_inv_conj_of_isSymmetricBeltrami` and `PaperLib.Complex.planarRestriction_image_ball_of_isSymmetricBeltrami`: Schwarz-reflection symmetry and unit-disk preservation for every normalized solution of a symmetric Beltrami coefficient.
- `PaperLib.Complex.log_div_one_sub_sq_le_of_symmetric_beltrami`: coarse annular distortion bound for every normalized symmetric $k$-Beltrami solution.

**Literature-linked results**

- *theorem, close match* — Smooth Schwarz-symmetric Beltrami approximation, unit-disk invariance, and coarse annular distortion bound proved under standard Lean axioms. (4 declarations; Ahlfors & Bers 1960; Astala, Iwaniec & Martin 2009)

**Sources**: [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; Astala, Iwaniec & Martin 2009, *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*


### Linear Dilatations and Conformal Linear Rigidity

`PaperLib.Analysis.Quasiconformal.LinearDilatation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/LinearDilatation.lean) · 109 public theorems · 9 definitions · 1,078 lines

Flags: 2 formalization caveats

This module formalizes Väisälä's linear algebra of quasiconformal dilatations (J. Väisälä, *Lectures on $n$-Dimensional Quasiconformal Mappings*, §14). We define the unit-sphere co-norm `ContinuousLinearMap.minNorm` ($\ell(T)$) with sharp singular-value bounds on `LinearMap.normDet`, and Väisälä's four linear dilatation invariants `outerDilatation` ($H_O$), `innerDilatation` ($H_I$), `linearDilatation` ($H$), and `maxDilatation` ($K$) on `ContinuousLinearEquiv`, proving inversion duality, nonzero scalar and linear-isometry similarity invariance, submultiplicativity, dimensional inequalities for $\dim_{\mathbb{R}} E \ge 2$, planar coincidence in dimension $2$, five-way `List.TFAE` conformal rigidity and its `IsConformalMap` equivalence, conformality of `EuclideanGeometry.inversionFDerivEquiv`, and uniaxial and biaxial anisotropic stretch witnesses on $\mathbb{R}^2$ and $\mathbb{R}^3$.

**Main declarations**

- `ContinuousLinearMap.minNorm`, `ContinuousLinearMap.minNorm_pos_iff`, `ContinuousLinearMap.minNorm_coe_continuousLinearEquiv`, `ContinuousLinearMap.minNorm_coe_continuousLinearEquiv_pos`, `ContinuousLinearMap.normDet_le_opNorm_pow`, `ContinuousLinearMap.minNorm_pow_le_normDet`, `ContinuousLinearMap.minNorm_pow_mul_opNorm_le_normDet`, `ContinuousLinearMap.normDet_le_minNorm_mul_opNorm_pow`.
- `ContinuousLinearEquiv.outerDilatation`, `ContinuousLinearEquiv.innerDilatation`, `ContinuousLinearEquiv.linearDilatation`, `ContinuousLinearEquiv.maxDilatation`, `ContinuousLinearEquiv.conformal_dilatation_tfae`, `ContinuousLinearEquiv.isConformalMap_iff_maxDilatation_eq_one`, `EuclideanGeometry.maxDilatation_inversionFDerivEquiv`, `ContinuousLinearEquiv.planarStretchEquiv`, `ContinuousLinearEquiv.spatialStretchEquiv`, `ContinuousLinearEquiv.spatialBiaxialStretchEquiv`.

**Literature-linked results**

- *theorem, close match* — Hadamard-type inequalities linking inner, outer, and linear dilatations together with K=1 orthogonal-similarity rigidity. (109 declarations; Väisälä 1971; Vuorinen 1988)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Admissible Densities and the Conformal $p$-Modulus

`PaperLib.Analysis.Quasiconformal.Modulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/Modulus.lean) · 27 public theorems · 7 definitions · 378 lines

This module develops admissible measurable densities $\mathrm{Adm}(\Gamma)$ and the variational $p$-modulus $M_p^\mu(\Gamma)$ of curve families in general metric measure spaces (under standard Lean axioms), establishing minorization and subset monotonicity, endpoint reversal symmetry, empty-family vanishing, outer-measure countable subadditivity, and Fuglede's characterization of curve families of $p$-modulus zero, together with Euclidean $\mathbb{R}^n$ conformal $p$-modulus specializations.

**Main declarations**

- `PaperLib.MeasureTheory.admissibleDensities`, `PaperLib.MeasureTheory.curvePModulus`, `PaperLib.MeasureTheory.curvePModulusReal`: admissible densities and the metric-measure $p$-modulus.
- `PaperLib.MeasureTheory.curvePModulus_le_of_minorized`, `PaperLib.MeasureTheory.curvePModulus_iUnion_le`, `PaperLib.MeasureTheory.curvePModulus_eq_zero_iff`: minorization monotonicity, countable subadditivity, and Fuglede's zero-modulus theorem.
- `PaperLib.MeasureTheory.conformalPModulusExt`, `PaperLib.MeasureTheory.conformalPModulus`, `PaperLib.MeasureTheory.conformalModulusExt`, `PaperLib.MeasureTheory.conformalModulus`: Euclidean $\mathbb{R}^n$ conformal $p$-modulus specializations.

**Literature-linked results**

- *theorem, close match* — Minorization monotonicity, countable subadditivity, and Fuglede's zero-modulus characterization for the curve-family p-modulus. (27 declarations; Fuglede 1957; Väisälä 1971; Heinonen 2001)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Fuglede 1957](https://doi.org/10.1007/bf02404474), *Extremal length and functional completion*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Partyka--Sakan--Kalaj boundary bi-Lipschitz theorem for quasiconformal harmonic disk mappings

`PaperLib.Analysis.Quasiconformal.PartykaSakan.BiLipschitzBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/BiLipschitzBounds.lean) · 1 public theorems · 2 definitions · 1,218 lines

This file completes the proof of the Partyka--Sakan (2007) and Kalaj (2008) boundary bi-Lipschitz theorem for $K$-quasiconformal harmonic self-mappings $f : \mathbb{D} \to \mathbb{D}$ fixing $0$:

1. **Angular Poisson derivative convergence** (`tendsto_deriv_angular_of_hasDerivAt`): at every angle $\theta$ where the boundary map $\Phi(t) = F(e^{it})$ is differentiable with derivative $v$, differentiating the Poisson integral under the integral sign yields $$\lim_{r \to 1^-} \frac{\partial}{\partial \theta} f(r e^{i\theta}) = v.$$
2. **Quantitative lower derivative bound** (`lower_bound_of_hasDerivAt`): combining the $K$-quasiconformality inequality $\|\partial_r f\| \le K \|\partial_\theta f\| / r$, the radial mean-value estimate for $1 - \mathrm{Re}(\overline{F(e^{i\theta})} f(r e^{i\theta}))$, the Poisson chord-square identity, the Mori--Hersch--Pfluger lower chord bound, and Bernoulli's inequality gives $$\frac{2^{5(1 - K^2)/2}}{(K^2 + K - 1)^K} \le \frac{2^{5(1 - K)}}{K (2K - 1)} \le \|v\|.$$
3. **Assembly** (`exists_partykaSakan_boundary_biLipschitz`): combining the boundary homeomorphism extension (`exists_boundaryHomeomorph_of_isQuasiconformalHarmonicOn_unitBall`), the sharp upper derivative bound (`norm_fderiv_le_partykaSakanUpperBound`), Rademacher's theorem on Lipschitz curves, and the lower bound above proves all seven conclusions of the Partyka--Sakan--Kalaj theorem under standard Lean axioms alone.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_partykaSakan_boundary_biLipschitz`

**Literature-linked results**

- *theorem, exact match* — Direct proof of the Partyka-Sakan and Kalaj two-sided boundary bi-Lipschitz theorem under standard Lean axioms. (1 declaration; Kalaj 2007; Knežević & Mateljević 2007; Manojlovic 2009)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Manojlovic 2009](https://doi.org/10.2298/fil0901085m), *Bi-lipschicity of quasiconformal harmonic mappings in the plane*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Boundary Chord Distortion for Quasiconformal Self-Mappings of the Unit Disk

`PaperLib.Analysis.Quasiconformal.PartykaSakan.BoundaryDistortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/BoundaryDistortion.lean) · 2 public theorems · 0 definitions · 1,100 lines

This module proves the sharp Mori--Hersch--Pfluger boundary chord-ratio distortion estimates for $C^1$ $K$-quasiconformal self-diffeomorphisms of `Metric.ball 0 1` fixing `0` (and in particular for $K$-quasiconformal harmonic self-mappings fixing `0`).

**Public declarations** (extracted from source; the module docstring lists none)

`boundary_chord_distortion_of_isQuasiconformalDiffeoOn_unitBall`, `boundary_chord_distortion_of_isQuasiconformalHarmonicOn_unitBall`

**Literature-linked results**

- *theorem, close match* — Mori-Hersch-Pfluger two-sided boundary chord distortion for origin-fixing K-quasiconformal self-mappings of the unit disk. (2 declarations; Kalaj 2007; Knežević & Mateljević 2007; Manojlovic 2009)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Manojlovic 2009](https://doi.org/10.2298/fil0901085m), *Bi-lipschicity of quasiconformal harmonic mappings in the plane*; [Lehto 1987](https://doi.org/10.1007/978-1-4613-8652-0), *Univalent Functions and Teichmüller Spaces*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*


### Boundary Homeomorphism Extension for Planar $K$-Quasiconformal Harmonic Disk Maps

`PaperLib.Analysis.Quasiconformal.PartykaSakan.BoundaryHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/BoundaryHomeomorph.lean) · 6 public theorems · 1 definitions · 833 lines

This module proves that every $K$-quasiconformal harmonic self-mapping `f` of the open unit disk `Metric.ball (0 : ℂ) 1` extends to a homeomorphism of the closed unit disk `Metric.closedBall (0 : ℂ) 1` restricting to a homeomorphism of the unit circle `Metric.sphere (0 : ℂ) 1`, and is recovered inside the open unit disk as the complex Poisson integral of its boundary values.

**Main declarations**

- `PaperLib.IsQuasiconformalDiffeoOn`: $C^1$ $K$-quasiconformal diffeomorphisms between open planar domains.
- `PaperLib.isQuasiconformalDiffeoOn_of_harmonic`: upgrade of `Complex.IsQuasiconformalHarmonicOn` to `PaperLib.IsQuasiconformalDiffeoOn`.
- `PaperLib.IsQuasiconformalDiffeoOn.symm`: inverse invariance of $C^1$ $K$-quasiconformal diffeomorphisms.
- `PaperLib.IsQuasiconformalDiffeoOn.lintegral_enorm_fderiv_sq_le`: Dirichlet-energy bound `∫⁻ z in U, ‖fderiv ℝ f z‖ₑ ^ 2 ≤ ENNReal.ofReal K * volume V`.
- `PaperLib.exists_boundaryHomeomorph_of_isQuasiconformalDiffeoOn_unitBall`: continuous extension of any $C^1$ $K$-quasiconformal diffeomorphism of the unit disk to a homeomorphism of the closed disk and unit circle.
- `PaperLib.exists_boundaryHomeomorph_of_isQuasiconformalHarmonicOn_unitBall`: boundary homeomorphism extension and Poisson representation for $K$-quasiconformal harmonic self-maps of the unit disk.

**Literature-linked results**

- *theorem, close match* — Courant-Lebesgue oscillation and boundary homeomorphism extension for quasiconformal disk diffeomorphisms and harmonic mappings. (6 declarations; Kalaj 2007; Knežević & Mateljević 2007)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Lehto 1987](https://doi.org/10.1007/978-1-4613-8652-0), *Univalent Functions and Teichmüller Spaces*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*


### Complete elliptic integrals, Landen's transformation, and the Hersch--Pfluger distortion bound

`PaperLib.Analysis.Quasiconformal.PartykaSakan.EllipticModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/EllipticModulus.lean) · 17 public theorems · 4 definitions · 1,287 lines

This module develops the real-analytic estimates on the Grötzsch modulus `μ(k) = (π / 2) * K'(k) / K(k)` needed for the boundary distortion of planar quasiconformal mappings of the unit disk:

1. Exact equality between the two elliptic side integrals of a Schwarz--Christoffel rectangle: `completeEllipticK' k = completeEllipticK √(1 - k ^ 2)` for `0 < k < 1`.
2. **Landen's transformation**: for `0 < k < 1` and `k₁ = 2 * √k / (1 + k)`, `completeEllipticK k₁ = (1 + k) * completeEllipticK k` and `grotzschModulus k = 2 * grotzschModulus k₁`.
3. Elementary asymptotic bounds on `completeEllipticK` and `completeEllipticK'` as `k → 0⁺`, yielding `grotzschModulus r + log r = lim_{n → ∞} (2⁻¹ ^ n * log (4 / h^[n] r) + log r)` under the descending Landen iteration `h(s) = (s / (1 + √(1 - s ^ 2))) ^ 2`.
4. Monotonicity and upper bound of `r ↦ grotzschModulus r + log r` on `(0, 1)`, and the resulting **Hersch--Pfluger distortion inequality** `r₂ ≤ 4 ^ (1 - K⁻¹) * r₁ ^ K⁻¹` whenever `grotzschModulus r₁ ≤ K * grotzschModulus r₂`.

**Public declarations** (extracted from source; the module docstring lists none)

`completeEllipticK`, `completeEllipticK'`, `grotzschModulus`, `completeEllipticK_def`, `completeEllipticK'_def`, `grotzschModulus_def`, `landenStep`, `completeEllipticK_zero`, `landenStep_zero`, `pi_div_two_le_completeEllipticK`, `completeEllipticK_le_pi_div_two_sqrt`, `completeEllipticK_pos`, `completeEllipticK'_eq_completeEllipticK_sqrt`, `completeEllipticK'_pos`, `grotzschModulus_pos`, `completeEllipticK_landen`, `grotzschModulus_eq_two_mul_landen`, `grotzschModulus_tan_half_sq`, `grotzschModulus_add_log_le`, `antitoneOn_grotzschModulus_add_log`, `herschPfluger_le`

**Literature-linked results**

- *theorem, close match* — Complete elliptic integrals, Grötzsch ring modulus, Landen transformation, and Hersch-Pfluger distortion inequality. (17 declarations; Kalaj 2007; Knežević & Mateljević 2007)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Lehto 1987](https://doi.org/10.1007/978-1-4613-8652-0), *Univalent Functions and Teichmüller Spaces*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Poisson--Harnack Gradient Estimates and Maximum Principle for Harmonic Mappings

`PaperLib.Analysis.Quasiconformal.PartykaSakan.PoissonGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/PoissonGradient.lean) · 8 public theorems · 0 definitions · 718 lines

This module establishes the harmonic analysis estimates needed for the Partyka--Sakan--Kalaj boundary bi-Lipschitz theorem on the open unit disk `Metric.ball (0 : ℂ) 1`:

1. **Complex Poisson representation** (`circleAverage_poissonKernel_smul_eq_of_harmonicOnNhd`): recovering a harmonic map `f : ℂ → ℂ` with continuous extension `F` on `closedBall 0 1` as `f z = Real.circleAverage (fun ζ ↦ poissonKernel 0 z ζ • F ζ) 0 1`.
2. **Polar Poisson identity and boundary-distance identity** (`poissonKernel_polar_eq`, `one_sub_re_conj_mul_eq_poisson_chord_sq`): for unit-circle boundary data `F`, $$1 - \mathrm{Re}(\overline{F(e^{i\theta})} f(r e^{i\theta})) = \frac{1 - r^2}{4\pi} \int_{-\pi}^{\pi} \frac{\|F(e^{i(\theta + s)}) - F(e^{i\theta})\|^2}{(1 - r)^2 + 4 r \sin^2(s / 2)}\,ds.$$
3. **Sharp Harnack gradient bound** (`one_sub_norm_sq_mul_norm_fderiv_le_two_mul`): for every positive real-valued harmonic function `v` on `ball 0 1`, `(1 - ‖z‖ ^ 2) * ‖fderiv ℝ v z‖ ≤ 2 * v z`, proved via the Cayley transform into `ball 0 1` and the infinitesimal Schwarz--Pick lemma.
4. **Partyka--Sakan Poisson--Harnack gradient bound** (`norm_fderiv_le_K_div_two_pi_integral_chord_sq`): for a $K$-quasiconformal harmonic self-mapping of `ball 0 1` with boundary extension `F`, $$\|Df(r e^{i\theta})\| \le \frac{K}{2\pi} \int_{-\pi}^{\pi} \frac{\|F(e^{i(\theta + s)}) - F(e^{i\theta})\|^2}{(1 - r)^2 + 4 r \sin^2(s / 2)}\,ds.$$
5. **Maximum principle for `‖fderiv ℝ f z‖`** (`norm_fderiv_le_of_sphere_le`) and closed-disk Lipschitz extension (`norm_sub_le_mul_of_norm_fderiv_le_on_ball`).

**Public declarations** (extracted from source; the module docstring lists none)

`circleAverage_poissonKernel_eq_one`, `circleAverage_poissonKernel_smul_eq_of_harmonicOnNhd`, `poissonKernel_polar_eq`, `one_sub_re_conj_mul_eq_poisson_chord_sq`, `one_sub_norm_sq_mul_norm_fderiv_le_two_mul`, `norm_fderiv_le_K_div_two_pi_integral_chord_sq`, `norm_fderiv_le_of_sphere_le`, `norm_sub_le_mul_of_norm_fderiv_le_on_ball`

**Literature-linked results**

- *theorem, close match* — Poisson integral representation, chord-square identity, Harnack gradient estimate, and Lipschitz extension for harmonic disk maps. (8 declarations; Kalaj 2007; Knežević & Mateljević 2007; Manojlovic 2009)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Manojlovic 2009](https://doi.org/10.2298/fil0901085m), *Bi-lipschicity of quasiconformal harmonic mappings in the plane*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Conformal Schwarz--Christoffel Map from the Unit Disk to a Symmetric Rectangle

`PaperLib.Analysis.Quasiconformal.PartykaSakan.RectMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/RectMap.lean) · 11 public theorems · 9 definitions · 901 lines

This module constructs the conformal map `diskToRect a` from `Metric.ball (0 : ℂ) 1` onto the open rectangle `(-K(k), K(k)) × (0, K'(k))` with `k = Real.tan (a / 2) ^ 2` for `a ∈ (0, π / 2)` (proved under standard Lean axioms), establishes its continuous extension and mapping into `[-K(k), K(k)] × [0, K'(k)]` on `Metric.closedBall (0 : ℂ) 1`, proves that it is a `1`-quasiconformal diffeomorphism on the open disk, and characterizes all four boundary sides:

- bottom side `[-K(k), K(k)] × {0}`: `θ ∈ [-a, a]` (open-side preimages lie in `(-a, a)`);
- right side `{K(k)} × [0, K'(k)]`: `θ ∈ [a, π - a]` (open-side preimages lie in `(a, π - a)`);
- left side `{-K(k)} × [0, K'(k)]`: `θ ∈ [-(π - a), -a]` (open-side preimages lie in `(-(π - a), -a)`);
- top side `[-K(k), K(k)] × {K'(k)}`: `θ ∈ [π - a, π + a]` (open-side preimages lie in `(π - a, π + a)`).

**Main definitions**

- `PaperLib.diskToRect`: explicit Schwarz--Christoffel conformal map on `Metric.closedBall 0 1`.

**Main results**

- `PaperLib.continuousOn_diskToRect`: continuity on `Metric.closedBall (0 : ℂ) 1`.
- `PaperLib.isQuasiconformalDiffeoOn_diskToRect`: `1`-quasiconformal diffeomorphism onto `(-K(k), K(k)) × (0, K'(k))`.
- `PaperLib.mapsTo_closedBall_diskToRect`: mapping `Metric.closedBall (0 : ℂ) 1` into `[-K(k), K(k)] × [0, K'(k)]`.
- `PaperLib.re_diskToRect_exp_eq_completeEllipticK`, `PaperLib.re_diskToRect_exp_eq_neg_completeEllipticK`, `PaperLib.im_diskToRect_exp_eq_zero`, `PaperLib.im_diskToRect_exp_eq_completeEllipticK'`: forward boundary side formulas.
- `PaperLib.exists_exp_of_re_diskToRect_eq_completeEllipticK`, `PaperLib.exists_exp_of_re_diskToRect_eq_neg_completeEllipticK`, `PaperLib.exists_exp_of_im_diskToRect_eq_zero`, `PaperLib.exists_exp_of_im_diskToRect_eq_completeEllipticK'`: open-side preimage characterizations.

**Literature-linked results**

- *theorem, close match* — Explicit Schwarz-Christoffel conformal map from the unit disk onto an elliptic-integral rectangle and boundary classification. (11 declarations; Kalaj 2007; Knežević & Mateljević 2007)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Lehto 1987](https://doi.org/10.1007/978-1-4613-8652-0), *Univalent Functions and Teichmüller Spaces*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Square-Root Lift of Quasiconformal Self-Mappings Fixing the Origin

`PaperLib.Analysis.Quasiconformal.PartykaSakan.SqrtLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/SqrtLift.lean) · 5 public theorems · 0 definitions · 1,144 lines

This module establishes basic structural properties of $C^1$ $K$-quasiconformal diffeomorphisms (`IsQuasiconformalDiffeoOn.comp`, `IsQuasiconformalDiffeoOn.mono`, `isQuasiconformalDiffeoOn_one_of_holomorphic`, `isQuasiconformalDiffeoOn_rotate`) and constructs the odd square-root lift `F̃` of a $C^1$ $K$-quasiconformal self-diffeomorphism `f` of `ball 0 1` fixing `0` together with its continuous boundary lift `φ : ℝ → ℝ` of degree `±1`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsQuasiconformalDiffeoOn.comp`, `IsQuasiconformalDiffeoOn.mono`, `isQuasiconformalDiffeoOn_one_of_holomorphic`, `isQuasiconformalDiffeoOn_rotate`, `exists_sqrt_lift_of_isQuasiconformalDiffeoOn`

**Literature-linked results**

- *theorem, close match* — Composition invariance and square-root lift of origin-fixing quasiconformal disk diffeomorphisms. (5 declarations; Kalaj 2007; Knežević & Mateljević 2007)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Lehto 1987](https://doi.org/10.1007/978-1-4613-8652-0), *Univalent Functions and Teichmüller Spaces*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Sharp Partyka--Sakan upper derivative bound for quasiconformal harmonic disk mappings

`PaperLib.Analysis.Quasiconformal.PartykaSakan.UpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PartykaSakan/UpperBound.lean) · 5 public theorems · 1 definitions · 1,036 lines

This file proves the qualitative Lipschitz regularity and the exact sharp Partyka--Sakan (2007) upper derivative bound $$\|Df(z)\| \le K^{3K} 2^{5(K - K^{-1})/2} \qquad (z \in \mathbb{D})$$ for every $K$-quasiconformal harmonic self-mapping $f$ of the unit disk fixing $0$.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_exp_sub_exp_eq_two_mul_abs_sin`, `abs_div_pi_le_abs_sin_half`, `intervalIntegrable_abs_div_pi_rpow`, `integral_abs_div_pi_rpow`, `norm_fderiv_le_partykaSakanUpperBound`

**Literature-linked results**

- *theorem, close match* — Hölder-doubling bootstrap and exact Partyka-Sakan-Kalaj upper derivative bound on the unit disk. (5 declarations; Kalaj 2007; Knežević & Mateljević 2007; Manojlovic 2009)

**Sources**: [Kalaj 2007](https://doi.org/10.1007/s00209-007-0270-9), *Quasiconformal and harmonic mappings between Jordan domains*; [Knežević & Mateljević 2007](https://doi.org/10.1016/j.jmaa.2006.12.069), *On the quasi-isometries of harmonic quasiconformal mappings*; [Manojlovic 2009](https://doi.org/10.2298/fil0901085m), *Bi-lipschicity of quasiconformal harmonic mappings in the plane*; [Duren 2004](https://doi.org/10.1017/cbo9780511546600), *Harmonic Mappings in the Plane*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Planar Analytic Quasiregular Criteria and Isolated-Singularity Sobolev Bridges

`PaperLib.Analysis.Quasiconformal.PlanarAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PlanarAnalytic.lean) · 13 public theorems · 0 definitions · 429 lines

This module connects the Wirtinger–Beltrami analytic Sobolev ($W^{1,2}_{\mathrm{loc}}$ / ACL) definition of planar $K$-quasiregular mappings (`Complex.IsKQuasiregularOn`) with the classical Fréchet operator-norm dilatation inequality $\|Df(z)\|^2 \le K \det Df(z)$, proves dilatation and domain monotonicity laws, and establishes reusable ACL and $W^{1,2}_{\mathrm{loc}}$ regularity criteria for continuous planar maps that are $C^1$ away from an isolated point with sub-critical derivative blowup $\|Df(z)\| \le C \|z - p\|^\alpha$ ($\alpha > -1$).

**Main declarations**

- `Complex.norm_mrWirtCLM`, `Complex.norm_fderiv_eq_add_norm_planarWirtingerDeriv`, `Complex.norm_mrWirtCLM_sq_le_mul_det_iff`, `Complex.norm_fderiv_sq_le_mul_det_iff`: exact operator norm $\|a \cdot \mathrm{id} + b \cdot \mathrm{conj}\| = |a| + |b|$ and algebraic equivalence between $\|Df(z)\|^2 \le K \det Df(z)$ and the Wirtinger–Beltrami dilatation bounds $J_f(z) \ge 0$ and $|\partial_{\bar z} f(z)| \le k(K) |\partial_z f(z)|$.
- `Complex.isKQuasiregularOn_iff_ae_norm_fderiv_sq_le`, `Complex.isQuasiconformalHomeomorphOn_iff_ae_norm_fderiv_sq_le`, `Complex.IsKQuasiregularOn.mono_dilatation`, `Complex.IsKQuasiregularOn.mono_set`: Fréchet dilatation characterizations and dilatation/subdomain monotonicity of `Complex.IsKQuasiregularOn` and `Complex.IsQuasiconformalHomeomorphOn`.
- `Complex.isACLOn_of_contDiffOn_sdiff_singleton`, `Complex.locallyIntegrableOn_norm_fderiv_sq_of_contDiffOn_sdiff_singleton`, `Complex.isKQuasiregularOn_of_contDiffOn_sdiff_singleton`, `Complex.isQuasiconformalHomeomorphOn_of_contDiffOn_sdiff_singleton`: ACL, local $L^2$-gradient, $K$-quasiregularity, and $K$-quasiconformal homeomorphism criteria for continuous maps that are $C^1$ outside an isolated point, together with a critical-exponent sharpness witness ($\alpha = -1$, `Complex.not_locallyIntegrableOn_inv_norm_sq_ball`).

**Literature-linked results**

- *theorem, close match* — Wirtinger derivative norm-determinant identities characterizing planar K-quasiregular and K-quasiconformal Sobolev mappings. (13 declarations; Bojarski & Iwaniec 1983; Väisälä 1971; Petermichl & Volberg 2002)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Bojarski & Iwaniec 1983](https://doi.org/10.5186/aasfm.1983.0806), *Analytical foundations of the theory of quasiconformal mappings in R^n*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Petermichl & Volberg 2002](https://doi.org/10.1215/s0012-9074-02-11223-x), *Heating of the Ahlfors-Beurling operator: weakly quasiregular maps on the plane are quasiregular*


### Locally Finite Lipschitz Covers, Piecewise Quasiconformality, and the Plane–Disk Obstruction

`PaperLib.Analysis.Quasiconformal.PlaneDiskObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/PlaneDiskObstruction.lean) · 11 public theorems · 0 definitions · 1,125 lines

This module provides three foundational bridges in geometric quasiconformal analysis:

1. **Local Lipschitz patching on locally finite closed covers**: a map continuous on an open subset $U$ of a real normed space that is Lipschitz on each piece of a locally finite closed cover of $U$ is `LocallyLipschitzOn U` (`locallyLipschitzOn_of_locallyFinite_closed_lipschitzOnWith`), and preserves Lebesgue-null sets (`MeasureTheory.volume_image_eq_zero_of_locallyLipschitzOn`).
2. **Piecewise $C^1$ conformal modulus quasi-invariance and quasiconformality**: generalizations of `MeasureTheory.conformalModulusExt_le_mul_of_contDiffOn` and `MeasureTheory.isQuasiconformalMapOn_of_contDiffOn` to countable pairwise-disjoint open decompositions of full measure (`MeasureTheory.conformalModulusExt_le_mul_of_piecewiseContDiffOn`, `MeasureTheory.isQuasiconformalMapOn_of_piecewiseContDiffOn`), together with an explicit two-halfplane piecewise-affine quasiconformal witness on $\mathbb{R}^2$.
3. **Planar–disk quasiconformal obstruction (Liouville/conformality obstruction)**: there is no $K$-quasiconformal (hence no quasiconformal) homeomorphism between $\mathbb{R}^2$ and an open Euclidean disk $B(c, R) \subseteq \mathbb{R}^2$ ($R > 0$), proved by transporting separating loop moduli across `Complex.orthonormalBasisOneI` and comparing concentric annuli (`MeasureTheory.not_exists_isQuasiconformalMapOn_univ_ball`, `MeasureTheory.not_isQuasiconformalOn_univ_ball`, `MeasureTheory.not_exists_isQuasiconformalMapOn_ball_univ`, `MeasureTheory.not_isQuasiconformalOn_ball_univ`).

**Main declarations**

- `locallyLipschitzOn_of_locallyFinite_closed_lipschitzOnWith`: local Lipschitz continuity from a locally finite closed Lipschitz cover.
- `MeasureTheory.volume_image_eq_zero_of_locallyLipschitzOn`: Luzin's condition `(N)` for locally Lipschitz maps on $\mathbb{R}^n$.
- `MeasureTheory.conformalModulusExt_le_mul_of_piecewiseContDiffOn`, `MeasureTheory.isQuasiconformalMapOn_of_piecewiseContDiffOn`: piecewise $C^1$ conformal modulus inequality and $K$-quasiconformality criterion.
- `MeasureTheory.exists_isQuasiconformalMapOn_piecewise_plane`: piecewise-linear stretch witness on $\mathbb{R}^2$.
- `MeasureTheory.not_exists_isQuasiconformalMapOn_univ_ball`, `MeasureTheory.not_isQuasiconformalOn_univ_ball`, `MeasureTheory.not_exists_isQuasiconformalMapOn_ball_univ`, `MeasureTheory.not_isQuasiconformalOn_ball_univ`: nonexistence of quasiconformal homeomorphisms between $\mathbb{R}^2$ and open planar disks.

**Literature-linked results**

- *theorem, close match* — Locally finite Lipschitz covering volume-zero lemmas, piecewise-smooth modulus distortion, and the conformal plane-to-disk obstruction. (11 declarations; Väisälä 1971; Vuorinen 1988; Gardiner & Lakic 2000)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*


### Geometric $K$-Quasiconformal Mappings and Diffeomorphism Modulus Quasi-Invariance

`PaperLib.Analysis.Quasiconformal.QuasiconformalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/QuasiconformalMap.lean) · 55 public theorems · 4 definitions · 931 lines

This module develops Väisälä's geometric theory of $K$-quasiconformal mappings between open subsets of $\mathbb{R}^n$ (J. Väisälä, *Lectures on $n$-Dimensional Quasiconformal Mappings*, §§13–15). We introduce curve families supported in a subset and pushforward curve families under arbitrary maps, establish $[0, 1]$-restriction invariance of admissible densities and conformal modulus, define geometric $K$-quasiconformal and quasiconformal mappings via two-sided conformal modulus bounds, prove their groupoid closure laws, open-subdomain restriction, and connecting-curve transport, and establish the $C^1$ diffeomorphism outer-dilatation modulus inequality, analytic-to-geometric quasiconformality, and conformal modulus invariance of Euclidean similarities and spherical inversions.

**Main declarations**

- `Metric.IsCurveFamilySupportedIn`, `Metric.pushforwardCurveFamily`, `Metric.image_domRestrict_Icc_pushforwardCurveFamily_connectingCurves`, `Metric.pushforwardCurveFamily_connectingCurves_homeomorph`: curve families supported in a subset, pushforward curve families $f_*(\Gamma)$, and connecting-curve transport.
- `MeasureTheory.admissibleDensities_eq_of_image_domRestrict_Icc`, `MeasureTheory.curvePModulus_eq_of_image_domRestrict_Icc`, `MeasureTheory.conformalModulusExt_eq_of_image_domRestrict_Icc`, `MeasureTheory.conformalModulusExt_pushforward_congr`, `MeasureTheory.conformalModulusExt_pushforward_connectingCurves`: $[0, 1]$-restriction invariance and pushforward congruence for curve modulus.
- `MeasureTheory.IsQuasiconformalMapOn`, `MeasureTheory.IsQuasiconformalOn`, `MeasureTheory.isQuasiconformalMapOn_iff_exists_homeomorph`: Väisälä's geometric $K$-quasiconformal and quasiconformal mappings on open subsets of $\mathbb{R}^n$ and the subtype-homeomorphism characterization.
- `MeasureTheory.IsQuasiconformalMapOn.mono_dilatation`, `MeasureTheory.isQuasiconformalMapOn_id`, `MeasureTheory.IsQuasiconformalMapOn.invFunOn`, `MeasureTheory.IsQuasiconformalMapOn.of_invOn`, `MeasureTheory.IsQuasiconformalMapOn.comp`, `MeasureTheory.IsQuasiconformalMapOn.isOpen_image`, `MeasureTheory.IsQuasiconformalMapOn.restrict_open`: groupoid and open-restriction laws.
- `MeasureTheory.conformalModulusExt_le_mul_of_contDiffOn`, `MeasureTheory.isQuasiconformalMapOn_of_contDiffOn`, `MeasureTheory.isQuasiconformalMapOn_add_continuousLinearEquiv`, `MeasureTheory.isQuasiconformalMapOn_similarity`, `MeasureTheory.isQuasiconformalMapOn_inversion`, `MeasureTheory.conformalModulusExt_pushforward_similarity`, `MeasureTheory.conformalModulusExt_pushforward_inversion`: $C^1$ diffeomorphism quasi-invariance and conformal invariance of similarities and spherical inversions.

**Literature-linked results**

- *theorem, close match* — Inversion, composition, domain restriction, and C1 diffeomorphism modulus quasi-invariance for geometric K-quasiconformal mappings. (55 declarations; Väisälä 1971; Heinonen & Koskela 1998)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Heinonen & Koskela 1998](https://doi.org/10.1007/bf02392747), *Quasiconformal maps in metric spaces with controlled geometry*


### Quasisymmetric Embeddings, Real-Line Welding Classes, and Planar Curves

`PaperLib.Analysis.Quasiconformal.Quasisymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/Quasisymmetric.lean) · 81 public theorems · 21 definitions · 992 lines

Foundational analytic and geometric predicates for quasisymmetric and asymptotically symmetric mappings between metric spaces, Muckenhoupt $A_\infty$ weights, the real-line homeomorphism hierarchy $\mathrm{SS}(\mathbb{R}) \subseteq \mathrm{SQS}(\mathbb{R}) \cap \mathrm{S}(\mathbb{R}) \subseteq \mathrm{QS}(\mathbb{R})$, and unbounded planar curve classes.

**Main declarations**

- **Metric-space embeddings**: `Metric.IsDistortionFun`, `Metric.IsQuasisymmetricWith`, `Metric.isQuasisymmetricWith_iff_div`, `Metric.IsQuasisymmetric`, `Metric.IsWeaklyQuasisymmetricWith`, `Metric.IsWeaklyQuasisymmetric`, `Metric.IsQuasisymmetric.isWeaklyQuasisymmetric`, `Metric.IsAsymptoticallySymmetric`, `Metric.IsWeaklyAsymptoticallySymmetric`, `Metric.IsAsymptoticallySymmetric.isWeaklyAsymptoticallySymmetric`, `Metric.isAsymptoticallySymmetric_id`, `Metric.not_isWeaklyQuasisymmetric_exp`.
- **Muckenhoupt $A_\infty$ weights**: `MeasureTheory.IsMuckenhouptAInfty`, `MeasureTheory.IsMuckenhouptAp.isMuckenhouptAInfty`, `MeasureTheory.isMuckenhouptAInfty_const`, `MeasureTheory.not_isMuckenhouptAInfty_zero`.
- **Real-line classes `QS(ℝ)`, `S(ℝ)`, `SQS(ℝ)`, `SS(ℝ)`**: `Real.IsIncreasingHomeo`, `Real.IsQuasisymmetricHomeoWith`, `Real.isQuasisymmetricHomeoWith_iff_div`, `Real.IsQuasisymmetricHomeo`, `Real.IsSymmetricHomeo`, `Real.IsLocallyACWithDeriv`, `Real.IsStronglyQuasisymmetricHomeo`, `Real.IsStronglySymmetricHomeo`, `Real.IsStronglySymmetricHomeo.isStronglyQuasisymmetricHomeo`, `Real.IsStronglySymmetricHomeo.isSymmetricHomeo`, `Real.isStronglySymmetricHomeo_id`, `Real.not_isQuasisymmetricHomeo_exp`.
- **Planar curve geometry**: `Complex.IsUnboundedJordanParam`, `Complex.IsQuasicircleUnbounded`, `Complex.IsAsymptoticallyConformalParam`, `Complex.IsLocallyRectifiableParam`, `Complex.IsChordArcParam`, `Complex.IsAsymptoticallySmoothParam`, `Complex.IsAsymptoticallySmoothParam.isAsymptoticallyConformalParam`, `Complex.isQuasicircleUnbounded_realAxis`, `Complex.isAsymptoticallySmoothParam_ofReal`, `Complex.isChordArcParam_ofReal`.

**Literature-linked results**

- *theorem, close match* — Inversion, composition, local-to-global metric quasisymmetry properties, and Muckenhoupt-weight characterizations on the real line. (81 declarations; Tukia & Väisälä 1980; Beurling & Ahlfors 1956; Heinonen & Koskela 1998)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Tukia & Väisälä 1980](https://doi.org/10.5186/aasfm.1980.0531), *Quasisymmetric embeddings of metric spaces*; [Beurling & Ahlfors 1956](https://doi.org/10.1007/bf02392360), *The boundary correspondence under quasiconformal mappings*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Heinonen & Koskela 1998](https://doi.org/10.1007/bf02392747), *Quasiconformal maps in metric spaces with controlled geometry*


### Ring $Q$-Homeomorphisms, Salimov's Integral Criterion, and Ball-Volume Lower Bounds

`PaperLib.Analysis.Quasiconformal.RingQHomeomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/RingQHomeomorphism.lean) · 31 public theorems · 2 definitions · 1,467 lines

Flags: 1 formalization caveat

Theory of ring $Q$-homeomorphisms with respect to the $p$-modulus ($p > 1$) in $\mathbb{R}^n$ ($n \ge 2$), following V. I. Ryazanov and E. A. Sevost'yanov (*Equicontinuous classes of ring $Q$-homeomorphisms*, Siberian Math. J. 48(6), 2007), O. Martio, V. Ryazanov, U. Srebro, and E. Yakubov (*Moduli in Modern Mapping Theory*, Springer, 2009), R. R. Salimov (*Estimation of the measure of the image of the ball*, Siberian Math. J. 53(4), 2012), and R. Salimov and B. Klishchuk (*An extremal problem for the volume functional*, Matematychni Studii 50(1), 2018).

**Main declarations**

- `MeasureTheory.sphericalMean`, `MeasureTheory.sphericalMean_def`, `MeasureTheory.sphericalMean_of_pos`, `MeasureTheory.sphericalMean_of_nonpos`, `MeasureTheory.sphericalMean_zero`, `MeasureTheory.sphericalMean_const`, `MeasureTheory.sphericalMean_mono`, `MeasureTheory.sphericalMean_le_of_ae_le`, `MeasureTheory.sphericalMean_congr_ae`, `MeasureTheory.Measurable.sphericalMean`, `MeasureTheory.setLIntegral_sphericalRing_mul_radial`.
- `MeasureTheory.closedBall_subset_of_lt_infEdist`, `MeasureTheory.infDist_frontier_pos_of_ne_univ`, `MeasureTheory.isOpen_image_of_continuousOn_of_injOn`, `MeasureTheory.closure_image_ball_eq`, `MeasureTheory.frontier_image_ball_eq`, `MeasureTheory.conformalPModulusExt_connectingCurves_image_domain_eq_ring`.
- `MeasureTheory.IsRingQHomeomorphismAt`, `MeasureTheory.isRingQHomeomorphismAt_def`, `MeasureTheory.isRingQHomeomorphismAt_iff`, `MeasureTheory.IsRingQHomeomorphismAt.congr`, `MeasureTheory.IsRingQHomeomorphismAt.restrict_open`, `MeasureTheory.isRingQHomeomorphismAt_of_continuousOn_injOn`, `MeasureTheory.isRingQHomeomorphismAt_id_one`, `MeasureTheory.isRingQHomeomorphismAt_id_unitBall_plane`, `MeasureTheory.not_isRingQHomeomorphismAt_id_zero_unitBall_plane`.
- `MeasureTheory.isRingQHomeomorphismAt_iff_modulus_le`, `MeasureTheory.isRingQHomeomorphismAt_iff_modulus_le_of_frontier_nonempty`, `MeasureTheory.isRingQHomeomorphismAt_iff_modulus_le_of_ne_univ`.
- `MeasureTheory.measure_real_image_ball_ge_of_isRingQHomeomorphismAt`, `MeasureTheory.measure_image_ball_ge_of_isRingQHomeomorphismAt`, `MeasureTheory.measure_real_image_ball_ge_of_isRingQHomeomorphismAt_of_isBounded`, `MeasureTheory.measure_image_ball_ge_of_isRingQHomeomorphismAt_of_isBounded`.

**Literature-linked results**

- *theorem, close match* — Salimov integral upper-modulus criteria and explicit ball-volume distortion lower bounds for ring Q-homeomorphisms. (31 declarations; Ryazanov & Sevost’yanov 2007; Smolovaya 2010; Vuorinen 1988)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Ryazanov & Sevost’yanov 2007](https://doi.org/10.1007/s11202-007-0111-4), *Equicontinuous classes of ring Q-homeomorphisms*; [Smolovaya 2010](https://doi.org/10.1007/s11253-010-0388-5), *Boundary behavior of ring Q-homeomorphisms in metric spaces*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Exact $p$-Moduli of Concentric Spherical Rings, Ball Condensers, and Punctures

`PaperLib.Analysis.Quasiconformal.SphericalPModulus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/SphericalPModulus.lean) · 16 public theorems · 0 definitions · 653 lines

This module establishes the variational $p$-modulus formulas ($p > 1$) for concentric spherical rings, ball condensers, and isolated punctures in $\mathbb{R}^n$ ($n \ge 1$), extending the conformal ($p = n$) case of `PaperLib.Analysis.Quasiconformal.SphericalRing` following J. Väisälä (*Lectures on $n$-Dimensional Quasiconformal Mappings*, §7.5) and F. W. Gehring (*Lipschitz mappings and the $p$-capacity of ring in $n$-space*, Ann. of Math. Studies 66, 1971, eq. (2)): unit-sphere surface area identifications via `Real.Gamma_add_one` and `Metric.volume_real_unitBall_euclideanSpace`; the exact $p$-modulus of concentric spherical rings and closed-form power laws for $p > n$ and $1 < p < n$; ball condenser $p$-moduli via Kuratowski entrance minorization; and vanishing $p$-modulus of punctured balls for $1 < p \le n$.

**Main declarations**

- `MeasureTheory.unitSphereArea_eq_metric`, `MeasureTheory.unitSphereArea_eq_mul_volume_real_unitBall`: surface area identifications.
- `MeasureTheory.conformalPModulusExt_sphericalRing`, `MeasureTheory.conformalPModulus_sphericalRing`, `MeasureTheory.conformalPModulusExt_sphericalRing_of_gt`, `MeasureTheory.conformalPModulus_sphericalRing_of_gt`, `MeasureTheory.conformalPModulusExt_sphericalRing_of_lt`, `MeasureTheory.conformalPModulus_sphericalRing_of_lt`: exact spherical ring $p$-moduli.
- `MeasureTheory.conformalPModulusExt_ballCondenser`, `MeasureTheory.conformalPModulus_ballCondenser`, `MeasureTheory.conformalPModulusExt_ballCondenser_of_gt`, `MeasureTheory.conformalPModulus_ballCondenser_of_gt`, `MeasureTheory.conformalPModulusExt_ballCondenser_of_lt`, `MeasureTheory.conformalPModulus_ballCondenser_of_lt`: ball condenser $p$-moduli.
- `MeasureTheory.conformalPModulusExt_puncturedBall_of_le`, `MeasureTheory.conformalPModulus_puncturedBall_of_le`: vanishing punctured-ball $p$-modulus.

**Literature-linked results**

- *theorem, close match* — Exact closed-form variational p-modulus formulas for concentric spherical rings, condenser annuli, and point-puncture families in Rn. (16 declarations; Väisälä 1971; Vuorinen 1988; Gehring 1961)

**Sources**: [Rickman 1993](https://doi.org/10.1007/978-3-642-78201-5), *Quasiregular Mappings*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*; [Gehring 1961](https://doi.org/10.1090/s0002-9947-1961-0132841-2), *Symmetrization of rings in space*


### Exact Moduli of Planar Rectangles, Concentric Spherical Rings, and Punctures

`PaperLib.Analysis.Quasiconformal.SphericalRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/SphericalRing.lean) · 54 public theorems · 10 definitions · 992 lines

Flags: 1 formalization caveat

This module establishes the Euclidean modulus evaluations anchoring geometric quasiconformal mapping theory (J. Väisälä, *Lectures on $n$-Dimensional Quasiconformal Mappings*, §7): axis-aligned planar rectangles and Rengel's formula $M_p(\Gamma_{\mathrm{rect}}(a, b)) = b / a^{p - 1}$; metric open spherical rings $R(r_1, r_2, x_0)$, unit-sphere surface area $\omega_{n - 1} = 2\pi^{n / 2} / \Gamma(n / 2)$, spherical surface integrals bridged to `TauCeti` normalized Hausdorff measure $\mathcal{H}^{n - 1}$, Kuratowski entrance minorization, and Tonelli's polar coarea formula; and exact conformal moduli $\omega_{n - 1} / (\log(r_2 / r_1))^{n - 1}$ of concentric spherical rings and ball condensers ($n \ge 2$) together with vanishing modulus for isolated punctures.

**Main declarations**

- `Metric.planarRect`, `Metric.planarRectCurves`, `Metric.planarHorizSeg`, `Metric.planarJumpCurve`, `MeasureTheory.conformalPModulusExt_planarRectCurves`, `MeasureTheory.conformalPModulus_planarRectCurves`, `MeasureTheory.conformalModulus_planarRectCurves`: planar rectangles and Rengel's formula.
- `Metric.sphericalRing`, `MeasureTheory.unitSphereArea`, `MeasureTheory.sphericalSurfaceLIntegral`, `Metric.curveFamilyMinorized_sphericalRing_entrance`, `MeasureTheory.setLIntegral_sphericalRing_eq_lintegral_sphericalSurfaceLIntegral`, `MeasureTheory.sphericalSurfaceLIntegral_eq_setLIntegral_euclideanHausdorffMeasure`: spherical rings, surface integrals, entrance minorization, and polar coarea.
- `MeasureTheory.conformalModulusExt_sphericalRing`, `MeasureTheory.conformalModulus_sphericalRing`, `MeasureTheory.conformalModulusExt_ballCondenser`, `MeasureTheory.conformalModulus_ballCondenser`, `MeasureTheory.conformalModulusExt_puncturedBall`, `MeasureTheory.conformalModulus_puncturedBall`: conformal moduli of spherical rings, ball condensers, and isolated punctures.

**Literature-linked results**

- *theorem, close match* — Exact conformal modulus evaluation for planar rectangles and concentric spherical rings via polar coarea integration. (54 declarations; Väisälä 1971; Gehring 1961; Vuorinen 1988)

**Sources**: [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Väisälä 1971](https://doi.org/10.1007/bfb0061216), *Lectures on n-Dimensional Quasiconformal Mappings*; [Gehring 1961](https://doi.org/10.1090/s0002-9947-1961-0132841-2), *Symmetrization of rings in space*; [Vuorinen 1988](https://doi.org/10.1007/bfb0077904), *Conformal Geometry and Quasiregular Mappings*


### Quasisymmetric, Asymptotically Conformal, and Chord-Arc Graphs of Zygmund and BMO Functions

`PaperLib.Analysis.Quasiconformal.ZygmundGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/ZygmundGraph.lean) · 19 public theorems · 1 definitions · 891 lines

This module studies the natural complex graph embedding $F(x) = x + i f(x)$ of a real-valued function $f \colon \mathbb{R} \to \mathbb{R}$, proving direct characterizations in Lean with standard axioms for Zygmund, little Zygmund, and locally absolutely continuous functions with $\mathrm{BMO}$ derivative.

**Main declarations**

- `Complex.graphEmbedding`: the graph embedding $x \mapsto x + i f(x)$ from $\mathbb{R}$ into $\mathbb{C}$, with real/imaginary projections, Euclidean distance formula, and embedding / unbounded Jordan curve criteria (`Complex.isEmbedding_graphEmbedding`, `Complex.isUnboundedJordanParam_graphEmbedding`).
- `Complex.isWeaklyQuasisymmetric_graphEmbedding_of_isZygmundWith`, `Complex.isQuasisymmetric_graphEmbedding_of_isZygmund`: every Zygmund function $f \in \Lambda_*(\mathbb{R})$ has a weakly quasisymmetric and globally quasisymmetric graph embedding (direct proof via logarithmic slope comparison).
- `Complex.isAsymptoticallySymmetric_graphEmbedding_of_isLittleZygmund`, `Complex.isAsymptoticallyConformalParam_graphEmbedding_of_isLittleZygmund`: every little Zygmund function $f \in \lambda_*(\mathbb{R})$ has an asymptotically symmetric and asymptotically conformal graph embedding.
- `Complex.eVariationOn_graphEmbedding_eq_integral`, `Complex.eVariationOn_graphEmbedding_le_integral`: exact arc-length formula $\mathrm{eVariationOn}(F, [a, b]) = \int_a^b \sqrt{1 + g(t)^2}\,dt$ for locally absolutely continuous functions with locally integrable derivative $g$.
- `Complex.isChordArcParam_graphEmbedding_of_memBMO`: if $f$ is locally absolutely continuous with $f' \in \mathrm{BMO}(\mathbb{R})$, then its graph embedding is a chord-arc parameterization.

**Literature-linked results**

- *theorem, close match* — Quasisymmetry, asymptotic conformality, and chord-arc geometry along complex graphs of Zygmund and BMO functions. (19 declarations; Zygmund 1945; Beurling & Ahlfors 1956; Tukia & Väisälä 1980)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Zygmund 1945](https://doi.org/10.1215/s0012-7094-45-01206-3), *Smooth functions*; [Gardiner & Lakic 2000](https://doi.org/10.1090/surv/076), *Quasiconformal Teichmüller Theory*; [Beurling & Ahlfors 1956](https://doi.org/10.1007/bf02392360), *The boundary correspondence under quasiconformal mappings*; [Tukia & Väisälä 1980](https://doi.org/10.5186/aasfm.1980.0531), *Quasisymmetric embeddings of metric spaces*


### Quasicircle Theorem for Graphs of Zygmund Functions

`PaperLib.Analysis.Quasiconformal.ZygmundQuasicircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quasiconformal/ZygmundQuasicircle.lean) · 3 public theorems · 14 definitions · 1,490 lines

This module proves that the planar graph $\Gamma_f = \{x + i f(x) : x \in \mathbb{R}\}$ of any Zygmund function $f \in \Lambda_*(\mathbb{R})$ is an unbounded quasicircle in $\mathbb{C}$ via an explicit elementary $C^1$-off-$\mathbb{R}$ quasiconformal homeomorphism constructed from a compactly supported polynomial mollifier.

**Main declarations**

- `Complex.isQuasicircleUnbounded_graph_of_isZygmund`: the graph `Set.range (fun x : ℝ ↦ (x : ℂ) + (f x : ℂ) * I)` of every Zygmund function `f : ℝ → ℝ` is an unbounded quasicircle.
- `Complex.isQuasicircleUnbounded_graphSet_of_isZygmund`: equivalent set-builder formulation for `{z : ℂ | z.im = f z.re}`.
- `Complex.isQuasicircleUnbounded_graph_abs`: concrete non-smooth positive witness showing that the graph of `abs : ℝ → ℝ` is an unbounded quasicircle.

**Literature-linked results**

- *theorem, close match* — Proof that the complex graph of any real Zygmund function is an unbounded planar quasicircle with explicit absolute-value model. (3 declarations; Zygmund 1945; Beurling & Ahlfors 1956; Tukia & Väisälä 1980)

**Sources**: [Iwaniec & Martin 2001](https://doi.org/10.1093/oso/9780198509295.001.0001), *Geometric Function Theory and Non-linear Analysis*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Zygmund 1945](https://doi.org/10.1215/s0012-7094-45-01206-3), *Smooth functions*; [Beurling & Ahlfors 1956](https://doi.org/10.1007/bf02392360), *The boundary correspondence under quasiconformal mappings*; [Tukia & Väisälä 1980](https://doi.org/10.5186/aasfm.1980.0531), *Quasisymmetric embeddings of metric spaces*


