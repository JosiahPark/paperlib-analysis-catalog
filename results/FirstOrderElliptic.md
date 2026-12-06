# First Order Elliptic

Area `PaperLib.Analysis.FirstOrderElliptic` of DeepMind's PaperLib: 2 modules, 127 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | First-Order Constant-Coefficient Elliptic Differential Operators |
| `Ornstein` | 54 | Ornstein's Non-Inequality and Kirchheim--Kristensen $L^1$ Factorization |

### First-Order Constant-Coefficient Elliptic Differential Operators

`PaperLib.Analysis.FirstOrderElliptic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FirstOrderElliptic/Basic.lean) · 73 public theorems · 14 definitions · 1,356 lines

This module develops the linear-algebraic, symbol-calculus, and $L^p$ Calderón--Zygmund theory of first-order homogeneous constant-coefficient differential operators between finite-dimensional real inner product spaces `E`, `V`, and `W`.

**Main declarations**

- `TauCeti.firstOrderApply`, `TauCeti.firstOrderApply_eq_sum`, `TauCeti.firstOrderApply_planeWave`: application of a first-order constant-coefficient symbol, basis independence, and action on plane waves.
- `TauCeti.IsEllipticSymbol`, `TauCeti.adjointSymbol`, `TauCeti.normalSymbol`, `TauCeti.IsEllipticSymbol.normalSymbolEquiv`, `TauCeti.IsEllipticSymbol.exists_ellipticity_const`: ellipticity, normal symbol invertibility, and uniform quantitative coercivity.
- `TauCeti.parametrixSymbol`, `TauCeti.gradRecoverySymbol`, `TauCeti.contDiffOn_parametrixSymbol`, `TauCeti.contDiffOn_gradRecoverySymbol`: smoothness, homogeneity, and left-inverse identities for the parametrix and gradient-recovery symbols.
- `TauCeti.IsEllipticSymbol.exists_eLpNorm_fderiv_le`, `TauCeti.IsEllipticSymbol.exists_eLpNorm_fderiv_le_contDiff_one`: proved in Lean with standard axioms, $L^p$ elliptic Korn inequalities (`1 < p < ∞`) via Mihlin--Hörmander and mollification.
- `TauCeti.fullGradSymbol`, `TauCeti.symmGradSymbol`, `TauCeti.traceFreeSymmGradSymbol`, `TauCeti.isEllipticSymbol_fullGradSymbol`, `TauCeti.isEllipticSymbol_symmGradSymbol`, `TauCeti.isEllipticSymbol_traceFreeSymmGradSymbol`, `TauCeti.not_isEllipticSymbol_traceFreeSymmGradSymbol_finOne`, `TauCeti.exists_eLpNorm_fderiv_le_symmPartOp`: canonical first-order symbols, their ellipticity, dimension-one sharpness, and the $L^p$ Korn inequality for the symmetric gradient.
- `TauCeti.not_exists_factor_fullGrad_through_symmGrad`, `TauCeti.not_exists_factor_fullGrad_through_traceFreeSymmGrad`, `TauCeti.exists_factor_fullGrad_through_symmGrad_of_finrank_eq_one`, `TauCeti.eLpNorm_one_le_of_ae_factor`: algebraic non-factorization results, dimension-one factorization sharpness, and $L^1$ factorization sufficiency.

**Literature-linked results**

- *theorem, close match* — Calderon-Zygmund L^p elliptic regularity estimates for first-order elliptic symbols and Korn/gradient-recovery reductions. (73 declarations; Hörmander 1960; Ornstein 1962; Conti, Faraco & Maggi 2004; Kirchheim & Kristensen 2016)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*; [Kirchheim & Kristensen 2016](https://doi.org/10.1007/s00205-016-0967-1), *On Rank One Convex Functions that are Homogeneous of Degree One*; [Conti, Faraco & Maggi 2004](https://doi.org/10.1007/s00205-004-0350-5), *A New Approach to Counterexamples to L1 Estimates: Korn's Inequality, Geometric Rigidity, and Regularity for Gradients of Separately Convex Functions*; [Ornstein 1962](https://doi.org/10.1007/bf00253928), *A non-inequality for differential operators in the L1 norm*


### Ornstein's Non-Inequality and Kirchheim--Kristensen $L^1$ Factorization

`PaperLib.Analysis.FirstOrderElliptic.Ornstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FirstOrderElliptic/Ornstein.lean) · 54 public theorems · 11 definitions · 1,229 lines

This module formalizes $k$-th order homogeneous variable-coefficient linear differential operators over $\mathbb{R}^n$, the Kirchheim--Kristensen $L^1$-estimate factorization theorem (Ornstein 1962; Kirchheim--Kristensen 2016), base cases and sharpness counterexamples, and the resulting Ornstein non-inequalities for constant-coefficient first-order systems and the symmetric and trace-free symmetric gradient operators — all proved under standard Lean axioms.

