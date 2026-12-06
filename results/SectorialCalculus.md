# Sectorial Calculus

Area `PaperLib.Analysis.SectorialCalculus` of DeepMind's PaperLib: 30 modules, 871 public theorems, 152 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticSemigroup` | 29 | Analytic Semigroups and Sectorial Generators |
| `AnalyticSemigroupEquiv` | 18 | Equivalence of Analytic $C_0$-Semigroups and Heat-Monomial Dunford Calculus |
| `Basic` | 56 | Sectorial Operators, Ergodic Splitting, Hilbert-Space Adjoints, and Iterated Powers |
| `BoundedCalculus` | 27 | Bounded $H^\infty$-Functional Calculus, Regularizer Evaluation, and Hilbert Duality |
| `DunfordCalculus` | 24 | Dunford–Riesz $H^\infty$-Functional Calculus for Sectorial Operators |
| `DunfordSemigroup` | 13 | Dunford–Hankel Semigroups of Sectorial Operators |
| `ExtendedCalculus` | 23 | Extended $H^\infty$-Functional Calculus and Reflexive Antidual Duality |
| `FractionalPowerSmoothing` | 8 | Parabolic Smoothing and Time-Increment Bounds on Fractional Power Spaces |
| `FractionalPowerSpace` | 58 | Real Negative Fractional Powers and Fractional Power Spaces |
| `Generation` | 26 | Generation of Analytic Semigroups from Sectorial and Half-Plane Resolvent Bounds |
| `HilbertCalculus` | 19 | McIntosh's Hilbert-Space $H^\infty$-Functional Calculus Characterization |
| `HyperbolicDichotomy` | 27 | Exponential Dichotomy and Hyperbolic Semigroup Splitting for Real Sectorial Operators |
| `HyperbolicSplitting` | 13 | Hyperbolic Spectral Splitting for Real Sectorial Operators |
| `ImaginaryResolvent` | 32 | Complex Dissipative Generation and Imaginary-Axis Resolvent Analyticity |
| `IteratedOrbit` | 27 | Iterated Domain Spaces and Higher-Order Semigroup Orbit Regularity |
| `McIntoshYagi` | 18 | Calderón Reproducing Formula and McIntosh–Yagi Quadratic Estimates |
| `ParabolicSmoothing` | 17 | Parabolic Smoothing of Bounded Analytic Semigroups |
| `PhillipsBase` | 26 | Complex-Measure Phillips Calculus and Shift-Reflection Spectral Laws |
| `PhillipsCalculus` | 3 | Haase–Phillips Compatibility and Spectral Mapping for Complex-Measure Operators |
| `PosMulHaar` | 19 | Multiplicative Haar Measure on $(0, \infty)$, Schur's Test, and Holomorphic Disc Mean Values |
| `RealAnalyticSemigroup` | 39 | Real Analytic Semigroups, Compact Resolvent, and Perturbation Stability |
| `RealSectorial` | 22 | Real Sectorial Unbounded Operators and Spectral Shift Stability |
| `ReflexiveReduction` | 45 | Reflexive Reductions and Antidual Adjoints for Sectorial Operators |
| `Sector` | 71 | Complex Sectors, Rays, $H^\infty(\Sigma_\theta)$, and $H^\infty_0(\Sigma_\theta)$ |
| `SectorMeanValue` | 18 | Polar Disintegration and Sectorial Holomorphic Mean-Value Inequalities |
| `SemigroupLaplace` | 20 | Sectoriality of $C_0$-Semigroup Generators, Extended Dunford–Riesz Class, and Laplace Averages |
| `SpectralMapping` | 13 | Spectral Mapping, Fredholm Index Factorization, and Point Spectra for Sectorial Operators |
| `SquareFunction` | 33 | Sectorial Square Functions, Calderón Partners, and Resolvent-Difference Calculus |
| `UnboundedCalculus` | 46 | Unbounded $H^\infty$-Functional Calculus, McIntosh–CDMY Equivalence, and Imaginary Powers |
| `UnboundedFredholm` | 81 | Extended Sectorial Symbol Evaluation and Unbounded Fredholm Spectra |

### Analytic Semigroups and Sectorial Generators

`PaperLib.Analysis.SectorialCalculus.AnalyticSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/AnalyticSemigroup.lean) · 29 public theorems · 8 definitions · 1,187 lines

This module establishes the theory of bounded analytic extensions of complex-linear $C_0$-semigroups on complex Banach spaces `X` and proves the backward direction of the sectorial characterization: a bounded analytic extension on $\Sigma_\alpha$ ($0 < \alpha < \pi/2$) forces the negative infinitesimal generator $-G$ to be sectorial of angle $\pi/2 - \alpha$.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup`: `resolvent_neg_complexGenerator_apply_eq_neg_integral` and `isSectorialOfAngle_neg_complexGenerator_pi_div_two` (negated Laplace resolvent and sectoriality of angle $\pi/2$ for bounded complex-linear $C_0$-semigroups).
- `IsBoundedAnalyticExtension`, `isBoundedAnalyticExtension_iff`, accessors (`pos`, `differentiableOn`, `eq_complexLinearOperator_of_pos`, `exists_norm_le`, `mono`), `deriv_T_ext_apply_eq`, `eq_of_mem_openSector`, `comp_eq_add`, `iteratedDeriv_T_ext_apply_eq`, `apply_mem_neg_complexGenerator_domainPow`, `neg_complexGenerator_pow_apply_eq_iteratedDeriv`, and `pow_neg_complexGenerator_smul_eq_iteratedDeriv`.
- `isSectorialOfAngle_neg_complexGenerator_of_isBoundedAnalyticExtension` and `isSectorialOfAngle_neg_complexGenerator_of_forall_isBoundedAnalyticExtension` (backward direction of `prop:AnalyticSemigroup` via Cauchy contour rotation of the Laplace integral).
- Positive and negative non-vacuity witnesses: `diagDecayExt`, `diagDecaySemigroup`, `isComplexLinear_diagDecaySemigroup`, `isBoundedAnalyticExtension_diagDecaySemigroup`, `hasGrowthBound_diagDecaySemigroup`, `isSectorialOfAngle_diagDecaySemigroup`, `unitaryPhaseSemigroup`, `isComplexLinear_unitaryPhaseSemigroup`, `hasGrowthBound_unitaryPhaseSemigroup`, `isSectorialOfAngle_unitaryPhaseSemigroup_pi_div_two`, `not_isSectorialOfAngle_unitaryPhaseSemigroup`, and `not_isBoundedAnalyticExtension_unitaryPhaseSemigroup`.

**Sources**: [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Weis 2001](https://doi.org/10.1007/pl00004457), *Operator-valued Fourier multiplier theorems and maximal Lp-regularity*


### Equivalence of Analytic $C_0$-Semigroups and Heat-Monomial Dunford Calculus

`PaperLib.Analysis.SectorialCalculus.AnalyticSemigroupEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/AnalyticSemigroupEquiv.lean) · 18 public theorems · 3 definitions · 728 lines

Combines the backward Cauchy-rotation theory of `AnalyticSemigroup`, the forward Dunford–Hankel semigroup construction of `DunfordSemigroup`, and the primary Dunford–Riesz functional calculus of `DunfordCalculus` to establish two central Layer 3 results:

1. **Goldstein's characterization of bounded analytic $C_0$-semigroups**: a complex-linear $C_0$-semigroup $S$ on a complex Banach space $X$ has negative complex generator $-G$ sectorial of angle $\omega \in [0, \pi/2)$ if and only if $S$ admits a bounded analytic extension to every open sector $\Sigma_\alpha$ with $\alpha \in (0, \pi/2 - \omega)$, and $S$ is a bounded analytic semigroup (`IsBoundedAnalyticSemigroup`) if and only if $-G$ is sectorial of some angle $\omega \in (0, \pi/2)$.
2. **Heat-monomial Dunford calculus equals iterated semigroup derivatives and generator powers**: for every sectorial operator $A$ of angle $\omega \in [0, \pi/2)$, every $k \ge 1$, and $z \in \Sigma_\alpha$ ($\alpha < \theta - \omega$, $\theta < \pi/2$), the primary Dunford functional calculus of the dilated heat monomial $G_k(z \cdot)$ satisfies $G_k(z A) = (-z)^k \frac{\mathrm{d}^k}{\mathrm{d}z^k} e^{-z A}$; for the negative generator $A = -G$ of a complex-linear $C_0$-semigroup with bounded analytic extension $T_{\mathrm{ext}}$, this yields both $G_k(z (-G)) x = (-z)^k \frac{\mathrm{d}^k}{\mathrm{d}z^k}(T_{\mathrm{ext}}(z) x)$ and $G_k(z (-G)) x = z^k (-G)^k (T_{\mathrm{ext}}(z) x)$.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.isBoundedAnalyticExtension_dunfordSemigroupOp`: the Dunford–Hankel family `(-S.complexGenerator hS).dunfordSemigroupOp γ` is a bounded analytic extension of `S` on $\Sigma_\alpha$ for $\omega < \gamma < \pi/2$ and $0 < \alpha < \pi/2 - \gamma$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.isSectorialOfAngle_neg_complexGenerator_iff`: full bidirectional sectoriality–analyticity equivalence for $0 \le \omega < \pi/2$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.IsBoundedAnalyticSemigroup`, `isBoundedAnalyticSemigroup_iff`, `isBoundedAnalyticSemigroup_of_isBoundedAnalyticExtension`, `isBoundedAnalyticSemigroup_iff_exists_isSectorialOfAngle`, `isBoundedAnalyticSemigroup_of_isSectorialOfAngle`, `IsBoundedAnalyticSemigroup.exists_hasGrowthBound_zero`: bounded analytic $C_0$-semigroup predicate and its full equivalence with sectoriality of angle $< \pi/2$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.isBoundedAnalyticSemigroup_diagDecaySemigroup`, `not_isBoundedAnalyticSemigroup_unitaryPhaseSemigroup`: positive and negative non-vacuity witnesses.
- `LinearPMap.iteratedDeriv_dunfordSemigroupOp_eq_rayIntegral`: explicit $k$-th complex derivative formula for `A.dunfordSemigroupOp γ` along the sector rays $\Gamma_\gamma$ ($k \ge 1$).
- `LinearPMap.sectorCalc_hInftyDilate_heatMonomial_eq`, `LinearPMap.sectorCalc_heatMonomial_eq_iteratedDeriv_dunfordSemigroupOp`, `LinearPMap.sectorCalc_heatMonomial_apply_eq_iteratedDeriv_dunfordSemigroupOp`, `LinearPMap.sectorCalc_heatMonomial_eq_iteratedDeriv`, `LinearPMap.sectorCalc_heatMonomial_apply_eq_iteratedDeriv`, `LinearPMap.sectorCalc_heatMonomial_apply_eq_pow_neg_complexGenerator`, `LinearPMap.sectorCalc_heatMonomial_apply_eq_pow_dunfordSemigroupOp`: heat-monomial Dunford calculus identities for general sectorial operators and bounded analytic $C_0$-semigroups.
- `LinearPMap.sectorCalc_heatMonomial_diagDecaySemigroup_apply`: explicit evaluation witness on `diagDecaySemigroup`.

**Sources**: [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Davies 1995](https://doi.org/10.1112/jlms/52.1.166), *The Functional Calculus*; [Weis 2001](https://doi.org/10.1007/pl00004457), *Operator-valued Fourier multiplier theorems and maximal Lp-regularity*


### Sectorial Operators, Ergodic Splitting, Hilbert-Space Adjoints, and Iterated Powers

`PaperLib.Analysis.SectorialCalculus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/Basic.lean) · 56 public theorems · 7 definitions · 994 lines

