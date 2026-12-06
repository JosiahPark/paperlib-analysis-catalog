# Product Anova

Area `PaperLib.Analysis.ProductAnova` of DeepMind's PaperLib: 3 modules, 236 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnovaDecomposition` | 85 | General ANOVA Decomposition in Product `L²` Spaces |
| `UnitIntervalBases` | 64 | One-Dimensional Orthonormal Bases on the Unit Interval |
| `WienerSpace` | 87 | Hilbert-Basis Wiener Algebras on Finite-Measure Spaces |

### General ANOVA Decomposition in Product `L²` Spaces

`PaperLib.Analysis.ProductAnova.AnovaDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ProductAnova/AnovaDecomposition.lean) · 85 public theorems · 8 definitions · 1,268 lines

Flags: 1 formalization caveat

This module develops coordinatewise ANOVA decompositions for square-integrable functions on a finite product measure space $L^2(\bigotimes_{i \in \iota} \mu_i)$ equipped with a product Hilbert basis `TauCeti.piHilbertBasis b`. Each subset $u \subseteq \iota$ defines the closed ANOVA subspace `MeasureTheory.anovaSubmodule` spanned by product basis elements whose frequency support equals $u$, and the ANOVA term `MeasureTheory.anovaTerm` is the orthogonal projection onto that subspace. When the zeroth coordinate basis modes are almost everywhere equal to $1$, every ANOVA term admits a measurable representative depending only on the coordinates in $u$, and the probabilistic variance decomposes cleanly across nonempty subsets into global sensitivity indices. When paired with the Hilbert-basis Wiener space `MeasureTheory.wienerSubmodule`, ANOVA terms and truncations preserve Wiener membership, decompose the Wiener norm additively, and admit pointwise coordinate-independent continuous representatives.

**Main declarations**

- `Function.coeffSupp`: the `Finset` of coordinates where a multi-index is nonzero.
- `MeasureTheory.anovaSubmodule`, `MeasureTheory.anovaTerm`, `MeasureTheory.anovaTrunc`: closed ANOVA subspaces, orthogonal projection operators onto interaction subsets, and truncated ANOVA operators.
- `MeasureTheory.repr_anovaTerm`, `MeasureTheory.inner_anovaTerm_eq_zero_of_ne`, `MeasureTheory.hasSum_anovaTerm`, `MeasureTheory.norm_sq_anovaTerm_eq_tsum`, `MeasureTheory.sum_anovaTerm_eq`, `MeasureTheory.sum_norm_sq_anovaTerm_eq`, `MeasureTheory.eq_anovaTerm_of_sum_eq`, `MeasureTheory.norm_sq_sub_anovaTrunc`: basis-coordinate characterization, pairwise orthogonality, Parseval decomposition, and uniqueness of the ANOVA decomposition.
- `MeasureTheory.piHilbertBasis_zero_ae_one`, `MeasureTheory.coeFn_piHilbertBasis_mem_range_compMeasurePreserving`, `MeasureTheory.exists_dependsOn_coeFn_anovaTerm`, `MeasureTheory.exists_dependsOn_coeFn_anovaTrunc`: coordinate-independence representatives via measure-preserving coordinate projections and `DependsOn`.
- `MeasureTheory.probMean`, `MeasureTheory.probVariance`, `MeasureTheory.globalSensitivityIndex`: expectation, variance, and guarded global sensitivity indices on probability `L²` spaces and product ANOVA decompositions.
- `MeasureTheory.mem_wienerSubmodule_anovaTerm`, `MeasureTheory.wienerNorm_anovaTerm_eq_tsum`, `MeasureTheory.sum_wienerNorm_anovaTerm_eq`, `MeasureTheory.mem_wienerSubmodule_anovaTrunc`, `MeasureTheory.wienerNorm_anovaTrunc_eq`, `MeasureTheory.piContinuousMap`, `MeasureTheory.dependsOn_wienerContinuousRep_anovaTerm`, `MeasureTheory.dependsOn_wienerContinuousRep_anovaTrunc`, `MeasureTheory.piHilbertBasis_eq_toLp_piContinuousMap`, `MeasureTheory.wienerContinuousRep_anovaTerm_ae_eq`, `MeasureTheory.wienerContinuousRep_anovaTrunc_ae_eq`: Wiener–ANOVA norm additivity and continuous coordinate-independent representatives.

**Literature-linked results**

- *theorem, exact match* — Orthogonal variance decompositions, Poincare sensitivity bounds, and Hilbert-basis density theorems proved in `PaperLib.Analysis.ProductAnova.AnovaDecomposition` covering orthogonal Hilbert-basis ANOVA decompositions, subset projections, variance partitions, and global Sobol' sensitivity indices on product probability spaces. (85 declarations; Sobol' 2001; Efron & Stein 1981; Sobol’ & Kucherenko 2009)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences: Discrepancy Theory and Quasi–Monte Carlo Integration*; [Sobol' 2001](https://doi.org/10.1016/s0378-4754(00)00270-6), *Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Sobol’ & Kucherenko 2009](https://doi.org/10.1016/j.matcom.2009.01.023), *Derivative based global sensitivity measures and their link with global sensitivity indices*


### One-Dimensional Orthonormal Bases on the Unit Interval

`PaperLib.Analysis.ProductAnova.UnitIntervalBases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ProductAnova/UnitIntervalBases.lean) · 64 public theorems · 16 definitions · 1,076 lines

