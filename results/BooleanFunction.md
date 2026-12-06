# Boolean Function

Area `PaperLib.Analysis.BooleanFunction` of DeepMind's PaperLib: 43 modules, 1,945 public theorems, 291 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AaronsonAmbainis` | 19 | Coordinate Restrictions, the Aaronson–Ambainis Conjecture, and Adaptive Simulation |
| `Autocorrelation` | 72 | Discrete Autocorrelation, Poisson Summation, and Cryptographic Boolean Functions |
| `BanachCube` | 140 | Banach-Space-Valued Harmonic Analysis and the Eskenazis–Ivanisvili Conjectures on the Hypercube |
| `BilinearHypercontractivity` | 7 | Level-1 Bilinear Scheme Hypercontractivity over $\mathbb{F}_2$ |
| `BilinearSchemeFourier` | 42 | Bilinear Scheme Walsh–Fourier Analysis and Level-1 Projections over $\mathbb{F}_2$ |
| `BohnenblustHille` | 40 | The Discrete Bohnenblust–Hille Polynomial Inequality on the Boolean Hypercube |
| `BohnenblustHilleInterpolation` | 11 | Multilinear Ray-Shift Interpolation and Symmetric Mixed-Norm Reduction |
| `BooleanReverseHypercontractivity` | 4 | Reverse Hypercontractivity for the Boolean Hypercube Noise Semigroup |
| `ChaosAsymptotics` | 66 | Asymptotics of Elementary Symmetric Walsh Chaos and Optimal Hypercontractive Constants |
| `ChebyshevFourierGrowth` | 27 | Fourier Growth and Level Projections of Chebyshev Mean Polynomials |
| `ComplexHypercontractivity` | 33 | General Real and Complex Hypercontractivity on the Boolean Hypercube |
| `ComplexLaplacian` | 110 | Complex Hypercube Laplacian, Shifted Complex Powers, and Tail Spaces |
| `ComplexSpectral` | 127 | Complex Walsh–Fourier Spectral Calculus and Noise Semigroup on the Boolean Hypercube |
| `Convolution` | 39 | Convolution, Pointwise Products, and Bit-Flip Kernels on the Boolean Hypercube |
| `CorrelatedSources/Basic` | 80 | Correlated Boolean Sources, Level-$k$ Projections, and Output KL Divergence |
| `CorrelatedSources/Divergence` | 21 | Open Divergence and Fisher Information Conjectures on Correlated Boolean Sources |
| `CowlingCube` | 31 | Cowling's Imaginary-Power Bound on the Boolean Hypercube |
| `DirectedGradient` | 42 | Directed Hypercube Gradients, $L^1$ Monotonicity Distance, and Thresholding |
| `DirectedIsoperimetry` | 128 | Directed Hypercube Isoperimetry, Distance to Monotonicity, and Sensitivity Sharpness |
| `DirectedSplit` | 7 | Coordinate Splitting, Antipodal Switch Bounds, and the Directed Talagrand Inequality |
| `FigielProjection` | 23 | Figiel's Rademacher Projection Inequality on the Boolean Hypercube |
| `FourierEntropy` | 78 | Fourier Shannon Entropy, Fourier Min-Entropy, and the Fourier Entropy–Influence Conjecture |
| `GoldreichLevin` | 16 | The Goldreich–Levin Heavy-Fourier-Coefficient Algorithm on the Boolean Hypercube |
| `Hypercontractivity` | 33 | Bonami–Beckner Hypercontractivity and Bounded-Degree Moment Bounds |
| `Influence` | 44 | Maximal Influence, Edge-Isoperimetric Bridges, and the Kahn–Kalai–Linial Theorem |
| `InfluenceSq` | 4 | Kahn–Kalai–Linial Squared-Influence Inequality |
| `Junta` | 61 | Degree-One Stability and Junta Approximation on the Boolean Hypercube |
| `Majority` | 28 | Odd Majority Function, Exact Influences, and Asymptotic Total Influence |
| `NoiseOperator` | 76 | The Beckner–Ornstein–Uhlenbeck Noise Semigroup on the Boolean Hypercube |
| `NoiseSensitivity` | 5 | Quadratic Noise-Gradient Tensorization and the Eldan–Gross Sensitivity Inequality |
| `OneSidedSensitivity` | 7 | Subcube Restrictions, One-Sided Sensitivity, and One-Sided Undirected Talagrand Inequality |
| `PisierAnalyticity` | 11 | Pisier's Heat-Semigroup Analyticity Theorem for Rademacher $K$-Convex Banach Spaces |
| `PrefixBucket` | 34 | Prefix-Bucket Walsh–Fourier Weight Decompositions on the Boolean Hypercube |
| `ProductMarkov` | 16 | Finite Product Markov Semigroup and Power Norms |
| `ReverseHypercontractivity` | 1 | Mossel–Oleszkiewicz–Sen Reverse Hypercontractivity |
| `SensitivityPillars` | 12 | Canonical Sensitivity Pillars: Eldan–Gross and Directed Talagrand Inequalities |
| `SpectralCalculus` | 169 | Spectral Calculus on the Boolean Hypercube |
| `SpectralDecomposition` | 66 | Walsh–Fourier Spectral Norm and Signed Subspace Decompositions |
| `SubexponentialBohnenblustHille` | 11 | Unconditional Subexponential Discrete Bohnenblust–Hille and Level-$\ell$ $\ell_1$ Growth |
| `SubquadraticChaos` | 7 | Sub-Quadratic Self-Improving Homogeneous Walsh Chaos Bounds |
| `SymmetricGroup` | 96 | Boolean Functions, Polynomial Degree, and Dictators on the Symmetric Group |
| `Tribes` | 60 | Ben-Or–Linial Tribes Function and Asymptotic Sharpness of KKL |
| `TwoPoint` | 41 | Two-Point Hypercontractivity and Sharpness on the Boolean Hypercube |

### Coordinate Restrictions, the Aaronson–Ambainis Conjecture, and Adaptive Simulation

`PaperLib.Analysis.BooleanFunction.AaronsonAmbainis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/AaronsonAmbainis.lean) · 19 public theorems · 9 definitions · 1,099 lines

Flags: states conjecture(s)

Coordinate restrictions on finite Boolean hypercubes $(\mathrm{Fin}\,n \to \mathrm{Bool})$, the adaptive decision-tree approximation theorem from maximal coordinate influence due to S. Aaronson and A. Ambainis (*The need for structure in quantum speedups*, Theory of Computing 10(6), 133–166, 2014), the unconditional degree-$1$ variance-influence inequality, the polynomial degree bound for quantum query acceptance probabilities due to R. Beals, H. Buhrman, R. Cleve, M. Mosca, and R. de Wolf (*Quantum lower bounds by polynomials*, J. ACM 48(4), 778–797, 2001), and the implication from the Aaronson–Ambainis conjecture to classical decision-tree simulation of bounded-query quantum algorithms under standard Lean axioms.

**Main declarations**

- `BooleanFunction.restrictCoord`, `BooleanFunction.restrictCoord_def`, `BooleanFunction.restrictCoord_apply`, `BooleanFunction.abs_restrictCoord_le`, `BooleanFunction.cubeExpect_restrictCoord_avg`, `BooleanFunction.fourierCoeff_restrictCoord`, `BooleanFunction.HasFourierDegreeLE.restrictCoord`, `BooleanFunction.totalInf_restrictCoord_avg`, `BooleanFunction.HasFourierDegreeLE.totalInf_le_mul_cubeVar`: coordinate restrictions $f|_{x_i = b}$ on $\Omega_{n+1}$ and their expectation, Walsh–Fourier, degree, and influence identities.
- `BooleanFunction.IsRestrictionClosed`, `BooleanFunction.isRestrictionClosed_def`, `BooleanFunction.isRestrictionClosed_iff`, `BooleanFunction.exists_dtree_approx_of_maxCoordInf_ge`: restriction-closed function families and the Aaronson–Ambainis adaptive decision-tree approximation theorem.
- `BooleanFunction.AaronsonAmbainisConjecture`, `BooleanFunction.aaronsonAmbainisConjecture_def`, `BooleanFunction.aaronsonAmbainisConjecture_iff`, `BooleanFunction.aaronsonAmbainisConjecture_iff_exists_coord`, `BooleanFunction.HasFourierDegreeLE.cubeVar_sq_le_maxCoordInf`: the Aaronson–Ambainis maximal influence conjecture, its nonempty-coordinate attainment reformulation, and the unconditional degree-$1$ bound $\mathrm{Var}[p]^2 \le \max_i \mathrm{Inf}_i(p)$.
- `QuantumQuery.QuantumAlgorithm.hasFourierDegreeLE_prob`, `QuantumQuery.SimulationConjecture`, `QuantumQuery.simulationConjecture_def`, `QuantumQuery.simulationConjecture_iff`, `BooleanFunction.AaronsonAmbainisConjecture.imp_simulationConjecture`: the degree-$2T$ bound on quantum query acceptance probabilities, the classical decision-tree simulation conjecture for quantum query algorithms, and the deduction of simulation from the Aaronson–Ambainis conjecture.

**Literature-linked results**

- *conjecture, close match* — Open Aaronson-Ambainis conjecture asserting a universal polynomial lower bound on maximal coordinate influence in terms of variance and Fourier degree. (1 declaration; Aaronson 2008; Nisan & Szegedy 1992)
- *conjecture, close match* — Open quantum query simulation conjecture asserting polynomial-depth deterministic decision-tree approximation of bounded-query quantum algorithms on most inputs. (1 declaration; Aaronson 2008; Nisan & Szegedy 1992)

**Sources**: [Aaronson 2008](https://doi.org/10.1109/focs.2008.91), *The Polynomial Method in Quantum and Classical Computing*; [Nisan & Szegedy 1992](https://doi.org/10.1145/129712.129757), *On the degree of Boolean functions as real polynomials*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Discrete Autocorrelation, Poisson Summation, and Cryptographic Boolean Functions

`PaperLib.Analysis.BooleanFunction.Autocorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Autocorrelation.lean) · 72 public theorems · 17 definitions · 1,274 lines

Discrete autocorrelation on finite $\mathbb{F}_2$-vector spaces, coordinate-space Walsh–Fourier transforms, Wiener–Khintchine identities, first-order and restriction Poisson summation formulas, and autocorrelation/spectral characterizations of propagation-characteristic, balanced, resilient, and bent Boolean functions over $\mathrm{ZMod}\,2$.

**Main declarations**

- `BooleanFunction.autoCorrG`, `autoCorrG_zero`, `abs_autoCorrG_le_one`, `autoCorrG_add_const`, `autoCorrG_eq_one_sub_two_mul_prob`, `autoCorrG_eq_one_iff`, `autoCorrG_eq_one_sub_two_div_card_mul_hammingDist`, `walshFourier_zmod2Sign_sq_eq_walshFourier_autoCorrG`, `autoCorrG_eq_sum_walshFourier_sq`: discrete autocorrelation on $\mathbb{F}_2$-vector spaces and Wiener–Khintchine identities.
- `BooleanFunction.zmodFourier`, `zmodWalshTransform`, `zmodAutoCorr`, `zmodWalshTransform_fin_eq`, `zmodFourier_inversion`, `sum_zmodFourier_mul`, `sum_zmodWalshTransform_sq`, `abs_zmodWalshTransform_le_one`, `zmodWalshTransform_sq_eq_one_iff`, `abs_zmodWalshTransform_eq_one_iff`, `zmodWalshTransform_zero_eq_one_sub_two_mul_prob`, `wienerKhintchine_zmodWalshTransform`, `zmodAutoCorr_eq_sum_zmodWalshTransform_sq`: coordinate-space Fourier/Walsh/autocorrelation calculus on $\iota \to \mathrm{ZMod}\,2$.
- `BooleanFunction.poissonSummation_f2`, `sum_zmodWalshTransform_sq_submodule`, `restrictZMod`, `sum_zmodAutoCorr_restrict_eq`, `sum_zmodWalshTransform_sq_restrict`: first-order and restriction Poisson summation formulas and coordinate restrictions.
- `BooleanFunction.SatisfiesPC`, `IsResilient`, `IsZModBalanced`, `IsZModBent`, `isZModBalanced_iff_two_mul_card`, `zmodWalshTransform_eq_zero_iff_isZModBalanced`, `isZModBent_iff_isBentFunction`, `IsZModBent.even_card`, `exists_isZModBent_fin_iff_even`, `exists_isZModBent_iff_even`, `isZModBent_iff_forall_ne_zero_zmodAutoCorr_eq_zero`, `IsZModBent.satisfiesPC`, `satisfiesPC_iff_isZModBent`, `isResilient_iff_forall_restrictZMod_balanced`: cryptographic classes, Walsh–balancedness characterization, combinatorial bentness bridge, even-dimension existence criterion for bent functions, autocorrelation bentness, and Sarkar's characterization.
- `BooleanFunction.andTwoZMod`, `isZModBent_andTwoZMod`, `satisfiesPC_two_andTwoZMod`, `xorTwoZMod`, `isResilient_one_xorTwoZMod`, `not_isZModBent_xorTwoZMod`, `not_satisfiesPC_one_const_zero`, `not_isZModBalanced_const_zero`: separating witnesses.

