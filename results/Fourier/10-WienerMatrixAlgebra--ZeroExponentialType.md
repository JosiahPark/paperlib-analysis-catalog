# Fourier — WienerMatrixAlgebra – ZeroExponentialType

Area `PaperLib.Analysis.Fourier` of DeepMind's PaperLib: 784 modules, 26,255 public theorems, 4,888 definitions. This file is part 10 of 10 (12 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WienerMatrixAlgebra/BanachConvolution` | 34 | Banach-Algebra-Valued Discrete $\ell^1(G, B)$ Convolution Algebra |
| `WienerMatrixAlgebra/BochnerPhillips` | 26 | Bochner--Phillips Theorem for Banach-Algebra-Valued Wiener Series |
| `WienerMatrixAlgebra/MatrixAlgebra` | 37 | Baskakov--Sjöstrand Wiener Matrix Algebra on $\ell^2(\mathbb{Z})$ |
| `WienerMultiplier` | 64 | Fourier Multipliers, Matrix Energies, and Katznelson's $C^1$ Embedding |
| `WienerNorm` | 99 | Expectation-Normalized Fourier Analysis, Wiener Spectral Norm, and Character Annihilators |
| `WienerPitt` | 16 | The Gelfand Character Dichotomy and Wiener–Pitt Inversion Theorem |
| `WienerResolvent` | 56 | Continuous $L^1(E)$ Convolution Algebra, Gelfand Characters, and Wiener's Resolvent Theorem |
| `WienerTauberian` | 1 | Wiener's $L^1(\mathbb{R})$ Tauberian Uniqueness Theorem |
| `WienerTauberianL1` | 7 | Wiener's $L^1$ Tauberian Theorem and Ideal Density on $\mathbb{R}$ |
| `XRayInjectivity` | 46 | Cylindrical Potentials, Fourier-Slice Theorem, and X-Ray Injectivity |
| `ZalikMuntzSzasz` | 12 | Real-Exponent Müntz–Szász and Zalik's Gaussian-Translate Completeness Theorems |
| `ZeroExponentialType` | 23 | Rudin's Zero-Exponential-Type Entire Polynomial Theorem |

### Banach-Algebra-Valued Discrete $\ell^1(G, B)$ Convolution Algebra

`PaperLib.Analysis.Fourier.WienerMatrixAlgebra.BanachConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerMatrixAlgebra/BanachConvolution.lean) · 34 public theorems · 9 definitions · 435 lines

This module constructs `DiscreteConvolution.BanachAddLpOneAlgebra G B`, the discrete $\ell^1(G, B)$ convolution Banach algebra over an additive group `G` valued in a complex Banach algebra `B`, together with the scalar Wiener convolution action `convAct` and continuous point evaluation `banachFourierEval` for $G = \mathbb{Z}$.

**Main declarations**

- `DiscreteConvolution.BanachAddLpOneAlgebra`: wrapper around `lp (fun _ : G ↦ B) 1` equipped with `NormedRing` and `NormedAlgebra ℂ` convolution structure.
- `DiscreteConvolution.BanachAddLpOneAlgebra.single`, `convAct`, `convActCLM`, `convAct_single_sub_single`: point masses and bounded convolution action of `AddLpOneAlgebra ℤ`.
- `DiscreteConvolution.BanachAddLpOneAlgebra.banachFourierEval`, `banachFourierEval_convAct`, `continuous_banachFourierEval`: continuous `AlgHom` point evaluation on `UnitAddCircle`.

**Literature-linked results**

- *theorem, close match* — Proves unital Banach algebra structure on l^1(G, B), boundedness of convolution actions, and continuity of Fourier series evaluation homomorphisms. (34 declarations; Bochner & Phillips 1942; Liflyand, Samko & Trigub 2012)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Bochner & Phillips 1942](https://doi.org/10.2307/1968800), *Absolutely Convergent Fourier Expansions for Non-Commutative Normed Rings*; [Liflyand, Samko & Trigub 2012](https://doi.org/10.1007/s13324-012-0025-6), *The Wiener algebra of absolutely convergent Fourier integrals: an overview*


### Bochner--Phillips Theorem for Banach-Algebra-Valued Wiener Series

`PaperLib.Analysis.Fourier.WienerMatrixAlgebra.BochnerPhillips` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerMatrixAlgebra/BochnerPhillips.lean) · 26 public theorems · 6 definitions · 1,129 lines

Flags: 4 formalization caveats

This module constructs periodic tent and trapezoidal Wiener localizers on `UnitAddCircle`, establishes quantitative Wiener-norm decay of trapezoidal commutator differences via integration by parts and Bessel's inequality, proves finite tent partitions of unity, and proves the Bochner--Phillips invertibility theorem `AddCircle.bochnerPhillips_inv` for Banach-algebra-valued Wiener series $A(\mathbb{T}, B)$.

**Main declarations**

- `AddCircle.wienerTent`, `AddCircle.wienerTentMap`, `AddCircle.fourierCoeff_wienerTent_zero`, `AddCircle.fourierCoeff_wienerTent_ne_zero`, `AddCircle.wienerNorm_wienerTent`: tent localizers, exact non-negative Fourier coefficients, and unit Wiener norm.
- `AddCircle.wienerTrapezoid`, `AddCircle.wienerTrapezoidMap`, `AddCircle.wienerNorm_wienerTrapezoid_le`, `AddCircle.wienerNorm_trapezoid_mul_fourier_sub_le`, `AddCircle.tendsto_wienerNorm_trapezoid_mul_fourier_sub`: trapezoidal localizers and commutator decay as $\delta \to 0^+$.
- `AddCircle.sum_wienerTent_eq_one`: finite tent partitions of unity for $M \ge 5$.
- `AddCircle.bochnerPhillips_inv`: Bochner--Phillips inversion theorem for $A(\mathbb{T}, B)$.

**Literature-linked results**

- *theorem, exact match* — Proves unit Wiener norm for tents, quantitative commutator decay for trapezoids, finite tent partitions of unity, and the Bochner-Phillips inversion theorem. (26 declarations; Bochner & Phillips 1942)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Bochner & Phillips 1942](https://doi.org/10.2307/1968800), *Absolutely Convergent Fourier Expansions for Non-Commutative Normed Rings*


### Baskakov--Sjöstrand Wiener Matrix Algebra on $\ell^2(\mathbb{Z})$

`PaperLib.Analysis.Fourier.WienerMatrixAlgebra.MatrixAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerMatrixAlgebra/MatrixAlgebra.lean) · 37 public theorems · 10 definitions · 963 lines

