# Torus Sobolev

Area `PaperLib.Analysis.TorusSobolev` of DeepMind's PaperLib: 23 modules, 1,064 public theorems, 203 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 67 | Complex Periodic Sobolev Spaces on Scaled Tori: Basic Theory |
| `DiffusionSemigroup` | 44 | Periodic Diffusion Semigroup and Parabolic Smoothing on Scaled Tori |
| `FracSobolevProduct` | 37 | Pointwise Sobolev Algebra and Tame Product on the Unit Torus |
| `Fractional` | 80 | Real-Order Periodic Sobolev Spaces on the Unit Torus: Basic Theory |
| `FractionalEmbedding` | 24 | Real-Order Periodic Sobolev Spaces on the Unit Torus: Embedding and Smoothness |
| `FriedrichsCommutator` | 11 | Periodic Lifts and $L^2$ Friedrichs Commutator Estimates on the Unit Circle |
| `MultiIndexDeriv` | 24 | Multi-Index Parameter Derivatives and Leibniz Formula |
| `OneDimCalculus` | 65 | One-Dimensional Periodic Sobolev Calculus on the Unit Circle |
| `Operators` | 35 | Complex Periodic Sobolev Spaces on Scaled Tori: Operators and Multipliers |
| `PeriodicDifferenceQuotient` | 54 | Periodic Sine Difference-Quotient Kernels and Chebyshev Bounds on the Unit Torus |
| `PeriodicMollifier` | 39 | Periodic Friedrichs Spatial Mollifier on `ℝ` |
| `RealCircleOperators` | 35 | One-Dimensional Real Spectral Operators and Separation Witnesses on the Unit Torus |
| `RealFractional` | 76 | Real-Valued Real-Order Periodic Sobolev Spaces on the Unit Torus |
| `SmoothCalculus` | 119 | Smooth Periodic Calculus, Differential Operators, and Trigonometric Modes on Scaled Tori |
| `SobolevAlgebra` | 89 | Complex Periodic Sobolev Spaces on Scaled Tori: Algebra, Embedding, and Exponential |
| `SobolevLeibniz` | 53 | Complex Periodic Sobolev Spaces on Scaled Tori: Smooth Embeddings and Leibniz Calculus |
| `SpectralMollifier` | 32 | Spectral Sobolev Mollifiers on the 1D Unit Torus |
| `SplitBracketConv` | 31 | Split Frequency Brackets and Tame Sequence Convolution Algebra |
| `SplitSobolevNorm` | 66 | Split Sobolev Norms, Frequency Cutoffs, Symmetries, and Interpolation |
| `TrigonometricDensity` | 13 | Trigonometric Polynomial and Smooth Periodic Function Density on Scaled Tori |
| `WeightedParamMoser` | 9 | Weighted Parameter and Sobolev Moser Composition Estimates |
| `WeightedParamProduct` | 18 | Weighted Parameter Algebra, Sobolev Tame Products, and Difference Quotients |
| `WeightedParamSpace` | 43 | Weighted Parameter Spaces `W^{q,∞,γ}(O, E)` and `W^{q,∞,γ}(O, H^s)` |

### Complex Periodic Sobolev Spaces on Scaled Tori: Basic Theory

`PaperLib.Analysis.TorusSobolev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/Basic.lean) · 67 public theorems · 15 definitions · 847 lines

This module develops complex $L^2$ scaling, complex Parseval/Plancherel identities, the torus rescaling equivalence `UnitAddTorus (Fin d) ≃+ (Fin d → AddCircle L)`, complex Fourier synthesis, and the complex periodic Sobolev Hilbert spaces `TorusSobolev d L m` ($H^m(\mathbb{T}^d_L; \mathbb{C})$) on `UnitAddTorus (Fin d)` with `periodicBoxMeasure d L`, together with inclusions `toL2`/`toLower`, coefficient functionals `coeffCLM`, embedded characters `monomial`, and finite-frequency truncations `freqTrunc`.

**Main declarations**

- `UnitAddTorus.mFourierCoeff_congr_ae`: a.e. congruence of multivariate Fourier coefficients.
- `UnitAddTorus.torusComplexL2ToVolCLE`, `UnitAddTorus.inner_complex_periodicBoxMeasure_eq`, `UnitAddTorus.norm_sq_complex_periodicBoxMeasure_eq`, `UnitAddTorus.hasSum_inner_complex_periodicBoxMeasure`, `UnitAddTorus.hasSum_norm_sq_complex_periodicBoxMeasure`, `UnitAddTorus.eq_of_mFourierCoeff_eq_periodic`, `UnitAddTorus.ofFourierCoeffsL2`: complex $L^2$ scaling, Parseval/Plancherel, uniqueness, and synthesis on `Lp ℂ 2 (periodicBoxMeasure d L)`.
- `UnitAddTorus.torusScaledEquiv`: `UnitAddTorus (Fin d) ≃+ (Fin d → AddCircle L)`.
- `UnitAddTorus.MemTorusSobolev`, `UnitAddTorus.TorusSobolev`, `UnitAddTorus.TorusSobolev.toSeq`, `UnitAddTorus.TorusSobolev.hasSum_inner`, `UnitAddTorus.TorusSobolev.hasSum_norm_sq`, `UnitAddTorus.TorusSobolev.norm_sq_eq_tsum`, `UnitAddTorus.TorusSobolev.toL2`, `UnitAddTorus.TorusSobolev.toLower`, `UnitAddTorus.TorusSobolev.coeffCLM`, `UnitAddTorus.TorusSobolev.ofFourierCoeffs`, `UnitAddTorus.TorusSobolev.monomial`, `UnitAddTorus.TorusSobolev.freqTrunc`, `UnitAddTorus.TorusSobolev.tendsto_freqTrunc`, `UnitAddTorus.TorusSobolev.dense_range_toLower`, `UnitAddTorus.TorusSobolev.dense_range_toL2`: complex periodic Sobolev Hilbert spaces, embeddings, synthesis, and density.

**Literature-linked results**

- *theorem, close match* — Proves scaled Parseval/Plancherel identities, completeness of H^m(T^d_L), density of frequency truncations, and inclusion maps between orders. (67 declarations; Brezis 2010; Schneider & Uschmajew 2013)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*


### Periodic Diffusion Semigroup and Parabolic Smoothing on Scaled Tori

`PaperLib.Analysis.TorusSobolev.DiffusionSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/DiffusionSemigroup.lean) · 44 public theorems · 5 definitions · 1,176 lines

This module constructs the complex-parameter periodic diffusion semigroup `UnitAddTorus.torusDiffusionSemigroup` on the complex periodic Sobolev Hilbert spaces `UnitAddTorus.TorusSobolev d L m` ($H^m(\mathbb{T}^d_L; \mathbb{C})$), generated by `V I + z Δ_L` with `V : ℝ` and `z : ℂ` satisfying `0 ≤ z.re` (covering the heat equation at `V = 0, z = 1`, damped/amplified diffusion, and the free Schrödinger group at `V = 0, z = i`).

**Main declarations**

- `UnitAddTorus.torusDiffusionSymbol`, `UnitAddTorus.torusDiffusionSymbol_def`, `UnitAddTorus.torusDiffusionSymbol_apply`, `UnitAddTorus.torusDiffusionSymbol_zero`, `UnitAddTorus.torusDiffusionSymbol_add`, `UnitAddTorus.norm_torusDiffusionSymbol_eq`, `UnitAddTorus.norm_torusDiffusionSymbol_le`, `UnitAddTorus.one_add_periodicFreqSq_mul_norm_torusDiffusionSymbol_le`: exponential Fourier symbol `exp ((V - z * |2π k / L|²) * t)` and quantitative decay/smoothing estimates.
- `UnitAddTorus.torusDiffusionOp`, `UnitAddTorus.mFourierCoeff_torusDiffusionOp`, `UnitAddTorus.norm_torusDiffusionOp_le`, `UnitAddTorus.opNorm_torusDiffusionOp_le`, `UnitAddTorus.torusDiffusionOp_zero`, `UnitAddTorus.torusDiffusionOp_add`, `UnitAddTorus.toLower_torusDiffusionOp`, `UnitAddTorus.tendsto_torusDiffusionOp_zero`: bounded diffusion operators on `TorusSobolev d L m`, semigroup laws, and strong continuity at `0`.
- `UnitAddTorus.torusDiffusionSemigroup`, `UnitAddTorus.torusDiffusionSemigroup_apply`, `UnitAddTorus.realOperator_torusDiffusionSemigroup`, `UnitAddTorus.hasGrowthBound_torusDiffusionSemigroup`, `UnitAddTorus.isComplexLinear_torusDiffusionSemigroup`, `UnitAddTorus.complexLinearOperator_torusDiffusionSemigroup`: strongly continuous complex-linear semigroup bundle on `TorusSobolev d L m` and its growth bound.
- `UnitAddTorus.torusDiffusionGenOp`, `UnitAddTorus.mFourierCoeff_torusDiffusionGenOp`, `UnitAddTorus.torusDiffusionGenOp_apply`, `UnitAddTorus.tendsto_diffQuot_torusDiffusionSemigroup`, `UnitAddTorus.toLower_mem_complexDomain_torusDiffusionSemigroup`, `UnitAddTorus.complexGenerator_torusDiffusionSemigroup_apply`, `UnitAddTorus.mem_complexDomain_torusDiffusionSemigroup_iff_of_ne_zero`, `UnitAddTorus.isClassicalSolution_torusDiffusionSemigroup`, `UnitAddTorus.hasDerivWithinAt_torusDiffusionSemigroup`, `UnitAddTorus.hasDerivAt_torusDiffusionOp`: infinitesimal generator `V I + z Δ_L`, exact generator domain characterization for `z ≠ 0`, and classical Cauchy-problem solutions.
- `UnitAddTorus.torusDiffusionSmoothOp`, `UnitAddTorus.mFourierCoeff_torusDiffusionSmoothOp`, `UnitAddTorus.toLower_torusDiffusionSmoothOp`, `UnitAddTorus.norm_torusDiffusionSmoothOp_le`, `UnitAddTorus.norm_torusDiffusionSmoothOp_heat_le`, `UnitAddTorus.tendsto_toLower_torusDiffusionSmoothOp_zero`: parabolic `H^m → H^{m+2}` smoothing for `0 < z.re`, `0 < t`, heat specialization, and `t → 0⁺` convergence.
- `UnitAddTorus.witness_diffusion_two_pi_dim1`: concrete spectral decay and growth witnesses on `d = 1, L = 2 * π, m = 0`.

