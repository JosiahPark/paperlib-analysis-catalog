# Higher Order Elliptic

Area `PaperLib.Analysis.HigherOrderElliptic` of DeepMind's PaperLib: 26 modules, 421 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallBoundaryChart` | 2 | Local Boundary Parametrix Chart on the Unit Ball |
| `BallFlattening` | 36 | Complex Sobolev Change of Variables, Chain Rule, and Unit-Ball Boundary Flattening Charts |
| `BallInteriorChart` | 5 | Local Interior Parametrix Chart and Shared Localization Bounds on the Unit Ball |
| `BallParametrix` | 3 | Global Unit-Ball Dirichlet Parametrix Assembly and Shifted Resolvent |
| `BallPartition` | 12 | Partition of Unity, Neumann Resolvent Perturbation, and Cutoff Commutators |
| `ComplexSobolev` | 91 | Complex Sobolev Spaces, Zero-Trace Subspaces, and Local Regularity Classes |
| `ComplexSobolevCalculus` | 23 | Multi-Index Weak Derivatives, Cutoff Leibniz Formula, and Local Weak Derivatives |
| `EllipticOperator` | 18 | Higher-Order Elliptic Symbols, Dirichlet Realizations, and Local Integration by Parts |
| `HalfSpaceBounds` | 1 | Uniform Half-Space `L^p` Derivative Estimates for the Poisson Boundary Corrector |
| `HalfSpaceCorrector` | 18 | Half-Space Poisson Boundary Corrector: Smoothness, PDE, and Boundary Traces |
| `HalfSpaceDuality` | 2 | Symmetric Integration-by-Parts Duality on the Dirichlet Domain |
| `HalfSpaceFactor` | 9 | Smooth Spectral Factorization and Dual Biorthogonal Polynomials on the Half-Space |
| `HalfSpaceHardy` | 14 | Half-Space Hardy–Hilbert Bound and Vanishing-Trace Cutoff |
| `HalfSpaceResolvent` | 3 | Half-Space Constant-Coefficient Dirichlet Resolvent |
| `HalfSpaceSlice` | 4 | Tangential Slice Trace Sources and Poisson Multiplier `L^p` Bounds |
| `HalfSpaceSymbol` | 28 | Complexified Half-Space Elliptic Symbol Polynomial and Contour Root Count |
| `InteriorCommutator` | 4 | Local Weak Leibniz Integration by Parts, Sobolev Gluing, and Coefficient Freezing |
| `InteriorRegularity` | 3 | Interior `L^p` Elliptic Regularity for Higher-Order Strongly Elliptic Operators |
| `LpRegularity` | 13 | Higher-Order Elliptic `L^p` Resolvent, Interior Regularity, and Sharpness |
| `MultiIndexDeriv` | 43 | Multi-Index Finsets and Classical Coordinate Partial Derivatives |
| `PoissonKernel` | 27 | Scaled Half-Space Poisson Kernel Symbols, Elliptic ODE, and Decay |
| `PoissonMultiplier` | 3 | Half-Space Poisson Trace Multipliers and Uniform Mihlin Bounds |
| `SobolevEmbeddings` | 11 | Complex Sobolev Exponent Monotonicity, Ball Embeddings, and Local Morrey Regularity |
| `WholeSpaceDuality` | 12 | Whole-Space Variable-Coefficient Elliptic Isomorphism and Uniqueness by Duality |
| `WholeSpaceMihlin` | 35 | Whole-Space Mihlin–Hörmander Multipliers and Constant-Coefficient Elliptic Resolvents |
| `WholeSpacePerturbation` | 1 | Whole-Space Variable-Coefficient `W^{k + 1, r}` Distributional Regularity Upgrade |

### Local Boundary Parametrix Chart on the Unit Ball

`PaperLib.Analysis.HigherOrderElliptic.BallBoundaryChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/BallBoundaryChart.lean) · 2 public theorems · 3 definitions · 1,450 lines

This module flattens a neighborhood of any boundary point `p₀` (`‖p₀‖ = 1`) of the unit ball `Metric.ball 0 1 ⊆ ℝ^{d+1}` onto the upper half-space `halfSpaceOpen d`, perturbs a supplied constant-coefficient half-space Dirichlet resolvent to the pushed-forward variable-coefficient operator on a small oscillation ball, and pulls the resulting resolvent back to the unit ball:

1. `upperHalfSpace_eq_halfSpaceOpen`: identification of the two upper half-space `Opens` carriers.
2. `exists_boundaryChart_parametrix_and_apriori`: around every boundary point `p₀` with `‖p₀‖ = 1`, produces an open neighborhood `W ∋ p₀` on which any smooth cutoff pair `(η, χ)` yields a local right parametrix into `dirichletDomainSubmodule` with `O(μ⁻¹)` remainder and a chart-wise `μ`-weighted a priori Sobolev estimate.

**Public declarations** (extracted from source; the module docstring lists none)

`upperHalfSpace_eq_halfSpaceOpen`, `exists_boundaryChart_parametrix_and_apriori`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for local boundary parametrix coordinate charts on the Euclidean unit ball. (2 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*


### Complex Sobolev Change of Variables, Chain Rule, and Unit-Ball Boundary Flattening Charts

`PaperLib.Analysis.HigherOrderElliptic.BallFlattening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/BallFlattening.lean) · 36 public theorems · 11 definitions · 1,495 lines