This module develops the Baskakov--Sjöstrand Wiener matrix algebra $W(\mathbb{Z})$ of bi-infinite complex matrices `A : ℤ → ℤ → ℂ` admitting an absolutely summable Toeplitz majorant (`WienerMatrix.IsWienerMatrix`), its bounded Hilbert-space operator representation `IsWienerMatrix.toL2CLM` on $\ell^2(\mathbb{Z}, \mathbb{C})$, the spectral-invariance / inverse-closedness theorem `IsWienerMatrix.inv_of_isUnit` (proved via Bochner--Phillips inversion for $A(\mathbb{T}, \mathcal{B}(\ell^2(\mathbb{Z})))$), $\ell^\infty(\mathbb{Z})$ injectivity `IsWienerMatrix.eq_zero_of_mul_ellInfty_eq_zero`, the Hilbert-space coercivity criterion `IsWienerMatrix.isUnit_toL2CLM_of_coercive`, and positive/negative tridiagonal witnesses.

**Main declarations**

- `WienerMatrix.IsWienerMatrix`, `WienerMatrix.wOne`, `WienerMatrix.wMul`, `WienerMatrix.wConjTranspose`: Wiener matrix class and unital $\star$-algebra operations.
- `WienerMatrix.IsWienerMatrix.toL2CLM`, `WienerMatrix.IsWienerMatrix.toL2CLM_apply`, `WienerMatrix.IsWienerMatrix.toL2CLM_inner_single`, `WienerMatrix.IsWienerMatrix.toL2CLM_mul`, `WienerMatrix.IsWienerMatrix.toL2CLM_conjTranspose`: bounded action on $\ell^2(\mathbb{Z})$ via Schur's test.
- `WienerMatrix.isUnit_of_coercive`, `WienerMatrix.IsWienerMatrix.isUnit_toL2CLM_of_coercive`: invertibility from uniform Hilbert-space coercivity.
- `WienerMatrix.IsWienerMatrix.inv_of_isUnit`: Baskakov--Sjöstrand inverse-closedness theorem.
- `WienerMatrix.IsWienerMatrix.eq_zero_of_mul_ellInfty_eq_zero`: $\ell^\infty(\mathbb{Z})$ injectivity from $\ell^2(\mathbb{Z})$ invertibility.
- `WienerMatrix.posTridiagMatrix`, `WienerMatrix.isUnit_posTridiagMatrix`, `WienerMatrix.negLaplacianMatrix`, `WienerMatrix.not_isUnit_negLaplacianMatrix`: separating tridiagonal witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Schur boundedness on l^2(Z), coercivity invertibility criteria, l^infinity injectivity, and Baskakov-Sjostrand inverse-closedness of W(Z). (37 declarations; Baskakov 1990; Baskakov 1997; Sjöstrand 1994; Gröchenig & Leinert 2006)

