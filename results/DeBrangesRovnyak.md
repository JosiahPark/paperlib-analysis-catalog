# De Branges Rovnyak

Area `PaperLib.Analysis.DeBrangesRovnyak` of DeepMind's PaperLib: 12 modules, 440 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AngularDerivative` | 13 | Angular Derivatives of Schur Functions and Rational Boundary Points |
| `Basic` | 81 | de Branges–Rovnyak Spaces, Reproducing Kernels, and Backward Shifts |
| `ExtremeSymbol` | 50 | Boundary Bridge, Extreme Schur Symbols, Pythagorean Pairs, and Szegő Density |
| `NonExtremeModel` | 38 | Sarason Pair Isometry, Non-Extreme Forward Shift, and Fredholm Index |
| `NonExtremeShift` | 6 | Cowen–Douglas Membership, Curvatures, and Unitary Rigidity in Non-Extreme $\mathcal{H}(b)$ |
| `OperatorRange` | 74 | Hilbert-Space Operator Ranges and Contraction Defect Ranges |
| `PolynomialDensity` | 25 | Polynomial Containment, Density, and Coefficient Formula in de Branges–Rovnyak Spaces |
| `PythagoreanSmirnov` | 23 | Pythagorean Pairs and the Smirnov Class Bijection |
| `RationalRange` | 4 | Boundary-Zero Range Characterization of Rational de Branges–Rovnyak Spaces |
| `RationalSymbol` | 29 | Rational Schur Symbols and Fejér–Riesz Pythagorean Pairs |
| `SarasonPair` | 57 | Sarason Pair Space, Cauchy–Szegő Kernel Totality, and Shift Perturbation |
| `SmirnovClass` | 40 | Smirnov Class $N^+(\mathbb{D})$ and the Smirnov Maximum Principle |

### Angular Derivatives of Schur Functions and Rational Boundary Points

`PaperLib.Analysis.DeBrangesRovnyak.AngularDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/AngularDerivative.lean) · 13 public theorems · 1 definitions · 510 lines

Nontangential Stolz angles on `Circle` (reusing `PaperLib.Complex.stolzAngle` from `PaperLib.Analysis.CoronaCauchyBeltrami.FrostmanBlaschke.Frostman`), angular differentiability for bounded holomorphic functions in `Complex.HInftyBanachAlg (Metric.ball (0 : ℂ) 1)`, radial Carathéodory difference-quotient asymptotics with Julia–Carathéodory strict positivity in the non-extreme regime, boundary-value characterization for rational Schur functions, and invariance of angular derivative sets under equality of the Poincaré (hyperbolic) derivative.

**Main declarations**

- Stolz angles & angular derivative: `Complex.stolzAngle_subset_ball`, `Complex.mul_mem_stolzAngle`, `Complex.stolzAngle_nhdsWithin_neBot`, `Complex.HasAngularDerivativeAt`, `Complex.hasAngularDerivativeAt_def`, `Complex.hasAngularDerivativeAt_iff`.
- Radial asymptotics & Julia–Carathéodory positivity: `Complex.HasAngularDerivativeAt.tendsto_radial`, `Complex.HasAngularDerivativeAt.tendsto_caratheodoryQuotient`, `Complex.HasAngularDerivativeAt.pos_re_of_not_mem_extremePoints`.
- Rational Schur functions: `Complex.IsRationalHInfty.hasAngularDerivativeAt_iff`, `Complex.IsRationalHInfty.exists_coprime_hasAngularDerivativeAt_iff`, `Complex.IsRationalHInfty.angularDerivativePoints_eq_of_hyperbolicDeriv_eq`.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Sarason 1988](https://doi.org/10.1080/17476938808814282), *Angular derivatives via hilbert space*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### de Branges–Rovnyak Spaces, Reproducing Kernels, and Backward Shifts

`PaperLib.Analysis.DeBrangesRovnyak.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/Basic.lean) · 81 public theorems · 11 definitions · 990 lines

Flags: 1 formalization caveat

Constructs the de Branges–Rovnyak Hilbert space $\mathcal{H}(b) = \mathcal{M}((I - T_b T_b^*)^{1/2})$ associated with $b \in H^\infty_b(B(0, 1))$, its contractive inclusion into `TauCeti.HardySpace`, reproducing kernels $k_\omega^b$, fundamental backward-shift defect identity, contractive backward shift $X_b = S^*|_{\mathcal{H}(b)}$, difference-quotient operators $Q_\omega$, isometric identification with $(\Theta H^2)^\perp$ for inner symbols $\Theta$, and the point-spectrum and Cowen–Douglas non-membership theorems for extreme symbols in $H^\infty_1$.