**Literature-linked results**

- *theorem, close match* — Establishes semigroup multiplicativity, strong continuity at t = 0, quantitative H^m to H^{m+2} parabolic smoothing, and explicit 1D witnesses. (44 declarations; Brezis 2010; Auscher & Martell 2006)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Auscher & Martell 2006](https://doi.org/10.1016/j.aim.2006.10.002), *Weighted norm inequalities, off-diagonal estimates and elliptic operators. Part I: General operator theory and weights*


### Pointwise Sobolev Algebra and Tame Product on the Unit Torus

`PaperLib.Analysis.TorusSobolev.FracSobolevProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/FracSobolevProduct.lean) · 37 public theorems · 6 definitions · 994 lines

Develops the pointwise product algebra `sobolevMul` on `FracSobolev d s` in the supercritical regime `(Fintype.card d : ℝ) / 2 < s`, the `H^{s₀} × H^0 → H^0` product `sobolevMulL2`, pointwise identification with `sobolevRep` and `toContinuousMapCLM`, constant Sobolev functions `constSobolev`, tame product inequalities in both the canonical norm and `splitNorm`, and preservation of reality and parity symmetries (`IsRealSym`, `IsEvenSym`, `IsOddSym`).

**Main declarations**

- `UnitAddTorus.FracSobolev.sobolevMul`, `UnitAddTorus.FracSobolev.sobolevMulCLM`, `UnitAddTorus.FracSobolev.toLower_sobolevMul`, `UnitAddTorus.FracSobolev.sobolevMul_comm`, `UnitAddTorus.FracSobolev.sobolevMul_assoc`.
- `UnitAddTorus.FracSobolev.sobolevRep_sobolevMul`, `UnitAddTorus.FracSobolev.toContinuousMap_sobolevMul`, `UnitAddTorus.FracSobolev.val_sobolevMul_ae_eq`.
- `UnitAddTorus.FracSobolev.norm_sobolevMul_le_tame`, `UnitAddTorus.FracSobolev.splitNorm_sobolevMul_le`.
- `UnitAddTorus.FracSobolev.sobolevMulL2`, `UnitAddTorus.FracSobolev.sobolevMulL2CLM`, `UnitAddTorus.FracSobolev.norm_sobolevMulL2_le`, `UnitAddTorus.FracSobolev.splitNorm_sobolevMulL2_le`, `UnitAddTorus.FracSobolev.toLower_sobolevMul_eq_sobolevMulL2`, `UnitAddTorus.FracSobolev.val_sobolevMulL2_ae_eq`.
- `UnitAddTorus.FracSobolev.constSobolev`, `UnitAddTorus.FracSobolev.sobolevRep_constSobolev`, `UnitAddTorus.FracSobolev.sobolevMul_constSobolev_one`, `UnitAddTorus.FracSobolev.constSobolev_one_sobolevMul`.
- `UnitAddTorus.FracSobolev.IsRealSym.sobolevMul`, `UnitAddTorus.FracSobolev.IsEvenSym.sobolevMul`, `UnitAddTorus.FracSobolev.IsOddSym.sobolevMul_even`, `UnitAddTorus.FracSobolev.IsEvenSym.sobolevMul_odd`, `UnitAddTorus.FracSobolev.IsOddSym.sobolevMul_odd`.

**Literature-linked results**

- *theorem, close match* — Proves tame Sobolev product bounds ||uv||_{H^s} &lt;= C(||u||_{H^{s_0}} ||v||_{H^s} + ||u||_{H^s} ||v||_{H^{s_0}}) and parity preservation. (37 declarations; Cruz-Uribe & Naibo 2016; Schneider & Uschmajew 2013)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Cruz-Uribe & Naibo 2016](https://doi.org/10.57262/die/1465912605), *Kato-Ponce inequalities on weighted and variable Lebesgue spaces*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*


### Real-Order Periodic Sobolev Spaces on the Unit Torus: Basic Theory

`PaperLib.Analysis.TorusSobolev.Fractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/Fractional.lean) · 80 public theorems · 22 definitions · 1,479 lines

Constructs the real-order periodic Sobolev spaces $H^s(\mathbb{T}^d)$ on `UnitAddTorus d = (ℝ / ℤ)^d` (`[Fintype d]`) with normalized Haar probability measure `volume`. `MemFracSobolev s f` characterizes `f : Lp ℂ 2 volume` with `Summable fun k : d → ℤ ↦ torusBracketSq k ^ s * ‖mFourierCoeff f k‖ ^ 2`, where `torusBracketSq k = 1 + ∑ i : d, (k i : ℝ) ^ 2`. `FracSobolev d s` wraps `val : Lp ℂ 2 volume` and `mem : MemFracSobolev s val`. Via `toSeq : FracSobolev d s →ₗᵢ[ℂ] lp (fun _ : d → ℤ ↦ ℂ) 2`, it is a complex inner product space for all `s : ℝ` and a complete complex Hilbert space for `0 ≤ s` (while for `s < 0` with `Nonempty d`, it models the dense `L²` subspace with the `H^s` norm). Includes `C^m`/`C^∞` regularity embeddings, fractional Fourier multipliers, a two-way bridge to `UnitAddTorus.PeriodicSobolev d 1 m`, and witnesses on `UnitAddTorus (Fin 2)`.

**Main declarations**

- `UnitAddTorus.torusBracketSq`, `UnitAddTorus.torusBracketSq_def`, `UnitAddTorus.torusBracketSq_apply`, `UnitAddTorus.torusBracketSq_zero`, `UnitAddTorus.torusBracketSq_neg`, `UnitAddTorus.one_le_torusBracketSq`, `UnitAddTorus.torusBracketSq_pos`, `UnitAddTorus.one_add_norm_sq_le_torusBracketSq`, `UnitAddTorus.torusBracketSq_le_one_add_card_mul_norm_sq`: squared weights and bounds.
- `UnitAddTorus.MemFracSobolev`, `UnitAddTorus.memFracSobolev_def`, `UnitAddTorus.memFracSobolev_iff`, `UnitAddTorus.memFracSobolev_zero_order`, `UnitAddTorus.memFracSobolev_zero`, `UnitAddTorus.MemFracSobolev.add`, `UnitAddTorus.MemFracSobolev.smul`, `UnitAddTorus.MemFracSobolev.neg`, `UnitAddTorus.MemFracSobolev.sub`, `UnitAddTorus.MemFracSobolev.of_le`, `UnitAddTorus.continuous_of_contDiff_lift`, `UnitAddTorus.memFracSobolev_nat_of_contDiff`, `UnitAddTorus.memFracSobolev_of_smoothFunctions`: membership and `C^m`/`C^∞` regularity.
- `UnitAddTorus.FracSobolev`, `UnitAddTorus.FracSobolev.toSeqLM`, `UnitAddTorus.FracSobolev.toSeq`, `UnitAddTorus.FracSobolev.hasSum_inner`, `UnitAddTorus.FracSobolev.hasSum_norm_sq`, `UnitAddTorus.FracSobolev.instCompleteSpace`, `UnitAddTorus.FracSobolev.completeSpace_of_nonneg`, `UnitAddTorus.FracSobolev.toL2`, `UnitAddTorus.FracSobolev.toLower`, `UnitAddTorus.FracSobolev.ofCoefficients`, `UnitAddTorus.FracSobolev.mFourierCoeff_ofCoefficients`, `UnitAddTorus.FracSobolev.eq_of_mFourierCoeff_eq`, `UnitAddTorus.FracSobolev.freqTrunc`, `UnitAddTorus.FracSobolev.tendsto_freqTrunc`: Hilbert space, completeness, synthesis, and density.
- `UnitAddTorus.memFracSobolev_scalarMultiplierCLM`, `UnitAddTorus.FracSobolev.fracMultiplierCLM`, `UnitAddTorus.FracSobolev.fracMultiplierCLMOfLe`, `UnitAddTorus.FracSobolev.fracMultiplierCLMOfBounded`: fractional Fourier multipliers.
- `UnitAddTorus.mFourierCoeff_ofReal_periodicL2`, `UnitAddTorus.memFracSobolev_ofReal_iff_memPeriodicSobolev`, `UnitAddTorus.PeriodicSobolev.toFracSobolev`, `UnitAddTorus.FracSobolev.toPeriodicSobolevRe`: bridge to `UnitAddTorus.PeriodicSobolev d 1 m`.
- `UnitAddTorus.FracSobolev.singleMode`, `UnitAddTorus.FracSobolev.exists_nonzero_finTwo`, `UnitAddTorus.FracSobolev.exists_memFracSobolev_not_memFracSobolev`, `UnitAddTorus.FracSobolev.exists_zero_not_one_finTwo`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes Hilbert completeness, smoothing/bounded Fourier multiplier theorems, and strict inclusion separation across distinct Sobolev exponents. (80 declarations; Brezis 2010; Schneider & Uschmajew 2013)