**Sources**: [Gröchenig 2001](https://doi.org/10.1007/978-1-4612-0003-1), *Foundations of Time-Frequency Analysis*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Baskakov 1990](https://doi.org/10.1007/bf01077964), *Wiener's theorem and the asymptotic estimates of the elements of inverse matrices*; [Sjöstrand 1994](https://doi.org/10.4310/mrl.1994.v1.n2.a6), *An algebra of pseudodifferential operators*; [Gröchenig & Leinert 2006](https://doi.org/10.1090/s0002-9947-06-03841-4), *Symmetry and inverse-closedness of matrix algebras and functional calculus for infinite matrices*; [Baskakov 1997](https://doi.org/10.1007/bf02674895), *Asymptotic estimates for the entries of the matrices of inverse operators and harmonic analysis*; [Jaffard 1990](https://doi.org/10.1016/s0294-1449(16)30287-6), *Propriétés des matrices « bien localisées » près de leur diagonale et quelques applications*; [Bochner & Phillips 1942](https://doi.org/10.2307/1968800), *Absolutely Convergent Fourier Expansions for Non-Commutative Normed Rings*


### Fourier Multipliers, Matrix Energies, and Katznelson's $C^1$ Embedding

`PaperLib.Analysis.Fourier.WienerMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerMultiplier.lean) · 64 public theorems · 11 definitions · 861 lines

This module develops bounded Fourier multipliers on `DiscreteConvolution.AddLpOneAlgebra ℤ` (shift, Cayley, resolvent, and strongly continuous Schrödinger propagators), cubic and Crank--Nicolson midpoint nonlinearity Lipschitz estimates, mode-wise $2 \times 2$ Euclidean matrix energy norms on pairs of $\ell^1(\mathbb{Z})$ sequences, and Katznelson's quantitative $C^1(\mathbb{T}_T) \hookrightarrow A(\mathbb{T}_T)$ embedding with continuous parameter dependence.

**Main declarations**

- `DiscreteConvolution.AddLpOneAlgebra.{fourierMultiplier, shiftMultiplier, cayleyMultiplier, resolventMultiplier, schrodingerMultiplier, continuous_schrodingerMultiplier_apply}`, `AddCircle.fourierSynthesis_shiftMultiplier`: bounded Fourier multipliers and propagators.
- `DiscreteConvolution.AddLpOneAlgebra.{cubicAlg, norm_cubicAlg_sub_le, cnCubicAlg, norm_cnCubicAlg_sub_le, norm_single_one_mul}`: cubic / CN midpoint bounds and modulation isometry.
- `DiscreteConvolution.AddLpOneAlgebra.{modeVec, pairMatrixEnergy, pairMatrixEnergy_add_le, pairMatrixEnergy_le, le_pairMatrixEnergy, pairMatrixEnergy_eq_of_modeVec_mulVec}`: mode-wise $2 \times 2$ Euclidean matrix energy norm, two-sided $\ell^1$ equivalence, and invariance.
- `AddCircle.{periodicToContinuousMap, katznelsonConst, katznelson_mem_wienerSubalgebra, katznelson_wienerNorm_le, norm_eval_le_wienerNorm, wienerNorm_mul_le, continuous_fourierAnalysis_of_contDiff, continuous_wienerNorm_of_contDiff}`: periodic-to-circle bridge, Katznelson's quantitative $C^1 \hookrightarrow A(\mathbb{T}_T)$ embedding, and parameter continuity.

**Literature-linked results**

- *theorem, close match* — Operator norm bounds, energy identities, and Katznelson's lower bound on operating functions in A(T). (64 declarations; Helson, Kahane, Katznelson & Rudin 1959; Wiener 1932)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Helson, Kahane, Katznelson & Rudin 1959](https://doi.org/10.1007/bf02559571), *The functions which operate on Fourier transforms*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*


### Expectation-Normalized Fourier Analysis, Wiener Spectral Norm, and Character Annihilators

`PaperLib.Analysis.Fourier.WienerNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerNorm.lean) · 99 public theorems · 11 definitions · 913 lines

Flags: 1 formalization caveat

On a finite additive abelian group $G$ with Pontryagin dual $\widehat{G} = \mathrm{AddChar}(G, \mathbb{C})$, renormalizing the discrete Fourier transform by the uniform probability measure on $G$ makes Fourier inversion purely additive on $\widehat{G}$ and makes the Wiener $\ell^1(\widehat{G})$ spectral norm $\|f\|_A = \sum_{\chi \in \widehat{G}} |\widehat{f}(\chi)|$ a submultiplicative Banach-algebra norm dominating $\|f\|_\infty$ with $\|1_{x + H}\|_A = 1$ on every subgroup coset. Building directly on `PaperLib.Analysis.Fourier.FiniteAbelian`, this module develops expectation-normalized Fourier inversion, Parseval, compact convolution, the Wiener spectral norm, uniform subset and subgroup averages with exact spectral splitting, the dual character kernel subgroup, and explicit witnesses on $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$.

**Main declarations**