**Main declarations**

- `DeBrangesRovnyak.defectOp`, `DeBrangesRovnyak.DeBrangesRovnyakSpace`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.toHardy`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.diskFunction`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.reproducingKernel`: Toeplitz defect operator $I - T_b T_b^*$, operator-range Hilbert space $\mathcal{H}(b)$, contractive ambient inclusion, holomorphic disk evaluation, and reproducing kernels $k_\omega^b$.
- `DeBrangesRovnyak.symbolHardy`, `DeBrangesRovnyak.shiftedSymbolHardy`, `DeBrangesRovnyak.adjoint_analyticToeplitz_comp_hardyShift`, `DeBrangesRovnyak.hardyBackwardShift_comp_defectOp_comp_hardyShift`, `DeBrangesRovnyak.shiftedSymbolHardy_mem_range`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.shiftedSymbolVec`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.backwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.diffQuotient`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.mul_sub_diskFunction_diffQuotient`: fundamental backward-shift defect identity, $S^* b \in \mathcal{H}(b)$, contractive backward shift $X_b$, and difference quotients $Q_\omega$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.innerModelSpaceEquiv`, `DeBrangesRovnyak.ker_hardyBackwardShift_sub_smul_of_one_le`, `DeBrangesRovnyak.ker_hardyBackwardShift_sub_smul_of_lt_one`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.not_isCowenDouglas_backwardShift_of_mem_extremePoints`: inner model-space isometry $\mathcal{H}(b) \simeq_{\mathbb{C}} (b H^2)^\perp$, eigenspaces of $S^*$ and $X_b$, extreme-symbol point spectrum, and non-membership of $X_b$ in $B_n(\Omega)$.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Ball & Cohen 1991](https://doi.org/10.1007/978-3-0348-5672-0_5), *De Branges-Rovnyak Operator Models and Systems Theory: A Survey*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*


### Boundary Bridge, Extreme Schur Symbols, Pythagorean Pairs, and Szegő Density

`PaperLib.Analysis.DeBrangesRovnyak.ExtremeSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/ExtremeSymbol.lean) · 50 public theorems · 17 definitions · 1,493 lines

Flags: 2 formalization caveats

Isometric boundary bridge $H^\infty_b(B(0, 1)) \simeq_{\mathbb{C}} H^\infty(\mathbb{T})$, analytic Toeplitz operators on `TauCeti.HardySpace`, radial-supremum $H^2$ norm, Boyd / de Leeuw–Rudin extreme points of $H^\infty_1$, Pythagorean pairs, Helson–Lowdenslager Szegő density, and non-extremality of rational non-inner Schur functions.

**Main declarations**

- Boundary bridge & Toeplitz: `Complex.evalHInftyDisc`, `Complex.hInftyBoundaryEquiv`, `DeBrangesRovnyak.analyticToeplitz`, `TauCeti.HardySpace.norm_eq_iSup_sqrt_integral`.
- Extreme points of $H^\infty_1$: `Complex.boundaryDefectNegLogIntegral`, `Complex.mem_extremePoints_closedBall_hInfty_iff`, `Complex.IsInnerElement.mem_extremePoints_closedBall`, `Complex.not_mem_extremePoints_closedBall_of_norm_lt_one`, `Complex.norm_evalHInftyDisc_lt_one_of_not_mem_extremePoints`.
- Pythagorean mates, Szegő density, rational symbols: `Complex.IsPythagoreanPair`, `Complex.existsUnique_isPythagoreanPair`, `Complex.pythagoreanMate`, `Complex.not_mem_extremePoints_of_eval_le_defect`, `Complex.IsRationalHInfty`, `Complex.IsRationalHInfty.not_mem_extremePoints_of_not_isInnerElement`.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [de Leeuw & Rudin 1958](https://doi.org/10.2140/pjm.1958.8.467), *Extreme points and extremum problems in H1*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### Sarason Pair Isometry, Non-Extreme Forward Shift, and Fredholm Index

`PaperLib.Analysis.DeBrangesRovnyak.NonExtremeModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/NonExtremeModel.lean) · 38 public theorems · 7 definitions · 841 lines

