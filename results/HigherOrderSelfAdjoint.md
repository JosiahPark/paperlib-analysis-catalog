# Higher Order Self Adjoint

Area `PaperLib.Analysis.HigherOrderSelfAdjoint` of DeepMind's PaperLib: 3 modules, 138 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 105 | Higher-Order Self-Adjoint Operators, Skew Operators, and Isometries |
| `Powers` | 13 | Bézout Power Recovery for Higher-Order Self-Adjoint Operators and Isometries |
| `Spectrum` | 20 | Spectral Localization, Cayley Transform, and Helton Order Reduction |

### Higher-Order Self-Adjoint Operators, Skew Operators, and Isometries

`PaperLib.Analysis.HigherOrderSelfAdjoint.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderSelfAdjoint/Basic.lean) · 105 public theorems · 7 definitions · 978 lines

Foundational operator-algebraic theory of `m`-self-adjoint, skew `m`-self-adjoint, and `m`-isometric (`ContinuousLinearMap.IsMIsometry` from `PaperLib.Analysis.MIsometry.Basic`) bounded linear operators on a complex Hilbert space `H`. For `T : H →L[ℂ] H` and `m : ℕ`, we define the hereditary defects `mSelfAdjointDefect`, `mSkewSelfAdjointDefect`, and `mIsometryDefect` (and prove `mIsometryDefect_eq_aglerDefect`), the predicates `IsMSelfAdjoint` and `IsSkewMSelfAdjoint`, and the operator Cayley transform `cayleyTransform`. We prove elementary-operator power representations, step recurrences, low-order characterizations, order monotonicity, scalar/shift/`I`-twist/adjoint symmetries, unitary-equivalence invariance, closed invariant-subspace compression, nilpotent and commuting-sum bounds, power and real-polynomial stability, operator-norm closedness, and the `2 × 2` Jordan benchmark witness `jordanNilpotentTwo`.

**Main declarations**

- `ContinuousLinearMap.mSelfAdjointDefect`, `ContinuousLinearMap.IsMSelfAdjoint`, `ContinuousLinearMap.mSkewSelfAdjointDefect`, `ContinuousLinearMap.IsSkewMSelfAdjoint`, `ContinuousLinearMap.mIsometryDefect`, `ContinuousLinearMap.mIsometryDefect_eq_aglerDefect`, `ContinuousLinearMap.isMIsometry_iff_mIsometryDefect`, `ContinuousLinearMap.cayleyTransform`.
- `ContinuousLinearMap.mSelfAdjointDefect_eq_genDerivation_pow`, `ContinuousLinearMap.mSkewSelfAdjointDefect_eq_genDerivation_pow`, `ContinuousLinearMap.mIsometryDefect_eq_elementaryMul_sub_one_pow`, `ContinuousLinearMap.mSelfAdjointDefect_succ`, `ContinuousLinearMap.mSkewSelfAdjointDefect_succ`, `ContinuousLinearMap.mIsometryDefect_succ`, `ContinuousLinearMap.IsMSelfAdjoint.mono`, `ContinuousLinearMap.IsSkewMSelfAdjoint.mono`.
- `ContinuousLinearMap.IsMSelfAdjoint.restrict`, `ContinuousLinearMap.IsSkewMSelfAdjoint.restrict`, `ContinuousLinearMap.IsMIsometry.restrict`.
- `ContinuousLinearMap.IsMSelfAdjoint.of_pow_eq_zero`, `ContinuousLinearMap.IsMSelfAdjoint.add_of_commute`, `ContinuousLinearMap.isMIsometry_smul_one_add_of_pow_eq_zero`, `ContinuousLinearMap.IsMSelfAdjoint.pow`, `ContinuousLinearMap.IsMSelfAdjoint.aeval_of_coeff_im_eq_zero`, `ContinuousLinearMap.IsMSelfAdjoint.aeval_real`.
- `ContinuousLinearMap.isClosed_setOf_isMSelfAdjoint`, `ContinuousLinearMap.isClosed_setOf_isSkewMSelfAdjoint`, `ContinuousLinearMap.isClosed_setOf_isMIsometry`, `ContinuousLinearMap.jordanNilpotentTwo`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Helton 1972](https://doi.org/10.1090/s0002-9947-1972-0308829-2), *Infinite dimensional Jordan operators and Sturm-Liouville conjugate point theory*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*; [Gleason & Richter 2006](https://doi.org/10.1007/s00020-006-1424-6), *m-Isometric Commuting Tuples of Operators on a Hilbert Space*


### Bézout Power Recovery for Higher-Order Self-Adjoint Operators and Isometries

`PaperLib.Analysis.HigherOrderSelfAdjoint.Powers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderSelfAdjoint/Powers.lean) · 13 public theorems · 0 definitions · 420 lines