- `AddChar.fourierTransform`, `AddChar.invFourierTransform`, `AddChar.compactConv`: expectation-normalized Fourier transform, dual synthesis inverse, and compact convolution.
- `AddChar.expect_norm_sq_eq_sum_fourierTransform`, `AddChar.fourierTransform_compactConv`: expectation-normalized Parseval identity and convolution theorem.
- `AddChar.spectralNorm`, `AddChar.spectralNorm_mul_le`, `AddChar.norm_apply_le_spectralNorm`, `AddChar.spectralNorm_indicator_subgroup`, `AddChar.spectralNorm_indicator_vadd_subgroup`: Wiener spectral norm, submultiplicativity, supremum domination, and unit coset norm.
- `AddChar.subsetAvg`, `AddChar.subgroupAvg`, `AddChar.fourierTransform_subgroupAvg`, `AddChar.spectralNorm_eq_add_subgroupAvg`: subset/subgroup averages, frequency projection onto $H^\perp$, and exact Wiener-norm splitting.
- `AddChar.charKernel`, `AddChar.charKernel_closure`, `AddChar.le_charKernel_orthogonalAnnihilator`, `AddChar.charKernel_orthogonalAnnihilator`: dual character kernel subgroup and annihilator duality.
- `AddChar.zmodTwoSignChar`, `AddChar.zmodFourEvenSubgroup`, `AddChar.zmodFourSignChar`, `AddChar.zmodFourDelta`: explicit positive and negative witnesses on $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Additive Fourier inversion, subgroup projection orthogonality, and Wiener spectral norm bounds on finite groups. (99 declarations; Rudin 1990; Palmer 2001)

**Sources**: [Terras 1999](https://doi.org/10.1017/cbo9780511626265), *Fourier Analysis on Finite Groups and Applications*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### The Gelfand Character Dichotomy and Wiener–Pitt Inversion Theorem

`PaperLib.Analysis.Fourier.WienerPitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerPitt.lean) · 16 public theorems · 0 definitions · 793 lines

Develops the Gelfand theory of the convolution Banach algebra `MeasureTheory.ConvMeasureAlgebra ℝ` relative to its closed absolutely-continuous ideal `ConvMeasureAlgebra.absContIdeal`, classifies all characters not vanishing identically on `absContIdeal` as Fourier–Stieltjes evaluation characters, establishes the Bohr-compactification lower bound for characters annihilating `absContIdeal`, and proves the **Wiener–Pitt inversion theorem** for complex Borel measures on `ℝ`, together with positive and negative sharpness witnesses, all under standard Lean axioms.

**Main declarations**

- `MeasureTheory.ConvMeasureAlgebra.norm_algHom_le`, `MeasureTheory.ConvMeasureAlgebra.norm_algHom_dirac_one`: contractivity of complex algebra characters and unit modulus on point masses.
- `MeasureTheory.ConvMeasureAlgebra.dirac_mul_ofIntegrable`, `MeasureTheory.ConvMeasureAlgebra.norm_ofIntegrable_eq_integral_norm`, `MeasureTheory.ConvMeasureAlgebra.continuous_dirac_mul_ofIntegrable`, `MeasureTheory.ConvMeasureAlgebra.ofIntegrable_mul_eq_integral_dirac`: translation action of point masses on `L¹(ℝ)`, continuity of translation, and Bochner integral representation.
- `MeasureTheory.ComplexMeasure.eq_three_part_of_lebesgue_atomic`: uniqueness of the three-part Lebesgue decomposition for finite complex Borel measures on `ℝ`.
- `MeasureTheory.ConvMeasureAlgebra.existsUnique_algHom_eq_fourierStieltjes`, `MeasureTheory.ConvMeasureAlgebra.exists_mem_absContIdeal_ne_zero`, `MeasureTheory.ConvMeasureAlgebra.iInf_discretePart_sub_variation_le`, `MeasureTheory.ConvMeasureAlgebra.algHom_dichotomy`: Gelfand character dichotomy relative to `ConvMeasureAlgebra.absContIdeal`.
- `MeasureTheory.ConvMeasureAlgebra.isUnit_of_dominated_singular`, `MeasureTheory.exists_complexMeasure_fourierStieltjesReal_inv_of_dominated_singular`: Wiener–Pitt invertibility criteria in `ConvMeasureAlgebra ℝ` and on `ComplexMeasure ℝ`.
- `MeasureTheory.exists_isUnit_dirac_add_half_singularContinuous`, `MeasureTheory.ConvMeasureAlgebra.not_isUnit_one_sub_dirac_one`, `MeasureTheory.ConvMeasureAlgebra.exists_not_isUnit_dominated_singular_vanishing`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Lebesgue–atomic ideal character dichotomy and Wiener–Pitt non-invertibility on the real measure algebra M(R). (16 declarations; Wiener & Pitt 1938; Hewitt & Kakutani 1960)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Wiener & Pitt 1938](https://doi.org/10.1215/s0012-7094-38-00435-1), *On absolutely convergent Fourier-Stieltjes transforms*; [Hewitt & Kakutani 1960](https://doi.org/10.1215/ijm/1255456275), *A class of multiplicative linear functionals on the measure algebra of a locally compact Abelian group*


### Continuous $L^1(E)$ Convolution Algebra, Gelfand Characters, and Wiener's Resolvent Theorem

`PaperLib.Analysis.Fourier.WienerResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerResolvent.lean) · 56 public theorems · 10 definitions · 798 lines