**Sources**: [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*


### Real-Order Periodic Sobolev Spaces on the Unit Torus: Embedding and Smoothness

`PaperLib.Analysis.TorusSobolev.FractionalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/FractionalEmbedding.lean) · 24 public theorems · 6 definitions · 1,175 lines

Supercritical Sobolev embedding $H^s(\mathbb{T}^d) \hookrightarrow C^k(\mathbb{T}^d)$ for $s > d/2 + k$, sharpness at the critical threshold $s = d/2 + k$ ($d \ge 1$), and exact characterization of smooth functions $C^\infty(\mathbb{T}^d) = \bigcap_{s \in \mathbb{R}} H^s(\mathbb{T}^d)$ on `UnitAddTorus d = (ℝ / ℤ)^d` (`[Fintype d]`).

**Main declarations**

- `UnitAddTorus.summable_torusBracketSq_rpow_neg`: lattice summability of `torusBracketSq k ^ (-r)` for `(Fintype.card d : ℝ) / 2 < r`.
- `UnitAddTorus.summable_one_add_norm_pow_mul_norm_mFourierCoeff`, `UnitAddTorus.tsum_one_add_norm_pow_mul_norm_mFourierCoeff_le`: absolute polynomial Fourier summability and explicit Cauchy–Schwarz bound for `(k : ℝ) + (Fintype.card d : ℝ) / 2 < s`.
- `UnitAddTorus.sobolevRep`, `UnitAddTorus.sobolevRep_def`, `UnitAddTorus.sobolevRep_apply`, `UnitAddTorus.sobolevRep_add`, `UnitAddTorus.sobolevRep_smul`, `UnitAddTorus.continuous_sobolevRep`, `UnitAddTorus.mFourierCoeff_sobolevRep`, `UnitAddTorus.sobolevRep_ae_eq`, `UnitAddTorus.norm_sobolevRep_le`, `UnitAddTorus.contDiff_sobolevRep_lift`, `UnitAddTorus.exists_contDiff_eq_ae_of_memFracSobolev`, `UnitAddTorus.exists_norm_iteratedFDeriv_sobolevRep_le`, `UnitAddTorus.FracSobolev.toContinuousMapCLM`, `UnitAddTorus.FracSobolev.toContinuousMapCLM_apply`, `UnitAddTorus.FracSobolev.toContinuousMapCLM_ae_eq`, `UnitAddTorus.FracSobolev.toContinuousMapCLM_injective`, `UnitAddTorus.FracSobolev.norm_toContinuousMapCLM_le`: canonical Fourier representative $u_{\mathrm{rep}}$, $C^k$ periodic lift regularity, uniform derivative bounds, and the continuous injective embedding `FracSobolev d s →L[ℂ] C(UnitAddTorus d, ℂ)`.
- `UnitAddTorus.exists_memFracSobolev_critical_not_ae_contDiff`, `UnitAddTorus.exists_memFracSobolev_half_card_not_ae_continuous`, `UnitAddTorus.exists_memFracSobolev_one_finTwo_not_ae_continuous`: sharpness counterexamples at the critical order $s = d/2 + k$ (`Nonempty d`).
- `UnitAddTorus.exists_smoothFunctions_ae_eq_iff_forall_memFracSobolev`, `UnitAddTorus.exists_smoothFunctions_ae_eq_iff_forall_memFracSobolev_nat`, `UnitAddTorus.mem_smoothFunctions_iff_forall_memFracSobolev_coeff`: exact characterization of `TauCeti.UnitAddTorus.smoothFunctions d` via all real (or integer) Sobolev orders.

**Literature-linked results**

- *theorem, close match* — Proves uniform convergence of Fourier series for s > d/2 + k, C^k regularity, and sharpness counterexamples at the borderline s = d/2 + k. (24 declarations; Fan, Shen & Zhao 2001; Rudin 1959)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Fan, Shen & Zhao 2001](https://doi.org/10.1006/jmaa.2001.7618), *Sobolev Embedding Theorems for Spaces Wk,p(x)(Ω)*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*


### Periodic Lifts and $L^2$ Friedrichs Commutator Estimates on the Unit Circle

`PaperLib.Analysis.TorusSobolev.FriedrichsCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/FriedrichsCommutator.lean) · 11 public theorems · 3 definitions · 977 lines

Lifts $L^2(\mathbb{R}/\mathbb{Z})$ functions to $1$-periodic locally integrable functions on `ℝ` via `UnitAddTorus.periodicLift`, proves torus-interval integral identities, uniform and $L^2$ Friedrichs commutator estimates `tendsto_realPeriodicMollifyDeriv_mul_comm_uniform` and `tendsto_realPeriodicMollifyDeriv_mul_periodicLift_L2`, and $L^2$ convergence of spatial mollification.

**Main declarations**

- `UnitAddTorus.periodicLift`, `UnitAddTorus.periodicLift_def`, `UnitAddTorus.periodicLift_apply`, `UnitAddTorus.periodic_periodicLift`, `UnitAddTorus.intervalIntegrable_periodicLift`, `UnitAddTorus.locallyIntegrable_periodicLift`, `UnitAddTorus.integral_unitAddTorus_finOne`, `UnitAddTorus.intervalIntegral_sq_periodicLift`.
- `UnitAddTorus.tendsto_realPeriodicMollifyDeriv_mul_comm_uniform`, `UnitAddTorus.realPeriodicMollify_periodicLift_comm_le`, `UnitAddTorus.tendsto_realPeriodicMollify_periodicLift_L2`, `UnitAddTorus.tendsto_realPeriodicMollifyDeriv_mul_periodicLift_L2`.

**Literature-linked results**

- *theorem, close match* — Establishes L^2 convergence of spatial Friedrichs mollifications and proves Friedrichs commutator vanishing for Lipschitz transport coefficients. (11 declarations; Evans & Gariepy 2015; Hörmander 1963)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Tadmor 2007](https://doi.org/10.1017/s0962492906320016), *Filters, mollifiers and the computation of the Gibbs phenomenon*; [Hörmander 1963](https://doi.org/10.1007/978-3-642-46175-0), *Linear Partial Differential Operators*


### Multi-Index Parameter Derivatives and Leibniz Formula

`PaperLib.Analysis.TorusSobolev.MultiIndexDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/MultiIndexDeriv.lean) · 24 public theorems · 7 definitions · 625 lines

Develops coordinate multi-index differential operators `multiIdxDeriv` within open subsets `O ⊆ (Fin p → ℝ)` taking values in real normed vector spaces, multi-index sets `multiIdxSet`, binomial coefficients `multiIdxChoose`, composition with continuous linear maps, and the general bilinear multi-index Leibniz formula.

**Main declarations**

- `UnitAddTorus.multiIdxOrder`, `UnitAddTorus.multiIdxBasis`, `UnitAddTorus.multiIdxDeriv`, `UnitAddTorus.multiIdxLe`, `UnitAddTorus.multiIdxChoose`, `UnitAddTorus.multiIdxSet`.
- `ContinuousLinearMap.multiIdxDeriv_comp_left`, `LinearIsometry.norm_multiIdxDeriv_comp_left`, `ContinuousLinearMap.multiIdxDeriv_bilinear`.

**Literature-linked results**

- *theorem, close match* — Proves Schwartz symmetry, additivity, scaling, and the general multi-index Leibniz product formula for bilinear pairings. (24 declarations; Krantz & Parks 2012; Hörmander 1963)

**Sources**: [Munkres 2018](https://doi.org/10.1201/9780429494147), *Analysis on Manifolds*; [Krantz & Parks 2012](https://doi.org/10.1007/978-1-4614-5981-1), *The Implicit Function Theorem*; [Hörmander 1963](https://doi.org/10.1007/978-3-642-46175-0), *Linear Partial Differential Operators*


### One-Dimensional Periodic Sobolev Calculus on the Unit Circle

`PaperLib.Analysis.TorusSobolev.OneDimCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/OneDimCalculus.lean) · 65 public theorems · 6 definitions · 1,451 lines

This module develops one-dimensional periodic Sobolev calculus on `UnitAddTorus.PeriodicSobolev 1 1 m` ($H^m_{\mathrm{per}}([0, 1])$):

1. Canonical $C^{m-1}$ $1$-periodic representatives `UnitAddTorus.PeriodicSobolev.evalLift`, uniform derivative bounds, classical periodic Rolle and integration-by-parts identities, contraction/isometry bounds, `toLower` and `freqTrunc` compatibility for `derivL`, `helmholtzL`, and `helmholtzInvL`, and the bridge to `Fourier.unitHelmholtzConv`.
2. Banach algebra multiplication `UnitAddTorus.PeriodicSobolev.mul` on $H^m_{\mathrm{per}}([0, 1])$ for $m \ge 1$, with pointwise compatibility, submultiplicative norm bound, Leibniz rule, constant elements, and powers.
3. Non-vacuity and exact trigonometric mode witnesses in $H^2_{\mathrm{per}}([0, 1])$.

**Main declarations**