This module develops four ingredients for higher-order elliptic boundary value problems on balls in `EuclideanSpace ℝ (Fin N)`: (1) `complexWkpCompL` / `complexWkpCompLEquiv`, diffeomorphism invariance of `complexWkp0Submodule` / `dirichletDomainSubmodule`, and extension by zero; (2) the inductive higher-order chain rule (`chainRuleCoeff`, `weakMultiDeriv_complexWkpCompL_ae`), adjoint symbol law, and operator pushforward `pushedEllipticCoeffs`; (3) affine reduction `browder_dirichlet_ball_resolvent_of_unitBall`; and (4) `C^∞` volume-preserving unit-ball boundary flattening charts `BallBoundaryChart` and `exists_ballBoundaryChart`. All results are proved unconditionally under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`complexWkpCompL`, `re_complexWkpCompL`, `im_complexWkpCompL`, `toLp_complexWkpCompL_ae`, `complexWkpCompL_eq_iff`, `lowerOrderLe_complexWkpCompL`, `complexWkpCompLEquiv`, `complexWkpCompLEquiv_apply`, `complexWkpCompLEquiv_symm_apply`, `complexWkpCompL_mem_complexWkp0Submodule`, `complexWkpCompL_mem_dirichletDomainSubmodule`, `exists_complexWkp_toLp_ae_eq_indicator_of_isClosed`, `exists_mem_complexWkp0Submodule_toLp_ae_eq_indicator_le`, `mem_dirichletDomainSubmodule_of_toLp_ae_eq_indicator_le`, `exists_mem_dirichletDomainSubmodule_toLp_ae_eq_indicator_mul`, `weakMultiDeriv_ae_eq_indicator_of_isClosed`, `chainRuleListCoeff`, `chainRuleCoeff`, `chainRuleCoeff_def`, `chainRuleCoeff_zero`, `chainRuleCoeff_eq_zero_of_lt`, `contDiffOn_chainRuleCoeff_of_le`, `contDiffOn_chainRuleCoeff`, `exists_bound_chainRuleCoeff`, `memLp_top_chainRuleCoeff`, `sum_chainRuleCoeff_mul_monomialSymbol_eq`, `coordMultiDeriv_comp`, `weakMultiDeriv_complexWkpCompL_ae`, `pushedEllipticCoeffs`, `pushedEllipticCoeffs_def`, `pushedEllipticCoeffs_apply`, `pushedEllipticCoeffs_top_eq`, `principalSymbol_pushedEllipticCoeffs`, `memLp_top_pushedEllipticCoeffs`, `continuousOn_pushedEllipticCoeffs_top`, `isStronglyEllipticOn_pushedEllipticCoeffs`, `isStronglyEllipticOn_pushedEllipticCoeffs_of_isChangeOfVariables`, `ellipticOpLpL_complexWkpCompL_ae`, `browder_dirichlet_ball_resolvent_of_unitBall`, `upperHalfSpace` …

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex Sobolev change of variables and unit-ball boundary flattening charts. (36 declarations; Agmon, Douglis & Nirenberg 1959; Gilbarg & Trudinger 2001)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Local Interior Parametrix Chart and Shared Localization Bounds on the Unit Ball

`PaperLib.Analysis.HigherOrderElliptic.BallInteriorChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/BallInteriorChart.lean) · 5 public theorems · 1 definitions · 897 lines

This module provides shared scale-weighted localization bounds for higher-order elliptic operators together with the interior local chart theorem on the unit ball:

1. `weighted_sum_complexWkpCompL_le`: scale-weighted Sobolev chain-rule estimate `∑ μ^{2m - |β|} ‖D^β (v ∘ Φ)‖ ≤ C ∑ μ^{2m - |γ|} ‖D^γ v‖` for `μ ≥ 1`.
2. `norm_shifted_ellipticOpLpL_eq_of_support_subset`: equality of weak-derivative and shifted elliptic operator `L^p` norms under extension by zero across a support-contained open set where two coefficient families agree.
3. `norm_shifted_ellipticOpLpL_cutoff_le`: scale-weighted commutator bound for `(L_a + μ^{2m}) (η u)`.
4. `exists_interiorChart_parametrix_and_apriori`: around every interior point `x₀ ∈ Metric.ball 0 1`, produces an open neighborhood `W ⊆ Metric.ball 0 1` on which any smooth cutoff pair `(η, χ)` yields a local right parametrix with `O(μ⁻¹)` remainder and a chart-wise `μ`-weighted a priori Sobolev estimate.

**Public declarations** (extracted from source; the module docstring lists none)

`memLp_top_piecewise_const`, `weighted_sum_complexWkpCompL_le`, `norm_shifted_ellipticOpLpL_eq_of_support_subset`, `norm_shifted_ellipticOpLpL_cutoff_le`, `exists_interiorChart_parametrix_and_apriori`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for local interior parametrix charts and localization bounds on the unit ball. (5 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*


### Global Unit-Ball Dirichlet Parametrix Assembly and Shifted Resolvent

`PaperLib.Analysis.HigherOrderElliptic.BallParametrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/BallParametrix.lean) · 3 public theorems · 3 definitions · 957 lines

This module assembles the local interior and boundary parametrix charts on the unit ball `B = Metric.ball 0 1 ⊂ ℝ^{d+1}` via a finite `C^∞` partition of unity with dominating cutoffs to construct the global shifted Dirichlet resolvent `(L_a + ζ I)⁻¹` and global `μ`-weighted Sobolev a priori estimate on `W^{2m,p}(B) ∩ W_0^{m,p}(B)`:

1. `unitBall_dirichlet_resolvent_with_apriori_of_halfSpace`: produces `μ₀ ≥ 1` and `C ≥ 0` such that for all `μ ≥ μ₀`, the shifted operator `L_a + μ^{2m} I` admits a bounded two-sided Dirichlet resolvent `R : L^p(B) →L[ℂ] W^{2m,p}(B) ∩ W_0^{m,p}(B)` together with the global `μ`-weighted a priori Sobolev bound.
2. `unitBall_dirichlet_resolvent_of_halfSpace`: concludes existence of `ζ₀ > 0` such that `L_a + ζ I` admits a bounded two-sided Dirichlet resolvent on the unit ball for all `ζ ≥ ζ₀`.
3. `ball_dirichlet_resolvent_of_halfSpace`: extends the shifted Dirichlet resolvent to an arbitrary open ball `Metric.ball x₀ r` (`r > 0`) by affine scaling.

**Public declarations** (extracted from source; the module docstring lists none)