On a finite-dimensional real inner product space $E$ with Lebesgue measure, integrable complex functions modulo a.e. equality form a commutative nonunital Banach algebra `MeasureTheory.AddL1ConvAlgebra E` under convolution. Every nonzero complex algebra character on `AddL1ConvAlgebra E` equals `fourierEvalHom ξ` for a unique `ξ : E`, and passing to the $\ell^1$ unitization `WithLp 1 (Unitization ℂ (AddL1ConvAlgebra E))` yields Wiener's $L^1(E)$ resolvent theorem.

**Main declarations**

- `MeasureTheory.AddL1ConvAlgebra`, `MeasureTheory.AddL1ConvAlgebra.linearIsometryEquiv`, `MeasureTheory.AddL1ConvAlgebra.norm_mul_le`, `MeasureTheory.AddL1ConvAlgebra.instNonUnitalNormedCommRing`: the $L^1(E, \mathbb{C})$ convolution Banach algebra.
- `MeasureTheory.AddL1ConvAlgebra.fourierEvalHom`, `MeasureTheory.AddL1ConvAlgebra.translate`, `MeasureTheory.AddL1ConvAlgebra.continuous_translate_left`: Fourier characters and spatial translation.
- `MeasureTheory.AddL1ConvAlgebra.integral_smul_translate_eq_mul`, `MeasureTheory.AddL1ConvAlgebra.existsUnique_fourierEvalHom_eq`, `MeasureTheory.AddL1ConvAlgebra.unitization_algHom_eq_aug_or_existsUnique_fourier`: Bochner convolution representation and Gelfand character classification.
- `MeasureTheory.AddL1ConvAlgebra.isUnit_one_add_unitizationInrL_iff`, `MeasureTheory.AddL1ConvAlgebra.exists_add_mul_eq_iff`, `MeasureTheory.Integrable.exists_fourier_one_add_mul_eq_iff`, `MeasureTheory.Integrable.exists_fourier_eq_div_one_add_iff`: Wiener's $L^1(E)$ resolvent theorems.
- `MeasureTheory.exists_integrable_fourier_resolvent_exp_neg_abs`, `MeasureTheory.not_exists_integrable_fourier_resolvent_neg_half_exp_neg_abs`: positive and sharpness examples on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Gelfand character classification on L1(E) and Wiener's locally analytic resolvent existence theorem. (56 declarations; Wiener 1932; Palmer 2001)

**Sources**: [Dales 2001](https://doi.org/10.1093/oso/9780198500131.001.0001), *Banach Algebras and Automatic Continuity*; [Kaniuth 2009](https://doi.org/10.1007/978-0-387-72476-8), *A Course in Commutative Banach Algebras*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Palmer 2001](https://doi.org/10.1017/cbo9780511574757), *Banach Algebras and the General Theory of *-Algebras*


### Wiener's $L^1(\mathbb{R})$ Tauberian Uniqueness Theorem

`PaperLib.Analysis.Fourier.WienerTauberian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerTauberian.lean) · 1 public theorems · 5 definitions · 632 lines

This module proves Wiener's $L^1(\mathbb{R})$ Tauberian uniqueness theorem for integrable kernels $K \in L^1(\mathbb{R}, \mathbb{C})$ with smooth, everywhere nonvanishing Fourier transform $\mathcal{F} K \in C^\infty(\mathbb{R}, \mathbb{C})$: if $\phi : \mathbb{R} \to \mathbb{C}$ is essentially bounded and satisfies $\int_{\mathbb{R}} K(u - v)\,\phi(u)\,\mathrm{d}u = 0$ for every $v \in \mathbb{R}$, then $\phi = 0$ almost everywhere on $\mathbb{R}$.

**Main declarations**

- `MeasureTheory.Integrable.ae_eq_zero_of_integral_sub_mul_eq_zero`: Wiener's $L^1(\mathbb{R})$ Tauberian uniqueness theorem for kernels with smooth, everywhere nonvanishing Fourier transform.

**Literature-linked results**

- *theorem, close match* — Wiener's Tauberian uniqueness theorem for bounded observables convolved with smooth nonvanishing L1 kernels. (1 declaration; Wiener 1932; Pitt 1938)

**Sources**: [Korevaar 2010](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory: A Century of Developments*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Pitt 1938](https://doi.org/10.1112/plms/s2-44.4.243), *General Tauberian Theorems*


### Wiener's $L^1$ Tauberian Theorem and Ideal Density on $\mathbb{R}$

`PaperLib.Analysis.Fourier.WienerTauberianL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/WienerTauberianL1.lean) · 7 public theorems · 6 definitions · 1,460 lines