Foundational operator theory for sectorial operators $A : D(A) \subseteq X \to X$ of angle $\omega \in [0, \pi)$ on complex normed, reflexive Banach, and Hilbert spaces, built directly on `LinearPMap`, `LinearPMap.resolvent`, `LinearPMap.spectrum`, `LinearPMap.domainPow`, and `LinearPMap.adjoint` from `Mathlib` and `TauCeti`.

**Main declarations**

- `LinearPMap.IsSectorialOfAngle`: predicate for closed, densely defined sectorial operators of angle $\omega \in [0, \pi)$, with full accessor and monotonicity API (`LinearPMap.isSectorialOfAngle_iff`, `LinearPMap.IsSectorialOfAngle.mono`, `LinearPMap.isSectorialOfAngle_zero_iff`).
- `LinearPMap.IsSectorialOfAngle.tendsto_resolvent_neg_atTop`, `LinearPMap.IsSectorialOfAngle.tendsto_neg_mul_resolvent_atTop`, `LinearPMap.IsSectorialOfAngle.neg_mul_resolvent_eq_self_of_mem_ker`, `LinearPMap.IsSectorialOfAngle.tendsto_neg_mul_resolvent_nhdsWithin_zero_of_mem_closure_range`, `LinearPMap.IsSectorialOfAngle.disjoint_ker_closure_range`: strong resolvent limits on $(-\infty, 0)$ and disjointness of $\ker A$ and $\overline{\mathrm{ran}\, A}$.
- `LinearPMap.IsSectorialOfAngle.isCompl_ker_topologicalClosure_range`, `LinearPMap.IsSectorialOfAngle.ker_eq_bot_iff_dense_range`, `LinearPMap.IsSectorialOfAngle.kerProj`, `LinearPMap.IsSectorialOfAngle.isCompl_ker_topologicalClosure_range_hilbert`, `LinearPMap.IsSectorialOfAngle.ker_eq_bot_iff_dense_range_hilbert`: ergodic kernel-range splitting $X = \ker A \oplus \overline{\mathrm{ran}\, A}$ and bounded projection onto $\ker A$ on reflexive complex Banach spaces and complex Hilbert spaces.
- `LinearPMap.adjoint_adjoint_eq`, `LinearPMap.isResolventAt_adjoint_iff`, `LinearPMap.conj_mem_resolventSet_adjoint_iff`, `LinearPMap.adjoint_resolvent_eq`, `LinearPMap.ker_adjoint_eq_orthogonal_range`, `LinearPMap.IsSectorialOfAngle.adjoint`, `LinearPMap.IsSectorialOfAngle.ker_adjoint_eq_bot_of_ker_eq_bot`: Hilbert-space adjoint resolvent duality and preservation of sectoriality and injectivity under taking adjoints.
- `LinearPMap.pow`, `LinearPMap.resolvent_mem_domainPow_succ`, `LinearPMap.resolvent_pow_mem_domainPow`, `LinearPMap.resolvent_pow_comm`, `LinearPMap.IsSectorialOfAngle.dense_domainPow`, `LinearPMap.IsSectorialOfAngle.dense_domain_inf_range`: iterated operator powers $A^k$ on `LinearPMap.domainPow`, commutation with resolvents, and density of $D(A^k)$ and $D(A) \cap \mathrm{ran}\, A$.
- `LinearPMap.diagOneTwoPMap`, `LinearPMap.projFirstPMap`, `LinearPMap.negIdPMap`: nontrivial positive (injective and non-injective) and negative witnesses for `IsSectorialOfAngle`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Weis 2001](https://doi.org/10.1007/pl00004457), *Operator-valued Fourier multiplier theorems and maximal Lp-regularity*; [Denk, Hieber & Prüss 2003](https://doi.org/10.1090/memo/0788), *R-boundedness, Fourier multipliers and problems of elliptic and parabolic type*


### Bounded $H^\infty$-Functional Calculus, Regularizer Evaluation, and Hilbert Duality

`PaperLib.Analysis.SectorialCalculus.BoundedCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/BoundedCalculus.lean) · 27 public theorems · 3 definitions · 1,204 lines

Bounded $H^\infty(\Sigma_\theta)$ functional calculus for sectorial operators on complex Banach and Hilbert spaces, built on `PaperLib.Analysis.SectorialCalculus.DunfordCalculus`.

**Main declarations**

- Regularizer & dilations: `sectorCalc_comm_resolvent`, `sectorCalc_sectorRegularizer`, `sectorCalc_sectorRegularizer_apply`, `ker_sectorCalc_sectorRegularizer_eq_bot`, `range_sectorCalc_sectorRegularizer_eq_domain_inf_range`, `dense_range_sectorCalc_sectorRegularizer`, `differentiableOn_sectorCalc_dilate`, `continuousOn_sectorCalc_dilate`, `continuousOn_sectorCalc_realDilate`.
- Bounded $H^\infty$-calculus: `HasBoundedHInftyCalculus`, `hasBoundedHInftyCalculus_iff`, `mono_angle`, `mono_sectorial_angle`, `hasBoundedHInftyCalculus_of_bounded_invertible`.
- Hilbert-space duality: `sectorCalc_adjoint`, `hasBoundedHInftyCalculus_adjoint`, `hasBoundedHInftyCalculus_adjoint_iff`.
- Witnesses: `hasBoundedHInftyCalculus_diagOneTwoPMap`, `not_hasBoundedHInftyCalculus_negIdPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*; [Davies 1995](https://doi.org/10.1112/jlms/52.1.166), *The Functional Calculus*


### Dunford–Riesz $H^\infty$-Functional Calculus for Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.DunfordCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/DunfordCalculus.lean) · 24 public theorems · 5 definitions · 1,385 lines

Flags: 2 formalization caveats

Primary Dunford–Riesz contour-integral functional calculus on $H^\infty_0(\Sigma_\theta)$: resolvent holomorphicity and continuity, absolute Bochner integrability and explicit norm bounds, Cauchy angle-independence, restriction invariance, multiplicativity, and resolvent multiplication.

**Main declarations**

- `LinearPMap.IsSectorialOfAngle.differentiableOn_resolvent`, `LinearPMap.IsSectorialOfAngle.continuousOn_resolvent`
- `LinearPMap.dunfordSectorIntegral`, `LinearPMap.sectorCalc`, `LinearPMap.sectorCalc_zero`, `LinearPMap.sectorCalc_smul`, `LinearPMap.sectorCalc_add`, `LinearPMap.sectorCalc_neg`, `LinearPMap.sectorCalc_sub`, `LinearPMap.sectorCalc_congr`
- `LinearPMap.IsSectorialOfAngle.integrableOn_dunfordRay`, `LinearPMap.IsSectorialOfAngle.norm_dunfordSectorIntegral_le`
- `LinearPMap.IsSectorialOfAngle.dunfordSectorIntegral_eq_of_mem_Ioo`, `LinearPMap.IsSectorialOfAngle.sectorCalc_eq_dunfordSectorIntegral`, `LinearPMap.IsSectorialOfAngle.sectorCalc_eq_of_angle`, `LinearPMap.IsSectorialOfAngle.sectorCalc_hInftyRestrict`, `LinearPMap.IsSectorialOfAngle.sectorCalc_mul`, `LinearPMap.IsSectorialOfAngle.sectorCalc_mul_resolvent`

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Davies 1995](https://doi.org/10.1112/jlms/52.1.166), *The Functional Calculus*; [Lancien, Lancien & Le Merdy 1998](https://doi.org/10.1112/s0024611598000501), *A Joint Functional Calculus for Sectorial Operators with Commuting Resolvents*; [López-Fernández, Palencia & Schädle 2006](https://doi.org/10.1137/050629653), *A Spectral Order Method for Inverting Sectorial Laplace Transforms*


### Dunford–Hankel Semigroups of Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.DunfordSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/DunfordSemigroup.lean) · 13 public theorems · 8 definitions · 1,465 lines

Flags: 2 formalization caveats

Constructs the indented Dunford–Hankel contour integral semigroup $e^{-z A}$ for a sectorial operator $A$ of angle $\omega \in [0, \pi/2)$ on a complex Banach space `X`, establishes its contour-radius and ray-angle independence, holomorphy, uniform sector bounds, strong continuity at $0^+$, and generator differential equation, and identifies it on $(0, \infty)$ with any complex-linear $C_0$-semigroup whose negative generator is $A$.

**Main declarations**

- `LinearPMap.dunfordSemigroupOpAt`, `LinearPMap.dunfordSemigroupOpAt_def`, `LinearPMap.dunfordSemigroupOp`, `LinearPMap.dunfordSemigroupOp_def`: indented Dunford–Hankel contour integral at arc radius $\rho > 0$ and its canonical $\rho = 1$ specialization.
- `LinearPMap.dunfordSemigroupOpAt_eq_of_pos`, `LinearPMap.dunfordSemigroupOp_angle_independent`: independence from the indentation radius $\rho > 0$ and ray angle $\gamma \in (\omega, \pi/2)$.
- `LinearPMap.hasDerivAt_dunfordSemigroupOp`, `LinearPMap.deriv_dunfordSemigroupOp_eq_rayIntegral`, `LinearPMap.differentiableOn_dunfordSemigroupOp`, `LinearPMap.exists_norm_dunfordSemigroupOp_le`: holomorphy on $\Sigma_{\pi/2 - \gamma}$, ray-integral derivative formula, and uniform sector bounds on $\Sigma_\alpha$ ($\alpha < \pi/2 - \gamma$).
- `LinearPMap.dunfordSemigroupOp_apply_mem_domain`, `LinearPMap.apply_dunfordSemigroupOp_eq_neg_deriv`, `LinearPMap.deriv_dunfordSemigroupOp_apply_of_mem_domain`, `LinearPMap.tendsto_dunfordSemigroupOp_apply`: domain smoothing, generator intertwining, and strong continuity at $0^+$.
- `LinearPMap.dunfordSemigroupOp_eq_complexLinearOperator`: identification of `(-S.complexGenerator hS).dunfordSemigroupOp γ (t : ℂ)` with `S.complexLinearOperator hS t` for all $t > 0$.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [López-Fernández, Palencia & Schädle 2006](https://doi.org/10.1137/050629653), *A Spectral Order Method for Inverting Sectorial Laplace Transforms*


### Extended $H^\infty$-Functional Calculus and Reflexive Antidual Duality

`PaperLib.Analysis.SectorialCalculus.ExtendedCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/ExtendedCalculus.lean) · 23 public theorems · 4 definitions · 720 lines

Flags: 1 formalization caveat

Extension of the Dunford–Riesz functional calculus from the decaying ideal $H^\infty_0(\Sigma_\theta)$ to the unital subalgebra $\widetilde{H}^\infty_0(\Sigma_\theta) = H^\infty_0(\Sigma_\theta) \oplus \mathrm{span}_{\mathbb{C}}\{1, R_{-1}\}$, equivalence of a bounded $H^\infty(\Sigma_\theta)$ calculus with continuity of the extended algebra homomorphism $u_A$, and antidual duality of the $H^\infty$-calculus on reflexive complex Banach spaces.

**Main declarations**

- Extended subalgebra: `Complex.neg_one_notMem_closedSector`, `Complex.sectorResolvent_neg_one_sq`, `Complex.sectorResolvent_decomp`, `Complex.extendedHInftySubalg`, `Complex.mem_extendedHInftySubalg_iff`, `Complex.extendedHInftySubalg_def`, `Complex.hInftyZeroIdeal_le_extendedHInftySubalg`, `Complex.sectorResolvent_mem_extendedHInftySubalg`, `Complex.extendedHInftySubalg_decomp_unique`, `Complex.norm_components_le_of_extendedHInftySubalg`.
- Extended calculus: `LinearPMap.extendedSectorCalc`, `LinearPMap.extendedSectorCalc_def`, `LinearPMap.extendedSectorCalc_eq_of_decomp`, `LinearPMap.extendedSectorCalc_one`, `LinearPMap.extendedSectorCalc_of_mem_hInftyZeroIdeal`, `LinearPMap.IsSectorialOfAngle.extendedSectorCalcAlgHom`, `LinearPMap.IsSectorialOfAngle.extendedSectorCalc_sectorResolvent`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_iff_extended`.
- Reflexive antidual duality: `LinearPMap.IsSectorialOfAngle.sectorCalc_antidualAdjoint`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_antidualAdjoint`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_antidualAdjoint_iff`.
- Witnesses: `LinearPMap.one_mem_extendedHInftySubalg_and_notMem_hInftyZeroIdeal`, `LinearPMap.continuous_extendedSectorCalcAlgHom_diagOneTwoPMap`, `LinearPMap.hasBoundedHInftyCalculus_antidualAdjoint_diagOneTwoPMap`, `LinearPMap.not_hasBoundedHInftyCalculus_antidualAdjoint_negIdPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*; [Lancien, Lancien & Le Merdy 1998](https://doi.org/10.1112/s0024611598000501), *A Joint Functional Calculus for Sectorial Operators with Commuting Resolvents*


### Parabolic Smoothing and Time-Increment Bounds on Fractional Power Spaces

`PaperLib.Analysis.SectorialCalculus.FractionalPowerSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/FractionalPowerSmoothing.lean) · 8 public theorems · 1 definitions · 691 lines

This module establishes Henry's parabolic smoothing, compact semigroup lifts into fractional power spaces, and fractional time-increment continuity estimates for zero-shift real sectorial operators $\Lambda$ on real Banach spaces $X$ (Henry [1981, §1.4, Theorem 1.4.3]), together with an explicit two-dimensional non-vacuity witness on `diagOneTwoRealPMap`.

**Main declarations**

- `LinearPMap.IsShiftedRealSectorial.realNegPow_sub_one_apply_domain`: cancellation identity $\Lambda^{-\alpha} \Lambda^{-(1 - \alpha)} \Lambda u = u$ for $u \in D(\Lambda)$ and $0 \le \alpha \le 1$.
- `LinearPMap.FractionalPowerSpace.realOperator_mem_range_realNegPow`, `FractionalPowerSpace.semigroupLiftPow`, `FractionalPowerSpace.val_semigroupLiftPow`: lifting `hΛ.semigroup.realOperator t` ($t > 0$) into `FractionalPowerSpace hΛ α` for $0 \le \alpha \le 1$.
- `LinearPMap.FractionalPowerSpace.exists_parabolicSmoothing_pow`: parabolic smoothing bound $\|S(t) x\|_\alpha \le C t^{-\alpha} e^{-\delta t} \|x\|$ ($t > 0$).
- `LinearPMap.FractionalPowerSpace.isCompactOperator_semigroupLiftPow`: compactness of the lifted semigroup operator when `Λ` has compact resolvent.
- `LinearPMap.FractionalPowerSpace.norm_realOperator_sub_self_le_pow`: fractional time-increment estimate $\|S(t) u - u\| \le C t^\alpha \|u\|_\alpha$ ($t \ge 0$, $0 \le \alpha \le 1$).
- `LinearPMap.realNegPow_half_diagOneTwoRealPMap_e0`, `LinearPMap.diagOneTwoRealPMap_fractionalPowerSpace_witness`: concrete witness on `diagOneTwoRealPMap`.

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Giga 1986](https://doi.org/10.1016/0022-0396(86)90096-3), *Solutions for semilinear parabolic equations in Lp and regularity of weak solutions of the Navier-Stokes system*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Dore & Venni 1990](https://doi.org/10.1016/0022-247x(90)90290-v), *Some results about complex powers of closed operators*


### Real Negative Fractional Powers and Fractional Power Spaces

`PaperLib.Analysis.SectorialCalculus.FractionalPowerSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/FractionalPowerSpace.lean) · 58 public theorems · 8 definitions · 936 lines

This module develops real negative fractional powers $\Lambda^{-r}$ ($r \in \mathbb{R}$) and fractional power Banach spaces $X^\alpha = D(\Lambda^\alpha)$ for zero-shift real sectorial operators $\Lambda$ on real Banach spaces $X$ (Henry [1981, §1.4]).

**Main declarations**

- `LinearPMap.IsShiftedRealSectorial.complexGenerator_complexify_semigroup`, `zero_mem_resolventSet_complexGenerator`, `exists_hasGrowthBound_complexify`: complexified generator, zero-resolvent, and growth-bound properties for zero-shift real sectorial operators.
- `LinearPMap.IsShiftedRealSectorial.realNegPow`, `realNegPow_def`, `realNegPow_apply`, `complexify_realNegPow`, `realNegPow_of_neg`, `realNegPow_zero`, `zero_mem_realResolventSet`, `realNegPow_natCast`, `realNegPow_one`, `realNegPow_one_eq_neg_resolvent`, `realNegPow_add`, `realNegPow_pow`, `realOperator_realNegPow_comm`, `resolvent_realNegPow_comm`, `realNegPow_injective`, `isCompactOperator_realNegPow`: real negative fractional powers $\Lambda^{-r}$.
- `LinearPMap.FractionalPowerSpace`, `FractionalPowerSpace.powApply`, `FractionalPowerSpace.powCLE`, `FractionalPowerSpace.inclCLM`, `FractionalPowerSpace.embedCLM`, `FractionalPowerSpace.isCompactOperator_embedCLM`, `FractionalPowerSpace.semigroupOnPow`, `FractionalPowerSpace.norm_semigroupOnPow_le_exp`: the fractional power Banach spaces $X^\alpha$, embeddings, and restricted semigroup action.

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Kato 1961](https://doi.org/10.2969/jmsj/01330246), *Fractional powers of dissipative operators*; [Dore & Venni 1990](https://doi.org/10.1016/0022-247x(90)90290-v), *Some results about complex powers of closed operators*


### Generation of Analytic Semigroups from Sectorial and Half-Plane Resolvent Bounds

`PaperLib.Analysis.SectorialCalculus.Generation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/Generation.lean) · 26 public theorems · 9 definitions · 1,332 lines

Flags: 1 formalization caveat

Constructs a complex-linear bounded analytic $C_0$-semigroup from any sectorial operator $A$ of angle $\omega < \pi / 2$ via the Dunford–Hankel contour integral `LinearPMap.dunfordSemigroupOp`, introduces general (possibly exponentially shifted) analytic $C_0$-semigroups `TauCeti.Semigroups.StronglyContinuousSemigroup.IsAnalyticSemigroup`, establishes Neumann-series half-plane resolvent covering and half-plane-to-sector widening, and proves the analytic semigroup generation theorem from a right half-plane resolvent bound.

**Main declarations**

- `LinearPMap.dunfordSemigroupOp_comp_dunfordSemigroupOp`: complex semigroup law $e^{-z_1 A} \circ e^{-z_2 A} = e^{-(z_1 + z_2) A}$ on $\Sigma_{\pi/2 - \gamma}$ for a sectorial operator $A$ of angle $\omega < \gamma < \pi / 2$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.ofIsSectorialOfAngle`, `ofIsSectorialOfAngle_apply_of_pos`, `isComplexLinear_ofIsSectorialOfAngle`, `complexLinearOperator_ofIsSectorialOfAngle_of_pos`, `isBoundedAnalyticSemigroup_ofIsSectorialOfAngle`, `complexGenerator_ofIsSectorialOfAngle`: construction of the bounded analytic $C_0$-semigroup generated by $-A$ from any sectorial operator $A$ of angle $\omega < \pi / 2$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.IsComplexLinear.expShift`, `complexGenerator_expShift`, `IsAnalyticSemigroup`, `isAnalyticSemigroup_iff`, `IsBoundedAnalyticSemigroup.isAnalyticSemigroup`, `IsAnalyticSemigroup.expShift`, `isAnalyticSemigroup_iff_exists_isSectorialOfAngle`: general (shifted) analytic $C_0$-semigroups.
- `LinearPMap.subset_resolventSet_of_convex_of_norm_resolvent_le`, `LinearPMap.setOf_lt_re_subset_resolventSet_of_norm_resolvent_le`, `LinearPMap.setOf_lt_re_subset_resolventSet_of_norm_smul_resolvent_le`: Neumann-series resolvent covering lemmas on convex sets and right half-planes.
- `LinearPMap.isSectorialOfAngle_neg_subScalar_of_re_gt`: half-plane-to-sector widening from a bound $\|z R(z, G)\| \le M$ on $\{z \in \mathbb{C} : \mathrm{Re}\, z > r_0\}$ to sectoriality of $-(G - r' I)$ of angle $\pi / 2 - \arctan(1 / (2 M)) < \pi / 2$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup` generation theorems: `exists_stronglyContinuousSemigroup_isAnalyticSemigroup_of_re_gt`, `exists_stronglyContinuousSemigroup_isAnalyticSemigroup_of_mem_resolventSet_re_gt`, `exists_stronglyContinuousSemigroup_isBoundedAnalyticSemigroup_of_re_gt`: generation of analytic and bounded analytic $C_0$-semigroups from half-plane resolvent estimates.
- Non-vacuity and sharpness witnesses: `expGrowthSemigroup`, `isAnalyticSemigroup_expGrowthSemigroup`, `not_isBoundedAnalyticSemigroup_expGrowthSemigroup`, `idPMap`, `isSectorialOfAngle_neg_subScalar_idPMap`, `phaseLadderSemigroup`, `isComplexLinear_phaseLadderSemigroup`, `not_isAnalyticSemigroup_phaseLadderSemigroup`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Denk, Hieber & Prüss 2003](https://doi.org/10.1090/memo/0788), *R-boundedness, Fourier multipliers and problems of elliptic and parabolic type*; [López-Fernández, Palencia & Schädle 2006](https://doi.org/10.1137/050629653), *A Spectral Order Method for Inverting Sectorial Laplace Transforms*; [Prüss 1984](https://doi.org/10.1090/s0002-9947-1984-0743749-9), *On the spectrum of C0-semigroups*


### McIntosh's Hilbert-Space $H^\infty$-Functional Calculus Characterization

`PaperLib.Analysis.SectorialCalculus.HilbertCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/HilbertCalculus.lean) · 19 public theorems · 1 definitions · 1,459 lines

Characterizes sectorial operators on complex Hilbert spaces admitting a bounded $H^\infty(\Sigma_\theta)$ functional calculus via primal and dual sectorial square-function estimates, establishes angle independence of the bounded $H^\infty$-calculus on Hilbert spaces without injectivity assumptions, and develops the unrestricted `SatisfiesSquareFunctionEstimate` characterization via `rangeClosurePart`.

**Main declarations**

- **McIntosh's five-way Hilbert-space TFAE (`LinearPMap.IsSectorialOfAngle`)**: `hasBoundedHInftyCalculus_hilbert_tfae`, `hasBoundedHInftyCalculus_iff_forall_primal_dual`, `hasBoundedHInftyCalculus_iff_exists_primal_dual`, `hasBoundedHInftyCalculus_iff_forall_norm_equiv`, `hasBoundedHInftyCalculus_iff_exists_norm_equiv`.
- **Unrestricted angle independence on Hilbert spaces**: `LinearPMap.HasBoundedHInftyCalculus.of_angle_hilbert`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_iff_allAngles_hilbert`.
- **Square-function estimate predicate and unrestricted characterization**: `LinearPMap.SatisfiesSquareFunctionEstimate`, `LinearPMap.satisfiesSquareFunctionEstimate_iff`, `LinearPMap.SatisfiesSquareFunctionEstimate.isSectorialOfAngle`, `LinearPMap.IsSectorialOfAngle.sectorialSquareFunction_eq_rangeClosurePart`, `LinearPMap.IsSectorialOfAngle.satisfiesSquareFunctionEstimate_iff_rangeClosurePart`, `LinearPMap.IsSectorialOfAngle.satisfiesSquareFunctionEstimate_iff_forall`, `LinearPMap.IsSectorialOfAngle.satisfiesSquareFunctionEstimate_iff_forall_reflexive`, `LinearPMap.IsSectorialOfAngle.satisfiesSquareFunctionEstimate_iff_forall_hilbert`, `LinearPMap.IsSectorialOfAngle.dualSectorialSquareFunction_rangeClosurePart_le`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_iff_satisfiesSquareFunctionEstimate`.
- **Non-vacuity witnesses**: `LinearPMap.satisfiesSquareFunctionEstimate_diagOneTwoPMap`, `LinearPMap.satisfiesSquareFunctionEstimate_projFirstPMap`, `LinearPMap.not_satisfiesSquareFunctionEstimate_negIdPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Exponential Dichotomy and Hyperbolic Semigroup Splitting for Real Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.HyperbolicDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/HyperbolicDichotomy.lean) · 27 public theorems · 3 definitions · 1,458 lines

Develops the semigroup invariance, backward group extension on the left spectral subspace, sectoriality and spectral-gap decay of the complementary operator, and the exponential dichotomy theorem for real sectorial operators (Henry [1981, §1.5]).

**Main declarations**

- `LinearPMap.IsRealSectorial.semigroup_comm_realRieszProjection`, `LinearPMap.IsRealSectorial.semigroup_mapsTo_range_realRieszProjection`, `LinearPMap.IsRealSectorial.semigroup_mapsTo_ker_realRieszProjection`: commutation of the real analytic semigroup with real rectangle Riesz projections and invariance of the spectral range and kernel.
- `LinearPMap.completeSpace_range_realRieszProjection`, `LinearPMap.completeSpace_ker_realRieszProjection`, `LinearPMap.leftGroup`, `LinearPMap.leftGroup_hasDerivAt`, `LinearPMap.IsRealSectorial.coe_exp_neg_smul_realPartOnRange`, `LinearPMap.norm_exp_neg_smul_realPartOnRange_le_of_le_re`, `LinearPMap.norm_exp_neg_smul_realPartOnRange_le_of_lt_re`: completeness of the split subspaces, extension of the restricted semigroup to a strongly continuous group for all real times, and backward exponential bounds for `t ≤ 0`.
- `LinearPMap.isShiftedRealSectorial_partKer`, `LinearPMap.isRealSectorial_partKer`, `LinearPMap.IsRealSectorial.isShiftedRealSectorial_neg_of_le_re`, `LinearPMap.IsRealSectorial.norm_semigroup_realOperator_le_exp_neg_of_le_re`, `LinearPMap.IsRealSectorial.exists_le_re_of_lt_re`, `LinearPMap.IsRealSectorial.norm_semigroup_realOperator_le_exp_neg_of_lt_re`, `LinearPMap.IsRealSectorial.coe_partKer_semigroup_realOperator`: transfer of real sectoriality to the complementary kernel part, spectral-gap shifting, and forward exponential decay for `t ≥ 0`.
- `LinearPMap.IsRealSectorial.exponential_dichotomy_of_le_re`, `LinearPMap.IsRealSectorial.exponential_dichotomy_of_lt_re`: combined exponential dichotomy theorems for non-strict and strict spectral gaps.
- `LinearPMap.diagNegOneOneRealPMap`, `LinearPMap.isShiftedRealSectorial_diagNegOneOneRealPMap`, `LinearPMap.spectrum_complexify_diagNegOneOneRealPMap`, `LinearPMap.diagNegOneOneRealPMap_dichotomy_witness`: explicit two-dimensional hyperbolic witness on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Daleckii & Krein 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Prüss 1984](https://doi.org/10.1090/s0002-9947-1984-0743749-9), *On the spectrum of C0-semigroups*; [Gearhart 1978](https://doi.org/10.1090/s0002-9947-1978-0461206-1), *Spectral theory for contraction semigroups on Hilbert space*


### Hyperbolic Spectral Splitting for Real Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.HyperbolicSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/HyperbolicSplitting.lean) · 13 public theorems · 5 definitions · 992 lines

Develops conjugation symmetry of rectangle Riesz projections, real spectral projections, and automatic exponential dichotomy (hyperbolic spectral splitting) for real sectorial operators (Henry [1981, §1.5]).

**Main declarations**

- `LinearPMap.conj_cycleIntegral_symmRect`, `LinearPMap.rieszProjection_symmRect_comm_conj`: conjugation symmetry of rectangle contour integrals and complexified Riesz projections.
- `LinearPMap.realRieszProjection`, `LinearPMap.complexify_realRieszProjection`, `LinearPMap.isInvariantIdempotent_realRieszProjection`, `LinearPMap.range_realRieszProjection_le_domain`: real Riesz projection on symmetric rectangles and invariant-idempotent reduction.
- `LinearPMap.realPartOnRange`, `LinearPMap.complexify_partKer_spectrum`, `LinearPMap.hasCompactResolvent_partKer`: bounded range restriction, complementary spectrum, and compact-resolvent / finite-dimensionality transfer.

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Daleckii & Krein 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Prüss 1984](https://doi.org/10.1090/s0002-9947-1984-0743749-9), *On the spectrum of C0-semigroups*; [Gearhart 1978](https://doi.org/10.1090/s0002-9947-1978-0461206-1), *Spectral theory for contraction semigroups on Hilbert space*


### Complex Dissipative Generation and Imaginary-Axis Resolvent Analyticity

`PaperLib.Analysis.SectorialCalculus.ImaginaryResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/ImaginaryResolvent.lean) · 32 public theorems · 10 definitions · 1,446 lines

Develops complex Hilbert and Banach semigroup generation and the imaginary-axis resolvent characterization of bounded analytic $C_0$-semigroups (Liu–Zheng, Theorems 1.2.4 and 1.3.3), proved under standard Lean axioms; companion higher-order domain regularity lives in `PaperLib.Analysis.SectorialCalculus.IteratedOrbit`:

1. **Complex inner-product dissipativity, dissipative generation, and complex Hille–Yosida**: characterizes real-restricted dissipativity of $B : H \to_{l.} H$ on a complex inner-product space by $\mathrm{Re}\,\langle B x, x \rangle \le 0$ (`LinearPMap.isDissipative_restrictScalars_iff_re_inner_nonpos`), proves complex dissipative contraction generation when $0 \in \rho(B)$ (`LinearPMap.exists_contractionSemigroup_of_re_inner_nonpos_zero_mem_resolventSet`), and establishes the complex Hille–Yosida theorems for contraction and $(M, \omega)$ semigroups.
2. **Imaginary-axis resolvent characterization of bounded analytic semigroups**: proves that a uniformly bounded complex-linear $C_0$-semigroup (in particular a contraction semigroup) with $i\mathbb{R} \subseteq \rho(G)$ is bounded analytic (equivalently, analytic) if and only if $\limsup_{|\omega| \to \infty} \|\omega R(i\omega, G)\| < \infty$, together with imaginary-axis necessity for general and bounded analytic semigroups.
3. **Non-vacuity and sharpness models**: an end-to-end non-self-adjoint damped diagonal model `LinearPMap.dampedDiagOp` on $\mathbb{C}^2$, non-dissipative `LinearPMap.posIdOp`, undamped `unitaryPhaseSemigroup`, and `TauCeti.Semigroups.StronglyContinuousSemigroup.slowDampingLadderSemigroup` on `TauCeti.Complexification (lp (fun _ : ℕ ↦ ℝ) 1)` showing sharpness of $\limsup < \infty$ and $x \in D(G)$.

**Main declarations**

- `LinearPMap`: `isDissipative_restrictScalars_iff_re_inner_nonpos`, `exists_contractionSemigroup_of_isDissipative_restrictScalars_zero_mem_resolventSet`, `exists_contractionSemigroup_of_re_inner_nonpos_zero_mem_resolventSet`, `exists_contractionSemigroup_complex_hilleYosida`, `exists_contractionSemigroup_complex_hilleYosida_iff`, `exists_stronglyContinuousSemigroup_complex_hilleYosida`, `exists_stronglyContinuousSemigroup_complex_hilleYosida_iff`, `dampedDiagOp`, `dampedDiagContraction_isBoundedAnalytic`, `posIdOp`, `not_exists_contractionSemigroup_posIdOp`.
- `TauCeti.Semigroups.ContractionSemigroup`: `isBoundedAnalyticSemigroup_of_imag_resolvent`, `isBoundedAnalyticSemigroup_of_imag_resolvent_limsup`, `isBoundedAnalyticSemigroup_iff_limsup_imag_resolvent`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup`: `isBoundedAnalyticSemigroup_of_imag_resolvent_bounded`, `isBoundedAnalyticSemigroup_of_imag_resolvent_bddAbove`, `isBoundedAnalyticSemigroup_of_imag_resolvent_limsup`, `isBoundedAnalyticSemigroup_iff_limsup_imag_resolvent`, `isAnalyticSemigroup_iff_limsup_imag_resolvent`, `IsBoundedAnalyticSemigroup.imag_resolvent_bounded_ne_zero`, `IsBoundedAnalyticSemigroup.imag_resolvent_bounded_of_zero_mem`, `IsAnalyticSemigroup.limsup_norm_smul_resolvent_imag_lt_top`, `not_mem_resolventSet_unitaryPhaseSemigroup_I`, `slowDampingLadderSemigroup`, `isComplexLinear_slowDampingLadderSemigroup`, `hasGrowthBound_slowDampingLadderSemigroup`, `mem_resolventSet_slowDampingLadder_imag`, `not_isAnalyticSemigroup_slowDampingLadderSemigroup`, `not_differentiableWithinAt_slowDampingLadder_zero`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [van Neerven 1996](https://doi.org/10.1007/978-3-0348-9206-3), *The Asymptotic Behaviour of Semigroups of Linear Operators*; [Tucsnak & Weiss 2009](https://doi.org/10.1007/978-3-7643-8994-9), *Observation and Control for Operator Semigroups*; [Lumer & Phillips 1961](https://doi.org/10.2140/pjm.1961.11.679), *Dissipative operators in a Banach space*; [Prüss 1984](https://doi.org/10.1090/s0002-9947-1984-0743749-9), *On the spectrum of C0-semigroups*; [Gearhart 1978](https://doi.org/10.1090/s0002-9947-1978-0461206-1), *Spectral theory for contraction semigroups on Hilbert space*


### Iterated Domain Spaces and Higher-Order Semigroup Orbit Regularity

`PaperLib.Analysis.SectorialCalculus.IteratedOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/IteratedOrbit.lean) · 27 public theorems · 5 definitions · 712 lines

Constructs the iterated operator domain spaces $D_k(G)$ (`LinearPMap.IteratedDomainSpace`) endowed with the iterated graph norm $\sum_{j=0}^k \|G^j x\|$, proves completeness when $G$ is closed and $X$ is complete, verifies that scalar restriction preserves $D(G^k)$, and proves that semigroup orbits starting in $D(G^k)$ belong to $C^{k-j}([0, \infty), D_j(G))$ for every $j \le k$ with matching iterated derivatives.

**Main declarations**

- `LinearPMap.pow_mem_domain_and_succ_eq`, `LinearPMap.pow_mem_domainPow`, `LinearPMap.mem_domainPow_restrictScalars_iff`, `LinearPMap.coe_domainPow_restrictScalars`.
- `LinearPMap.IteratedDomainSpace`, `LinearPMap.IteratedDomainSpace.norm_def`, `LinearPMap.IteratedDomainSpace.norm_smul`, `LinearPMap.IteratedDomainSpace.norm_succ`, `LinearPMap.IteratedDomainSpace.valCLM`, `LinearPMap.IteratedDomainSpace.stepCLM`, `LinearPMap.IteratedDomainSpace.inclCLM`, `LinearPMap.IteratedDomainSpace.zeroEquiv`, `LinearPMap.IteratedDomainSpace.completeSpace`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.coe_complexGenerator_domainPow_eq`, `realOperator_mem_complexDomainPow`, `complexGenerator_pow_realOperator`, `realOperator_iteratedDomain_contDiffOn`, `realOperator_iteratedDomain_continuousOn_of_mem`, `realOperator_contDiffOn_of_mem_complexDomainPow`, `realOperator_iteratedDomain_iteratedDerivWithin`, `val_realOperator_iteratedDomain_iteratedDerivWithin`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*


### Calderón Reproducing Formula and McIntosh–Yagi Quadratic Estimates

`PaperLib.Analysis.SectorialCalculus.McIntoshYagi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/McIntoshYagi.lean) · 18 public theorems · 0 definitions · 1,494 lines

Develops the Calderón reproducing formula for dense-range sectorial operators on complex Banach spaces and proves the McIntosh–Yagi quadratic multiplier and square-function equivalence theorems, including the uniform rotated-ray multiplier estimate for area integral functions.

**Main declarations**

- **Calderón reproducing formula**: `tendsto_calderon_integral_apply_smul`, `tendsto_calderon_integral_apply`, `tendsto_calderon_inner_eq`, `norm_inner_le_mul_squareFunction` (in `LinearPMap.IsSectorialOfAngle`).
- **Uniform rotated-ray multiplier estimate**: `sectorCalc_dilate_mem_domain_unboundedSectorCalc`, `unboundedSectorCalc_sectorCalc_dilate_apply`, `exists_lintegral_sectorCalc_mul_rotDilate_le`, `exists_lintegral_unboundedSectorCalc_rotDilate_le`.
- **McIntosh–Yagi theorem and bilinear pairing**: `exists_lintegral_unboundedSectorCalc_realDilate_le` (`_hilbert`), `exists_sectorialSquareFunction_equiv_of_angles` (`exists_sectorialSquareFunction_equiv`, `_hilbert`), `exists_dualSectorialSquareFunction_equiv_of_angles` (`_equiv`), `exists_norm_inner_le_mul_squareFunction`, `exists_norm_inner_sectorCalc_le_mul_squareFunction`, and witness `LinearPMap.diagOneTwoPMap_mcIntoshYagi_witness`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Hofmann, Lu, Mitrea et al. 2011](https://doi.org/10.1090/s0065-9266-2011-00624-6), *Hardy spaces associated to non-negative self-adjoint operators satisfying Davies-Gaffney estimates*


### Parabolic Smoothing of Bounded Analytic Semigroups

`PaperLib.Analysis.SectorialCalculus.ParabolicSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/ParabolicSmoothing.lean) · 17 public theorems · 1 definitions · 491 lines

This module establishes domain smoothing and parabolic smoothing estimates for bounded analytic $C_0$-semigroups $S$ on complex Banach spaces `X`:

1. **Domain smoothing**: for every $t > 0$ and $x \in X$, $S(t) x$ lies in the complex generator domain $D(G)$ (`realOperator_mem_complexDomain`, `complexLinearOperator_mem_complexDomain`).
2. **Canonical bounded operator $G S(t)$**: for every $t > 0$, `generatorCompRealOperator` bundles $x \mapsto G(S(t) x)$ as a bounded $\mathbb{C}$-linear operator `X →L[ℂ] X` via the complex derivative $T_{\mathrm{ext}}'(t)$, proved independent of the chosen bounded analytic extension `T_ext` (`generatorCompRealOperator_eq_deriv`) and satisfying the full semigroup and resolvent identities (`generatorCompRealOperator_apply`, `generatorCompRealOperator_apply_of_mem_domain`, `generatorCompRealOperator_add_left`, `generatorCompRealOperator_add_right`, `generatorCompRealOperator_comp_neg_resolvent_zero`).
3. **Parabolic smoothing** ([Engel–Nagel, Theorem II.4.6(c)]): Cauchy's derivative estimate on inscribed discs gives $\|T_{\mathrm{ext}}'(t)\| \le \frac{2 M_0}{t \sin \alpha}$ (`norm_deriv_le_of_isBoundedAnalyticExtension`), yielding a uniform constant $M > 0$ with $t \|G S(t)\| \le M$ for all $t > 0$ (`exists_parabolicSmoothing`, `exists_uniform_bound_and_parabolicSmoothing`, `norm_complexGenerator_realOperator_le`).
4. **Non-vacuity and sharpness witnesses**: explicit coordinate formula and sharp bound $t \|G S(t)\| \le 1$ for `diagDecaySemigroup`, and failure of global $O(1/t)$ parabolic smoothing for the bounded unitary group `unitaryPhaseSemigroup` (complementing `not_isBoundedAnalyticSemigroup_unitaryPhaseSemigroup`).

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.IsBoundedAnalyticSemigroup`: `realOperator_mem_complexDomain`, `complexLinearOperator_mem_complexDomain`, `generatorCompRealOperator`, `generatorCompRealOperator_def`, `generatorCompRealOperator_apply`, `generatorCompRealOperator_eq_deriv`, `generatorCompRealOperator_apply_of_mem_domain`, `generatorCompRealOperator_add_left`, `generatorCompRealOperator_add_right`, `generatorCompRealOperator_neg_resolvent_zero_apply`, `generatorCompRealOperator_comp_neg_resolvent_zero`, `exists_parabolicSmoothing`, `exists_uniform_bound_and_parabolicSmoothing`, `norm_complexGenerator_realOperator_le`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_deriv_le_of_isBoundedAnalyticExtension`
- Witnesses: `generatorCompRealOperator_diagDecaySemigroup_apply`, `parabolicSmoothing_diagDecaySemigroup`, `unitaryPhaseSemigroup_not_parabolicSmoothing`.

**Sources**: [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Denk, Hieber & Prüss 2003](https://doi.org/10.1090/memo/0788), *R-boundedness, Fourier multipliers and problems of elliptic and parabolic type*; [Giga 1986](https://doi.org/10.1016/0022-0396(86)90096-3), *Solutions for semilinear parabolic equations in Lp and regularity of weak solutions of the Navier-Stokes system*


### Complex-Measure Phillips Calculus and Shift-Reflection Spectral Laws

`PaperLib.Analysis.SectorialCalculus.PhillipsBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/PhillipsBase.lean) · 26 public theorems · 2 definitions · 750 lines

Flags: 1 formalization caveat

Foundational complex-measure Hille–Phillips semigroup operators, complex Laplace–Stieltjes transforms on `[0, ∞)`, and shift-reflection spectral identities for `c I - A`:

1. **Complex Laplace–Stieltjes transforms** (`MeasureTheory.complexLaplaceMeasure`) of complex Borel measures `ν : ComplexMeasure ℝ` on `[0, ∞)`, agreement with `laplaceMeasure` on positive measures, Radon–Nikodym representation against `ν.variation`, half-plane boundedness, and holomorphy on `{z : ℂ | -a < z.re}`.
2. **Shift-reflection spectral laws** for `c I - A = -LinearPMap.subScalar A c` across `spectrum`, `pointSpectrum`, `essentialSpectrum`, `extendedSpectrum`, and `extendedEssentialSpectrum`.
3. **Hille–Phillips complex-measure semigroup operators** (`StronglyContinuousSemigroup.complexMeasureSemigroupOp`) acting by vector-measure orbit integrals `∫_{[0, ∞)} S(t) x dν(t)`, total-variation operator-norm bounds, agreement with `semigroupAverage`, **Banach-transpose spectral invariance**, and **Davies–Phillips reflexive complex dual compatibility** `(∫ S(t) dν(t))* = ∫ S*(t) dν(t)`.
4. **Non-vacuity and hypothesis-sharpness witnesses**: non-positive signed Dirac difference `δ_1 - δ_2` and non-extensibility of `ℒ(δ_1)(z) = e^{-z}` to `E(Σ_θ)` for `θ ∈ (π / 2, π)`.

**Main declarations**

- `MeasureTheory.complexLaplaceMeasure`, `MeasureTheory.norm_complexLaplaceMeasure_le`, `MeasureTheory.differentiableOn_complexLaplaceMeasure_halfPlane`.
- `LinearPMap.spectrum_neg_subScalar`, `LinearPMap.pointSpectrum_neg_subScalar`, `LinearPMap.essentialSpectrum_neg_subScalar`, `LinearPMap.extendedSpectrum_neg_subScalar`, `LinearPMap.extendedEssentialSpectrum_neg_subScalar`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexMeasureSemigroupOp`, `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_complexMeasureSemigroupOp_le`, `TauCeti.Semigroups.StronglyContinuousSemigroup.complexMeasureSemigroupOp_withDensityᵥ_one`, `TauCeti.Semigroups.StronglyContinuousSemigroup.spectrum_precomp_complexMeasureSemigroupOp`, `TauCeti.Semigroups.StronglyContinuousSemigroup.precomp_complexMeasureSemigroupOp_eq`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexMeasureSemigroupOp_sub_dirac_witness`, `MeasureTheory.not_exists_extendedHInftySubalg_eq_complexLaplaceMeasure_dirac_one`.

**Sources**: [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Phillips 1954](https://doi.org/10.2307/1969697), *An Inversion Formula for Laplace Transforms and Semi-Groups of Linear Operators*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*; [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*


### Haase–Phillips Compatibility and Spectral Mapping for Complex-Measure Operators

`PaperLib.Analysis.SectorialCalculus.PhillipsCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/PhillipsCalculus.lean) · 3 public theorems · 2 definitions · 1,181 lines

Establishes Haase's functional-calculus compatibility theorem `complexMeasureSemigroupOp_eq_extendedSectorCalc` identifying the Hille–Phillips complex-measure semigroup operator `∫_{[0, ∞)} S(t) dν(t)` (`ν : ComplexMeasure ℝ`) with the extended Dunford–Riesz sectorial functional calculus `g(a I - A)` whenever `z ↦ (ℒν)(z - a)` extends from `Σ_θ ∩ {Re z > 0}` to a symbol `g ∈ E(Σ_θ)` (`π / 2 < θ < π`), together with the resulting unconditional spectral and essential-spectral mapping theorems `spectrum_complexMeasureSemigroupOp` and `essentialSpectrum_complexMeasureSemigroupOp`.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.complexMeasureSemigroupOp_eq_extendedSectorCalc`: Haase–Phillips compatibility `∫_{[0, ∞)} S(t) dν(t) = g(a I - A)`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.spectrum_complexMeasureSemigroupOp`: spectral mapping `σ(∫_{[0, ∞)} S(t) dν(t)) = (g̃ ∘ OnePoint.map (a - ·)) '' σ̃(A)`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.essentialSpectrum_complexMeasureSemigroupOp`: essential-spectral mapping `σ_ess(∫_{[0, ∞)} S(t) dν(t)) = (g̃ ∘ OnePoint.map (a - ·)) '' σ̃_ess(A)`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Phillips 1954](https://doi.org/10.2307/1969697), *An Inversion Formula for Laplace Transforms and Semi-Groups of Linear Operators*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*; [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*


### Multiplicative Haar Measure on $(0, \infty)$, Schur's Test, and Holomorphic Disc Mean Values

`PaperLib.Analysis.SectorialCalculus.PosMulHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/PosMulHaar.lean) · 19 public theorems · 1 definitions · 651 lines

This module develops three reusable analytic tools for sectorial functional calculus and quadratic-estimate arguments on $(0, \infty)$ and in the complex plane:

1. **Multiplicative Haar measure `posMulHaar` on $(0, \infty)$**: defined as the density measure `(volume.restrict (Set.Ioi 0)).withDensity (fun t ↦ ENNReal.ofReal t⁻¹)`, with $\sigma$-finite structure, scale and inversion invariance, dyadic block decomposition, and exact evaluation of the two-sided power kernel $\min(u^\delta, u^{-\delta})$.
2. **Schur's test for multiplicative convolution kernels**: an $L^2(\mathrm{d}t/t)$ bound for integral operators with multiplicative kernel $k(t / s)$, specialized to the two-sided power kernel $\min((t / s)^\delta, (s / t)^\delta)$.
3. **Banach-space holomorphic disc mean-value property and $L^2$ disc bound**: for holomorphic functions `h : ℂ → X` into an arbitrary complex Banach space `X`, expressing `h c` as the area average over `Metric.ball c r` and deducing the pointwise-to-$L^2$ disc inequality.

**Main declarations**

- **Multiplicative Haar measure (`MeasureTheory`)**: `posMulHaar`, `posMulHaar_def`, `lintegral_posMulHaar`, `setLIntegral_posMulHaar`, `posMulHaar_apply`, `ae_pos_posMulHaar`, `isSigmaFinite_posMulHaar`, `lintegral_posMulHaar_mul_left`, `lintegral_posMulHaar_mul_right`, `lintegral_posMulHaar_inv`, `lintegral_posMulHaar_Ioi_eq_setLIntegral`, `lintegral_posMulHaar_twoSidedPower`, `lintegral_posMulHaar_Ioc_pow_two_eq`, `posMulHaar_Ioc_one_two`.
- **Schur's test (`MeasureTheory`)**: `lintegral_sq_le_of_le_mulConv`, `rpow_half_lintegral_sq_le_of_le_twoSidedPowerConv`.
- **Holomorphic disc mean-value and $L^2$ bound (`Complex`)**: `DiffContOnCl.disc_meanValue_eq`, `DifferentiableOn.disc_meanValue_eq`, `DiffContOnCl.norm_sq_le_inv_pi_mul_sq_lintegral_ball`, `DifferentiableOn.norm_sq_le_inv_pi_mul_sq_lintegral_ball`, `disc_meanValue_add_one_witness`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Grafakos & Torres 2001](https://doi.org/10.1006/jfan.2001.3804), *A Multilinear Schur Test and Multiplier Operators*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*


### Real Analytic Semigroups, Compact Resolvent, and Perturbation Stability

`PaperLib.Analysis.SectorialCalculus.RealAnalyticSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/RealAnalyticSemigroup.lean) · 39 public theorems · 7 definitions · 1,220 lines

