# Bifurcation

Area `PaperLib.Analysis.Bifurcation` of DeepMind's PaperLib: 19 modules, 758 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Analytic` | 34 | Analytic Lyapunov–Schmidt Reduction, Degenerate Division, and Taylor Calculus |
| `Basic` | 109 | Foundations of Bifurcation Theory and Spectral Necessary Conditions |
| `BifurcationDirection` | 18 | Crandall–Rabinowitz Bifurcation Direction, Pitchfork Curvature, and Odd Symmetry |
| `ChebyshevScale` | 44 | Chebyshev Systems, Uniform Asymptotic Scales, and Écalle–Roussarie Compensators |
| `Codimension` | 47 | Codimension-m Local Bifurcation via Extended Systems and Simple Relative Eigenpair Curves |
| `CrandallRabinowitz` | 16 | The Crandall–Rabinowitz Bifurcation Theorem from a Simple Eigenvalue |
| `Cusp` | 79 | Cusp Bifurcations, Depressed Cubic Potentials, and Codimension-Two Fold Pleats |
| `EquivariantBranching` | 46 | The Equivariant Branching Lemma and Symmetric Axial Subspaces |
| `HopfLyapunov` | 6 | First Lyapunov Coefficient and Hopf Bifurcation Stability Direction |
| `HopfNormalForm` | 8 | Canonical Hopf Normal Form and First Lyapunov Coefficient |
| `HopfNormalFormExt` | 67 | Complexified Higher Derivatives, Kuznetsov First Lyapunov Coefficient, and Hopf Normal-Form Setup |
| `LyapunovSchmidt` | 68 | Parametric Lyapunov–Schmidt Reduction and Reduced Jet Formulas |
| `PlanarHopf` | 7 | The Planar Poincaré–Andronov–Hopf Bifurcation Theorem |
| `PolarHopf` | 41 | Polar Hadamard Blow-Up, Periodic Orbits, and Planar Hopf Invariance |
| `RealAnalytic` | 15 | Real-Analytic Lyapunov–Schmidt Reduction and Crandall–Rabinowitz Bifurcation |
| `RealRelativeEigenpair` | 29 | Real Simple Relative Eigenpair Curves and Second-Order Formulas |
| `SaddleNode` | 30 | Sotomayor Saddle-Node Bifurcation on Banach Spaces and Finite-Dimensional Systems |
| `ScalarNormalForm` | 34 | Hadamard Divided-Slope Desingularization and Scalar Bifurcation Normal Forms |
| `SimpleEigenvalue` | 60 | The Crandall–Rabinowitz Simple-Eigenvalue Condition and Scalar Reduction |

### Analytic Lyapunov–Schmidt Reduction, Degenerate Division, and Taylor Calculus

`PaperLib.Analysis.Bifurcation.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/Analytic.lean) · 34 public theorems · 11 definitions · 952 lines

Real- and complex-analytic extensions of `PaperLib.Analysis.Bifurcation.LyapunovSchmidt` together with higher-order analytic division at a degenerate parameter value and 1D Taylor/Cauchy coefficient calculus. All declarations in this module are proved under standard Lean axioms:

1. **Analytic Lyapunov–Schmidt reduction (`n = ω`)**: analyticity of `complementMap` and `reducedMap` at the base point and on open neighborhoods alongside the mixed second Fréchet derivative formula `fderiv_fderiv_complementMap_inl_inr` along a trivial solution branch.
2. **Analytic division at degenerate parameter zero (`dividedPow`)**: integral Taylor-remainder division by $a^m$ preserving analyticity at $(0, y_0)$ and recovering the $m$-th Taylor coefficient at $a = 0$.
3. **Taylor big-$O$ and 1D Cauchy-product calculus**: $O(\|h\|^3)$ and $O(\|h\|^4)$ estimates for `ContDiff.taylorRemainder2` and `ContDiff.taylorRemainder3`, $O(a^m)$ vanishing and punctured nonvanishing from iterated derivatives at $0$, Cauchy-product formulas for `c a • u a` and `u a * v a`, and commutation with continuous linear maps.
4. **Concrete positive and negative witnesses**: analyticity and mixed second derivative of `coupledQuadraticSplitting` (plus a nonzero mixed-derivative shear map), exact recovery of $y + 1$ via `dividedPow 2` on $a^2 (y + 1)$, and refutation of $a^2 \cdot \mathrm{dividedPow}_2$ when the lower-order vanishing condition fails on $a (y + 1)$.

**Main declarations**

- In `Bifurcation.LyapunovSchmidtSplitting`: `analyticAt_complementMap_base`, `analyticAt_complementMap_base_of_analyticOnNhd`, `analyticAt_reducedMap_base`, `analyticAt_reducedMap_base_of_analyticOnNhd`, `exists_isOpen_analyticOnNhd_complementMap_reducedMap`, `exists_isOpen_analyticOnNhd_complementMap_reducedMap_of_analyticOnNhd`, `fderiv_fderiv_complementMap_apply_of_trivial`, `fderiv_fderiv_complementMap_inl_inr`.
- `Bifurcation.dividedPow`, `Bifurcation.dividedPow_def`, `Bifurcation.dividedPow_zero`, `Bifurcation.dividedPow_succ`, `Bifurcation.analyticAt_dividedPow`, `Bifurcation.eventually_pow_smul_dividedPow`, `Bifurcation.dividedPow_zero_left`.
- `Bifurcation.isBigO_taylorRemainder2_norm`, `Bifurcation.isBigO_taylorRemainder3_norm`, `AnalyticAt.isBigO_taylorRemainder2_norm`, `AnalyticAt.isBigO_taylorRemainder3_norm`, `Bifurcation.isBigO_of_iteratedDeriv_lt_eq_zero`, `AnalyticAt.eventually_ne_zero_of_iteratedDeriv_ne_zero`, `Bifurcation.iteratedDeriv_smul_zero`, `Bifurcation.iteratedDeriv_mul_zero`, `Bifurcation.iteratedDeriv_eq_zero_of_eventuallyEq_zero`, `Bifurcation.iteratedDeriv_comp_continuousLinearMap`.
- `Bifurcation.analyticAt_complementMap_coupledQuadraticMap`, `Bifurcation.analyticAt_reducedMap_coupledQuadraticMap`, `Bifurcation.fderiv_fderiv_complementMap_coupledQuadraticMap_inl_inr`, `Bifurcation.shearQuadraticMap`, `Bifurcation.shearQuadraticSplitting`, `Bifurcation.fderiv_fderiv_complementMap_shearQuadraticMap_ne_zero`, `Bifurcation.dividedPow_two_quadratic_witness`, `Bifurcation.not_eventually_pow_smul_dividedPow_linear`.

**Literature-linked results**

- *theorem, close match* — Proves analyticity of reduced bifurcation equations and explicit degenerate division Taylor expansions. (34 declarations; Chow & Hale 1982; Crandall & Rabinowitz 1971)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### Foundations of Bifurcation Theory and Spectral Necessary Conditions

`PaperLib.Analysis.Bifurcation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/Basic.lean) · 109 public theorems · 13 definitions · 1,004 lines

This module develops topological, differential, and spectral foundations of local bifurcation theory for parameter-dependent equations $F(\mu, x) = 0$ on topological, metric, and Banach spaces:

1. Solution loci, reference branches $\gamma : \Lambda \to E$, bifurcation predicates (`IsBifurcationPointAlong`, `IsBifurcationPoint`), and parametric curve constructors (`IsBifurcationPoint.of_curve`, `IsBifurcationPoint.of_real_curve`);
2. Metric, sequential, closedness, branch-translation, germ, and homeomorphism characterizations;
3. Implicit function theorem obstruction, Fredholm index-zero and equal-dimension kernel conditions, and Krasnosel'skii's compact-operator characteristic-value theorem;
4. Planar witnesses (`planarPitchfork`, `planarCubicObstruction`) on $\mathbb{R} \times \mathbb{R}^2$ certifying bifurcation, regular non-bifurcation, and non-sufficiency of a nontrivial spatial kernel without transversality.

**Main declarations**

- `Bifurcation.solutionSet`, `Bifurcation.IsSolutionBranchOn`, `Bifurcation.IsSolutionBranch`, `Bifurcation.nontrivialSolutionSetAlong`, `Bifurcation.IsTrivialBranchOn`, `Bifurcation.IsTrivialBranch`, `Bifurcation.nontrivialSolutionSet`: solution loci and branches.
- `Bifurcation.IsBifurcationPointAlong`, `Bifurcation.bifurcationSetAlong`, `Bifurcation.IsBifurcationPoint`, `Bifurcation.bifurcationSet`, `Bifurcation.IsBifurcationPoint.of_curve`, `Bifurcation.IsBifurcationPoint.of_real_curve`: bifurcation predicates, loci, and curve constructors.
- `HasStrictFDerivAt.not_isInvertible_comp_inr_of_isBifurcationPointAlong`, `ContDiffAt.not_isInvertible_spatialFDeriv_of_isBifurcationPointAlong`, `HasStrictFDerivAt.exists_ne_zero_ker_of_isBifurcationPointAlong_of_isFredholm`, `Bifurcation.exists_characteristic_value_of_isBifurcationPoint_compact`, `Bifurcation.planarPitchfork`, `Bifurcation.planarCubicObstruction`: necessary conditions and planar witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the implicit-function necessary condition showing bifurcation cannot occur away from singular linearized operators. (109 declarations; Crandall & Rabinowitz 1971; Rabinowitz 1971)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*; [Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90030-9), *Some global results for nonlinear eigenvalue problems*


### Crandall–Rabinowitz Bifurcation Direction, Pitchfork Curvature, and Odd Symmetry

`PaperLib.Analysis.Bifurcation.BifurcationDirection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/BifurcationDirection.lean) · 18 public theorems · 1 definitions · 977 lines

First- and second-order Taylor jet formulas along a Crandall–Rabinowitz bifurcating branch on real Banach spaces $E$ and $Y$:

1. First-order bifurcation direction formula `deriv_crandallRabinowitzParam_zero` for $\mu'(0)$ and local parameter-inversion `exists_crandallRabinowitz_transcritical_inverse` in the transcritical regime $D^2_{x,x} F(\mu_0, 0)(v_0, v_0) \notin \mathrm{ran}\, L_0$;
2. Unique quadratic complementary corrector `crandallRabinowitzCorrector` ($w_2 \in Z$), state curvature $x''(0) = w_2$ (`iteratedDeriv_two_crandallRabinowitzState_zero`, $z'(0) = \tfrac{1}{2} w_2$), and pitchfork parameter curvature $\mu''(0)$ (`iteratedDeriv_two_crandallRabinowitzParam_zero`) when $D^2_{x,x} F(\mu_0, 0)(v_0, v_0) \in \mathrm{ran}\, L_0$;
3. Odd spatial symmetry parity (`crandallRabinowitzCorrector_eq_zero_of_odd`, `crandallRabinowitz_even_odd_of_odd`), yielding $w_2 = 0$, $\mu(-s) = \mu(s)$, $z(-s) = z(s)$, and $x(-s) = -x(s)$ near $s = 0$;
4. Domain-authentic planar witnesses for nonzero transcritical slope (`planarTranscriticalMap`), corrector-driven pitchfork curvature with $D^3 F = 0$ (`coupledQuadraticMap`), and odd-symmetric pitchfork parity (`planarPitchfork`).

**Main declarations**

- `Bifurcation.deriv_crandallRabinowitzParam_zero`, `Bifurcation.exists_crandallRabinowitz_transcritical_inverse`.
- `Bifurcation.existsUnique_crandallRabinowitzCorrector`, `Bifurcation.crandallRabinowitzCorrector`, `Bifurcation.crandallRabinowitzCorrector_unique`, `Bifurcation.crandallRabinowitzCorrector_eq_fderiv_complementMap`.
- `Bifurcation.deriv_crandallRabinowitzCompl_zero`, `Bifurcation.iteratedDeriv_two_crandallRabinowitzState_zero`, `Bifurcation.iteratedDeriv_two_crandallRabinowitzParam_zero`, `Bifurcation.crandallRabinowitzCorrector_eq_zero_of_odd`, `Bifurcation.crandallRabinowitz_even_odd_of_odd`.
- `Bifurcation.deriv_crandallRabinowitzParam_planarTranscriticalMap_ne_zero`, `Bifurcation.iteratedDeriv_two_crandallRabinowitzParam_coupledQuadraticMap`, `Bifurcation.isCrandallRabinowitzAt_planarPitchfork`, `Bifurcation.crandallRabinowitz_even_odd_planarPitchfork`.

**Literature-linked results**

- *theorem, close match* — Proves explicit Crandall-Rabinowitz first-derivative and pitchfork-curvature formulas under odd Z_2 symmetry. (18 declarations; Crandall & Rabinowitz 1971; Crandall & Rabinowitz 1973; Chow & Hale 1982)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*; [Crandall & Rabinowitz 1973](https://doi.org/10.1007/bf00282325), *Bifurcation, perturbation of simple eigenvalues, and linearized stability*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*


### Chebyshev Systems, Uniform Asymptotic Scales, and Écalle–Roussarie Compensators

`PaperLib.Analysis.Bifurcation.ChebyshevScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/ChebyshevScale.lean) · 44 public theorems · 8 definitions · 1,203 lines

Flags: 4 formalization caveats

Foundational analytical toolkit for local bifurcation theory, Dulac maps, and Abelian integral cyclicity bounds:

1. **Chebyshev systems and Rolle differentiation–division**: `Bifurcation.IsChebyshevSystem` (every nontrivial linear combination of `n` functions on an interval `I` has at most `n - 1` distinct roots), `Bifurcation.IsCompleteChebyshevSystem` (every prefix is a Chebyshev system), the Rolle differentiation–division step `Bifurcation.isChebyshevSystem_of_deriv_div`, the iterated tower predicate `Bifurcation.IsRolleChebyshevTower`, root-count bounds `Bifurcation.zero_card_le_of_isCompleteChebyshevSystem`, and the canonical monomial instantiation `Bifurcation.isCompleteChebyshevSystem_monomial`.
2. **Parameter-uniform asymptotic expansions in a scale**: `Bifurcation.HasUniformAsymptoticExpansionAt` uniformly over a parameter set `S` as `η → 𝓝[>] 0`, uniqueness of expansion coefficients (`Bifurcation.HasUniformAsymptoticExpansionAt.coeff_eq`), invariance under multiplication by a scalar weight (`Bifurcation.HasUniformAsymptoticExpansionAt.mul_left`), and leading-term equivalence and nonvanishing from vanishing order (`Bifurcation.HasUniformAsymptoticExpansionAt.isEquivalent_of_vanishingOrder`).
3. **Écalle–Roussarie compensators**: `Bifurcation.ecalleRoussarieCompensator`, `Bifurcation.inverseCompensator`, `Bifurcation.sqrtCompensator`, and `Bifurcation.hyperbolicCompensator`, their `@[simp]` evaluation rules, mutual inverse identities, pointwise and weighted uniform convergence as `ν → 0`, small-`x` asymptotics, and higher-order `x`-derivative formulas including homogeneous two-variable polynomial representations for iterated derivatives of `inverseCompensator`.