This module establishes the full Wiener $L^1(\mathbb{R})$ Tauberian theorem and $L^1$-ideal density theorem for an arbitrary integrable kernel $K \in L^1(\mathbb{R})$ whose Fourier transform $\widehat{K}(\xi)$ is everywhere nonvanishing, without requiring smoothness of $\widehat{K}$.

**Main declarations**

- `MeasureTheory.Integrable.exists_integral_norm_convolution_sub_lt_of_fourier_ne_zero`: if $K \in L^1(\mathbb{R})$ has $\widehat{K}(\xi) \neq 0$ for every $\xi \in \mathbb{R}$, then the convolution ideal $\{K \star g : g \in L^1(\mathbb{R})\}$ is dense in $L^1(\mathbb{R})$.
- `MeasureTheory.Integrable.exists_integral_norm_sum_translate_sub_lt_of_fourier_ne_zero`: under the same hypotheses, finite linear combinations of translates of $K$ are dense in $L^1(\mathbb{R})$.
- `MeasureTheory.Integrable.ae_eq_zero_of_integral_sub_mul_eq_zero_of_fourier_ne_zero`: Wiener's $L^1$ Tauberian theorem for essentially bounded measurable functions $\phi \in L^\infty(\mathbb{R})$ satisfying $\int_{\mathbb{R}} K(v - u)\,\phi(u)\,du = 0$ for all $v \in \mathbb{R}$.
- `MeasureTheory.Integrable.ae_eq_zero_of_integral_sub_mul_eq_zero_of_norm_le`: pointwise-bounded variant of Wiener's $L^1$ Tauberian theorem.
- `MeasureTheory.Integrable.ae_eq_zero_of_integral_sub_mul_eq_zero_real`: real-valued version for $K \in L^1(\mathbb{R}; \mathbb{R})$ and $\phi \in L^\infty(\mathbb{R}; \mathbb{R})$.
- `MeasureTheory.gaussian_ae_eq_zero_of_integral_sub_mul_eq_zero`: corollary for the Gaussian kernel $K(x) = e^{-x^2}$.
- `MeasureTheory.exists_integrable_fourier_zero_and_const_one_convolution_zero`: counterexample showing that the theorem fails when $\widehat{K}$ vanishes at $0$.

**Literature-linked results**

- *theorem, close match* — Ideal density in L1(R) and Tauberian equivalence for arbitrary integrable kernels with nowhere-vanishing Fourier transform. (7 declarations; Wiener 1932; Pitt 1938)

