# Hyperelliptic Period

Area `PaperLib.Analysis.HyperellipticPeriod` of DeepMind's PaperLib: 11 modules, 232 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianPrimitive` | 13 | Global Holomorphic Abelian Primitives on the Spiral-Slit Hyperelliptic Plane |
| `Basic` | 68 | Hyperelliptic Curves, Canonical $L^2$ Gram Matrices, and Bergman Kernels |
| `BergmanSubharmonic` | 4 | Griffiths–Berndtsson Subharmonicity of Hyperelliptic Bergman Kernels |
| `BranchComparison` | 11 | Local Holomorphic Branch Comparison Along Hyperelliptic Moduli Families |
| `ContourDeformation` | 7 | Slit-Plane Contour Deformation for Hyperelliptic $A$-Periods |
| `FamilyVariation` | 6 | Holomorphic Variation of Hyperelliptic $A$-Periods and Contour Desingularization |
| `PeriodBVariation` | 3 | Holomorphic Variation of Hyperelliptic $B$-Periods and the Normalized Period Map |
| `PeriodMatrix` | 22 | Branch-Cut Jump Formulas and Canonical Hyperelliptic Period Matrices |
| `RiemannBilinear` | 12 | Riemann Bilinear Relations, Siegel Period Map, and Bergman–Siegel Identities |
| `SpiralCalculus` | 27 | Spiral-Polar Differential Calculus and Rectangle Cauchy–Green Identities |
| `SpiralSlit` | 59 | Spiral Slit Geometry and Explicit Cut-Plane Holomorphic Square Roots |

### Global Holomorphic Abelian Primitives on the Spiral-Slit Hyperelliptic Plane

`PaperLib.Analysis.HyperellipticPeriod.AbelianPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/AbelianPrimitive.lean) · 13 public theorems · 3 definitions · 1,103 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.ContourDeformation`, this module constructs the global holomorphic Abelian primitives `abelPrimitive c r i` of $x^i / \sqrt{f}_{c,r}(x)$ on $\mathbb{C} \setminus S_r$ normalized to vanish at $\infty$, proves their complex differentiability on $\mathbb{C} \setminus S_r$, establishes global $L^1$ domination and $O(\|x\|^{-1/2})$ decay at $\infty$, proves existence of upper- and lower-edge slit boundary limits `abelPrimitivePlus` and `abelPrimitiveMinus`, and derives their exact jump relations across the outer ray and every even and odd branch cut.

**Main declarations**

- `Hyperelliptic.abelPrimitive`, `Hyperelliptic.abelPrimitive_def`, `Hyperelliptic.abelPrimitivePlus`, `Hyperelliptic.abelPrimitivePlus_def`, `Hyperelliptic.abelPrimitiveMinus`, `Hyperelliptic.abelPrimitiveMinus_def`, `Hyperelliptic.abelPrimitive_spiralPolar`: normalized Abelian primitives and boundary limits.
- `Hyperelliptic.hasDerivAt_abelPrimitive`, `Hyperelliptic.differentiableOn_abelPrimitive`: complex differentiability on `Set.univ \ spiralSlit r`.
- `Hyperelliptic.abelPrimitive_norm_le`, `Hyperelliptic.abelPrimitive_norm_le_atInfinity`: global radial domination and $O(\|x\|^{-1/2})$ decay at $\infty$.
- `Hyperelliptic.tendsto_abelPrimitive_abelPrimitivePlus`, `Hyperelliptic.tendsto_abelPrimitive_abelPrimitiveMinus`: boundary limits along the slit.
- `Hyperelliptic.abelPrimitivePlus_add_abelPrimitiveMinus_ray`, `Hyperelliptic.abelPrimitiveMinus_sub_abelPrimitivePlus_odd`, `Hyperelliptic.abelPrimitivePlus_add_abelPrimitiveMinus_even`: exact slit-jump identities.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global holomorphic Abelian primitives of canonical differentials on the spiral-slit hyperelliptic plane. (13 declarations; Miranda 1995; Förster 1981)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*


### Hyperelliptic Curves, Canonical $L^2$ Gram Matrices, and Bergman Kernels