**Main declarations**

- `Bifurcation.IsChebyshevSystem`, `Bifurcation.IsCompleteChebyshevSystem`, `Bifurcation.isChebyshevSystem_of_deriv_div`, `Bifurcation.IsRolleChebyshevTower`, `Bifurcation.zero_card_le_of_isCompleteChebyshevSystem`, `Bifurcation.isCompleteChebyshevSystem_monomial`
- `Bifurcation.HasUniformAsymptoticExpansionAt`, `Bifurcation.HasUniformAsymptoticExpansionAt.coeff_eq`, `Bifurcation.HasUniformAsymptoticExpansionAt.mul_left`, `Bifurcation.HasUniformAsymptoticExpansionAt.isEquivalent_of_vanishingOrder`
- `Bifurcation.ecalleRoussarieCompensator`, `Bifurcation.inverseCompensator`, `Bifurcation.sqrtCompensator`, `Bifurcation.hyperbolicCompensator`, `Bifurcation.ecalleRoussarieCompensator_exp_neg_inverseCompensator`, `Bifurcation.uniform_tendsto_rpow_ecalleRoussarieCompensator`, `Bifurcation.uniform_tendsto_rpow_inverseCompensator`, `Bifurcation.uniform_tendsto_sqrtCompensator`, `Bifurcation.iteratedDeriv_log_add`, `Bifurcation.exists_homogPoly_iteratedDeriv_inverseCompensator`

**Literature-linked results**

- *theorem, close match* — Proves Roussarie's subdivision upper bound on isolated extended zeros along Chebyshev scales and uniform asymptotic limits of compensators. (44 declarations; Roussarie 1998)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Roussarie 1998](https://doi.org/10.1007/978-3-0348-0718-0), *Bifurcations of Planar Vector Fields and Hilbert's Sixteenth Problem*


### Codimension-m Local Bifurcation via Extended Systems and Simple Relative Eigenpair Curves

`PaperLib.Analysis.Bifurcation.Codimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/Codimension.lean) · 47 public theorems · 8 definitions · 1,339 lines

Reusable Banach-space bifurcation theory for:

1. **Kawanago's codimension-$m$ (and codimension-$2$) local bifurcation theorem via extended systems**: given $C^2$ $g : \Lambda \times X \to Y$ with $g(\lambda, 0) = 0$ and continuous linear constraints $l = (l_1, l_2) : X \to \mathbb{R} \times \Lambda'$, bijectivity of $D H(0, u^*)$ for `extendedBifurcationMap g l` yields exact local zero-set decomposition for `bifurcationTargetMap g l₂` (`exists_codimBifurcation_of_bijective`, `exists_codimTwo_bifurcation_of_bijective`).
2. **Sharpness of bijectivity vs bare isolatedness**: `isolatedZeroCounterexampleMap` has $((0, 0), (1, 0))$ as a unique global zero of its extended system (`IsIsolatedExtendedZero`), yet its derivative is non-bijective and no local bifurcation curve exists (`not_exists_codimTwo_bifurcation_isolatedZeroCounterexampleMap`).
3. **Crandall–Rabinowitz perturbed simple relative eigenpair curves**: for complex Banach spaces $U, V$, bounded $\iota : U \to V$, and $C^n$ ($1 \le n$) $T : \mathbb{R} \to \mathcal{L}(U, V)$, a simple relative eigenpair (`IsSimpleRelativeEigenpair`) persists as a $C^n$ curve normalized by any $l \in U^*$ with $l(\psi_0) = 1$ (`exists_contDiffOn_simple_relative_eigenpair_curve`), with first-order transversality identity (`transversality_eq_of_eigenpair_curve`) and curve-invariance of $\mu'(0)$ (`deriv_eigenvalue_eq_of_isSimpleRelativeEigenpair`).

**Main declarations**

- `Bifurcation.extendedBifurcationMap`, `Bifurcation.bifurcationTargetMap`, `Bifurcation.IsIsolatedExtendedZero`, `Bifurcation.isIsolatedExtendedZero_of_equiv_fderiv`, `Bifurcation.isIsolatedExtendedZero_of_bijective_fderiv`.
- `Bifurcation.exists_codimBifurcation_of_bijective`, `Bifurcation.exists_codimTwo_bifurcation_of_bijective`.
- `Bifurcation.isolatedZeroCounterexampleMap`, `Bifurcation.isIsolatedExtendedZero_isolatedZeroCounterexampleMap`, `Bifurcation.not_bijective_fderiv_isolatedZeroCounterexampleMap`, `Bifurcation.not_exists_codimTwo_bifurcation_isolatedZeroCounterexampleMap`, `Bifurcation.witnessCodimTwoMap`, `Bifurcation.exists_codimTwo_bifurcation_witnessCodimTwoMap`.
- `Bifurcation.IsSimpleRelativeEigenpair`, `Bifurcation.exists_complexDual_apply_eq_one`, `Bifurcation.exists_contDiffOn_simple_relative_eigenpair_curve`, `Bifurcation.transversality_eq_of_eigenpair_curve`, `Bifurcation.deriv_eigenvalue_eq_of_isSimpleRelativeEigenpair`.
- Witnesses `projSecondComplex`, `nilpotentJordanComplex`, `sharpness_zero_iota_counterexample`.

**Literature-linked results**

- *theorem, close match* — Proves persistence and implicit-function continuation of simple relative eigenpair curves along bifurcating branches. (47 declarations; Crandall & Rabinowitz 1971; Golubitsky & Schaeffer 1985)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*; [Golubitsky & Schaeffer 1985](https://doi.org/10.1007/978-1-4612-5034-0), *Singularities and Groups in Bifurcation Theory*


### The Crandall–Rabinowitz Bifurcation Theorem from a Simple Eigenvalue

`PaperLib.Analysis.Bifurcation.CrandallRabinowitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/CrandallRabinowitz.lean) · 16 public theorems · 3 definitions · 561 lines

Full $C^k$ ($1 \le k$) Crandall–Rabinowitz theorem on local bifurcation from a simple eigenvalue (1971) on real Banach spaces $E$ and $Y$. Combining the scalar Lyapunov–Schmidt reduction of `PaperLib.Analysis.Bifurcation.SimpleEigenvalue` with Banach-valued Hadamard divided-slope desingularization from `PaperLib.Analysis.Bifurcation.ScalarNormalForm`, we construct the $C^k$ bifurcating parameter curve `crandallRabinowitzParam`, complementary curve `crandallRabinowitzCompl`, and state curve `crandallRabinowitzState`, prove local zero-set exhaustiveness and germ uniqueness, and deduce that $\mu_0$ is a bifurcation point from the trivial branch.

**Main declarations**

- `Bifurcation.exists_crandallRabinowitzParam`, `Bifurcation.crandallRabinowitzParam`, `Bifurcation.crandallRabinowitzParam_spec`, `Bifurcation.crandallRabinowitzParam_zero`.
- `Bifurcation.crandallRabinowitzCompl`, `Bifurcation.crandallRabinowitzCompl_zero`, `Bifurcation.crandallRabinowitzState`, `Bifurcation.crandallRabinowitzState_zero`, `Bifurcation.crandallRabinowitzDomDual_state`, `Bifurcation.crandallRabinowitzState_ne_zero`.
- `Bifurcation.exists_crandallRabinowitz_open_nhds`, `Bifurcation.exists_crandallRabinowitz_branch`, `Bifurcation.exists_crandallRabinowitz_branch_of_simple`, `Bifurcation.IsCrandallRabinowitzAt.isBifurcationPoint`, `Bifurcation.eventuallyEq_of_crandallRabinowitz_branch`, `Bifurcation.exists_crandallRabinowitz_branch_planarTranscriticalMap`.