**Sources**: [Korevaar 2010](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory: A Century of Developments*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Pitt 1938](https://doi.org/10.1112/plms/s2-44.4.243), *General Tauberian Theorems*


### Cylindrical Potentials, Fourier-Slice Theorem, and X-Ray Injectivity

`PaperLib.Analysis.Fourier.XRayInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/XRayInjectivity.lean) · 46 public theorems · 4 definitions · 709 lines

Let `E` be a real inner product space and `ω ∈ E` a unit vector. This module develops the orthogonal projection onto `ωᗮ`, the associated degenerate cylindrical quadratic potential, and the `L¹` Fourier-slice and X-ray injectivity theorems tested against compactly supported continuous functions:

1. **Orthogonal projection onto `ωᗮ`**: `TauCeti.orthoProjPerp ω x = x - ⟪x, ω⟫_ℝ • ω` and its continuous linear realization `TauCeti.orthoProjPerpCLM ω`, together with idempotency, self-adjointness, orthogonality to `ω`, invariance along `ℝ • ω`, smoothness, and vanishing determinant when `‖ω‖ = 1` in finite dimensions.
2. **Cylindrical quadratic potential**: `TauCeti.cylindricalPotential ω x = (1 / 2) * ‖orthoProjPerp ω x‖ ^ 2`, a globally convex `C^∞` function whose gradient is `orthoProjPerp ω` when `‖ω‖ = 1` and whose Aleksandrov Monge–Ampère measure vanishes on every open convex set `Ω ⊆ E`.
3. **Directional X-ray transform and Fubini / Fourier-slice identities**: `TauCeti.xrayTransform g ω x = ∫ s : ℝ, g (orthoProjPerp ω x + s • ω)` satisfies the projected test-function Fubini identity `∫ x, ψ (orthoProjPerp ω x) * g x = ∫ y : (ℝ ∙ ω)ᗮ, ψ y * xrayTransform g ω y` and the Fourier-slice identity identifying `𝓕 (fun x ↦ (g x : ℂ)) ξ` for `⟪ξ, ω⟫_ℝ = 0` with the `(ℝ ∙ ω)ᗮ`-Fourier integral of `xrayTransform g ω`.
4. **Projected-test X-ray injectivity on `L¹(E)`**: if `g ∈ L¹(E)` has vanishing projected test integrals `∫ x, ψ (orthoProjPerp ω x) * g x = 0` for all `ψ : C_c(E, ℝ)`, then its X-ray transform along `ω` vanishes almost everywhere on `(ℝ ∙ ω)ᗮ` and its Fourier transform vanishes on `ωᗮ`. Consequently, in dimension `2 ≤ Module.finrank ℝ E`, vanishing of these projected test integrals for every unit vector `ω` forces `g =ᵐ[volume] 0`, and two integrable functions on a measurable set `Ω` with identical projected test integrals agree almost everywhere on `Ω`.
5. **Non-vacuity and sharpness witnesses**: a concrete witness on `EuclideanSpace ℝ (Fin 2)` for `cylindricalPotential` (explicit value, gradient, and zero Monge–Ampère measure on the open unit disk), and a one-dimensional counterexample on `ℝ` (`Module.finrank ℝ ℝ = 1`) refuting X-ray injectivity without the hypothesis `2 ≤ Module.finrank ℝ E`.

**Main declarations**

- `TauCeti.orthoProjPerp`, `TauCeti.orthoProjPerp_def`, `TauCeti.orthoProjPerp_apply`, `TauCeti.orthoProjPerpCLM`, `TauCeti.orthoProjPerp_orthoProjPerp`, `TauCeti.inner_orthoProjPerp_left`, `TauCeti.inner_orthoProjPerp_right`, `TauCeti.inner_orthoProjPerp_self`, `TauCeti.orthoProjPerp_eq_self_of_inner_eq_zero`, `TauCeti.continuous_orthoProjPerp`, `TauCeti.measurable_orthoProjPerp`, `TauCeti.det_orthoProjPerpCLM`.
- `TauCeti.cylindricalPotential`, `TauCeti.cylindricalPotential_def`, `TauCeti.cylindricalPotential_apply`, `TauCeti.convexOn_cylindricalPotential`, `TauCeti.convexOn_univ_cylindricalPotential`, `TauCeti.contDiff_cylindricalPotential`, `TauCeti.hasGradientAt_cylindricalPotential`, `TauCeti.gradient_cylindricalPotential`, `TauCeti.mongeAmpereMeasure_ite_cylindricalPotential_eq_zero`.
- `TauCeti.xrayTransform`, `TauCeti.xrayTransform_def`, `TauCeti.xrayTransform_apply`, `TauCeti.integrable_xrayTransform_restrict_orthogonal`, `TauCeti.integral_comp_orthoProjPerp_mul_eq`, `TauCeti.integral_compactlySupported_comp_orthoProjPerp_mul_eq`, `TauCeti.fourier_ofReal_eq_integral_xrayTransform`.
- `TauCeti.xrayTransform_ae_eq_zero_of_forall_integral_comp_orthoProjPerp_mul_eq_zero`, `TauCeti.fourier_ofReal_eq_zero_of_forall_integral_comp_orthoProjPerp_mul_eq_zero`, `TauCeti.ae_eq_zero_of_forall_integral_comp_orthoProjPerp_mul_eq_zero`, `TauCeti.ae_eq_restrict_of_forall_setIntegral_comp_orthoProjPerp_mul_eq`, `TauCeti.ae_eq_zero_euclideanSpace_of_forall_integral_comp_orthoProjPerp_mul_eq_zero`.
- `TauCeti.cylindricalPotential_witness_fin2`, `TauCeti.exists_integrable_not_ae_zero_forall_integral_orthoProjPerp_mul_eq_zero`.

**Literature-linked results**

- *theorem, close match* — L1 Fourier-slice identity and injectivity of the X-ray transform against compactly supported test functions. (46 declarations; Agranovsky & Quinto 1996; Greenleaf & Uhlmann 1989)

**Sources**: [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Hansen, Jørgensen & Lionheart 2021](https://doi.org/10.1137/1.9781611976670), *Computed Tomography: Algorithms, Insight, and Just Enough Theory*; [Agranovsky & Quinto 1996](https://doi.org/10.1006/jfan.1996.0090), *Injectivity Sets for the Radon Transform over Circles and Complete Systems of Radial Functions*; [Greenleaf & Uhlmann 1989](https://doi.org/10.1215/s0012-7094-89-05811-0), *Nonlocal inversion formulas for the X-ray transform*


### Real-Exponent Müntz–Szász and Zalik's Gaussian-Translate Completeness Theorems

`PaperLib.Analysis.Fourier.ZalikMuntzSzasz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/ZalikMuntzSzasz.lean) · 12 public theorems · 6 definitions · 1,477 lines

This module completes the real-exponent Müntz–Szász completeness theorem on compact positive intervals $[A, B]$ ($0 < A < B$) in $C([A, B], \mathbb{C})$ and $L^p([A, B], \mathbb{C})$ ($1 \le p < \infty$) by proving the necessity of the divergence condition $\sum_{\omega \in \Omega \setminus \{0\}} |\omega|^{-1} = \infty$, and deduces Zalik's completeness theorem for countable families of Gaussian translates $\{t \mapsto e^{-c(t - \omega)^2} : \omega \in \Omega\}$ on $[a, b]$ ($a < b$, $c > 0$).