Identifies Sarason's two-component pair space $\mathcal{G}_{a, b}$ isometrically with the de Branges–Rovnyak space $\mathcal{H}(b)$ for every Pythagorean pair $(a, b)$ via the Kolmogorov reproducing-kernel feature isomorphism (`InnerProductSpace.IsNormCompatible.featureEquiv`), constructs the Cauchy–Szegő kernels $k_w$, symbol vector $b$, and bounded forward shift $S_b$ on $\mathcal{H}(b)$ for non-extreme Schur symbols $b \in H^\infty_1$, proves the rank-one adjoint perturbation formula $X_b^\dagger = S_b - b \otimes (S^* b)^*$, and establishes Fredholmness of $S_b - \omega I$ with index $-1$ and range $(\mathbb{C} k_\omega^b)^\perp$ for $\omega \in B(0, 1)$.

**Main declarations**

- `DeBrangesRovnyak.sarasonPairEquiv`, `DeBrangesRovnyak.sarasonPairEquiv_reproducingKernel`, `DeBrangesRovnyak.toHardy_comp_sarasonPairEquiv`, `DeBrangesRovnyak.sarasonPairEquiv_comp_sarasonBackwardShift`: linear isometric equivalence $\mathcal{G}_{a, b} \simeq_{\mathbb{C}} \mathcal{H}(b)$ matching reproducing kernels and intertwining $\pi_1$ with $\iota_b$ and $X$ with $X_b$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.cauchyKernel`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.toHardy_cauchyKernel`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.norm_cauchyKernel_sq`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.backwardShift_cauchyKernel`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.ker_backwardShift_sub_conj_smul`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.topologicalClosure_span_cauchyKernel`: Cauchy–Szegő kernels in non-extreme $\mathcal{H}(b)$, norm formula, $X_b$-eigenspaces, and totality.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.symbolVec`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.toHardy_symbolVec`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.sarasonPairEquiv_shiftedSymbolPair`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.forwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.toHardy_comp_forwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.backwardShift_comp_forwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.adjoint_backwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.ker_adjoint_backwardShift_sub_smul_eq_bot`: symbol vector $b \in \mathcal{H}(b)$, bounded forward shift $S_b$, rank-one adjoint perturbation formula, and empty point spectrum of $X_b^\dagger$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.ker_forwardShift_sub_smul_eq_bot`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.range_forwardShift_sub_smul_eq_orthogonal`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.ker_adjoint_forwardShift_sub_conj_smul`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.isFredholm_forwardShift_sub_smul`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.index_forwardShift_sub_smul`: Fredholmness of $S_b - \omega I$ on $B(0, 1)$ with index $-1$ and range $(\mathbb{C} k_\omega^b)^\perp$.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Ball & Cohen 1991](https://doi.org/10.1007/978-3-0348-5672-0_5), *De Branges-Rovnyak Operator Models and Systems Theory: A Survey*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### Cowen–Douglas Membership, Curvatures, and Unitary Rigidity in Non-Extreme $\mathcal{H}(b)$

`PaperLib.Analysis.DeBrangesRovnyak.NonExtremeShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/NonExtremeShift.lean) · 6 public theorems · 4 definitions · 722 lines

Establishes Cowen–Douglas $B_1(B(0, 1))$ membership for both the backward shift $X_b$ and the adjoint forward shift $S_b^\dagger$ on $\mathcal{H}(b)$ whenever $b \in H^\infty_1$ is non-extreme, computes their explicit rank-one Cowen–Douglas curvatures on $B(0, 1)$, and deduces their unitary classification via the rank-one Cowen–Douglas rigidity theorem.

**Main declarations**

- `DeBrangesRovnyak.DeBrangesRovnyakSpace.isCowenDouglas_backwardShift_of_not_mem_extremePoints`: membership $(X_b) \in B_1(B(0, 1))$ for non-extreme $b \in H^\infty_1$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.isCowenDouglas_adjoint_forwardShift`: membership $(S_b^\dagger) \in B_1(B(0, 1))$ for non-extreme $b \in H^\infty_1$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.cowenDouglasCurvature_backwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.areUnitarilyEquivalent_backwardShift_iff`: explicit curvature $\mathcal{K}_{X_b}(\omega) = -(1 - |\omega|^2)^{-2} - |a(\overline{\omega}) b'(\overline{\omega}) - b(\overline{\omega}) a'(\overline{\omega})|^2 / (|a(\overline{\omega})|^2 + |b(\overline{\omega})|^2)^2$ and unitary equivalence criterion for $X_b$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.cowenDouglasCurvature_adjoint_forwardShift`, `DeBrangesRovnyak.DeBrangesRovnyakSpace.areUnitarilyEquivalent_forwardShift_iff`: explicit curvature $\mathcal{K}_{S_b^\dagger}(\omega) = |b'(\overline{\omega})|^2 / (1 - |b(\overline{\omega})|^2)^2 - (1 - |\omega|^2)^{-2}$ and unitary equivalence criterion for $S_b$.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Cowen & Douglas 1978](https://doi.org/10.1007/bf02545748), *Complex geometry and operator theory*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*


### Hilbert-Space Operator Ranges and Contraction Defect Ranges

`PaperLib.Analysis.DeBrangesRovnyak.OperatorRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/OperatorRange.lean) · 74 public theorems · 8 definitions · 907 lines