- `UnitAddTorus.PeriodicSobolev.evalLift`, `UnitAddTorus.PeriodicSobolev.evalLift_def`, `UnitAddTorus.PeriodicSobolev.evalLift_apply`, `UnitAddTorus.PeriodicSobolev.periodic_evalLift`, `UnitAddTorus.PeriodicSobolev.contDiff_evalLift`, `UnitAddTorus.PeriodicSobolev.continuous_evalLift`, `UnitAddTorus.PeriodicSobolev.unitCircleToL2_evalLift`, `UnitAddTorus.PeriodicSobolev.evalLift_ae_eq`, `UnitAddTorus.PeriodicSobolev.exists_norm_iteratedDeriv_evalLift_le`, `UnitAddTorus.PeriodicSobolev.exists_norm_evalLift_le`: smooth $1$-periodic representatives and uniform $C^{m-1}$ derivative bounds.
- `UnitAddTorus.periodic_rolle`, `UnitAddTorus.periodic_integral_deriv_eq_zero`, `UnitAddTorus.periodic_integral_mul_deriv_eq_neg`, `UnitAddTorus.PeriodicSobolev.norm_derivL_le`, `UnitAddTorus.PeriodicSobolev.toLower_derivL`, `UnitAddTorus.PeriodicSobolev.inner_toL2_derivL_eq`, `UnitAddTorus.PeriodicSobolev.inner_toL2_eq_integral_evalLift`, `UnitAddTorus.PeriodicSobolev.integral_evalLift_derivL_eq_zero`, `UnitAddTorus.PeriodicSobolev.hasDerivAt_evalLift`, `UnitAddTorus.PeriodicSobolev.deriv_evalLift`, `UnitAddTorus.PeriodicSobolev.helmholtzL_eq_sub_derivL_comp`, `UnitAddTorus.PeriodicSobolev.helmholtzL_helmholtzInvL`, `UnitAddTorus.PeriodicSobolev.helmholtzInvL_helmholtzL`, `UnitAddTorus.PeriodicSobolev.norm_helmholtzL`, `UnitAddTorus.PeriodicSobolev.norm_helmholtzInvL`, `UnitAddTorus.PeriodicSobolev.evalLift_helmholtzInvL`, `UnitAddTorus.PeriodicSobolev.evalLift_derivL_helmholtzInvL`, `UnitAddTorus.PeriodicSobolev.evalLift_helmholtzL`: classical periodic calculus, spectral differentiation, and Helmholtz operator bridges.
- `UnitAddTorus.PeriodicSobolev.mul`, `UnitAddTorus.PeriodicSobolev.val_mul`, `UnitAddTorus.PeriodicSobolev.evalLift_mul`, `UnitAddTorus.PeriodicSobolev.norm_mul_le`, `UnitAddTorus.PeriodicSobolev.derivL_mul`, `UnitAddTorus.PeriodicSobolev.mul_toLower`, `UnitAddTorus.PeriodicSobolev.const`, `UnitAddTorus.PeriodicSobolev.mulPow`: Banach algebra multiplication, Leibniz rule, constants, and powers on $H^m_{\mathrm{per}}([0, 1])$ ($m \ge 1$).
- `UnitAddTorus.PeriodicSobolev.witness_oneDimCalculus_modes`: concrete trigonometric mode and multiplication witnesses.

**Literature-linked results**

- *theorem, close match* — Proves exact periodic Sobolev derivative rules, product Leibniz formulas, and one-dimensional trigonometric mode evaluations. (65 declarations; Katznelson 2004; Lanczos 2016)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Lanczos 2016](https://doi.org/10.1137/1.9781611974522), *Discourse on Fourier Series*


### Complex Periodic Sobolev Spaces on Scaled Tori: Operators and Multipliers

`PaperLib.Analysis.TorusSobolev.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/Operators.lean) · 35 public theorems · 8 definitions · 861 lines

This module develops general complex Fourier multipliers, spectral coordinate partial derivatives `partialDerivL`, the periodic Laplacian `laplacianL`, integration-by-parts and classical-derivative identities, exact $H^1$ norm decomposition, genuine pointwise character multiplication `mulCharL2` and `mulCharSobolev`, and concrete non-vacuity and sharpness witnesses on `UnitAddTorus.TorusSobolev d L m`.

**Main declarations**

- `UnitAddTorus.torusMultiplierCLM`, `UnitAddTorus.mFourierCoeff_torusMultiplierCLM`, `UnitAddTorus.norm_torusMultiplierCLM_le`, `UnitAddTorus.torusMultiplierCLM_comp`, `UnitAddTorus.inner_toL2_torusMultiplierCLM`, `UnitAddTorus.torusHalfMultiplierCLM`: order-$2s$ and half-order complex Fourier multipliers on `TorusSobolev`.
- `UnitAddTorus.modeFreqL`, `UnitAddTorus.partialDerivL`, `UnitAddTorus.mFourierCoeff_partialDerivL`, `UnitAddTorus.norm_partialDerivL_le`, `UnitAddTorus.inner_toL2_partialDerivL_eq`, `UnitAddTorus.inner_toL2_partialDerivL_monomial`, `UnitAddTorus.partialDerivL_eq_of_hasDerivAt`, `UnitAddTorus.norm_sq_one_eq_L2_add_sum_partialDerivL`: coordinate frequency multipliers, partial derivatives, integration by parts, classical agreement, and exact $H^1$ norm splitting.
- `UnitAddTorus.laplacianL`, `UnitAddTorus.mFourierCoeff_laplacianL`, `UnitAddTorus.laplacianL_eq_sum_partialDerivL`, `UnitAddTorus.inner_toL2_neg_laplacianL`, `UnitAddTorus.inner_toL2_sub_laplacianL_eq`: periodic Laplacian and variational identities.
- `UnitAddTorus.mulCharL2`, `UnitAddTorus.coeFn_mulCharL2`, `UnitAddTorus.norm_mulCharL2`, `UnitAddTorus.mFourierCoeff_mulCharL2`, `UnitAddTorus.adjoint_mulCharL2`, `UnitAddTorus.mulCharSobolev`, `UnitAddTorus.toL2_mulCharSobolev`, `UnitAddTorus.mFourierCoeff_mulCharSobolev`: genuine pointwise multiplication by Fourier characters on $L^2$ and $H^m$.
- `UnitAddTorus.witness_operators_two_pi_dim2`, `UnitAddTorus.exists_L2_not_memTorusSobolev_one`, `UnitAddTorus.exists_torusSobolev_one_not_mem_two`: concrete spectral evaluation and strict separation witnesses $L^2 \setminus H^1$ and $H^1 \setminus H^2$.

**Literature-linked results**

- *theorem, close match* — Proves periodic integration by parts, commuting partial derivatives, norm equivalence via Laplacian powers, and strict order separation. (35 declarations; Ruzhansky & Turunen 2009; Brezis 2010)

**Sources**: [Yosida 1965](https://doi.org/10.1007/978-3-642-52814-9), *Functional Analysis*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Periodic Sine Difference-Quotient Kernels and Chebyshev Bounds on the Unit Torus

`PaperLib.Analysis.TorusSobolev.PeriodicDifferenceQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/PeriodicDifferenceQuotient.lean) · 54 public theorems · 13 definitions · 952 lines

Flags: 2 formalization caveats

Trigonometric Chebyshev polynomials `chebUCos j θ = U_{j-1}(cos θ)`, uniform derivative bounds `|iteratedDeriv k (chebUCos j) θ| ≤ C_k * j^(k + 1)`, and regularity, multiplier symbols, Sobolev `H^r` bounds, and slice identification for `sinDiffQuot` on `UnitAddTorus (ι ⊕ Unit)`.

**Main declarations**

- Chebyshev: `chebUCos`, `chebUCos_def`, `chebUCos_apply`, `chebUCos_zero`, `chebUCos_one`, `chebUCos_neg`, `chebUCos_add_two_pi`, `chebUCos_add_int_mul_two_pi`, `chebUCos_pi_sub`, `chebUCos_mul_sin`, `chebUCos_zero_angle`, `chebUCos_pi`, `chebUCos_eq_sinc`, `contDiff_chebUCos`, `norm_iteratedDeriv_chebUCos_le`.
- Torus lift & kernel: `embedTorusAngle`, `embedTorusAngle_def`, `embedTorusAngle_apply_inl`, `embedTorusAngle_apply_inr`, `embedTorusAngle_add_two_pi`, `mFourier_embedTorusAngle`, `periodicSpaceLift`, `periodicSpaceLift_def`, `periodicSpaceLift_apply`, `periodicSpaceLift_add_two_pi`, `contDiff_periodicSpaceLift`, `deriv_periodicSpaceLift`, `sinDiffQuot`, `sinDiffQuot_def`, `sinDiffQuot_apply`, `sinDiffQuot_self`, `sinDiffQuot_of_sin_ne_zero`, `sinDiffQuot_eq_tsum`, `contDiff_sinDiffQuot`, `iteratedDeriv_sinDiffQuot`.
- Symbols & slices: `sinDiffQuotSymbol`, `sinDiffQuotSymbol_def`, `sinDiffQuotSymbol_apply`, `sinDiffQuotSymbol_zero_angle`, `exists_norm_sinDiffQuotSymbol_le`, `abs_inr_pow_le_torusBracketSq_rpow`, `sinDiffQuotSymbol_le_torusBracketSq`, `sinDiffQuotCoeff`, `sinDiffQuotCoeff_def`, `sinDiffQuotCoeff_apply`, `exists_norm_sinDiffQuotCoeff_le`, `angleDerivCLM`, `angleDerivCLM_def`, `mFourierCoeff_angleDerivCLM`, `norm_angleDerivCLM_le`, `sinDiffQuotSliceCLM`, `sinDiffQuotSliceCLM_def`, `mFourierCoeff_sinDiffQuotSliceCLM`, `sinDiffQuotSlice`, `sinDiffQuotSlice_def`, `sinDiffQuotSlice_apply`, `mFourierCoeff_sinDiffQuotSlice`, `exists_norm_sinDiffQuotSlice_le`, `exists_norm_sinDiffQuotSlice_le_angleDeriv`, `sobolevRep_sinDiffQuotSlice_eq`, `sobolevRep_sinDiffQuotSlice_unit_eq`, `sinDiffQuotSlice_singleMode_eq`, `exists_sinDiffQuotSlice_witness`.