Given positive integer exponents `r, s ≥ 1` and orders `m, l : ℕ`, we compute the monic greatest common divisor and Bézout identity for the cyclotomic power polynomials `(X ^ r - 1) ^ m` and `(X ^ s - 1) ^ l`, showing that their monic greatest common divisor in `ℂ[X]` is `(X ^ Nat.gcd r s - 1) ^ min m l`. Evaluating this polynomial Bézout identity at elementary operators on `H →L[ℂ] H` yields power-descent theorems for `m`-isometries (unconditionally) and for `m`-self-adjoint and odd-power skew `m`-self-adjoint operators (under invertibility of `T`), together with consecutive-power corollaries and the `2 × 2` Jordan sharpness witness showing that invertibility cannot be dropped in the `m`-self-adjoint case.

**Main declarations**

- `Polynomial.dvd_X_pow_sub_one_pow_and_iff`, `Polynomial.exists_bezout_X_pow_sub_one_pow`, `Polynomial.gcd_X_pow_sub_one_pow`, `Polynomial.associated_gcd_X_pow_sub_one_pow`: universal divisibility, Bézout identity, monic `gcd` formula, and `EuclideanDomain.gcd` association for `(X ^ r - 1) ^ m` and `(X ^ s - 1) ^ l`.
- `ContinuousLinearMap.IsMIsometry.pow_gcd`, `ContinuousLinearMap.IsMIsometry.of_pow_coprime`, `ContinuousLinearMap.IsMIsometry.of_pow_and_pow_succ`: unconditional Bézout power recovery for `m`-isometries.
- `ContinuousLinearMap.IsMSelfAdjoint.pow_gcd`, `ContinuousLinearMap.IsMSelfAdjoint.of_pow_coprime`, `ContinuousLinearMap.IsMSelfAdjoint.of_pow_and_pow_succ`, `ContinuousLinearMap.IsSkewMSelfAdjoint.pow_gcd_of_odd`: Bézout power recovery for invertible `m`-self-adjoint and odd-exponent skew `m`-self-adjoint operators.
- `ContinuousLinearMap.isMSelfAdjoint_one_jordanNilpotentTwo_sq_and_cube`, `ContinuousLinearMap.not_isUnit_jordanNilpotentTwo`: necessity of invertibility for consecutive powers of `m`-self-adjoint operators witnessed by `jordanNilpotentTwo`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01222016), *m-Isometric transformations of Hilbert space, I*; [Agler & Stankus 1996](https://doi.org/10.1007/bf01191619), *m-Isometric transformations of Hilbert space, III*; [Duggal & Kim 2020](https://doi.org/10.1016/j.jmaa.2020.124718), *Structure of elementary operators defining m-left invertible, m-selfadjoint and related classes of operators*; [Gleason & Richter 2006](https://doi.org/10.1007/s00020-006-1424-6), *m-Isometric Commuting Tuples of Operators on a Hilbert Space*


### Spectral Localization, Cayley Transform, and Helton Order Reduction

`PaperLib.Analysis.HigherOrderSelfAdjoint.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HigherOrderSelfAdjoint/Spectrum.lean) · 20 public theorems · 1 definitions · 1,065 lines

Foundational spectral and semigroup theory for `m`-self-adjoint, skew `m`-self-adjoint, and `m`-isometric bounded linear operators on a complex Hilbert space `H`:

- Quadratic-form limits along approximate eigenvectors and topological boundary points of the spectrum (`frontier (spectrum ℂ T) ⊆ T.approximatePointSpectrum`), yielding real spectra `∀ z ∈ spectrum ℂ T, z.im = 0` for `m`-self-adjoint operators, purely imaginary spectra `∀ z ∈ spectrum ℂ T, z.re = 0` for skew `m`-self-adjoint operators, and unit-disc / unit-circle spectral localization for `m`-isometries.
- The operator Cayley transform defect identity and equivalence between skew `m`-self-adjointness and invertible `m`-isometricity of `cayleyTransform T`.
- Helton's exponential power-series expansion `exp (-I * t • star T) * exp (I * t • T)`, polynomial truncation for `m`-self-adjoint operators, even-to-odd order reduction (`IsMSelfAdjoint.of_two_mul`, `IsSkewMSelfAdjoint.of_two_mul`), and the exponential bridge sending `m`-self-adjoint and skew `m`-self-adjoint operators to `m`-isometries.

**Main declarations**

- `ContinuousLinearMap.tendsto_inner_mSelfAdjointDefect_of_approximatePointSpectrum`, `ContinuousLinearMap.tendsto_inner_mIsometryDefect_of_approximatePointSpectrum`.
- `ContinuousLinearMap.IsMSelfAdjoint.spectrum_subset_real`, `ContinuousLinearMap.IsSkewMSelfAdjoint.spectrum_subset_imag`, `ContinuousLinearMap.IsMIsometry.approximatePointSpectrum_subset_sphere`, `ContinuousLinearMap.IsMIsometry.frontier_spectrum_subset_sphere`, `ContinuousLinearMap.IsMIsometry.spectrum_subset_closedBall`, `ContinuousLinearMap.mIsometryDefect_unit_inv`, `ContinuousLinearMap.IsMIsometry.unit_inv`, `ContinuousLinearMap.IsMIsometry.spectrum_subset_sphere`.
- `ContinuousLinearMap.mIsometryDefect_cayleyTransform`, `ContinuousLinearMap.isSkewMSelfAdjoint_iff_isUnit_cayleyTransform`, `ContinuousLinearMap.isUnit_and_isMIsometry_iff_cayleyTransform`.
- `ContinuousLinearMap.exp_neg_I_smul_star_mul_exp_I_smul_eq_tsum`, `ContinuousLinearMap.exp_neg_I_smul_star_mul_exp_I_smul_eq_sum`, `ContinuousLinearMap.IsMSelfAdjoint.of_two_mul`, `ContinuousLinearMap.IsSkewMSelfAdjoint.of_two_mul`, `ContinuousLinearMap.IsMSelfAdjoint.exp_I_smul_isMIsometry`, `ContinuousLinearMap.IsSkewMSelfAdjoint.exp_real_smul_isMIsometry`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Helton 1972](https://doi.org/10.1090/s0002-9947-1972-0308829-2), *Infinite dimensional Jordan operators and Sturm-Liouville conjugate point theory*; [Helton 1972](https://doi.org/10.1090/s0002-9904-1972-12850-7), *Jordan operators in infinite dimensions and Sturm Liouville conjugate point theory*; [Agler & Stankus 1995](https://doi.org/10.1007/bf01261201), *m-isometric transformations of Hilbert space, II*; [Duggal & Kim 2020](https://doi.org/10.1016/j.jmaa.2020.124718), *Structure of elementary operators defining m-left invertible, m-selfadjoint and related classes of operators*