This module establishes the analytic semigroup generation, regularity, exponential decay, compact resolvent, and bounded perturbation stability theory for real sectorial operators (Henry [1981, Chapter 1, §1.3 & §1.5]):

1. **Immediate norm continuity of bounded analytic and analytic semigroups**: via parabolic smoothing and the fundamental theorem of calculus on `[s, t]` (`IsBoundedAnalyticSemigroup.norm_realOperator_sub_le`, `IsBoundedAnalyticSemigroup.isImmediatelyNormContinuous`, `IsAnalyticSemigroup.isImmediatelyNormContinuous`), together with immediate compactness from a compact complex generator resolvent (`isImmediatelyCompact_of_isAnalyticSemigroup_hasCompactResolvent`).
2. **Real analytic semigroups generated by `-A`**: for any `A.IsShiftedRealSectorial a ω` (or `A.IsRealSectorial`), conjugation symmetry of the Dunford–Hankel semigroup produces the unique real $C_0$-semigroup `hA.semigroup` with generator `-A`, analytic complexification, immediate norm continuity, and growth bound `(a, M)` (`IsShiftedRealSectorial.semigroup`, `IsShiftedRealSectorial.generator_semigroup`, `IsRealSectorial.semigroup`).
3. **Exponential decay for `a = 0`**: spectral shift stability upgrades `IsShiftedRealSectorial A 0 ω` to `IsShiftedRealSectorial A (-δ) ω'` for some `δ > 0`, yielding exponential decay `‖hA.semigroup.realOperator t‖ ≤ M * Real.exp (-δ * t)` (`isShiftedRealSectorial_neg_pos_of_zero`, `IsShiftedRealSectorial.exists_exp_decay_of_zero`).
4. **Compact resolvent and immediate compactness**: complexification transfers compact resolvents (`HasCompactResolvent.complexify`, `IsRealSectorial.hasCompactResolvent_complexify_iff`), and real sectorial operators with compact resolvent generate immediately compact semigroups (`IsRealSectorial.isImmediatelyCompact_semigroup`).
5. **Bounded perturbation stability**: Kato's compact resolvent permanence (`hasCompactResolvent_vadd_of_resolventSet_nonempty`) and preservation of real sectoriality under bounded perturbations (`IsShiftedRealSectorial.vadd_bounded`, `IsRealSectorial.vadd_bounded`, `IsRealSectorial.hasCompactResolvent_vadd`).
6. **Concrete non-vacuity witness**: `diagOneTwoRealPMap` on `EuclideanSpace ℝ (Fin 2)` and its skew-symmetric perturbation `skewPerturbRealCLM` (`diagOneTwoRealPMap_semigroup_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`complexify_expShift`, `IsBoundedAnalyticSemigroup.norm_realOperator_sub_le_of_parabolicSmoothing`, `IsBoundedAnalyticSemigroup.norm_realOperator_sub_le`, `IsBoundedAnalyticSemigroup.isImmediatelyNormContinuous`, `IsAnalyticSemigroup.isImmediatelyNormContinuous`, `isImmediatelyCompact_of_isAnalyticSemigroup_hasCompactResolvent`, `isImmediatelyCompact_of_isBoundedAnalyticSemigroup_hasCompactResolvent`, `IsSectorialOfAngle.subScalar_neg_ofReal`, `IsShiftedRealSectorial.semigroup`, `IsShiftedRealSectorial.generator_semigroup`, `IsShiftedRealSectorial.eq_semigroup_of_generator_eq`, `IsShiftedRealSectorial.complexify_semigroup_expShift`, `IsShiftedRealSectorial.isBoundedAnalyticSemigroup_complexify_expShift`, `IsShiftedRealSectorial.isAnalyticSemigroup_complexify`, `IsShiftedRealSectorial.isImmediatelyNormContinuous_semigroup`, `IsShiftedRealSectorial.exists_hasGrowthBound_semigroup`, `IsShiftedRealSectorial.norm_semigroup_realOperator_le`, `IsRealSectorial.semigroup`, `IsRealSectorial.generator_semigroup`, `IsRealSectorial.eq_semigroup_of_generator_eq`, `IsRealSectorial.isImmediatelyNormContinuous_semigroup`, `IsRealSectorial.isAnalyticSemigroup_complexify`, `isShiftedRealSectorial_neg_pos_of_zero`, `IsShiftedRealSectorial.exists_exp_decay_of_zero`, `IsShiftedRealSectorial.norm_semigroup_realOperator_le_exp_neg_of_zero`, `HasCompactResolvent.complexify`, `hasCompactResolvent_complexify_iff_of_resolventSet_nonempty`, `IsRealSectorial.hasCompactResolvent_complexify_iff`, `IsShiftedRealSectorial.isImmediatelyCompact_semigroup`, `IsRealSectorial.isImmediatelyCompact_semigroup`, `hasCompactResolvent_vadd_of_resolventSet_nonempty`, `IsShiftedRealSectorial.vadd_bounded`, `IsRealSectorial.vadd_bounded`, `IsShiftedRealSectorial.hasCompactResolvent_vadd`, `IsRealSectorial.hasCompactResolvent_vadd`, `diagOneTwoRealPMap`, `diagOneTwoRealPMap_domain`, `diagOneTwoRealPMap_apply`, `skewPerturbRealCLM`, `skewPerturbRealCLM_apply` …

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Lunardi 1995](https://doi.org/10.1007/978-3-0348-9234-6), *Analytic Semigroups and Optimal Regularity in Parabolic Problems*; [Amann 1995](https://doi.org/10.1007/978-3-0348-9221-6), *Linear and Quasilinear Parabolic Problems*; [Weis 2001](https://doi.org/10.1007/pl00004457), *Operator-valued Fourier multiplier theorems and maximal Lp-regularity*; [Denk, Hieber & Prüss 2003](https://doi.org/10.1090/memo/0788), *R-boundedness, Fourier multipliers and problems of elliptic and parabolic type*; [Phillips 1953](https://doi.org/10.1090/s0002-9947-1953-0054167-3), *Perturbation Theory for Semi-Groups of Linear Operators*


### Real Sectorial Unbounded Operators and Spectral Shift Stability

`PaperLib.Analysis.SectorialCalculus.RealSectorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/RealSectorial.lean) · 22 public theorems · 2 definitions · 381 lines