Given a bounded linear operator `A : E →L[𝕜] F` between Hilbert spaces over `𝕜` (`[RCLike 𝕜]`), its *operator range* $\mathcal{M}(A) = \mathrm{ran}(A)$ (`PaperLib.ContinuousLinearMap.OperatorRange A`) is the algebraic range of `A` equipped with the Hilbert-space norm and inner product pulled back from the orthogonal complement $(\ker A)^\perp$ along the restricted bijection `PaperLib.ContinuousLinearMap.OperatorRange.quotEquiv A : ↥((A.ker)ᗮ) ≃ₗᵢ[𝕜] OperatorRange A`. Unlike the ambient subspace topology inherited from `F`, `OperatorRange A` is always a complete Hilbert space even when $\mathrm{ran}(A)$ is not closed in `F`, and the ambient inclusion `PaperLib.ContinuousLinearMap.OperatorRange.inclusionCLM A : OperatorRange A →L[𝕜] F` has operator norm at most `‖A‖` (so it is contractive whenever `‖A‖ ≤ 1`) with adjoint satisfying `((inclusionCLM A)† y).val = (A ∘L A†) y`.

**Main declarations**

- `PaperLib.ContinuousLinearMap.OperatorRange`: the operator range $\mathcal{M}(A)$ of `A : E →L[𝕜] F`, equipped with `AddCommGroup`, `Module 𝕜`, `NormedAddCommGroup`, `InnerProductSpace 𝕜`, and `CompleteSpace`.
- `PaperLib.ContinuousLinearMap.OperatorRange.preimageOrth`, `PaperLib.ContinuousLinearMap.OperatorRange.preimageOrthLinear`, `PaperLib.ContinuousLinearMap.OperatorRange.quotEquiv`, `PaperLib.ContinuousLinearMap.OperatorRange.ofApply`: minimal-norm preimage in `(A.ker)ᗮ`, canonical linear isometric equivalence `↥((A.ker)ᗮ) ≃ₗᵢ[𝕜] OperatorRange A`, and canonical range surjection `E → OperatorRange A`.
- `PaperLib.ContinuousLinearMap.OperatorRange.inclusionCLM`, `PaperLib.ContinuousLinearMap.OperatorRange.opNorm_inclusionCLM_le`, `PaperLib.ContinuousLinearMap.OperatorRange.norm_val_le_of_opNorm_le_one`, `PaperLib.ContinuousLinearMap.OperatorRange.adjoint_inclusionCLM_eq_ofApply`, `PaperLib.ContinuousLinearMap.OperatorRange.val_adjoint_inclusionCLM`: bounded ambient inclusion and its Hilbert-space adjoint.
- `PaperLib.ContinuousLinearMap.OperatorRange.liftEnd`, `PaperLib.ContinuousLinearMap.OperatorRange.val_liftEnd`, `PaperLib.ContinuousLinearMap.OperatorRange.inclusionCLM_comp_liftEnd`, `PaperLib.ContinuousLinearMap.OperatorRange.opNorm_liftEnd_le`: bounded endomorphism lifting on $\mathcal{M}(A)$ under Loewner majorization.
- `PaperLib.ContinuousLinearMap.sqrt_comp_adjoint_sqrt`, `PaperLib.ContinuousLinearMap.opNorm_sqrt_le_one`, `PaperLib.ContinuousLinearMap.one_sub_comp_adjoint_nonneg`, `PaperLib.ContinuousLinearMap.one_sub_comp_adjoint_le_one`, `PaperLib.ContinuousLinearMap.one_sub_adjoint_comp_nonneg`, `PaperLib.ContinuousLinearMap.one_sub_adjoint_comp_le_one`, `PaperLib.ContinuousLinearMap.adjoint_comp_sqrt_one_sub_comp_adjoint`, `PaperLib.ContinuousLinearMap.sqrt_one_sub_comp_adjoint_comp`, `PaperLib.ContinuousLinearMap.norm_sqrt_one_sub_add_apply_sq`, `PaperLib.ContinuousLinearMap.norm_sqrt_one_sub_add_apply_sq_sub_le`, `PaperLib.ContinuousLinearMap.exists_inner_sq_le_defect_of_map_mem_range_sqrt`: positive square-root ranges, contraction defect intertwining, and the de Branges–Rovnyak variational inequality.
- `PaperLib.ContinuousLinearMap.OperatorRange.instSubsingletonZero`, `PaperLib.ContinuousLinearMap.OperatorRange.equivOne`, `PaperLib.ContinuousLinearMap.not_surjective_inclusionCLM_invSuccDiagLp`, `PaperLib.ContinuousLinearMap.exists_norm_val_lt_norm_invSuccDiagLp`: degenerate, isometric, and strict non-closed infinite-dimensional operator-range witnesses.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Douglas 1966](https://doi.org/10.1090/s0002-9939-1966-0203464-1), *On Majorization, Factorization, and Range Inclusion of Operators on Hilbert Space*; [Fillmore & Williams 1971](https://doi.org/10.1016/s0001-8708(71)80006-3), *On operator ranges*


### Polynomial Containment, Density, and Coefficient Formula in de Branges–Rovnyak Spaces

`PaperLib.Analysis.DeBrangesRovnyak.PolynomialDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/PolynomialDensity.lean) · 25 public theorems · 13 definitions · 1,474 lines

Flags: 1 formalization caveat

Develops polynomial containment, polynomial density, monomial norm boundedness, and Taylor coefficient norm/inner-product formulas for non-extreme de Branges–Rovnyak spaces `DeBrangesRovnyak.DeBrangesRovnyakSpace b` associated with $b \in \overline{B}_{H^\infty}(0, 1)$.

**Main declarations**

- `DeBrangesRovnyak.DeBrangesRovnyakSpace.monomial`, `polynomialSubmodule`, `containsPolynomials_iff_not_mem_extremePoints`, `containsPolynomials_iff_integrable_log`: polynomial containment iff $b$ is non-extreme iff $\log(1 - |b^*|^2) \in L^1(\mathbb{T})$.
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.pythagoreanRatio`, `pythagoreanRatioCoeff`, `snd_sarasonPairEquiv_symm_monomial`, `norm_monomial_sq`, `topologicalClosure_polynomialSubmodule`, `dense_polynomialSubmodule`: Sarason mate of monomials, exact monomial norm formula $\|z^n\|_b^2 = 1 + \sum_{k=0}^n |\hat{\phi}(k)|^2$, and polynomial density.
- Monomial norm boundedness and inverse-defect integrability: `DeBrangesRovnyak.DeBrangesRovnyakSpace.bddAbove_norm_monomial_iff_summable_pythagoreanRatioCoeff` with `bddAbove_norm_monomial_iff_exists_hardySpace` and `exists_hardySpace_pythagoreanRatio_iff_integrable_inv` ($\phi = b/a \in H^2$ iff $(1 - |b^*|^2)^{-1} \in L^1(\mathbb{T})$).
- `DeBrangesRovnyak.DeBrangesRovnyakSpace.summable_conj_pythagoreanRatio_mul`, `tsum_conj_pythagoreanRatio_mul`, `mem_range_toHardy_iff_coeffFormula`, `norm_sq_eq_coeffFormula`, `inner_eq_coeffFormula`: Taylor coefficient membership, norm-squared, and inner-product formulas when $\phi = b/a \in H^2$.
- `DeBrangesRovnyak.exists_nonExtreme_pythagoreanRatio_eq`: converse symbol construction from any $\phi \in H^2$.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### Pythagorean Pairs and the Smirnov Class Bijection

`PaperLib.Analysis.DeBrangesRovnyak.PythagoreanSmirnov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/PythagoreanSmirnov.lean) · 23 public theorems · 2 definitions · 789 lines

Develops the canonical bijection between the Smirnov class $N^+(\mathbb{D})$ and Pythagorean pairs $(a, b)$ of bounded holomorphic functions via $\varphi = b / a$, together with outer factor cancellation, the boundary defect integrability criteria for $b/a \in H^p(\mathbb{D})$ and $a^{-1} \in H^p(\mathbb{D})$ ($0 < p \le \infty$, including $p = 1$ and $p = \infty$), Hardy-space quotients with outer denominators bounded below a.e. on $\mathbb{T}$, and outer unit truncation $\|u^*\| = \max(\|v^*\|, \varepsilon)$, all under standard Lean axioms.

**Main declarations**

- Outer cancellation and $H^p$ containment: `Complex.IsOuterElement.of_mul_left`, `Complex.IsOuterElement.of_mul_right`, `Complex.memDiskHardySpace_evalHInftyDisc`.
- Smirnov--Pythagorean bijection: `Complex.IsPythagoreanPair.isDiskSmirnov_div`, `Complex.IsPythagoreanPair.isDiskSmirnov_inv`, `Complex.existsUnique_pythagoreanPair_of_isDiskSmirnov`.
- Boundary defect integrability, $L^\infty$ boundedness, and outer-unit truncation: `Complex.MemDiskHardy`, `Complex.IsPythagoreanPair.memDiskHardySpace_inv_iff_defect_integrable`, `Complex.memDiskHardySpace_smirnov_iff_defect_integrable`, `Complex.memDiskHardySpace_smirnov_one_iff_defect_integrable`, `Complex.IsPythagoreanPair.isBoundedHolomorphicOn_inv_iff_defect_ae_le`, `Complex.IsPythagoreanPair.isBoundedHolomorphicOn_inv_iff_defect_memLp_top`, `Complex.isBoundedHolomorphicOn_smirnov_iff_defect_ae_le`, `Complex.isBoundedHolomorphicOn_smirnov_iff_defect_memLp_top`, `Complex.IsPythagoreanPair.memDiskHardy_inv_iff_defect_memLp`, `Complex.memDiskHardy_smirnov_iff_defect_memLp`, `Complex.IsOuterElement.memDiskHardySpace_div_of_ae_le_norm`, `Complex.IsPythagoreanPair.memDiskHardySpace_div_of_ae_le_norm`, `Complex.exists_isUnit_isOuterElement_ae_norm_eq_max`.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [de Leeuw & Rudin 1958](https://doi.org/10.2140/pjm.1958.8.467), *Extreme points and extremum problems in H1*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*


### Boundary-Zero Range Characterization of Rational de Branges–Rovnyak Spaces

`PaperLib.Analysis.DeBrangesRovnyak.RationalRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/RationalRange.lean) · 4 public theorems · 2 definitions · 576 lines