**Literature-linked results**

- *theorem, exact match* — Proves the Crandall-Rabinowitz bifurcation theorem from a simple eigenvalue, including local uniqueness of the two intersecting branches. (16 declarations; Crandall & Rabinowitz 1971; Crandall & Rabinowitz 1973)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*; [Crandall & Rabinowitz 1973](https://doi.org/10.1007/bf00282325), *Bifurcation, perturbation of simple eigenvalues, and linearized stability*


### Cusp Bifurcations, Depressed Cubic Potentials, and Codimension-Two Fold Pleats

`PaperLib.Analysis.Bifurcation.Cusp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/Cusp.lean) · 79 public theorems · 7 definitions · 1,055 lines

Flags: 2 formalization caveats

Codimension-two cusp catastrophe normal form $f_{h, r}(w) = h + r w - w^3$, quartic catastrophe potential $V_{h, r}(w) = \frac{1}{4} w^4 - \frac{1}{2} r w^2 - h w$, Tschirnhaus cubic depression, depressed cubic discriminant $\Delta(h, r) = 4 r^3 - 27 h^2$, complete real equilibrium, stability, and potential classification, and the general codimension-two cusp singularity predicate `Bifurcation.IsCuspSingularityAt` with its local $C^2$ cuspidal fold-locus curve and sharpness.

**Main declarations**

- `cuspNormalForm`, `cuspPotential`, `scaledDepressedCubic`, `tschirnhausShift`, together with their `_def`/`_apply` unfolding APIs, reflection symmetries, smoothness, spatial jets, rescaling equivalences (`scaledDepressedCubic_eq_mul_cuspNormalForm`, `sqrt_mul_scaledDepressedCubic`), and Tschirnhaus depression (`coeff_two_cubic_comp_add_eq_zero_iff`, `cubic_add_tschirnhausShift_eq_scaledDepressedCubic`).
- `cuspDiscriminant`, `scaledCuspDiscriminant`, `cuspDiscriminant_eq_cubic_discr`, `cuspNormalForm_factor_of_eq_zero`, `cuspPotential_sub_of_cuspNormalForm_eq_zero`, and the root-discriminant syzygy `cuspDiscriminant_eq_of_cuspNormalForm_eq_zero`.
- `exists_cuspNormalForm_eq_zero`, `existsUnique_cuspNormalForm_eq_zero_of_neg`, `cuspPotential_lt_of_neg`, `exists_three_cuspNormalForm_eq_zero_of_pos`, `cuspFold_saddleNode_and_stable`, `exists_cuspFold_saddleNode_branch`, `cuspOrigin_of_eq_zero_of_nonpos`, exact `ncard` trichotomy (`1`, `2`, `3`), and positive-scale `scaledDepressedCubic` classification transfers.
- `IsCuspSingularityAt`, `isCuspSingularityAt_iff_iteratedDeriv`, `exists_cusp_fold_curve`, `isCuspSingularityAt_cuspNormalForm`, `isCuspSingularityAt_scaledDepressedCubic`, `not_isCuspSingularityAt_quartic`, and `not_isCuspSingularityAt_degenerateParam`.

**Literature-linked results**

- *theorem, close match* — Proves universal unfolding reduction via Tschirnhaus shift and exact fold-pleat discriminant characterizations of cusp equilibria. (79 declarations; Golubitsky & Schaeffer 1985; Sotomayor 1973)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Golubitsky & Schaeffer 1985](https://doi.org/10.1007/978-1-4612-5034-0), *Singularities and Groups in Bifurcation Theory*; [Sotomayor 1973](https://doi.org/10.1016/b978-0-12-550350-1.50047-3), *Generic Bifurcations of Dynamical Systems*


### The Equivariant Branching Lemma and Symmetric Axial Subspaces

`PaperLib.Analysis.Bifurcation.EquivariantBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/EquivariantBranching.lean) · 46 public theorems · 11 definitions · 914 lines

Flags: 1 formalization caveat

Equivariant bifurcation theory built on `PaperLib.Analysis.Bifurcation.CrandallRabinowitz`: fixed-point subspaces $E^\Sigma$, local equivariance `IsEquivariantOn`, restricted maps `fixedRestrict`, Reynolds averaging, the Banach and finite-dimensional **Equivariant Branching Lemma** (Golubitsky–Stewart–Schaeffer), the $S_{V_o}$ action on $\mathbf{1}_{V_o}^\perp \subset \ell^2(V_o)$ with axial subspaces for $\mathrm{Stab}(A)$, and positive and sharpness witnesses.

**Main declarations**

- `Bifurcation.fixedSubspace`, `Bifurcation.IsEquivariantOn`, `Bifurcation.fixedRestrict`, `Bifurcation.contDiffOn_fixedRestrict`, `Bifurcation.spatialFDeriv_fixedRestrict`, `Bifurcation.deriv_spatialFDeriv_fixedRestrict`, `Bifurcation.reynoldsProj`, `Bifurcation.map_range_spatialFDeriv_fixedRestrict`, `Bifurcation.exists_equivariant_branching`, `Bifurcation.zeroSumSubspace`, `Bifurcation.permZeroSumRep`, `Bifurcation.setStabilizer`, `Bifurcation.axialVec`, `Bifurcation.fixedSubspace_setStabilizer_eq_span_axialVec`, `Bifurcation.exists_equivariant_branching_symmPitchfork`, `Bifurcation.sharpness_symmObstruction_no_nontrivial_branch`.

**Literature-linked results**

- *theorem, close match* — Proves the Cicogna-Vanderbauwhede-Golubitsky-Stewart-Schaeffer Equivariant Branching Lemma and axial S_n bifurcation branches. (46 declarations; Golubitsky, Stewart & Schaeffer 1988; Cicogna 1981)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Golubitsky, Stewart & Schaeffer 1988](https://doi.org/10.1007/978-1-4612-4574-2), *Singularities and Groups in Bifurcation Theory, Volume II*; [Cicogna 1981](https://doi.org/10.1007/bf02777979), *Symmetry breakdown from bifurcation*


### First Lyapunov Coefficient and Hopf Bifurcation Stability Direction

`PaperLib.Analysis.Bifurcation.HopfLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/HopfLyapunov.lean) · 6 public theorems · 9 definitions · 1,415 lines

Quartic normal-form Lyapunov functions for planar non-degenerate center equilibria ($\det DF(x_0) > 0$, $\mathrm{tr}\,DF(x_0) = 0$), establishing supercritical Hopf local asymptotic stability ($l_1(V, x_0) < 0$) and subcritical Hopf local repelling instability ($l_1(V, x_0) > 0$) under $C^3$ regularity and standard Lean axioms, building on `PaperLib.Analysis.Bifurcation.HopfNormalForm`, together with exact cubic normal-form benchmarks and the linear center sharpness counterexample.

**Main declarations**

- `Bifurcation.isLocallyAsymptoticallyStableAt_of_hopfFirstLyapunov_neg`, `Bifurcation.isLocallyAsymptoticallyStable_of_hopfFirstLyapunov_neg`: supercritical Hopf nonlinear local asymptotic stability when $l_1(V, x_0) < 0$, in both the `PaperLib.Dynamics` and `ODE` equilibrium stability formulations.
- `Bifurcation.isLocallyRepellingAt_of_hopfFirstLyapunov_pos`: subcritical Hopf nonlinear local repelling instability when $l_1(V, x_0) > 0$.
- `Bifurcation.hopfFirstLyapunov_cubicNormalForm`, `Bifurcation.hopfFirstLyapunov_cubicNormalForm_witness`, `Bifurcation.hopfFirstLyapunov_linearCenter_counterexample`: exact cubic normal-form evaluation ($l_1 = c$), supercritical/subcritical stability witnesses ($c = \mp 1$), and linear-center sharpness ($l_1 = 0$).

**Literature-linked results**

- *theorem, exact match* — Proves orbital stability and branching direction criteria from the sign of the first Lyapunov coefficient in planar Hopf bifurcation. (6 declarations; Kuznetsov 2004; Guckenheimer & Holmes 1983; Perko 2001)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Canonical Hopf Normal Form and First Lyapunov Coefficient

`PaperLib.Analysis.Bifurcation.HopfNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/HopfNormalForm.lean) · 8 public theorems · 7 definitions · 814 lines