Defines real sectorial unbounded operators $A : D(A) \subseteq X \to X$ on real normed spaces $X$ (Henry [1981, Chapter 1, §1.3]) and establishes their basic structural properties:

1. **Shifted and unshifted real sectorial operators** (`LinearPMap.IsShiftedRealSectorial`, `LinearPMap.IsRealSectorial`): $A_{\mathbb{C}} + a I = \mathrm{subScalar}(A_{\mathbb{C}}, -a)$ is sectorial of angle $\omega \in [0, \pi / 2)$ with $0 \in \rho(A_{\mathbb{C}} + a I)$.
2. **Closedness and dense domain** (`LinearPMap.IsRealSectorial.isClosed`, `LinearPMap.IsRealSectorial.dense_domain`).
3. **Resolvent conjugation symmetry and spectral shift robustness**: `LinearPMap.resolvent_subScalar_conj` and `LinearPMap.isSectorialOfAngle_subScalar_pos_of_zero_mem_resolventSet`, showing that if $B$ is sectorial of angle $< \pi / 2$ with $0 \in \rho(B)$, then $B - \delta I$ remains sectorial of angle $< \pi / 2$ for sufficiently small $\delta > 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`isSectorialOfAngle_subScalar_pos_of_zero_mem_resolventSet`, `IsShiftedRealSectorial`, `IsRealSectorial`, `isClosed`, `dense_domain`, `IsRealSectorial.isClosed`, `IsRealSectorial.dense_domain`