**Literature-linked results**

- *theorem, close match* — Proves uniform derivative bounds |d^k U_{j-1}(cos theta)| &lt;= C_k j^{k+1}, multiplier symbol regularity, and Sobolev H^{r+k+1} to H^r bounds for difference slices. (54 declarations; Lanczos 2016; Rudin 1959)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Lanczos 2016](https://doi.org/10.1137/1.9781611974522), *Discourse on Fourier Series*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*


### Periodic Friedrichs Spatial Mollifier on `ℝ`

`PaperLib.Analysis.TorusSobolev.PeriodicMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/PeriodicMollifier.lean) · 39 public theorems · 6 definitions · 807 lines

Flags: 3 formalization caveats

Builds the smooth even compactly supported bump kernel `UnitAddTorus.periodicMollifyKernel`, the truncated periodic kernel convolution `UnitAddTorus.periodicKernelConv`, and the $1$-periodic spatial Friedrichs mollifier `UnitAddTorus.realPeriodicMollify` along with its derivative convolution `UnitAddTorus.realPeriodicMollifyDeriv`, smoothness, self-adjointness, and uniform convergence.

**Main declarations**

- `UnitAddTorus.periodicMollifyKernel`, `UnitAddTorus.contDiff_periodicMollifyKernel`, `UnitAddTorus.intervalIntegral_periodicMollifyKernel`, `UnitAddTorus.exists_const_integral_abs_mul_deriv_periodicMollifyKernel`, `UnitAddTorus.exists_const_integral_sq_periodicMollifyKernel`.
- `UnitAddTorus.periodicKernelConv`, `UnitAddTorus.integrable_periodicKernelConv_prod`, `UnitAddTorus.intervalIntegral_periodicKernelConv_mul`.
- `UnitAddTorus.realPeriodicMollify`, `UnitAddTorus.realPeriodicMollifyDeriv`, `UnitAddTorus.contDiff_realPeriodicMollify`, `UnitAddTorus.hasDerivAt_realPeriodicMollify`, `UnitAddTorus.realPeriodicMollify_deriv`, `UnitAddTorus.realPeriodicMollify_self_adjoint`, `UnitAddTorus.tendsto_realPeriodicMollify_uniform`.

**Literature-linked results**

- *theorem, close match* — Proves C^infty smoothness, compact support, unit integral normalization, derivative-convolution commutation, and uniform convergence for continuous functions. (39 declarations; Tadmor 2007; Tadmor & Tanner 2002)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Tadmor 2007](https://doi.org/10.1017/s0962492906320016), *Filters, mollifiers and the computation of the Gibbs phenomenon*; [Tadmor & Tanner 2002](https://doi.org/10.1007/s102080010019), *Adaptive Mollifiers for High Resolution Recovery of Piecewise Smooth Data from its Spectral Information*


### One-Dimensional Real Spectral Operators and Separation Witnesses on the Unit Torus

`PaperLib.Analysis.TorusSobolev.RealCircleOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/RealCircleOperators.lean) · 35 public theorems · 16 definitions · 828 lines

Constructs the one-dimensional spectral derivative `derivL`, Helmholtz operator `helmholtzL`, inverse Helmholtz operator `helmholtzInvL`, and regularized derivative `helmholtzInvDerivL` on `RealFracSobolev (Fin 1) s` and `PeriodicSobolev 1 1 m`, proves compatibility of `derivL` with classical differentiation of `realSobolevRep` for `1 / 2 < s`, and exhibits concrete cosine/sine waves and strict regularity separation witnesses on `UnitAddTorus (Fin 1)`.

**Main declarations**

- `UnitAddTorus.RealFracSobolev.derivL`, `UnitAddTorus.RealFracSobolev.helmholtzL`, `UnitAddTorus.RealFracSobolev.helmholtzInvL`, `UnitAddTorus.RealFracSobolev.helmholtzInvDerivL`, `UnitAddTorus.RealFracSobolev.hasDerivAt_realSobolevRep`.
- `UnitAddTorus.PeriodicSobolev.derivL`, `UnitAddTorus.PeriodicSobolev.helmholtzL`, `UnitAddTorus.PeriodicSobolev.helmholtzInvL`.
- `UnitAddTorus.RealFracSobolev.cosWave`, `UnitAddTorus.RealFracSobolev.sinWave`, `UnitAddTorus.RealFracSobolev.exists_memRealFracSobolev_not_memRealFracSobolev`, `UnitAddTorus.RealFracSobolev.exists_half_not_one_finOne`, `UnitAddTorus.RealFracSobolev.exists_one_not_two_finOne`.

**Literature-linked results**

- *theorem, close match* — Proves inverse identities between helmholtzL and helmholtzInvL, parity flipping of cosine/sine waves, and strict regularity separation. (35 declarations; Zygmund 2003; Brezis 2010)

**Sources**: [Lanczos 2016](https://doi.org/10.1137/1.9781611974522), *Discourse on Fourier Series*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Real-Valued Real-Order Periodic Sobolev Spaces on the Unit Torus

`PaperLib.Analysis.TorusSobolev.RealFractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/RealFractional.lean) · 76 public theorems · 21 definitions · 1,059 lines

Constructs the real-valued real-order periodic Sobolev spaces $H^s(\mathbb{T}^d; \mathbb{R})$ on `UnitAddTorus d = (ℝ / ℤ)^d` (`[Fintype d]`) with normalized Haar probability measure `volume`. `MemRealFracSobolev s f` characterizes `f : Lp ℝ 2 volume` whose complexification `Complex.ofRealCLM.compLpL 2 volume f` belongs to `MemFracSobolev s`. `RealFracSobolev d s` pulls back the inner-product structure isometrically from `FracSobolev d s`, yielding a real inner product space for all `s : ℝ` and a complete real Hilbert space for `0 ≤ s`, together with real Fourier synthesis, symmetric frequency truncation, Hermitian Fourier multipliers, a continuous linear equivalence with `PeriodicSobolev d 1 m`, and supercritical pointwise $C^k$ evaluations.

**Main declarations**

- `UnitAddTorus.MemRealFracSobolev`, `UnitAddTorus.RealFracSobolev`, `UnitAddTorus.RealFracSobolev.toFracSobolev`, `UnitAddTorus.RealFracSobolev.instCompleteSpace`, `UnitAddTorus.RealFracSobolev.toL2`, `UnitAddTorus.RealFracSobolev.toLower`, `UnitAddTorus.RealFracSobolev.ofComplex`, `UnitAddTorus.RealFracSobolev.ofRealCoeffs`, `UnitAddTorus.RealFracSobolev.ofRealFourierCoeffs`, `UnitAddTorus.RealFracSobolev.freqTrunc`, `UnitAddTorus.RealFracSobolev.realMultiplierCLM`, `UnitAddTorus.RealFracSobolev.realMultiplierCLMOfLe`.
- `UnitAddTorus.PeriodicSobolev.toRealFracSobolev`, `UnitAddTorus.RealFracSobolev.toPeriodicSobolev`, `UnitAddTorus.realFracSobolevEquivPeriodicSobolev`.
- `UnitAddTorus.realSobolevRep`, `UnitAddTorus.RealFracSobolev.toContinuousMapCLM`, `UnitAddTorus.RealFracSobolev.evalCLM`, `UnitAddTorus.contDiff_realSobolevRep_lift`, `UnitAddTorus.exists_norm_iteratedFDeriv_realSobolevRep_le`.

**Literature-linked results**

- *theorem, close match* — Proves real Hilbert-space structure, isometric embedding into complex FracSobolev, symmetric frequency truncation density, and supercritical pointwise evaluation. (76 declarations; Brezis 2010; Schneider & Uschmajew 2013)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*


### Smooth Periodic Calculus, Differential Operators, and Trigonometric Modes on Scaled Tori

`PaperLib.Analysis.TorusSobolev.SmoothCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SmoothCalculus.lean) · 119 public theorems · 17 definitions · 1,440 lines

Flags: 1 formalization caveat

This module develops the Banach spaces `UnitAddTorus.ContDiffTorus d L r E` ($C^r(\mathbb{T}^d_L; E)$) of $C^r$ periodic functions on the $d$-dimensional scaled torus, order-lowering and real-to-complex embeddings, coordinate partial derivatives `coordDeriv`, the smooth periodic Laplacian `laplacian`, Banach-algebra multiplication `mul`, the squared Euclidean gradient `gradNormSq`, the smooth complex exponential `exp` with quantitative $C^r$ Faà di Bruno bounds and continuity, smooth Fourier and real trigonometric modes (`fourierMode`, `cosMode`, `sinMode`) with eigenfunction and product-to-sum identities, and concrete witnesses on $\mathbb{T}^1_{2\pi}$ under standard Lean axioms.

**Main declarations**