The Costara–Ransford boundary-zero range characterization of rational de Branges–Rovnyak spaces: for a rational Pythagorean pair $(a, b) = (q/r, p/r)$ where $q = \mathrm{prodPoly}(L) \cdot q_{\mathrm{ext}}$ with $L$ on the unit circle and $q_{\mathrm{ext}}, r$ nowhere vanishing on $\overline{B}(0, 1)$, $\mathrm{Ran}(\iota_b) = \mathrm{Ran}(T_{\mathrm{prodPoly}(L)}^\dagger) = \mathrm{prodPoly}(L)\,H^2(\mathbb{T}) + \mathbb{C}_{<\mathrm{length}(L)}[X]$.

**Main declarations**

- `DeBrangesRovnyak.range_adjoint_analyticToeplitz_prodPoly`: range of $T_{\mathrm{prodPoly}(L)}^\dagger$ equals $\mathrm{prodPoly}(L)\,H^2 + \mathbb{C}_{<\mathrm{length}(L)}[X]$.
- `DeBrangesRovnyak.mem_range_toHardy_iff_rational_roots_hardy`: $\mathrm{Ran}(\iota_b) = \mathrm{Ran}(T_{\mathrm{prodPoly}(L)}^\dagger)$.
- `DeBrangesRovnyak.mem_range_toHardy_iff_rational_roots`: Costara–Ransford characterization for explicit $(p, q, r, L)$.
- `DeBrangesRovnyak.exists_roots_mem_range_toHardy_of_isRationalHInfty`: existence of boundary roots $L$ for any rational non-inner Schur function $b$.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*