**Sources**: [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Denk, Hieber & Prüss 2003](https://doi.org/10.1090/memo/0788), *R-boundedness, Fourier multipliers and problems of elliptic and parabolic type*; [Prüss & Sohr 1990](https://doi.org/10.1007/bf02570748), *On operators with bounded imaginary powers in Banach spaces*


### Reflexive Reductions and Antidual Adjoints for Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.ReflexiveReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/ReflexiveReduction.lean) · 45 public theorems · 6 definitions · 1,147 lines

Two general reflexive-Banach-space constructions for sectorial operators $A : D(A) \subseteq X \to X$ of angle $\omega \in [0, \pi)$, built directly on canonical `Mathlib`/`TauCeti`/`PaperLib` carriers (`LinearPMap`, `ContinuousLinearMap`, `X →L⋆[ℂ] ℂ`, and `LinearPMap.IsSectorialOfAngle`):

1. **Reduction to dense range on reflexive complex Banach spaces**: given a sectorial operator $A$ of angle $\omega$ on a reflexive complex Banach space $X$, both the part of $A$ on the closed subspace $\overline{\mathrm{ran}\, A}$ (`LinearPMap.rangeClosurePart`) and the kernel-projection perturbation $A + P$ (`LinearPMap.IsSectorialOfAngle.kerProjPerturb`, where $P = \mathrm{kerProj}$ is the ergodic projection onto $\ker A$ along $\overline{\mathrm{ran}\, A}$) are injective, dense-range sectorial operators of the same angle $\omega$, with explicit resolvent formulas.
2. **Antidual adjoints and duality of sectoriality**: for a bounded operator $T : X \to X$ and a densely defined partial operator $A : D(A) \subseteq X \to X$, the continuous antidual adjoint $T^* : (X \to_{L\star} \mathbb{C}) \to (X \to_{L\star} \mathbb{C})$ (`φ ↦ φ ∘ T`) and the unbounded antidual adjoint $A^*$ on `X →L⋆[ℂ] ℂ` are constructed without wrapper types, with closedness, resolvent duality $R(\bar z, A^*) = R(z, A)^*$, dense domain on reflexive Banach spaces, and preservation of sectoriality of angle $\omega$.

**Main declarations**

- `LinearPMap.rangeClosurePart`, `LinearPMap.rangeClosurePart_def`, `LinearPMap.resolvent_rangeClosurePart_apply`, `LinearPMap.IsSectorialOfAngle.isSectorialOfAngle_rangeClosurePart`, `LinearPMap.IsSectorialOfAngle.ker_rangeClosurePart_eq_bot`, `LinearPMap.IsSectorialOfAngle.dense_range_rangeClosurePart`: the restriction (part) of a sectorial operator to $\overline{\mathrm{ran}\, A}$ on a reflexive complex Banach space, its resolvent, sectoriality of angle $\omega$, injectivity, and dense range.
- `LinearPMap.IsSectorialOfAngle.kerProjPerturb`, `LinearPMap.IsSectorialOfAngle.kerProjPerturb_def`, `LinearPMap.IsSectorialOfAngle.resolvent_kerProjPerturb_apply`, `LinearPMap.IsSectorialOfAngle.isSectorialOfAngle_kerProjPerturb`, `LinearPMap.IsSectorialOfAngle.ker_kerProjPerturb_eq_bot`, `LinearPMap.IsSectorialOfAngle.dense_range_kerProjPerturb`: the kernel-projection perturbation $A + P$ on a reflexive complex Banach space, its explicit resolvent $R(z, A + P) x = (z - 1)^{-1} P x + R(z, A)(x - P x)$, sectoriality of angle $\omega$, injectivity, and dense range.
- `ContinuousLinearMap.antidualAdjoint`, `ContinuousLinearMap.antidualAdjoint_def`, `ContinuousLinearMap.antidualAdjoint_apply`, `ContinuousLinearMap.norm_antidualAdjoint`: the continuous antidual adjoint $T^*$ on `X →L⋆[ℂ] ℂ`, its functoriality, and isometry $\|T^*\| = \|T\|$.
- `LinearPMap.antidualAdjoint`, `LinearPMap.antidualAdjoint_def`, `LinearPMap.mem_domain_antidualAdjoint_iff`, `LinearPMap.antidualAdjoint_apply_eq`, `LinearPMap.isClosed_antidualAdjoint`, `LinearPMap.dense_domain_antidualAdjoint`, `LinearPMap.conj_mem_resolventSet_antidualAdjoint_iff`, `LinearPMap.antidualAdjoint_resolvent_eq`, `LinearPMap.IsSectorialOfAngle.antidualAdjoint`, `LinearPMap.isSectorialOfAngle_antidualAdjoint_iff`: the unbounded antidual adjoint $A^*$ on `X →L⋆[ℂ] ℂ`, its closedness, dense domain on reflexive spaces, resolvent duality, and equivalence of sectoriality of angle $\omega$.
- Positive and negative witnesses on `LinearPMap.projFirstPMap`, `LinearPMap.diagOneTwoPMap`, and `LinearPMap.negIdPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Lancien, Lancien & Le Merdy 1998](https://doi.org/10.1112/s0024611598000501), *A Joint Functional Calculus for Sectorial Operators with Commuting Resolvents*


### Complex Sectors, Rays, $H^\infty(\Sigma_\theta)$, and $H^\infty_0(\Sigma_\theta)$

`PaperLib.Analysis.SectorialCalculus.Sector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/Sector.lean) · 71 public theorems · 15 definitions · 939 lines