`unitBall_dirichlet_resolvent_with_apriori_of_halfSpace`, `unitBall_dirichlet_resolvent_of_halfSpace`, `ball_dirichlet_resolvent_of_halfSpace`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for global unit-ball Dirichlet parametrix assembly and shifted resolvent construction. (3 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*


### Partition of Unity, Neumann Resolvent Perturbation, and Cutoff Commutators

`PaperLib.Analysis.HigherOrderElliptic.BallPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/BallPartition.lean) · 12 public theorems · 5 definitions · 1,035 lines

This module develops the functional-analytic and cutoff-localization tools used in the local-to-global Dirichlet resolvent assembly for higher-order strongly elliptic operators on the unit ball:

1. Neumann-series inversion (`exists_twoSidedInv_one_add`) and small-oscillation variable-coefficient perturbation of a scale-invariant constant-coefficient resolvent on an arbitrary open set and closed Sobolev domain (`variable_coeff_resolvent_of_const_resolvent`).
2. Bounded smooth cutoff multiplication operators on `L^p`, `dirichletDomainSubmodule`, and interior `W^{2m,p}` (`mulCutoffLpL`, `exists_mulCutoffDirichletL`, `exists_mulCutoffInteriorL`), change-of-variables composition on complex `L^p` (`compLpComplex`), and the bounded commutator operator `ellipticCommutatorL` with scale-weighted derivative estimate `norm_ellipticCommutatorL_le`.
3. Finite `C^∞` partitions of unity with dominating smooth cutoffs subordinate to an open cover of a compact subset of a finite-dimensional real normed space (`exists_smooth_partition_of_unity_compact`), and extension of strong ellipticity from the open unit ball to the closed unit ball (`isStronglyEllipticOn_closedBall_of_ball`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_twoSidedInv_one_add`, `variable_coeff_resolvent_of_const_resolvent`, `mulCutoffLpL`, `coeFn_mulCutoffLpL_ae`, `mulCutoffLpL_zero`, `exists_mulCutoffDirichletL`, `exists_mulCutoffInteriorL`, `compLpComplex`, `compLpComplex_ae`, `ellipticCommutatorL`, `ellipticOpLpL_cutoff_eq_add_commutator`, `ellipticCommutatorL_zero_cutoff`, `norm_ellipticCommutatorL_le`, `exists_smooth_partition_of_unity_compact`, `isStronglyEllipticOn_closedBall_of_ball`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for unit-ball partitions of unity, Neumann perturbation, and cutoff commutators. (12 declarations; Agmon, Douglis & Nirenberg 1959; Palatucci & Pisante 2013)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Complex Sobolev Spaces, Zero-Trace Subspaces, and Local Regularity Classes

`PaperLib.Analysis.HigherOrderElliptic.ComplexSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/ComplexSobolev.lean) · 91 public theorems · 31 definitions · 1,428 lines

This module constructs the complex Sobolev space `ComplexWkp μ Ω p k` as the Taylor-normed complexification `TauCeti.Complexification (TauCeti.Wkp μ Ω p k)`, defines the zero-boundary subspace `ComplexWkp0` and higher-order zero Dirichlet trace predicate `HasZeroDirichletTraceM`, defines local Lebesgue/Sobolev/Hölder regularity classes `MemComplexLpLoc`, `MemComplexWkpLoc`, and `MemComplexCkHolderLoc`, and builds directional and coordinate-list weak derivative operators `weakLineDerivWkpL` and `weakCoordDerivWkpAddL`.

**Main declarations**

- `HigherOrderElliptic.ComplexWkp`, `HigherOrderElliptic.ComplexWkp.toLp`, `HigherOrderElliptic.ComplexWkp.equivWithLp2`, `HigherOrderElliptic.ComplexWkp.lowerOrderL`, `HigherOrderElliptic.ComplexWkp.lowerOrderLeL`, `HigherOrderElliptic.ComplexWkp.restrictL`, `HigherOrderElliptic.ComplexWkp.ofTestFunction`, `HigherOrderElliptic.ComplexWkp.ofComplexTestFunction`.
- `HigherOrderElliptic.complexWkp0Submodule`, `HigherOrderElliptic.ComplexWkp0`, `HigherOrderElliptic.HasZeroDirichletTraceM`.
- `HigherOrderElliptic.IsCompactlyContained`, `HigherOrderElliptic.MemComplexLpLoc`, `HigherOrderElliptic.MemComplexWkpLoc`, `HigherOrderElliptic.MemComplexCkHolderLoc`, `HigherOrderElliptic.memComplexLpLoc_iff_forall_ball`, `HigherOrderElliptic.memComplexWkpLoc_iff_forall_ball`, `HigherOrderElliptic.memComplexCkHolderLoc_iff_isCompactlyContained`.
- `HigherOrderElliptic.weakLineDerivWkpL`, `HigherOrderElliptic.weakCoordDerivWkpAddL`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex Taylor-normed Sobolev spaces, zero-trace subspaces, and local regularity classes. (91 declarations; Agmon 2010; Palatucci & Pisante 2013)

**Sources**: [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Multi-Index Weak Derivatives, Cutoff Leibniz Formula, and Local Weak Derivatives

`PaperLib.Analysis.HigherOrderElliptic.ComplexSobolevCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/ComplexSobolevCalculus.lean) · 23 public theorems · 4 definitions · 1,347 lines

This module constructs multi-index weak partial derivatives `weakMultiDerivWkpL`, `weakMultiDerivL`, and `weakMultiDeriv` on `ComplexWkp μ Ω p k`, establishes distributional integration by parts `weakMultiDeriv_ibp`, proves the multi-index weak Leibniz formula for smooth compactly supported cutoffs (`exists_mem_complexWkp0Submodule_toLp_ae_eq_mul`, `weakMultiDeriv_cutoff_ae_eq`), and constructs glued local weak multi-index derivatives `localWeakMultiDeriv` on `MemComplexWkpLoc`.

**Main declarations**

- `HigherOrderElliptic.weakMultiDerivWkpL`, `HigherOrderElliptic.weakMultiDerivL`, `HigherOrderElliptic.weakMultiDeriv`, `HigherOrderElliptic.weakMultiDeriv_add_index`, `HigherOrderElliptic.weakMultiDeriv_contDiff_compat`, `HigherOrderElliptic.weakMultiDeriv_ibp`.
- `HigherOrderElliptic.exists_mem_complexWkp0Submodule_toLp_ae_eq_mul`, `HigherOrderElliptic.weakMultiDeriv_cutoff_ae_eq`, `HigherOrderElliptic.weakMultiDeriv_cutoff_split_ae_eq`.
- `HigherOrderElliptic.localWeakMultiDeriv`, `HigherOrderElliptic.localWeakMultiDeriv_ae_eq`, `HigherOrderElliptic.localWeakMultiDeriv_contDiff_compat`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for multi-index weak derivatives, cutoff Leibniz rules, and local weak calculus. (23 declarations; Agmon 2010; Palatucci & Pisante 2013)