`PaperLib.Analysis.HyperellipticPeriod.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/Basic.lean) · 68 public theorems · 12 definitions · 1,359 lines

This module establishes the foundational analytic and algebraic infrastructure for hyperelliptic Riemann surfaces $X_f : y^2 = f(x)$ with odd-degree defining polynomial $f(x) = c \prod_{k=0}^{2g} (x - r_k)$ over $\mathbb{C}$:

1. **Hyperelliptic polynomial and affine curve carriers**: defines `Hyperelliptic.polyOfRoots`, `Hyperelliptic.evalPoly`, `Hyperelliptic.AffineCurve`, and the hyperelliptic involution `Hyperelliptic.involution` (with bundled equivalences `Hyperelliptic.involutionEquiv` and `Hyperelliptic.affineCurveInvolutionEquiv`), proving degree, vanishing, scaling, shift, and branch-point fixed-locus characterizations.
2. **Canonical $L^2$ Gram matrix on $H^0(X_f, K_{X_f})$**: for the basis of holomorphic Abelian differentials $\omega_i = x^i \, dx / y$ ($i \in \mathrm{Fin}\, g$), defines `Hyperelliptic.gramIntegrand` and `Hyperelliptic.gramMatrix`, proves global planar Lebesgue integrability (`Hyperelliptic.integrable_gramIntegrand`) via polar-coordinate decomposition around each branch point and at infinity, establishes Hermitian symmetry, evaluates the Hermitian quadratic form (`Hyperelliptic.dotProduct_star_gramMatrix_mulVec`), proves strict positive definiteness (`Hyperelliptic.posDef_gramMatrix`), invertibility, positive definiteness of the inverse, scaling equivariance, and exact congruence under branch-point translation via the binomial shift matrix `Hyperelliptic.shiftMatrix` (`Hyperelliptic.gramMatrix_shift`).
3. **Bergman kernels in global $x$ and local $z = \sqrt{x}$ coordinates**: defines `Hyperelliptic.monomialVec`, `Hyperelliptic.bergmanKernelX`, and `Hyperelliptic.bergmanKernelZ`, proves the orthonormal-basis sum-of-squares representation (`Hyperelliptic.bergmanKernelX_eq_sum_orthonormalBasis`), strict positivity off the branch locus, scaling invariance, and translation invariance.
4. **$L^2$ removable singularity on a punctured disk**: proves `Hyperelliptic.exists_analyticOnNhd_of_memLp_puncturedBall`, extending any holomorphic $L^2$ function on a punctured disk to an analytic function on the full disk via disk mean-value estimates and Riemann's removable singularity criterion.
5. **Nontrivial genus-$1$ witnesses**: verifies positive definiteness of the Gram matrix, strict positivity of both Bergman kernels, and affine curve points on the concrete curve $y^2 = x(x - 1)(x - 2)$.

**Main declarations**

- `Hyperelliptic.polyOfRoots`, `Hyperelliptic.evalPoly`, `Hyperelliptic.eval_polyOfRoots`, `Hyperelliptic.evalPoly_eq_zero_iff`, `Hyperelliptic.natDegree_polyOfRoots`, `Hyperelliptic.evalPoly_smul`, `Hyperelliptic.evalPoly_shift`.
- `Hyperelliptic.AffineCurve`, `Hyperelliptic.involution`, `Hyperelliptic.involutionEquiv`, `Hyperelliptic.affineCurveInvolutionEquiv`, `Hyperelliptic.mem_affineCurve_iff`, `Hyperelliptic.involution_mem_affineCurve_iff`.
- `Hyperelliptic.gramIntegrand`, `Hyperelliptic.integrable_gramIntegrand`, `Hyperelliptic.gramMatrix`, `Hyperelliptic.isHermitian_gramMatrix`, `Hyperelliptic.dotProduct_star_gramMatrix_mulVec`, `Hyperelliptic.posDef_gramMatrix`, `Hyperelliptic.isUnit_det_gramMatrix`, `Hyperelliptic.posDef_inv_gramMatrix`, `Hyperelliptic.gramMatrix_smul`, `Hyperelliptic.shiftMatrix`, `Hyperelliptic.gramMatrix_shift`.
- `Hyperelliptic.monomialVec`, `Hyperelliptic.bergmanKernelX`, `Hyperelliptic.bergmanKernelZ`, `Hyperelliptic.bergmanKernelX_eq_sum_orthonormalBasis`, `Hyperelliptic.bergmanKernelX_pos`, `Hyperelliptic.bergmanKernelZ_pos`, `Hyperelliptic.bergmanKernelX_smul`, `Hyperelliptic.bergmanKernelZ_smul`, `Hyperelliptic.bergmanKernelX_shift`.
- `Hyperelliptic.exists_analyticOnNhd_of_memLp_puncturedBall`.
- `Hyperelliptic.posDef_gramMatrix_genusOne_witness`, `Hyperelliptic.bergmanKernelX_pos_genusOne_witness`, `Hyperelliptic.bergmanKernelX_pos_genusOne_three`, `Hyperelliptic.bergmanKernelZ_pos_genusOne_two`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for odd-degree hyperelliptic Riemann surfaces, canonical L^2 Gram matrices, and Bergman kernels. (68 declarations; Miranda 1995; Griffiths & Harris 1994)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Griffiths–Berndtsson Subharmonicity of Hyperelliptic Bergman Kernels

`PaperLib.Analysis.HyperellipticPeriod.BergmanSubharmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/BergmanSubharmonic.lean) · 4 public theorems · 0 definitions · 567 lines

