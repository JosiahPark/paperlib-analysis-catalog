# Crouzeix Palencia

Area `PaperLib.Analysis.CrouzeixPalencia` of DeepMind's PaperLib: 10 modules, 172 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 55 | Double-Layer Kernels, Smooth Convex Boundaries, and Riesz--Dunford Calculus |
| `BoundaryDoubleLayer` | 10 | Boundary Double-Layer Kernel Bounds and Unit Probability Mass |
| `ConjugateCauchy` | 13 | Conjugate Cauchy Extension and Neumann Convex-Hull Contraction |
| `ConvexExhaustion` | 1 | Smooth Convex Domain Exhaustion Around Compact Convex Sets |
| `ExtremalPair` | 2 | Crouzeix–Bickel Extremal Pairs on Convex Domains |
| `NumericalRadius` | 8 | Möbius Spectral-to-Numerical-Radius Transfer and `√2` Corollary |
| `OperatorDoubleLayer` | 22 | Positive Operator Double-Layer Kernel and Symmetrized Cauchy Bound |
| `PolarGauge` | 22 | Regularized Minkowski Polar Gauge on the Complex Plane |
| `SpectralConstant` | 19 | Compact Spectral Sets, Optimal Spectral Constants, and Runge Characterizations |
| `SpectralSet` | 20 | The Crouzeix--Palencia `(1 + √2)`-Spectral-Set Theorem |

### Double-Layer Kernels, Smooth Convex Boundaries, and Riesz--Dunford Calculus

`PaperLib.Analysis.CrouzeixPalencia.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/Basic.lean) · 55 public theorems · 13 definitions · 883 lines

Flags: 6 formalization caveats

This module develops the foundational objects for the Crouzeix--Palencia spectral-set theorem: uniform norms `Complex.uniformNormOn`, inward tangent half-planes `Complex.tangentHalfPlane`, the scalar double-layer kernel `Complex.doubleLayerKernel`, bounded domains with smooth convex boundary `Complex.SmoothConvexBoundary` (including interior mass `= 2` and the unit-disk instance), the Riesz--Dunford holomorphic functional calculus `ContinuousLinearMap.evalOnOpen`, and the operator, domain, and universal Crouzeix constants.

**Main declarations**

- `Complex.uniformNormOn`, `Complex.uniformNormOn_closure_eq_frontier`.
- `Complex.tangentHalfPlane`, `Complex.doubleLayerKernel`, `Complex.SmoothConvexBoundary`, `Complex.SmoothConvexBoundary.mem_iff_forall_mem_tangentHalfPlane`, `Complex.SmoothConvexBoundary.integral_doubleLayerKernel_eq_two`, `Complex.SmoothConvexBoundary.cauchyTransform`, `Complex.SmoothConvexBoundary.ball`.
- `ContinuousLinearMap.evalOnOpen`, `ContinuousLinearMap.operatorCrouzeixConst`, `Complex.domainCrouzeixConst`, `Complex.universalCrouzeixConst`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Bonsall & Duncan 1971](https://doi.org/10.1017/cbo9781107359895), *Numerical Ranges of Operators on Normed Spaces and of Elements of Normed Algebras*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Boundary Double-Layer Kernel Bounds and Unit Probability Mass

`PaperLib.Analysis.CrouzeixPalencia.BoundaryDoubleLayer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/BoundaryDoubleLayer.lean) · 10 public theorems · 0 definitions · 711 lines

Establishes uniform `C^2` chord-normal bounds and unit boundary integral mass for the double-layer kernel.

**Main declarations**

- `Complex.SmoothConvexBoundary.exists_doubleLayerKernel_boundary_bound`.
- `Complex.SmoothConvexBoundary.integral_doubleLayerKernel_eq_one_of_mem_frontier`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Bonsall & Duncan 1971](https://doi.org/10.1017/cbo9781107359895), *Numerical Ranges of Operators on Normed Spaces and of Elements of Normed Algebras*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Conjugate Cauchy Extension and Neumann Convex-Hull Contraction

`PaperLib.Analysis.CrouzeixPalencia.ConjugateCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/ConjugateCauchy.lean) · 13 public theorems · 2 definitions · 767 lines

Proves continuity up to the boundary, convex-hull boundary image inclusion, and supremum contraction of the conjugate Cauchy extension.

**Main declarations**

- `Complex.SmoothConvexBoundary.conjugateCauchyExtension`.
- `Complex.SmoothConvexBoundary.diffContOnCl_conjugateCauchyExtension`.
- `Complex.SmoothConvexBoundary.image_frontier_conjugateCauchyExtension_subset_convexHull`.
- `Complex.SmoothConvexBoundary.uniformNormOn_conjugateCauchyExtension_le`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Smooth Convex Domain Exhaustion Around Compact Convex Sets

`PaperLib.Analysis.CrouzeixPalencia.ConvexExhaustion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/ConvexExhaustion.lean) · 1 public theorems · 1 definitions · 680 lines