### Rational Schur Symbols and Fejér–Riesz Pythagorean Pairs

`PaperLib.Analysis.DeBrangesRovnyak.RationalSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/RationalSymbol.lean) · 29 public theorems · 6 definitions · 1,178 lines

Polynomial symbols `DeBrangesRovnyak.polyHInfty` in `Complex.HInftyBanachAlg (Metric.ball 0 1)`, boundary-root factorization of polynomials zero-free on the open unit disc, spectral realization of coprime rational quotients as rational Pythagorean pairs via the classical outer Fejér–Riesz theorem, and rationality equivalence across a Pythagorean pair.

**Main declarations**

- Polynomial symbols & units: `DeBrangesRovnyak.polyHInfty`, `DeBrangesRovnyak.evalHInftyDisc_polyHInfty`, `DeBrangesRovnyak.radialBoundaryValue_polyHInfty`, `DeBrangesRovnyak.isUnit_polyHInfty_of_ne_zero_closedBall`, `DeBrangesRovnyak.analyticToeplitz_polyHInfty`, `DeBrangesRovnyak.isOuterElement_polyHInfty_of_ne_zero_ball`.
- Boundary-root factorization & Fejér–Riesz Pythagorean pairs: `DeBrangesRovnyak.prodPoly`, `DeBrangesRovnyak.exists_prodPoly_mul_ne_zero_closedBall`, `DeBrangesRovnyak.exists_fejerRiesz_pythagoreanPair`, `DeBrangesRovnyak.exists_fejerRiesz_pythagoreanPair_of_ne_zero_ball`, `DeBrangesRovnyak.exists_fejerRiesz_triple_of_isRationalHInfty`, `DeBrangesRovnyak.isRationalHInfty_mate`, `DeBrangesRovnyak.isRationalHInfty_iff_mate_of_isOuterElement`, `DeBrangesRovnyak.isRationalHInfty_iff_quotient_rational`.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Costara & Ransford 2013](https://doi.org/10.1016/j.jfa.2013.08.015), *Which de Branges–Rovnyak spaces are Dirichlet spaces (and vice versa)?*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*


### Sarason Pair Space, Cauchy–Szegő Kernel Totality, and Shift Perturbation

`PaperLib.Analysis.DeBrangesRovnyak.SarasonPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/SarasonPair.lean) · 57 public theorems · 13 definitions · 974 lines

