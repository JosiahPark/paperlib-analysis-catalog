# Microlocal Radial Propagation

Area `PaperLib.Analysis.MicrolocalRadialPropagation` of DeepMind's PaperLib: 41 modules, 1,008 public theorems, 330 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AgmonFourier` | 29 | Cylindrical Plancherel Disintegration and Agmon Product Waves |
| `BDivergence` | 49 | $\mathrm{b}$-Inner Products, Interior Divergence Theorem, and $\mathrm{b}$-Divergence |
| `BPoissonBracket` | 14 | Global Smooth $\mathrm{b}$-Poisson Bracket on the $\mathrm{b}$-Cosphere Bundle |
| `BVectorGeometry` | 30 | Smooth $\mathrm{b}$-Vector Field Geometry and Collar Scaling Endomorphism |
| `BesselInterp` | 22 | Complex Interpolation, Duality, Derivatives, and Translations on $H^s(\mathbb{R}^d)$ |
| `BoundaryDivergence` | 26 | Boundary Restriction of $\mathrm{b}$-Vector Fields and $\mathrm{b}$-Divergence |
| `BoundaryGeometry` | 32 | Boundary Geometry and Smooth $\mathrm{b}$-Vector Fields |
| `ChartBracket` | 29 | $\mathrm{b}$-Vector Field Symbols, Local Gram Frames, and Interior Cosphere Brackets |
| `CollarBracket` | 4 | Collar-Chart $\mathrm{b}$-Poisson Bracket on the $\mathrm{b}$-Cosphere Bundle |
| `CollarGeometry` | 2 | Global Smooth $\rho$-Adapted Boundary Collars |
| `CollarMetric` | 16 | Collar-Product Riemannian Metrics and Volume Decomposition |
| `CoordDiffOp` | 17 | Coordinate Differential Operators and Smooth Euclidean Cutoffs |
| `CoordOpAlgebra` | 36 | Algebraic Operations, Boundary Slicing, and Uniform Agmon Ellipticity on `CoordDiffOp` |
| `CosphereBundle` | 33 | Smooth Unit Tangent Sphere Bundle on a Manifold with Boundary |
| `CylDiffeo` | 27 | Universe-Lifted Hilbert Spaces, Weighted $\mathrm{b}$-Rellich Cutoffs, and Cylindrical Pullbacks |
| `DiffeoSobolev` | 10 | Smooth Bounded Multipliers and Local Diffeomorphisms on $H^s(\mathbb{R}^d)$ |
| `FredholmResolvent` | 14 | Mellin Strips, Coercive Fredholm Duality, and Meromorphic Resolvent Synthesis |
| `HalfSpaceCalculus` | 12 | Half-Space Smooth Calculus and Derivations on Manifolds with Boundary |
| `LocalElliptic` | 5 | Local Euclidean Elliptic Parametrices, Estimates, and Regularity |
| `RadiationField` | 39 | Friedlander Forward Radiation Fields and Unitary Energy Conservation |
| `SemiclassicalAtlas` | 63 | Adapted Box Atlases and Half-Cube Smooth Division |
| `SemiclassicalBracket` | 11 | Global Semiclassical Boundary $\mathrm{b}$-Poisson Bracket |
| `SemiclassicalBundle` | 41 | Smooth Orthonormal $\mathrm{b}$-Cotangent Fiber Frames |
| `SemiclassicalCalderon` | 5 | Quantitative Scalar $S^0_{0,0}$ Calderón–Vaillancourt Theorem |
| `SemiclassicalChart` | 37 | Logarithmic Chart Pullback and $C_b^\infty$ / Schwartz Transport on Adapted Atlases |
| `SemiclassicalCommutator` | 12 | Lie Brackets of $\mathrm{b}$-Vector Fields and Local Polynomial Poisson Brackets |
| `SemiclassicalDiffeo` | 23 | Global $C_b^\infty$ Diffeomorphisms and Multiplier Sobolev Bounds |
| `SemiclassicalFrame` | 22 | Smooth $\mathrm{b}$-Frame Transitions and $\mathrm{b}$-Vector Field Coordinates |
| `SemiclassicalHomSymbol` | 73 | Homogeneous $\mathrm{b}$-Symbols of Smooth $\mathrm{b}$-Differential Operators |
| `SemiclassicalInner` | 48 | Conjugation, $\mathrm{Diff}_{\mathrm{b}}$ Commutators, and Global $\mathrm{b}$-Inner Product |
| `SemiclassicalOps` | 40 | Integration by Parts, Formal Adjoints, and the Semiclassical $\mathrm{b}$-Operator Algebra |
| `SemiclassicalOverlap` | 9 | Chart-Overlap Sobolev Comparability and $\Psi_{\mathrm{b}, h}^m$ Mapping Bounds |
| `SemiclassicalParametrix` | 10 | Exact Finite-Step Left Parametrix and Local Semiclassical Elliptic Estimate |
| `SemiclassicalPhase` | 58 | Compactified Semiclassical $\mathrm{b}$-Cotangent Bundle ${}^{\mathrm{b}}\overline{T}^* X$ |
| `SemiclassicalPullback` | 3 | Pullback of Schwartz Functions and Uniform Semiclassical Sobolev Bounds |
| `SemiclassicalQuantization` | 13 | Uniform Sobolev Boundedness for Right-Quantized Semiclassical Symbols |
| `SemiclassicalSobolev` | 27 | Semiclassical Sobolev Norms and Three-Lines Interpolation on $\mathbb{R}^d$ |
| `SemiclassicalSymbolClass` | 32 | Scalar Uniform Semiclassical Symbol Class |
| `SemiclassicalSymbols` | 16 | Semiclassical Principal Symbols and Local Ellipticity Lower Bounds |
| `SemiclassicalTransition` | 1 | Local $C_b^\infty$ Chart-Transition Extensions on Manifolds with Boundary |
| `SymplecticBracket` | 18 | Euclidean Symplectic and Collar-Scaled Poisson Brackets |

### Cylindrical Plancherel Disintegration and Agmon Product Waves

`PaperLib.Analysis.MicrolocalRadialPropagation.AgmonFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/AgmonFourier.lean) · 29 public theorems · 10 definitions · 931 lines

This module establishes the cylindrical Fourier-Plancherel disintegration on `TauCeti.CoordinateSpace (n + 1)` into slices along the first real coordinate and provides parameter-dependent Sobolev norms `paramSobolevNormSq` and Agmon product waves `prodWave` with uniform $\zeta$-parameterized norm bounds.

**Main declarations**

- `Microlocal.consCoord`, `Microlocal.tailCoord`, `Microlocal.consCoordMeasEquiv`
- `Microlocal.sliceSchwartz`, `Microlocal.partialFourierX`, `Microlocal.paramSobolevNormSq`
- `Microlocal.norm_toBessel_sq_eq_integral_paramSobolevNormSq`
- `Microlocal.prodSchwartz`, `Microlocal.modulateSchwartz`, `Microlocal.prodWave`
- `Microlocal.exists_agmon_norm_bounds`

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Agmon 1962](https://doi.org/10.1002/cpa.3160150203), *On the eigenfunctions and on the eigenvalues of general elliptic boundary value problems*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*


### $\mathrm{b}$-Inner Products, Interior Divergence Theorem, and $\mathrm{b}$-Divergence

`PaperLib.Analysis.MicrolocalRadialPropagation.BDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BDivergence.lean) · 49 public theorems · 14 definitions · 1,327 lines

Develops $\mathrm{b}$-integration, the interior divergence theorem on manifolds with boundary, and formal adjoints of smooth $\mathrm{b}$-vector fields with respect to the $\mathrm{b}$-density $dV / \rho$:

1. **Interior density, division by $\rho$, and $\mathrm{b}$-inner products**: unique factorization `divRho : vanishingToInfiniteOrder ρ →ₗ[ℂ] vanishingToInfiniteOrder ρ`, the $\mathrm{b}$-volume integral `bInt` and positive-definite Hermitian inner product `bInner` on $\dot{C}^\infty(X; \mathbb{C})$, and the boundary inner product `bdryInner` on $C^\infty(\partial X; \mathbb{C})$.
2. **Interior divergence theorem**: `integral_divergence_eq_zero_of_tsupport_subset_interior` and `integral_mul_divergence_of_tsupport_subset_interior` for smooth vector fields supported in the interior $\{x \in X \mid 0 < \rho(x)\}$.
3. **$\mathrm{b}$-divergence and formal adjoints**: smooth normal coefficient `bCoeff`, $\mathrm{b}$-divergence `bDiv = div - bCoeff`, integration by parts for real and complex $\mathrm{b}$-vector fields, and the explicit formal adjoint `bVectorFieldFormalAdjoint` with respect to `bInner`.

**Main declarations**