**Sources**: [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Higher-Order Elliptic Symbols, Dirichlet Realizations, and Local Integration by Parts

`PaperLib.Analysis.HigherOrderElliptic.EllipticOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/EllipticOperator.lean) · 18 public theorems · 5 definitions · 729 lines

This module develops the symbol calculus, bounded `L^p` operator realizations, Dirichlet realization domains, and compactly supported `C^{|α|}` local weak integration by parts for higher-order linear differential operators of order `2m` on open subsets of `EuclideanSpace ℝ (Fin N)`. Everything is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.monomialSymbol`, `HigherOrderElliptic.sum_multinomial_monomialSymbol_two_smul`, `HigherOrderElliptic.principalSymbol`, `HigherOrderElliptic.IsStronglyEllipticOn`: multi-index monomial symbols `ξ^α`, the multinomial norm-power identity for `‖ξ‖^{2k}`, the top-order principal symbol, and strong ellipticity on subsets of `ℝ^N`.
- `HigherOrderElliptic.dirichletDomainSubmodule`, `HigherOrderElliptic.ellipticOpLpL`, `HigherOrderElliptic.coeFn_ellipticOpLpL_ae`, `HigherOrderElliptic.ellipticOpLpL_cutoff_ae_eq`: the closed subspace `W^{2m, p}(U) ∩ W^{m, p}_0(U)` of zero Dirichlet trace up to order `m - 1`, the bounded `L^p` differential operator realization with `L^∞` coefficients, and its smooth-cutoff commutator expansion.
- `HigherOrderElliptic.integral_contDiff_mul_coordMultiDeriv_compactSupport`, `HigherOrderElliptic.integral_localWeakMultiDeriv_mul_contDiffOn_compactSupport`: classical and local weak integration by parts against compactly supported `C^{|α|}` functions via Meyers–Serrin smooth approximation.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for higher-order elliptic symbols, Dirichlet realizations, and local integration by parts. (18 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Uniform Half-Space `L^p` Derivative Estimates for the Poisson Boundary Corrector

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceBounds.lean) · 1 public theorems · 0 definitions · 923 lines

This module combines the tangential slice bounds from `HalfSpaceSlice` with the Hardy–Hilbert integral inequality from `HalfSpaceHardy` and Minkowski's integral inequality to prove the scale-invariant global `L^p(ℝ^{d+1}_+)` derivative estimate for the half-space Poisson boundary corrector `poissonCorrector hm hc μ v` (`1 < p < ∞`), uniformly in `μ > 0` and all `d ≥ 0`.

**Main declarations**

- `HigherOrderElliptic.exists_const_eLpNorm_coordMultiDeriv_poissonCorrector_le`: for every `1 < p < ∞`, there exists `C > 0` independent of `μ > 0`, `|α| ≤ 2m`, and `v ∈ 𝓢(ℝ^{d+1}, ℂ)` such that `μ^{2m - |α|} ‖∂^α (K_μ v)‖_{L^p(ℝ^{d+1}_+)}` is bounded by `C ∑_{|γ| ≤ 2m} μ^{2m - |γ|} ‖∂^γ v‖_{L^p(ℝ^{d+1}_+)}`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for uniform half-space Lp derivative estimates for Poisson boundary correctors. (1 declaration; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*


### Half-Space Poisson Boundary Corrector: Smoothness, PDE, and Boundary Traces

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceCorrector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceCorrector.lean) · 18 public theorems · 6 definitions · 1,472 lines

Given a strongly elliptic constant-coefficient operator `L_0` of order `2m` (`m ≥ 1`) on `ℝ^{d+1}` and `μ > 0`, this module constructs `poissonCorrector hm hc μ v` for Schwartz `v ∈ 𝓢(ℝ^{d+1}, ℂ)`. On `halfSpaceOpen d = {y | 0 < y_d}`, it is `C^∞` with coordinate derivatives given under the tangential Fourier integral, solves `(L_0 + μ^{2m} I) K_μ v = 0`, and matches the Dirichlet boundary traces `∂^α (v - K_μ v)(y', t) → 0` (`|α| < m`, `t → 0⁺`).

**Main declarations**

- `sliceSchwartz`, `coordMultiDerivSchwartz`, `fourier_sliceSchwartz_zero_eq_integral`.
- `poissonIntegral`, `continuousOn_poissonIntegral_nonneg`, `poissonCorrector`.
- `contDiffOn_poissonCorrector`, `coordMultiDeriv_poissonCorrector_eq`, `poissonCorrector_ode_zero`, `tendsto_coordMultiDeriv_sub_poissonCorrector`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for half-space Poisson boundary correctors, smoothness, and boundary trace lifting. (18 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*


### Symmetric Integration-by-Parts Duality on the Dirichlet Domain

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceDuality.lean) · 2 public theorems · 0 definitions · 393 lines

This module establishes the symmetric `|α| = m + m` integration-by-parts duality identity on `dirichletDomainSubmodule` for arbitrary open sets `Ω ⊆ ℝ^N`, and specializes it to constant top-order elliptic operators `L_0 + μ^{2m} I` on the upper half-space `halfSpaceOpen d`.

**Main declarations**

- `HigherOrderElliptic.integral_weakMultiDeriv_dirichlet_symm`: for conjugate exponents `p, q`, `|α| = 2m`, `u ∈ dirichletDomainSubmodule volume Ω p m`, and `ϕ ∈ dirichletDomainSubmodule volume Ω q m`, `∫_Ω u · D^α ϕ = ∫_Ω D^α u · ϕ`.
- `HigherOrderElliptic.integral_ellipticOpLpL_dirichlet_halfSpace_symm`: symmetric duality on `halfSpaceOpen d` for `(L_0 + μ^{2m} I)`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for symmetric integration-by-parts duality on higher-order Dirichlet domains. (2 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*


### Smooth Spectral Factorization and Dual Biorthogonal Polynomials on the Half-Space

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceFactor.lean) · 9 public theorems · 4 definitions · 809 lines

This module defines the monic upper-half-plane spectral factor `plusFactorPoly` of the complexified half-space elliptic symbol polynomial, proves that its coefficients are `C^∞` on an open neighborhood of the closed unit hemisphere via Newton's identities and contour-integral power sums, constructs the dual polynomials `dualPoly`, and proves the contour biorthogonality identity. Everything is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.plusFactorPoly`, `HigherOrderElliptic.plusFactorPoly_dvd`, `HigherOrderElliptic.exists_open_nhds_hemisphere_contDiffOn_plusFactorPoly_coeff`: monic upper-half-plane factor of degree `m`, divisibility, and smoothness of its coefficients.
- `HigherOrderElliptic.dualPoly`, `HigherOrderElliptic.circleIntegral_dualPoly_div_plusFactorPoly`: dual biorthogonal polynomials and the exact contour biorthogonality relation.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for smooth upper-half-plane spectral factorization and dual biorthogonal polynomials. (9 declarations; Agmon, Douglis & Nirenberg 1959; Taylor 2010)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*


### Half-Space Hardy–Hilbert Bound and Vanishing-Trace Cutoff

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceHardy.lean) · 14 public theorems · 5 definitions · 1,308 lines

This module develops two analytic ingredients for constant-coefficient higher-order elliptic boundary value problems on the upper half-space `ℝ^{d+1}_+ = {y | 0 < y_d}`:

1. The `L^p(0, ∞)` boundedness of the Hardy–Hilbert integral operator `F ↦ (t ↦ ∫_0^∞ F(s)/(t+s) ds)` for `1 < p < ∞`, proved via the scaling change of variables `s = t u` and Minkowski's integral inequality.
2. The higher-order Hardy vanishing-trace cutoff theorem showing that a function `u ∈ W^{2m, p}(ℝ^{d+1}_+; ℂ)` with a `C^m` representative whose derivatives of order `< m` vanish at the boundary `{y_d = 0}` belongs to `dirichletDomainSubmodule volume (halfSpaceOpen d) p m`.

**Main declarations**

- `HigherOrderElliptic.halfSpaceOpen`, `HigherOrderElliptic.mem_halfSpaceOpen_iff`, `HigherOrderElliptic.appendCoordCLE`, `HigherOrderElliptic.appendCoordMeasurableEquiv`, `HigherOrderElliptic.volume_preserving_appendCoordMeasurableEquiv`, `HigherOrderElliptic.lintegral_halfSpaceOpen_eq`.
- `HigherOrderElliptic.hardyHilbertConst`, `HigherOrderElliptic.hardyHilbertConst_pos`, `HigherOrderElliptic.eLpNorm_hardyHilbert_lintegral_le`, `HigherOrderElliptic.eLpNorm_hardyHilbert_le`.
- `HigherOrderElliptic.mem_dirichletDomainSubmodule_halfSpace_of_smooth_vanishing`, `HigherOrderElliptic.mem_dirichletDomainSubmodule_halfSpace_of_coordMultiDeriv_vanishing`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for half-space Hardy-Hilbert bounds and vanishing-trace cutoff approximations. (14 declarations; Agmon, Douglis & Nirenberg 1959; Stein 1993)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Half-Space Constant-Coefficient Dirichlet Resolvent

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceResolvent.lean) · 3 public theorems · 7 definitions · 1,084 lines

This module constructs the bounded `L^p` resolvent operator `R_μ = (L_0 + μ^{2m} I)^{-1} : L^p(ℝ^{d+1}_+; ℂ) →L[ℂ] dirichletDomainSubmodule volume Ω p m` for a strongly elliptic homogeneous constant-coefficient operator `L_0` of order `2m` on the upper half-space `Ω = halfSpaceOpen d` for `1 < p < ∞` and `μ > 0`.

**Main declarations**

- `HigherOrderElliptic.halfSpaceConstResolvent`: the continuous linear Dirichlet resolvent on `L^p(halfSpaceOpen d; ℂ)` for `1 < p < ∞` and `μ > 0`.
- `HigherOrderElliptic.ellipticOpLpL_halfSpaceConstResolvent_add_smul`: right-inverse identity `(L_0 + μ^{2m} I) (halfSpaceConstResolvent ... f) = f`.
- `HigherOrderElliptic.halfSpaceConstResolvent_ellipticOpLpL_add_smul`: left-inverse identity `halfSpaceConstResolvent ... ((L_0 + μ^{2m} I) u) = u` on `dirichletDomainSubmodule`.
- `HigherOrderElliptic.exists_const_norm_weakMultiDeriv_halfSpaceConstResolvent_le`: scale-invariant derivative bounds `μ^{2m - |α|} ‖D^α R_μ f‖_{L^p} ≤ C ‖f‖_{L^p}` uniform in `μ > 0`, `|α| ≤ 2m`, and `f`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for half-space constant-coefficient higher-order Dirichlet resolvents. (3 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Tangential Slice Trace Sources and Poisson Multiplier `L^p` Bounds

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceSlice.lean) · 4 public theorems · 1 definitions · 975 lines

This module defines the tangential trace-source Schwartz operator `traceSourceSchwartz` arising from the fundamental-theorem-of-calculus boundary trace representation on `(0, ∞)` and proves scale-invariant tangential `L^p(ℝ^d)` estimates (`1 < p < ∞`) uniformly in `μ > 0` for both `d ≥ 1` (via the Hörmander–Mikhlin theorem `mihlinLpCLM`) and `d = 0` (direct scalar kernel bounds):

1. `HigherOrderElliptic.exists_const_eLpNorm_traceSourceSchwartz_le`: bounds the `L^p(ℝ^d)` norm of `traceSourceSchwartz d m μ j v s` by the weighted Sobolev slice sum `∑_{|γ| ≤ 2m} μ^{2m - |γ|} ‖∂^γ v(·, s)‖_{L^p(ℝ^d)}`.
2. `HigherOrderElliptic.exists_const_eLpNorm_poissonTraceMultiplier_apply_le`: bounds the `L^p(ℝ^d)` norm of the tangential Fourier multiplier `poissonTraceMultiplier` by `C_P / (t + s) · ‖ψ‖_{L^p(ℝ^d)}` uniformly in `μ, t, s > 0`.

**Main declarations**