For bounded holomorphic disc symbols $a, b \in H^\infty_b(B(0, 1))$, Sarason's pair space $\mathcal{G}_{a, b} = \{(f, f^+) \in H^2(\mathbb{T}) \oplus_2 H^2(\mathbb{T}) : T_b^\dagger f + T_a^\dagger f^+ = 0\}$ is a closed Hilbert subspace of `WithLp 2 (HardySpace × HardySpace)`. When $(a, b)$ is a Pythagorean pair (`Complex.IsPythagoreanPair a b`), $\pi_1 : \mathcal{G}_{a, b} \to H^2(\mathbb{T})$ is injective, the reproducing kernel pairs $K_w = (k_w - \overline{b(w)}\,T_b k_w, -\overline{b(w)}\,T_a k_w)$ reproduce point evaluation at $w \in B(0, 1)$ with dense span, and $\mathcal{G}_{a, b}$ contains the symbol pair $(T_b e_0, T_a e_0 - a(0)^{-1} e_0)$, shifted symbol pair $(S^* T_b e_0, S^* T_a e_0)$, and Cauchy–Szegő kernel pairs $(k_w, -(\overline{b(w)}/\overline{a(w)}) k_w)$ with dense span. Moreover, $\mathcal{G}_{a, b}$ carries the contractive backward shift $X = S^* \oplus S^*$ and bounded forward shift $Y$ satisfying $X Y = I$, $X^\dagger = Y - (b, b^+) \otimes (S^* b, S^* a)^*$, and $\ker(X^\dagger - \mu I) = \bot$ for all $\mu \in \mathbb{C}$.

**Main declarations**

- Pair space & projections: `DeBrangesRovnyak.sarasonPairSubmodule`, `DeBrangesRovnyak.isClosed_sarasonPairSubmodule`, `DeBrangesRovnyak.mem_sarasonPairSubmodule_iff`, `DeBrangesRovnyak.SarasonPairSpace`, `DeBrangesRovnyak.SarasonPairSpace.fstCLM`, `DeBrangesRovnyak.SarasonPairSpace.sndCLM`, `DeBrangesRovnyak.SarasonPairSpace.injective_fstCLM`.
- Kernel & symbol pairs: `DeBrangesRovnyak.SarasonPairSpace.reproducingKernel`, `DeBrangesRovnyak.SarasonPairSpace.inner_reproducingKernel`, `DeBrangesRovnyak.SarasonPairSpace.inner_reproducingKernel_reproducingKernel`, `DeBrangesRovnyak.SarasonPairSpace.dense_span_reproducingKernel`, `DeBrangesRovnyak.SarasonPairSpace.symbolPair`, `DeBrangesRovnyak.SarasonPairSpace.shiftedSymbolPair`, `DeBrangesRovnyak.SarasonPairSpace.szegoPair`, `DeBrangesRovnyak.SarasonPairSpace.norm_szegoPair_sq`, `DeBrangesRovnyak.SarasonPairSpace.topologicalClosure_span_szegoPair`.
- Shifts & point spectra: `DeBrangesRovnyak.sarasonBackwardShift`, `DeBrangesRovnyak.sarasonForwardShift`, `DeBrangesRovnyak.sarasonBackwardShift_comp_sarasonForwardShift`, `DeBrangesRovnyak.adjoint_sarasonBackwardShift`, `DeBrangesRovnyak.ker_adjoint_sarasonBackwardShift_sub_smul_eq_bot`, `DeBrangesRovnyak.ker_sarasonBackwardShift_sub_conj_smul`, `DeBrangesRovnyak.ker_sarasonBackwardShift_sub_smul_eq_bot_of_one_le_norm`.