- `Microlocal.divRho`, `Microlocal.bInt`, `Microlocal.bInner`, `Microlocal.bdryInt`, `Microlocal.bdryInner`.
- `Microlocal.integral_divergence_eq_zero_of_tsupport_subset_interior`, `Microlocal.integral_mul_divergence_of_tsupport_subset_interior`.
- `Microlocal.bCoeff`, `Microlocal.bDiv`, `Microlocal.bInt_realBVectorField`, `Microlocal.conjBVectorField`, `Microlocal.complexBDiv`, `Microlocal.bVectorFieldFormalAdjoint`, `Microlocal.bInner_bVectorField_eq`.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Leichtnam & Piazza 1997](https://doi.org/10.24033/msmf.382), *The b-pseudodifferential calculus on Galois coverings and a higher Atiyah-Patodi-Singer index theorem*


### Global Smooth $\mathrm{b}$-Poisson Bracket on the $\mathrm{b}$-Cosphere Bundle

`PaperLib.Analysis.MicrolocalRadialPropagation.BPoissonBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BPoissonBracket.lean) · 14 public theorems · 3 definitions · 945 lines

Glues the interior symplectic bracket `intBracket` and boundary-smooth collar bracket `colBracket` into the global smooth homogeneous degree-$(m_1, m_2)$ $\mathrm{b}$-Poisson bracket `bPoissonBracket` on `UnitTangentBundle n X`, and establishes its algebraic laws and generator identities for smooth multipliers and $\mathrm{b}$-vector fields.

**Main declarations**

- `Microlocal.bPoissonBracket`: global smooth $\mathrm{b}$-Poisson bracket $C^\infty({}^{\mathrm{b}}S^* X; \mathbb{C}) \times C^\infty({}^{\mathrm{b}}S^* X; \mathbb{C}) \to C^\infty({}^{\mathrm{b}}S^* X; \mathbb{C})$ of homogeneous degrees $(m_1, m_2)$.
- `Microlocal.bPoissonBracket_zero_left`, `Microlocal.bPoissonBracket_zero_right`, `Microlocal.bPoissonBracket_add_left`, `Microlocal.bPoissonBracket_add_right`, `Microlocal.bPoissonBracket_smul_left`, `Microlocal.bPoissonBracket_smul_right`, `Microlocal.bPoissonBracket_skew`, `Microlocal.bPoissonBracket_mul_left`, `Microlocal.bPoissonBracket_mul_right`: bilinearity, skew-symmetry, and graded Leibniz laws.
- `Microlocal.bPoissonBracket_pullback_pullback`, `Microlocal.bPoissonBracket_bVectorFieldSymbol_pullback`, `Microlocal.bPoissonBracket_bVectorFieldSymbol_bVectorFieldSymbol`: generator bracket identities for smooth multipliers and $\mathrm{b}$-vector fields.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Smooth $\mathrm{b}$-Vector Field Geometry and Collar Scaling Endomorphism

`PaperLib.Analysis.MicrolocalRadialPropagation.BVectorGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BVectorGeometry.lean) · 30 public theorems · 11 definitions · 935 lines

Constructs the collar scaling profiles $\lambda$ and $\mu$, the global $\mathrm{b}$-tangent scaling endomorphism $\Phi : TX \to TX$ adapted to a `RhoCollar` with interior inverse $\Phi^{-1}$, and identifies smooth real $\mathrm{b}$-vector fields with smooth sections of $TX$.

**Main declarations**

- `Microlocal.collarEps`, `Microlocal.collarLam`, `Microlocal.collarMu`, `Microlocal.bMap`, `Microlocal.bMapInv`: collar scaling functions and the global bundle endomorphism $\Phi : TX \to TX$ with interior inverse $\Phi^{-1}$.
- `Microlocal.contMDiff_bMap_apply`: global smoothness of $x \mapsto \Phi_x(W(x))$.
- `Microlocal.realBVectorFieldSection`, `Microlocal.contMDiff_realBVectorFieldSection`: identification of smooth real $\mathrm{b}$-vector fields with smooth sections of $TX$.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Complex Interpolation, Duality, Derivatives, and Translations on $H^s(\mathbb{R}^d)$

`PaperLib.Analysis.MicrolocalRadialPropagation.BesselInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BesselInterp.lean) · 22 public theorems · 9 definitions · 1,261 lines

Analytic Euclidean Bessel-potential tools used to construct weighted $\mathrm{b}$-Sobolev spaces and prove multiplier and diffeomorphism invariance:

1. **Scalar Bessel duality (`scalarDualEquiv`)**: isometric $\mathbb{C}$-linear identification $H^{-s}(E, \mathbb{C}) \simeq_{\mathrm{li}} (H^s(E, \mathbb{C}))^\star$ extending $(u, w) \mapsto \int u(x) w(x)\,dx$.
2. **Band-limited Schwartz density & complex interpolation (`exists_bessel_interp`)**: Hadamard three-line interpolation on $H^s(E, \mathbb{C})$ for operators agreeing on Schwartz space, plus integer-to-real interpolation for Schwartz linear maps (`exists_norm_schwartzLM_toBessel_le`).
3. **Exact order-shift norm identity, coordinate derivatives, and translations**: $\|u\|_{H^{s+1}}^2 = \|u\|_{H^s}^2 + (2\pi)^{-2} \sum_j \|\partial_j u\|_{H^s}^2$, bounded coordinate derivatives `coordDerivSobolev`, and translation isometries `translateSobolev`.

**Public declarations** (extracted from source; the module docstring lists none)

`complexToStrongDualₗᵢ`, `besselPostcompₗᵢ`, `scalarDualEquiv`, `bandLimitedSubmodule`, `exists_bessel_interp`, `coordDerivSobolev`, `translateSchwartz`, `translateSobolev`

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*


### Boundary Restriction of $\mathrm{b}$-Vector Fields and $\mathrm{b}$-Divergence

`PaperLib.Analysis.MicrolocalRadialPropagation.BoundaryDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BoundaryDivergence.lean) · 26 public theorems · 11 definitions · 1,338 lines

Restricts smooth $\mathrm{b}$-vector fields and $\mathrm{b}$-divergences on a compact smooth manifold with boundary $(X, \rho)$ equipped with a collar product metric to the boundary manifold $\partial X$.

**Main declarations**

- `Microlocal.restrictToBoundaryReal`, `Microlocal.restrictToBoundary`: smooth restriction of real- and complex-valued smooth functions from $X$ to $\partial X$.
- `Microlocal.collarExtendBoundaryReal`, `Microlocal.collarExtendBoundary`: smooth collar extension of smooth functions from $\partial X$ to $X$.
- `Microlocal.bdryVectorField`, `Microlocal.contMDiff_bdryVectorField`: the smooth tangent vector field on $\partial X$ induced by a real $\mathrm{b}$-vector field.
- `Microlocal.restrictRealBVectorField`, `Microlocal.restrictBVectorField`: boundary restrictions of real and complex $\mathrm{b}$-vector fields as derivations on $C^\infty(\partial X)$.
- `Microlocal.bDiv_restrict_boundary`: under a collar product metric, the boundary value of the $\mathrm{b}$-divergence $\mathrm{div}_{\mathrm{b}}(\delta)|_{\partial X}$ equals the boundary Riemannian divergence $\mathrm{div}_{\partial X}(\delta|_{\partial X})$.
- `Microlocal.bdryInner_restrictBVectorField_eq`: formal-adjoint identity on $\partial X$ matching the restriction of `bVectorFieldFormalAdjoint`.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Leichtnam & Piazza 1997](https://doi.org/10.24033/msmf.382), *The b-pseudodifferential calculus on Galois coverings and a higher Atiyah-Patodi-Singer index theorem*


### Boundary Geometry and Smooth $\mathrm{b}$-Vector Fields

`PaperLib.Analysis.MicrolocalRadialPropagation.BoundaryGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/BoundaryGeometry.lean) · 32 public theorems · 8 definitions · 550 lines

Foundational smooth-manifold geometry for Melrose's $\mathrm{b}$-calculus on manifolds with boundary (under standard Lean axioms):

1. **Smooth boundary defining functions (`Microlocal.IsSmoothBoundaryDefFun`)**: nonnegative smooth functions $\rho \in C^\infty(X; \mathbb{R})$ vanishing precisely on $\partial X$ with nonvanishing manifold differential along $\partial X$, closed under positive smooth rescaling (`IsSmoothBoundaryDefFun.mul_pos`), and satisfied by `1` on boundaryless manifolds.
2. **Smooth $\mathrm{b}$-vector fields $\mathcal{V}_{\mathrm{b}}(X)$, differential operators $\mathrm{Diff}_{\mathrm{b}}^k(X)$, and $\dot{C}^\infty(X; \mathbb{C})$**: derivations of $C^\infty(X; \mathbb{C})$ preserving the boundary ideal $\rho \cdot C^\infty(X; \mathbb{C})$ (`IsBVectorField`, `bVectorFields`), closed under $C^\infty$-scaling, Lie brackets, and positive rescaling of $\rho$; the $\mathbb{C}$-submodule $\dot{C}^\infty(X; \mathbb{C})$ of functions vanishing to infinite order at $\partial X$ (`vanishingToInfiniteOrder`), with canonical multiplication and $\mathrm{b}$-vector-field endomorphisms (`mulOnVanishing`, `bVectorFieldOnVanishing`), Leibniz commutator law, and graded algebra $\mathrm{Diff}_{\mathrm{b}}^k(X)$ (`bDiffOpSubmodule`).

**Main declarations**

- `Microlocal.IsSmoothBoundaryDefFun`, `Microlocal.IsSmoothBoundaryDefFun.pos_iff_isInteriorPoint`, `Microlocal.IsSmoothBoundaryDefFun.mul_pos`, `Microlocal.isSmoothBoundaryDefFun_const_one_of_boundary_eq_empty`.
- `Microlocal.IsBVectorField`, `Microlocal.isBVectorField_lie`, `Microlocal.isBVectorField_mul_pos_iff`, `Microlocal.bVectorFields`, `Microlocal.vanishingToInfiniteOrder`, `Microlocal.vanishingToInfiniteOrder_mul_pos_eq`, `Microlocal.vanishingToInfiniteOrder_eq_top_of_pos`, `Microlocal.mulOnVanishing`, `Microlocal.bVectorFieldOnVanishing`, `Microlocal.bVectorFieldOnVanishing_comm_mulOnVanishing`, `Microlocal.bDiffOpSubmodule`, `Microlocal.comp_mem_bDiffOpSubmodule`.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Dyatlov & Zworski 2019](https://doi.org/10.1090/gsm/200), *Mathematical Theory of Scattering Resonances*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*


### $\mathrm{b}$-Vector Field Symbols, Local Gram Frames, and Interior Cosphere Brackets

`PaperLib.Analysis.MicrolocalRadialPropagation.ChartBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/ChartBracket.lean) · 29 public theorems · 9 definitions · 1,351 lines