- `HigherOrderElliptic.hasTemperateGrowth_freqScale_pow`.
- `HigherOrderElliptic.traceSourceSchwartz`, `HigherOrderElliptic.fourier_traceSourceSchwartz_apply`.
- `HigherOrderElliptic.exists_const_eLpNorm_traceSourceSchwartz_le`.
- `HigherOrderElliptic.exists_const_eLpNorm_poissonTraceMultiplier_apply_le`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for tangential slice trace sources and Poisson multiplier Lp estimates. (4 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*


### Complexified Half-Space Elliptic Symbol Polynomial and Contour Root Count

`PaperLib.Analysis.HigherOrderElliptic.HalfSpaceSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/HalfSpaceSymbol.lean) · 28 public theorems · 4 definitions · 876 lines

This module defines the complexified half-space symbol polynomial `P(η, τ) + μ^{2m}` for a constant-coefficient strongly elliptic operator of even order `2m` on `EuclideanSpace ℝ (Fin (d + 1))`, establishes uniform radial and imaginary-part bounds for its roots on the closed unit hemisphere, constructs a fixed upper-half-plane circle enclosing all upper-half-plane roots, and proves via homotopy to the iterated Laplacian that there are exactly `m` roots (counting multiplicity) in the upper half-plane. Everything is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.appendCoord`, `HigherOrderElliptic.halfSpaceSymbolPoly`, `HigherOrderElliptic.exists_halfSpaceSymbolPoly_root_bounds`: complexified symbol polynomial, degree `2m`, positivity on `ℝ`, and uniform root bounds.
- `HigherOrderElliptic.upperHalfPlaneCircleCenter`, `HigherOrderElliptic.upperHalfPlaneCircleRadius`, `HigherOrderElliptic.exists_lower_bound_halfSpaceSymbolPoly_on_circle`, `HigherOrderElliptic.card_upperRoots_halfSpaceSymbolPoly`: fixed upper-half-plane circle contour and exact root count `m` in the upper half-plane.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complexified half-space elliptic symbol polynomials and upper-half-plane root counting. (28 declarations; Agmon, Douglis & Nirenberg 1959; Taylor 2010)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Local Weak Leibniz Integration by Parts, Sobolev Gluing, and Coefficient Freezing

`PaperLib.Analysis.HigherOrderElliptic.InteriorCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/InteriorCommutator.lean) · 4 public theorems · 1 definitions · 656 lines

This module provides the localization toolkit needed for interior `L^p` regularity of higher-order strongly elliptic operators on `EuclideanSpace ℝ (Fin N)`, proved unconditionally under standard Lean axioms:

- `HigherOrderElliptic.integral_localWeakMultiDeriv_mul_contDiffOn_leibniz`: local weak Leibniz integration by parts moving `D^α` off a smooth function across a compactly supported `C^{|α|}` multiplier onto a `W^{k, r}_loc` function (`|α| ≤ k`, `1 ≤ r < ∞`).
- `HigherOrderElliptic.memComplexWkpLoc_of_forall_mem_exists_ball`: local-to-global finite-cover gluing criterion for `MemComplexWkpLoc`.
- `HigherOrderElliptic.memComplexWkpLoc_zero_iff`: equivalence `W^{0, p}_loc(Ω; ℂ) ↔ L^p_loc(Ω; ℂ)`.
- `HigherOrderElliptic.exists_frozen_wholeSpace_coeffs`: local ball-to-whole-space coefficient freezing around any interior point `x₀ ∈ G` preserving strong ellipticity, small top-order oscillation, and global `L^∞` bounds on positive-order derivatives.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_localWeakMultiDeriv_mul_contDiffOn_leibniz`, `memComplexWkpLoc_of_forall_mem_exists_ball`, `memComplexWkpLoc_zero_iff`, `exists_frozen_wholeSpace_coeffs`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for local weak Leibniz integration by parts, Sobolev gluing, and coefficient freezing. (4 declarations; Agmon, Douglis & Nirenberg 1959; Agmon 2010)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Interior `L^p` Elliptic Regularity for Higher-Order Strongly Elliptic Operators

`PaperLib.Analysis.HigherOrderElliptic.InteriorRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/InteriorRegularity.lean) · 3 public theorems · 1 definitions · 911 lines

This module establishes Agmon's interior `L^p` elliptic regularity theorem unconditionally under standard Lean axioms on `EuclideanSpace ℝ (Fin N)`:

1. Cutoff commutator representation and the `+1` local Sobolev regularity step `memComplexWkpLoc_succ_of_distributional` (`0 ≤ k < 2m`) combining the local weak Leibniz rule, coefficient freezing, and finite-cover Sobolev gluing from `InteriorCommutator` with the whole-space variable-coefficient regularity upgrade from `WholeSpacePerturbation`.
2. Equal-exponent interior regularity `memComplexWkpLoc_of_distributional_same_exp` (`k = 0` to `k = 2m`) by induction on the Sobolev order.
3. Sobolev exponent bootstrap (`q → p`) yielding the unconditional proof `agmon_interior_lp_regularity_proof` of Agmon's interior `L^p` regularity theorem.

**Main declarations**

- `HigherOrderElliptic.memComplexWkpLoc_succ_of_distributional`
- `HigherOrderElliptic.memComplexWkpLoc_of_distributional_same_exp`
- `HigherOrderElliptic.agmon_interior_lp_regularity_proof`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Agmon interior Lp elliptic regularity for higher-order strongly elliptic operators. (3 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*


### Higher-Order Elliptic `L^p` Resolvent, Interior Regularity, and Sharpness

`PaperLib.Analysis.HigherOrderElliptic.LpRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/LpRegularity.lean) · 13 public theorems · 3 definitions · 902 lines

This module establishes the classical `L^p` Dirichlet resolvent and interior `W^{2m, p}_loc` regularity theorems for uniformly strongly elliptic operators of even order `2m` on open subsets of `EuclideanSpace ℝ (Fin N)`, together with `L^2` Dirichlet Laplacian shift coercivity and a degenerate-elliptic counterexample proving sharpness of strong ellipticity. Everything in this module is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.browder_dirichlet_ball_resolvent`, `HigherOrderElliptic.browder_dirichlet_shifted_coercive`, `HigherOrderElliptic.browder_dirichlet_apriori_estimate`: invertibility of the shifted Dirichlet realization `L_B + ζ I : W^{2m, p}(B) ∩ W^{m, p}_0(B) → L^p(B)` on open balls `B = B_r(x₀)` for real shifts `ζ ≥ ζ₀ > 0`, and the resulting shifted coercivity and Agmon–Douglis–Nirenberg `W^{2m, p}` a priori bounds.
- `HigherOrderElliptic.agmon_interior_lp_regularity`: Agmon's interior `L^p` elliptic regularity theorem upgrading distributional solutions `u ∈ L^q_loc(G)` of `L u = f ∈ L^p_loc(G)` (`1 < p, q < ∞`) to `W^{2m, p}_loc(G)`.
- `HigherOrderElliptic.laplacianCoeffs`, `HigherOrderElliptic.principalSymbol_laplacianCoeffs`, `HigherOrderElliptic.isStronglyEllipticOn_laplacianCoeffs`, `HigherOrderElliptic.dirichlet_laplacian_shift_coercive_l2`, `HigherOrderElliptic.dirichlet_laplacian_shift_injective_l2`: unconditional `L^2(U)` shift coercivity `ζ ‖u‖_{L^2(U)} ≤ ‖(-Δ + ζ) u‖_{L^2(U)}` and injectivity for the Dirichlet Laplacian on arbitrary open sets `U ⊆ ℝ^N`, proved under standard Lean axioms.
- `HigherOrderElliptic.not_agmon_interior_regularity_without_ellipticity`: unconditional sharpness counterexample under standard Lean axioms showing that the smooth constant-coefficient nonnegative-symbol operator `L = -∂_{x_0}^2` on `B_1(0) ⊆ ℝ^2` admits a bounded step-function distributional solution `u ∈ L^2_loc(B_1(0))` of `L u = 0` that fails to lie in `W^{2, 3}_loc(B_1(0))`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for higher-order elliptic Lp resolvents, interior W2m,p regularity, and sharpness. (13 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*


### Multi-Index Finsets and Classical Coordinate Partial Derivatives

`PaperLib.Analysis.HigherOrderElliptic.MultiIndexDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/MultiIndexDeriv.lean) · 43 public theorems · 5 definitions · 710 lines