**Sources**: [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*; [Ball & Cohen 1991](https://doi.org/10.1007/978-3-0348-5672-0_5), *De Branges-Rovnyak Operator Models and Systems Theory: A Survey*


### Smirnov Class $N^+(\mathbb{D})$ and the Smirnov Maximum Principle

`PaperLib.Analysis.DeBrangesRovnyak.SmirnovClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DeBrangesRovnyak/SmirnovClass.lean) · 40 public theorems · 8 definitions · 1,425 lines

Flags: 1 formalization caveat

Formalizes the Smirnov class $N^+(\mathbb{D})$ on `Metric.ball (0 : ℂ) 1` over `Complex.HInftyBanachAlg` and `Complex.IsOuterElement`, its algebra closure, embeddings of $H^\infty(\mathbb{D})$, $H^2(\mathbb{D})$, $(1 - z)^s$, and $\log(1 - z)$, radial boundary limits, the Poisson--log pointwise upper bound and outer Poisson representation, the Smirnov Maximum Principle $N^+ \cap L^p(\mathbb{T}) \subset H^p(\mathbb{D})$ ($0 < p \le \infty$) with Fatou's isometric converse, and outer-quotient boundedness, all under standard Lean axioms.

**Main declarations**

- Outer closure and Smirnov class $N^+$: `Complex.IsOuterElement.mul`, `Complex.IsOuterElement.smul_circle`, `Complex.IsOuterElement.evalHInftyDisc_ne_zero`, `Complex.isOuterElement_one_sub_smul_hInftyCoord`, `Complex.IsDiskSmirnov`, `Complex.IsDiskSmirnov.of_hInfty`, `Complex.IsDiskSmirnov.of_hardySpace`, `Complex.IsDiskSmirnov.memDiskHardySpace_two`, `Complex.isDiskSmirnov_one_sub_cpow`, `Complex.isDiskSmirnov_log_one_sub`.
- Radial limits, Poisson--log bounds, and Smirnov Maximum Principle: `Complex.smirnovBoundaryValue`, `Complex.IsDiskSmirnov.aestronglyMeasurable_smirnovBoundaryValue`, `Complex.IsDiskSmirnov.ae_tendsto_smirnovBoundaryValue`, `Complex.IsDiskSmirnov.smirnovBoundaryValue_eq_div`, `Complex.IsDiskSmirnov.ae_ne_zero`, `Complex.IsOuterElement.norm_evalHInftyDisc_eq_exp`, `Complex.IsDiskSmirnov.norm_apply_le_exp_integral_poissonKernel_log`, `Complex.IsDiskSmirnov.norm_apply_le_of_ae_norm_smirnovBoundaryValue_le`, `Complex.IsDiskSmirnov.isBoundedHolomorphicOn_of_ae_norm_le`, `Complex.IsOuterElement.div_of_ae_norm_le`, `Complex.IsDiskSmirnov.memDiskHardySpace_of_integrable_rpow`, `Complex.IsDiskSmirnov.memDiskHardySpace_one_of_integrable`, `Complex.IsDiskSmirnov.integrable_rpow_smirnovBoundaryValue_of_memDiskHardySpace`, `Complex.IsDiskSmirnov.memDiskHardySpace_iff_integrable_rpow`.

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; [Garnett 1981](https://doi.org/10.1016/s0079-8169(08)x6067-2), *Bounded Analytic Functions*; [Fricain & Mashreghi 2016](https://doi.org/10.1017/cbo9781139226769), *The Theory of H(b) Spaces*; [de Leeuw & Rudin 1958](https://doi.org/10.2140/pjm.1958.8.467), *Extreme points and extremum problems in H1*; [Sarason 1997](https://doi.org/10.1090/s0002-9939-97-03896-3), *Local Dirichlet spaces as de Branges-Rovnyak spaces*