Constructs the order-$1$ smooth $\mathrm{b}$-principal symbol of smooth real and complex $\mathrm{b}$-vector fields on `UnitTangentBundle n X`, together with the local Gram-matrix frame calculus and the chart-independent interior cosphere $\mathrm{b}$-Poisson bracket `intBracket`.

**Main declarations**

- `Microlocal.realBVectorFieldSymbol`, `Microlocal.bVectorFieldSymbol`: order-$1$ smooth $\mathrm{b}$-principal symbols of real and complex $\mathrm{b}$-vector fields on `UnitTangentBundle n X`, with homogeneity, additivity, and $C^\infty$-module laws.
- `Microlocal.gramOp`, `Microlocal.eucAdj`: local Euclidean Gram operator and adjoint for smooth frames on `TangentBundle (𝓡∂ (n + 1)) X`.
- `Microlocal.intLift`, `Microlocal.intCovector`, `Microlocal.intBracket`: interior chart covector lift, chart-smoothness (`contMDiffAt_intBracket`), and symplectic chart independence (`intBracket_indep`).

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Collar-Chart $\mathrm{b}$-Poisson Bracket on the $\mathrm{b}$-Cosphere Bundle

`PaperLib.Analysis.MicrolocalRadialPropagation.CollarBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CollarBracket.lean) · 4 public theorems · 14 definitions · 1,338 lines

Flags: 1 formalization caveat

Constructs the collar-chart coordinates, $\mathrm{b}$-frame, covector lift, and collar-chart $\mathrm{b}$-Poisson bracket `colBracket` smooth up to $\partial X$, and proves its exact agreement with the interior symplectic bracket `intBracket` on $X^\circ = \{\rho > 0\}$.

**Main declarations**

- `Microlocal.colChartSet`, `Microlocal.isOpen_colChartSet`: collar chart domain on $X$.
- `Microlocal.colBracket`, `Microlocal.contMDiffAt_colBracket`: collar-chart $\mathrm{b}$-Poisson bracket on `UnitTangentBundle n X`, smooth up to $\partial X$.
- `Microlocal.colBracket_eq_intBracket`: agreement of `colBracket` with `intBracket` on $X^\circ = \{\rho > 0\}$.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Global Smooth $\rho$-Adapted Boundary Collars

`PaperLib.Analysis.MicrolocalRadialPropagation.CollarGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CollarGeometry.lean) · 2 public theorems · 2 definitions · 1,099 lines

Constructs a global smooth boundary collar diffeomorphism adapted to an arbitrary smooth boundary defining function $\rho$ on a compact smooth manifold with boundary $(X, \rho)$: $$\{x \in X \mid \rho(x) &lt; \varepsilon_0\} \simeq_m^\infty \partial X \times [0, \varepsilon_0)$$ fixing $\partial X$ at height $0$ and intertwining $\rho$ with the normal coordinate.

**Main declarations**

- `Microlocal.RhoCollar`: bundled global smooth $\rho$-adapted boundary collar diffeomorphism.
- `Microlocal.exists_sublevel_subset_of_isOpen_boundary`: compactness sublevel-set lemma near $\partial X$.
- `Microlocal.exists_rhoCollar`: existence of a global smooth $\rho$-adapted boundary collar on every compact smooth manifold with boundary $(X, \rho)$.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Collar-Product Riemannian Metrics and Volume Decomposition

`PaperLib.Analysis.MicrolocalRadialPropagation.CollarMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CollarMetric.lean) · 16 public theorems · 15 definitions · 996 lines

Constructs (under standard Lean axioms) a smooth Riemannian metric on a compact manifold with boundary $(X, \rho)$ that agrees on an inner collar $\{x \in X \mid \rho(x) < \delta\}$ ($0 < \delta < \varepsilon$) with the pullback of a product metric $g_{\partial X} \oplus dt^2$ along a $\rho$-adapted collar diffeomorphism $c : \{x \mid \rho(x) < \varepsilon\} \simeq_m^\infty \partial X \times [0, \varepsilon)$.

**Main declarations**

- `PaperLib.Analysis.MicrolocalRadialPropagation.NormalHalf`, `PaperLib.Analysis.MicrolocalRadialPropagation.normalIntervalMetric`: half-open normal collar interval `[0, ε)` and its standard Euclidean metric `dt^2`.
- `PaperLib.Analysis.MicrolocalRadialPropagation.IsCollarProductMetric`, `PaperLib.Analysis.MicrolocalRadialPropagation.IsCollarProductMetric.mono`: predicate stating that the metric on `X` is the pullback of the product metric `g_∂ ⊕ dt^2` on `{x | ρ x < δ}`, together with monotonicity in `δ`.
- `PaperLib.Analysis.MicrolocalRadialPropagation.exists_collarProductMetric`: existence of smooth metrics on `∂X` and `X` satisfying `IsCollarProductMetric c δ` for any `0 < δ < c.eps`.
- `PaperLib.Analysis.MicrolocalRadialPropagation.map_normalCoordVal_riemannianVolume`: pushforward of the Riemannian volume on `[0, δ)` to Lebesgue measure restricted to `[0, δ)`.
- `PaperLib.Analysis.MicrolocalRadialPropagation.collarSubOpens`, `PaperLib.Analysis.MicrolocalRadialPropagation.collarParam`, `PaperLib.Analysis.MicrolocalRadialPropagation.collarSubMap`: inner collar open set `{x | ρ x < δ}`, collar parametrization `∂X × [0, c.eps) → X`, and inner collar open isometric embedding `∂X × [0, δ) → X`.
- `PaperLib.Analysis.MicrolocalRadialPropagation.integral_collar_eq`: exact Fubini formula for Bochner-integrable functions supported in `{x | ρ x < δ}` (`0 < δ ≤ c.eps`).

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Coordinate Differential Operators and Smooth Euclidean Cutoffs

`PaperLib.Analysis.MicrolocalRadialPropagation.CoordDiffOp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CoordDiffOp.lean) · 17 public theorems · 9 definitions · 552 lines

This module defines smooth compactly supported Schwartz cutoffs in `TauCeti.CoordinateSpace d`, coordinate differential operators `CoordDiffOp d k`, their left-quantized `TauCeti.Symbol`s, pointwise-conjugate operators `CoordDiffOp.conjOp`, and compact ellipticity/lower-order estimates.

**Main declarations**

- `Microlocal.exists_schwartz_cutoff_between`, `Microlocal.exists_complex_schwartz_cutoff_between`
- `Microlocal.spatialScalarSymbol`
- `Microlocal.CoordDiffOp`, `Microlocal.CoordDiffOp.toSymbol`, `Microlocal.CoordDiffOp.applySchwartz`
- `Microlocal.CoordDiffOp.principalPoly`, `Microlocal.CoordDiffOp.conjOp`
- `Microlocal.CoordDiffOp.exists_open_elliptic_of_compact`, `Microlocal.CoordDiffOp.exists_elliptic_bound_on_compact`

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Agmon 1962](https://doi.org/10.1002/cpa.3160150203), *On the eigenfunctions and on the eigenvalues of general elliptic boundary value problems*


### Algebraic Operations, Boundary Slicing, and Uniform Agmon Ellipticity on `CoordDiffOp`

`PaperLib.Analysis.MicrolocalRadialPropagation.CoordOpAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CoordOpAlgebra.lean) · 36 public theorems · 12 definitions · 1,493 lines

This module equips coordinate differential operators `CoordDiffOp d k` with algebraic constructors (`zero`, `add`, `sub`, `smul`, `succLift`, `mulOp`, `mulLeft`, `vfComp`), defines the boundary slice operator `CoordDiffOp.sliceOp` for $x_0$-independent operators on $\mathbb{R}^{n+1}$, and proves the uniform-in-$\zeta$ Agmon local elliptic estimate `agmon_local_elliptic_estimate`.

**Main declarations**

- `Microlocal.CoordDiffOp.zero`, `Microlocal.CoordDiffOp.add`, `Microlocal.CoordDiffOp.smul`, `Microlocal.CoordDiffOp.succLift`, `Microlocal.CoordDiffOp.mulOp`, `Microlocal.CoordDiffOp.mulLeft`, `Microlocal.CoordDiffOp.vfComp`
- `Microlocal.CoordDiffOp.sliceOp`, `Microlocal.CoordDiffOp.sliceOp_principalPoly`, `Microlocal.CoordDiffOp.sliceOp_applySchwartz_partialFourierX`
- `Microlocal.agmon_local_elliptic_estimate`

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Agmon 1962](https://doi.org/10.1002/cpa.3160150203), *On the eigenfunctions and on the eigenvalues of general elliptic boundary value problems*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*


### Smooth Unit Tangent Sphere Bundle on a Manifold with Boundary

`PaperLib.Analysis.MicrolocalRadialPropagation.CosphereBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CosphereBundle.lean) · 33 public theorems · 11 definitions · 1,349 lines

Flags: 1 formalization caveat

Constructs the compact smooth $(2n + 1)$-dimensional manifold with boundary `Microlocal.UnitTangentBundle n X` (the unit sphere bundle of $TX$ with respect to a smooth Riemannian metric on a compact smooth $(n + 1)$-dimensional manifold with boundary $X$), together with:

1. **Half-space product coordinates**: `halfSpaceProdLinearEquiv` and `halfSpaceProdHomeomorph`, identifying $\mathbb{R}_+^{n+1} \times \mathbb{R}^n \simeq \mathbb{R}_+^{2n+1}$ while preserving the boundary-defining zeroth coordinate.
2. **Smooth manifold with boundary structure**: `UnitTangentBundle n X` equipped with Hausdorff, second-countable, compact, and $C^\infty$ $(2n + 1)$-manifold-with-boundary instances via orthonormal local frames and stereographic charts.
3. **Bundle projection and boundary correspondence**: the smooth surjective projection `baseProj`, the boundary identification $\partial(S(TX)) = \pi^{-1}(\partial X)$, and density of the interior preimage $\pi^{-1}(\mathrm{int}\,X)$.
4. **Smooth normalization and homogeneous extensions**: smooth inclusion `toTangent`, smooth radial normalization `normalizeTangent` on $TX \setminus 0$, and smooth homogeneous degree-$m$ extensions `homogExt` of cosphere symbols to $TX \setminus 0$.