This module provides finite multi-index index sets (`multiIndicesLe`, `multiIndicesEq`), multi-index coordinate partial derivatives `coordMultiDeriv` on `EuclideanSpace ℝ (Fin N)`, the classical multi-index Leibniz rule `coordMultiDeriv_mul` and its complex specialization, test function differentiation `coordMultiDerivTest`, and higher-order integration by parts `integral_mul_coordMultiDeriv_eq`.

**Main declarations**

- `HigherOrderElliptic.multiIndicesLe`, `HigherOrderElliptic.multiIndicesEq`, `HigherOrderElliptic.multiIndexCoordList`: finite multi-index sets of degree `≤ d` and `= d`, and canonical coordinate list expansion.
- `HigherOrderElliptic.coordMultiDeriv`, `HigherOrderElliptic.coordMultiDeriv_add_index`, `HigherOrderElliptic.coordMultiDeriv_mul`, `HigherOrderElliptic.coordMultiDeriv_mul_complex`: classical multi-index partial derivatives and Leibniz rule.
- `HigherOrderElliptic.coordMultiDerivTest`, `HigherOrderElliptic.integral_mul_coordMultiDeriv_eq`: differentiation of test functions and multi-index integration by parts against an additive Haar measure.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for finite multi-index finsets and classical coordinate partial derivative identities. (43 declarations; Taylor 2010; Agmon 2010)

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Scaled Half-Space Poisson Kernel Symbols, Elliptic ODE, and Decay

`PaperLib.Analysis.HigherOrderElliptic.PoissonKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/PoissonKernel.lean) · 27 public theorems · 8 definitions · 768 lines

This module defines the canonical frequency scale `freqScale`, normalized hemisphere directions, fixed upper-half-plane contour parameters, and scaled Poisson kernel symbols `poissonKernelSymbol` for constant-coefficient strongly elliptic operators of order `2m`. It proves smoothness and differentiation under the contour integral in the normal variable `t`, the homogeneous elliptic ODE, the exact Dirichlet boundary-trace identities at `t = 0`, and exponential decay estimates. Everything is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.poissonContourR₀`, `HigherOrderElliptic.poissonContourC₀`, `HigherOrderElliptic.poissonContourCenter`, `HigherOrderElliptic.poissonContourRadius`: canonical upper-half-plane contour parameters.
- `HigherOrderElliptic.freqScale`, `HigherOrderElliptic.scaledFreqDir`, `HigherOrderElliptic.scaledMuDir`: homogeneous frequency scaling to the unit hemisphere.
- `HigherOrderElliptic.poissonKernelSymbol`, `HigherOrderElliptic.contDiff_poissonKernelSymbol_t`, `HigherOrderElliptic.iteratedDeriv_poissonKernelSymbol`, `HigherOrderElliptic.poissonKernelSymbol_ode`, `HigherOrderElliptic.iteratedDeriv_poissonKernelSymbol_zero`, `HigherOrderElliptic.norm_iteratedDeriv_poissonKernelSymbol_le`: scaled Poisson kernel symbols and their ODE, trace, and exponential-decay properties.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for scaled half-space Poisson kernel symbols, elliptic ODEs, and contour decay. (27 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*


### Half-Space Poisson Trace Multipliers and Uniform Mihlin Bounds

`PaperLib.Analysis.HigherOrderElliptic.PoissonMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/PoissonMultiplier.lean) · 3 public theorems · 2 definitions · 976 lines

This module defines the trace-to-interior Poisson multiplier `poissonTraceMultiplier` associated with a constant-coefficient strongly elliptic operator of order `2m`, proves that it has temperate growth in the tangential frequency variable `ξ'`, and establishes the uniform `C / (t + s)` Mihlin multiplier derivative estimates. Everything is proved unconditionally under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.poissonTraceMultiplier`, `HigherOrderElliptic.hasTemperateGrowth_poissonTraceMultiplier`, `HigherOrderElliptic.exists_mihlin_bound_poissonTraceMultiplier`: the Poisson trace multiplier, temperate growth, and uniform `C / (t + s)` Mihlin bounds.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for half-space Poisson trace multipliers and uniform Mihlin bounds. (3 declarations; Agmon, Douglis & Nirenberg 1959; Agmon 2010)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*


### Complex Sobolev Exponent Monotonicity, Ball Embeddings, and Local Morrey Regularity

`PaperLib.Analysis.HigherOrderElliptic.SobolevEmbeddings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/SobolevEmbeddings.lean) · 11 public theorems · 7 definitions · 1,083 lines

This module proves finite-measure exponent monotonicity for complex Sobolev spaces `ComplexWkp`, zero-trace subspaces `complexWkp0Submodule`, Dirichlet trace predicates `HasZeroDirichletTraceM`, and local Sobolev classes `MemComplexWkpLoc`; establishes the higher-order Gagliardo–Nirenberg– Sobolev `L^q` embedding on Euclidean balls (`exists_ballComplexSobolevLpEmbeddingL`, `memLp_weakMultiDeriv_ball_of_lt_dim`); and proves the subcritical and supercritical local Sobolev `L^q` embeddings (`MemComplexWkpLoc.memComplexLpLoc_of_subcritical`, `MemComplexWkpLoc.memComplexLpLoc_of_supercritical`) together with the higher-order local Morrey– Hölder regularity theorem (`MemComplexWkpLoc.memComplexCkHolderLoc_of_morrey`) under standard Lean axioms.

**Main declarations**

- `HigherOrderElliptic.complexWkpMonoExpL`, `HigherOrderElliptic.toLp_complexWkpMonoExpL_ae`, `HigherOrderElliptic.complexWkpMonoExpL_ofComplexTestFunction`, `HigherOrderElliptic.complexWkpMonoExpL_mem_complexWkp0Submodule`, `HigherOrderElliptic.lowerOrderLe_complexWkpMonoExpL`, `HigherOrderElliptic.HasZeroDirichletTraceM.complexWkpMonoExpL`, `HigherOrderElliptic.MemComplexWkpLoc.mono_exponent`.
- `HigherOrderElliptic.exists_ballComplexSobolevLpEmbeddingL`, `HigherOrderElliptic.memLp_weakMultiDeriv_ball_of_lt_dim`.
- `HigherOrderElliptic.MemComplexWkpLoc.memComplexLpLoc_of_subcritical`, `HigherOrderElliptic.MemComplexWkpLoc.memComplexLpLoc_of_supercritical`, `HigherOrderElliptic.MemComplexWkpLoc.memComplexCkHolderLoc_of_morrey`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for complex Sobolev exponent monotonicity, ball embeddings, and local Morrey regularity. (11 declarations; Palatucci & Pisante 2013; Agmon, Douglis & Nirenberg 1959)

**Sources**: [Palatucci & Pisante 2013](https://doi.org/10.1007/s00526-013-0656-y), *Improved Sobolev embeddings, profile decomposition, and concentration-compactness for fractional Sobolev spaces*; [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Whole-Space Variable-Coefficient Elliptic Isomorphism and Uniqueness by Duality

`PaperLib.Analysis.HigherOrderElliptic.WholeSpaceDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/WholeSpaceDuality.lean) · 12 public theorems · 5 definitions · 555 lines