Flags: 1 formalization caveat

This module provides the canonical one-dimensional probability spaces, continuous mode families, `L²` Hilbert bases, and Stone--Weierstrass uniform density theorems on `[0, 1]` (`unitInterval`) and the unit additive circle `AddCircle (1 : ℝ)` used in product ANOVA decompositions: the uniform probability measure on `unitInterval`, the exponential Fourier modes on `AddCircle (1 : ℝ)`, the half-period cosine basis on `(unitInterval, unitUniformMeasure)`, and the weighted Chebyshev basis on `(unitInterval, unitChebyshevMeasure)`.

**Main declarations**

- `unitInterval.unitUniformMeasure`, `unitInterval.isProbabilityMeasure_unitUniformMeasure`, `unitInterval.isOpenPosMeasure_unitUniformMeasure`, `unitInterval.map_val_unitUniformMeasure_eq_uniformMeasure`, `unitInterval.integral_unitUniformMeasure`, `unitInterval.integral_coe_unitUniformMeasure`, `unitInterval.memLp_continuous_unitUniformMeasure`
- `unitInterval.unitFourierFun`, `unitInterval.measurePreserving_coe_unitUniformMeasure`, `unitInterval.integral_coe_addCircle_unitUniformMeasure`, `AddCircle.integral_haarAddCircle_one_eq_intervalIntegral`, `AddCircle.dense_span_fourier_addCircle`, `AddCircle.fourierBasis_zero_ae_one`, `AddCircle.fourierBasis_eq_toLp`
- `unitInterval.unitCosineFun`, `unitInterval.chebyshevAngleToUnitUniformL2Equiv`, `unitInterval.chebyshevAngleToUnitUniformL2Equiv_def`, `unitInterval.coeFn_chebyshevAngleToUnitUniformL2Equiv`, `unitInterval.coeFn_chebyshevAngleToUnitUniformL2Equiv_symm`, `unitInterval.unitCosineBasis`, `unitInterval.unitCosineBasis_def`, `unitInterval.coeFn_unitCosineBasis`, `unitInterval.unitCosineBasis_eq_toLp`, `unitInterval.unitCosineBasis_zero_ae_one`, `unitInterval.unitCosineBasis_repr_eq_integral`, `unitInterval.dense_span_unitCosineFun`
- `unitInterval.unitChebyshevWeightReal`, `unitInterval.unitChebyshevMeasure`, `unitInterval.isProbabilityMeasure_unitChebyshevMeasure`, `unitInterval.isOpenPosMeasure_unitChebyshevMeasure`, `unitInterval.integral_unitChebyshevMeasure`, `unitInterval.memLp_continuous_unitChebyshevMeasure`, `unitInterval.unitChebyshevFun`, `unitInterval.unitChebyshevFun_eq_eval_T`, `unitInterval.chebyshevMeasureToUnitL2Equiv`, `unitInterval.chebyshevMeasureToUnitL2Equiv_def`, `unitInterval.coeFn_chebyshevMeasureToUnitL2Equiv`, `unitInterval.coeFn_chebyshevMeasureToUnitL2Equiv_symm`, `unitInterval.unitChebyshevBasis`, `unitInterval.unitChebyshevBasis_def`, `unitInterval.coeFn_unitChebyshevBasis`, `unitInterval.unitChebyshevBasis_eq_toLp`, `unitInterval.unitChebyshevBasis_zero_ae_one`, `unitInterval.unitChebyshevBasis_repr_eq_integral`, `unitInterval.dense_span_unitChebyshevFun`