Flags: 1 formalization caveat

Normal-form linear equivalence $S$ bringing a planar non-degenerate center Jacobian ($\det DF(x_0) > 0$, $\mathrm{tr}\,DF(x_0) = 0$) to skew-symmetric form $\begin{pmatrix} 0 & -\omega \\ \omega & 0 \end{pmatrix}$, the first Lyapunov coefficient $l_1(V, x_0)$ from Guckenheimer--Holmes (3.4.11), time-reversal sign flip, and Peano Taylor jet identification for explicit cubic normal-form expansions.

**Main declarations**

- `Bifurcation.hopfNormalFormLinearEquiv`: canonical orientation-fixing linear equivalence $S = \begin{pmatrix} m_{01} & 0 \\ -m_{00} & -\omega \end{pmatrix}$ conjugating a planar matrix $M$ with $\det M = \omega^2 > 0$ and $\mathrm{tr}\,M = 0$ to $\begin{pmatrix} 0 & -\omega \\ \omega & 0 \end{pmatrix}$.
- `Bifurcation.hopfNormalFormField`: conjugated normal-form vector field $\tilde{V}(y) = S^{-1} V(x_0 + S y)$ with its Fréchet derivative and $C^n$ transfer lemmas.
- `Bifurcation.hopfFirstLyapunov`: first Lyapunov coefficient $l_1(V, x_0)$ computed from the second- and third-order iterated Fréchet derivatives of `hopfNormalFormField`.
- `Bifurcation.hopfFirstLyapunov_neg_field`: exact sign-reversal identity $l_1(-V, x_0) = -l_1(V, x_0)$.
- `Bifurcation.hopfFirstLyapunov_eq_of_isLittleO`: Peano Taylor jet identification lemma equating $l_1(V, x_0)$ from any $o(\|y\|^3)$ cubic normal-form expansion.

**Literature-linked results**

- *theorem, close match* — Proves invariance of the canonical first Lyapunov coefficient formula under planar normal-form reduction. (8 declarations; Guckenheimer & Holmes 1983; Perko 2001; Kuznetsov 2004)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Complexified Higher Derivatives, Kuznetsov First Lyapunov Coefficient, and Hopf Normal-Form Setup

`PaperLib.Analysis.Bifurcation.HopfNormalFormExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/HopfNormalFormExt.lean) · 67 public theorems · 13 definitions · 1,014 lines

Flags: 2 formalization caveats

Reusable Banach-space and finite-dimensional normal-form setup for the Andronov–Hopf bifurcation:

1. **Complexification of continuous bilinear and trilinear maps**: `Bifurcation.complexifyBilinear` and `Bifurcation.complexifyTrilinear` extend real continuous `2`- and `3`-multilinear maps `E [×2]→L[ℝ] F` and `E [×3]→L[ℝ] F` to `ℂ`-multilinear continuous maps on `TauCeti.Complexification E`, preserving real vectors, conjugation, and symmetry.
2. **Harmonic resolvents and Kuznetsov's first Lyapunov coefficient**: `Bifurcation.hopfLinearResolvent`, `Bifurcation.hopfZeroHarmonic`, `Bifurcation.hopfSecondHarmonic`, `Bifurcation.hopfG21`, and `Bifurcation.firstLyapunovCoeff`, together with exact linear-system evaluation lemmas, resolvent invertibility from spectral non-resonance, and scaling/gauge invariance across all choices of simple eigenpairs `(q, p)`.
3. **Moving-equilibrium transversality coefficient**: `Bifurcation.hopfTransversalityCoeff`, proven equal to `Re(λ'(μ₀))` for any differentiable perturbed eigenpair curve via `Bifurcation.transversality_eq_of_eigenpair_curve`.
4. **Periodic trajectories, orbital asymptotic stability, and generic Hopf hypotheses**: `Bifurcation.IsPeriodicTrajectoryIn`, `Bifurcation.IsOrbitallyAsymptoticallyStableIn`, and `Bifurcation.IsHopfBifurcationAt`.

**Main declarations**

- `Bifurcation.complexifyBilinear`, `Bifurcation.complexifyTrilinear`
- `Bifurcation.hopfLinearResolvent`, `Bifurcation.hopfZeroHarmonic`, `Bifurcation.hopfSecondHarmonic`, `Bifurcation.hopfG21`, `Bifurcation.firstLyapunovCoeff`
- `Bifurcation.hopfTransversalityCoeff`
- `Bifurcation.IsPeriodicTrajectoryIn`, `Bifurcation.IsOrbitallyAsymptoticallyStableIn`, `Bifurcation.IsHopfBifurcationAt`

**Literature-linked results**

- *theorem, close match* — Proves Kuznetsov's invariant algebraic formula for g_21 and l_1 in terms of multilinear derivatives and resolvents. (67 declarations; Kuznetsov 2004; Crandall & Rabinowitz 1977)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Marsden & McCracken 1976](https://doi.org/10.1007/978-1-4612-6374-6), *The Hopf Bifurcation and Its Applications*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Crandall & Rabinowitz 1977](https://doi.org/10.1007/bf00280827), *The Hopf Bifurcation Theorem in infinite dimensions*


### Parametric Lyapunov–Schmidt Reduction and Reduced Jet Formulas

`PaperLib.Analysis.Bifurcation.LyapunovSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/LyapunovSchmidt.lean) · 68 public theorems · 19 definitions · 1,106 lines

For $C^n$ ($n \ne 0$) $F : \Lambda \times E \to Y$ on open $\Omega \ni (\mu_0, x_0)$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$ with $L_0 = D_x F(\mu_0, x_0)$, a splitting $E = \ker L_0 \oplus E_1$, $Y = Y_0 \oplus \mathrm{ran}\, L_0$ reduces $F(\mu, x) = 0$ locally to $w = \psi(\mu, u)$ and $\Phi(\mu, u) = 0$.

**Main declarations**

- `Bifurcation.LyapunovSchmidtSplitting`: `projKer`, `projDomCompl`, `projCoker`, `projRange`, `domEquiv`, `codomEquiv`, `ofClosedIsCompl`, `exists_of_isFredholm`, `nonempty_of_isFredholm`, `ofRankOne`.
- `complementMap`, `reducedMap`, `exists_isOpen_contDiffOn_complementMap_reducedMap`, `exists_zeroSetHomeomorph_complementMap_reducedMap`, `eventually_eq_zero_iff_reducedMap`, `mem_closure_nontrivial_iff_reducedMap`, `isBifurcationPoint_iff_reducedMap`.
- `fderiv_complementMap_zero`, `fderiv_reducedMap_zero`, `fderiv_fderiv_complementMap_inl_inl`, `fderiv_fderiv_reducedMap_inl_inl`, `fderiv_fderiv_reducedMap_inl_inr`, `fderiv_fderiv_reducedMap_inr_inr`, `fderiv_fderiv_complementMap_inr_inr`, `coupledQuadraticMap`, `coupledQuadraticSplitting`, `trivialKernelSplitting`.

**Literature-linked results**

- *theorem, close match* — Proves local equivalence of full solutions with reduced kernel equations and explicit reduced jet derivative formulas. (68 declarations; Chow & Hale 1982; Golubitsky & Schaeffer 1985)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Golubitsky & Schaeffer 1985](https://doi.org/10.1007/978-1-4612-5034-0), *Singularities and Groups in Bifurcation Theory*


### The Planar Poincaré–Andronov–Hopf Bifurcation Theorem

`PaperLib.Analysis.Bifurcation.PlanarHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/PlanarHopf.lean) · 7 public theorems · 0 definitions · 1,466 lines