**Main declarations**

- `TauCeti.MultiIndex`, `TauCeti.MultiIndex.zero`, `TauCeti.MultiIndex.single`, `TauCeti.MultiIndex.single_injective`, `TauCeti.MultiIndex.eq_single`, `TauCeti.MultiIndex.singleEquiv`
- `TauCeti.coordDeriv`, `TauCeti.iteratedPartialDeriv`, `TauCeti.kthOrderApply`, `TauCeti.constFirstOrderCoeff`, `TauCeti.HasL1Estimate`, `TauCeti.HasLInftyFactorization`
- `TauCeti.hasL1Estimate_of_hasLInftyFactorization`, `TauCeti.constFirstOrder_exists_hasLInftyFactorization_iff_exists_factor`, `TauCeti.not_hasLInftyFactorization_fullGrad_symmGrad`, `TauCeti.not_hasLInftyFactorization_fullGrad_traceFreeSymmGrad`, `TauCeti.zeroOrder_hasL1Estimate_iff_exists_factor`, `TauCeti.zeroOrder_hasL1Estimate_iff_hasLInftyFactorization`, `TauCeti.hasLInftyFactorization_fullGrad_symmGrad_dim_one`, `TauCeti.hasL1Estimate_fullGrad_symmGrad_dim_one`, `TauCeti.zeroSumHyperplaneL1Fin3`, `TauCeti.hasL1Estimate_zeroSumHyperplaneL1Fin3`, `TauCeti.not_hasLInftyFactorization_zeroSumHyperplaneL1Fin3_of_lt`, `TauCeti.not_hasLInftyFactorization_zeroSumHyperplaneL1Fin3`, `TauCeti.hasL1Estimate_constFirstOrderCoeff_of_open_le`
- `TauCeti.kirchheim_kristensen_l1_estimate_iff_factorization`
- `TauCeti.constFirstOrder_hasL1Estimate_iff_exists_factor`, `TauCeti.constFirstOrder_open_l1Estimate_iff_exists_factor`, `TauCeti.constFirstOrder_open_setIntegral_le_iff_exists_factor`, `TauCeti.ornstein_non_inequality_symmGrad`, `TauCeti.ornstein_non_inequality_symmGrad_hsNorm`, `TauCeti.ornstein_non_inequality_traceFreeSymmGrad`, `TauCeti.ornstein_non_inequality_traceFreeSymmGrad_hsNorm`

**Literature-linked results**

- *theorem, exact match* — Kirchheim-Kristensen equivalence between L^1 differential estimates and L^infinity operator factorization, proved under standard Lean axioms. (1 declaration; Kirchheim & Kristensen 2016; Ornstein 1962)
- *theorem, close match* — First-order specialization of the Kirchheim-Kristensen L^1 estimate vs linear factorization equivalence. (1 declaration; Kirchheim & Kristensen 2016; Ornstein 1962)
- *theorem, close match* — Open-domain L^1 estimate vs linear factorization equivalence for constant-coefficient first-order operators. (1 declaration; Kirchheim & Kristensen 2016; Ornstein 1962)
- *theorem, close match* — Open-set integral norm bound characterization equivalent to linear dependence on first-order operators. (1 declaration; Kirchheim & Kristensen 2016; Ornstein 1962)
- *theorem, close match* — Ornstein L^1 non-inequality for the symmetric gradient operator in dimension n >= 2. (1 declaration; Ornstein 1962; Conti, Faraco & Maggi 2004; Kirchheim & Kristensen 2016)
- *theorem, close match* — Ornstein L^1 non-inequality in Hilbert-Schmidt norm for the symmetric gradient operator. (1 declaration; Ornstein 1962; Conti, Faraco & Maggi 2004; Kirchheim & Kristensen 2016)
- *theorem, close match* — Ornstein L^1 non-inequality for the trace-free symmetric gradient operator. (1 declaration; Ornstein 1962; Conti, Faraco & Maggi 2004; Kirchheim & Kristensen 2016)
- *theorem, close match* — Ornstein L^1 non-inequality in Hilbert-Schmidt norm for the trace-free symmetric gradient operator. (1 declaration; Ornstein 1962; Conti, Faraco & Maggi 2004; Kirchheim & Kristensen 2016)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Maz'ja 1985](https://doi.org/10.1007/978-3-662-09922-3), *Sobolev Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Ornstein 1962](https://doi.org/10.1007/bf00253928), *A non-inequality for differential operators in the L1 norm*; [Kirchheim & Kristensen 2016](https://doi.org/10.1007/s00205-016-0967-1), *On Rank One Convex Functions that are Homogeneous of Degree One*; [Conti, Faraco & Maggi 2004](https://doi.org/10.1007/s00205-004-0350-5), *A New Approach to Counterexamples to L1 Estimates: Korn's Inequality, Geometric Rigidity, and Regularity for Gradients of Separately Convex Functions*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*