Proves that every nonempty compact convex set in an open planar set is enclosed in a smooth convex domain.

**Main declarations**

- `Complex.exists_smoothConvexBoundary_between`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Crouzeix–Bickel Extremal Pairs on Convex Domains

`PaperLib.Analysis.CrouzeixPalencia.ExtremalPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/ExtremalPair.lean) · 2 public theorems · 0 definitions · 827 lines

Building on `PaperLib.Analysis.CrouzeixPalencia.SpectralConstant`, this module proves the Crouzeix–Bickel extremal pair theorem for finite complex matrices on bounded convex planar domains, together with the sharp `Fin 2` nilpotent witness on the closed unit disk:

1. **Finite-step Schur–Pick Blaschke replacement**: via Carathéodory boundary correspondence on convex Jordan domains and Montel normal-family selection, an optimizing sequence in $\mathcal{A}(D)$ is replaced on $\mathrm{spec}(B)$ by a unimodular boundary function $b \in \mathcal{A}(\mathbb{D})$ agreeing with the normal limit at `B = φ(A)` via Cayley–Hamilton.
2. **Möbius perturbation orthogonality**: any extremal $f \in \mathcal{A}(D)$ attaining $\|f(A) x\|_2 = \mathcal{M}_{\overline{D}}(A)$ at a unit vector $x$ satisfies $\langle f(A) x, x \rangle = 0$.
3. **Crouzeix–Bickel extremal pair theorem**: `Matrix.exists_extremal_pair_of_one_lt_optimalSpectralConst`, proved in Lean with standard axioms.
4. **Concrete `Fin 2` witness**: `Matrix.optimalSpectralConst_closure_ball_single_fin_two`, establishing $\mathcal{M}_{\overline{\mathbb{D}}}([[0, 2], [0, 0]]) = 2$.

**Main declarations**

- `Matrix.exists_extremal_pair_of_one_lt_optimalSpectralConst`.
- `Matrix.optimalSpectralConst_closure_ball_single_fin_two`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Crouzeix & Greenbaum 2019](https://doi.org/10.1137/18m1198417), *Spectral Sets: Numerical Range and Beyond*; [Crouzeix 2004](https://doi.org/10.1007/s00020-002-1188-6), *Bounds for Analytical Functions of Matrices*; [Caldwell, Greenbaum & Li 2018](https://doi.org/10.1137/17m1140832), *Some Extensions of the Crouzeix--Palencia Result*


### Möbius Spectral-to-Numerical-Radius Transfer and `√2` Corollary

`PaperLib.Analysis.CrouzeixPalencia.NumericalRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/NumericalRadius.lean) · 8 public theorems · 0 definitions · 429 lines

Establishes the Möbius `1/2 (K + K⁻¹)` numerical-radius transfer and deduces `w(f(A)) ≤ √2 ‖f‖_∞`.

**Main declarations**

- `ContinuousLinearMap.numericalRadius_le_half_add_inv_of_mobius`.
- `ContinuousLinearMap.numericalRadius_evalOnOpen_le_sqrt_two`.
- `ContinuousLinearMap.numericalRadius_aeval_le_sqrt_two`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Bonsall & Duncan 1971](https://doi.org/10.1017/cbo9781107359895), *Numerical Ranges of Operators on Normed Spaces and of Elements of Normed Algebras*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Okubo & Andô 1975](https://doi.org/10.1007/bf01323467), *Constants related to operators of class C*; [Caldwell, Greenbaum & Li 2018](https://doi.org/10.1137/17m1140832), *Some Extensions of the Crouzeix--Palencia Result*


### Positive Operator Double-Layer Kernel and Symmetrized Cauchy Bound

`PaperLib.Analysis.CrouzeixPalencia.OperatorDoubleLayer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/OperatorDoubleLayer.lean) · 22 public theorems · 3 definitions · 976 lines

Develops the positive self-adjoint operator double-layer kernel `μ(σ, ν, A)` and proves `‖f(A) + g(A)*‖ ≤ 2 ‖f‖_∞`.

**Main declarations**

- `ContinuousLinearMap.operatorDoubleLayerKernel`.
- `ContinuousLinearMap.isPositive_operatorDoubleLayerKernel`.
- `Complex.SmoothConvexBoundary.integral_operatorDoubleLayerKernel_eq_two`.
- `Complex.SmoothConvexBoundary.symmetrizedCauchyOp_eq_evalOnOpen_add_adjoint`.
- `Complex.SmoothConvexBoundary.norm_symmetrizedCauchyOp_le`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Regularized Minkowski Polar Gauge on the Complex Plane

`PaperLib.Analysis.CrouzeixPalencia.PolarGauge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/PolarGauge.lean) · 22 public theorems · 5 definitions · 586 lines