This module establishes the foundational whole-space perturbation and duality machinery on `EuclideanSpace ℝ (Fin N)` around strongly elliptic constant-coefficient operators of order `2m`:

- Canonical multi-index splitting `splitMultiIndex` peeling up to degree `j` from a multi-index.
- Whole-space `L^r` isomorphism `exists_surjective_wholeSpaceVarOp_add_smul` via Neumann-series perturbation around `wholeSpaceConstResolvent`.
- Density of complex test functions `denseRange_ofComplexTestFunction_top` on `ℝ^N` and uniqueness by duality `ae_eq_zero_of_integral_wholeSpaceVarOp_eq_zero` for the distributional kernel in `L^r(ℝ^N; ℂ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`splitMultiIndex`, `splitMultiIndex_def`, `splitMultiIndex_fst_le`, `splitMultiIndex_snd_le`, `splitMultiIndex_add`, `degree_splitMultiIndex_fst`, `degree_splitMultiIndex_fst_le`, `degree_splitMultiIndex_snd`, `degree_splitMultiIndex_snd_le`, `degree_splitMultiIndex_of_eq`, `exists_surjective_wholeSpaceVarOp_add_smul`, `denseRange_ofComplexTestFunction_top`, `ae_eq_zero_of_integral_wholeSpaceVarOp_eq_zero`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for whole-space variable-coefficient elliptic isomorphism and uniqueness by duality. (12 declarations; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*


### Whole-Space Mihlin–Hörmander Multipliers and Constant-Coefficient Elliptic Resolvents

`PaperLib.Analysis.HigherOrderElliptic.WholeSpaceMihlin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/WholeSpaceMihlin.lean) · 35 public theorems · 11 definitions · 1,389 lines

This module establishes scale-invariant Mihlin–Hörmander multiplier bounds for constant-coefficient strongly elliptic resolvent and Bessel-derivative symbols on `EuclideanSpace ℝ (Fin N)`, packages the bounded `L^r` Fourier multiplier operator `mihlinLpCLM` (`1 < r < ∞`), proves the complex Calderón Sobolev–Bessel equivalence `memSobolev_natCast_iff_exists_complexWkp`, and constructs the whole-space constant-coefficient strongly elliptic resolvent `wholeSpaceConstResolvent` with its two-sided inverse identities, scale-invariant derivative bounds, and Schwartz compatibility. Everything is proved unconditionally under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`constPrincipalSymbol`, `constPrincipalSymbol_def`, `constPrincipalSymbol_eq_principalSymbol_const`, `constPrincipalSymbol_smul`, `IsStronglyEllipticConst`, `isStronglyEllipticConst_def`, `isStronglyEllipticConst_iff`, `ellipticResDenom`, `ellipticResDenom_def`, `ellipticResDenom_scaling`, `ellipticResDenom_ne_zero`, `coordFourierMonomial`, `coordFourierMonomial_def`, `coordFourierMonomial_zero`, `coordFourierMonomial_add`, `coordFourierMonomial_smul`, `resDerivMultiplier`, `resDerivMultiplier_def`, `besselDerivMultiplier`, `besselDerivMultiplier_def`, `resDerivMultiplier_scaling`, `besselDerivMultiplier_scaling`, `hasTemperateGrowth_coordFourierMonomial`, `hasTemperateGrowth_ellipticResDenom`, `hasTemperateGrowth_resDerivMultiplier`, `exists_const_norm_iteratedFDeriv_resDerivMultiplier_le`, `hasTemperateGrowth_besselDerivMultiplier`, `exists_const_norm_iteratedFDeriv_besselDerivMultiplier_le`, `mihlinLpCLM`, `toTemperedDistribution_mihlinLpCLM`, `exists_const_opNorm_mihlinLpCLM_le`, `mihlinLpCLM_comp`, `mihlinLpCLM_one`, `mihlinLpCLM_toLp_schwartz`, `integral_mihlinLpCLM_mul_coordFourierMonomial_mul_testFunction`, `memSobolev_natCast_iff_exists_complexWkp`, `wholeSpaceConstResolvent`, `toLp_wholeSpaceConstResolvent`, `weakMultiDeriv_wholeSpaceConstResolvent`, `ellipticOpLpL_wholeSpaceConstResolvent_add_smul` …

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for whole-space Mihlin-Hormander multipliers and constant-coefficient elliptic resolvents. (35 declarations; Grafakos 2008; Agmon 2010)

**Sources**: [Grafakos 2008](https://doi.org/10.1007/978-0-387-09432-8), *Classical Fourier Analysis*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*


### Whole-Space Variable-Coefficient `W^{k + 1, r}` Distributional Regularity Upgrade

`PaperLib.Analysis.HigherOrderElliptic.WholeSpacePerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderElliptic/WholeSpacePerturbation.lean) · 1 public theorems · 8 definitions · 1,225 lines

This module builds on `PaperLib.Analysis.HigherOrderElliptic.WholeSpaceDuality` to establish variable-coefficient small-oscillation `W^{k + 1, r}` existence and regularity upgrade on `EuclideanSpace ℝ (Fin N)` around strongly elliptic constant-coefficient operators of order `2m`:

- Distributional `W^{k + 1, r}` existence and regularity upgrade `exists_complexWkp_succ_of_distributional_wholeSpace` for `0 ≤ k < 2m` via Neumann series on `L^r(ℝ^N; ℂ)` with Bessel and resolvent Mihlin–Hörmander multipliers.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_complexWkp_succ_of_distributional_wholeSpace`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for whole-space variable-coefficient higher-order distributional regularity upgrades. (1 declaration; Agmon, Douglis & Nirenberg 1959; Agmon, Douglis & Nirenberg 1964)

**Sources**: [Agmon, Douglis & Nirenberg 1959](https://doi.org/10.1002/cpa.3160120405), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions. I*; [Agmon, Douglis & Nirenberg 1964](https://doi.org/10.1002/cpa.3160170104), *Estimates near the boundary for solutions of elliptic partial differential equations satisfying general boundary conditions II*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*