- `UnitAddTorus.torusLift`, `UnitAddTorus.periodic_torusLift`, `UnitAddTorus.ContDiffTorus`, `UnitAddTorus.ContDiffTorus.instNormedAddCommGroup`, `UnitAddTorus.ContDiffTorus.instCompleteSpace`, `UnitAddTorus.ContDiffTorus.toLower`, `UnitAddTorus.ContDiffTorus.const`, `UnitAddTorus.ContDiffTorus.ofReal`: period-`L` lift, Banach space $C^r(\mathbb{T}^d_L; E)$, order-lowering, constants, and real-to-complex embedding.
- `UnitAddTorus.ContDiffTorus.coordDeriv`, `UnitAddTorus.ContDiffTorus.laplacian`, `UnitAddTorus.ContDiffTorus.mul`, `UnitAddTorus.ContDiffTorus.norm_mul_le`, `UnitAddTorus.ContDiffTorus.coordDeriv_mul`, `UnitAddTorus.ContDiffTorus.gradNormSq`, `UnitAddTorus.ContDiffTorus.continuous_gradNormSq`, `UnitAddTorus.ContDiffTorus.exp`, `UnitAddTorus.ContDiffTorus.coordDeriv_exp`, `UnitAddTorus.ContDiffTorus.norm_exp_le`, `UnitAddTorus.ContDiffTorus.continuous_exp`: smooth coordinate derivatives, periodic Laplacian, pointwise product, Leibniz rule, squared Euclidean gradient, and complex exponential calculus.
- `UnitAddTorus.ContDiffTorus.fourierMode`, `UnitAddTorus.ContDiffTorus.cosMode`, `UnitAddTorus.ContDiffTorus.sinMode`, `UnitAddTorus.ContDiffTorus.coordDeriv_fourierMode`, `UnitAddTorus.ContDiffTorus.laplacian_fourierMode`, `UnitAddTorus.ContDiffTorus.coordDeriv_cosMode`, `UnitAddTorus.ContDiffTorus.coordDeriv_sinMode`, `UnitAddTorus.ContDiffTorus.mul_cosMode_cosMode`, `UnitAddTorus.ContDiffTorus.mul_sinMode_sinMode`, `UnitAddTorus.ContDiffTorus.mul_sinMode_cosMode`, `UnitAddTorus.ContDiffTorus.witness_smoothCalculus_two_pi_dim1`: smooth trigonometric modes, eigenfunction and product-to-sum laws, and $\mathbb{T}^1_{2\pi}$ witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes Banach-algebra structure on C^r(T^d_L; E), boundedness of coordinate differentiation, and trigonometric product identities. (119 declarations; Katznelson 2004; Munkres 2018)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Krantz & Parks 2012](https://doi.org/10.1007/978-1-4614-5981-1), *The Implicit Function Theorem*; [Munkres 2018](https://doi.org/10.1201/9780429494147), *Analysis on Manifolds*


### Complex Periodic Sobolev Spaces on Scaled Tori: Algebra, Embedding, and Exponential

`PaperLib.Analysis.TorusSobolev.SobolevAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SobolevAlgebra.lean) · 89 public theorems · 14 definitions · 1,475 lines

Flags: 2 formalization caveats

This module develops the Sobolev embedding and Banach-algebra calculus on the complex periodic Sobolev spaces `UnitAddTorus.TorusSobolev d L m` ($H^m(\mathbb{T}^d_L; \mathbb{C})$) in the subcritical regularity regime $d < 2m$: arbitrary-dimension lattice summability of $(1 + |2\pi k / L|^2)^{-m}$, the $\ell^1$ Fourier embedding and continuous embedding `toCont : TorusSobolev d L m →L[ℂ] C(UnitAddTorus (Fin d), ℂ)`, complex conjugation `conj` and constants `const`/`constOne` (all orders $m$), the Peetre frequency inequality, pointwise Banach algebra multiplication `mul` with higher-order tame Moser-type estimates, complex-Ginzburg--Landau power nonlinearities `powerNonlin`, the Sobolev exponential `exp` with continuity and directional differentiation, and concrete non-vacuity witnesses on $\mathbb{T}^1_{2\pi}$.

**Main declarations**

- `UnitAddTorus.summable_inv_one_add_periodicFreqSq_pow`, `UnitAddTorus.TorusSobolev.sobolevSupConst`, `UnitAddTorus.TorusSobolev.summable_norm_mFourierCoeff`, `UnitAddTorus.TorusSobolev.tsum_norm_mFourierCoeff_le`: lattice summability and $\ell^1$ Fourier coefficient bound for $d < 2m$.
- `UnitAddTorus.TorusSobolev.toCont`, `UnitAddTorus.TorusSobolev.norm_toCont_le`, `UnitAddTorus.TorusSobolev.coeFn_toCont`, `UnitAddTorus.TorusSobolev.mFourierCoeff_toCont`, `UnitAddTorus.TorusSobolev.toCont_injective`, `UnitAddTorus.TorusSobolev.toCont_monomial`, `UnitAddTorus.TorusSobolev.toCont_toLower`: continuous embedding into $C(\mathbb{T}^d; \mathbb{C})$.
- `UnitAddTorus.TorusSobolev.conj`, `UnitAddTorus.TorusSobolev.coeFn_conj`, `UnitAddTorus.TorusSobolev.toCont_conj`, `UnitAddTorus.TorusSobolev.const`, `UnitAddTorus.TorusSobolev.constOne`: complex conjugation and constant functions.
- `UnitAddTorus.sqrt_one_add_periodicFreqSq_pow_add_le`, `UnitAddTorus.TorusSobolev.sobolevAlgConst`, `UnitAddTorus.TorusSobolev.mul`, `UnitAddTorus.TorusSobolev.norm_mul_le`, `UnitAddTorus.TorusSobolev.norm_mul_tame_le`, `UnitAddTorus.TorusSobolev.toCont_mul`, `UnitAddTorus.TorusSobolev.coeFn_mul`, `UnitAddTorus.TorusSobolev.mul_monomial_eq_mulCharSobolev`: Peetre inequality, algebra multiplication, and tame product estimates.
- `UnitAddTorus.TorusSobolev.absSq`, `UnitAddTorus.TorusSobolev.pow`, `UnitAddTorus.TorusSobolev.powerNonlin`, `UnitAddTorus.TorusSobolev.norm_powerNonlin_sub_le`, `UnitAddTorus.TorusSobolev.exp`, `UnitAddTorus.TorusSobolev.toCont_exp`, `UnitAddTorus.TorusSobolev.exp_add`, `UnitAddTorus.TorusSobolev.norm_exp_le`, `UnitAddTorus.TorusSobolev.continuous_exp`, `UnitAddTorus.TorusSobolev.hasDerivAt_exp_smul`: powers, locally Lipschitz power nonlinearities, and Sobolev exponential calculus.
- `UnitAddTorus.TorusSobolev.witness_sobolevAlgebra_two_pi_dim1`: concrete spectral and pointwise evaluation witnesses on $\mathbb{T}^1_{2\pi}$ for $m = 1$.

**Literature-linked results**

- *theorem, close match* — Proves ||uv||_{H^m} &lt;= C ||u||_{H^m} ||v||_{H^m} for d &lt; 2m, establishes Banach algebra axioms, and proves analyticity of exp(tu). (89 declarations; Brezis 2010; Schneider & Uschmajew 2013)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Dales, Aiena, Eschmeier et al. 2003](https://doi.org/10.1017/cbo9780511615429), *Introduction to Banach Algebras, Operators, and Harmonic Analysis*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*


### Complex Periodic Sobolev Spaces on Scaled Tori: Smooth Embeddings and Leibniz Calculus

`PaperLib.Analysis.TorusSobolev.SobolevLeibniz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SobolevLeibniz.lean) · 53 public theorems · 12 definitions · 1,352 lines

Flags: 2 formalization caveats

This module develops the inductive Sobolev Hilbert structure on `UnitAddTorus.TorusSobolev d L m` ($H^m(\mathbb{T}^d_L; \mathbb{C})$), smooth embeddings from `ContDiffTorus d L m ℂ`, smooth-coefficient multiplication `mulSmooth`, higher-order Leibniz identities, integration-by-parts transport commutator estimates, and density of real and complex smooth periodic functions.

**Main declarations**

- `UnitAddTorus.TorusSobolev.inner_succ_eq_toLower_add_sum_partialDerivL`, `UnitAddTorus.TorusSobolev.norm_sq_succ_eq_toLower_add_sum_partialDerivL`, `UnitAddTorus.TorusSobolev.liftOfPartialDeriv`, `UnitAddTorus.partialDerivL_comm`, `UnitAddTorus.re_inner_laplacianL_eq_neg_sum`, `UnitAddTorus.re_inner_smul_laplacianL_nonpos`, `UnitAddTorus.TorusSobolev.denseRange_toLower`: inductive $H^{m+1}$ inner-product and norm splitting, Sobolev lifting, symmetry of mixed partials, dissipativity of `z • laplacianL`, and density of regular inclusions.
- `UnitAddTorus.TorusSobolev.ofContDiff`, `UnitAddTorus.TorusSobolev.coeFn_ofContDiff`, `UnitAddTorus.TorusSobolev.toCont_ofContDiff`, `UnitAddTorus.TorusSobolev.toLower_ofContDiff`, `UnitAddTorus.TorusSobolev.partialDerivL_ofContDiff`, `UnitAddTorus.TorusSobolev.laplacianL_ofContDiff`, `UnitAddTorus.TorusSobolev.ofContDiff_const`, `UnitAddTorus.TorusSobolev.ofContDiff_fourierMode`, `UnitAddTorus.TorusSobolev.ofContDiff_mul`, `UnitAddTorus.TorusSobolev.ofContDiff_exp`, `UnitAddTorus.TorusSobolev.norm_ofContDiff_le`, `UnitAddTorus.TorusSobolev.denseRange_ofContDiff_comp_toLower`, `UnitAddTorus.TorusSobolev.exists_ofContDiff_ofReal_near`: continuous embeddings from $C^m(\mathbb{T}^d_L; \mathbb{C})$ into $H^m(\mathbb{T}^d_L; \mathbb{C})$ and smooth real and complex approximation.
- `UnitAddTorus.TorusSobolev.mulSmoothConst`, `UnitAddTorus.TorusSobolev.mulSmooth`, `UnitAddTorus.TorusSobolev.coeFn_mulSmooth`, `UnitAddTorus.TorusSobolev.mulSmooth_eq_mul`, `UnitAddTorus.TorusSobolev.norm_mulSmooth_le`, `UnitAddTorus.TorusSobolev.partialDerivL_mulSmooth`, `UnitAddTorus.TorusSobolev.laplacianL_mulSmooth`, `UnitAddTorus.TorusSobolev.two_re_inner_mulSmooth_partialDerivL_zero`, `UnitAddTorus.TorusSobolev.transportCommConst`, `UnitAddTorus.TorusSobolev.abs_re_inner_mulSmooth_partialDerivL_le`: smooth-coefficient multiplication at all orders, Leibniz rules for `partialDerivL` and `laplacianL`, and integration-by-parts transport commutator estimates.
- `UnitAddTorus.witness_sobolevLeibniz_two_pi_dim1`: concrete spectral and Leibniz witness on $\mathbb{T}^1_{2\pi}$.