Geometric and function-algebraic foundations for the sectorial $H^\infty$-functional calculus on open sectors $\Sigma_\theta = \{z \in \mathbb{C} \setminus \{0\} : |\arg z| < \theta\}$, built directly on `Complex.HInftyBanachAlg` from `PaperLib.Analysis.CoronaCauchyBeltrami.CoronaAlgebra`.

**Main declarations**

- `Complex.openSector`, `Complex.closedSector`, `Complex.truncatedSector`, `Complex.sectorRay`: open/closed/truncated complex sectors and oriented rays $t \mapsto t e^{i\gamma}$.
- `Complex.isOpen_openSector`, `Complex.isPreconnected_openSector`, `Complex.isClosed_closedSector`, `Complex.closure_openSector_eq_closedSector`, `Complex.openSector_subset_slitPlane`: topological and geometric structure of complex sectors.
- `Complex.instCompleteSpaceHInftyOpenSector`, `Complex.norm_one_hInfty_openSector`, `Complex.norm_hInfty_openSector_eq_sSup`, `Complex.IsSectorDecay`, `Complex.isSectorDecay_iff_min_rpow`, `Complex.HInftyZeroIdeal`: the Banach algebra $H^\infty(\Sigma_\theta)$ and its decaying ideal $H^\infty_0(\Sigma_\theta)$.
- `Complex.hInftyRestrict`, `Complex.hInftyConjReflect`, `Complex.hInftyDilate`, `Complex.hInftyRealDilate`: restriction, conjugate reflection, complex dilation, and isometric positive real dilation on $H^\infty(\Sigma_\theta)$.
- `Complex.sectorRegularizer`, `Complex.sectorResolvent`, `Complex.imaginaryPowerSymbol`, `Complex.heatMonomial`, `Complex.norm_imaginaryPowerSymbol`, `Complex.one_notMem_hInftyZeroIdeal`, `Complex.exists_mem_hInftyZeroIdeal_ne_zero`: canonical symbols and non-vacuity witnesses.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*; [Bourgain 1984](https://doi.org/10.1007/bf02392189), *New Banach space properties of the disc algebra and H∞*; [López-Fernández, Palencia & Schädle 2006](https://doi.org/10.1137/050629653), *A Spectral Order Method for Inverting Sectorial Laplace Transforms*


### Polar Disintegration and Sectorial Holomorphic Mean-Value Inequalities

`PaperLib.Analysis.SectorialCalculus.SectorMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/SectorMeanValue.lean) · 18 public theorems · 0 definitions · 863 lines

This module develops polar disintegration on complex sectors, monotone exhaustion limits as the truncation radius tends to $0^+$, and the sharp radial-to-area holomorphic $L^2$ mean-value inequality on open sectors $\Sigma_\alpha$ ($0 < \alpha < \pi / 2$) for functions valued in an arbitrary complex Banach space `X`:

**Main declarations**

- **Monotone exhaustion and radial cube-inverse integral (`MeasureTheory`)**: `tendsto_setLIntegral_posMulHaar_Ioi_nhdsWithin_zero`, `setLIntegral_Ioo_inv_pow_three`.
- **Polar disintegration and exhaustion on sectors (`Complex`)**: `setLIntegral_truncatedSector_mul_inv_norm_sq`, `setLIntegral_truncatedSector_mul_inv_norm_sq_ae`, `setLIntegral_openSector_mul_inv_norm_sq`, `setLIntegral_openSector_mul_inv_norm_sq_ae`, `tendsto_setLIntegral_truncatedSector_nhdsWithin_zero`.
- **Inscribed-disc geometry (`Complex`)**: `ball_mul_sin_subset_openSector`, `closedBall_mul_sin_subset_openSector`, `ball_mul_sin_subset_truncatedSector`, `mem_ball_mul_sin_bounds`.
- **Holomorphic radial-to-area mean-value inequalities (`Complex`)**: `DifferentiableOn.norm_sq_le_inv_pi_mul_sq_lintegral_ball_of_ball_subset`, `DifferentiableOn.rpow_half_setLIntegral_Ioi_le_truncatedSector_sharp`, `DifferentiableOn.rpow_half_setLIntegral_Ioi_le_truncatedSector`, `DifferentiableOn.rpow_half_lintegral_posMulHaar_le_openSector_sharp`, `DifferentiableOn.rpow_half_lintegral_posMulHaar_le_openSector`, `sectorMeanValue_exp_neg_truncated_witness`, `sectorMeanValue_mul_exp_neg_witness`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling 1983](https://doi.org/10.2307/2007077), *Harmonic Analysis on Semigroups*; [Bourgain 1984](https://doi.org/10.1007/bf02392189), *New Banach space properties of the disc algebra and H∞*


### Sectoriality of $C_0$-Semigroup Generators, Extended Dunford–Riesz Class, and Laplace Averages

`PaperLib.Analysis.SectorialCalculus.SemigroupLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/SemigroupLaplace.lean) · 20 public theorems · 6 definitions · 1,480 lines