**Sources**: [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*; [Preneel, Van Leekwijck, Van Linden et al. 1991](https://doi.org/10.1007/3-540-46877-3_14), *Propagation Characteristics of Boolean Functions*; [Logachev, Sal'nikov & Yashchenko 2012](https://doi.org/10.1090/mmono/241), *Boolean Functions in Coding Theory and Cryptography*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Banach-Space-Valued Harmonic Analysis and the Eskenazis–Ivanisvili Conjectures on the Hypercube

`PaperLib.Analysis.BooleanFunction.BanachCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BanachCube.lean) · 140 public theorems · 18 definitions · 1,126 lines

Flags: states conjecture(s)

Vector-valued uniform expectations, $L^p(\Omega_\iota; E)$ Bochner norms, Walsh–Fourier inversion, bounded Fourier degree, hypercube Laplacian $\Delta_E$, heat/reverse-heat group $e^{-t\Delta_E}$ ($L^p$ contractivity, Banach Taylor bounds), Rademacher $K$-convexity, heat analyticity, and the open Eskenazis–Ivanisvili conjectures with Hilbert-space validity, sharpness, and equivalence.

**Main declarations**

- `cubeExpectB`, `norm_cubeExpectB_le`, `integral_uniformCubeMeasure_eq_cubeExpectB`.
- `cubeLpNormB`, `cubeLpNormB_mono`, `cubeLpNormB_add_le`, `cubeLpNormB_sum_le`, `cubeLpNormB_real_eq`, `cubeLpNormB_complex_eq`.
- `fourierCoeffB`, `fourier_inversion_B`, `eq_of_fourierCoeffB_eq`, `HasFourierDegreeLEB`, `hasFourierDegreeLEB_real_iff`, `hasFourierDegreeLEB_complex_iff`, `parseval_innerProductSpace`.
- `partialDiffB`, `cubeLaplacianB`, `fourierCoeffB_cubeLaplacianB`, `cubeLaplacianB_real_eq`, `cubeLaplacianB_eq_sum_partialDiffB`, `fourierCoeffB_iterate_cubeLaplacianB`.
- `cubeHeatOpB`, `fourierCoeffB_cubeHeatOpB`, `cubeHeatOpB_add`, `cubeHeatOpB_neg_cancel`, `cubeLaplacianB_cubeHeatOpB`, `cubeHeatOpB_complex_eq`, `cubeHeatOpB_eq_sum_noiseKernel`, `norm_cubeHeatOpB_le`, `cubeLpNormB_cubeHeatOpB_le`, `cubeHeatOpB_neg_eq_tsum`, `cubeLpNormB_cubeHeatOpB_neg_le`.
- `rademacherProjB`, `HasRademacherKConvexity`, `IsRademacherKConvex`, `innerProductSpace_hasRademacherKConvexity`, `hasRademacherKConvexity_complex`, `not_hasRademacherKConvexity_of_lt_one`.
- `HasCubeHeatAnalyticBound`, `innerProductSpace_hasCubeHeatAnalyticBound_two`, `not_hasCubeHeatAnalyticBound_of_neg`, `not_hasCubeHeatAnalyticBound_of_lt_exp_neg_one`.
- `HasCubeBernsteinMarkovBound`, `HasCubeHeatLowerBound`, `EskenazisIvanisviliConjecture1For`, `EskenazisIvanisviliConjecture2For`, `EskenazisIvanisviliConjecture1`, `EskenazisIvanisviliConjecture2`, `innerProductSpace_hasCubeBernsteinMarkovBound_two`, `innerProductSpace_hasCubeHeatLowerBound_two`, `not_hasCubeBernsteinMarkovBound_of_lt_one`, `not_hasCubeHeatLowerBound_of_lt_one`, `hasCubeHeatLowerBound_of_hasCubeBernsteinMarkovBound`, `eskenazisIvanisviliConjecture2For_of_conjecture1For`, `eskenazisIvanisviliConjecture2_of_conjecture1`, `hasCubeBernsteinMarkovBound_of_hasCubeHeatLowerBound`, `eskenazisIvanisviliConjecture1For_iff_conjecture2For`.

**Literature-linked results**

- *conjecture, close match* — Open space-indexed Eskenazis-Ivanisvili Conjecture 1 asserting dimension-free Lp hypercube Bernstein-Markov bounds for a normed space E. (1 declaration; Pisier 1982; Borell 1979)
- *conjecture, close match* — Open space-indexed Eskenazis-Ivanisvili Conjecture 2 asserting dimension-free Lp hypercube heat-semigroup lower bounds for a normed space E. (1 declaration; Pisier 1982; Borell 1979)
- *conjecture, close match* — Open global Eskenazis-Ivanisvili Conjecture 1 asserting dimension-free Lp hypercube Bernstein-Markov bounds across all Rademacher K-convex Banach spaces. (1 declaration; Pisier 1982; Borell 1979)
- *conjecture, close match* — Open global Eskenazis-Ivanisvili Conjecture 2 asserting dimension-free Lp hypercube heat-semigroup lower bounds across all Rademacher K-convex Banach spaces. (1 declaration; Pisier 1982; Borell 1979)

**Sources**: [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [Borell 1979](https://doi.org/10.1007/bfb0070847), *On the integrability of Banach space valued Walsh polynomials*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Level-1 Bilinear Scheme Hypercontractivity over $\mathbb{F}_2$

`PaperLib.Analysis.BooleanFunction.BilinearHypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BilinearHypercontractivity.lean) · 7 public theorems · 4 definitions · 1,353 lines

This module proves the Khot–Minzer–Safra level-1 hypercontractive inequality on matrix spaces $M_{n \times \ell}(\mathbb{F}_2)$ for basis-invariant $(1, \eta)$-pseudorandom Boolean functions, via a balanced-quadruple decomposition of the fourth moment $\mathbb{E}[(P_{=1} f)^4]$ and two-step Cauchy–Schwarz interpolation. It also constructs concrete non-vacuity and separation witnesses.

**Main declarations**

- `BooleanFunction.bilinear_level_one_l4_pow_four_le`, `BooleanFunction.bilinear_level_one_l2_sq_pow_four_le`: the fourth-moment bound $\mathbb{E}[(P_{=1} f)^4] \le 9 y^2 + 2 \eta^2 y$ (with $y = \mathbb{E}[(P_{=1} f)^2]$) and the Cauchy–Schwarz inequality $\mathbb{E}[(P_{=1} f)^2]^4 \le \mathbb{E}[f]^3\,\mathbb{E}[(P_{=1} f)^4]$.
- `BooleanFunction.bilinear_level_one_l2_sq_le_sqrt`, `BooleanFunction.bilinear_level_one_l2_sq_le`: the Khot–Minzer–Safra level-1 hypercontractive bounds $\mathbb{E}[(P_{=1} f)^2] \le 5 \eta^{1/2} \mathbb{E}[f]$ and $\mathbb{E}[(P_{=1} f)^2] \le 2^{10} \eta^{1/4} \mathbb{E}[f]$.
- `BooleanFunction.exists_isLevelOnePseudorandom_witness`, `BooleanFunction.exists_not_isBasisInvariant`, `BooleanFunction.exists_not_isLevelOnePseudorandom`: explicit $3 \times 2$ non-vacuity witness and $2 \times 2$ separation witnesses showing independence of the Boolean, basis-invariance, and pseudorandomness hypotheses.

**Sources**: [Khot, Minzer & Safra 2023](https://doi.org/10.4007/annals.2023.198.1.1), *Pseudorandom sets in Grassmann graph have near-perfect expansion*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Bilinear Scheme Walsh–Fourier Analysis and Level-1 Projections over $\mathbb{F}_2$

`PaperLib.Analysis.BooleanFunction.BilinearSchemeFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BilinearSchemeFourier.lean) · 42 public theorems · 11 definitions · 1,021 lines

This module develops Walsh–Fourier analysis on matrix spaces $M_{n \times \ell}(\mathbb{F}_2)$ (viewed as bilinear schemes over $\mathbb{F}_2$), establishes the outer-product parameterization of rank-1 matrices, proves Parseval and orthogonality identities for the level-1 Fourier projection $P_{=1} f$, and derives the Khot–Minzer–Safra hyperplane and fourth-moment column-margin bounds for basis-invariant $(1, \eta)$-pseudorandom Boolean functions.

**Main declarations**

- `BooleanFunction.matrixDotEquiv`, `BooleanFunction.rankOneMatrix`, `BooleanFunction.rank_rankOneMatrix_eq_one`, `BooleanFunction.rank_eq_one_iff_exists_rankOneMatrix`, `BooleanFunction.rankOneMatrix_injective`, `BooleanFunction.rankOneMatrix_eq_iff`, `BooleanFunction.rankOneMatrix_dot_mul_right`, `BooleanFunction.matrixDotEquiv_rankOneMatrix_eq_dotProduct`, `BooleanFunction.sum_rankOne_eq_subtype`: canonical duality pairing on $M_{n \times \ell}(\mathbb{F}_2)$ and parameterization of rank-1 matrices as outer products $u \otimes v$ ($u \neq 0$, $v \neq 0$).
- `BooleanFunction.bilinExpect`, `BooleanFunction.bilinearLevelOneProj`, `BooleanFunction.IsBasisInvariant`, `BooleanFunction.IsLevelOnePseudorandom`: expectation on $M_{n \times \ell}(\mathbb{F}_2)$, the level-1 Fourier projection $P_{=1} f$, right $\mathrm{GL}_\ell(\mathbb{F}_2)$-invariance, and $(1, \eta)$-pseudorandomness with respect to single columns and column-in-hyperplane subcodes.
- `BooleanFunction.bilinExpect_bilinearLevelOneProj_sq`, `BooleanFunction.bilinExpect_mul_bilinearLevelOneProj`, `BooleanFunction.bilinExpect_bilinearLevelOneProj_sq_le`, `BooleanFunction.bilinExpect_bilinearLevelOneProj_sq_le_expect`, `BooleanFunction.walshFourier_rankOne_eq_of_isBasisInvariant`: Parseval/orthogonality identities and invariance of rank-1 Walsh–Fourier coefficients.
- `BooleanFunction.bilinExpect_le_of_isLevelOnePseudorandom`, `BooleanFunction.mul_abs_walshFourier_rankOne_le_of_isLevelOnePseudorandom`, `BooleanFunction.bilinear_rankOne_col_fourth_moment_le`: global expectation bound $\mathbb{E}[f] \le \eta$, hyperplane coefficient bound $(2^\ell - 1)|\widehat{f}(u \otimes v)| \le \eta$, and single-column fourth-moment bound.

**Sources**: [Khot, Minzer & Safra 2023](https://doi.org/10.4007/annals.2023.198.1.1), *Pseudorandom sets in Grassmann graph have near-perfect expansion*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Logachev, Sal'nikov & Yashchenko 2012](https://doi.org/10.1090/mmono/241), *Boolean Functions in Coding Theory and Cryptography*


### The Discrete Bohnenblust–Hille Polynomial Inequality on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.BohnenblustHille` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BohnenblustHille.lean) · 40 public theorems · 9 definitions · 1,434 lines

Flags: 2 formalization caveats

Formalizes the discrete Bohnenblust–Hille inequality for real bounded-degree polynomials on the Boolean hypercube $(\iota \to \mathrm{Bool}) \to \mathbb{R}$, proved under standard Lean axioms by combining the affine coordinate maximum principle for multilinear extensions, multilinear polarization, the multilinear Bohnenblust–Hille inequality `TauCeti.bh_multilinearMap_rpow_le` at exponent $\frac{2d}{d + 1}$, and Figiel's Rademacher projection inequality:

1. **Multilinear extension of homogeneous level-$k$ Walsh polynomials (`levelMultilinearEval`)**: extension of $f^{=k}$ to $\iota \to \mathbb{R}$ and the affine coordinate maximum principle `|levelMultilinearEval k f z| ≤ ‖fourierLevelProj k f‖` on $[-1, 1]^\iota$.
2. **Symmetric multilinear form and polarization (`symmLevelCoeff`, `levelMultilinearForm`)**: diagonal reduction to `levelMultilinearEval`, permutation symmetry, the general multilinear polarization identity over $\mathrm{Fin}\,k \to \mathrm{Bool}$, and the operator-norm bound `|levelMultilinearForm k f y| ≤ (k ^ k / k!) * ‖fourierLevelProj k f‖` on the unit ball of $\mathrm{Fin}\,n \to \mathbb{R}$.
3. **Homogeneous and full discrete Bohnenblust–Hille inequalities**: finite $\ell_q \le \ell_p$ monotonicity, homogeneous level-$k$ $\ell_{2k / (k + 1)}$ coefficient bounds, the explicit bounded-degree bound with `bhPolyConst d`, the sharp degree-1 bound, and the optimal dimension-free Bohnenblust–Hille constant `discreteBohnenblustHilleConst d` ($\ge 1$, $= 1$ at $d = 1$) with its least-constant characterization.
4. **Non-vacuity and sharpness witnesses**: exact degree-1 attainment on `Fin 2 → Bool`, nontrivial degree-2 Hadamard/Walsh witness establishing `√2 ≤ discreteBohnenblustHilleConst 2`, necessity of `HasFourierDegreeLE d f`, and Kahane–Salem–Zygmund sharpness proving that `2 * d / (d + 1)` is the least dimension-free exponent for every $d \ge 1$.

**Main declarations**

- `BooleanFunction.levelMultilinearEval`, `BooleanFunction.levelMultilinearEval_def`, `BooleanFunction.levelMultilinearEval_boolSign`, `BooleanFunction.abs_levelMultilinearEval_le_norm`: multilinear extension of $f^{=k}$ and affine coordinate maximum principle on $[-1, 1]^\iota$.
- `BooleanFunction.symmLevelCoeff`, `BooleanFunction.levelMultilinearForm`, `BooleanFunction.levelMultilinearForm_single`, `BooleanFunction.levelMultilinearForm_diag`, `BooleanFunction.levelMultilinearForm_comp_perm`, `BooleanFunction.multilinear_polarization`, `BooleanFunction.abs_levelMultilinearForm_le`: symmetric multilinear representation, polarization identity, and operator-norm bound.
- `BooleanFunction.sum_abs_rpow_le_of_le`, `BooleanFunction.sum_univ_abs_rpow_le_of_le`, `BooleanFunction.sum_powersetCard_rpow_fourierCoeff_le`, `BooleanFunction.bhPolyConst`, `BooleanFunction.one_le_bhPolyConst`, `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le`, `BooleanFunction.HasFourierDegreeLE.sum_abs_fourierCoeff_le_norm`: $\ell_q \le \ell_p$ monotonicity, level-$k$ and full discrete Bohnenblust–Hille inequalities, and sharp degree-1 bound.
- `BooleanFunction.discreteBohnenblustHilleConst`, `BooleanFunction.one_le_discreteBohnenblustHilleConst`, `BooleanFunction.discreteBohnenblustHilleConst_le_bhPolyConst`, `BooleanFunction.discreteBohnenblustHilleConst_le_of_forall`, `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le_sharp`, `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le_sharp_of_le_card`, `BooleanFunction.discreteBohnenblustHilleConst_one`: optimal dimension-free Bohnenblust–Hille constant and sharp discrete Bohnenblust–Hille inequality.
- `BooleanFunction.exists_d_one_bohnenblustHille_attainment`, `BooleanFunction.exists_d_two_bohnenblustHille_witness`, `BooleanFunction.sqrt_two_le_discreteBohnenblustHilleConst_two`, `BooleanFunction.not_forall_sum_rpow_fourierCoeff_le_without_degree`, `BooleanFunction.not_forall_sum_rpow_fourierCoeff_le_sharp_without_degree`, `BooleanFunction.not_exists_const_forall_sum_rpow_fourierCoeff_le_of_lt_bhExponent`: non-vacuity, lower bound on $B_2$, degree-hypothesis sharpness, and exponent optimality.

**Sources**: [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1016/j.jfa.2018.05.009), *Bohr's phenomenon for functions on the Boolean cube*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1007/s00208-018-1756-y), *On the Fourier spectrum of functions on Boolean cubes*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Blei 2001](https://doi.org/10.1017/cbo9780511543012), *Analysis in Integer and Fractional Dimensions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Multilinear Ray-Shift Interpolation and Symmetric Mixed-Norm Reduction

`PaperLib.Analysis.BooleanFunction.BohnenblustHilleInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BohnenblustHilleInterpolation.lean) · 11 public theorems · 7 definitions · 1,209 lines

This module develops the analytical interpolation ingredients for subexponential discrete Bohnenblust–Hille bounds on the Boolean hypercube $(\iota \to \mathrm{Bool}) \to \mathbb{R}$:

1. **Full multilinear extension and ray-shifted Chebyshev projection (`fullMultilinearEval`, `rayShiftBranchCoeff`, `rayShiftProj`)**: extension of arbitrary Boolean functions to $\iota \to \mathbb{R}$ satisfying the affine coordinate maximum principle `|fullMultilinearEval f z| ≤ ‖f‖`, together with the Defant–Mastyło–Pérez ray polynomial $\sum_{|S| \le d} \widehat{f}(S) \prod_{i \in S} ((1 - r)\sigma(y_i) + t \sigma(x_i))$ and its Markov–Chebyshev level-$k$ projection bound `HasFourierDegreeLE.abs_rayShiftProj_le`.
2. **Symmetric iterated Blei mixed-norm inequality (`Real.blei_mixed_norm_symm_le`, `Real.blei_mixed_norm_iterated_le`, `sum_powersetCard_rpow_fourierCoeff_le_mixed`)**: inductive coordinate peeling for permutation-invariant nonnegative tensors, reducing level-$m$ $\ell_{2m/(m+1)}$ norms to mixed $\ell_{2k/(k+1)}(\ell_2)$ norms over $(U, V)$ splits with $|U| = k$, $|V| = m - k$.
3. **Hypercontractive mixed-norm level bound (`sum_powersetCard_rpow_fourierCoeff_le_hypercontractive`)**: combining the iterated Blei mixed-norm reduction, Parseval, $(2, 2k/(k+1))$ hypercontractivity for degree-$(d - k)$ polynomials, homogeneous level-$k$ Bohnenblust–Hille, and the ray-shifted Chebyshev bound.

**Main declarations**

- `BooleanFunction.fullMultilinearEval`, `BooleanFunction.fullMultilinearEval_boolSign`, `BooleanFunction.abs_fullMultilinearEval_le_norm`: full multilinear extension and affine coordinate maximum principle on $[-1, 1]^\iota$.
- `BooleanFunction.rayShiftBranchCoeff`, `BooleanFunction.rayShiftProj`, `BooleanFunction.HasFourierDegreeLE.abs_rayShiftProj_le`: ray-shifted degree-$(d - k)$ branches and uniform $L^\infty$ Chebyshev bound.
- `Real.blei_mixed_norm_symm_le`, `Real.blei_mixed_norm_iterated_le`: symmetric single-step and iterated Blei mixed-norm inequalities.
- `BooleanFunction.sum_powersetCard_rpow_fourierCoeff_le_mixed`, `BooleanFunction.sum_powersetCard_rpow_fourierCoeff_le_hypercontractive`: mixed-norm and hypercontractive level-$m$ discrete Bohnenblust–Hille bounds.

**Sources**: [Defant, Mastyło & Pérez 2018](https://doi.org/10.1007/s00208-018-1756-y), *On the Fourier spectrum of functions on Boolean cubes*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1016/j.jfa.2018.05.009), *Bohr's phenomenon for functions on the Boolean cube*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Blei 2001](https://doi.org/10.1017/cbo9780511543012), *Analysis in Integer and Fractional Dimensions*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Reverse Hypercontractivity for the Boolean Hypercube Noise Semigroup

`PaperLib.Analysis.BooleanFunction.BooleanReverseHypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/BooleanReverseHypercontractivity.lean) · 4 public theorems · 0 definitions · 321 lines

Specialization of `BooleanFunction.mos_reverse_hypercontractivity` to the uniform two-point product Bernoulli($1/2$) space $(\iota \to \mathrm{Bool}, 2^{-|\iota|})$ and the Beckner–Ornstein–Uhlenbeck noise operator `BooleanFunction.noiseOp`:

- **Product-to-hypercube bridge**: equivalence of `prodMarkovExpect` with `cubeExpect` (`prodMarkovExpect_bool_eq_cubeExpect`) and of `prodMarkovOp` at $t = \log(1/\vartheta)$ with `noiseOp θ` (`prodMarkovOp_bool_eq_noiseOp`).
- **Negative-moment reverse hypercontractivity & threshold optimality**: for $0 < \vartheta < 1$, $s = \vartheta^{-1/2} - 1$, and strictly positive $f : (\iota \to \mathrm{Bool}) \to (0, \infty)$ with $\mathbb{E}[f] = 1$, $\mathbb{E}[(T_\vartheta f)^{-s}] \le \mathbb{E}[f^2]$ (`reverse_hypercontractivity_noiseOp`), together with an explicit witness showing that $\mathbb{E}[(T_\vartheta f)^{-s'}]$ can exceed $\mathbb{E}[f^2]$ for $s' > \log 4 / \log(1 / (1 - \vartheta))$ (`exists_cubeExpect_noiseOp_neg_rpow_gt`).

**Main declarations**

- `BooleanFunction.prodMarkovExpect_bool_eq_cubeExpect`, `BooleanFunction.prodMarkovOp_bool_eq_noiseOp`, `BooleanFunction.reverse_hypercontractivity_noiseOp`, `BooleanFunction.exists_cubeExpect_noiseOp_neg_rpow_gt`.

**Sources**: [Mossel, Oleszkiewicz & Sen 2013](https://doi.org/10.1007/s00039-013-0229-4), *On Reverse Hypercontractivity*; [Borell 1982](https://doi.org/10.1007/bf01318906), *Positivity improving operators and hypercontractivity*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Asymptotics of Elementary Symmetric Walsh Chaos and Optimal Hypercontractive Constants

`PaperLib.Analysis.BooleanFunction.ChaosAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ChaosAsymptotics.lean) · 66 public theorems · 7 definitions · 1,131 lines

Flags: 1 formalization caveat

Elementary symmetric Rademacher chaos on $\{0, 1\}^n$, its exact three-term recurrence matching probabilists' Hermite polynomials, the central limit theorem for normalized Rademacher sums via Lévy's continuity theorem, exact $L^p$ convergence to $\|h_d\|_{L^p(\gamma)}$ for all $p > 0$, Gaussian Hermite hypercontractivity and Larsson-Cohn's limit for $q \ge 2$, and the optimal dimension-free homogeneous Walsh chaos constant $C_{p, q}(d)$.

**Main declarations**

- Chaos & recurrence: `rademacherSum`, `elemSymmRaw`, `elemSymmWalshChaosReal`, `elemSymmWalshChaos`, `mul_elemSymmRaw_add_two`, `cubeLpNorm_two_elemSymmWalshChaosReal`, `cubeLpNormC_two_elemSymmWalshChaos`, `isWalshHomogeneous_elemSymmWalshChaos`.
- Polynomial family & Hermite limit: `elemSymmPoly`, `eval_elemSymmPoly_rademacherSum`, `tendsto_coeff_elemSymmPoly`, `tendsto_pow_div_factorial_mul_choose`, `elemSymmWalshChaosReal_sub_normHermite_eq_sum`.
- Rademacher CLT & $L^p$ convergence: `charFun_map_rademacherSum_div_sqrt`, `tendsto_cos_div_sqrt_pow`, `tendsto_map_rademacherSum_div_sqrt`, `tendsto_cubeExpect_comp_rademacherSum_div_sqrt`, `tendsto_cubeExpect_abs_normHermite_rpow_rademacherSum`, `tendsto_cubeLpNorm_elemSymmWalshChaosReal`, `tendsto_cubeLpNormC_elemSymmWalshChaos`.
- Gaussian Hermite asymptotics: `normHermiteLpNorm_le_rpow_of_two_le`, `tendsto_normHermiteLpNorm_rpow_one_div`.
- Optimal Walsh chaos constant: `walshChaosRatioSet`, `optimalWalshChaosConst`, `HasFourierDegreeLEC.cubeLpNormC_le_sqrt_two_mul`, `bddAbove_walshChaosRatioSet`, `optimalWalshChaosConst_le_iff`, `cubeLpNormC_le_optimalWalshChaosConst_mul`, `normHermiteLpNorm_div_le_optimalWalshChaosConst`, `eventually_exists_isWalshHomogeneous_gt_of_lt_sub_one`, `eventually_exists_isWalshHomogeneous_gt_of_lt_div`, `tendsto_optimalWalshChaosConst_rpow_one_div_of_le_sub_one`, `tendsto_optimalWalshChaosConst_rpow_one_div_of_le_div`, `tendsto_optimalWalshChaosConst_two_rpow_one_div`.

**Sources**: [Kwapień 1987](https://doi.org/10.1214/aop/1176992081), *Decoupling Inequalities for Polynomial Chaos*; [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Fourier Growth and Level Projections of Chebyshev Mean Polynomials

`PaperLib.Analysis.BooleanFunction.ChebyshevFourierGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ChebyshevFourierGrowth.lean) · 27 public theorems · 3 definitions · 928 lines

Flags: 1 formalization caveat

Connects powers of the Rademacher coordinate sum $S_n(x)^m$ on $\{0, 1\}^n$ with the odd-multiplicity support `Finset.oddMultFinset` of tuples $\sigma : \mathrm{Fin}\,m \to \mathrm{Fin}\,n$, derives exact vanishing, self-degree, and upper bounds for the tuple counts $\#\{\sigma \mid \#(\mathrm{oddMultFinset}\,\sigma) = l\}$, and applies these to the Chebyshev mean functions $H_{k, n}(x) := T_k(S_n(x) / n)$.

**Main declarations**

- Rademacher power – `Finset.oddMultFinset` bridge: `BooleanFunction.rademacherSum_pow_eq_sum_walshChar`, `BooleanFunction.fourierCoeff_rademacherSum_pow`, `BooleanFunction.fourierLevelProj_rademacherSum_pow_false`.
- Odd-multiplicity support cardinality counts: `BooleanFunction.card_filter_card_oddMultFinset_eq_of_lt`, `BooleanFunction.card_filter_card_oddMultFinset_eq_of_odd`, `BooleanFunction.card_filter_card_oddMultFinset_self`, `BooleanFunction.card_filter_card_oddMultFinset_le`.
- Chebyshev mean polynomials and Fourier level growth: `BooleanFunction.chebyshevMeanSum`, `BooleanFunction.hasFourierDegreeLE_chebyshevMeanSum`, `BooleanFunction.norm_chebyshevMeanSum_le_one`, `BooleanFunction.chebyshevMeanSum_false`, `BooleanFunction.fourierCoeff_chebyshevMeanSum_eq_of_card_eq`, `BooleanFunction.chebyshevMeanCoeff`, `BooleanFunction.fourierCoeff_chebyshevMeanSum_eq`, `BooleanFunction.chebyshevMeanCoeff_eq_zero_of_odd`, `BooleanFunction.fourierLevelProj_chebyshevMeanSum_false`, `BooleanFunction.chebyshevGrowthConst`, `BooleanFunction.abs_fourierLevelProj_chebyshevMeanSum_sub_coeff_le`, `BooleanFunction.tendsto_fourierLevelProj_chebyshevMeanSum`, `BooleanFunction.chebyshevMeanCoeff_ne_zero_eventually`.
- Non-vacuity and sharpness witnesses: `BooleanFunction.chebyshevMeanSum_two_four_witness`, `BooleanFunction.chebyshevMeanSum_one_zero_false_ne_one`.

**Sources**: [Defant, Mastyło & Pérez 2018](https://doi.org/10.1007/s00208-018-1756-y), *On the Fourier spectrum of functions on Boolean cubes*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1016/j.jfa.2018.05.009), *Bohr's phenomenon for functions on the Boolean cube*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*


### General Real and Complex Hypercontractivity on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.ComplexHypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ComplexHypercontractivity.lean) · 33 public theorems · 2 definitions · 1,124 lines

Flags: states conjecture(s)

General real-parameter Bonami–Beckner hypercontractivity across all $1 < p \le q$ via Gross's two-point logarithmic Sobolev and Stroock–Varopoulos inequalities, its extension to complex-valued functions on $(\iota \to \mathrm{Bool})$, Beckner's dual-exponent and Weissler's imaginary-parameter complex hypercontractivity theorems, Weissler's infinitesimal quadratic criterion and open conjecture, sharp `iff` characterizations on nonempty hypercubes, and homogeneous chaos corollaries.

**Main declarations**

- `twoPointLpNorm_bonami_beckner_of_lt`, `cubeLpNorm_noiseOp_bonami_beckner_general`, `cubeLpNormC_complexNoiseOp_real_le`: general Bonami–Beckner hypercontractivity ($1 < p \le q$).
- `twoPoint_rpow_add_ge`, `twoPoint_beckner_complex_dual`, `cubeLpNormC_complexNoiseOp_beckner_dual_le`, `cubeLpNormC_complexNoiseOp_I_mul_le`: reverse Minkowski, Beckner dual-exponent, and Weissler imaginary-parameter complex hypercontractivity.
- `IsWeisslerQuadraticBound`, `WeisslerConjecture`, `isWeisslerQuadraticBound_zero`, `isWeisslerQuadraticBound_I_div_two`, `not_isWeisslerQuadraticBound_one_of_lt`, `isWeisslerQuadraticBound_I_mul_iff`, `isWeisslerQuadraticBound_real_iff`, `one_le_of_isWeisslerQuadraticBound`, `norm_le_min_of_isWeisslerQuadraticBound`: Weissler's infinitesimal quadratic criterion and canonical open conjecture predicate.
- `tendsto_twoPoint_complex_sub_one_div_sq`, `norm_le_one_of_forall_cubeLpNormC_complexNoiseOp_le`, `isWeisslerQuadraticBound_of_forall_cubeLpNormC_complexNoiseOp_le`, `forall_cubeLpNormC_complexNoiseOp_real_le_iff`, `forall_cubeLpNormC_complexNoiseOp_I_mul_le_iff`: asymptotics, necessities, and sharp `iff`s.
- `IsWalshHomogeneous.cubeLpNormC_le`, `IsWalshHomogeneous.cubeLpNormC_beckner_dual_le`, `IsWalshHomogeneous.min_mul_cubeLpNormC_le`, `IsWalshHomogeneous.cubeLpNormC_le_max`, `max_rpow_lt_div_rpow`: homogeneous degree-$d$ chaos moment comparison bounds.

**Literature-linked results**

- *conjecture, exact match* — Parameterized Weissler complex hypercontractivity conjecture characterizing Lp-to-Lq contractivity of the complex hypercube noise operator via the quadratic bound. (1 declaration; Weissler 1979; Beckner 1975)

**Sources**: [Weissler 1979](https://doi.org/10.1016/0022-1236(79)90080-6), *Two-point inequalities, the Hermite semigroup and the Gauss-Weierstrass semigroup*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Complex Hypercube Laplacian, Shifted Complex Powers, and Tail Spaces

`PaperLib.Analysis.BooleanFunction.ComplexLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ComplexLaplacian.lean) · 110 public theorems · 8 definitions · 1,050 lines

Complex inner product, Hölder and $L^p$ duality, sup-norm bridges, complex Walsh–Fourier degree subadditivity, directional derivatives $\partial_i$, the complex hypercube Laplacian $\Delta$, its iterates $\Delta^k$ and reverse-heat Taylor series $e^{t\Delta}$, the shifted Laplacian $L_\gamma = \Delta + \gamma I$ and its holomorphic spectral powers $L_\gamma^z$, tail spaces $\mathrm{Tail}_{\ge d}$, and the Cowling imaginary-power $L^p$ interface on $(\iota \to \mathrm{Bool}) \to \mathbb{C}$.

**Main declarations**

- `BooleanFunction.cubeInnerC`, `BooleanFunction.cubeInnerC_conj_symm`, `BooleanFunction.cubeInnerC_self_re`, `BooleanFunction.plancherel_cubeInnerC`, `BooleanFunction.norm_cubeInnerC_le_cubeLpNormC_mul`, `BooleanFunction.norm_cubeInnerC_le`, `BooleanFunction.cubeLpNormC_le_of_forall_unit_norm_cubeInnerC_le`, `BooleanFunction.cubeLpNormC_le_of_forall_norm_cubeInnerC_le`, `BooleanFunction.cubeLpNormC_le_norm`, `BooleanFunction.hasFourierDegreeLEC_iff_re_im`, `BooleanFunction.hasFourierDegreeLEC_ofReal_iff`, `BooleanFunction.HasFourierDegreeLEC.mul`.
- `BooleanFunction.partialDiffC`, `BooleanFunction.fourierCoeffC_partialDiffC`, `BooleanFunction.sum_cubeLpNormC_two_sq_partialDiffC`, `BooleanFunction.cubeLpNormC_one_partialDiffC_le_two_mul_sq`.
- `BooleanFunction.cubeLaplacianC`, `BooleanFunction.fourierCoeffC_cubeLaplacianC`, `BooleanFunction.cubeLaplacianC_ofReal`, `BooleanFunction.cubeLaplacianC_eq_sum_partialDiffC`, `BooleanFunction.norm_cubeLaplacianC_le`, `BooleanFunction.cubeInnerC_cubeLaplacianC_left`, `BooleanFunction.HasFourierDegreeLEC.cubeLaplacianC`, `BooleanFunction.HasFourierDegreeLEC.iterate_cubeLaplacianC`, `BooleanFunction.fourierCoeffC_iterate_cubeLaplacianC`, `BooleanFunction.HasFourierDegreeLEC.cubeLpNormC_two_iterate_cubeLaplacianC_le`, `BooleanFunction.HasFourierDegreeLEC.cubeLpNormC_two_cubeLaplacianC_le`.
- `BooleanFunction.cubeHeatOpC`, `BooleanFunction.fourierCoeffC_cubeHeatOpC`, `BooleanFunction.cubeHeatOpC_add`, `BooleanFunction.cubeHeatOpC_neg_cancel`, `BooleanFunction.cubeLpNormC_cubeHeatOpC_le`, `BooleanFunction.summable_taylor_cubeLaplacianC`, `BooleanFunction.cubeHeatOpC_neg_eq_tsum`, `BooleanFunction.cubeLpNormC_cubeHeatOpC_neg_le_of_iterate_le`.
- `BooleanFunction.cubeShiftedLaplacianC`, `BooleanFunction.cubeShiftedLaplacianPowC`, `BooleanFunction.fourierCoeffC_cubeShiftedLaplacianPowC`, `BooleanFunction.cubeShiftedLaplacianPowC_zero_exp`, `BooleanFunction.cubeShiftedLaplacianPowC_natCast`, `BooleanFunction.differentiable_cubeShiftedLaplacianPowC`, `BooleanFunction.HasFourierDegreeLEC.cubeLpNormC_two_cubeShiftedLaplacianPowC_le`, `BooleanFunction.tendsto_cubeLpNormC_iterate_cubeShiftedLaplacianC`.
- `BooleanFunction.HasFourierMinDegreeGEC`, `BooleanFunction.HasFourierMinDegreeGEC.cubeLpNormC_two_cubeHeatOpC_le`, `BooleanFunction.HasCubeImaginaryPowerBound`, `BooleanFunction.HasCubeImaginaryPowerBound.cubeLpNormC_le`, `BooleanFunction.hasCubeImaginaryPowerBound_two_of_one_lt`, `BooleanFunction.hasCubeImaginaryPowerBound_two`, `BooleanFunction.not_hasCubeImaginaryPowerBound_of_le_one`.

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Complex Walsh–Fourier Spectral Calculus and Noise Semigroup on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.ComplexSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ComplexSpectral.lean) · 127 public theorems · 10 definitions · 1,022 lines

Complex-valued uniform expectations, uniform probability measure integration, $L^p$ norms and Hölder log-convexity, Walsh–Fourier expansion, Plancherel and Parseval identities, homogeneous level projections, homogeneous Walsh polynomials, bounded Fourier degree, and the complex Beckner–Ornstein–Uhlenbeck noise semigroup $(T_z)_{z \in \mathbb{C}}$ on $(\iota \to \mathrm{Bool}) \to \mathbb{C}$ over arbitrary finite index types `[Fintype ι]`.

**Main declarations**

- `BooleanFunction.uniformCubeMeasure`, `BooleanFunction.instIsProbabilityMeasureUniformCubeMeasure`, `BooleanFunction.integral_uniformCubeMeasure_eq_sum`, `BooleanFunction.integral_uniformCubeMeasure_eq_cubeExpect`, `BooleanFunction.integral_uniformCubeMeasure_eq_cubeExpectC`.
- `BooleanFunction.cubeExpectC`, `BooleanFunction.cubeExpectC_re_eq`, `BooleanFunction.cubeExpectC_im_eq`, `BooleanFunction.cubeExpectC_ofReal`, `BooleanFunction.cubeExpectC_conj`, `BooleanFunction.cubeExpectC_comp_equiv`, `BooleanFunction.cubeExpectC_antipodal`, `BooleanFunction.cubeExpectC_eq_avg_sliceBool`, `BooleanFunction.norm_cubeExpectC_le`, `BooleanFunction.cubeExpectC_eq_integral`.
- `BooleanFunction.cubeLpNormC`, `BooleanFunction.cubeLpNormC_mono`, `BooleanFunction.cubeLpNormC_add_le`, `BooleanFunction.cubeLpNormC_sum_le`, `BooleanFunction.cubeLpNormC_le_rpow_mul_rpow`, `BooleanFunction.cubeLpNormC_comp_equiv`, `BooleanFunction.cubeLpNormC_antipodal`, `BooleanFunction.cubeLpNormC_eq_norm_of_isEmpty`, `BooleanFunction.cubeLpNormC_fin_zero_eq_norm`, `BooleanFunction.cubeLpNormC_affine_singleton`.
- `BooleanFunction.fourierCoeffC`, `BooleanFunction.fourier_inversion_C`, `BooleanFunction.eq_of_fourierCoeffC_eq`, `BooleanFunction.plancherel_C`, `BooleanFunction.parseval_C`, `BooleanFunction.fourierLevelProjC`, `BooleanFunction.fourierCoeffC_fourierLevelProjC`, `BooleanFunction.sum_fourierLevelProjC_eq`.
- `BooleanFunction.IsWalshHomogeneous`, `BooleanFunction.isWalshHomogeneous_iff_exists_sum_powersetCard`, `BooleanFunction.IsWalshHomogeneous.eq_sum_powersetCard`, `BooleanFunction.IsWalshHomogeneous.eq_zero_of_lt`, `BooleanFunction.IsWalshHomogeneous.comp_equiv`, `BooleanFunction.HasFourierDegreeLEC`, `BooleanFunction.HasFourierDegreeLEC.of_isWalshHomogeneous`, `BooleanFunction.HasFourierDegreeLEC.eq_sum_fourierLevelProjC`.
- `BooleanFunction.noiseKernelC`, `BooleanFunction.noiseKernelC_eq_sum_walshChar`, `BooleanFunction.complexNoiseOp`, `BooleanFunction.fourierCoeffC_complexNoiseOp`, `BooleanFunction.complexNoiseOp_neg`, `BooleanFunction.complexNoiseOp_complexNoiseOp`, `BooleanFunction.IsWalshHomogeneous.complexNoiseOp_eq`, `BooleanFunction.complexNoiseOp_eq_sum_noiseKernelC`, `BooleanFunction.complexNoiseOp_ofReal_eq_noiseOp`, `BooleanFunction.norm_complexNoiseOp_real_le`, `BooleanFunction.cubeLpNormC_complexNoiseOp_real_le_of_abs_le_one`, `BooleanFunction.complexNoiseOp_sliceBool_false`, `BooleanFunction.complexNoiseOp_sliceBool_true`.

**Sources**: [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Weissler 1979](https://doi.org/10.1016/0022-1236(79)90080-6), *Two-point inequalities, the Hermite semigroup and the Gauss-Weierstrass semigroup*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*


### Convolution, Pointwise Products, and Bit-Flip Kernels on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Convolution.lean) · 39 public theorems · 4 definitions · 399 lines

Coordinatewise modulo-two addition (XOR), normalized Walsh–Fourier convolution, spectral product-to-convolution duality, and the Hamming-distance and bit-flip convolution representations of the Beckner–Ornstein–Uhlenbeck noise operator on $(\iota \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.boolXor`, `BooleanFunction.boolXorEquiv`, `BooleanFunction.walshChar_boolXor`, `BooleanFunction.hammingDist_boolXor_cancel_left`, `BooleanFunction.hammingDist_boolXor_false`: coordinatewise Boolean XOR on $\iota \to \mathrm{Bool}$, its self-inverse translation equivalence, character multiplicativity $\chi_S(x \oplus y) = \chi_S(x)\,\chi_S(y)$, and Hamming-distance translation invariance.
- `BooleanFunction.cubeConv`, `BooleanFunction.fourierCoeff_cubeConv`, `BooleanFunction.cubeConv_self_eq_sum_fourierCoeff_sq`, `BooleanFunction.plancherel_cubeConv`: normalized hypercube convolution $(f * g)(x) := \mathbb{E}_z[f(z)\,g(x \oplus z)]$, the convolution multiplier identity $\widehat{f * g}(S) = \widehat{f}(S)\,\widehat{g}(S)$, and the autocorrelation expansion $(f * f)(x) = \sum_S \widehat{f}(S)^2\,\chi_S(x)$.
- `BooleanFunction.fourierCoeff_mul`: spectral convolution formula for pointwise products, $\widehat{f \cdot g}(S) = \sum_{T \subseteq \iota} \widehat{f}(T)\,\widehat{g}(S \triangle T)$.
- `BooleanFunction.noiseKernel_eq_pow_hammingDist`, `BooleanFunction.bitFlipKernel`, `BooleanFunction.sum_bitFlipKernel`, `BooleanFunction.fourierCoeff_bitFlipKernel`, `BooleanFunction.noiseOp_one_sub_two_mul_eq_sum_boolXor`, `BooleanFunction.noiseOp_one_sub_two_mul_eq_cubeConv`: Hamming-distance formula for $K_\rho(x,y)$ and equivalence between $T_{1-2q}$ and convolution with the independent bit-flip kernel $B_q$.

**Sources**: [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


### Correlated Boolean Sources, Level-$k$ Projections, and Output KL Divergence

`PaperLib.Analysis.BooleanFunction.CorrelatedSources.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/CorrelatedSources/Basic.lean) · 80 public theorems · 15 definitions · 1,028 lines

Core definitions and exact output distribution formulas for $\rho$-correlated uniform Boolean sources $(X, Y) \sim P_\rho$ on $(\iota \to \mathrm{Bool})^2$ ($\rho \in [-1, 1]$), homogeneous level-$k$ Walsh polynomials (`BooleanFunction.IsLevelK`), degree-$1$ signed dictator rigidity, non-character level-$2$ Boolean functions (`BooleanFunction.nonParityLevelTwo`), pushforward joint output distributions (`BooleanFunction.outputJointPMF`, `BooleanFunction.outputJointMeasure`, `BooleanFunction.realOutputJointMeasure`, `BooleanFunction.realOutputJointFamily`, `BooleanFunction.oneFunJointMeasure`), and exact output Kullback–Leibler divergence formulas.

**Main declarations**

- Level-$k$: `BooleanFunction.IsLevelK`, `BooleanFunction.isLevelK_walshChar`, `BooleanFunction.IsLevelK.noiseOp_eq_of_pos`, `BooleanFunction.IsLevelK.noiseStab_eq_of_pos`, `BooleanFunction.IsSignedDictator`, `BooleanFunction.isBoolValued_and_isLevelK_one_iff`, `BooleanFunction.nonParityLevelTwo`, `BooleanFunction.not_signed_walshChar_nonParityLevelTwo`.
- Sources & outputs: `BooleanFunction.clampCorr`, `BooleanFunction.uniformCubePMF`, `BooleanFunction.correlatedSourcePMF`, `BooleanFunction.correlatedSourceMeasure`, `BooleanFunction.outputJointPMF`, `BooleanFunction.outputJointMeasure`, `BooleanFunction.realOutputJointMeasure`, `BooleanFunction.realOutputJointFamily`, `BooleanFunction.oneFunJointMeasure`.
- Marginals & KL: `BooleanFunction.marginalPos`, `BooleanFunction.marginalNeg`, `BooleanFunction.crossCorrCoeff`, `BooleanFunction.klDiv_realOutputJointMeasure_eq_of_unbiased`, `BooleanFunction.klDiv_realOutputJointMeasure_eq_of_isLevelK`.

**Sources**: [Witsenhausen 1975](https://doi.org/10.1137/0128010), *On Sequences of Pairs of Dependent Random Variables*; [Ahlswede & Gács 1976](https://doi.org/10.1214/aop/1176995937), *Spreading of Sets in Product Spaces and Hypercontraction of the Markov Operator*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Open Divergence and Fisher Information Conjectures on Correlated Boolean Sources

`PaperLib.Analysis.BooleanFunction.CorrelatedSources.Divergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/CorrelatedSources/Divergence.lean) · 21 public theorems · 4 definitions · 884 lines

Flags: states conjecture(s)

Canonical open-conjecture predicates `InformationTheory.CorrelatedBooleanDivergenceConjecture` and `InformationTheory.AmariKobayashiConjecture` for $\rho$-correlated uniform Boolean sources, exact Fisher information formulas (`InformationTheory.hasScoreAt_and_toReal_fisherInfo_realOutputJointFamily`, `InformationTheory.toReal_fisherInfo_realOutputJointFamily_of_unbiased`, `InformationTheory.toReal_fisherInfo_realOutputJointFamily_of_isLevelK`), unconditional verifications for all homogeneous level-$k$ Boolean pairs and all dimensions $n \le 1$, and non-vacuous benchmark witnesses on concrete hypercubes.

**Main declarations**

- Open conjectures: `InformationTheory.CorrelatedBooleanDivergenceConjecture`, `InformationTheory.correlatedBooleanDivergenceConjecture_iff_forall_fintype`, `InformationTheory.AmariKobayashiConjecture`, `InformationTheory.amariKobayashiConjecture_iff_forall_fintype`.
- Fisher information & level-$k$ theorems: `InformationTheory.hasScoreAt_and_toReal_fisherInfo_realOutputJointFamily`, `InformationTheory.toReal_fisherInfo_realOutputJointFamily_of_unbiased`, `InformationTheory.toReal_fisherInfo_realOutputJointFamily_of_isLevelK`, `InformationTheory.correlatedBooleanDivergenceConjecture_of_isLevelK`, `InformationTheory.amariKobayashiConjecture_of_isLevelK`.
- Low-dimensional & benchmark theorems: `BooleanFunction.correlatedBooleanDivergenceConjecture_of_le_one`, `BooleanFunction.amariKobayashiConjecture_of_le_one`, `BooleanFunction.dictator_benchmark`, `BooleanFunction.walshChar_benchmark`, `BooleanFunction.fin_two_parity_fisherInfo_gt_dictator`, `BooleanFunction.nonParityLevelTwo_benchmark`, `BooleanFunction.half_one_add_mem_unitInterval`.

**Literature-linked results**

- *conjecture, close match* — Open correlated Boolean divergence conjecture bounding the KL divergence between correlated Boolean output distributions by the supremum over parity levels. (1 declaration; Witsenhausen 1975; Ahlswede & Gács 1976; Raginsky 2016)
- *conjecture, close match* — Open Amari-Kobayashi conjecture bounding the Fisher information of correlated Boolean output distributions by the supremum over parity levels. (1 declaration; Witsenhausen 1975; Ahlswede & Gács 1976; Raginsky 2016)

**Sources**: [Witsenhausen 1975](https://doi.org/10.1137/0128010), *On Sequences of Pairs of Dependent Random Variables*; [Ahlswede & Gács 1976](https://doi.org/10.1214/aop/1176995937), *Spreading of Sets in Product Spaces and Hypercontraction of the Markov Operator*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Cowling's Imaginary-Power Bound on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.CowlingCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/CowlingCube.lean) · 31 public theorems · 4 definitions · 480 lines

Flags: 1 formalization caveat

This module bridges the complex Walsh–Fourier shifted-Laplacian calculus on finite Boolean hypercubes $(\iota \to \mathrm{Bool}) \to \mathbb{C}$ (`ComplexLaplacian`) with the abstract projection-valued-measure symmetric contraction semigroup theory (`SymmetricContraction`, `CowlingImaginaryPower`), deriving the dimension-free Cowling imaginary-power bound `HasCubeImaginaryPowerBound` for all $1 < p < \infty$:

1. **Hypercube spectral bridge**: On $(\Omega_\iota, \mu_\iota)$ with `[Fintype ι]`, every function belongs to $L^2(\mu_\iota)$ with everywhere-exact representatives, the normalized Walsh characters $(\chi_S)_{S \subseteq \iota}$ form a complete orthonormal family of rank-one eigenprojections in $L^2(\mu_\iota)$, and `cubeShiftedLaplacianPVM γ` realizes the spectral resolution of $L_\gamma = \Delta + \gamma I$ with eigenvalues $|S| + \gamma$.
2. **Symmetric contraction semigroup verification**: For every $\gamma \ge 0$, the semigroup generated by `cubeShiftedLaplacianPVM γ` acts at time $t \ge 0$ as $e^{-\gamma t} e^{-t\Delta}$ and satisfies `IsSymmetricContractionSemigroup` across all $1 \le q \le \infty$. For $\gamma > 0$, its spectral imaginary power at $u \in \mathbb{R}$ coincides pointwise with `cubeShiftedLaplacianPowC γ (I * u)`.
3. **Dimension-free Cowling corollaries**: Specializing `MeasureTheory.cowling_imaginaryPower_lp` yields `exists_hasCubeImaginaryPowerBound`, the canonical constant `cubeImaginaryPowerConst p` (equal to $2$ at $p = 2$, defined directly over `HasCubeImaginaryPowerBound`), and the dimension-free bound `hasCubeImaginaryPowerBound_cubeImaginaryPowerConst` for every $1 < p < \infty$, all proved under standard Lean axioms.

**Main declarations**

- Spectral & semigroup bridge:
- `BooleanFunction.ae_iff_uniformCubeMeasure`, `BooleanFunction.ae_eq_iff_eq_uniformCubeMeasure`, `BooleanFunction.eLpNorm_uniformCubeMeasure_eq_cubeLpNormC`.
- `BooleanFunction.toCubeLp2`, `BooleanFunction.walshCharLp`, `BooleanFunction.cubeShiftedLaplacianPVM`.
- `BooleanFunction.isNonnegProjValMeasure_cubeShiftedLaplacianPVM`, `BooleanFunction.semigroupOp_cubeShiftedLaplacianPVM_coeFn`, `BooleanFunction.isSymmetricContractionSemigroup_cubeShiftedLaplacianPVM`, `BooleanFunction.spectralImaginaryPower_cubeShiftedLaplacianPVM_coeFn`.
- Canonical constant & $p = 2$ value:
- `BooleanFunction.cubeImaginaryPowerConst`, `BooleanFunction.cubeImaginaryPowerConst_two`, `BooleanFunction.one_lt_cubeImaginaryPowerConst`.
- Dimension-free Cowling hypercube bounds ($1 < p < \infty$, proved under standard Lean axioms):
- `BooleanFunction.exists_cubeImaginaryPower_bound_eps`, `BooleanFunction.exists_hasCubeImaginaryPowerBound`, `BooleanFunction.hasCubeImaginaryPowerBound_cubeImaginaryPowerConst`, `BooleanFunction.cubeLpNormC_cubeShiftedLaplacianPowC_I_mul_le`.

**Sources**: [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [Stein 1970](https://doi.org/10.1515/9781400881871), *Topics in Harmonic Analysis Related to the Littlewood-Paley Theory*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Directed Hypercube Gradients, $L^1$ Monotonicity Distance, and Thresholding

`PaperLib.Analysis.BooleanFunction.DirectedGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/DirectedGradient.lean) · 42 public theorems · 5 definitions · 748 lines

This module extends the Boolean directed isoperimetry framework of `PaperLib.Analysis.BooleanFunction.DirectedIsoperimetry` to real-valued and preordered functions on finite Boolean hypercubes $\Omega_\iota = (\iota \to \mathrm{Bool})$:

1. **Order-valued negative sensitivity and directed gradients**: `BooleanFunction.orderNegSensitiveCoords` isolates upward edge violations $x_i = \mathrm{false}$ with $f(x^{\oplus i}) < f(x)$ for any preordered codomain, bridging to `BooleanFunction.negSensitiveCoords` on Boolean functions via `BooleanFunction.orderNegSensitiveCoords_bool_eq`; `BooleanFunction.directedGrad` and `BooleanFunction.directedGradL2` quantify the positive downward jump $\max(f(x) - f(x^{\oplus i}), 0)$ and its Euclidean norm $\|\nabla^- f(x)\|_2$, identifying `directedGradL2 (fun y ↦ (f y).toReal) x` with `Real.sqrt (negSensitivity f x : ℝ)` via `BooleanFunction.directedGradL2_toReal_comp`.
2. **Normalized $L^1$ monotonicity distance**: `BooleanFunction.distToMonotoneL1` measures the infimal uniform hypercube expectation $\mathbb{E}_x[|f(x) - g(x)|]$ over monotone functions $g : (\iota \to \mathrm{Bool}) \to \mathbb{R}$, with range-clamped compactness guaranteeing monotone minimizers (`BooleanFunction.exists_monotone_distToMonotoneL1_eq`, `BooleanFunction.exists_monotone_nonneg_distToMonotoneL1_eq`) and establishing nonnegativity, zero-distance monotonicity equivalence, affine invariance, and `cubeCongr` reindexing invariance.
3. **Berman–Raskhodnikova–Yaroslavtsev superlevel thresholding identity**: for $f : (\iota \to \mathrm{Bool}) \to [0, 1]$ and `BooleanFunction.thresholdBool`, `BooleanFunction.distToMonotoneL1_eq_setIntegral_thresholdBool` and `BooleanFunction.distToMonotoneL1_eq_intervalIntegral_thresholdBool` express `BooleanFunction.distToMonotoneL1` as the Lebesgue integral of `BooleanFunction.monoDist` over $t \in [0, 1]$, specializing on `Bool.toReal` embeddings to `BooleanFunction.distToMonotoneL1_toReal_comp`.
4. **Two-coordinate benchmarks**: exact evaluations of `BooleanFunction.monoDist` on parity and `BooleanFunction.directedGradL2` on negated `orBool` over $\mathrm{Fin}\,2 \to \mathrm{Bool}$.

**Main declarations**

- `BooleanFunction.orderNegSensitiveCoords`, `BooleanFunction.orderNegSensitiveCoords_bool_eq`, `BooleanFunction.directedGrad`, `BooleanFunction.directedGradL2`, `BooleanFunction.directedGradL2_toReal_comp`: order-valued negative sensitivity, directed gradients, and `{0, 1}` embedding bridges.
- `BooleanFunction.distToMonotoneL1`, `BooleanFunction.exists_monotone_distToMonotoneL1_eq`, `BooleanFunction.exists_monotone_nonneg_distToMonotoneL1_eq`: $L^1$ distance to monotonicity and range-bounded monotone minimizers.
- `BooleanFunction.thresholdBool`, `BooleanFunction.integrableOn_monoDist_thresholdBool`, `BooleanFunction.integrableOn_sqrt_negSensitivity_thresholdBool`, `BooleanFunction.distToMonotoneL1_eq_setIntegral_thresholdBool`, `BooleanFunction.distToMonotoneL1_eq_intervalIntegral_thresholdBool`, `BooleanFunction.distToMonotoneL1_toReal_comp`: superlevel thresholding and the BRY integral identity.
- `BooleanFunction.monoDist_parity_fin_two`, `BooleanFunction.directedGradL2_toReal_comp_not_orBool_false_fin_two`: two-coordinate hypercube benchmarks.

**Sources**: [Khot, Minzer & Safra 2018](https://doi.org/10.1137/16m1065872), *On Monotonicity Testing and Boolean Isoperimetric-type Theorems*; [Pallavoor, Raskhodnikova & Waingarten 2021](https://doi.org/10.1002/rsa.21029), *Approximating the distance to monotonicity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Directed Hypercube Isoperimetry, Distance to Monotonicity, and Sensitivity Sharpness

`PaperLib.Analysis.BooleanFunction.DirectedIsoperimetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/DirectedIsoperimetry.lean) · 128 public theorems · 18 definitions · 1,378 lines

Flags: 1 formalization caveat

Coordinate-bijection and disjoint-sum order isomorphisms of the Boolean hypercube, $\{0, 1\}$-valued Boolean acceptance probability, variance, influences, and Hamming distance, the $\{0, 1\}$-valued Kahn–Kalai–Linial maximal-influence theorem, distance to monotonicity, pointwise negative and positive sensitivity, negative coordinate and total influences, the Goldreich–Goldwasser–Lehman–Ron–Samorodnitsky directed Poincaré inequality, the Khot–Minzer–Safra bipartite monotone–antimonotone distance formula (via the Harris–Kleitman correlation inequality), and low-dimensional base cases and hypothesis-sharpness witnesses for the Eldan–Gross and directed Talagrand inequalities.

**Main declarations**

- `BooleanFunction.cubeCongr`, `BooleanFunction.cubeExpect_comp_cubeCongr`, `BooleanFunction.sumCubeOrderIso`, `BooleanFunction.cubeExpect_sum_elim`: coordinate-bijection and disjoint-sum order isomorphisms of the Boolean hypercube and Fubini expectation splitting.
- `BooleanFunction.boolProb`, `BooleanFunction.boolVar`, `BooleanFunction.boolCoordInf`, `BooleanFunction.boolTotalInf`, `BooleanFunction.boolDist`, `BooleanFunction.four_mul_boolVar_le_boolTotalInf`, `BooleanFunction.boolVar_pos_iff_sum_boolCoordInf_sq_pos`, `BooleanFunction.exists_boolCoordInf_ge_kkl`, `BooleanFunction.exists_boolCoordInf_ge_kkl_fin`: $\{0, 1\}$-Boolean functionals, spectral/combinatorial undirected bridges, and the $\{0, 1\}$-valued Kahn–Kalai–Linial maximal-influence theorem.
- `BooleanFunction.monotoneBoolFuns`, `BooleanFunction.monoDist`, `BooleanFunction.negSensitiveCoords`, `BooleanFunction.negSensitivity`, `BooleanFunction.posSensitiveCoords`, `BooleanFunction.posSensitivity`, `BooleanFunction.negCoordInf`, `BooleanFunction.negTotalInf`, `BooleanFunction.maxNegCoordInf`: finite cone of monotone Boolean functions, distance to monotonicity $\varepsilon(f)$, directed sensitivities, and negative influences.
- `BooleanFunction.monoDist_le_negTotalInf`, `BooleanFunction.monoDist_le_two_mul_cubeExpect_negSensitivity`, `BooleanFunction.monotone_iff_forall_negCoordInf_eq_zero`, `BooleanFunction.monoDist_pos_iff_sum_negCoordInf_sq_pos`, `BooleanFunction.sq_cubeExpect_sqrt_negSensitivity_le_half_negTotalInf`, `BooleanFunction.monoDist_le_two_mul_sqrt_card_mul_cubeExpect_sqrt_negSensitivity`: the Goldreich–Goldwasser–Lehman–Ron–Samorodnitsky directed Poincaré inequality and Cauchy–Schwarz dimension consequences.
- `BooleanFunction.monoDist_bipartite_eq`, `BooleanFunction.cubeExpect_boolVar_le_monoDist_bipartite`, `BooleanFunction.monoDist_bipartite_le_two_mul_cubeExpect_boolVar`, `Antitone.monoDist_eq_min_boolProb`, `Antitone.boolVar_le_monoDist`, `Antitone.monoDist_le_two_mul_boolVar`: the Khot–Minzer–Safra bipartite monotone–antimonotone distance formula and single-cube antitone specialization.
- `BooleanFunction.eldan_gross_of_card_le_one`, `BooleanFunction.eldan_gross_const_le`, `BooleanFunction.not_forall_eldan_gross_of_gt`, `BooleanFunction.spikeWitness`, `BooleanFunction.one_half_le_cubeVar_spikeWitness`, `BooleanFunction.cubeExpect_sqrt_pointwiseSensitivity_spikeWitness`, `BooleanFunction.tendsto_cubeExpect_sqrt_pointwiseSensitivity_spikeWitness`, `BooleanFunction.exists_real_cubeExpect_sqrt_pointwiseSensitivity_lt_mul_cubeVar`, `BooleanFunction.monoDist_le_cubeExpect_sqrt_negSensitivity_of_card_le_one`, `BooleanFunction.directed_talagrand_const_le_one`, `BooleanFunction.not_forall_directed_talagrand_of_one_lt`, `BooleanFunction.boolVar_dictator_and_negSensitivity_eq_zero`, `BooleanFunction.monoDist_antiDictator_and_posSensitivity_eq_zero`: standard Lean axioms low-dimensional base cases, optimal constant bounds, and range/variance/orientation sharpness witnesses.

**Sources**: [Khot, Minzer & Safra 2018](https://doi.org/10.1137/16m1065872), *On Monotonicity Testing and Boolean Isoperimetric-type Theorems*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Talagrand 1993](https://doi.org/10.1007/bf01895691), *Isoperimetry, logarithmic Sobolev inequalities on the discrete cube, and Margulis' graph connectivity theorem*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Coordinate Splitting, Antipodal Switch Bounds, and the Directed Talagrand Inequality

`PaperLib.Analysis.BooleanFunction.DirectedSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/DirectedSplit.lean) · 7 public theorems · 9 definitions · 1,466 lines

Single-coordinate and listwise monotonicity-sorting switch operators, Hamming contractivity, the in-place Khot–Minzer–Safra coordinate-splitting operator on $\Omega_{\iota \oplus \iota}$ bounding expected antipodal switch disagreement by expected square-root negative sensitivity, and the directed Talagrand inequality via strong dimension induction on average random-order switch distance under standard Lean axioms.

**Main declarations**

- `BooleanFunction.coordSwitch`, `BooleanFunction.boolDist_coordSwitch_eq`, `BooleanFunction.boolDist_coordSwitch_le`, `BooleanFunction.switchList`: single-coordinate and iterated monotonicity-sorting switch operators and Hamming contractivity.
- `BooleanFunction.boolDist_switchList_antipodal_le`: Khot–Minzer–Safra antipodal switch disagreement bound $\mathbb{E}_s[\mathrm{dist}(S_{L|_s} f, S_{L|_{\bar{s}}} f)] \le 32\,\mathbb{E}_x[\sqrt{\mathrm{sens}^-_f(x)}]$.
- `BooleanFunction.one_over_320_directed_talagrand_sensitivity`: quantitative directed Talagrand inequality $\frac{1}{320}\,\varepsilon(f) \le \mathbb{E}_x[\sqrt{\mathrm{sens}^-_f(x)}]$.

**Sources**: [Khot, Minzer & Safra 2018](https://doi.org/10.1137/16m1065872), *On Monotonicity Testing and Boolean Isoperimetric-type Theorems*; [Pallavoor, Raskhodnikova & Waingarten 2021](https://doi.org/10.1002/rsa.21029), *Approximating the distance to monotonicity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Figiel's Rademacher Projection Inequality on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.FigielProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/FigielProjection.lean) · 23 public theorems · 3 definitions · 605 lines

Level-$\ell$ and truncated degree-$\le d$ Rademacher projection $L^\infty$ bounds for bounded-degree functions $f : (\iota \to \mathrm{Bool}) \to \mathbb{R}$, proved via the univariate noise polynomial $P(\rho) = T_\rho f(x)$ and V. A. Markov's individual coefficient inequality following `[EI22, Section 3]`:

1. **Spectral degree vanishing and noise polynomial representation**: vanishing of $f^{=\ell}$ above the Walsh–Fourier degree of $f$, level-sum expansion of $f^{\le d}$, and the univariate polynomial `BooleanFunction.noisePoly` of degree at most $k$ whose $\ell$-th coefficient is $f^{=\ell}(x)$ and whose evaluation at $\rho \in \mathbb{R}$ equals $T_\rho f(x)$.
2. **Noise-operator $L^\infty$ contractivity**: pointwise and uniform sup-norm bounds $|T_\rho f(x)| \le \|f\|_\infty$ and $\|T_\rho f\|_\infty \le \|f\|_\infty$ for $|\rho| \le 1$.
3. **Figiel's Rademacher projection inequalities**: sharp Chebyshev-coefficient bounds $\|f^{=\ell}\|_\infty \le |\tilde{c}(k, \ell)|\,\|f\|_\infty$ and $\|f^{\le d}\|_\infty \le (\sum_{\ell = 0}^d |\tilde{c}(k, \ell)|)\,\|f\|_\infty$, together with the factorial bounds $k^\ell / \ell!$ and the $e\,k^d\,\|f\|_\infty$ upper bound when $d \le k$.
4. **Non-vacuity and sharpness witnesses**: exact attainment at $(k, \ell) = (1, 1)$ on `Fin 2 → Bool`, strict $L^\infty$ amplification $|H^{=1}(0)| = 11 / 9 > 1 \ge \|H\|_\infty$ for a degree-$3$ Chebyshev witness on `Fin 6 → Bool`, and quantified refutation of `norm_fourierLevelProj_le` without the degree bound.

**Main declarations**

- `BooleanFunction.HasFourierDegreeLE.fourierLevelProj_eq_zero`, `BooleanFunction.fourierLevelProj_eq_zero_of_card_lt`, `BooleanFunction.fourierTruncProj_eq_sum_fourierLevelProj`.
- `BooleanFunction.noisePoly`, `BooleanFunction.noisePoly_def`, `BooleanFunction.degree_noisePoly_le`, `BooleanFunction.coeff_noisePoly`, `BooleanFunction.eval_noisePoly`, `BooleanFunction.HasFourierDegreeLE.eval_noisePoly`.
- `BooleanFunction.abs_noiseOp_le_norm`, `BooleanFunction.norm_noiseOp_le`.
- `BooleanFunction.HasFourierDegreeLE.abs_fourierLevelProj_le`, `BooleanFunction.HasFourierDegreeLE.norm_fourierLevelProj_le`, `BooleanFunction.HasFourierDegreeLE.norm_fourierLevelProj_le_factorial`, `BooleanFunction.norm_fourierTruncProj_le_sum`, `BooleanFunction.HasFourierDegreeLE.norm_fourierTruncProj_le`, `BooleanFunction.HasFourierDegreeLE.norm_fourierTruncProj_le_sum_factorial`, `BooleanFunction.sum_pow_div_factorial_le_exp_mul`, `BooleanFunction.HasFourierDegreeLE.norm_fourierTruncProj_le_exp_mul`.
- `BooleanFunction.exists_figielProjection_attainment_fin_two`, `BooleanFunction.exists_strict_amplification_fourierLevelProj_fin_six`, `BooleanFunction.exists_hasFourierDegreeLE_three_not_norm_fourierLevelProj_le_two`, `BooleanFunction.not_forall_norm_fourierLevelProj_le_without_degree`, `BooleanFunction.not_forall_sum_pow_div_factorial_le_exp_mul_without_le`.

**Sources**: [Skrzypek 2009](https://doi.org/10.1090/s0002-9939-09-09875-x), *On the Lp norm of the Rademacher projection and related inequalities*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1016/j.jfa.2018.05.009), *Bohr's phenomenon for functions on the Boolean cube*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1007/s00208-018-1756-y), *On the Fourier spectrum of functions on Boolean cubes*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*


### Fourier Shannon Entropy, Fourier Min-Entropy, and the Fourier Entropy–Influence Conjecture

`PaperLib.Analysis.BooleanFunction.FourierEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/FourierEntropy.lean) · 78 public theorems · 11 definitions · 1,188 lines

Flags: states conjecture(s)

Base-2 Shannon entropy and min-entropy of the Walsh–Fourier probability distribution `BooleanFunction.fourierDist` on `Finset ι`, their `PMF` bridge via `BooleanFunction.fourierPMF` to `InformationTheory.pmfEntropyBase` and `InformationTheory.pmfMinEntropy`, coordinate-reindexing invariance, the open Friedgut–Kalai Fourier Entropy–Influence (FEI) and Fourier Min-Entropy–Influence (FMEI) conjecture predicates, unconditional FEI bounds for degree-$\le 1$ functions and $J$-juntas, and concrete small-cube witnesses establishing sharpness of $C \ge 2$ and strict min-entropy separation.

**Main declarations**

- `BooleanFunction.fourierDist`, `BooleanFunction.fourierDist_nonneg`, `BooleanFunction.sum_fourierDist_eq_one`, `BooleanFunction.fourierPMF`, `BooleanFunction.fourierPMF_apply`: the Walsh–Fourier squared-coefficient distribution $\widehat{f}(S)^2$ and its `PMF (Finset ι)` realization for unit-$L^2$-norm functions.
- `BooleanFunction.fourierShannonEntropy`, `BooleanFunction.fourierShannonEntropy_eq_pmfEntropyBase`, `BooleanFunction.fourierShannonEntropy_nonneg_of_cubeExpect_sq_eq_one`, `BooleanFunction.IsBoolValued.fourierShannonEntropy_nonneg`, `BooleanFunction.IsBoolValued.fourierShannonEntropy_le_card`, `BooleanFunction.fourierShannonEntropy_eq_zero_of_fourierCoeff_sq_eq_one`, `BooleanFunction.fourierShannonEntropy_eq_zero_iff`, `BooleanFunction.fourierShannonEntropy_walshChar`, `BooleanFunction.fourierShannonEntropy_const`: base-2 Fourier Shannon entropy $H(\widehat{f}^2)$, `pmfEntropyBase 2` bridge, nonnegativity, dimension upper bound, and exact zero-entropy characterization.
- `BooleanFunction.maxFourierWeight`, `BooleanFunction.one_div_card_le_maxFourierWeight`, `BooleanFunction.maxFourierWeight_pos`, `BooleanFunction.maxFourierWeight_le_one`, `BooleanFunction.fourierMinEntropy`, `BooleanFunction.fourierMinEntropy_eq_pmfMinEntropy_div_log_two`, `BooleanFunction.IsBoolValued.fourierMinEntropy_nonneg`, `BooleanFunction.IsBoolValued.fourierMinEntropy_le_fourierShannonEntropy`: maximal squared Fourier weight, Fourier min-entropy $H_\infty(\widehat{f}^2) = -\log_2 \max_S \widehat{f}(S)^2$, `pmfMinEntropy` bridge, and $H_\infty \le H$.
- `BooleanFunction.HasFourierEntropyInfluenceBound`, `BooleanFunction.HasFourierMinEntropyInfluenceBound`, `BooleanFunction.FourierEntropyInfluenceConjecture`, `BooleanFunction.FourierMinEntropyInfluenceConjecture`, `BooleanFunction.fourierEntropyInfluenceConjecture_iff_forall_fintype`, `BooleanFunction.fourierMinEntropyInfluenceConjecture_iff_forall_fintype`, `BooleanFunction.HasFourierEntropyInfluenceBound.to_minEntropy`, `BooleanFunction.FourierEntropyInfluenceConjecture.to_minEntropy`: canonical `Prop` predicates for the FEI and FMEI conjectures, equivalence across all finite coordinate types, and implication `FEI → FMEI`.
- `BooleanFunction.fourierShannonEntropy_le_totalInf_of_hasFourierDegreeLE_one`, `BooleanFunction.fourierShannonEntropy_le_card_of_dependsOnlyOn`, `BooleanFunction.fourierShannonEntropy_le_mul_totalInf_of_dependsOnlyOn`: unconditional FEI bounds for degree-$\le 1$ Boolean functions and arbitrary $J$-juntas.
- `BooleanFunction.andTwo`, `BooleanFunction.fourierCoeff_andTwo_sq`, `BooleanFunction.fourierShannonEntropy_andTwo`, `BooleanFunction.fourierMinEntropy_andTwo`, `BooleanFunction.totalInf_andTwo`, `BooleanFunction.not_forall_hasFourierEntropyInfluenceBound_of_lt_two`, `BooleanFunction.not_forall_hasFourierMinEntropyInfluenceBound_of_lt_two`, `BooleanFunction.hasFourierEntropyInfluenceBound_walshChar`, `BooleanFunction.andThree`: two- and three-variable conjunction witnesses, sharpness of $C \ge 2$ for both FEI and FMEI, Walsh-character positive witnesses, and strict $H_\infty < H$ separation.

**Literature-linked results**

- *conjecture, exact match* — Open Friedgut-Kalai Fourier Entropy-Influence conjecture bounding Fourier Shannon entropy by a universal multiple of total influence for Boolean functions. (1 declaration; Friedgut & Kalai 1996; O'Donnell, Wright & Zhou 2011; Arunachalam, Chakraborty, Koucký et al. 2021)
- *conjecture, exact match* — Open Fourier Min-Entropy-Influence conjecture bounding Fourier min-entropy by a universal multiple of total influence for Boolean functions. (1 declaration; Friedgut & Kalai 1996; O'Donnell, Wright & Zhou 2011; Arunachalam, Chakraborty, Koucký et al. 2021)

**Sources**: [Friedgut & Kalai 1996](https://doi.org/10.1090/s0002-9939-96-03732-x), *Every monotone graph property has a sharp threshold*; [O'Donnell, Wright & Zhou 2011](https://doi.org/10.1007/978-3-642-22006-7_28), *The Fourier Entropy-Influence Conjecture for Certain Classes of Boolean Functions*; [Arunachalam, Chakraborty, Koucký et al. 2021](https://doi.org/10.1145/3470860), *Improved Bounds on Fourier Entropy and Min-entropy*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### The Goldreich–Levin Heavy-Fourier-Coefficient Algorithm on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.GoldreichLevin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/GoldreichLevin.lean) · 16 public theorems · 14 definitions · 1,067 lines

The step- and query-counted Goldreich–Levin prefix-tree oracle algorithm over i.i.d. uniform random tapes, deterministic worst-case polynomial query and running-time bounds, Hoeffding concentration and high-probability heavy-Fourier-coefficient recovery, Parseval list-size bounds, uniqueness of Fourier coefficients exceeding $1/2$ for Boolean-valued functions, and sharpness / non-vacuity witnesses on $(\mathrm{Fin}\,n \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.cubeProbMeasure`, `BooleanFunction.integral_cubeProbMeasure`, `BooleanFunction.glTapeMeasure`, `BooleanFunction.glMaxBuckets`, `BooleanFunction.glSampleCount`, `BooleanFunction.goldreichLevinOracleAlg`, `BooleanFunction.goldreichLevinProbAlg`: uniform hypercube probability measure, countable i.i.d. random tape measure, and the step- and query-counted Goldreich–Levin prefix-tree algorithm.
- `BooleanFunction.goldreichLevinOracleAlg_queries_le`, `BooleanFunction.goldreichLevinOracleAlg_steps_le`, `BooleanFunction.goldreichLevinProbAlg_runsInStrictPolyTime`, `BooleanFunction.card_filter_abs_fourierCoeff_ge_le`, `BooleanFunction.measurable_goldreichLevinOracleAlg_run`, `BooleanFunction.goldreichLevin_spec`: deterministic worst-case polynomial query and step complexity bounds, Parseval list-size bound, measurability, and high-probability heavy-coefficient recovery.
- `BooleanFunction.isBoolValued_walshChar`, `BooleanFunction.eq_of_half_lt_abs_fourierCoeff`, `BooleanFunction.card_filter_half_lt_abs_fourierCoeff_le_one`, `BooleanFunction.exists_not_isBoolValued_two_fourierCoeff_gt_half`, `BooleanFunction.exists_goldreichLevin_witness_fin2`: uniqueness of Fourier coefficients above $1/2$ for Boolean functions, non-Boolean $L^2$-normalized counterexample, and active two-variable Goldreich–Levin non-vacuity witnesses.

**Sources**: [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Friedgut 1998](https://doi.org/10.1007/pl00009809), *Boolean Functions With Low Average Sensitivity Depend On Few Coordinates*; [Friedgut, Kalai & Naor 2002](https://doi.org/10.1016/s0196-8858(02)00024-6), *Boolean functions whose Fourier transform is concentrated on the first two levels*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Bonami–Beckner Hypercontractivity and Bounded-Degree Moment Bounds

`PaperLib.Analysis.BooleanFunction.Hypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Hypercontractivity.lean) · 33 public theorems · 0 definitions · 863 lines

Tensorized Bonami–Beckner hypercontractivity for the Beckner–Ornstein–Uhlenbeck noise operator $T_\rho$ on $(\iota \to \mathrm{Bool}) \to \mathbb{R}$, sharpness above the critical correlation threshold $\sqrt{(p - 1) / (q - 1)}$, moment equivalence for bounded-degree Walsh–Fourier polynomials, level-$k$ Fourier weight concentration for $\{0, 1\}$-valued indicators, and the hypercontractive coordinate-influence–spectrum decomposition underlying Friedgut's junta theorem and the Kahn–Kalai–Linial theorem.

**Main declarations**

- `BooleanFunction.cubeLpNorm_noiseOp_bonami_beckner`, `BooleanFunction.cubeLpNorm_two_noiseOp_le`, `BooleanFunction.noiseStab_sq_le_cubeLpNorm_sq`, `BooleanFunction.noiseStab_le_cubeLpNorm_sq`, `BooleanFunction.cubeLpNorm_noiseOp_le_two`, `BooleanFunction.abs_cubeInner_noiseOp_le_cubeLpNorm_mul`: Bonami–Beckner hypercontractivity $\|T_\rho f\|_q \le \|f\|_p$ across $1 < p \le 2 \le q$ for $|\rho| \le \sqrt{(p - 1)/(q - 1)}$, with $(p, 2)$, $(2, q)$, noise-stability, and symmetric bilinear specializations.
- `BooleanFunction.exists_cubeLpNorm_lt_noiseOp_of_gt_sqrt`, `BooleanFunction.exists_cubeLpNorm_lt_noiseOp_of_card_pos`, `BooleanFunction.cubeLpNorm_noiseOp_le_iff_of_nonempty`: sharpness of $\sqrt{(p - 1)/(q - 1)}$ on nonempty hypercubes and exact `iff` characterization.
- `BooleanFunction.fourierWeight_eq_zero_of_card_lt`, `BooleanFunction.HasFourierDegreeLE.fourierWeight_eq_zero_of_lt`, `BooleanFunction.HasFourierDegreeLE.noiseStab_eq_sum_fourierWeight`, `BooleanFunction.HasFourierDegreeLE.sum_fourierWeight_eq`: degree-$d$ truncated noise-stability and Parseval weight formulas.
- `BooleanFunction.HasFourierDegreeLE.cubeLpNorm_le_two`, `BooleanFunction.HasFourierDegreeLE.cubeLpNorm_four_le_two`, `BooleanFunction.HasFourierDegreeLE.cubeExpect_pow_four_le`, `BooleanFunction.HasFourierDegreeLE.cubeLpNorm_two_le`, `BooleanFunction.HasFourierDegreeLE.cubeLpNorm_two_le_one`, `BooleanFunction.HasFourierDegreeLE.cubeLpNorm_le_cubeLpNorm`: bounded-degree moment bounds.
- `BooleanFunction.fourierWeight_le_of_zero_one_valued`, `BooleanFunction.fourierWeight_le_inv_pow_mul_rpow_of_zero_one_valued`, `BooleanFunction.fourierWeight_le_three_pow_mul_rpow_of_zero_one_valued`: level-$k$ Fourier weight concentration for $\{0, 1\}$-valued functions.
- `BooleanFunction.noiseStab_coordDiff_eq_sum_fourierCoeff_sq`, `BooleanFunction.IsBoolValued.sum_inv_three_pow_fourierCoeff_sq_le_coordInf`, `BooleanFunction.IsBoolValued.sum_three_zpow_fourierCoeff_sq_le_coordInf`, `BooleanFunction.IsBoolValued.sum_card_le_fourierCoeff_sq_le_three_pow_mul_coordInf`, `BooleanFunction.IsBoolValued.sum_fourierWeight_le_sum_coordInf_rpow`, `BooleanFunction.IsBoolValued.cubeVar_le_div_add_three_pow_mul_sum_coordInf`, `BooleanFunction.IsBoolValued.sum_not_subset_fourierCoeff_sq_le`: hypercontractive influence–spectrum inequalities for Boolean-valued functions.

**Sources**: [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Maximal Influence, Edge-Isoperimetric Bridges, and the Kahn–Kalai–Linial Theorem

`PaperLib.Analysis.BooleanFunction.Influence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Influence.lean) · 44 public theorems · 1 definitions · 799 lines

Flags: 1 formalization caveat

Maximal coordinate influence, combinatorial edge-boundary and sensitivity bridges, the hypercontractive Kahn–Kalai–Linial (KKL) influence theorem, and two-sided minimax sharpness on the Ben-Or–Linial tribes family for functions on the discrete Boolean hypercube $(\iota \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.maxCoordInf`, `BooleanFunction.maxCoordInf_of_isEmpty`, `BooleanFunction.maxCoordInf_eq_sup'`, `BooleanFunction.maxCoordInf_nonneg`, `BooleanFunction.coordInf_le_maxCoordInf`, `BooleanFunction.maxCoordInf_le_iff`, `BooleanFunction.maxCoordInf_le_iff_of_nonempty`, `BooleanFunction.exists_coordInf_eq_maxCoordInf`, `BooleanFunction.maxCoordInf_le_totalInf`, `BooleanFunction.IsBoolValued.maxCoordInf_le_one`, `BooleanFunction.totalInf_le_card_mul_maxCoordInf`, `BooleanFunction.cubeVar_le_card_mul_maxCoordInf`: maximal coordinate influence $\max_{i \in \iota} \mathrm{Inf}_i(f)$, attainment on nonempty index types, and dimension-scaled total-influence and Poincaré bounds.
- `BooleanFunction.IsBoolValued.totalInf_eq_cubeExpect_pointwiseSensitivity`, `BooleanFunction.coordInf_boolSign_comp`, `BooleanFunction.totalInf_boolSign_comp`, `BooleanFunction.totalInf_boolSign_comp_le_booleanSensitivity`, `BooleanFunction.coordInf_boolSign_comp_le_booleanSensitivity`, `BooleanFunction.maxCoordInf_boolSign_comp_le_booleanSensitivity`, `BooleanFunction.edge_isoperimetric_indicator`, `BooleanFunction.IsBoolValued.four_mul_prob_neg_one_mul_sub_le_totalInf`: combinatorial edge-boundary identities, average-versus-maximum sensitivity bridges, and the discrete edge-isoperimetric inequality $4\,\mu(A)\,(1 - \mu(A)) \le \mathrm{Inf}(1 - 2\mathbf{1}_A)$.
- `BooleanFunction.sum_coordInf_rpow_three_halves_le`, `BooleanFunction.IsBoolValued.cubeVar_le_div_add_three_pow_mul_sqrt_mul_totalInf`, `BooleanFunction.IsBoolValued.cubeVar_mul_log_one_div_le_totalInf`, `BooleanFunction.IsBoolValued.cubeVar_mul_log_inv_le_totalInf`, `BooleanFunction.IsBoolValued.cubeVar_mul_log_one_div_maxCoordInf_le_totalInf`: uniform-$M$ hypercontractive variance-cutoff bound and the Kahn–Kalai–Linial total-influence lower bound $\mathrm{Var}(f)\,\log(1 / M) \le 8\,\log 3 \cdot \mathrm{Inf}(f)$.
- `BooleanFunction.IsBoolValued.maxCoordInf_ge_kkl`, `BooleanFunction.IsBoolValued.maxCoordInf_ge_kkl_of_card_pos`, `BooleanFunction.IsBoolValued.exists_coordInf_ge_kkl`, `BooleanFunction.IsBoolValued.exists_coordInf_ge_kkl_of_card_pos`, `BooleanFunction.IsBoolValued.maxCoordInf_ge_kkl_of_cubeExpect_eq_zero`, `BooleanFunction.IsBoolValued.exists_coordInf_ge_kkl_of_cubeExpect_eq_zero`: the Kahn–Kalai–Linial maximal-influence theorem $\frac{\mathrm{Var}(f)}{16\,\log 3}\,\frac{\log |\iota|}{|\iota|} \le \max_{i \in \iota} \mathrm{Inf}_i(f)$ and its balanced specialization.
- `BooleanFunction.maxCoordInf_tribesFun`, `BooleanFunction.maxCoordInf_tribesFun_kkl_lower`, `BooleanFunction.maxCoordInf_tribesFun_le_log_div_card`, `BooleanFunction.tribesFun_maxCoordInf_sandwich`: exact maximal influence of `BooleanFunction.tribesFun` and the two-sided $\Theta((\log n_w) / n_w)$ minimax rate combining the Kahn–Kalai–Linial lower bound with the Ben-Or–Linial upper bound.

**Sources**: [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Talagrand 1994](https://doi.org/10.1214/aop/1176988612), *On Russo's Approximate Zero-One Law*; [Ben-Or & Linial 1989](https://doi.org/10.1137/0402020), *A Robust Noncryptographic Protocol for Collective Coin Flipping*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Kahn–Kalai–Linial Squared-Influence Inequality

`PaperLib.Analysis.BooleanFunction.InfluenceSq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/InfluenceSq.lean) · 4 public theorems · 0 definitions · 388 lines

This module establishes the explicit-constant Kahn–Kalai–Linial (KKL) lower bound on the sum of squared coordinate influences $\sum_{i \in \iota} \mathrm{Inf}_i(f)^2$ for Boolean-valued functions $f : (\iota \to \mathrm{Bool}) \to \{\pm 1\}$ on the discrete Boolean hypercube, together with its nonnegative-expectation specialization, maximal-influence corollary, and a concrete strict-inequality witness on `Fin 2`. All proofs rely exclusively on standard Lean axioms.

**Main declarations**

- `BooleanFunction.IsBoolValued.sum_coordInf_sq_ge_kkl`: explicit-constant KKL squared-influence bound $\frac{\mathrm{Var}(f)^2}{20}\,\frac{(\log |\iota|)^2}{|\iota|} \le \sum_{i \in \iota} \mathrm{Inf}_i(f)^2$.
- `BooleanFunction.IsBoolValued.sum_coordInf_sq_ge_kkl_of_cubeExpect_nonneg`: nonnegative expectation form in terms of $p = (1 - \mathbb{E}[f]) / 2$, giving $\frac{p^2 (\log |\iota|)^2}{5 |\iota|} \le \sum_{i \in \iota} \mathrm{Inf}_i(f)^2$.
- `BooleanFunction.IsBoolValued.exists_coordInf_ge_kkl_of_cubeExpect_nonneg`: existence of a coordinate $i \in \iota$ with $\frac{p \log |\iota|}{\sqrt{5}\,|\iota|} \le \mathrm{Inf}_i(f)$ for $|\iota| \ge 1$.
- `BooleanFunction.exists_kkl_influenceSq_witness_fin_two`: concrete balanced dictator witness on `Fin 2 → Bool` satisfying the strict inequality.

**Sources**: [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Talagrand 1994](https://doi.org/10.1214/aop/1176988612), *On Russo's Approximate Zero-One Law*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Degree-One Stability and Junta Approximation on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.Junta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Junta.lean) · 61 public theorems · 7 definitions · 891 lines

Uniform disagreement distance, Boolean sign rounding, spectral projection onto $J$-juntas, the Friedgut–Kalai–Naor (FKN) degree-one stability theorem, and Friedgut's junta approximation theorem on $(\iota \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.boolRound`, `BooleanFunction.isBoolValued_boolRound`, `BooleanFunction.DependsOnlyOn.boolRound`, `BooleanFunction.IsBoolValued.one_le_sub_sq_of_ne_boolRound`: pointwise $\pm 1$ sign rounding, preservation of $J$-junta structure, and pointwise rounding margin bound.
- `BooleanFunction.cubeDisagreeProb`, `BooleanFunction.cubeDisagreeProb_eq_card_filter_div`, `BooleanFunction.IsBoolValued.cubeExpect_sub_sq_eq_four_mul_cubeDisagreeProb`, `BooleanFunction.IsBoolValued.cubeExpect_sub_sq_eq_two_sub_two_mul_cubeInner`, `BooleanFunction.IsBoolValued.cubeDisagreeProb_boolRound_le`, `BooleanFunction.IsBoolValued.cubeExpect_sub_boolRound_sq_le`: uniform disagreement probability, exact Boolean $L^2$-to-disagreement and correlation identities, and Markov rounding bounds.
- `BooleanFunction.juntaProj`, `BooleanFunction.fourierCoeff_juntaProj`, `BooleanFunction.dependsOnlyOn_juntaProj`, `BooleanFunction.cubeExpect_sub_juntaProj_sq`: spectral $J$-junta projection $F(x) = \sum_{S \subseteq J} \widehat{f}(S)\,\chi_S(x)$ and its exact $L^2$ tail error $\sum_{S \not\subseteq J} \widehat{f}(S)^2$.
- `BooleanFunction.IsBoolValued.cubeLpNorm_two_fourierTruncProj_one_sq_sub_one_le`, `BooleanFunction.IsBoolValued.degree_one_defect_le_mul_tail`, `BooleanFunction.friedgut_kalai_naor`, `BooleanFunction.IsBoolValued.exists_isSignedDictatorOrConst_approx`: Friedgut–Kalai–Naor degree-one stability theorem (`\label{thm:abf-fkn}`).
- `BooleanFunction.influentialCoords`, `BooleanFunction.card_influentialCoords_le`, `BooleanFunction.friedgutJuntaCoords`, `BooleanFunction.friedgutJunta`, `BooleanFunction.IsBoolValued.friedgutJunta_spec`, `BooleanFunction.friedgut_junta`: influence-threshold coordinate sets and Friedgut's junta approximation theorem (`\label{thm:abf-friedgut-junta}`).
- `BooleanFunction.majThree`, `BooleanFunction.isBoolValued_majThree`, `BooleanFunction.sum_high_degree_fourierCoeff_sq_majThree`, `BooleanFunction.totalInf_majThree`: three-variable majority function and active non-vacuity witnesses for FKN stability and Friedgut junta approximation.

**Sources**: [Friedgut 1998](https://doi.org/10.1007/pl00009809), *Boolean Functions With Low Average Sensitivity Depend On Few Coordinates*; [Friedgut, Kalai & Naor 2002](https://doi.org/10.1016/s0196-8858(02)00024-6), *Boolean functions whose Fourier transform is concentrated on the first two levels*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Odd Majority Function, Exact Influences, and Asymptotic Total Influence

`PaperLib.Analysis.BooleanFunction.Majority` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Majority.lean) · 28 public theorems · 2 definitions · 490 lines

This module formalizes the odd majority Boolean function $\mathrm{Maj}_{2k+1}$ on the hypercube `Fin (2 * k + 1) → Bool` in both $\{0, 1\}$-valued (`BooleanFunction.majorityBool`) and $\{\pm 1\}$-valued (`BooleanFunction.majorityFun`) encodings, following Ryan O'Donnell, *Analysis of Boolean Functions* (Cambridge University Press, 2014, Section 2.3, Proposition 2.22). We establish its equivalence with the sign of the Rademacher sum $\sum_{i=1}^{2k+1} \sigma(x_i)$, its permutation symmetry and oddness under bitwise negation, its zero mean and unit variance, its exact coordinate and total influences in terms of the central binomial coefficient $\binom{2k}{k}$, explicit two-sided central binomial bounds, and the asymptotic scaling $\mathbf{I}[\mathrm{Maj}_{2k+1}] = \Theta(\sqrt{2k + 1})$.

**Main declarations**

- `BooleanFunction.majorityBool`, `BooleanFunction.majorityFun`: Boolean and $\{\pm 1\}$-valued odd majority functions on `Fin (2 * k + 1) → Bool`, with characterization lemmas `BooleanFunction.majorityBool_eq_true_iff`, `BooleanFunction.majorityBool_eq_false_iff`, `BooleanFunction.majorityFun_eq_one_iff`, and `BooleanFunction.majorityFun_eq_neg_one_iff`.
- `BooleanFunction.sum_boolSign_fin_odd`, `BooleanFunction.sum_boolSign_fin_odd_ne_zero`, `BooleanFunction.majorityFun_eq_one_iff_sum_boolSign_pos`, `BooleanFunction.majorityFun_eq_neg_one_iff_sum_boolSign_neg`: representation of the Rademacher sum $(2k + 1) - 2|S(x)|$, parity non-vanishing on odd-dimensional cubes, and sign equivalence.
- `BooleanFunction.isBoolValued_majorityFun`, `BooleanFunction.isSymmetric_majorityBool`, `BooleanFunction.isSymmetric_majorityFun`, `BooleanFunction.majorityBool_not`, `BooleanFunction.majorityFun_not`, `BooleanFunction.cubeExpect_majorityFun`, `BooleanFunction.cubeVar_majorityFun`: structural symmetry, anti-symmetry under bitwise negation, balance ($\mathbb{E}[\mathrm{Maj}_{2k+1}] = 0$), and unit variance ($\mathrm{Var}[\mathrm{Maj}_{2k+1}] = 1$).
- `BooleanFunction.majorityBool_ne_flipCoord_iff`, `BooleanFunction.majorityFun_ne_flipCoord_iff`, `BooleanFunction.coordInf_majorityFun`, `BooleanFunction.totalInf_majorityFun`: coordinate pivotal-configuration characterization, exact coordinate influence $\binom{2k}{k} / 2^{2k}$, and exact total influence $(2k + 1)\binom{2k}{k} / 2^{2k}$.
- `BooleanFunction.choose_two_mul_le`, `BooleanFunction.le_choose_two_mul`, `BooleanFunction.sqrt_div_two_le_totalInf_majorityFun`, `BooleanFunction.totalInf_majorityFun_le_sqrt_two_mul`, `BooleanFunction.isTheta_totalInf_majorityFun`, `BooleanFunction.totalInf_majorityFun_zero`, `BooleanFunction.totalInf_majorityFun_one`: elementary inductive central binomial bounds, explicit $\bigl[\frac{1}{2}\sqrt{2k+1},\, \sqrt{2}\sqrt{2k+1}\bigr]$ sandwich for all $k \in \mathbb{N}$, $\Theta(\sqrt{2k+1})$ asymptotics, and small-parameter evaluations.

**Sources**: [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Friedgut, Kalai & Naor 2002](https://doi.org/10.1016/s0196-8858(02)00024-6), *Boolean functions whose Fourier transform is concentrated on the first two levels*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### The Beckner–Ornstein–Uhlenbeck Noise Semigroup on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.NoiseOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/NoiseOperator.lean) · 76 public theorems · 8 definitions · 927 lines

Spectral and product-kernel representations of the Beckner–Ornstein–Uhlenbeck noise operator $T_\rho$, the antipodal involution, noise stability $\mathrm{Stab}_\rho(f)$, semigroup composition, self-adjointness, coordinate expectation and discrete derivative commutation, coordinate-slice decompositions for inductive hypercontractivity, and Markov positivity and $L^p$ contractivity on $(\iota \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.antipodal`, `BooleanFunction.antipodalEquiv`, `BooleanFunction.walshChar_antipodal`, `BooleanFunction.cubeExpect_antipodal`: antipodal involution $\bar{x}_i = \neg x_i$ and its action on Walsh characters and uniform expectations.
- `BooleanFunction.noiseOp`, `BooleanFunction.noiseKernel`, `BooleanFunction.noiseStab`: Beckner–Ornstein–Uhlenbeck noise operator $T_\rho$, product noise kernel $K_\rho(x, y)$, and noise stability $\mathrm{Stab}_\rho(f) = \langle f, T_\rho f \rangle$.
- `BooleanFunction.noiseOp_eq_sum_noiseKernel`, `BooleanFunction.noiseOp_eq_sum_fourierLevelProj`, `BooleanFunction.fourierCoeff_noiseOp`, `BooleanFunction.noiseOp_walshChar`, `BooleanFunction.HasFourierDegreeLE.noiseOp`: equivalence of spectral and product-kernel representations, homogeneous level expansion, and spectral multiplier properties.
- `BooleanFunction.noiseOp_one`, `BooleanFunction.noiseOp_zero_param`, `BooleanFunction.noiseOp_neg_one`, `BooleanFunction.noiseOp_noiseOp`: special correlation parameters ($\rho \in \{1, 0, -1\}$) and the semigroup law $T_{\rho_1} T_{\rho_2} = T_{\rho_1 \rho_2}$.
- `BooleanFunction.cubeInner_noiseOp_left`, `BooleanFunction.cubeExpect_noiseOp`, `BooleanFunction.coordExpect_noiseOp`, `BooleanFunction.coordDiff_noiseOp`, `BooleanFunction.fourierLevelProj_noiseOp`, `BooleanFunction.noiseOp_fourierLevelProj`, `BooleanFunction.fourierTruncProj_noiseOp`, `BooleanFunction.fourierWeight_noiseOp`: self-adjointness, expectation preservation, and commutation with coordinate expectations, discrete derivatives, and level/truncated projections.
- `BooleanFunction.noiseStab_eq_sum_fourierCoeff_sq`, `BooleanFunction.noiseStab_eq_sum_fourierWeight`, `BooleanFunction.cubeExpect_noiseOp_sq`, `BooleanFunction.cubeLpNorm_two_noiseOp_sq`, `BooleanFunction.abs_noiseStab_le`, `BooleanFunction.IsBoolValued.abs_noiseStab_le_one`: spectral and $L^2$-energy identities and bounds for noise stability.
- `BooleanFunction.sliceBool`, `BooleanFunction.cubeExpect_eq_avg_sliceBool`, `BooleanFunction.noiseOp_sliceBool_false`, `BooleanFunction.noiseOp_sliceBool_true`: coordinate slice embeddings and inductive slice decompositions of uniform expectations and $T_\rho$.
- `BooleanFunction.noiseKernel_symm`, `BooleanFunction.sum_noiseKernel_right`, `BooleanFunction.sum_noiseKernel_left`, `BooleanFunction.noiseKernel_nonneg`, `BooleanFunction.noiseOp_nonneg`, `BooleanFunction.noiseOp_mono`, `BooleanFunction.cubeLpNorm_noiseOp_le`: doubly stochastic Markov kernel properties, positivity preservation, monotonicity, and $L^p$ contractivity for $|\rho| \le 1$ and $p \ge 1$.
- `BooleanFunction.noiseStab_eq_cubeExpect_sum_noiseKernel`, `BooleanFunction.IsBoolValued.cubeExpect_sum_noiseKernel_eq`, `BooleanFunction.noiseOp_exp_neg_add`, `BooleanFunction.cubeLaplacian`, `BooleanFunction.cubeLaplacian_eq_sum_sub_coordExpect`, `BooleanFunction.cubeInner_cubeLaplacian_eq_totalInf`, `BooleanFunction.hasDerivAt_noiseStab_one`, `BooleanFunction.hasDerivAt_noiseOp_exp_neg_zero`: $\rho$-correlated pair coupling identities, continuous-time Markov semigroup parameterization $P_t = T_{e^{-t}}$, normalized hypercube Laplacian $\mathcal{L}$, Dirichlet-form identity $\langle f, \mathcal{L} f \rangle = \mathrm{Inf}(f)$, and infinitesimal generator derivatives.

**Sources**: [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Quadratic Noise-Gradient Tensorization and the Eldan–Gross Sensitivity Inequality

`PaperLib.Analysis.BooleanFunction.NoiseSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/NoiseSensitivity.lean) · 5 public theorems · 1 definitions · 987 lines

Pointwise quadratic tensorization along the hypercube noise operator $T_\rho$, variance decay in terms of expected square-root sensitivity, coordinate-exposure martingale hypercontractivity, Talagrand's small-variance sensitivity inequality, and the Eldan–Gross sensitivity–influence inequality under standard Lean axioms.

**Main declarations**

- `BooleanFunction.one_sub_noiseOp_sq_le`: pointwise quadratic noise-gradient inequality $1 - (T_\rho f(x))^2 \le T_\rho\bigl(\sqrt{(1 - f^2)^2 + 2(1 - \rho^2)|\nabla f|^2}\bigr)(x)$ for bounded functions $|f| \le 1$ on arbitrary finite index types.
- `BooleanFunction.IsBoolValued.cubeVar_sub_cubeVar_noiseOp_le`: semigroup variance-decay bound $\mathrm{Var}[f] - \mathrm{Var}[T_\rho f] \le \sqrt{2(1 - \rho^2)}\, \mathbb{E}_x[\sqrt{\mathrm{sens}_f(x)}]$ for $\pm 1$-valued functions.
- `BooleanFunction.cubeVar_noiseOp_le_sum_coordInf_sq_rpow`: coordinate-exposure martingale hypercontractive inequality $\mathrm{Var}[T_\rho f] \le (\sum_i \mathrm{Inf}_i(f)^2)^{\theta}\, \mathrm{Var}[f]^{1 - \theta}$ with $\theta = (1 - \rho^2)/(1 + \rho^2)$.
- `BooleanFunction.talagrand_small_boolVar_sensitivity`: Talagrand's small-variance sensitivity bound $\frac{4}{3\sqrt{3}}\,\mathrm{Var}_{0, 1}(f)\,\sqrt{\log(e / (4\,\mathrm{Var}_{0, 1}(f)))} \le \mathbb{E}_x[\sqrt{\mathrm{sens}_f(x)}]$.
- `BooleanFunction.one_fourth_eldan_gross_sensitivity`: quantitative Eldan–Gross sensitivity–influence inequality with explicit constant $1 / 4$.

**Sources**: [Eldan & Gross 2022](https://doi.org/10.1007/s00222-022-01135-8), *Concentration on the Boolean hypercube via pathwise stochastic analysis*; [Talagrand 1993](https://doi.org/10.1007/bf01895691), *Isoperimetry, logarithmic Sobolev inequalities on the discrete cube, and Margulis' graph connectivity theorem*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Subcube Restrictions, One-Sided Sensitivity, and One-Sided Undirected Talagrand Inequality

`PaperLib.Analysis.BooleanFunction.OneSidedSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/OneSidedSensitivity.lean) · 7 public theorems · 6 definitions · 782 lines

Subcube merge embeddings across $J \subseteq \iota$ and $J^c$, one-sided ($1 \to 0$) sensitive coordinate sets and pointwise sensitivity, level-one Walsh–Fourier weight bounds under subcube restrictions, finite Bernoulli($p$) subset expectations, and the one-sided undirected Talagrand sensitivity inequality under standard Lean axioms.

**Main declarations**

- `BooleanFunction.oneSidedSensitiveCoords`, `BooleanFunction.oneSidedSensitivity`: one-sided ($1 \to 0$) sensitive coordinate set and pointwise sensitivity of a Boolean function.
- `BooleanFunction.subcubeMerge`, `BooleanFunction.cubeExpect_subcubeMerge`, `BooleanFunction.subcubeMerge_flipCoord_left`: subcube restriction merge map, Fubini expectation identity, and coordinate-flip compatibility.
- `BooleanFunction.one_eighth_boolVar_le_cubeExpect_sqrt_oneSidedSensitivity`: one-sided undirected Talagrand inequality $\frac{1}{8}\,\mathrm{Var}_{0, 1}(f) \le \mathbb{E}_x[\sqrt{\mathrm{sens}^{1 \to 0}_f(x)}]$.

**Sources**: [Talagrand 1993](https://doi.org/10.1007/bf01895691), *Isoperimetry, logarithmic Sobolev inequalities on the discrete cube, and Margulis' graph connectivity theorem*; [Eldan & Gross 2022](https://doi.org/10.1007/s00222-022-01135-8), *Concentration on the Boolean hypercube via pathwise stochastic analysis*; [Khot, Minzer & Safra 2018](https://doi.org/10.1137/16m1065872), *On Monotonicity Testing and Boolean Isoperimetric-type Theorems*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Pisier's Heat-Semigroup Analyticity Theorem for Rademacher $K$-Convex Banach Spaces

`PaperLib.Analysis.BooleanFunction.PisierAnalyticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/PisierAnalyticity.lean) · 11 public theorems · 9 definitions · 874 lines

In his 1982 *Annals of Mathematics* paper *Holomorphic semigroups and the geometry of Banach spaces*, Gilles Pisier proved that a Banach space $E$ is Rademacher $K$-convex if and only if the hypercube heat semigroup $(e^{-t\Delta_E})_{t > 0}$ is uniformly boundedly analytic on $L^p(\Omega_n; E)$ for every $1 < p < \infty$, i.e. satisfies $$ \|t\,\Delta_E e^{-t\Delta_E} f\|_{L^p(\Omega_n; E)} \le C(p, K)\,\|f\|_{L^p(\Omega_n; E)} $$ uniformly across all dimensions $n \in \mathbb{N}$ and times $t > 0$. Combining Pisier's theorem with `BooleanFunction.eskenazisIvanisviliConjecture1For_iff_conjecture2For` yields the **unconditional** equivalence between the global Eskenazis–Ivanisvili Conjectures 1 and 2 over Rademacher $K$-convex Banach spaces (`eskenazisIvanisviliConjecture1_iff_conjecture2`), eliminating any inline Pisier hypothesis binder.

**Main declarations**

- `BooleanFunction.cubeLpNormB_rademacherProjB_eq_rademacherMoment`, `BooleanFunction.cubeLpNormB_rademacherProjB_le_two`: Khintchine–Kahane identification and universal $L^p$–$L^2$ upper bound for $\mathrm{Rad}_1$.
- `BooleanFunction.HasRademacherKConvexity.dual`, `BooleanFunction.IsRademacherKConvex.dual`: duality stability of Rademacher $K$-convexity on $E \toL[\mathbb{R}] \mathbb{R}$.
- `BooleanFunction.pisierRadConst`, `BooleanFunction.HasRademacherKConvexity.cubeLpNormB_rademacherProjB_lp_le`: explicit $L^p$ boundedness of $\mathrm{Rad}_1$ across all $1 < p < \infty$.
- `BooleanFunction.HasRademacherKConvexity.hasCubeHeatAnalyticBound`, `BooleanFunction.IsRademacherKConvex.exists_hasCubeHeatAnalyticBound`: Pisier's uniform $L^p$ heat-semigroup analyticity theorem on Rademacher $K$-convex spaces.
- `BooleanFunction.IsRademacherKConvex.eskenazisIvanisviliConjecture1For_iff_conjecture2For`, `BooleanFunction.eskenazisIvanisviliConjecture1_iff_conjecture2`: unconditional equivalence of the Eskenazis–Ivanisvili conjectures over Rademacher $K$-convex Banach spaces.

**Sources**: [Pisier 1982](https://doi.org/10.2307/1971396), *Holomorphic Semi-Groups and the Geometry of Banach Spaces*; [Eskenazis 2020](https://doi.org/10.1007/s00440-020-00973-y), *Polynomial inequalities on the Hamming cube*; [Borell 1979](https://doi.org/10.1007/bfb0070847), *On the integrability of Banach space valued Walsh polynomials*; [Pisier 2016](https://doi.org/10.1017/cbo9781316480588), *Martingales in Banach Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*


### Prefix-Bucket Walsh–Fourier Weight Decompositions on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.PrefixBucket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/PrefixBucket.lean) · 34 public theorems · 9 definitions · 518 lines

Prefix/suffix concatenation and projection equivalences on `Fin n → Bool` and `Finset (Fin n)`, Walsh character factorization across prefix-suffix splits, prefix-bucket Fourier weights $W_k(f, U) = \sum_{S : S_{\le k} = U} \widehat{f}(S)^2$, binary bucket splitting, Parseval heavy-bucket counting bounds, and the two-copy expectation identity underlying the Goldreich–Levin algorithm.

**Main declarations**

- `BooleanFunction.prefixJoin`, `BooleanFunction.prefixSplitEquiv`, `BooleanFunction.cubeExpect_prefixSplitEquiv`: prefix/suffix concatenation and hypercube expectation factorization on $\mathrm{Fin}\,n \to \mathrm{Bool}$.
- `BooleanFunction.prefixProj`, `BooleanFunction.suffixProj`, `BooleanFunction.extendPrefix0`, `BooleanFunction.extendPrefix1`, `BooleanFunction.extendPrefix0_injective`, `BooleanFunction.extendPrefix1_injective`, `BooleanFunction.extendPrefix0_ne_extendPrefix1`, `BooleanFunction.prefixProj_succ_eq_ite`, `BooleanFunction.walshChar_prefixJoin`: prefix/suffix subset projections, one-bit prefix extensions, and Walsh character factorization.
- `BooleanFunction.prefixBucketWeight`, `BooleanFunction.prefixBucketWeight_nonneg`, `BooleanFunction.prefixBucketWeight_zero`, `BooleanFunction.prefixBucketWeight_self`, `BooleanFunction.prefixBucketWeight_split`, `BooleanFunction.fourierCoeff_sq_le_prefixBucketWeight`, `BooleanFunction.sum_prefixBucketWeight`, `BooleanFunction.card_filter_prefixBucketWeight_ge_le`, `BooleanFunction.prefixBucketWeight_eq_cubeExpect_twoCopy`: prefix-bucket Fourier weights, binary splitting, Parseval counting bounds, and the two-copy product expectation identity.

**Sources**: [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [Friedgut 1998](https://doi.org/10.1007/pl00009809), *Boolean Functions With Low Average Sensitivity Depend On Few Coordinates*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Finite Product Markov Semigroup and Power Norms

`PaperLib.Analysis.BooleanFunction.ProductMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ProductMarkov.lean) · 16 public theorems · 5 definitions · 452 lines

Tensorized single-site Markov transition kernels, Markov operators, product expectations, and $L^r$ power norms $\|f\|_r = (\mathbb{E}_\mu[f^r])^{1/r}$ ($r \ne 0$) and $\|f\|_0 = \exp(\mathbb{E}_\mu[\log f])$ on finite product spaces $\prod_{i \in \iota} \Omega_i$:

- **Kernel and semigroup**: `prodMarkovSiteKernel`, `prodMarkovKernel`, `prodMarkovOp`, `prodMarkovExpect`, `prodMarkovPowerNorm`, together with definitional and zero-exponent unfolding lemmas.
- **Markov and $L^r$ expansion properties**: nonnegativity (`prodMarkovKernel_nonneg`), right stochasticity (`sum_prodMarkovKernel_right`), stationarity (`sum_prodMarkovKernel_left`, `prodMarkovExpect_prodMarkovOp`), semigroup law (`prodMarkovOp_add_time`), strict positivity (`prodMarkovOp_pos`), monotonicity (`prodMarkovPowerNorm_mono`), and $L^r$ expansion for $r < 1$ (`prodMarkovPowerNorm_prodMarkovOp_le`).

**Main declarations**

- `BooleanFunction.prodMarkovSiteKernel`, `BooleanFunction.prodMarkovKernel`, `BooleanFunction.prodMarkovOp`, `BooleanFunction.prodMarkovExpect`, `BooleanFunction.prodMarkovPowerNorm`.
- `BooleanFunction.prodMarkovKernel_nonneg`, `BooleanFunction.sum_prodMarkovKernel_right`, `BooleanFunction.sum_prodMarkovKernel_left`, `BooleanFunction.prodMarkovExpect_prodMarkovOp`, `BooleanFunction.prodMarkovOp_add_time`, `BooleanFunction.prodMarkovOp_pos`, `BooleanFunction.prodMarkovPowerNorm_mono`, `BooleanFunction.prodMarkovPowerNorm_prodMarkovOp_le`.

**Sources**: [Mossel, Oleszkiewicz & Sen 2013](https://doi.org/10.1007/s00039-013-0229-4), *On Reverse Hypercontractivity*; [Borell 1982](https://doi.org/10.1007/bf01318906), *Positivity improving operators and hypercontractivity*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Mossel–Oleszkiewicz–Sen Reverse Hypercontractivity

`PaperLib.Analysis.BooleanFunction.ReverseHypercontractivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/ReverseHypercontractivity.lean) · 1 public theorems · 2 definitions · 1,269 lines

Self-contained formalization under standard Lean axioms of the Mossel–Oleszkiewicz–Sen (2013) reverse hypercontractive inequality on finite product probability spaces:

- **Single-site and tensorized reverse hypercontractivity**: proved via the elementary hyperbolic inequality, the finite-space reverse logarithmic Sobolev inequality, Gross's ODE along $p(s) = 1 - (1 - p)e^s$, and Minkowski / reverse-Minkowski / Hölder tensorization across coordinates (`mos_reverse_hypercontractivity`).

**Main declarations**

- `BooleanFunction.mos_reverse_hypercontractivity`.

**Sources**: [Mossel, Oleszkiewicz & Sen 2013](https://doi.org/10.1007/s00039-013-0229-4), *On Reverse Hypercontractivity*; [Borell 1982](https://doi.org/10.1007/bf01318906), *Positivity improving operators and hypercontractivity*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Canonical Sensitivity Pillars: Eldan–Gross and Directed Talagrand Inequalities

`PaperLib.Analysis.BooleanFunction.SensitivityPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SensitivityPillars.lean) · 12 public theorems · 0 definitions · 445 lines

This module proves the two canonical sensitivity–influence and directed-sensitivity inequalities on the discrete Boolean hypercube under standard Lean axioms and derives their polymorphic `Fintype` interfaces and variance/influence consequences:

1. **Eldan–Gross sensitivity–influence inequality** (`BooleanFunction.eldan_gross_sensitivity`; Eldan–Gross, *Invent. Math.* 230, 2022, Corollary 6 / Theorem 7, resolving Talagrand's 1997 conjecture), proved here with explicit constant $c = 1/4$ via discrete quadratic noise-gradient tensorization and coordinate-exposure martingale hypercontractivity, together with its coordinate-polymorphic `Fintype` transport (`BooleanFunction.eldan_gross_sensitivity_fintype`), Talagrand's 1993 undirected sensitivity inequality (`BooleanFunction.talagrand_sensitivity`, `BooleanFunction.talagrand_sensitivity_fintype`), $\pm 1$-valued variance forms (`BooleanFunction.IsBoolValued.eldan_gross_sensitivity_cubeVar`, `BooleanFunction.IsBoolValued.talagrand_sensitivity_cubeVar`), and recovery of the quadratic-in- variance Kahn–Kalai–Linial maximal-influence bound (`BooleanFunction.eldan_gross_implies_kkl_sq`, `BooleanFunction.eldan_gross_implies_kkl_sq_fintype`).
2. **Directed Talagrand inequality** (`BooleanFunction.directed_talagrand_sensitivity`; Khot–Minzer–Safra, *SIAM J. Comput.* 47(6), 2018, Theorem 1.6, and Pallavoor–Raskhodnikova–Waingarten, *Random Structures Algorithms* 60(2), 2022, Theorem 1.2), proved here with explicit constant $c = 1/320$ via in-place coordinate splitting and strong dimension induction on random-order switch distance, together with its `DecidableEq`-free `Fintype` transport (`BooleanFunction.directed_talagrand_sensitivity_fintype`) and its antitone and bipartite monotone–antimonotone variance corollaries (`BooleanFunction.directed_talagrand_antitone_boolVar`, `BooleanFunction.directed_talagrand_bipartite_boolVar`).

**Main declarations**

- `BooleanFunction.eldan_gross_sensitivity`: the Eldan–Gross sensitivity–influence inequality on `(Fin n → Bool) → Bool`.
- `BooleanFunction.eldan_gross_sensitivity_fintype`: transport of the Eldan–Gross inequality to arbitrary `[Fintype ι] [DecidableEq ι]` with the identical constant.
- `BooleanFunction.talagrand_sensitivity`, `BooleanFunction.talagrand_sensitivity_fintype`: derivations of Talagrand's undirected $\sqrt{\mathrm{sens}}$ bound.
- `BooleanFunction.IsBoolValued.eldan_gross_sensitivity_cubeVar`, `BooleanFunction.IsBoolValued.talagrand_sensitivity_cubeVar`: $\pm 1$-valued forms in terms of `BooleanFunction.cubeVar` and `BooleanFunction.coordInf`.
- `BooleanFunction.eldan_gross_implies_kkl_sq`, `BooleanFunction.eldan_gross_implies_kkl_sq_fintype`: Cauchy–Schwarz deduction of the $\Omega(\mathrm{Var}_{0, 1}(f)^2 (\log n) / n)$ maximal-influence lower bound.
- `BooleanFunction.directed_talagrand_sensitivity`: the directed Talagrand negative-sensitivity inequality on `(Fin n → Bool) → Bool`.
- `BooleanFunction.directed_talagrand_sensitivity_fintype`: transport of the directed Talagrand inequality to arbitrary `[Fintype ι]` with the identical constant.
- `BooleanFunction.directed_talagrand_antitone_boolVar`, `BooleanFunction.directed_talagrand_bipartite_boolVar`: antitone and bipartite monotone–antimonotone variance lower bounds for expected square-root negative sensitivity.

**Sources**: [Eldan & Gross 2022](https://doi.org/10.1007/s00222-022-01135-8), *Concentration on the Boolean hypercube via pathwise stochastic analysis*; [Talagrand 1993](https://doi.org/10.1007/bf01895691), *Isoperimetry, logarithmic Sobolev inequalities on the discrete cube, and Margulis' graph connectivity theorem*; [Khot, Minzer & Safra 2018](https://doi.org/10.1137/16m1065872), *On Monotonicity Testing and Boolean Isoperimetric-type Theorems*; [Pallavoor, Raskhodnikova & Waingarten 2021](https://doi.org/10.1002/rsa.21029), *Approximating the distance to monotonicity of Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Spectral Calculus on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.SpectralCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SpectralCalculus.lean) · 169 public theorems · 19 definitions · 1,276 lines

Uniform expectations, $L^p$ norms, Walsh–Fourier spectral calculus, discrete derivatives, influences, the discrete Poincaré inequality, degree-one Boolean classifications, and exact affine fourth moments on $(\iota \to \mathrm{Bool}) \to \mathbb{R}$.

**Main declarations**

- `BooleanFunction.cubeExpect`, `BooleanFunction.cubeInner`, `BooleanFunction.cubeVar`, `BooleanFunction.cubeLpNorm`, `BooleanFunction.cubeLpNorm_mono`, `BooleanFunction.cubeLpNorm_add_le`, `BooleanFunction.abs_cubeInner_le_cubeLpNorm_mul`, `BooleanFunction.cubeLpNorm_le_of_forall_cubeInner_le`.
- `BooleanFunction.walshChar`, `BooleanFunction.fourierCoeff`, `BooleanFunction.fourier_inversion`, `BooleanFunction.walshLinearEquiv`, `BooleanFunction.walshBasis`, `BooleanFunction.linearIndependent_walshChar`, `BooleanFunction.span_range_walshChar`, `BooleanFunction.plancherel`, `BooleanFunction.parseval`, `BooleanFunction.fourierLevelProj`, `BooleanFunction.fourierTruncProj`, `BooleanFunction.fourierWeight`, `BooleanFunction.HasFourierDegreeLE`, `BooleanFunction.HasFourierDegreeLE.mul`.
- `BooleanFunction.coordExpect`, `BooleanFunction.coordDiff`, `BooleanFunction.coordExpect_eq_sum_fourierCoeff`, `BooleanFunction.coordDiff_eq_sum_fourierCoeff`, `BooleanFunction.coordInf`, `BooleanFunction.totalInf`, `BooleanFunction.cubeVar_le_totalInf`, `BooleanFunction.cubeVar_eq_totalInf_iff_hasFourierDegreeLE_one`.
- `BooleanFunction.IsBoolValued`, `BooleanFunction.DependsOnlyOn`, `BooleanFunction.IsSignedDictatorOrConst`, `BooleanFunction.isBoolValued_and_hasFourierDegreeLE_one_iff`, `BooleanFunction.cubeExpect_affine_sq`, `BooleanFunction.cubeExpect_affine_pow_four`, `BooleanFunction.cubeExpect_affine_pow_four_le`, `BooleanFunction.HasFourierDegreeLE.cubeExpect_pow_four_le_three_mul_sq`, `BooleanFunction.cubeExpect_fourierTruncProj_one_sq`, `BooleanFunction.cubeExpect_fourierTruncProj_one_pow_four`.

**Sources**: [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Walsh–Fourier Spectral Norm and Signed Subspace Decompositions

`PaperLib.Analysis.BooleanFunction.SpectralDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SpectralDecomposition.lean) · 66 public theorems · 12 definitions · 1,007 lines

Walsh–Fourier analysis, spectral norm $\|f\|_A = \sum_\gamma |\widehat{f}(\gamma)|$, $\{0, 1\}$-valued Boolean functions, signed linear subspace decompositions, and the unconditional Shpilka–Tal–Volk theorem on finite $\mathbb{F}_2$-vector spaces.

**Main declarations**

- `zmod2Sign`, `sum_zmod2Sign_eq_zero_of_ne`, `submoduleOrderIsoAddSubgroup`, `card_eq_two_pow_finrank`, `spanSingletonSup_eq_union_vadd`, `dotProductDualEquiv`.
- `walshFourier`, `sum_walshFourier_mul_zmod2Sign`, `sum_walshFourier_sq`, `sum_walshFourier_mul_walshFourier`, `spectralNorm`, `abs_apply_le_spectralNorm`.
- `IsBooleanValued`, `IsSignedSubspaceSum`, `isSignedSubspaceSum_indicator_vadd_submodule`, `exists_isSignedSubspaceSum_of_isBooleanValued`, `exists_constant_isSignedSubspaceSum_of_isBooleanValued`.

**Sources**: [Green & Sanders 2008](https://doi.org/10.1007/s00039-008-0654-y), *Boolean Functions with small Spectral Norm*; [Shpilka, Tal & Volk 2015](https://doi.org/10.1007/s00037-015-0110-y), *On the Structure of Boolean Functions with Small Spectral Norm*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Logachev, Sal'nikov & Yashchenko 2012](https://doi.org/10.1090/mmono/241), *Boolean Functions in Coding Theory and Cryptography*


### Unconditional Subexponential Discrete Bohnenblust–Hille and Level-$\ell$ $\ell_1$ Growth

`PaperLib.Analysis.BooleanFunction.SubexponentialBohnenblustHille` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SubexponentialBohnenblustHille.lean) · 11 public theorems · 3 definitions · 859 lines

This module derives the dimension-unrestricted discrete Bohnenblust–Hille inequality on the Boolean hypercube, gives a complete unconditional proof of the Defant–Mastyło–Pérez subexponential bound for the optimal discrete Bohnenblust–Hille constants under standard Lean axioms, and derives level-$\ell$ $\ell_1$-Fourier growth consequences:

1. **Dimension-unrestricted Bohnenblust–Hille inequality and level-$\ell$ $\ell_1$-Fourier growth**: lifting bounded-degree polynomials across disjoint-sum hypercubes $\Omega_{\iota \oplus \mathrm{Fin}\,d}$ removes the dimension constraint $d \le |\iota|$ from `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le_sharp_of_le_card`, and combining Hölder's inequality over $\binom{n}{\ell}$ level-$\ell$ subsets with Figiel's Rademacher projection inequality yields the level-$\ell$ $\ell_1$-Fourier growth bounds in terms of `BooleanFunction.discreteBohnenblustHilleConst`.
2. **Defant–Mastyło–Pérez subexponential Bohnenblust–Hille theorem** (`BooleanFunction.defant_mastylo_perez_bohnenblustHille`; Defant, Mastyło, and Pérez, *Math. Ann.* 374 (2019), 653–680, Theorem 1; *J. Funct. Anal.* 275 (2018), 3115–3147, Theorem 4.2): existence of a universal constant $\kappa > 0$ such that $B_d^{\{\pm 1\}} \le \exp(\kappa\sqrt{d\log d})$ for all $d \ge 1$, proved by partitioning into small degrees $d < 1296$ (via `bhPolyConst`) and large degrees $d \ge 1296$ with level cutoff $k = \lfloor \sqrt{d / \log d} \rfloor$ and ray-shift parameter $r = k / d$ combining `sum_powersetCard_rpow_fourierCoeff_le_hypercontractive` with levelwise homogeneous bounds, together with subexponential consequences for global $\ell_{2d / (d + 1)}$ and level-$\ell$ $\ell_1$ Walsh–Fourier norms.
3. **Degree-one base case and positivity sharpness**: exact validity at $d = 1$ for all $\kappa \in \mathbb{R}$, and refutation of any nonpositive constant $\kappa \le 0$ at $d = 2$ via $\sqrt{2} \le B_2^{\{\pm 1\}}$.

**Main declarations**

- `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le_discreteBohnenblustHilleConst`, `BooleanFunction.HasFourierDegreeLE.sum_rpow_fourierCoeff_le_discreteBohnenblustHilleConst_fin`: dimension-unrestricted sharp discrete Bohnenblust–Hille inequality for all $d \ge 1$ and finite index types $\iota$.
- `BooleanFunction.sum_powersetCard_rpow_fourierCoeff_le_discreteBohnenblustHilleConst`, `BooleanFunction.sum_powersetCard_abs_fourierCoeff_le_norm_fourierLevelProj`, `BooleanFunction.HasFourierDegreeLE.sum_powersetCard_abs_fourierCoeff_le_chebyshevTildeCoeff`, `BooleanFunction.HasFourierDegreeLE.sum_powersetCard_abs_fourierCoeff_le_factorial`: level-$\ell$ $\ell_1$-Fourier growth bounds via Hölder's inequality and Figiel's projection bound.
- `BooleanFunction.defant_mastylo_perez_bohnenblustHille`: unconditional proof of the Defant–Mastyło–Pérez subexponential bound $B_d^{\{\pm 1\}} \le \exp(\kappa\sqrt{d\log d})$.
- `BooleanFunction.exists_subexponential_bohnenblustHille_bound`, `BooleanFunction.exists_subexponential_level_l1_fourierCoeff_bound`: unconditional subexponential $\ell_{2d / (d + 1)}$ and level-$\ell$ $\ell_1$ Walsh–Fourier bounds.
- `BooleanFunction.discreteBohnenblustHilleConst_one_eq_exp_sqrt_log`, `BooleanFunction.not_forall_discreteBohnenblustHilleConst_le_exp_of_nonpos`: degree-one base case and $\kappa > 0$ sharpness counterexample.

**Sources**: [Defant, Mastyło & Pérez 2018](https://doi.org/10.1007/s00208-018-1756-y), *On the Fourier spectrum of functions on Boolean cubes*; [Defant, Mastyło & Pérez 2018](https://doi.org/10.1016/j.jfa.2018.05.009), *Bohr's phenomenon for functions on the Boolean cube*; [Bohnenblust & Hille 1931](https://doi.org/10.2307/1968255), *On the Absolute Convergence of Dirichlet Series*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Blei 2001](https://doi.org/10.1017/cbo9780511543012), *Analysis in Integer and Fractional Dimensions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Sub-Quadratic Self-Improving Homogeneous Walsh Chaos Bounds

`PaperLib.Analysis.BooleanFunction.SubquadraticChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SubquadraticChaos.lean) · 7 public theorems · 0 definitions · 305 lines

Continuity of hypercube $L^p$ functionals $p \mapsto \|f\|_p$ on $(0, \infty)$ and the Ivanisvili–Tkocz sub-quadratic self-improving moment inequality \[ \|h\|_q \le \exp\Bigl(\Bigl(\frac{1}{p} - \frac{1}{q}\Bigr) d\Bigr) \|h\|_p \qquad (0 &lt; p \le q \le 2) \] for degree-$d$ homogeneous Walsh polynomials on $(\iota \to \mathrm{Bool})$ over arbitrary finite index types `[Fintype ι]`, proved under standard Lean axioms by combining Beckner's dual-exponent complex hypercontractivity at $r \in (1, 2)$ with Hölder log-convexity and passing to the left-hand limit $r \to 2^-$.

**Main declarations**

- `BooleanFunction.continuousOn_cubeLpNormC`: continuity of $p \mapsto \|f\|_p$ on $(0, \infty)$.
- `BooleanFunction.IsWalshHomogeneous.cubeLpNormC_le_exp_one_div_sub`: complex sub-quadratic self-improving moment bound $\|h\|_q \le \exp((1 / p - 1 / q) d) \|h\|_p$ for $0 < p \le q \le 2$.
- `BooleanFunction.cubeLpNorm_le_exp_one_div_sub_of_fourierLevelProj_eq`: real-valued level-$d$ homogeneous chaos moment bound for $0 < p \le q \le 2$.
- `BooleanFunction.IsWalshHomogeneous.cubeLpNormC_two_le_exp_one_mul_one`, `BooleanFunction.cubeLpNorm_two_le_exp_one_mul_one_of_fourierLevelProj_two`: degree-$2$ $(1, 2)$ specializations $\|h\|_2 \le e\,\|h\|_1$ and $\|f\|_2 \le e\,\|f\|_1$.
- `BooleanFunction.fourierLevelProj_two_fin_three_witness`, `BooleanFunction.subquadratic_chaos_sharpness_witness`: concrete non-degenerate degree-$2$ positive witness on $\mathrm{Fin}\,3$ and sharpness witnesses showing failure without degree homogeneity or when $p > q$.

**Sources**: [Latała 2006](https://doi.org/10.1214/009117906000000421), *Estimates of moments and tails of Gaussian chaoses*; [Kwapień 1987](https://doi.org/10.1214/aop/1176992081), *Decoupling Inequalities for Polynomial Chaos*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Boolean Functions, Polynomial Degree, and Dictators on the Symmetric Group

`PaperLib.Analysis.BooleanFunction.SymmetricGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/SymmetricGroup.lean) · 96 public theorems · 10 definitions · 906 lines

Flags: states conjecture(s)

Point-evaluation cosets, $\{0, 1\}$-valued coordinate indicators $x_{ij}(\pi)$, uniform expectation and probability on `Equiv.Perm α`, polynomial degree, linear functions and dictators, the Ellis–Friedgut–Pilpel theorem (*J. Amer. Math. Soc.* 24 (2011), 649–682; Filmus, *Discrete Analysis* 2021:25), and the Kindler–Safra stability conjecture with its degree-zero base case.

**Main declarations**

- `permCoset`, `disjoint_permCoset_iff`, `permCoord`, `symExpect`, `symProb`, `HasPermDegreeLE`.
- `IsPermLinear`, `isPermLinear_iff_hasPermDegreeLE_one`, `IsPermDictator`, `isPermDictator_iff_disjoint_coset_sum`, `ellis_friedgut_pilpel`.
- `KindlerSafraPermConjecture`, `KindlerSafraPermConjectureFull`, `kindlerSafraPermConjecture_zero`, `exists_degree_two_boolean_not_dictator`.

**Literature-linked results**

- *conjecture, close match* — Open degree-indexed Kindler-Safra stability conjecture for Boolean functions on the symmetric group close in L2 to low-degree polynomials. (1 declaration; Ellis, Friedgut & Pilpel 2011; Ellis, Filmus & Friedgut 2013)
- *conjecture, close match* — Open full Kindler-Safra stability conjecture quantifying over all polynomial degrees d for Boolean functions on the symmetric group. (1 declaration; Ellis, Friedgut & Pilpel 2011; Ellis, Filmus & Friedgut 2013)

**Sources**: [Ellis, Friedgut & Pilpel 2011](https://doi.org/10.1090/s0894-0347-2011-00690-5), *Intersecting families of permutations*; [Ellis, Filmus & Friedgut 2013](https://doi.org/10.1002/rsa.20515), *A stability result for balanced dictatorships in Sn*; [Filmus 2016](https://doi.org/10.37236/4567), *An Orthogonal Basis for Functions over a Slice of the Boolean Hypercube*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Ben-Or–Linial Tribes Function and Asymptotic Sharpness of KKL

`PaperLib.Analysis.BooleanFunction.Tribes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/Tribes.lean) · 60 public theorems · 4 definitions · 745 lines

This module formalizes the Ben-Or–Linial tribes Boolean function $\mathrm{Tribes}_w$ on the $n_w = w\,2^w$-coordinate product index space `BooleanFunction.TribesIdx` $= \mathrm{Fin}(2^w) \times \mathrm{Fin}\,w$, computes its exact acceptance probability, expectation, variance, coordinate influences, and total influence via multilinear $\{0, 1\}$ polynomial factorization across independent tribes, and establishes the asymptotic $O((\log n_w) / n_w)$ maximal-influence upper bound demonstrating the sharpness of the logarithmic factor in the Kahn–Kalai–Linial theorem.

**Main declarations**

- `BooleanFunction.TribesIdx`, `BooleanFunction.card_tribesIdx`, `BooleanFunction.two_le_card_tribesIdx`: the product coordinate space $\mathrm{Fin}(2^w) \times \mathrm{Fin}\,w$ of cardinality $w\,2^w$ ($\ge 2$ for $w \ge 1$).
- `BooleanFunction.tribeAllTrue`, `BooleanFunction.tribesBool`, `BooleanFunction.tribesFun`, `BooleanFunction.isBoolValued_tribesFun`, `BooleanFunction.tribesFun_eq_prod_toReal`: unanimity indicators on individual tribes, disjunctive Boolean tribes predicate, $\pm 1$ tribes function, Boolean-valuedness, and exact multilinear polynomial representation.
- `BooleanFunction.cubeExpect_prod_tribes`, `BooleanFunction.cubeExpect_tribesBool_false`, `BooleanFunction.cubeExpect_tribesFun`: product expectation across tribes and exact acceptance probability $(1 - 2^{-w})^{2^w}$ and uniform expectation $2(1 - 2^{-w})^{2^w} - 1$.
- `BooleanFunction.one_sub_two_inv_pow_lt_sq`, `BooleanFunction.prob_tribesFun_lt_succ`, `BooleanFunction.strictMono_prob_tribesFun`, `BooleanFunction.one_fourth_le_prob_tribesFun`, `BooleanFunction.prob_tribesFun_lt_one_half`, `BooleanFunction.prob_tribesFun_le_one_half`, `BooleanFunction.cubeVar_tribesFun`, `BooleanFunction.three_fourths_le_cubeVar_tribesFun`: strict monotonicity of $(1 - 2^{-w})^{2^w}$, the $[1/4, 1/2]$ acceptance-probability sandwich for $w \ge 1$, exact variance formula, and uniform variance lower bound $\mathrm{Var} \ge 3/4$.
- `BooleanFunction.tribesFun_ne_flipCoord_iff`, `BooleanFunction.coordInf_tribesFun_eq_inv_pow`, `BooleanFunction.coordInf_tribesFun`, `BooleanFunction.coordInf_tribesFun_pos`, `BooleanFunction.coordInf_tribesFun_le_two_mul_div_card`, `BooleanFunction.coordInf_tribesFun_le_log_div_card`, `BooleanFunction.totalInf_tribesFun`, `BooleanFunction.tribesFun_kkl_sharpness`: coordinate sensitivity characterization, exact coordinate influence $2^{1 - w}(1 - 2^{-w})^{2^w - 1}$, exact total influence $2 w (1 - 2^{-w})^{2^w - 1}$, and the $\frac{2}{\log 2}\frac{\log n_w}{n_w}$ upper bound.
- `BooleanFunction.dependsOnlyOn_tribesFun_iff`, `BooleanFunction.not_dependsOnlyOn_tribesFun_of_ne_univ`, `BooleanFunction.not_isSignedDictatorOrConst_tribesFun`, `BooleanFunction.not_hasFourierDegreeLE_one_tribesFun`: full junta support and separation from degree-one Boolean functions for $w \ge 1$.

**Sources**: [Ben-Or & Linial 1989](https://doi.org/10.1137/0402020), *A Robust Noncryptographic Protocol for Collective Coin Flipping*; [Kahn, Kalai & Linial 1988](https://doi.org/10.1109/sfcs.1988.21923), *The influence of variables on Boolean functions*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Garban & Steif 2014](https://doi.org/10.1017/cbo9781139924160), *Noise Sensitivity of Boolean Functions and Percolation*


### Two-Point Hypercontractivity and Sharpness on the Boolean Hypercube

`PaperLib.Analysis.BooleanFunction.TwoPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BooleanFunction/TwoPoint.lean) · 41 public theorems · 1 definitions · 840 lines

This module develops the two-point $L^p$ functional $\Psi_p(u, v) := \bigl((|u|^p + |v|^p) / 2\bigr)^{1/p}$, its affine singleton-character bridge to `BooleanFunction.cubeLpNorm` on $\iota \to \mathrm{Bool}$, the complete elementary proof of the sharp two-point Bonami–Beckner inequality across all exponent pairs $1 < p \le 2 \le q$ and correlations $|\rho| \le \sqrt{(p - 1)/(q - 1)}$, and the second-order asymptotic sharpness engine showing that the inequality fails above the critical correlation threshold $\sqrt{(p - 1)/(q - 1)}$.

**Main declarations**

- `BooleanFunction.twoPointLpNorm`: normalized two-point $L^p$ functional $((|u|^p + |v|^p) / 2)^{1/p}$, together with symmetry, scaling, power, monotonicity, triangle, Cauchy–Schwarz, and Hölder inequalities (`BooleanFunction.twoPointLpNorm_mono`, `BooleanFunction.twoPointLpNorm_add_le`, `BooleanFunction.abs_mean_mul_le_twoPointLpNorm_two`, `BooleanFunction.abs_mean_mul_le_twoPointLpNorm_mul`).
- `BooleanFunction.cubeLpNorm_affine_singleton`, `BooleanFunction.cubeLpNorm_affine_singleton_unconditional`: exact affine hypercube bridge identifying $\|a + b\chi_{\{i_0\}}\|_p$ on $\iota \to \mathrm{Bool}$ with `BooleanFunction.twoPointLpNorm p (a + b) (a - b)`.
- `BooleanFunction.one_add_sub_one_mul_sq_rpow_le_mean_rpow`: auxiliary scalar convexity inequality $(1 + (p - 1)t^2)^{p/2} \le ((1 + t)^p + (1 - t)^p) / 2$ for $1 < p \le 2$ and $t \in [0, 1]$.
- `BooleanFunction.twoPointLpNorm_two_le_twoPointLpNorm`, `BooleanFunction.twoPoint_bonami_beckner_le_two`: $(p, 2)$ two-point Bonami–Beckner inequality for $1 < p \le 2$ and $|\rho| \le \sqrt{p - 1}$.
- `BooleanFunction.twoPointLpNorm_le_twoPointLpNorm_two`, `BooleanFunction.twoPoint_bonami_beckner_two_le`: $(2, q)$ two-point Bonami–Beckner inequality for $2 \le q$ and $|\rho| \le 1 / \sqrt{q - 1}$.
- `BooleanFunction.twoPointLpNorm_bonami_beckner`, `BooleanFunction.twoPoint_bonami_beckner`, `BooleanFunction.twoPoint_bonami_beckner_rpow`: general $(p, q)$ two-point Bonami–Beckner inequality for $1 < p \le 2 \le q$ and $|\rho| \le \sqrt{(p - 1)/(q - 1)}$, in both norm and $q$-th-moment forms.
- `BooleanFunction.tendsto_twoPointLpNorm_add_sub_sub_one_div_sq`, `BooleanFunction.tendsto_twoPointLpNorm_add_sub_sub_one_div_sq_nhdsGT`, `BooleanFunction.exists_pos_twoPointLpNorm_lt_of_gt_sqrt`, `BooleanFunction.exists_pos_twoPointLpNorm_lt_of_sq_gt`, `BooleanFunction.exists_affine_singleton_cubeLpNorm_lt_of_gt_sqrt`: second-order asymptotic expansion $\lim_{\delta \to 0} (\Psi_s(1 + \delta, 1 - \delta) - 1) / \delta^2 = (s - 1) / 2$ for $s > 1$ and strict failure of two-point and affine-singleton hypercontractivity whenever $|\rho| > \sqrt{(p - 1)/(q - 1)}$.

**Sources**: [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de Lp(G)*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Gross 1975](https://doi.org/10.2307/2373688), *Logarithmic Sobolev Inequalities*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