**Main declarations**

- `Microlocal.halfSpaceProdLinearEquiv`, `Microlocal.halfSpaceProdHomeomorph`: zeroth-coordinate preserving identifications $\mathbb{R}^{n+1} \times \mathbb{R}^n \simeq \mathbb{R}^{2n+1}$ and $\mathbb{R}_+^{n+1} \times \mathbb{R}^n \simeq \mathbb{R}_+^{2n+1}$.
- `Microlocal.UnitTangentBundle`: unit tangent sphere bundle of a Riemannian manifold with boundary.
- `Microlocal.UnitTangentBundle.baseProj`, `Microlocal.UnitTangentBundle.baseProj_surjective`, `Microlocal.UnitTangentBundle.isBoundaryPoint_baseProj_iff`, `Microlocal.UnitTangentBundle.dense_baseProj_preimage_interior`: smooth projection and boundary correspondence.
- `Microlocal.UnitTangentBundle.contMDiff_toTangent`, `Microlocal.UnitTangentBundle.normalizeTangent`, `Microlocal.UnitTangentBundle.contMDiffOn_normalizeTangent`, `Microlocal.UnitTangentBundle.homogExt`, `Microlocal.UnitTangentBundle.contMDiffOn_homogExt`: radial normalization and homogeneous extensions on $TX \setminus 0$.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Universe-Lifted Hilbert Spaces, Weighted $\mathrm{b}$-Rellich Cutoffs, and Cylindrical Pullbacks

`PaperLib.Analysis.MicrolocalRadialPropagation.CylDiffeo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/CylDiffeo.lean) · 27 public theorems · 14 definitions · 1,374 lines

Three reusable analytic building blocks for Melrose's weighted $\mathrm{b}$-Sobolev spaces on the log-collar $(-\infty, \log \varepsilon) \times \partial X$:

1. **Universe-lifted complex Hilbert spaces (`ULiftHilbert`)**: lifts any `Type`-level Hilbert space $H$ to `Type u` with exact `NormedAddCommGroup`, `InnerProductSpace ℂ`, `CompleteSpace`, and canonical linear isometry equivalence `uliftHilbertEquiv : ULiftHilbert.{u} H ≃ₗᵢ[ℂ] H`.
2. **Radial/tail smooth bounded multipliers and weighted $\mathrm{b}$-Rellich compactness**: exponentially decaying radial cutoffs `expCutoff` on $(-\infty, b]$, translation-invariant tail bounds via `norm_smulBoundedCLM_translate`, and norm-limit compactness `isCompactOperator_inclusion_comp_expRadial_tail` for $H^{r_2}(\mathbb{R}^{n+1}) \to H^{r_1}(\mathbb{R}^{n+1})$ ($r_1 < r_2$, $\delta > 0$).
3. **Cylindrical diffeomorphism pullbacks (`compCylDiffeoCLM`)**: boundedness of $u \mapsto \eta(y) u(x, \Phi(y))$ on $H^r(\mathbb{R}^{n+1}, \mathbb{C})$ for all $r \in \mathbb{R}$ via partial Fourier disintegration (`partialFourierX`), `DiffeoSobolev.exists_norm_pullback_le`, duality, and complex interpolation.

**Public declarations** (extracted from source; the module docstring lists none)

`ULiftHilbert`, `uliftHilbertEquiv`, `headCLM`, `tailCLM`, `expCutoff`, `isCompactOperator_inclusion_comp_expRadial_tail`, `cylPullbackFun`, `cylPullbackSchwartz`, `cylPullbackSchwartzLM`, `compCylDiffeoCLM`

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Smooth Bounded Multipliers and Local Diffeomorphisms on $H^s(\mathbb{R}^d)$

`PaperLib.Analysis.MicrolocalRadialPropagation.DiffeoSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/DiffeoSobolev.lean) · 10 public theorems · 4 definitions · 1,066 lines

Uses complex interpolation, duality, and the order-shift identity from `BesselInterp` to prove:

1. **Smooth bounded multipliers (`smulBoundedCLM`)**: boundedness of $u \mapsto g \cdot u$ on $H^s(\mathbb{R}^d, \mathbb{C})$ for every $s \in \mathbb{R}$ when all derivatives of $g$ are bounded, with translation-invariant operator norm (`norm_smulBoundedCLM_translate`) and agreement with `BesselPotentialSpace.smulLeftCLM` for Schwartz functions.
2. **Local diffeomorphism pullback (`compLocalDiffeoCLM`)**: boundedness of $u \mapsto \chi \cdot (u \circ \Phi)$ on $H^s(\mathbb{R}^d, \mathbb{C})$ for every $s \in \mathbb{R}$ and every local smooth diffeomorphism $\Phi : U \to V$ with $\mathrm{tsupport}\,\chi \subseteq U$.

**Public declarations** (extracted from source; the module docstring lists none)

`smulBoundedCLM`, `pullbackSchwartz`, `pullbackSchwartzLM`, `compLocalDiffeoCLM`

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*


### Mellin Strips, Coercive Fredholm Duality, and Meromorphic Resolvent Synthesis

`PaperLib.Analysis.MicrolocalRadialPropagation.FredholmResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/FredholmResolvent.lean) · 14 public theorems · 4 definitions · 601 lines

Functional-analytic and spectral-strip infrastructure for microlocal radial propagation under standard Lean axioms:

1. **Mellin radial thresholds, horizontal strips, and partition gluing (`PaperLib.Microlocal`)**: radial threshold $\tfrac{1}{2} + \mathrm{Im}\,\sigma$ (`radialThreshold`), open connected horizontal strip $\mathbb{C}_{s_+, s_-}$ (`mellinHorizontalStrip`), and finite operator partition-of-unity coercive gluing (`coercive_estimate_of_partition`).
2. **Peetre semi-Fredholm and coercive Fredholm duality (`PaperLib.ContinuousLinearMap`)**: Peetre's compact-error semi-Fredholm theorem (`finiteDimensional_ker_and_isClosed_range_of_compact_estimate`), and unconditional Hilbert adjoint and Banach transpose coercive Fredholm and opposite-index duality theorems (`isFredholm_and_index_adjoint_of_compact_estimates`, `isFredholm_and_index_precomp_of_compact_estimates`).
3. **Meromorphic Fredholm resolvents and unconditional high-energy synthesis (`PaperLib.Microlocal`)**: bundled meromorphic Fredholm resolvents (`MeromorphicFredholmResolvent`), construction from a single bijective point via `PaperLib.ContinuousLinearMap.analytic_fredholm_dichotomy` (`MeromorphicFredholmResolvent.ofBijective`, `exists_meromorphicFredholmResolvent_of_bijective`), and unconditional high-energy $O((1 + |\mathrm{Re}\,\sigma|)^{-1})$ resolvent synthesis and sub-strip pole finiteness (`high_energy_resolvent`, `finite_poles_in_strip`).

**Main definitions**

- `PaperLib.Microlocal.radialThreshold`, `PaperLib.Microlocal.mellinHorizontalStrip`: radial regularity threshold and horizontal Mellin strip $\mathbb{C}_{s_+, s_-}$.
- `PaperLib.Microlocal.MeromorphicFredholmResolvent`, `PaperLib.Microlocal.MeromorphicFredholmResolvent.ofBijective`: genuine meromorphic Fredholm resolvent bundle and its construction from holomorphic Fredholm families with one bijective fiber.

**Main results**

- `PaperLib.Microlocal.isOpen_mellinHorizontalStrip`, `PaperLib.Microlocal.convex_mellinHorizontalStrip`, `PaperLib.Microlocal.isConnected_mellinHorizontalStrip`: topological and geometric properties of $\mathbb{C}_{s_+, s_-}$.
- `PaperLib.Microlocal.coercive_estimate_of_partition`: coercive estimate glued from a finite linear partition of unity.
- `PaperLib.ContinuousLinearMap.finiteDimensional_ker_and_isClosed_range_of_compact_estimate`, `PaperLib.ContinuousLinearMap.isFredholm_and_index_adjoint_of_compact_estimates`, `PaperLib.ContinuousLinearMap.isFredholm_and_index_precomp_of_compact_estimates`: Peetre semi-Fredholm bound and Hilbert-adjoint / Banach-transpose Fredholm duality.
- `PaperLib.Microlocal.exists_meromorphicFredholmResolvent_of_bijective`, `PaperLib.Microlocal.high_energy_resolvent`, `PaperLib.Microlocal.finite_poles_in_strip`: unconditional meromorphic Fredholm resolvent synthesis, high-energy resolvent bounds, and sub-strip pole finiteness.

**Sources**: [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Dyatlov & Zworski 2019](https://doi.org/10.1090/gsm/200), *Mathematical Theory of Scattering Resonances*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Half-Space Smooth Calculus and Derivations on Manifolds with Boundary

`PaperLib.Analysis.MicrolocalRadialPropagation.HalfSpaceCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/HalfSpaceCalculus.lean) · 12 public theorems · 3 definitions · 878 lines

Smooth calculus tools on closed half-spaces $\mathbb{R}_+ \times E$ and their application to derivations on manifolds with boundary:

1. **Half-space $C^\infty$ calculus**: Hestenes finite-order reflection across the boundary of $\mathbb{R}_+ \times E$ yields a $C^\infty$ inverse function theorem on half-spaces, a $C^\infty$ Hadamard factorization at any point of $\mathbb{R}_+^{n+1}$, and a $C^\infty$ boundary-ideal factorization $f(0, y) = 0 \implies f(t, y) = t \cdot g(t, y)$.
2. **Derivations on manifolds with boundary**: half-space Hadamard factorization extends the identification of point derivations with tangent vectors to boundary points, giving every real derivation of $C^\infty(X; \mathbb{R})$ a unique smooth tangent vector field.