Flags: 1 formalization caveat

Sectoriality of angle $\pi / 2$ for exponentially bounded $C_0$-semigroup generators, characterizations of the extended Dunford–Riesz class $\mathcal{E}$ (and real shifts $\mathcal{E}_a$), complex Laplace transforms of positive Borel measures on $[0, \infty)$, strong Bochner semigroup averages, and Haase's compatibility identity $\int_{[0, \infty)} T(t)\,\mathrm{d}\nu(t) = (\mathcal{L}\nu)_a(a I - A)$.

**Public declarations** (extracted from source; the module docstring lists none)

`isSectorialOfAngle_pi_div_two_neg_subScalar`, `isSectorialOfAngle_pi_div_two_neg_complexGenerator`, `mem_extendedHInftySubalg_iff_polynomialLimits`, `mem_extendedHInftySubalg_of_differentiableAt_zero`, `IsExtendedDunfordRiesz`, `IsExtendedDunfordRieszShift`, `extendedHInftySubalg_limit_zero_and_top`, `laplaceMeasure`, `laplaceMeasure_tilted`, `semigroupAverage`, `semigroupAverage_eq_extendedSectorCalc_laplaceMeasure`, `isSectorialOfAngle_pi_div_two_phaseLadderSemigroup`, `semigroupAverage_id_dirac_one`, `Complex.inv_one_add_isExtendedDunfordRiesz`, `Complex.not_isExtendedDunfordRiesz_id`