Complete $C^k$ ($1 \le k$) formalization of the planar Poincaré–Andronov–Hopf periodic-orbit bifurcation theorem under standard Lean axioms, building on the polar Hadamard blow-up and periodic-orbit reconstruction API in `PaperLib.Analysis.Bifurcation.PolarHopf`, together with Crandall–Rabinowitz functional-analytic shooting on $C([0, 2\pi], \mathbb{R})$ and explicit Hurwitz quadratic Lyapunov exclusion.

**Main declarations**

- `Bifurcation.trace_eq_zero_of_hasPlanarHopfBifurcationAt`: spectral necessity $\mathrm{tr}\,DF_x(\mu_0, x_{\mathrm{eq}}(\mu_0)) = 0$ when $\det DF_x > 0$.
- `Bifurcation.exists_planarHopf_branch_canonical`, `Bifurcation.exists_planarHopf_branch`, `Bifurcation.hasPlanarHopfBifurcationAt_iff_trace_eq_zero`: $C^k$ periodic-orbit branch existence in skew-symmetric normal coordinates and general planar coordinates, plus the necessary-and-sufficient trace-zero criterion under transversality.
- `Bifurcation.hasPlanarHopfBifurcationAt_linear_witness`, `Bifurcation.hasPlanarHopfBifurcationAt_cubicNormalForm_witness`, `Bifurcation.not_hasPlanarHopfBifurcationAt_sq_counterexample`: linear and cubic normal-form benchmarks and sharpness of eigenvalue-crossing transversality.

**Literature-linked results**

- *theorem, exact match* — Proves the planar Poincare-Andronov-Hopf theorem asserting birth of a smooth family of nonconstant periodic orbits when eigenvalues cross the imaginary axis. (7 declarations; Crandall & Rabinowitz 1977; Guckenheimer & Holmes 1983; Perko 2001)

**Sources**: [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Marsden & McCracken 1976](https://doi.org/10.1007/978-1-4612-6374-6), *The Hopf Bifurcation and Its Applications*; [Crandall & Rabinowitz 1977](https://doi.org/10.1007/bf00280827), *The Hopf Bifurcation Theorem in infinite dimensions*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*


### Polar Hadamard Blow-Up, Periodic Orbits, and Planar Hopf Invariance

`PaperLib.Analysis.Bifurcation.PolarHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/PolarHopf.lean) · 41 public theorems · 13 definitions · 1,490 lines

Flags: 1 formalization caveat

Core kinematic predicates, coordinate/orbital-rescaling invariance theorems, polar Hadamard blow-up vector-field regularity, and periodic-orbit angle-to-time reconstruction for planar Hopf bifurcation under standard Lean axioms:

1. **Non-constant periodic solutions (`Bifurcation.IsNonconstantPeriodicSol`)**: autonomous $T$-periodic planar integral curves taking at least two distinct values, with time-reversal, translation, continuous linear conjugacy, and positive continuous orbital time-rescaling transfers.
2. **Planar Hopf bifurcation predicate (`Bifurcation.HasPlanarHopfBifurcationAt`)**: continuous small-amplitude periodic-orbit families emanating from an equilibrium branch, invariant under moving-equilibrium translations, continuous linear equivalences, and positive parameter-dependent orbital time rescalings.
3. **General-$C^n$ Hadamard divided slope and polar blow-up (`Bifurcation.polarDividedField`, `Bifurcation.polarRadialVel`, `Bifurcation.polarAngularVel`, `Bifurcation.polarSlope`)**: regularity loss of order $1$ for `PaperLib.Dynamics.hadamardDividedSlope` at arbitrary $n \in \mathbb{N} \cup \{\infty\}$, $2\pi$-angular periodicity, exact center evaluation at $r = 0$, and $C^k$ reconstruction of periodic planar trajectories from polar slope integral families.

**Main declarations**

- `Bifurcation.IsNonconstantPeriodicSol`: non-constant $T$-periodic autonomous solution predicate.
- `Bifurcation.HasPlanarHopfBifurcationAt`: planar Hopf periodic-orbit bifurcation predicate with localization, translation, linear conjugacy, and orbital time-rescaling invariance.
- `Bifurcation.contDiffOn_hadamardDividedSlope`: $C^{n+1} \mapsto C^n$ regularity theorem for `PaperLib.Dynamics.hadamardDividedSlope`.
- `Bifurcation.polarDividedField`, `Bifurcation.polarRadialVel`, `Bifurcation.polarAngularVel`, `Bifurcation.polarSlope`: polar blow-up vector-field components, periodicity, $C^n$ regularity, and center evaluation lemmas.
- `Bifurcation.exists_periodicSol_of_polarSlope`: reconstruction of $C^k$ period curves and continuous families of non-constant periodic orbits from polar slope integral curves.

**Literature-linked results**

- *theorem, close match* — Proves C^n regularity of polar blow-up fields, existence of 2*pi-periodic polar trajectories, and invariance under linear conjugacies. (41 declarations; Marsden & McCracken 1976; Crandall & Rabinowitz 1977)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Marsden & McCracken 1976](https://doi.org/10.1007/978-1-4612-6374-6), *The Hopf Bifurcation and Its Applications*; [Crandall & Rabinowitz 1977](https://doi.org/10.1007/bf00280827), *The Hopf Bifurcation Theorem in infinite dimensions*


### Real-Analytic Lyapunov–Schmidt Reduction and Crandall–Rabinowitz Bifurcation

`PaperLib.Analysis.Bifurcation.RealAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/RealAnalytic.lean) · 15 public theorems · 1 definitions · 766 lines

Real-analytic regularity for parametric Lyapunov–Schmidt reduction, Hadamard divided-slope desingularization, and the Crandall–Rabinowitz simple-eigenvalue bifurcation theorem on Banach spaces over `ℝ` (and `RCLike` fields for Lyapunov–Schmidt reduction), together with a direct continuous-dual constructor for `IsCrandallRabinowitzAt` and branch-shifted real-analytic bifurcation along an analytic reference curve $\gamma(\lambda)$.

**Main declarations**