**Literature-linked results**

- *theorem, close match* — Proves inductive norm characterization of H^{m+1}(T^d_L), smooth Leibniz product rules, and commutator bounds &lt;M_f d_i u, u>. (53 declarations; Brezis 2010; Cruz-Uribe & Naibo 2016)

**Sources**: [Bensoussan, Lions & Papanicolaou 2011](https://doi.org/10.1090/chel/374), *Asymptotic Analysis for Periodic Structures*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hörmander 1963](https://doi.org/10.1007/978-3-642-46175-0), *Linear Partial Differential Operators*; [Cruz-Uribe & Naibo 2016](https://doi.org/10.57262/die/1465912605), *Kato-Ponce inequalities on weighted and variable Lebesgue spaces*


### Spectral Sobolev Mollifiers on the 1D Unit Torus

`PaperLib.Analysis.TorusSobolev.SpectralMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SpectralMollifier.lean) · 32 public theorems · 4 definitions · 1,136 lines

Flags: 1 formalization caveat

Defines the cosine-moment symbol `UnitAddTorus.mollifySymbol` of the periodic bump kernel and the associated spectral mollifier operators `UnitAddTorus.RealFracSobolev.mollifyL` and `UnitAddTorus.PeriodicSobolev.mollifyL`, proves frequency-decay, approximation, commutator with differentiation and Helmholtz operators, quantitative `O(ε)` / `O(ε^2)` smoothing rates, inner-product symmetry, and Sobolev log-convexity interpolation inequalities.

**Main declarations**

- `UnitAddTorus.mollifySymbol`, `UnitAddTorus.mollifySymbol_def`, `UnitAddTorus.mollifySymbol_apply`, `UnitAddTorus.mollifySymbol_even`, `UnitAddTorus.abs_mollifySymbol_le_one`, `UnitAddTorus.tendsto_mollifySymbol_one`, `UnitAddTorus.exists_norm_mollifySymbol_le`, `UnitAddTorus.zero_le_one_sub_mollifySymbol`, `UnitAddTorus.one_sub_mollifySymbol_le_sq`, `UnitAddTorus.one_sub_mollifySymbol_le_linear`.
- `UnitAddTorus.RealFracSobolev.mollifyL`, `UnitAddTorus.RealFracSobolev.mFourierCoeff_mollifyL`, `UnitAddTorus.RealFracSobolev.norm_mollifyL_le_of_le`, `UnitAddTorus.RealFracSobolev.tendsto_mollifyL`, `UnitAddTorus.RealFracSobolev.derivL_mollifyL`, `UnitAddTorus.RealFracSobolev.realSobolevRep_mollifyL`.
- `UnitAddTorus.PeriodicSobolev.mollifyL`, `UnitAddTorus.PeriodicSobolev.torusCosCoeff_mollifyL`, `UnitAddTorus.PeriodicSobolev.torusSinCoeff_mollifyL`, `UnitAddTorus.PeriodicSobolev.norm_mollifyL_le`, `UnitAddTorus.PeriodicSobolev.tendsto_mollifyL`, `UnitAddTorus.PeriodicSobolev.toLower_mollifyL`, `UnitAddTorus.PeriodicSobolev.mollifyL_toLower`, `UnitAddTorus.PeriodicSobolev.derivL_mollifyL`, `UnitAddTorus.PeriodicSobolev.helmholtzL_mollifyL`, `UnitAddTorus.PeriodicSobolev.helmholtzInvL_mollifyL`, `UnitAddTorus.PeriodicSobolev.realSobolevRep_toRealFracSobolev_mollifyL`, `UnitAddTorus.PeriodicSobolev.realPeriodicMollify_periodicLift_eq_of_realSobolevRep`, `UnitAddTorus.PeriodicSobolev.deriv_realPeriodicMollify_periodicLift`, `UnitAddTorus.PeriodicSobolev.inner_mollifyL`, `UnitAddTorus.PeriodicSobolev.norm_mollifyL_sub_toLower_le_one`, `UnitAddTorus.PeriodicSobolev.norm_mollifyL_sub_toLower_le_two`, `UnitAddTorus.PeriodicSobolev.norm_sq_toLower_le_mul`, `UnitAddTorus.PeriodicSobolev.norm_sq_toLower_two_le_one_mul_three`.
- `UnitAddTorus.witness_realPeriodicMollify_cos`.

**Literature-linked results**

- *theorem, close match* — Proves uniform smoothing rates ||mollifyL epsilon u - u|| in lower Sobolev norms and identity with spatial Friedrichs convolution on smooth modes. (32 declarations; Tadmor 2007; Tanner 2006; Tadmor & Tanner 2002)

**Sources**: [Lanczos 2016](https://doi.org/10.1137/1.9781611974522), *Discourse on Fourier Series*; [Tadmor 2007](https://doi.org/10.1017/s0962492906320016), *Filters, mollifiers and the computation of the Gibbs phenomenon*; [Tanner 2006](https://doi.org/10.1090/s0025-5718-06-01822-9), *Optimal filter and mollifier for piecewise smooth spectral data*; [Tadmor & Tanner 2002](https://doi.org/10.1007/s102080010019), *Adaptive Mollifiers for High Resolution Recovery of Piecewise Smooth Data from its Spectral Information*


### Split Frequency Brackets and Tame Sequence Convolution Algebra

`PaperLib.Analysis.TorusSobolev.SplitBracketConv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SplitBracketConv.lean) · 31 public theorems · 3 definitions · 469 lines

Develops the split $\ell^1$-max bracket `torusSplitBracket` on product lattices `ι₁ ⊕ ι₂ → ℤ`, its equivalence with the Euclidean bracket `torusBracketSq`, lattice summability, and the tame weighted sequence convolution algebra (`seqConv`, `nnSeqConv`) on arbitrary additive commutative groups.

**Main declarations**

- `UnitAddTorus.torusSplitBracket`, `UnitAddTorus.torusSplitBracket_add_le`, `UnitAddTorus.torusSplitBracket_add_rpow_le`, `UnitAddTorus.summable_torusSplitBracket_rpow_neg`.
- `UnitAddTorus.seqConv`, `UnitAddTorus.nnSeqConv`, `UnitAddTorus.tsum_nnSeqConv_sq_le`, `UnitAddTorus.tsum_weight_mul_nnSeqConv_sq_le`.
- `UnitAddTorus.tsum_rpow_interp_le`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of split brackets with Euclidean Sobolev weights, summability thresholds, and weighted l^2 tame sequence convolution bounds. (31 declarations; Gröchenig & Klotz 2010; Matveev & Fomenko 1988)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Gröchenig & Klotz 2010](https://doi.org/10.1007/s00365-010-9101-z), *Noncommutative Approximation: Inverse-Closed Subalgebras and Off-Diagonal Decay of Matrices*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*; [Matveev & Fomenko 1988](https://doi.org/10.1007/bf01158846), *Morse-type theory for integrable Hamiltonian systems with tame integrals*


### Split Sobolev Norms, Frequency Cutoffs, Symmetries, and Interpolation

`PaperLib.Analysis.TorusSobolev.SplitSobolevNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/SplitSobolevNorm.lean) · 66 public theorems · 12 definitions · 716 lines

Defines the equivalent split Sobolev norm `FracSobolev.splitNorm` on product tori `UnitAddTorus (ι₁ ⊕ ι₂)`, exact constant-1 low/high-frequency truncation projectors (`splitTrunc`, `splitTruncPerp`), right-coordinate translation and negation isometries (`translateRightCLM`, `negInvolutionCLM`), Fourier symmetry predicates (`IsRealSym`, `IsEvenSym`, `IsOddSym`), and the split Sobolev interpolation inequality.

**Main declarations**

- `UnitAddTorus.FracSobolev.splitNorm`, `UnitAddTorus.FracSobolev.splitNorm_le_mul_norm`, `UnitAddTorus.FracSobolev.norm_le_mul_splitNorm`.
- `UnitAddTorus.FracSobolev.splitTruncCLM`, `UnitAddTorus.FracSobolev.splitTrunc`, `UnitAddTorus.FracSobolev.splitTruncPerp`, `UnitAddTorus.FracSobolev.splitTruncPerpCLM`, `UnitAddTorus.FracSobolev.splitNorm_splitTrunc_le`, `UnitAddTorus.FracSobolev.splitNorm_splitTruncPerp_le`.
- `UnitAddTorus.FracSobolev.translateRightCLM`, `UnitAddTorus.FracSobolev.negInvolutionCLM`, `UnitAddTorus.FracSobolev.measurePreserving_neg_torus`.
- `UnitAddTorus.FracSobolev.IsRealSym`, `UnitAddTorus.FracSobolev.IsEvenSym`, `UnitAddTorus.FracSobolev.IsOddSym`, `UnitAddTorus.FracSobolev.splitNorm_interp_le`.

**Literature-linked results**

- *theorem, close match* — Proves two-sided equivalence between splitNorm and standard FracSobolev norms, exponential-free truncation smoothing/remainder bounds, and Sobolev interpolation. (66 declarations; Ruzhansky & Turunen 2009; Brezis 2010)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Ruzhansky & Turunen 2009](https://doi.org/10.1007/978-3-7643-8514-9), *Pseudo-Differential Operators and Symmetries*; [Schneider & Uschmajew 2013](https://doi.org/10.1016/j.jco.2013.10.001), *Approximation rates for the hierarchical tensor format in periodic Sobolev spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Trigonometric Polynomial and Smooth Periodic Function Density on Scaled Tori

`PaperLib.Analysis.TorusSobolev.TrigonometricDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/TrigonometricDensity.lean) · 13 public theorems · 1 definitions · 582 lines