**Sources**: [Arendt, Batty, Hieber & Neubrander 2001](https://doi.org/10.1007/978-3-0348-5075-9), *Vector-valued Laplace Transforms and Cauchy Problems*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Arendt 1987](https://doi.org/10.1007/bf02774144), *Vector-valued Laplace transforms and Cauchy problems*; [Phillips 1954](https://doi.org/10.2307/1969697), *An Inversion Formula for Laplace Transforms and Semi-Groups of Linear Operators*; [Lumer & Phillips 1961](https://doi.org/10.2140/pjm.1961.11.679), *Dissipative operators in a Banach space*


### Spectral Mapping, Fredholm Index Factorization, and Point Spectra for Sectorial Operators

`PaperLib.Analysis.SectorialCalculus.SpectralMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/SpectralMapping.lean) · 13 public theorems · 0 definitions · 1,415 lines

Spectral mapping theorems, Weierstrass finite-order factorization, Fredholm index sum, and point spectrum inclusions for `LinearPMap.extendedSectorCalc` of a sectorial operator $A$ on a complex Banach space $X$:

1. **Unconditional spectral mapping theorems**: `LinearPMap.IsSectorialOfAngle.spectrum_extendedSectorCalc` and `LinearPMap.IsSectorialOfAngle.essentialSpectrum_extendedSectorCalc`.
2. **Weierstrass finite-order factorization & Fredholm index sum**: `LinearPMap.IsSectorialOfAngle.finite_zeroSet_extendedSectorCalc`, `LinearPMap.IsSectorialOfAngle.commute_normalizedShift_pow`, `LinearPMap.IsSectorialOfAngle.extendedSectorCalc_sub_factorization`, `LinearPMap.IsSectorialOfAngle.index_smul_sub_extendedSectorCalc`, `LinearPMap.IsSectorialOfAngle.injective_smul_sub_extendedSectorCalc`, and `LinearPMap.IsSectorialOfAngle.surjective_smul_sub_extendedSectorCalc`.
3. **Point spectrum inclusions**: `LinearPMap.IsSectorialOfAngle.image_pointSpectrum_subset_pointSpectrum_extendedSectorCalc`, `LinearPMap.IsSectorialOfAngle.pointSpectrum_extendedSectorCalc_subset_union_limits`, and `LinearPMap.IsSectorialOfAngle.pointSpectrum_extendedSectorCalc_subset`.

**Public declarations** (extracted from source; the module docstring lists none)

`spectrum_extendedSectorCalc`, `essentialSpectrum_extendedSectorCalc`, `finite_zeroSet_extendedSectorCalc`, `extendedSectorCalc_sub_factorization`, `index_smul_sub_extendedSectorCalc`, `injective_smul_sub_extendedSectorCalc`, `surjective_smul_sub_extendedSectorCalc`, `image_pointSpectrum_subset_pointSpectrum_extendedSectorCalc`, `pointSpectrum_extendedSectorCalc_subset_union_limits`, `pointSpectrum_extendedSectorCalc_subset`, `spectrum_extendedSectorCalc_diagOneTwoPMap`, `essentialSpectrum_extendedSectorCalc_diagOneTwoPMap`

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Sectorial Square Functions, Calderón Partners, and Resolvent-Difference Calculus

`PaperLib.Analysis.SectorialCalculus.SquareFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/SquareFunction.lean) · 33 public theorems · 4 definitions · 1,475 lines

Flags: 2 formalization caveats

This module develops sectorial square functions and analytic ingredients for the Calderón reproducing formula and McIntosh–Yagi quadratic estimates on complex Banach and Hilbert spaces:

1. **Calderón reproducing partners**: existence of a reproducing partner `Complex.exists_calderon_partner` in $H^\infty_0(\Sigma_\theta)$ for any nonzero symbol.
2. **Primal and Hilbert-adjoint sectorial square functions**: `LinearPMap.sectorialSquareFunction` and `LinearPMap.dualSectorialSquareFunction` in `[0, ∞]` with respect to `MeasureTheory.posMulHaar`, with homogeneity, multiplicative scale invariance, continuity of $t \mapsto (F(t\,\cdot))(A)$, Minkowski subadditivity, angle-independence, and sector restriction invariance.
3. **Dunford decay bounds and resolvent-difference evaluation**: scale-invariant norm bounds for the Dunford integral (`LinearPMap.IsSectorialOfAngle.norm_dunfordSectorIntegral_le_of_mul_decay`) and exact evaluation of $(-a)(-a-z)^{-1} - (-b)(-b-z)^{-1}$ (`LinearPMap.IsSectorialOfAngle.sectorCalc_neg_resolvent_sub`).
4. **Non-vacuity witnesses**: positive finite witness on `LinearPMap.diagOneTwoPMap` and vanishing witness on `LinearPMap.projFirstPMap`.

**Main declarations**

- `Complex.exists_calderon_partner`: Calderón partner in $H^\infty_0(\Sigma_\theta)$.
- `LinearPMap.sectorialSquareFunction`, `LinearPMap.dualSectorialSquareFunction` and API (`_def`, `_sq`, `_zero_symbol`, `_zero_apply`, `_smul_apply`, `_smul_symbol`, `_neg_symbol`, `_neg_apply`, `_realDilate_eq`, `continuousOn_sectorCalc_hInftyRealDilate`, `continuousOn_sectorCalc_hInftyRealDilate_apply`, `_add_le`, `_symbol_add_le`, `_eq_of_angle`, `_hInftyRestrict`).
- `LinearPMap.IsSectorialOfAngle.norm_dunfordSectorIntegral_le_of_mul_decay`, `LinearPMap.IsSectorialOfAngle.sectorCalc_neg_resolvent_sub`.
- `LinearPMap.diagOneTwoPMap_sectorialSquareFunction_witness`, `LinearPMap.projFirstPMap_sectorialSquareFunction_eq_zero_witness`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Hofmann, Lu, Mitrea et al. 2011](https://doi.org/10.1090/s0065-9266-2011-00624-6), *Hardy spaces associated to non-negative self-adjoint operators satisfying Davies-Gaffney estimates*


### Unbounded $H^\infty$-Functional Calculus, McIntosh–CDMY Equivalence, and Imaginary Powers

`PaperLib.Analysis.SectorialCalculus.UnboundedCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/UnboundedCalculus.lean) · 46 public theorems · 9 definitions · 1,489 lines

Flags: 2 formalization caveats

Unbounded $H^\infty(\Sigma_\theta)$ functional calculus $f(A) = \varphi(A)^{-1}(f\varphi)(A)$ for injective and dense-range sectorial operators on complex Banach spaces, the McIntosh–CDMY boundedness equivalence with exact constant preservation, reflexive reduction of bounded $H^\infty$-calculus via $\overline{\mathrm{ran}\, A}$ and $A + P$, and imaginary powers $A^{is}$.

**Main declarations**

- Unbounded $H^\infty(\Sigma_\theta)$ calculus: `LinearPMap.unboundedSectorCalc`, `LinearPMap.mem_domain_unboundedSectorCalc_iff`, `LinearPMap.sectorCalc_regularizer_unboundedSectorCalc_apply`, `LinearPMap.isClosed_unboundedSectorCalc`, `LinearPMap.IsSectorialOfAngle.domain_unboundedSectorCalc_eq_top_iff`, `LinearPMap.IsSectorialOfAngle.unboundedSectorCalc_eq_sectorCalc`, `LinearPMap.IsSectorialOfAngle.unboundedSectorCalc_sectorCalc_apply`, `LinearPMap.IsSectorialOfAngle.unboundedSectorCalc_hInftyRestrict`.
- McIntosh–CDMY characterization: `LinearPMap.boundedSectorCalc`, `LinearPMap.HasBoundedHInftyCalculus.norm_boundedSectorCalc_le`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_tfae`, `LinearPMap.IsSectorialOfAngle.forall_domain_unboundedSectorCalc_eq_top_iff`.
- Reflexive reduction: `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_iff_rangeClosurePart`, `LinearPMap.IsSectorialOfAngle.hasBoundedHInftyCalculus_iff_kerProjPerturb`.
- Imaginary powers: `LinearPMap.imaginaryPower`, `LinearPMap.boundedImaginaryPower`, `LinearPMap.HasBoundedHInftyCalculus.norm_boundedImaginaryPower_le`.
- Positive and negative witnesses on `diagOneTwoPMap` and `negIdPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Prüss 1993](https://doi.org/10.1007/978-3-0348-8570-6), *Evolutionary Integral Equations and Applications*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Cowling, Doust, McIntosh & Yagi 1996](https://doi.org/10.1017/s1446788700037393), *Banach space operators with a bounded H∞ functional calculus*; [Prüss & Sohr 1990](https://doi.org/10.1007/bf02570748), *On operators with bounded imaginary powers in Banach spaces*; [Baillon & Clement 1991](https://doi.org/10.1016/0022-1236(91)90119-p), *Examples of unbounded imaginary powers of operators*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*; [Delaubenfels 1993](https://doi.org/10.1006/jfan.1993.1070), *Unbounded Holomorphic Functional Calculus and Abstract Cauchy Problems for Operators with Polynomially Bounded Resolvents*


### Extended Sectorial Symbol Evaluation and Unbounded Fredholm Spectra

`PaperLib.Analysis.SectorialCalculus.UnboundedFredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SectorialCalculus/UnboundedFredholm.lean) · 81 public theorems · 17 definitions · 1,191 lines

Flags: 4 formalization caveats

Extended symbol evaluation on `OnePoint ℂ` for the unital sectorial algebra `Complex.extendedHInftySubalg`, together with unbounded point spectrum, Fredholm shifts, Fredholm index, Fredholm essential spectrum, extended spectrum, extended essential spectrum, agreement with bounded `ContinuousLinearMap` spectra, similarity invariance under `ContinuousLinearEquiv`, and the normalized-resolvent reduction $(z I - A) R(\zeta, A) = (z - \zeta) R(\zeta, A) + I$.

**Main declarations**

- **Extended symbol evaluation**: `Complex.extendedHInftyLimitAtInfty`, `Complex.extendedHInftyLimitAtZero`, `Complex.extendedHInftyEval`, `Complex.extendedHInftyEvalAlgHom`, `Complex.extendedHInftyLimitAtInfty_eq_of_decomp`, `Complex.extendedHInftyLimitAtZero_eq_of_decomp`, `Complex.tendsto_openSector_extendedHInftyLimitAtInfty`, `Complex.tendsto_openSector_extendedHInftyLimitAtZero`, `Complex.tendsto_extendedHInftyLimitAtInfty`, `Complex.tendsto_extendedHInftyLimitAtZero`.
- **Unbounded Fredholm spectra**: `LinearPMap.pointSpectrum`, `LinearPMap.shiftLinearMap`, `LinearPMap.IsFredholmShift`, `LinearPMap.fredholmIndex`, `LinearPMap.essentialSpectrum`, `LinearPMap.extendedSpectrum`, `LinearPMap.extendedEssentialSpectrum`.
- **Bounded agreement & similarity invariance**: `LinearPMap.isFredholmShift_toPMap_iff`, `LinearPMap.fredholmIndex_toPMap_eq`, `LinearPMap.essentialSpectrum_toPMap_eq`, `LinearPMap.extendedSpectrum_toPMap_eq`, `LinearPMap.extendedEssentialSpectrum_toPMap_eq`, `LinearPMap.pointSpectrum_eq_of_conj`, `LinearPMap.isFredholmShift_iff_of_conj`, `LinearPMap.fredholmIndex_eq_of_conj`, `LinearPMap.essentialSpectrum_eq_of_conj`, `LinearPMap.extendedSpectrum_eq_of_conj`, `LinearPMap.extendedEssentialSpectrum_eq_of_conj`.
- **Normalized-resolvent equivalence**: `LinearPMap.range_shiftLinearMap_eq_range_normalizedShift`, `LinearPMap.finrank_ker_shiftLinearMap_eq`, `LinearPMap.finrank_quotient_range_shiftLinearMap_eq`, `LinearPMap.injective_shiftLinearMap_iff_normalizedShift`, `LinearPMap.surjective_shiftLinearMap_iff_normalizedShift`, `LinearPMap.fredholmIndex_eq_index_normalizedShift`, `LinearPMap.isFredholmShift_iff_isFredholm_normalizedShift`, `LinearPMap.mem_essentialSpectrum_resolvent_iff`, `LinearPMap.infty_mem_extendedSpectrum_iff_domain_ne_top`, `LinearPMap.zero_mem_spectrum_resolvent_iff`, `LinearPMap.zero_mem_essentialSpectrum_resolvent_iff`, `LinearPMap.infty_mem_extendedEssentialSpectrum_iff_extendedSpectrum`.
- **Non-vacuity witnesses**: `LinearPMap.infty_notMem_extendedSpectrum_diagOneTwoPMap`, `LinearPMap.isFredholmShift_idPMap`, `LinearPMap.not_isFredholmShift_zero_of_zeroPMap`.

**Sources**: [Haase 2006](https://doi.org/10.1007/3-7643-7698-8), *The Functional Calculus for Sectorial Operators*; [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Kato 1958](https://doi.org/10.1007/bf02790238), *Perturbation theory for nullity, deficiency and other quantities of linear operators*; [Kalton & Weis 2001](https://doi.org/10.1007/s002080100231), *The H-infinity calculus and sums of closed operators*