**Main declarations**

- `Microlocal.halfSpaceLinearEquiv`: canonical linear equivalence splitting $\mathbb{R}^{n+1} \simeq \mathbb{R} \times \mathbb{R}^n$.
- `Microlocal.exists_halfSpace_localInverse_contDiffOn`: half-space $C^\infty$ inverse function theorem.
- `Microlocal.exists_hadamard_halfSpace`: half-space $C^\infty$ Hadamard factorization at any point of $\mathbb{R}_+^{n+1}$.
- `Microlocal.exists_contDiffOn_smul_fst_of_zero_on_boundary`: half-space $C^\infty$ division by the boundary coordinate.
- `Microlocal.tangentToPointDerivation_surjective_halfSpace`, `Microlocal.boundaryPointDerivationEquivTangentSpace`, `Microlocal.realDerivationVectorField`, `Microlocal.contMDiff_realDerivationVectorField`: identification of smooth real derivations on manifolds with boundary with smooth vector fields.

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*; [Mazzeo 1991](https://doi.org/10.1080/03605309108820815), *Elliptic theory of differential edge operators I*


### Local Euclidean Elliptic Parametrices, Estimates, and Regularity

`PaperLib.Analysis.MicrolocalRadialPropagation.LocalElliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/LocalElliptic.lean) · 5 public theorems · 0 definitions · 1,232 lines

This module constructs sign-free 1-step elliptic parametrices for `CoordDiffOp d k` via `TauCeti.Symbol.cutoffInverse` and `TauCeti.Symbol.sharp_eq_comp_add_sharpRemainder_one`, proving quantitative $N$-step Sobolev elliptic estimates (`local_elliptic_estimate`) and distributional $C^\infty$ elliptic regularity (`local_elliptic_regularity_schwartz`).

**Main declarations**

- `Microlocal.inclusion_comp_quantizeSobolev`
- `Microlocal.local_elliptic_parametrix`
- `Microlocal.local_elliptic_estimate_one_step`
- `Microlocal.local_elliptic_estimate`
- `Microlocal.local_elliptic_regularity_schwartz`

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Shubin 2001](https://doi.org/10.1007/978-3-642-56579-3), *Pseudodifferential Operators and Spectral Theory*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Agmon 1962](https://doi.org/10.1002/cpa.3160150203), *On the eigenfunctions and on the eigenvalues of general elliptic boundary value problems*


### Friedlander Forward Radiation Fields and Unitary Energy Conservation

`PaperLib.Analysis.MicrolocalRadialPropagation.RadiationField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/RadiationField.lean) · 39 public theorems · 6 definitions · 440 lines

This module formalizes Friedlander forward radiation operators on complex seminormed initial-data spaces together with their automatic isometric energy-conservation laws, continuous linear evolution equivalences, concrete oscillatory circle-harmonic realizations, and contraction sharpness theorems:

- `Microlocal.FriedlanderRadiationOperator`: bundled one-parameter continuous $\mathbb{C}$-linear evolution group $U(t)$ on `InitSpace`, $\mathbb{C}$-linear forward radiation map $\mathcal{R}_+ : \mathrm{InitSpace} \to (\mathbb{R} \to \mathrm{Sphere} \to \mathbb{C})$, and cylindrical radiation $\mathbb{C}$-seminorm `radSeminorm` satisfying identity and additive group laws, forward translation intertwining $\mathcal{R}_+(U(T) \psi_0)(s, \theta) = \mathcal{R}_+(\psi_0)(s + T, \theta)$, spatial energy contraction $\|U(T) \psi_0\| \le \|\psi_0\|$, and radiation contraction $\|\mathcal{R}_+(\psi_0)\|_{\mathrm{rad}} \le \|\psi_0\|$.
- Group inversion (`Microlocal.FriedlanderRadiationOperator.evolGroup_neg_comp`, `Microlocal.FriedlanderRadiationOperator.comp_evolGroup_neg`), continuous $\mathbb{C}$-linear equivalences (`Microlocal.FriedlanderRadiationOperator.evolGroupEquiv`), automatic isometric energy conservation (`Microlocal.FriedlanderRadiationOperator.norm_evolGroup_eq`), operator-norm bounds (`Microlocal.FriedlanderRadiationOperator.opNorm_evolGroup_le_one`, `Microlocal.FriedlanderRadiationOperator.opNorm_evolGroup_eq_one`), and evolved radiation shift and seminorm bounds (`Microlocal.FriedlanderRadiationOperator.radMap_evol_sub`, `Microlocal.FriedlanderRadiationOperator.radSeminorm_evol_le`, `Microlocal.FriedlanderRadiationOperator.radSeminorm_shift_radMap_le`).
- Concrete oscillatory realization `Microlocal.phaseRotationRadiationOp` on `ℂ` and `Circle` ($U(T) z = e^{i T} z$, $\mathcal{R}_+(z)(s, \theta) = e^{i s} \theta z$, `Microlocal.evalOriginCircleSeminorm`), half-period negation identity and non-identity evolution witness (`Microlocal.phaseRotationRadiationOp_evolGroup_pi`, `Microlocal.evolGroup_pi_ne_id_phaseRotationRadiationOp`), nontrivial existence witness `Microlocal.exists_nontrivial_friedlanderRadiationOperator`, and contraction sharpness theorems `Microlocal.not_exists_friedlanderRadiationOperator_amplifying` and `Microlocal.not_exists_friedlanderRadiationOperator_expEvol`.

**Main declarations**

- `Microlocal.FriedlanderRadiationOperator`: bundled Friedlander forward radiation operator on a complex seminormed initial-data space `InitSpace` and angular profile carrier `Sphere`.
- `Microlocal.FriedlanderRadiationOperator.evolGroupEquiv`: continuous $\mathbb{C}$-linear equivalence $U(T) : \mathrm{InitSpace} \simeq_L[\mathbb{C}] \mathrm{InitSpace}$ with inverse $U(-T)$.
- `Microlocal.FriedlanderRadiationOperator.norm_evolGroup_eq`: automatic isometric spatial energy conservation $\|U(T) \psi_0\| = \|\psi_0\|$ deduced from group invertibility and contraction.
- `Microlocal.evalOriginCircleSeminorm`, `Microlocal.phaseRotationRadiationMap`, `Microlocal.phaseRotationRadiationOp`, `Microlocal.phaseRotationRadiationOp_evolGroup_pi`: oscillatory phase-rotation realization over `Circle` and half-period negation identity.
- `Microlocal.amplifyingRadiationMap`, `Microlocal.not_exists_friedlanderRadiationOperator_amplifying`, `Microlocal.not_exists_friedlanderRadiationOperator_expEvol`: sharpness witnesses refuting non-contractive radiation maps and exponentially growing evolution families.

**Sources**: [Dyatlov & Zworski 2019](https://doi.org/10.1090/gsm/200), *Mathematical Theory of Scattering Resonances*; [Taylor 1996](https://doi.org/10.1007/978-1-4419-7052-7), *Partial Differential Equations II*; [Friedlander 1980](https://doi.org/10.1017/s0305004100057819), *Radiation fields and hyperbolic scattering theory*; [Melrose 2020](https://doi.org/10.1201/9781003072096-5), *Spectral and Scattering Theory for the Laplacian on Asymptotically Euclidian Spaces*


### Adapted Box Atlases and Half-Cube Smooth Division

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalAtlas.lean) · 63 public theorems · 14 definitions · 1,464 lines

Geometric atlas infrastructure on a compact smooth $(n + 1)$-dimensional manifold with boundary $(X, \rho)$ supporting Vasy's semiclassical boundary $\mathrm{b}$-calculus:

1. **Half-cube smooth division (`divCoordZero`)**: smooth factoring $f(x_0, y) = x_0 g(x_0, y)$ on convex half-cubes via `Convex.contDiffOn_integral_smul_of_contDiffOn`, giving $\rho = b_i x_0$ with $b_i > 0$ on every boundary chart.
2. **Adapted finite box atlas (`AdaptedAtlas`)**: finite cover of compact $X$ by boundary half-cube and interior open-cube charts, square-sum partition of unity $\sum_i \chi_i^2 = 1$, nested smooth cutoffs $\chi_i \prec \chi^{(1)}_i \prec \chi^{(2)}_i \prec \chi^{(3)}_i$ and outer cutoff $\chi^{(4)}_i$, boundary defining factors $b_i > 0$, global smooth coordinate functions `coordFun`, global positive factors `bGlobal`, and boundary coordinate ratios `bRatio`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.halfCube`, `Microlocal.SemiclassicalAnalysis.openCube`, `Microlocal.SemiclassicalAnalysis.divCoordZero`, `Microlocal.SemiclassicalAnalysis.contDiffOn_divCoordZero_halfCube`, `Microlocal.SemiclassicalAnalysis.coordZero_smul_divCoordZero_eq`.
- `Microlocal.SemiclassicalAnalysis.exists_smooth_cutoff_tsupport`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.coordFun`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bGlobal`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bRatio`, `Microlocal.SemiclassicalAnalysis.exists_adaptedAtlas`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Global Semiclassical Boundary $\mathrm{b}$-Poisson Bracket

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalBracket.lean) · 11 public theorems · 10 definitions · 1,229 lines