- `Bifurcation.LyapunovSchmidtSplitting.analyticAt_complementMap`, `Bifurcation.LyapunovSchmidtSplitting.analyticAt_reducedMap`, `Bifurcation.LyapunovSchmidtSplitting.exists_isOpen_analyticOnNhd_of_analyticAt`: real/complex analyticity of the Lyapunov–Schmidt complementary and reduced maps.
- `Bifurcation.dividedSlope_analyticAt`: real analyticity of the Banach-valued Hadamard divided slope `dividedSlope g` at $(\mu_0, 0)$ when $g$ is analytic at $(\mu_0, 0)$.
- `Bifurcation.crandallRabinowitzReducedFn_analyticAt`, `Bifurcation.crandallRabinowitzParam_analyticAt`, `Bifurcation.crandallRabinowitzCompl_analyticAt`, `Bifurcation.crandallRabinowitzState_analyticAt`, `Bifurcation.exists_analyticOnNhd_crandallRabinowitz_branch`: real-analytic Crandall–Rabinowitz curves $\mu, z, w, x$ on $(-\varepsilon, \varepsilon)$ with quadratic remainder bound $\|s z(s)\| \le C s^2$.
- `Bifurcation.IsCrandallRabinowitzAt.of_continuousLinear_dual`, `Bifurcation.exists_analyticOnNhd_crandallRabinowitz_along`: continuous-dual constructor for `IsCrandallRabinowitzAt` and real-analytic bifurcation along a reference curve $\gamma(\lambda)$.
- `Bifurcation.exists_analyticOnNhd_crandallRabinowitz_planarTranscriticalMap`, `Bifurcation.exists_analyticOnNhd_crandallRabinowitz_coupledQuadraticMap`: domain-authentic planar real-analytic bifurcation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves real-analytic Lyapunov-Schmidt reduction and analyticity of the bifurcating Crandall-Rabinowitz branch. (15 declarations; Chow & Hale 1982; Crandall & Rabinowitz 1971)

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Chow & Hale 1982](https://doi.org/10.1007/978-1-4613-8159-4), *Methods of Bifurcation Theory*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### Real Simple Relative Eigenpair Curves and Second-Order Formulas

`PaperLib.Analysis.Bifurcation.RealRelativeEigenpair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/RealRelativeEigenpair.lean) · 29 public theorems · 4 definitions · 923 lines

Real-Banach perturbation theory for simple relative eigenpairs of $C^n$ ($1 \le n$) operator families $T : \mathbb{R} \to \mathcal{L}_{\mathbb{R}}(U, V)$ relative to a fixed bounded $\mathbb{R}$-linear operator $\iota : U \to V$, together with first- and second-order transversality identities, dual annihilator eigenvalue derivative formulas, and concrete $\mathbb{R}^2$ witnesses:

1. **Simple relative eigenpairs over $\mathbb{R}$**: `IsSimpleRelativeEigenpairReal` with definitional API (`isSimpleRelativeEigenpairReal_def`, `isSimpleRelativeEigenpairReal_iff`, `IsSimpleRelativeEigenpairReal.of_injective`, `isSimpleRelativeEigenpairReal_iff_not_mem_range`), Hahn–Banach normalizing functional existence (`exists_realDual_apply_eq_one`), and unique codomain annihilator existence (`existsUnique_dual_of_isSimpleRelativeEigenpairReal`).
2. **$C^n$ eigenpair curve persistence**: `exists_contDiffOn_simple_relative_eigenpair_curve_real` via the real Banach implicit function theorem.
3. **First- and second-order transversality & eigenvalue derivatives**: `transversality_eq_of_eigenpair_curve_real`, `deriv_eigenvalue_eq_of_isSimpleRelativeEigenpairReal`, `deriv_eigenvalue_eq_of_dual_real`, `eigenpair_curve_first_deriv_eq_of_deriv_zero_real`, `second_transversality_eq_of_eigenpair_curve_real`, `iteratedDeriv_two_eigenvalue_eq_of_dual_real`, `iteratedDeriv_two_eigenvalue_eq_of_deriv_zero_real`, and `iteratedDeriv_two_eigenvalue_eq_of_isSimpleRelativeEigenpairReal`.
4. **Concrete $\mathbb{R}^2$ witnesses**: `projSecondReal`, `isSimpleRelativeEigenpairReal_projSecondReal`, `nilpotentJordanReal`, `not_isSimpleRelativeEigenpairReal_nilpotentJordanReal`, `not_isSimpleRelativeEigenpairReal_zero`, `sharpness_zero_iota_real_counterexample`, and the second-order curvature family `quadPerturbReal` ($T(\varepsilon)(x_1, x_2) = (2\varepsilon^2 x_1 + \varepsilon x_2,\, x_2 + \varepsilon x_1)$) exhibiting $\mu'(0) = 0$ and $\mu''(0) = 2 \neq 0$.

**Main declarations**

- `Bifurcation.IsSimpleRelativeEigenpairReal`, `Bifurcation.isSimpleRelativeEigenpairReal_def`, `Bifurcation.isSimpleRelativeEigenpairReal_iff`, `Bifurcation.IsSimpleRelativeEigenpairReal.of_injective`, `Bifurcation.isSimpleRelativeEigenpairReal_iff_not_mem_range`, `Bifurcation.exists_realDual_apply_eq_one`, `Bifurcation.existsUnique_dual_of_isSimpleRelativeEigenpairReal`.
- `Bifurcation.exists_contDiffOn_simple_relative_eigenpair_curve_real`.
- `Bifurcation.transversality_eq_of_eigenpair_curve_real`, `Bifurcation.deriv_eigenvalue_eq_of_isSimpleRelativeEigenpairReal`, `Bifurcation.deriv_eigenvalue_eq_of_dual_real`, `Bifurcation.eigenpair_curve_first_deriv_eq_of_deriv_zero_real`, `Bifurcation.second_transversality_eq_of_eigenpair_curve_real`, `Bifurcation.iteratedDeriv_two_eigenvalue_eq_of_dual_real`, `Bifurcation.iteratedDeriv_two_eigenvalue_eq_of_deriv_zero_real`, `Bifurcation.iteratedDeriv_two_eigenvalue_eq_of_isSimpleRelativeEigenpairReal`.
- `Bifurcation.projSecondReal`, `Bifurcation.isSimpleRelativeEigenpairReal_projSecondReal`, `Bifurcation.nilpotentJordanReal`, `Bifurcation.not_isSimpleRelativeEigenpairReal_nilpotentJordanReal`, `Bifurcation.not_isSimpleRelativeEigenpairReal_zero`, `Bifurcation.sharpness_zero_iota_real_counterexample`, `Bifurcation.quadPerturbReal`, `Bifurcation.iteratedDeriv_two_eigenvalue_quadPerturbReal`, `Bifurcation.exists_contDiffOn_quadPerturbReal_curvature`.

**Literature-linked results**

- *theorem, close match* — Proves existence, smoothness, and first- and second-order exchange-of-stability formulas for real relative eigenpair curves. (29 declarations; Crandall & Rabinowitz 1973; Kuznetsov 2004)

**Sources**: [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Crandall & Rabinowitz 1973](https://doi.org/10.1007/bf00282325), *Bifurcation, perturbation of simple eigenvalues, and linearized stability*; [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*


### Sotomayor Saddle-Node Bifurcation on Banach Spaces and Finite-Dimensional Systems

`PaperLib.Analysis.Bifurcation.SaddleNode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/SaddleNode.lean) · 30 public theorems · 8 definitions · 1,128 lines

Full $C^k$ ($2 \le k$) Sotomayor saddle-node (fold) bifurcation theorem on real Banach spaces $E$ and $Y$, together with finite-dimensional matrix specializations on $\mathbb{R}^\iota$ via left and right zero eigenvectors and non-vacuity/sharpness witnesses.

**Main declarations**