**Main declarations**

- `MuntzSzasz.exists_continuous_weight_orthogonal_rpow`, `MuntzSzasz.dense_span_rpow_Icc_iff_*`: damped Weierstrass weight and real-exponent M\"untz--Sz\'asz completeness in $C([A, B])$ and $L^p([A, B])$.
- `Gabor.gaussianTranslateContinuousMap*`, `Gabor.gaussianTranslateLp*`, `Gabor.not_summable_inv_abs_sub`, `Gabor.dense_span_gaussian_translate_Icc_iff_*`, `Gabor.dense_span_gaussian_translate_Icc_nat`, `Gabor.not_dense_span_gaussian_translate_Icc_two_pow`: Gaussian translates, divergence shift invariance, Zalik's theorem, and dense/non-dense witnesses.

**Literature-linked results**

- *theorem, close match* — Necessity of reciprocal divergence for Müntz–Szász and Gaussian-translate completeness on [A, B]. (12 declarations; Borwein & Erdélyi 1997; Luxemburg & Korevaar 1971)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Korevaar 2010](https://doi.org/10.1007/978-3-662-10225-1), *Tauberian Theory: A Century of Developments*; [Borwein & Erdélyi 1997](https://doi.org/10.1090/s0894-0347-97-00225-7), *Generalizations of Müntz’s Theorem via a Remez-type inequality for Müntz spaces*; [Borwein & Erdélyi 1996](https://doi.org/10.1112/jlms/54.1.102), *The Full Müntz Theorem in C[0, 1] and L1[0, 1]*; [Luxemburg & Korevaar 1971](https://doi.org/10.1090/s0002-9947-1971-0281929-0), *Entire functions and Müntz-Szász type approximation*


### Rudin's Zero-Exponential-Type Entire Polynomial Theorem

`PaperLib.Analysis.Fourier.ZeroExponentialType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Fourier/ZeroExponentialType.lean) · 23 public theorems · 2 definitions · 871 lines

An entire function $F : \mathbb{C}^n \to \mathbb{C}$ is said to have *zero exponential type of polynomial growth* (in the sense of the Paley–Wiener–Schwartz theorem) if for every $\varepsilon > 0$ there exist $N \in \mathbb{Z}$ and $\gamma \in \mathbb{R}$ such that $$|F(z)| \le \gamma (1 + \|z\|)^N e^{\varepsilon \|\mathrm{Im}\, z\|} \qquad (\forall z \in \mathbb{C}^n).$$

**Main declarations**

- `Complex.HasSlowZeroExponentialTypeOne`, `Complex.HasSlowZeroExponentialType`: growth predicates for univariate and multivariate entire functions of zero exponential type with polynomial growth.
- `Complex.exists_polynomial_of_differentiable_poly_growth`: 1D entire functions of polynomial growth of degree $\le d$ are polynomials of degree $\le d$.
- `Complex.norm_le_of_upperHalfPlane_hasSlowZeroExponentialTypeOne`: half-plane Phragmén–Lindelöf propagation of polynomial growth from $\mathbb{R}$ to $\{z \in \mathbb{C} : \mathrm{Im}\, z \ge 0\}$.
- `Complex.exists_polynomial_of_differentiable_real_poly_growth`, `Complex.exists_polynomial_of_differentiable_hasSlowZeroExponentialTypeOne`, `Complex.differentiable_and_hasSlowZeroExponentialTypeOne_iff_exists_polynomial`: 1D Rudin zero-exponential-type theorem and characterization.
- `Complex.exists_mvPolynomial_of_differentiable_hasSlowZeroExponentialType`, `Complex.differentiable_and_hasSlowZeroExponentialType_iff_exists_mvPolynomial`: Rudin's $n$-variable zero-exponential-type entire polynomial theorem and full characterization.
- `Complex.exists_nonconst_mvPolynomial_hasSlowZeroExponentialType`, `Complex.not_hasSlowZeroExponentialTypeOne_exp_I_mul`, `Complex.not_hasSlowZeroExponentialType_exp_I_mul_coord`: positive witness and univariate / multivariate sharpness counterexamples based on $z \mapsto e^{iz}$ (entire, bounded on $\mathbb{R}$, exponential type $1$, not a polynomial).

**Literature-linked results**

- *theorem, close match* — Polynomial characterization of entire functions having zero exponential type and polynomial boundary growth. (23 declarations; Rudin 1990; Luxemburg & Korevaar 1971)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Luxemburg & Korevaar 1971](https://doi.org/10.1090/s0002-9947-1971-0281929-0), *Entire functions and Müntz-Szász type approximation*