This module proves that smooth ($C^\infty$) periodic functions and finite real trigonometric polynomials are dense in the Banach spaces `UnitAddTorus.ContDiffTorus d L r ℝ` ($C^r(\mathbb{T}^d_L; \mathbb{R})$) on the $d$-dimensional scaled torus `UnitAddTorus (Fin d)` of period `L > 0`, under standard Lean axioms.

**Main declarations**

- `UnitAddTorus.ContDiffTorus.exists_contDiff_top_near`, `UnitAddTorus.ContDiffTorus.dense_contDiff_top`: uniform $C^r$ approximation and density of $C^\infty$ periodic functions via normalized smooth bump mollification of the periodic lift.
- `UnitAddTorus.ContDiffTorus.trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.trigPolySubmodule_def`, `UnitAddTorus.ContDiffTorus.const_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.cosMode_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.sinMode_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.toLower_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.coordDeriv_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.laplacian_mem_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.mul_mem_trigPolySubmodule`: submodule of finite real trigonometric polynomials and its stability under restriction, differentiation, Laplacian, and multiplication.
- `UnitAddTorus.ContDiffTorus.exists_trigPoly_near`, `UnitAddTorus.ContDiffTorus.dense_trigPolySubmodule`, `UnitAddTorus.ContDiffTorus.topologicalClosure_trigPolySubmodule_eq_top`: $C^r$ approximation and density of trigonometric polynomials via mollification and $C^r$-uniform Fourier convergence.

**Literature-linked results**

- *theorem, close match* — Proves Fejer/Cesaro-type density of real trigonometric polynomials and C^infty periodic functions in ContDiffTorus norm. (14 declarations; Katznelson 2004; Rudin 1959)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Rudin 1959](https://doi.org/10.1090/s0002-9939-1959-0116184-5), *Some Theorems on Fourier Coefficients*


### Weighted Parameter and Sobolev Moser Composition Estimates

`PaperLib.Analysis.TorusSobolev.WeightedParamMoser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/WeightedParamMoser.lean) · 9 public theorems · 0 definitions · 1,174 lines

Develops scalar and Sobolev Moser composition estimates in the weighted parameter spaces `W^{q,∞,γ}(O, E)` and `W^{q,∞,γ}(O, H^s)` on `UnitAddTorus (ι₁ ⊕ ι₂)`:

- General scalar composition `HasParamBound.comp` and `paramNorm_comp_sub_zero_le` on open domains `O ⊆ Fin p → ℝ`.
- One-dimensional and multi-dimensional box Landau–Kolmogorov derivative interpolation `norm_iteratedDeriv_Ioo_le_interp` and `norm_multiIdxDeriv_box_le_interp`, together with the domain-dependent scalar composition bounds on open boxes and balls.

**Main declarations**

- `UnitAddTorus.HasParamBound.comp`, `UnitAddTorus.HasParamBound.comp_of_deriv_bdd`, `UnitAddTorus.paramNorm_comp_sub_zero_le`.
- `UnitAddTorus.norm_iteratedDeriv_Ioo_le_interp_scale`, `UnitAddTorus.norm_iteratedDeriv_Ioo_le_interp`, `UnitAddTorus.norm_multiIdxDeriv_box_le_interp`, `UnitAddTorus.paramNorm_comp_sub_zero_le_box`, `UnitAddTorus.paramNorm_comp_sub_zero_le_box_of_le`, `UnitAddTorus.paramNorm_comp_sub_zero_le_ball_of_le`.

**Literature-linked results**

- *theorem, close match* — Proves scalar and Sobolev-valued Moser composition bounds controlling parameter derivatives of g(mu, f(mu)) in weighted parameter norms. (9 declarations; Hörmander 1985; Plotnikov & Toland 2001)

**Sources**: [Krantz & Parks 2012](https://doi.org/10.1007/978-1-4614-5981-1), *The Implicit Function Theorem*; [Hörmander 1985](https://doi.org/10.5186/aasfm.1985.1028), *On the Nash-Moser implicit function theorem*; [Plotnikov & Toland 2001](https://doi.org/10.1007/pl00004246), *Nash-Moser Theory for Standing Water Waves*


### Weighted Parameter Algebra, Sobolev Tame Products, and Difference Quotients

`PaperLib.Analysis.TorusSobolev.WeightedParamProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/WeightedParamProduct.lean) · 18 public theorems · 1 definitions · 1,107 lines

Develops multiplicative algebra structures on the weighted parameter spaces `W^{q,∞,γ}(O, E)` and `W^{q,∞,γ}(O, H^s)`, including normed-algebra products, tame Sobolev product inequalities, complex scalar multiplication by `W^{q,∞,γ}(O, ℂ)` functions, and weighted parameter bounds for the angular derivative `angleDerivCLM` and periodic sine difference-quotient slices `sinDiffQuotSlice`.

**Main declarations**

- `UnitAddTorus.HasParamBound.ofReal`, `UnitAddTorus.paramNorm_ofReal`, `UnitAddTorus.HasParamBound.mul`, `UnitAddTorus.paramNorm_mul_le`.
- `UnitAddTorus.HasParamSobolevBound.mul`, `UnitAddTorus.paramSobolevNorm_mul_le`, `UnitAddTorus.HasParamSobolevBound.smulFun`, `UnitAddTorus.paramSobolevNorm_smulFun_le`.
- `UnitAddTorus.FracSobolev.toLower_angleDerivCLM`, `UnitAddTorus.FracSobolev.toLower_sinDiffQuotSlice`, `UnitAddTorus.FracSobolev.splitNorm_angleDerivCLM_le`, `UnitAddTorus.FracSobolev.splitNorm_sinDiffQuotSlice_le`, `UnitAddTorus.FracSobolev.splitNorm_sinDiffQuotSlice_le_angleDeriv`.
- `UnitAddTorus.HasParamSobolevBound.angleDerivCLM`, `UnitAddTorus.paramSobolevNorm_angleDerivCLM_le`, `UnitAddTorus.HasParamSobolevBound.sinDiffQuotSlice`, `UnitAddTorus.paramSobolevNorm_sinDiffQuotSlice_le`, `UnitAddTorus.paramSobolevNorm_sinDiffQuotSlice_le_angleDeriv`.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative algebra inequalities, tame parameter-dependent Sobolev products, and W^{q,infty,gamma} bounds for sine difference quotients. (18 declarations; Hörmander 1985; Cruz-Uribe & Naibo 2016)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Hörmander 1985](https://doi.org/10.5186/aasfm.1985.1028), *On the Nash-Moser implicit function theorem*; [Cruz-Uribe & Naibo 2016](https://doi.org/10.57262/die/1465912605), *Kato-Ponce inequalities on weighted and variable Lebesgue spaces*


### Weighted Parameter Spaces `W^{q,∞,γ}(O, E)` and `W^{q,∞,γ}(O, H^s)`

`PaperLib.Analysis.TorusSobolev.WeightedParamSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/TorusSobolev/WeightedParamSpace.lean) · 43 public theorems · 5 definitions · 673 lines

Develops the weighted parameter spaces $W^{q,\infty,\gamma}(O, E)$ for real Banach spaces $E$ (`HasParamBound`, `paramNorm`, `HasParamFDerivBound`) and the Sobolev-valued parameter spaces $W^{q,\infty,\gamma}(O, H^s(\mathbb{T}^{\iota_1 \sqcup \iota_2}))$ (`HasParamSobolevBound`, `paramSobolevNorm`), including monotonicity, translation invariance, exact constant-1 low/high-frequency truncation bounds, and Sobolev parameter interpolation.

**Main declarations**

- `UnitAddTorus.HasParamBound`, `UnitAddTorus.paramNorm`, `UnitAddTorus.HasParamFDerivBound`, `UnitAddTorus.hasParamBound_iff_hasParamFDerivBound`.
- `UnitAddTorus.HasParamSobolevBound`, `UnitAddTorus.paramSobolevNorm`, `UnitAddTorus.paramSobolevNorm_splitTrunc_le`, `UnitAddTorus.paramSobolevNorm_splitTruncPerp_le`, `UnitAddTorus.paramSobolevNorm_interp_le`.

**Literature-linked results**

- *theorem, close match* — Establishes linearity, scale monotonicity, and tame high/low-frequency truncation bounds splitTrunc and splitTruncPerp in weighted parameter norms. (43 declarations; Hörmander 1985; Plotnikov & Toland 2001)

**Sources**: [Lazutkin 1993](https://doi.org/10.1007/978-3-642-76247-5), *KAM Theory and Semiclassical Approximations to Eigenfunctions*; [Hörmander 1985](https://doi.org/10.5186/aasfm.1985.1028), *On the Nash-Moser implicit function theorem*; [Plotnikov & Toland 2001](https://doi.org/10.1007/pl00004246), *Nash-Moser Theory for Standing Water Waves*