Develops smooth `2p`-norm regularized Minkowski gauges for smooth convex domain exhaustion.

**Main declarations**

- `Real.exists_arclength_inverse`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*


### Compact Spectral Sets, Optimal Spectral Constants, and Runge Characterizations

`PaperLib.Analysis.CrouzeixPalencia.SpectralConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/SpectralConstant.lean) · 19 public theorems · 2 definitions · 692 lines

Flags: 1 formalization caveat

For finite complex square matrices $A \in M_n(\mathbb{C})$ (`Matrix n n ℂ` with the Euclidean spectral operator norm `Matrix.Norms.L2Operator`), this module develops compact $C$-spectral sets, the optimal spectral constant $\mathcal{M}_K(A)$, similarity amplification bounds, and Runge / disk-algebra characterizations on convex planar domains:

1. **Compact $C$-spectral sets and optimal spectral constant**: `Matrix.IsCSpectralSet` (over `Complex.rationalSubalgebraWithPoles Kᶜ`), `Matrix.optimalSpectralConst`, attainment `Matrix.isCSpectralSet_optimalSpectralConst_of_exists`, and the condition-number similarity bound `Matrix.optimalSpectralConst_conj_le`.
2. **Runge and Mergelyan characterizations**: `Matrix.isCSpectralSet_iff_holoCalc`, `Matrix.isCSpectralSet_iff_polynomial`, `Matrix.isCSpectralSet_iff_polynomial_of_isConnected_compl`, and `Matrix.isCSpectralSet_iff_polynomial_of_convex` via polynomial division by `A.charpoly`.
3. **Bounded convex open domain theory**: existence and attainment on `closure D` (`Matrix.exists_isCSpectralSet_closure`, `Matrix.one_le_optimalSpectralConst_closure`, `Matrix.isCSpectralSet_optimalSpectralConst_closure`), the disk-algebra supremum identity `Matrix.optimalSpectralConst_closure_eq_sSup`, and `Matrix.norm_holoCalc_le_optimalSpectralConst_closure`.

**Main declarations**

- `Matrix.IsCSpectralSet`, `Matrix.isCSpectralSet_def`, `Matrix.isCSpectralSet_iff`, `Matrix.optimalSpectralConst`, `Matrix.optimalSpectralConst_def`, `Matrix.one_le_optimalSpectralConst_of_exists`, `Matrix.optimalSpectralConst_le_of_isCSpectralSet`, `Matrix.isCSpectralSet_optimalSpectralConst_of_exists`, `Matrix.optimalSpectralConst_conj_le`.
- `Matrix.charpoly_eq_list_prod`, `Matrix.isCSpectralSet_iff_holoCalc`, `Matrix.isCSpectralSet_iff_polynomial`, `Matrix.isCSpectralSet_iff_polynomial_of_isConnected_compl`, `Matrix.isCSpectralSet_iff_polynomial_of_convex`.
- `Matrix.nonempty_of_spectrum_subset`, `Matrix.exists_isCSpectralSet_closure`, `Matrix.one_le_optimalSpectralConst_closure`, `Matrix.isCSpectralSet_optimalSpectralConst_closure`, `Matrix.norm_holoCalc_le_optimalSpectralConst_closure`, `Matrix.optimalSpectralConst_closure_eq_sSup`, `Matrix.nontrivial_of_one_lt_optimalSpectralConst`.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Crouzeix 2004](https://doi.org/10.1007/s00020-002-1188-6), *Bounds for Analytical Functions of Matrices*; [Crouzeix & Greenbaum 2019](https://doi.org/10.1137/18m1198417), *Spectral Sets: Numerical Range and Beyond*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*


### The Crouzeix--Palencia `(1 + √2)`-Spectral-Set Theorem

`PaperLib.Analysis.CrouzeixPalencia.SpectralSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixPalencia/SpectralSet.lean) · 20 public theorems · 0 definitions · 807 lines

Proves the Crouzeix--Palencia `(1 + √2)`-spectral-set bound on smooth convex domains and arbitrary open neighborhoods of `closure A.numericalRange`, together with `2 ≤ Q ≤ 1 + √2`.

**Main declarations**

- `Complex.SmoothConvexBoundary.norm_evalOnOpen_le`.
- `Complex.universalCrouzeixConst_mem_Icc`.
- `ContinuousLinearMap.norm_evalOnOpen_le_crouzeixPalencia`.
- `ContinuousLinearMap.norm_aeval_le_crouzeixPalencia`.

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Caldwell, Greenbaum & Li 2018](https://doi.org/10.1137/17m1140832), *Some Extensions of the Crouzeix--Palencia Result*