This module constructs the global smooth order-indexed semiclassical $\mathrm{b}$-Poisson bracket `AdaptedAtlas.bPoissonBracket` on the compactified $\mathrm{b}$-cotangent bundle `AdaptedAtlas.Phase` via the Sherman--Morrison desingularization of the radial compactification map $\xi \mapsto \exp((1 - \|\xi\|^2)^{-1}) M_i(z)^{-1} \xi$, and proves the global commutator Poisson-bracket identity `AdaptedAtlas.principalSymbol_comm`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.shermanD`: smooth Sherman--Morrison vector transform on $\mathbb{R}^{n+1}$ desingularizing the radial compactification derivative.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bPoissonBracket`: smooth order-indexed semiclassical $\mathrm{b}$-Poisson bracket on `A.Phase`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.principalSymbol_comm`: global commutator Poisson-bracket identity $i \, \sigma_{\mathrm{b}, h, m_1 + m_2 - 1}(h^{-1}[F_h, G_h]) = \{\sigma_{\mathrm{b}, h, m_1}(F), \sigma_{\mathrm{b}, h, m_2}(G)\}_{\mathrm{b}, h}$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dyatlov & Zworski 2019](https://doi.org/10.1090/gsm/200), *Mathematical Theory of Scattering Resonances*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Smooth Orthonormal $\mathrm{b}$-Cotangent Fiber Frames

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalBundle.lean) · 41 public theorems · 11 definitions · 789 lines

Constructs the smooth embedding of the local $\mathrm{b}$-cotangent fibers into `AdaptedAtlas.FiberAmbient`, smooth well-founded Gram–Schmidt orthonormalization `gsVec`, smooth orthonormal fiber frames `orthoFrame`/`orthoFrameAdj`, the chart-independent fiber projection `fiberProj`, smooth orthogonal frame transitions `orthoRot`, and the smooth invertible frame matrix `cotFrameMat` relating $\mathrm{b}$-cotangent coordinates to orthonormal fiber coordinates.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.gsVec`, `Microlocal.SemiclassicalAnalysis.gsVec_orthonormal`, `Microlocal.SemiclassicalAnalysis.span_range_gsVec_eq`, `Microlocal.SemiclassicalAnalysis.gsVec_contMDiffOn`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.FiberAmbient`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotEmbed`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotEmbed_bCotrans`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotEmbed_injective`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.orthoVec`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.orthoFrame`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.orthoFrameAdj`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.fiberProj`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.orthoRot`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotFrameMat`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotFrameMat_inv_contMDiffOn`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.cotFrameMat_trans`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Quantitative Scalar $S^0_{0,0}$ Calderón–Vaillancourt Theorem

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalCalderon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalCalderon.lean) · 5 public theorems · 9 definitions · 751 lines

Quantitative $L^2(\mathbb{R}^d; \mathbb{C})$ boundedness `‖Op_L(a)‖ ≤ cvConst d * M` for scalar $S^0_{0,0}$ symbols whose spatial and frequency derivatives of order $\le 4d$ are uniformly bounded by $M$, proved directly via lattice partition of unity, Schur's test, and Cotlar–Stein.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.opLValue`: scalar left (Kohn–Nirenberg) quantization on Schwartz functions, with unfolding identity `opLValue_def` and zero-evaluation lemmas `opLValue_zero_symbol`, `opLValue_zero`.
- `Microlocal.SemiclassicalAnalysis.cvConst`, `Microlocal.SemiclassicalAnalysis.cvConst_nonneg`: explicit nonnegative dimension-only Calderón–Vaillancourt constant.
- `Microlocal.SemiclassicalAnalysis.exists_opL_L2_bound`: quantitative scalar $S^0_{0,0}$ Calderón–Vaillancourt $L^2$ operator norm bound.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Logarithmic Chart Pullback and $C_b^\infty$ / Schwartz Transport on Adapted Atlases

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalChart.lean) · 37 public theorems · 11 definitions · 1,168 lines

This module constructs the logarithmic boundary coordinate map `AdaptedAtlas.chartMap` on each chart of an `AdaptedAtlas ρ`, proves that chart extensions of compactly supported smooth functions are $C_b^\infty$ on $\mathbb{R}^{n+1}$ (`AdaptedAtlas.isCbSmooth_chartExt`), lifts elements of $\dot{C}^\infty(X; \mathbb{C})$ into Schwartz space $\mathcal{S}(\mathbb{R}^{n+1}, \mathbb{C})$ (`AdaptedAtlas.chartPullback`), and proves exact pushforward identities for smooth multipliers and smooth $\mathrm{b}$-vector fields under `chartPullback`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartMap`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartMapInv`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartDom`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartPt`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.closedBox`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartExt`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.isCbSmooth_chartExt`: smooth functions supported inside `chartOpen i` extend to $C_b^\infty$ functions on $\mathbb{R}^{n+1}$.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartPullback`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chiPullback`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chi1Pullback`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chi2Pullback`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chi3Pullback`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartPullback_mulOnVanishing`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartPullback_bVectorFieldOnVanishing`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chiPullback_injective`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Lie Brackets of $\mathrm{b}$-Vector Fields and Local Polynomial Poisson Brackets

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalCommutator.lean) · 12 public theorems · 4 definitions · 1,451 lines

This module constructs the Lie bracket `lieBracket` of $\mathrm{b}$-vector fields, computes its local $\mathrm{b}$-frame coefficients `AdaptedAtlas.bCoeff_lieBracket`, defines the chart-local $\mathrm{b}$-Poisson bracket `AdaptedAtlas.localPolyBracket`, and proves the chart-local commutator Poisson-bracket identities `localHomPoly_comm` and `localFullSymbol_comm`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.lieBracket`, `Microlocal.SemiclassicalAnalysis.isBVectorField_lieBracket`, `Microlocal.SemiclassicalAnalysis.bVectorFieldOnVanishing_lieBracket`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff_lieBracket`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.dEta`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bDeriv`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.localPolyBracket`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.localHomPoly_comm`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.localFullSymbol_comm`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*


### Global $C_b^\infty$ Diffeomorphisms and Multiplier Sobolev Bounds

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalDiffeo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalDiffeo.lean) · 23 public theorems · 9 definitions · 1,422 lines

This module develops global $C_b^\infty$-diffeomorphisms on $\mathbb{R}^d$, their construction from small $C_b^\infty$ perturbations of invertible affine maps, Sobolev duality transfer from $H^r$ to $H^{-r}$, and uniform-in-$h \in (0, 1]$ boundedness of smooth multipliers on the semiclassical Sobolev spaces $H_h^s(\mathbb{R}^d)$ for every $s \in \mathbb{R}$.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.IsCbSmooth`, `isCbSmooth_const`, `not_isCbSmooth_coordZero`: smooth functions with uniformly bounded derivatives of every order, together with positive and negative witnesses.
- `Microlocal.SemiclassicalAnalysis.GlobalCbDiff`, `GlobalCbDiff.id`, `nontrivial_globalCbDiff`: global $C_b^\infty$-diffeomorphisms on `TauCeti.CoordinateSpace d` with uniform bounds on all positive-order derivatives of both the map and its inverse.
- `Microlocal.SemiclassicalAnalysis.GlobalCbDiff.ofAffinePerturbation`: constructs a global $C_b^\infty$-diffeomorphism from a small $C_b^\infty$ perturbation of an invertible affine map.
- `Microlocal.SemiclassicalAnalysis.norm_sobolevLp_neg_le_of_adjoint`: Sobolev duality transfer from $H^r$ to $H^{-r}$ ($r \in \mathbb{N}$).
- `Microlocal.SemiclassicalAnalysis.norm_sobolevLp_nat_mul_le`, `Microlocal.SemiclassicalAnalysis.exists_semiclassicalSobolevLp_mul_bound`: quantitative $H^r$ and uniform $H_h^s$ boundedness of smooth bounded multipliers on $(0, 1]$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*


### Smooth $\mathrm{b}$-Frame Transitions and $\mathrm{b}$-Vector Field Coordinates

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalFrame.lean) · 22 public theorems · 5 definitions · 838 lines

Smooth $\mathrm{b}$-frame transition matrices `bTrans`, cotangent cocycle `bCotrans`, and unique smooth local $\mathrm{b}$-frame coefficients `bCoeff` for every $V \in \mathcal{V}_{\mathrm{b}}(X)$ on an `AdaptedAtlas` over a compact smooth manifold with boundary $(X, \rho)$.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.complexDerivation_apply_congr_of_eventuallyEq`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bScale`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartJac`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bTrans`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bTrans_contMDiffOn`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bTrans_self`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bTrans_mul`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bTrans_det_ne_zero`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCotrans`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCotrans_contMDiffOn`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCotrans_self`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCotrans_mul`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff_apply_eq`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff_trans`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff_add`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCoeff_smul`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Homogeneous $\mathrm{b}$-Symbols of Smooth $\mathrm{b}$-Differential Operators

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalHomSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalHomSymbol.lean) · 73 public theorems · 8 definitions · 1,488 lines

This module constructs canonical, representation-independent degree-$d$ homogeneous symbols `AdaptedAtlas.homSymbol` on the radially compactified $\mathrm{b}$-cotangent bundle `A.Phase` for smooth $\mathrm{b}$-differential operators $P \in \mathrm{Diff}_{\mathrm{b}}^d(X)$ acting on $\dot{C}^\infty(X; \mathbb{C})$, together with their polynomial extensions `AdaptedAtlas.localHomPoly` to all covectors $\eta \in \mathbb{R}^{n+1}$ in each adapted box chart.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.adMul`, `Microlocal.SemiclassicalAnalysis.adMulPow`: iterated commutator with smooth multipliers and its Leibniz composition formula.
- `Microlocal.SemiclassicalAnalysis.exists_vanishing_eval_one`: existence of a smooth function in $\dot{C}^\infty(X; \mathbb{C})$ equal to $1$ at any interior point.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bCotCoord`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bVectorFieldSymbol`: chart-invariant local $\mathrm{b}$-cotangent coordinates and degree-$1$ symbol of a $\mathrm{b}$-vector field.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.dense_isInteriorPoint_and_fiberNorm_lt_one`: density of the interior finite-momentum locus in `A.Phase`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.IsHomSymbol`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.homSymbol`: unique smooth degree-$d$ homogeneous symbol on `A.Phase`, with linearity, composition, vanishing on lower orders, and formal-adjoint conjugation laws.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.localHomPoly`: homogeneous degree-$d$ polynomial extension of `homSymbol` to $A.\mathrm{box}\ i \times \mathbb{R}^{n+1}$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*


