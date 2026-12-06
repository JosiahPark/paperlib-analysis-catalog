# Crouzeix Theorem

Area `PaperLib.Analysis.CrouzeixTheorem` of DeepMind's PaperLib: 1 modules, 28 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CrouzeixConjecture` | 28 | Crouzeix's Conjecture, Functional-Calculus Bridges, Base Cases, and Sharpness |

### Crouzeix's Conjecture, Functional-Calculus Bridges, Base Cases, and Sharpness

`PaperLib.Analysis.CrouzeixTheorem.CrouzeixConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/CrouzeixTheorem/CrouzeixConjecture.lean) · 28 public theorems · 2 definitions · 616 lines

Flags: states conjecture(s)

This module defines Crouzeix's $2$-spectral-set conjecture (M. Crouzeix, 2004; S. Jin, 2026 preprint; E. Lorist and F. L. Schwenninger, 2026 preprint) as canonical propositional predicates on complete complex Hilbert spaces and finite complex matrices, together with functional-calculus bridges, conditional consequences, unconditional $1$-spectral-set base cases, and sharpness counterexamples proved under standard Lean axioms:

1. **Functional-calculus and numerical-range bridges**: `ContinuousLinearMap.holoCalc_eq_evalOnOpen` identifies the Dunford--Riesz operator calculus `ContinuousLinearMap.holoCalc` with `ContinuousLinearMap.evalOnOpen`; `Matrix.toEuclideanCLM_numericalRange`, `Matrix.toEuclideanCLM_aeval`, and `Matrix.toEuclideanCLM_holoCalc_eq_evalOnOpen` transport numerical ranges, polynomial evaluation, and `PaperLib.Matrix.holoCalc` across `Matrix.toEuclideanCLM`; and `Complex.uniformNormOn_closure_eq` identifies supremum norms on a bounded set and its closure for continuous functions.
2. **Canonical conjecture predicates**: `ContinuousLinearMap.CrouzeixConjecture` (universal $2$-spectral-set bound for bounded linear operators on complete complex Hilbert spaces) and `Matrix.CrouzeixConjecture` (universal polynomial $2$-spectral-set bound for finite complex square matrices), with `_def`/`_iff` unfolding lemmas and conditional consequences.
3. **Unconditional $1$-spectral-set base cases**: `ContinuousLinearMap.norm_aeval_le_numericalRange_of_isStarNormal`, `ContinuousLinearMap.norm_aeval_le_numericalRange_of_isSelfAdjoint`, `Matrix.norm_aeval_le_numericalRange_of_isStarNormal`, and `Matrix.IsHermitian.norm_aeval_le_numericalRange`.
4. **Sharpness counterexamples**: `Matrix.exists_fin_two_not_crouzeix_bound_of_lt_two` and `Matrix.not_exists_crouzeix_const_lt_two` (refuting any constant $C < 2$ on `Matrix.single 0 1 2`), `Matrix.not_exists_spectrum_spectral_const` (refuting replacement of $W(A)$ by $\sigma(A)$ on `Matrix.single 0 1 1`), and `Matrix.not_exists_real_numericalRange_spectral_const` (refuting any finite real numerical-range constant on the $2 \times 2$ real skew-symmetric rotation).

**Main declarations**

- `ContinuousLinearMap.holoCalc_eq_evalOnOpen`, `Matrix.toEuclideanCLM_numericalRange`, `Matrix.toEuclideanCLM_aeval`, `Matrix.toEuclideanCLM_holoCalc_eq_evalOnOpen`, `Complex.uniformNormOn_closure_eq`.
- `ContinuousLinearMap.CrouzeixConjecture`, `ContinuousLinearMap.crouzeixConjecture_def`, `ContinuousLinearMap.crouzeixConjecture_iff`, `Matrix.CrouzeixConjecture`, `Matrix.crouzeixConjecture_def`, `Matrix.crouzeixConjecture_iff`.
- `ContinuousLinearMap.CrouzeixConjecture.norm_holoCalc_le_two`, `ContinuousLinearMap.CrouzeixConjecture.norm_aeval_le_two`, `ContinuousLinearMap.CrouzeixConjecture.norm_evalOnOpen_le_of_isBounded`, `ContinuousLinearMap.CrouzeixConjecture.operatorCrouzeixConst_le_two`, `ContinuousLinearMap.CrouzeixConjecture.domainCrouzeixConst_le_two`, `ContinuousLinearMap.CrouzeixConjecture.universalCrouzeixConst_eq_two`, `ContinuousLinearMap.CrouzeixConjecture.matrixCrouzeixConjecture`.
- `Matrix.CrouzeixConjecture.isCSpectralSet_numericalRange`, `Matrix.CrouzeixConjecture.norm_holoCalc_le_two`, `Matrix.CrouzeixConjecture.isSpectralSetBound_holoCalc`, `Matrix.CrouzeixConjecture.isSpectralSetBound_aeval`.
- `ContinuousLinearMap.norm_aeval_le_numericalRange_of_isStarNormal`, `ContinuousLinearMap.norm_aeval_le_numericalRange_of_isSelfAdjoint`, `Matrix.norm_aeval_le_numericalRange_of_isStarNormal`, `Matrix.IsHermitian.norm_aeval_le_numericalRange`.
- `Matrix.exists_fin_two_not_crouzeix_bound_of_lt_two`, `Matrix.not_exists_crouzeix_const_lt_two`, `Matrix.not_exists_spectrum_spectral_const`, `Matrix.not_exists_real_numericalRange_spectral_const`.

**Literature-linked results**

- *conjecture, exact match* — Crouzeix's Hilbert-space conjecture asserting that the Riesz-Dunford holomorphic functional calculus on any open neighborhood of the closed numerical range has operator norm bounded by twice the supremum norm on the closed numerical range. (1 declaration; Crouzeix 2006; Crouzeix 2004; Crouzeix & Palencia 2017)
- *conjecture, exact match* — Crouzeix's matrix polynomial conjecture asserting that for every finite complex square matrix A and complex polynomial p, the Euclidean operator norm of p(A) is at most twice the supremum of |p| on the numerical range of A. (1 declaration; Crouzeix 2004; Crouzeix & Palencia 2017; Greenbaum & Overton 2017)

**Sources**: [Gustafson & Rao 1997](https://doi.org/10.1007/978-1-4613-8498-4), *Numerical Range*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*; [Crouzeix 2004](https://doi.org/10.1007/s00020-002-1188-6), *Bounds for Analytical Functions of Matrices*; [Crouzeix & Palencia 2017](https://doi.org/10.1137/17m1116672), *The Numerical Range is a (1+sqrt(2))-Spectral Set*; [Greenbaum & Overton 2017](https://doi.org/10.1016/j.laa.2017.04.035), *Numerical investigation of Crouzeix's conjecture*