This module proves the unconditional plurisubharmonicity of the logarithms of the canonical hyperelliptic Bergman kernels `bergmanKernelX` and `bergmanKernelZ` along arbitrary holomorphic families of smooth odd-degree hyperelliptic curves `y² = c(w) ∏_k (x - r_k(w))` with pairwise distinct branch points `r_k(w)` (`Function.Injective (r w)`), without requiring any global modulus ordering or slit-plane restriction on `c` or `r`.

**Main declarations**

- `Hyperelliptic.bergmanKernelX_comp_equiv`: invariance of `bergmanKernelX` under branch-point permutations.
- `Hyperelliptic.isPlurisubharmonicOn_log_bergmanKernelX`: unconditional Griffiths–Berndtsson plurisubharmonicity of `w ↦ Real.log (bergmanKernelX (c w) (r w) (x w))`.
- `Hyperelliptic.isPlurisubharmonicOn_log_bergmanKernelZ`: unconditional Griffiths–Berndtsson plurisubharmonicity of `w ↦ Real.log (bergmanKernelZ (c w) (r w) (z w))`.
- `Hyperelliptic.isPlurisubharmonicOn_log_bergmanKernelZ_family_witness`: concrete genus-1 family witness on `ball (0 : ℂ) (1 / 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Griffiths–Berndtsson plurisubharmonicity of logarithmic hyperelliptic Bergman kernels along holomorphic moduli families. (4 declarations; Berndtsson 2006; Berndtsson 2009; Maitani & Yamaguchi 2004; Griffiths 1970)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Berndtsson 2006](https://doi.org/10.5802/aif.2223), *Subharmonicity properties of the Bergman kernel and some other functions associated to pseudoconvex domains*; [Berndtsson 2009](https://doi.org/10.4007/annals.2009.169.531), *Curvature of vector bundles associated to holomorphic fibrations*; [Maitani & Yamaguchi 2004](https://doi.org/10.1007/s00208-004-0556-8), *Variation of Bergman metrics on Riemann surfaces*; [Griffiths 1970](https://doi.org/10.1007/bf02684654), *Periods of integrals on algebraic manifolds, III (Some global differential-geometric properties of the period mapping)*


### Local Holomorphic Branch Comparison Along Hyperelliptic Moduli Families

`PaperLib.Analysis.HyperellipticPeriod.BranchComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/BranchComparison.lean) · 11 public theorems · 3 definitions · 1,287 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.RiemannBilinear`, this module constructs the anchored local holomorphic square root `anchoredSqrt c r w₀ w` of the hyperelliptic defining polynomial `evalPoly (c w) (r w)` in a neighborhood of a base parameter `w₀ ∈ U`, proves its spatial and parametric complex differentiability and joint continuity, and establishes the uniform sign-comparison theorem `exists_anchoredSqrt_collar_and_sign` across all separating annuli when every non-initial branch point avoids the negative real principal-argument slit.

**Main declarations**

- `Hyperelliptic.bridgeCutLog`, `Hyperelliptic.bridgeCutLog_def`, `Hyperelliptic.bridgeCutSqrt`, `Hyperelliptic.bridgeCutSqrt_def`, `Hyperelliptic.anchoredSqrt`, `Hyperelliptic.anchoredSqrt_def`, `Hyperelliptic.anchoredSqrt_self`: anchored local holomorphic square-root branch and agreement with `spiralSqrt` at the base parameter `w₀`.
- `Hyperelliptic.anchoredSqrt_sq`, `Hyperelliptic.anchoredSqrt_ne_zero`: exact squaring identity and nonvanishing off the branch locus.
- `Hyperelliptic.differentiableAt_anchoredSqrt_right`, `Hyperelliptic.differentiableAt_anchoredSqrt_left`, `Hyperelliptic.continuousOn_anchoredSqrt`, `Hyperelliptic.continuousOn_deriv_anchoredSqrt_left`: spatial and parametric complex differentiability and joint continuity of `anchoredSqrt` and its parametric derivative.
- `Hyperelliptic.exists_anchoredSqrt_collar_and_sign`: uniform `±1` branch comparison between `anchoredSqrt c r w₀ w` and `spiralSqrt (c w) (r w)` across all separating collars near `w₀` (with sign `+1` whenever `c w₀ ∈ Complex.slitPlane`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for anchored local holomorphic square-root branch comparison along families of odd-degree hyperelliptic curves. (11 declarations; Mumford 2007; Griffiths 1970)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Griffiths 1970](https://doi.org/10.1007/bf02684654), *Periods of integrals on algebraic manifolds, III (Some global differential-geometric properties of the period mapping)*


### Slit-Plane Contour Deformation for Hyperelliptic $A$-Periods

`PaperLib.Analysis.HyperellipticPeriod.ContourDeformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/ContourDeformation.lean) · 7 public theorems · 0 definitions · 1,114 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.SpiralCalculus`, this module establishes the global Cauchy and Green telescoping identities `slitPlane_cauchy_telescoping` and `slitPlane_green_telescoping` on the spiral-slit hyperelliptic plane `ℂ \ spiralSlit r`, proves radial branch-radii splitting helpers, establishes interval integrability of the even-cut period integrand, and proves the exact contour-deformation identity `periodA c r i m = -∑ j ≤ m, evenCutPeriod c r i j`.

**Main declarations**

- `Hyperelliptic.slitPlane_cauchy_telescoping`, `Hyperelliptic.slitPlane_green_telescoping`: global slit-plane Cauchy and Green telescoping identities for bounded holomorphic functions.
- `Hyperelliptic.integral_Ioi_split_branchRadii`, `Hyperelliptic.sum_fin_two_mul`, `Hyperelliptic.integral_Ioo_branch_eq_unit`: radial branch-radii decomposition helpers.
- `Hyperelliptic.intervalIntegrable_evenCutPeriod`, `Hyperelliptic.periodA_eq_neg_sum_evenCutPeriod`: integrability of even-cut periods and exact contour deformation `periodA c r i m = -∑ j ≤ m, evenCutPeriod c r i j`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global Cauchy and Green telescoping contour-deformation identities for hyperelliptic A-periods on the slit plane. (7 declarations; Miranda 1995; Mumford 2007)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*


### Holomorphic Variation of Hyperelliptic $A$-Periods and Contour Desingularization

`PaperLib.Analysis.HyperellipticPeriod.FamilyVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/FamilyVariation.lean) · 6 public theorems · 0 definitions · 1,285 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.BranchComparison`, this module establishes parametric complex differentiability for anchored contour integrals and quadratic-cap desingularized branch-point integrals, and proves complex differentiability of the canonical hyperelliptic $A$-period matrix `periodA` along complex moduli families.

**Main declarations**

- `Hyperelliptic.differentiableOn_collarCurveIntegral_anchoredSqrt`: parametric complex differentiability of `w ↦ ∫ t in a..b, γ' t * ((γ t)^i / anchoredSqrt c r w₀ w (γ t))` along fixed smooth curves inside a separating collar.
- `Hyperelliptic.exists_ball_periodA_anchored`: local anchored-branch representation `A_loc w = ε(w) • periodA (c w) (r w)` on a ball around `w₀` (with `ε(w) = ±1`, and `ε(w) = 1` whenever `c w₀ ∈ Complex.slitPlane`).
- `Hyperelliptic.differentiableOn_periodA`: complex differentiability of `w ↦ periodA (c w) (r w)` on open sets `U ⊆ ℂ` when `c w ∈ Complex.slitPlane`, `IsOrderedModuli (r w)`, and every non-initial branch point `r w k` (`k ≠ 0`) lies in `Complex.slitPlane`.
- `Hyperelliptic.exists_primitive_on_slitAnnulus`: existence of a holomorphic contour primitive on open slit annuli `{x ∈ Complex.slitPlane | r₁ < ‖x‖ ∧ ‖x‖ < r₂}`.
- `Hyperelliptic.contourIntegral_eq_on_slitAnnulus`: path independence of contour integrals of holomorphic functions on open slit annuli `{x ∈ Complex.slitPlane | r₁ < ‖x‖ ∧ ‖x‖ < r₂}`.
- `Hyperelliptic.exists_quadraticCap_holomorphic`: local holomorphicity and desingularization of quadratic endpoint-cap integrals `q(w, u) = r w k₀ + u^2 * (p - r w k₀)` anchored at a collar point `p`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for holomorphic variation of hyperelliptic A-periods and contour desingularization near branch points. (6 declarations; Griffiths 1970; Mumford 2007)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Griffiths 1970](https://doi.org/10.1007/bf02684654), *Periods of integrals on algebraic manifolds, III (Some global differential-geometric properties of the period mapping)*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*


### Holomorphic Variation of Hyperelliptic $B$-Periods and the Normalized Period Map

`PaperLib.Analysis.HyperellipticPeriod.PeriodBVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/PeriodBVariation.lean) · 3 public theorems · 0 definitions · 1,437 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.FamilyVariation`, this module proves complex differentiability of the canonical hyperelliptic $B$-period matrix `periodB` and the normalized period matrix `normalizedPeriodMatrix = A⁻¹ B` along holomorphic families of odd-degree hyperelliptic curves with ordered branch-point moduli.

**Main declarations**

- `Hyperelliptic.exists_ball_periodB_anchored`: local anchored-branch holomorphicity of the full $B$-period matrix `periodB` near any `w₀ ∈ U`, returning a holomorphic matrix `B_loc` matching `ε(w) • periodB (c w) (r w)` with the uniform separating-collar sign `ε(w) ∈ {1, -1}`.
- `Hyperelliptic.differentiableOn_periodB`: complex differentiability of `w ↦ periodB (c w) (r w)` on open sets `U ⊆ ℂ` when `c w ∈ Complex.slitPlane`, `IsOrderedModuli (r w)`, and every non-initial branch point `r w k` (`k ≠ 0`) lies in `Complex.slitPlane`.
- `Hyperelliptic.differentiableOn_normalizedPeriodMatrix`: complex differentiability of `w ↦ normalizedPeriodMatrix (c w) (r w)` on open sets `U ⊆ ℂ` for arbitrary nowhere-vanishing holomorphic `c` (independent of the principal-branch slit of `c`) and ordered-moduli holomorphic `r` whose non-initial branch points lie in `Complex.slitPlane`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for holomorphic variation of hyperelliptic B-period matrices and the normalized Siegel period map. (3 declarations; Griffiths 1970; Maitani & Yamaguchi 2004)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Griffiths 1970](https://doi.org/10.1007/bf02684654), *Periods of integrals on algebraic manifolds, III (Some global differential-geometric properties of the period mapping)*; [Maitani & Yamaguchi 2004](https://doi.org/10.1007/s00208-004-0556-8), *Variation of Bergman metrics on Riemann surfaces*


### Branch-Cut Jump Formulas and Canonical Hyperelliptic Period Matrices

`PaperLib.Analysis.HyperellipticPeriod.PeriodMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/PeriodMatrix.lean) · 22 public theorems · 6 definitions · 832 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.SpiralSlit`, this module establishes the exact sign-change jump formulas across the even spiral branch cuts and outer branch ray, constructs the boundary values `spiralSqrtPlus` and `spiralSqrtMinus`, proves the outer/inner factorization on separating circles, and defines the canonical hyperelliptic period matrices `periodA`, `periodB`, and the even branch-cut period matrix `evenCutPeriod`.

**Main declarations**

- `Hyperelliptic.spiralSqrtPlus`, `Hyperelliptic.spiralSqrtMinus`, `Hyperelliptic.tendsto_spiralSqrt_spiralSqrtPlus`, `Hyperelliptic.tendsto_spiralSqrt_spiralSqrtMinus`, `Hyperelliptic.spiralSqrtPlus_ne_zero`, `Hyperelliptic.spiralSqrtMinus_ne_zero`: finite nonzero boundary limits of `spiralSqrt` approaching `spiralSlit` from `φ → 0⁺` and `φ → 2π⁻`.
- `Hyperelliptic.spiralSqrtMinus_eq_neg_spiralSqrtPlus_even`, `Hyperelliptic.tendsto_spiralSqrt_jump_even`, `Hyperelliptic.spiralSqrtMinus_eq_neg_spiralSqrtPlus_ray`, `Hyperelliptic.tendsto_spiralSqrt_jump_ray`: exact `-1` sign jump across every even spiral branch cut `(‖r (2m)‖, ‖r (2m+1)‖)` and across the outer ray `ρ > ‖r (Fin.last _)‖`.
- `Hyperelliptic.midRadius`, `Hyperelliptic.midRadius_mem_Ioo`, `Hyperelliptic.notMem_spiralBranchCuts_of_norm_mem_Ioo`: separating annulus geometry.
- `Hyperelliptic.periodA`, `Hyperelliptic.periodA_eq_circleIntegral`: canonical $A$-period matrix and annulus contour invariance.
- `Hyperelliptic.periodB`, `Hyperelliptic.intervalIntegrable_periodB`: canonical $B$-period matrix along the odd spiral segments and integrability of its integrand.
- `Hyperelliptic.evenCutPeriod`: period matrix along the even branch cuts using the `+`-side boundary value `spiralSqrtPlus`.
- `Hyperelliptic.spiralSqrt_outer_inner_eq`: explicit outer/inner product factorization on any separating circle `‖x‖ = R` with `‖r (2m+1)‖ < R < ‖r (2m+2)‖`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for branch-cut sign-change jump formulas and canonical A- and B-period matrices on odd-degree hyperelliptic curves. (22 declarations; Mumford 2007; Miranda 1995)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*


### Riemann Bilinear Relations, Siegel Period Map, and Bergman–Siegel Identities

`PaperLib.Analysis.HyperellipticPeriod.RiemannBilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/RiemannBilinear.lean) · 12 public theorems · 2 definitions · 1,034 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.AbelianPrimitive` and `PaperLib.Analysis.Matrix.SiegelSubharmonic`, this module establishes the first and second Riemann bilinear relations for odd-degree hyperelliptic curves $y^2 = c \prod_{k=0}^{2g}(x - r_k)$ with strictly ordered branch-point moduli, proves that the normalized period matrix $\tau = A^{-1} B$ lies in the Siegel upper half-space $\mathfrak{H}_g$, and derives the exact Bergman–Siegel quadratic-form identities expressing the Bergman kernel densities $B_X(x)$ and $B_Z(z)$ in terms of `Matrix.siegelQuadForm`.

**Main declarations**

- `Hyperelliptic.periodA_mul_periodB_transpose`: first Riemann bilinear relation $A B^T = B A^T$.
- `Hyperelliptic.gramMatrix_eq_riemannBilinear`: second Riemann bilinear relation $G = \frac{i}{2}(A B^H - B A^H)$.
- `Hyperelliptic.isUnit_det_periodA`, `Hyperelliptic.normalizedPeriodMatrix`, `Hyperelliptic.normalizedPeriodMatrix_def`, `Hyperelliptic.isSymm_normalizedPeriodMatrix`, `Hyperelliptic.gramMatrix_eq_periodA_mul_im_normalizedPeriodMatrix`, `Hyperelliptic.posDef_im_normalizedPeriodMatrix`, `Hyperelliptic.isSiegelUpperHalf_normalizedPeriodMatrix`, `Hyperelliptic.siegelNormalizedPeriodMatrix`: invertibility of $A$ and Siegel upper half-space membership of $\tau = A^{-1} B$.
- `Hyperelliptic.bergmanKernelX_eq_siegelQuadForm`, `Hyperelliptic.bergmanKernelZ_eq_siegelQuadForm`: exact Bergman–Siegel identities.
- `Hyperelliptic.isSiegelUpperHalf_normalizedPeriodMatrix_genusOne_witness`, `Hyperelliptic.bergmanKernelZ_eq_siegelQuadForm_genusOne_witness`: genus-$1$ witnesses on $y^2 = x(x - 1)(x - 2)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for first and second Riemann bilinear relations, Siegel upper half-space period maps, and Bergman–Siegel identities. (12 declarations; Mumford 2007; Griffiths 1970)

**Sources**: [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Griffiths 1970](https://doi.org/10.1007/bf02684654), *Periods of integrals on algebraic manifolds, III (Some global differential-geometric properties of the period mapping)*


### Spiral-Polar Differential Calculus and Rectangle Cauchy–Green Identities

`PaperLib.Analysis.HyperellipticPeriod.SpiralCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/SpiralCalculus.lean) · 27 public theorems · 3 definitions · 1,402 lines

Building on `PaperLib.Analysis.HyperellipticPeriod.Basic` and `PaperLib.Analysis.HyperellipticPeriod.PeriodMatrix`, this module develops the differential and integral calculus of the spiral-polar chart `spiralPolar r`, proves global Lipschitz and local angular continuity bounds for `spiralAngle` and `spiralPolarAngle`, constructs uniform $L^1(0, \infty)$ radial dominators across all branch-point moduli, establishes the holomorphic Cauchy and anti-holomorphic Green identities on compact spiral-polar rectangles, proves circle integral continuity and vanishing boundary limits at $0$ and $\infty$, and provides the radial telescoping induction across branch-point radii.

**Main declarations**

- `Hyperelliptic.spiralAngleDeriv`, `Hyperelliptic.spiralPolarRadDeriv`, `Hyperelliptic.spiralPolarAngle`: piecewise-constant angular slope, radial velocity, and canonical angular inverse of `spiralPolar`.
- `Hyperelliptic.spiralPolar_norm_spiralPolarAngle`, `Hyperelliptic.spiralPolarAngle_mem_Ioo`, `Hyperelliptic.spiralPolarAngle_spiralPolar`, `Hyperelliptic.isClosed_spiralSlit`, `Hyperelliptic.isOpen_compl_spiralSlit`, `Hyperelliptic.spiralAngle_eq_affine_on_Ioo`, `Hyperelliptic.hasDerivAt_spiralPolar_angle`, `Hyperelliptic.hasDerivAt_spiralPolar_rad`, `Hyperelliptic.norm_spiralPolarRadDeriv_le`, `Hyperelliptic.spiralPolar_seg_eq`, `Hyperelliptic.spiralPolarRadDeriv_seg_eq`, `Hyperelliptic.spiralPolar_two_pi`, `Hyperelliptic.spiralPolarRadDeriv_two_pi`, `Hyperelliptic.spiralSqrt_bd_eq_of_notMem`, `Hyperelliptic.notMem_spiralBranchCuts_of_lt_first`, `Hyperelliptic.sqrt_evalPoly_ge_of_large`: spiral-polar geometry, derivatives, periodicity, and asymptotic branch-cut estimates.
- `Hyperelliptic.exists_radial_dominator`: uniform $L^1(0, \infty)$ radial dominator.
- `Hyperelliptic.rect_cauchy_green`: rectangle Cauchy and Green identities.
- `Hyperelliptic.circleIntegral_eq_spiralPolar_integral`, `Hyperelliptic.circleIntegral_continuous_and_limits`, `Hyperelliptic.telescoping_strip_integral`: circle-integral representation, continuity, limits at $0$ and $\infty$, and radial telescoping across branch radii.
- `Hyperelliptic.abs_spiralAngle_sub_le`, `Hyperelliptic.continuousAt_spiralPolarAngle`, `Hyperelliptic.isBigO_spiralPolarAngle_sub`: Lipschitz continuity of `spiralAngle` and local regularity of `spiralPolarAngle` off `spiralSlit r`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spiral-polar chart differential calculus and rectangle Cauchy–Green identities for hyperelliptic branch cuts. (27 declarations; Farkas & Kra 1992; Mumford 2007)

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*


### Spiral Slit Geometry and Explicit Cut-Plane Holomorphic Square Roots

`PaperLib.Analysis.HyperellipticPeriod.SpiralSlit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HyperellipticPeriod/SpiralSlit.lean) · 59 public theorems · 13 definitions · 1,135 lines

This module constructs the spiral branch-cut geometry and explicit holomorphic square root $\sqrt{c \prod_{k=0}^{2g} (x - r_k)}$ on the cut complex plane for an ordered-modulus tuple of branch points $r_0, \dots, r_{2g} \in \mathbb{C}$ with $|r_0| < |r_1| < \cdots < |r_{2g}|$.

**Main declarations**

- `Hyperelliptic.IsOrderedModuli`: strict modulus ordering `StrictMono (fun k ↦ ‖r k‖)` on `Fin (2 * g + 1) → ℂ`, with `_def`, `_iff`, `injective`, `norm_pos_of_ne_zero`, `norm_lt_norm_of_lt`, and `ne_zero_of_ne_zero`.
- `Hyperelliptic.spiralArg`, `Hyperelliptic.spiralSeg`, `Hyperelliptic.spiralSegDeriv`, `Hyperelliptic.spiralRay`, `Hyperelliptic.spiralAngle`, `Hyperelliptic.spiralPolar`, `Hyperelliptic.spiralSlit`, `Hyperelliptic.bijOn_spiralPolar`: polar-linear spiral arcs, outer branch ray, continuous piecewise-linear spiral angle function, and bijective spiral-polar parametrization of `ℂ \ spiralSlit r`.
- `Hyperelliptic.cutLog`, `Hyperelliptic.cutSqrt`, `Hyperelliptic.hasDerivAt_cutLog`, `Hyperelliptic.differentiableAt_cutSqrt`, `Hyperelliptic.hasDerivAt_cutSqrt`, `Hyperelliptic.cutSqrt_eq_outer`, `Hyperelliptic.cutSqrt_eq_inner`, `Hyperelliptic.cutSqrt_sq_of_notMem_spiralSeg`: explicit cut-plane square root along a spiral segment, outer/inner expansions, and exact squaring identity.
- `Hyperelliptic.raySqrt`, `Hyperelliptic.differentiableAt_raySqrt`, `Hyperelliptic.raySqrt_sq`, `Hyperelliptic.hasDerivAt_raySqrt`, `Hyperelliptic.raySqrt_eq_inner`: explicit branch of `√(x - rLast)` with branch cut along the outer ray.
- `Hyperelliptic.spiralBranchCuts`, `Hyperelliptic.spiralSqrt`, `Hyperelliptic.differentiableAt_spiralSqrt`, `Hyperelliptic.spiralSqrt_sq`, `Hyperelliptic.spiralSqrt_ne_zero`, `Hyperelliptic.hasDerivAt_spiralSqrt`: full cut-plane holomorphic square root with `(spiralSqrt c r x) ^ 2 = c * ∏ k, (x - r k)` and logarithmic derivative formula.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spiral branch-cut geometry and explicit holomorphic square roots on the cut plane for ordered-modulus branch points. (59 declarations; Mumford 2007; Miranda 1995)

**Sources**: [Förster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Farkas & Kra 1992](https://doi.org/10.1007/978-1-4612-2034-3), *Riemann Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*