### Conjugation, $\mathrm{Diff}_{\mathrm{b}}$ Commutators, and Global $\mathrm{b}$-Inner Product

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalInner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalInner.lean) · 48 public theorems · 10 definitions · 1,051 lines

This module develops the algebraic structure of smooth $\mathrm{b}$-differential operators (`conjSmooth`, `conjVanishing`, `conjDeriv`, `lieDeriv`, `bDiffOpSubmodule_rec`, `comm_mem_bDiffOpSubmodule`, `bDiffAlg`) and constructs the global Hermitian $\mathrm{b}$-inner product `AdaptedAtlas.bInner` together with logarithmic chart change-of-variables `AdaptedAtlas.bIntegral_eq_chart_integral_of_vanish` and the positive density weight `AdaptedAtlas.bWeight`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.conjSmooth`, `Microlocal.SemiclassicalAnalysis.conjVanishing`, `Microlocal.SemiclassicalAnalysis.conjDeriv`, `Microlocal.SemiclassicalAnalysis.lieDeriv`, `Microlocal.SemiclassicalAnalysis.bVectorFieldOnVanishing_comm`, `Microlocal.SemiclassicalAnalysis.bDiffOpSubmodule_rec`, `Microlocal.SemiclassicalAnalysis.comm_eq_zero_of_mem_bDiffOpSubmodule_zero`, `Microlocal.SemiclassicalAnalysis.comm_mem_bDiffOpSubmodule`, `Microlocal.SemiclassicalAnalysis.bDiffAlg`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bIntegral`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bInner`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartOverlap`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartTrans`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bWeight`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bIntegral_eq_chart_integral_of_vanish`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*


### Integration by Parts, Formal Adjoints, and the Semiclassical $\mathrm{b}$-Operator Algebra

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalOps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalOps.lean) · 40 public theorems · 9 definitions · 1,384 lines

This module proves integration by parts for smooth $\mathrm{b}$-vector fields relative to `AdaptedAtlas.bInner`, constructs the conjugate-linear formal adjoint `AdaptedAtlas.opFormalAdjoint` and `AdaptedAtlas.formalAdjoint`, and defines the order-filtered semiclassical $\mathrm{b}$-operator algebra `psiBhOp` with canonical coefficient extraction `psiBhCoeff` and all algebraic closure axioms (identity, monotonicity, composition, formal adjoint, multipliers, semiclassical $\mathrm{b}$-vector fields, and $O(h)$ commutator drop).

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bWeightChiSq`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.divTerm`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.divB`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.bInner_bVectorFieldOnVanishing`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.IsFormalAdjoint`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.opFormalAdjoint`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.formalAdjoint`.
- `Microlocal.SemiclassicalAnalysis.psiBhOp`, `Microlocal.SemiclassicalAnalysis.psiBhCoeff`, and all operator algebra closure theorems.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Chart-Overlap Sobolev Comparability and $\Psi_{\mathrm{b}, h}^m$ Mapping Bounds

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalOverlap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalOverlap.lean) · 9 public theorems · 2 definitions · 620 lines

This module defines the ambient chart $L^2$ embedding `chartEmbed` and establishes uniform-in-$h$ Sobolev comparability across chart overlaps and mapping bounds for all operators in $\Psi_{\mathrm{b}, h}^m(X)$.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.ChartLpSpace` and `AdaptedAtlas.chartEmbed`: ambient product $L^2$ space and the injective chart-wise semiclassical Sobolev embedding $u \mapsto (J_h^{s_0} (\chi_i u))_{i}$.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.exists_chartPullback_le_chartEmbed`: uniform-in-$h$ Sobolev control of any smooth chart-localized pullback by `chartEmbed`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.exists_bDiffOp_chartPullback_bound` and `AdaptedAtlas.exists_psiBhOp_chartEmbed_bound`: uniform-in-$h$ Sobolev mapping bounds for all $\mathrm{b}$-differential operators and semiclassical operators in $\Psi_{\mathrm{b}, h}^m(X)$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Exact Finite-Step Left Parametrix and Local Semiclassical Elliptic Estimate

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalParametrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalParametrix.lean) · 10 public theorems · 5 definitions · 1,137 lines

We represent semiclassical differential operators on $\mathbb{R}^d$ with $C_b^\infty$ coefficients via finite lists of `SemiclassicalDiffTerm d`, prove the exact finite integration-by-parts expansion `fourierOpR_scaleX_diffOpApply`, construct the exact $M$-step left parametrix symbols `parametrixSym` (with zero frequency cutoffs and zero asymptotic sums), and deduce the uniform local semiclassical elliptic regularity estimate `local_semiclassical_parametrix_estimate`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.SemiclassicalDiffTerm`: a single semiclassical differential term $h^{\mathrm{hPow}} c(x) \partial^{\mathrm{derivs}}$ with $C_b^\infty$ coefficient and $|\mathrm{derivs}| \le \mathrm{hPow}$.
- `Microlocal.SemiclassicalAnalysis.diffOpApply`, `Microlocal.SemiclassicalAnalysis.diffOpPrincipalSym`, `Microlocal.SemiclassicalAnalysis.diffOpIbpSym`: Schwartz-space action, semiclassical principal symbol, and integration-by-parts expansion symbols of a list of semiclassical differential terms, with order and support properties (`isUnifSymbol_diffOpPrincipalSym`, `isUnifSymbol_diffOpIbpSym`, `diffOpIbpSym_zero`, `diffOpIbpSym_vanish_on_open`).
- `Microlocal.SemiclassicalAnalysis.fourierOpR_scaleX_diffOpApply`: exact finite-order integration-by-parts expansion of `fourierOpR (scaleX h q)` composed with the dilated operator `diffOpApply terms h`.
- `Microlocal.SemiclassicalAnalysis.parametrixSym`: exact recursive $M$-step left parametrix symbols.
- `Microlocal.SemiclassicalAnalysis.local_semiclassical_parametrix_estimate_cutoff`: uniform-in- $h \in (0, 1]$ local semiclassical elliptic regularity estimate with $\hat{\chi}$ cutoff on $P_h u$: $\|\tilde{\chi} u\|_{H_h^s} \le C \|\hat{\chi} P_h u\|_{H_h^{s - k}} + C h^K \|u\|_{H_h^{-N}}$.
- `Microlocal.SemiclassicalAnalysis.local_semiclassical_parametrix_estimate_localized`: full 3-cutoff localized semiclassical elliptic regularity estimate $\|\tilde{\chi} u\|_{H_h^s} \le C \|\hat{\chi} P_h (\chi_{\mathrm{out}} u)\|_{H_h^{s - k}} + C h^K \|\chi_{\mathrm{out}} u\|_{H_h^{-N}}$.
- `Microlocal.SemiclassicalAnalysis.local_semiclassical_parametrix_estimate`: unlocalized corollary $\|\tilde{\chi} u\|_{H_h^s} \le C \|P_h u\|_{H_h^{s - k}} + C h^K \|u\|_{H_h^{-N}}$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*


### Compactified Semiclassical $\mathrm{b}$-Cotangent Bundle ${}^{\mathrm{b}}\overline{T}^* X$

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalPhase.lean) · 58 public theorems · 21 definitions · 1,421 lines

Constructs the compact smooth $(2n + 2)$-dimensional manifold with corners `AdaptedAtlas.Phase` modeling the radial compactification ${}^{\mathrm{b}}\overline{T}^* X$ of the $\mathrm{b}$-cotangent bundle over an `AdaptedAtlas`, together with its smooth bundle projection `baseProj`, smooth radial boundary weights `radialWeight`, and a bidirectional smoothness bridge between `Phase` and local product domains `box i ×ˢ closedBall 0 1`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.splitBase`, `Microlocal.SemiclassicalAnalysis.splitFiber`, `Microlocal.SemiclassicalAnalysis.joinVec`, `Microlocal.SemiclassicalAnalysis.fiberRad`, `Microlocal.SemiclassicalAnalysis.fiberTo`, `Microlocal.SemiclassicalAnalysis.fiberFrom`, `Microlocal.SemiclassicalAnalysis.fiberDom`, `Microlocal.SemiclassicalAnalysis.fiberTarget`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.Phase`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.phaseChart`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.chartedPhase`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.isManifoldPhase`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.baseProj`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.phaseLocalRep`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.contMDiff_phase_of_local`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.phaseLocalRep_contDiffOn`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.dense_fiberNorm_lt_one`, `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.radialWeight`.

**Sources**: [Dyatlov & Zworski 2019](https://doi.org/10.1090/gsm/200), *Mathematical Theory of Scattering Resonances*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Hintz & Vasy 2018](https://doi.org/10.4310/acta.2018.v220.n1.a1), *The global non-linear stability of the Kerr–de Sitter family of black holes*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Pullback of Schwartz Functions and Uniform Semiclassical Sobolev Bounds

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalPullback.lean) · 3 public theorems · 1 definitions · 793 lines