- `Bifurcation.IsSotomayorSaddleNodeAt`, `Bifurcation.isSotomayorSaddleNodeAt_def`, `Bifurcation.isSotomayorSaddleNodeAt_iff`, `Bifurcation.isSotomayorSaddleNodeAt_smul_iff`.
- `Bifurcation.fderiv_paramSlice_apply`, `Bifurcation.fderiv_fderiv_spatialDir_apply`, `Bifurcation.deriv_deriv_pi_apply`.
- `Bifurcation.exists_sotomayor_saddleNode_curve`, `Bifurcation.exists_sotomayor_saddleNode_supercritical`, `Bifurcation.exists_sotomayor_saddleNode_subcritical`, `Bifurcation.exists_sotomayor_saddleNode_trichotomy`.
- `Bifurcation.dotProductCLM`, `Bifurcation.range_mulVecLin_eq_ker_dotProduct`, `Bifurcation.ker_mulVecLin_eq_span_of_charpoly_simple_zero`, `Bifurcation.isSotomayorSaddleNodeAt_of_matrix`, `Bifurcation.isSotomayorSaddleNodeAt_of_simple_zero`, `Bifurcation.exists_matrix_sotomayor_saddleNode`.
- `Bifurcation.coupledPlanarSaddleNodeMap`, `Bifurcation.exists_coupledPlanarSaddleNode_witness`, `Bifurcation.cubicInflectionPlanarMap`, `Bifurcation.not_isSotomayorSaddleNodeAt_cubicInflectionPlanarMap`.

**Literature-linked results**

- *theorem, close match* — Proves Sotomayor's saddle-node theorem in both infinite-dimensional Banach spaces and finite-dimensional systems. (30 declarations; Sotomayor 1973; Golubitsky & Schaeffer 1985)

**Sources**: [Kuznetsov 2004](https://doi.org/10.1007/978-1-4757-3978-7), *Elements of Applied Bifurcation Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Sotomayor 1973](https://doi.org/10.1016/b978-0-12-550350-1.50047-3), *Generic Bifurcations of Dynamical Systems*; [Golubitsky & Schaeffer 1985](https://doi.org/10.1007/978-1-4612-5034-0), *Singularities and Groups in Bifurcation Theory*


### Hadamard Divided-Slope Desingularization and Scalar Bifurcation Normal Forms

`PaperLib.Analysis.Bifurcation.ScalarNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/ScalarNormalForm.lean) · 34 public theorems · 1 definitions · 1,020 lines

Hadamard divided-slope desingularization for parametrized Banach-space-valued maps and the scalar saddle-node, transcritical, and pitchfork normal-form theorems.

**Main declarations**

- `dividedSlope`, `dividedSlope_def`, `dividedSlope_apply`, `dividedSlope_zero_right`, `dividedSlope_eq_dslope`, `eq_smul_dividedSlope`, `eq_mul_dividedSlope`, `apply_eq_zero_iff_dividedSlope_eq_zero`, `dividedSlope_eq_div_of_ne_zero`, `contDiffOn_dividedSlope`, `exists_rect_contDiffOn_dividedSlope`, `deriv_dividedSlope_fst_zero`, `deriv_dividedSlope_fst_zero_eq_fderiv`, `iteratedDeriv_dividedSlope_snd_zero`, `deriv_dividedSlope_snd_zero`, `deriv_deriv_dividedSlope_snd_zero`, `dividedSlope_neg_snd_of_odd`, `dividedSlope_neg_snd_of_odd_on`, `deriv_deriv_snd_zero_of_odd`.
- `exists_saddleNode_branch`, `exists_saddleNode_sign_deriv`, `exists_saddleNode_supercritical`, `exists_saddleNode_subcritical`.
- `exists_secondary_branch_of_dividedSlope`, `isBifurcationPoint_of_dividedSlope`, `exists_transcritical_branch`, `deriv_deriv_secondary_branch_of_pitchfork`, `secondary_branch_even_of_odd`, `pitchfork_roots_neg_eq_of_odd`, `exists_pitchfork_supercritical`, `exists_pitchfork_subcritical`.
- `exists_perturbed_saddleNode_witness`, `exists_perturbed_transcritical_witness`, `exists_supercritical_pitchfork_witness`, `exists_subcritical_pitchfork_witness`.

**Literature-linked results**

- *theorem, close match* — Proves regularity of divided slopes and transversality solving g(mu(u), u) = 0 for scalar reduced equations. (34 declarations; Golubitsky & Schaeffer 1985; Crandall & Rabinowitz 1971)

**Sources**: [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Golubitsky & Schaeffer 1985](https://doi.org/10.1007/978-1-4612-5034-0), *Singularities and Groups in Bifurcation Theory*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*


### The Crandall–Rabinowitz Simple-Eigenvalue Condition and Scalar Reduction

`PaperLib.Analysis.Bifurcation.SimpleEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bifurcation/SimpleEigenvalue.lean) · 60 public theorems · 11 definitions · 1,063 lines

Functional-analytic infrastructure and scalar Lyapunov–Schmidt reduction for local bifurcation from a simple eigenvalue on real Banach spaces $E$ and $Y$: the Crandall–Rabinowitz simple-eigenvalue predicate `IsCrandallRabinowitzAt`, dual annihilator characterizations of codimension-one range transversality, rank-one Lyapunov–Schmidt splittings, the scalar reduced bifurcation function `crandallRabinowitzReducedFn` and its Taylor jet at $(\mu_0, 0)$, and planar witnesses.

**Main declarations**

- `Bifurcation.deriv_spatialFDeriv_apply_eq_fderiv_fderiv`, `Bifurcation.IsCrandallRabinowitzAt`, `Bifurcation.IsCrandallRabinowitzAt.paramKerEmbed`, `Bifurcation.IsCrandallRabinowitzAt.isFredholm`, `Bifurcation.IsCrandallRabinowitzAt.index_eq_zero`, `Bifurcation.isCrandallRabinowitzAt_smul_iff`, `Bifurcation.IsCrandallRabinowitzAt.of_spectral_family`.
- `Bifurcation.isClosed_range_and_rank_quotient_eq_one_iff_existsUnique_dual`, `Bifurcation.crandallRabinowitzDual`, `Bifurcation.apply_transversal_ne_zero_of_ker_eq_range`, `Bifurcation.exists_isClosed_isCompl_span_singleton`, `Bifurcation.existsUnique_dual_of_isClosed_isCompl_span_singleton`, `Bifurcation.crandallRabinowitzDomDual`, `Bifurcation.isTopCompl_span_singleton_of_isClosed_isCompl`.
- `Bifurcation.crandallRabinowitzSplitting`, `Bifurcation.crandallRabinowitzReducedFn`, `Bifurcation.exists_rect_contDiffOn_crandallRabinowitzReducedFn`, `Bifurcation.deriv_deriv_crandallRabinowitzReducedFn_zero`.
- `Bifurcation.planarTranscriticalMap`, `Bifurcation.isCrandallRabinowitzAt_planarTranscriticalMap`, `Bifurcation.isCrandallRabinowitzAt_coupledQuadraticMap`, `Bifurcation.not_isCrandallRabinowitzAt_planarCubicObstruction`.

**Literature-linked results**

- *theorem, close match* — Proves the Fredholm complement decomposition and reduces F(mu, x) = 0 to a C^k scalar equation h(mu, s) = 0. (60 declarations; Crandall & Rabinowitz 1971; Crandall & Rabinowitz 1973)

**Sources**: [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Crandall & Rabinowitz 1971](https://doi.org/10.1016/0022-1236(71)90015-2), *Bifurcation from simple eigenvalues*; [Crandall & Rabinowitz 1973](https://doi.org/10.1007/bf00282325), *Bifurcation, perturbation of simple eigenvalues, and linearized stability*