**Literature-linked results**

- *theorem, close match* — Orthogonal variance decompositions, Poincare sensitivity bounds, and Hilbert-basis density theorems proved in `PaperLib.Analysis.ProductAnova.UnitIntervalBases` covering uniform and Chebyshev probability measures, exponential Fourier, half-period cosine, and Chebyshev Hilbert bases, and Stone-Weierstrass density on the unit interval. (64 declarations; Sobol' 2001; Sobol’ & Kucherenko 2009)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences: Discrepancy Theory and Quasi–Monte Carlo Integration*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Sobol' 2001](https://doi.org/10.1016/s0378-4754(00)00270-6), *Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates*; [Sobol’ & Kucherenko 2009](https://doi.org/10.1016/j.matcom.2009.01.023), *Derivative based global sensitivity measures and their link with global sensitivity indices*


### Hilbert-Basis Wiener Algebras on Finite-Measure Spaces

`PaperLib.Analysis.ProductAnova.WienerSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ProductAnova/WienerSpace.lean) · 87 public theorems · 12 definitions · 1,004 lines

Develops general Hilbert-basis Wiener spaces $\mathcal{A}(b) \subseteq L^2(\mu)$ of functions with $\ell^1$-summable basis expansions, uniform boundedness and continuous-representative embeddings under uniformly bounded continuous bases, full $L^1(\mu)$ characterization when the basis span is uniformly dense in $C(\alpha, \mathbb{C})$, and a sharpness counterexample on the unit circle showing that omitting continuity of the basis functions permits uniformly bounded Hilbert-basis elements in the Wiener space without continuous representatives.

**Main declarations**

- Hilbert-basis Wiener space (`MeasureTheory`): `basisCoeff`, `partialSumLp`, `modeSpanLp`, `wienerSubmodule`, `wienerNorm`, and their algebraic, isometric, and convergence APIs.
- Continuous representatives (`MeasureTheory`): `wienerBcfRep`, `toLp_wienerBcfRep`, `wienerBcfRep_ae_eq`, `norm_wienerBcfRep_le`, `norm_wienerBcfRep_apply_le`, `exists_continuous_ae_eq_of_mem_wienerSubmodule`, `wienerContinuousRep`, `toLp_wienerContinuousRep`, `wienerContinuousRep_ae_eq`, `norm_wienerContinuousRep_le`, `eq_wienerContinuousRep_of_toLp_eq`, `eq_wienerContinuousRep_of_ae_eq`.
- Full $L^1$ characterization (`MeasureTheory`): `wienerFunPred`, `wienerFunPred_iff`, `exists_continuous_ae_eq_of_wienerFunPred`, `memLp_two_of_wienerFunPred`, `wienerFunPred_iff_memLp_mem_wienerSubmodule`.
- Sharpness counterexample (`AddCircle`): `unitSignStep`, `unitSignMulEquiv`, `flippedFourierBasis`, `exists_bounded_ae_eq_flippedFourierBasis`, `flippedFourierBasis_zero_mem_wienerSubmodule`, `not_exists_continuous_ae_eq_flippedFourierBasis_zero`, `not_exists_continuousMap_toLp_eq_flippedFourierBasis_zero`.

**Literature-linked results**

- *theorem, close match* — Orthogonal variance decompositions, Poincare sensitivity bounds, and Hilbert-basis density theorems proved in `PaperLib.Analysis.ProductAnova.WienerSpace` covering Hilbert-basis Wiener subspaces of ell^1-summable expansions, continuous-representative embeddings, L^1 characterizations, and discontinuous-basis sharpness counterexamples. (87 declarations; Sobol' 2001; Efron & Stein 1981)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences: Discrepancy Theory and Quasi–Monte Carlo Integration*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Sobol' 2001](https://doi.org/10.1016/s0378-4754(00)00270-6), *Global sensitivity indices for nonlinear mathematical models and their Monte Carlo estimates*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*