This module defines the pullback operator `schwartzCompDiff` along a global $C_b^\infty$-diffeomorphism `GlobalCbDiff d` on $\mathbb{R}^d$ and proves uniform-in-$h \in (0, 1]$ boundedness on the semiclassical Sobolev spaces $H_h^s(\mathbb{R}^d)$ for every $s \in \mathbb{R}$.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.schwartzCompDiff`: pullback of Schwartz functions along a `GlobalCbDiff`.
- `Microlocal.SemiclassicalAnalysis.norm_sobolevLp_nat_compDiff_le`: quantitative $H^r$ bound for pullback along a `GlobalCbDiff`.
- `Microlocal.SemiclassicalAnalysis.exists_semiclassicalSobolevLp_compDiff_bound`: uniform $H_h^s$ boundedness of pullback along any `GlobalCbDiff` on $(0, 1]$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Uniform Sobolev Boundedness for Right-Quantized Semiclassical Symbols

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalQuantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalQuantization.lean) · 13 public theorems · 2 definitions · 1,293 lines

We define the right-quantized Fourier representation `fourierOpR b v ζ`, prove its exact integration-by-parts identities against `coordDerivOp` and `listCoordDerivOp`, and establish uniform-in-$h \in (0, 1]$ $H^s \to H^{s - m}$ boundedness for `fourierOpR (scaleX h b)` for all real orders $s, m \in \mathbb{R}$ via `exists_opL_L2_bound` and `sobolev_interpolation_of_int`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.fourierOpR`: right-quantized Fourier representation on Schwartz space, with unfolding identity `fourierOpR_def`, bilinearity (`fourierOpR_add_sym`, `fourierOpR_sub_sym`, `fourierOpR_smul_sym`, `fourierOpR_zero_sym`, `fourierOpR_add_fun`, `fourierOpR_smul_fun`), spatial specialization `fourierOpR_ofSpatial`, and frequency continuity `continuous_fourierOpR`.
- `Microlocal.SemiclassicalAnalysis.fourierOpR_coordDerivOp`, `Microlocal.SemiclassicalAnalysis.fourierOpR_scaleX_coordDerivOp`, `Microlocal.SemiclassicalAnalysis.fourierOpR_scaleX_listCoordDerivOp`: exact one-step and multi-index integration-by-parts identities commuting coordinate derivatives through `fourierOpR` and `fourierOpR (scaleX h b)`.
- `Microlocal.SemiclassicalAnalysis.exists_fourierOpR_sobolev_bound`: uniform-in-$h \in (0, 1]$ $H^s \to H^{s - m}$ boundedness of `fourierOpR (scaleX h b)` for all real orders $s, m$ and every $b \in S^m_{1,0}(\mathbb{R}^d \times \mathbb{R}^d)$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Calderón & Vaillancourt 1972](https://doi.org/10.1073/pnas.69.5.1185), *A Class of Bounded Pseudo-Differential Operators*


### Semiclassical Sobolev Norms and Three-Lines Interpolation on $\mathbb{R}^d$

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalSobolev.lean) · 27 public theorems · 12 definitions · 1,466 lines

Weighted Fourier $L^2$ Sobolev spaces on $\mathcal{S}(\mathbb{R}^d; \mathbb{C})$ and Hadamard three-lines interpolation supporting Vasy's semiclassical boundary $\mathrm{b}$-calculus theorem.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.jWeight`, `semiclassicalSobolevLp`, `sobolevLp`, `dilateSchwartz`, `norm_semiclassicalSobolevLp_eq_dilate`: semiclassical Japanese-bracket Sobolev $L^2$ norms, unitary dilation, and exact isometry.
- `Microlocal.SemiclassicalAnalysis.coordDerivOp`, `listCoordDerivOp`, `norm_sobolevLp_nat_le`: coordinate derivatives on Schwartz space and the integer Sobolev norm bound.
- `Microlocal.SemiclassicalAnalysis.mulBoundedLp`, `sobolev_interpolation_of_int`: bounded $L^2$ multipliers and Hadamard three-lines interpolation on $[k, k + 1]$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*


### Scalar Uniform Semiclassical Symbol Class

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalSymbolClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalSymbolClass.lean) · 32 public theorems · 5 definitions · 658 lines

We define the scalar uniform symbol class `IsUnifSymbol m b` on $\mathbb{R}^d \times \mathbb{R}^d$ directly via `TauCeti.mixedDeriv`, establish closure under algebraic operations, differentiation, spatial rescaling `scaleX`, and inversion of globally elliptic symbols (`inv_of_lower_bound`), and define the recursive integration-by-parts symbol combinator `ibpTerm`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.IsUnifSymbol`: scalar uniform symbol class $S^m_{1,0}(\mathbb{R}^d \times \mathbb{R}^d)$ defined via `TauCeti.mixedDeriv`, with algebraic closure (`isUnifSymbol_zero`, `IsUnifSymbol.add`, `IsUnifSymbol.neg`, `IsUnifSymbol.sub`, `IsUnifSymbol.smul`, `isUnifSymbol_list_sum`, `IsUnifSymbol.mono`, `IsUnifSymbol.mul`, `IsUnifSymbol.conj`), basic examples (`isUnifSymbol_ofSpatial`, `isUnifSymbol_coord`, `isUnifSymbol_bracketPow`), and negative witness `not_isUnifSymbol_spatialCoord`.
- `Microlocal.SemiclassicalAnalysis.scaleX`, `Microlocal.SemiclassicalAnalysis.spatialDeriv`, `Microlocal.SemiclassicalAnalysis.mulIxi`: spatial rescaling, spatial differentiation, and frequency multiplication by $i \xi_j$, with symbol-class closure (`isUnifSymbol_scaleX`, `IsUnifSymbol.spatialDeriv`, `IsUnifSymbol.freqDeriv`, `IsUnifSymbol.mulIxi`).
- `Microlocal.SemiclassicalAnalysis.IsUnifSymbol.inv_of_lower_bound`: closure under pointwise inversion of globally elliptic uniform symbols.
- `Microlocal.SemiclassicalAnalysis.ibpTerm`: recursive integration-by-parts symbol combinator for commuting coordinate derivatives through right-quantized rescaled symbols, with order preservation (`isUnifSymbol_ibpTerm`) and open-set vanishing (`ibpTerm_vanish_on_open`).

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*; [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*


### Semiclassical Principal Symbols and Local Ellipticity Lower Bounds

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalSymbols` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalSymbols.lean) · 16 public theorems · 2 definitions · 808 lines

This module constructs the global smooth semiclassical principal symbol `principalSymbol` on the compactified $\mathrm{b}$-cotangent bundle `AdaptedAtlas.Phase`, proves its six algebraic laws, and establishes the uniform chart-local full-symbol ellipticity lower bound on compact subsets of `AdaptedAtlas.box`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.principalSymbol`: smooth semiclassical principal symbol on `A.Phase`, with algebraic laws `principalSymbol_id`, `principalSymbol_mulOnVanishing`, `principalSymbol_add`, `principalSymbol_smul`, `principalSymbol_comp`, and `principalSymbol_formalAdjoint`.
- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.localFullSymbol`: chart-local full polynomial symbol, order integrality (`elliptic_order_eq_floor_at`, `elliptic_order_eq_floor`), and uniform elliptic lower bounds (`exists_localFullSymbol_elliptic_bound_on`, `exists_localFullSymbol_elliptic_bound`) on compact subsets of `A.box i`.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Dimassi & Sjöstrand 1999](https://doi.org/10.1017/cbo9780511662195), *Spectral Asymptotics in the Semi-Classical Limit*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Martinez 2002](https://doi.org/10.1007/978-1-4757-4495-8), *An Introduction to Semiclassical and Microlocal Analysis*


### Local $C_b^\infty$ Chart-Transition Extensions on Manifolds with Boundary

`PaperLib.Analysis.MicrolocalRadialPropagation.SemiclassicalTransition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SemiclassicalTransition.lean) · 1 public theorems · 5 definitions · 1,473 lines

This module constructs global $C_b^\infty$-diffeomorphisms on $\mathbb{R}^{n+1}$ extending logarithmic chart transitions around every overlap point (interior or boundary) of an `AdaptedAtlas`.

**Main declarations**

- `Microlocal.SemiclassicalAnalysis.AdaptedAtlas.exists_local_transition_globalCbDiff`: around every overlap point $x_0 \in U_i \cap U_j$ (interior or boundary), there is an open neighborhood $U \subseteq U_i \cap U_j$ and a global $C_b^\infty$-diffeomorphism $\Phi : \mathbb{R}^{n+1} \to \mathbb{R}^{n+1}$ agreeing with the logarithmic chart transition on $U$.

**Sources**: [Zworski 2012](https://doi.org/10.1090/gsm/138), *Semiclassical Analysis*; [Melrose 1993](https://doi.org/10.1201/9781439864609), *The Atiyah-Patodi-Singer Index Theorem*; [Vasy 2013](https://doi.org/10.1007/s00222-012-0446-8), *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)*; [Vasy 2017](https://doi.org/10.1017/9781108186612.005), *A Minicourse on Microlocal Analysis for Wave Propagation*


### Euclidean Symplectic and Collar-Scaled Poisson Brackets

`PaperLib.Analysis.MicrolocalRadialPropagation.SymplecticBracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/MicrolocalRadialPropagation/SymplecticBracket.lean) · 18 public theorems · 6 definitions · 740 lines

Constructs the standard Euclidean symplectic Poisson bracket on $\mathbb{R}^{n + 1}_x \times \mathbb{R}^{n + 1}_\xi$, proves invariance under cotangent lifts of local diffeomorphisms, derives the collar frequency-scaling pullback identity, and computes the fundamental generator brackets for base functions and linear fiber symbols.

**Main declarations**

- `Microlocal.eucPoissonBracket`, `Microlocal.eucPoissonBracket_symp_invariant`: Euclidean symplectic Poisson bracket and cotangent-lift invariance.
- `Microlocal.collarFreqScale`, `Microlocal.collarPoissonBracket`, `Microlocal.eucPoissonBracket_comp_collarFreqScale`: collar-scaled half-space Poisson bracket and exact pullback formula.
- `Microlocal.eucPoissonBracket_base_base`, `Microlocal.eucPoissonBracket_linear_base`, `Microlocal.eucPoissonBracket_linear_linear`: generator Poisson brackets for functions and vector field symbols.

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Hörmander 2009](https://doi.org/10.1007/978-3-642-00136-9), *The Analysis of Linear Partial Differential Operators IV*; [Duistermaat & Hörmander 1972](https://doi.org/10.1007/bf02392165), *Fourier integral operators. II*; [Melrose 1981](https://doi.org/10.1007/bf02392873), *Transformation of boundary problems*


