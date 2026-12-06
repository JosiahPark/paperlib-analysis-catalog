# Bochner

Area `PaperLib.Analysis.Bochner` of DeepMind's PaperLib: 14 modules, 578 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CaratheodoryToeplitz` | 50 | Uniqueness of Circle Moment Measures, Toeplitz Positivity, and the Carathéodory–Toeplitz Theorem |
| `CramerWold` | 62 | Reflection Symmetry, Cramér–Wold Projections, and the Slice-Wise Bochner Counterexample |
| `EvolutionSobolev/LionsMagenes` | 29 | Lions--Magenes Evolution Theorem, Energy Identity, and Grönwall Estimate |
| `EvolutionSobolev/WeakTimeDerivative` | 32 | Bochner--Sobolev Weak Time Derivatives, FTC, Hölder Embedding, and Integration by Parts |
| `GilPelaezInversion` | 23 | Gil-Pelaez's Fourier–Stieltjes Cumulative Distribution Inversion Theorem |
| `KolmogorovInversion` | 16 | Gil-Pelaez Fourier Inversion and Kolmogorov-Distance Transfer Inequality |
| `LevyInversion` | 47 | Paul Lévy's General Fourier–Stieltjes Inversion Theorem |
| `MatrixSpectralDensity` | 48 | Matrix-Valued Positive-Definite Kernels and Cramér's Spectral Density Theorem |
| `PlancherelDensity` | 21 | Plancherel $L^2$ Absolute Continuity and Density Energy Theorem |
| `PolyaCriterion` | 90 | Triangular Tent Kernels, Dyadic Convex Interpolation, and Pólya's Criterion |
| `PontryaginSeparation` | 76 | Gelfand–Raikov Character Separation, Signed Convolution, and Fourier–Stieltjes Uniqueness |
| `PosDefInterop/ShiftInvariantBridge` | 26 | Shift-Invariant Kernels, Bochner Spectral Feature Maps, and Characteristic MMD Identities |
| `TemporalPoincare` | 8 | Bochner Temporal Poincaré and $L^2$-from-$L^\infty$ Inequalities on $[0, T]$ |
| `WienerAtom` | 50 | Modulated Cesàro Frequency Averages and Wiener's Atomic Mass Theorem |

### Uniqueness of Circle Moment Measures, Toeplitz Positivity, and the Carathéodory–Toeplitz Theorem

`PaperLib.Analysis.Bochner.CaratheodoryToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/CaratheodoryToeplitz.lean) · 50 public theorems · 3 definitions · 944 lines

Flags: 1 formalization caveat

This module develops the operational and matrix-analytic theory of positive-definite sequences on `ℤ` and holomorphic functions with nonnegative real part on the open unit disk `Metric.ball 0 1`, building on Layer 2's Herglotz moment theorem (`TauCeti.Analysis.Bochner.Herglotz`) and Herglotz representation theorem (`TauCeti.Analysis.Complex.Herglotz`):

1. **Principal Toeplitz matrices and Carathéodory Hermitian extensions**: `TauCeti.principalToeplitz φ N` is the `N × N` matrix with entries `φ (j - k)`; `TauCeti.caratheodoryExtension c : ℤ → ℂ` sends `0` to `2 * (c 0).re`, `-n` to `c n`, and `n` to `conj (c n)` for `n ≥ 1`.
2. **Uniqueness of circle moment measures and canonical Herglotz measures**: finite Borel measures on `Circle` are uniquely determined by their integer moments (`MeasureTheory.Measure.ext_of_forall_integral_zpow_eq`), upgrading Herglotz's theorem to `∃!` and yielding `TauCeti.herglotzMeasure φ` with its full operational calculus.
3. **Finite principal Toeplitz characterization of positive definiteness on `ℤ`**: `TauCeti.IsPositiveDefiniteSub φ` holds iff every `principalToeplitz φ N` is positive semidefinite.
4. **Schwarz–Herglotz power series, Poisson real-part formula, and Herglotz measure uniqueness**: power-series `HasSum` for `((z : ℂ) + w) / ((z : ℂ) - w)` and `μ.herglotzTransform`, Poisson real-part formula, and uniqueness of both the imaginary shift and representing measure.
5. **The four-way Carathéodory–Toeplitz theorem**: `List.TFAE` and pairwise `iff`s connecting Toeplitz positivity, positive definiteness of `caratheodoryExtension c`, circle measure representation (with uniqueness formula `ENNReal.ofReal (1 / 2) • herglotzMeasure (caratheodoryExtension c)`), and convergence with nonnegative real part of `∑' n : ℕ, c n * w ^ n` on `Metric.ball 0 1`.
6. **Domain-authentic witnesses on `ℤ`**: `n ↦ r ^ n.natAbs` (`r ∈ Set.Ico 0 1`) is positive definite on `ℤ`, whereas `n ↦ 2 ^ n.natAbs` is Hermitian symmetric with `ψ 0 = 1` yet fails `PosSemidef` at `N = 2`.

**Main declarations**

- `TauCeti.principalToeplitz`, `TauCeti.caratheodoryExtension`, `TauCeti.herglotzMeasure`: finite `N × N` principal Toeplitz matrices, Carathéodory Hermitian extensions, and canonical Herglotz representing measures on `Circle`.
- `MeasureTheory.Measure.ext_of_forall_integral_zpow_eq`, `TauCeti.herglotz_existsUnique`, `TauCeti.herglotz_probabilityMeasure`: moment uniqueness and `∃!` Herglotz theorems.
- `TauCeti.isPositiveDefiniteSub_iff_forall_posSemidef_principalToeplitz`, `TauCeti.isPositiveDefiniteSub_iff_forall_toeplitz_sum_nonneg`: finite Toeplitz positivity.
- `TauCeti.hasSum_schwarzHerglotzKernel`, `MeasureTheory.Measure.hasSum_herglotzTransform`, `MeasureTheory.Measure.re_herglotzTransform_eq_integral_poisson`, `MeasureTheory.Measure.eq_zero_and_eq_of_herglotzTransform_eq`, `MeasureTheory.Measure.ext_of_herglotzTransform_eq`: Schwarz–Herglotz series and uniqueness.
- `TauCeti.caratheodory_toeplitz_tfae`, `TauCeti.forall_posSemidef_caratheodoryExtension_iff_summable_re_nonneg`, `TauCeti.isPositiveDefiniteSub_caratheodoryExtension_iff_exists_measure`, `TauCeti.isPositiveDefiniteSub_caratheodoryExtension_iff_existsUnique_measure`, `TauCeti.eq_half_smul_herglotzMeasure_caratheodoryExtension`, `TauCeti.isPositiveDefiniteSub_caratheodoryExtension_iff_summable_re_nonneg`: four-way Carathéodory–Toeplitz theorem and representing measure uniqueness.
- `TauCeti.isPositiveDefiniteSub_pow_natAbs`, `TauCeti.posSemidef_principalToeplitz_pow_natAbs`, `TauCeti.exists_isPositiveDefiniteSub_int_nontrivial`, `TauCeti.not_posSemidef_principalToeplitz_two_pow_natAbs`, `TauCeti.not_isPositiveDefiniteSub_two_pow_natAbs`, `TauCeti.exists_hermitian_pos_at_zero_not_isPositiveDefiniteSub_int`: witnesses on `ℤ`.

**Sources**: [Carathéodory 1911](https://doi.org/10.1007/bf03014795), *Über den Variabilitätsbereich der Fourier'schen Konstanten von positiven harmonischen Funktionen*; [Herglotz 1991](https://doi.org/10.1007/978-3-322-90926-8_1), *Über Potenzreihen mit positivem, reellen Teil im Einheitskreis*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Reflection Symmetry, Cramér–Wold Projections, and the Slice-Wise Bochner Counterexample

`PaperLib.Analysis.Bochner.CramerWold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/CramerWold.lean) · 62 public theorems · 5 definitions · 853 lines

On a real inner-product space `E`, pushing a Borel measure `μ` forward along the orthogonal projection functional `x ↦ ⟪x, v⟫` restricts its characteristic function to the ray `ℝ • v`: `charFun (μ.directionalMarginal v) s = charFun μ (s • v)`. This module develops:

1. **Reflection symmetry (`MeasureTheory.Measure.IsNegInvariant`) and directional marginals (`Measure.directionalMarginal`, `ProbabilityMeasure.directionalMarginal`)**: iff characterizations of Mathlib's `Measure.IsNegInvariant`, `[Nontrivial]` positive and negative Dirac witnesses (`Measure.dirac 0` versus `Measure.dirac x` for `x ≠ 0`), and the one-dimensional inner-product marginal pushforward API.
2. **Real-valuedness characterization of symmetric measures**: cosine and sine integral formulas for `(charFun μ t).re` and `(charFun μ t).im`, equivalence between `μ.IsNegInvariant`, evenness of `charFun μ`, and vanishing imaginary part `(charFun μ t).im = 0` (or cosine representation `charFun μ t = ∫ x, Real.cos ⟪x, t⟫ ∂μ`), together with `TauCeti.bochnerMeasure` equivalences on finite-dimensional spaces.
3. **Cramér–Wold uniqueness and weak-convergence projection theorems**: ray evaluation `charFun (μ.directionalMarginal v) s = charFun μ (s • v)`, determination of finite Borel measures on complete second-countable real inner-product spaces by all one-dimensional marginals, and equivalence of weak convergence of Borel probability measures on finite-dimensional real inner-product spaces with weak convergence of all directional marginals.
4. **Three-dimensional $\ell^1$-tent counterexample to slice-wise Bochner sufficiency (`TauCeti.euclideanL1Tent`)**: continuity, compact support, and slice-wise positive definiteness of `x ↦ max 0 (1 - ∑ i, |x i|)` on `EuclideanSpace ℝ (Fin d)` via `TauCeti.tentKernel`, paired with an explicit 7-point quadratic form equal to `-2 < 0` on `EuclideanSpace ℝ (Fin 3)` refuting joint positive definiteness and Bochner representability in dimension `3`.

**Main declarations**

- `MeasureTheory.Measure.isNegInvariant_iff_neg_eq_self`, `MeasureTheory.Measure.isNegInvariant_iff_map_neg_eq_self`, `MeasureTheory.Measure.isNegInvariant_zero`, `MeasureTheory.Measure.isNegInvariant_dirac_zero`, `MeasureTheory.Measure.not_isNegInvariant_dirac_of_neg_ne_self`, `MeasureTheory.Measure.not_isNegInvariant_dirac`, `MeasureTheory.Measure.exists_probabilityMeasure_isNegInvariant_and_not`.
- `MeasureTheory.Measure.directionalMarginal`, `MeasureTheory.Measure.directionalMarginal_def`, `MeasureTheory.Measure.isFiniteMeasure_directionalMarginal`, `MeasureTheory.Measure.isProbabilityMeasure_directionalMarginal`, `MeasureTheory.Measure.directionalMarginal_zero_measure`, `MeasureTheory.Measure.directionalMarginal_zero_right`, `MeasureTheory.Measure.directionalMarginal_dirac`, `MeasureTheory.Measure.directionalMarginal_neg`, `MeasureTheory.Measure.directionalMarginal_smul`, `MeasureTheory.Measure.isNegInvariant_directionalMarginal`, `MeasureTheory.ProbabilityMeasure.directionalMarginal`, `MeasureTheory.ProbabilityMeasure.directionalMarginal_def`, `MeasureTheory.ProbabilityMeasure.toMeasure_directionalMarginal`, `MeasureTheory.ProbabilityMeasure.directionalMarginal_neg`, `MeasureTheory.ProbabilityMeasure.directionalMarginal_smul`.
- `MeasureTheory.charFun_re`, `MeasureTheory.charFun_im`, `MeasureTheory.even_charFun_of_isNegInvariant`, `MeasureTheory.charFun_im_eq_zero_of_isNegInvariant`, `MeasureTheory.charFun_eq_integral_cos_of_isNegInvariant`, `MeasureTheory.isNegInvariant_iff_even_charFun`, `MeasureTheory.isNegInvariant_iff_forall_charFun_im_eq_zero`, `MeasureTheory.isNegInvariant_iff_forall_charFun_eq_integral_cos`, `MeasureTheory.isNegInvariant_tfae`, `TauCeti.isNegInvariant_bochnerMeasure_iff_even`, `TauCeti.isNegInvariant_bochnerMeasure_iff_forall_im_eq_zero`, `TauCeti.isNegInvariant_bochnerMeasure_tfae`.
- `MeasureTheory.charFun_directionalMarginal`, `MeasureTheory.Measure.ext_of_forall_directionalMarginal_eq`, `MeasureTheory.Measure.ext_iff_forall_directionalMarginal_eq`, `MeasureTheory.ProbabilityMeasure.ext_of_forall_directionalMarginal_eq`, `MeasureTheory.ProbabilityMeasure.ext_iff_forall_directionalMarginal_eq`, `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_directionalMarginal_tendsto`.
- `TauCeti.euclideanL1Tent`, `TauCeti.euclideanL1Tent_def`, `TauCeti.euclideanL1Tent_apply`, `TauCeti.euclideanL1Tent_zero`, `TauCeti.euclideanL1Tent_neg`, `TauCeti.even_euclideanL1Tent`, `TauCeti.euclideanL1Tent_nonneg`, `TauCeti.euclideanL1Tent_le_one`, `TauCeti.continuous_euclideanL1Tent`, `TauCeti.hasCompactSupport_euclideanL1Tent`, `TauCeti.euclideanL1Tent_smul_of_eq_zero`, `TauCeti.euclideanL1Tent_smul_of_ne_zero`, `TauCeti.continuous_euclideanL1Tent_smul`, `TauCeti.isPositiveDefiniteSub_euclideanL1Tent_smul`, `TauCeti.existsUnique_probabilityMeasure_charFun_euclideanL1Tent_smul`, `TauCeti.sliceCounterexamplePoint`, `TauCeti.sliceCounterexamplePoint_def`, `TauCeti.sliceCounterexamplePoint_zero`, `TauCeti.sliceCounterexamplePoint_one`, `TauCeti.sliceCounterexamplePoint_two`, `TauCeti.sliceCounterexamplePoint_three`, `TauCeti.sliceCounterexamplePoint_four`, `TauCeti.sliceCounterexamplePoint_five`, `TauCeti.sliceCounterexamplePoint_six`, `TauCeti.sliceCounterexampleWeight`, `TauCeti.sliceCounterexampleWeight_def`, `TauCeti.sliceCounterexampleWeight_zero`, `TauCeti.sliceCounterexampleWeight_of_ne_zero`, `TauCeti.sliceCounterexample_quadraticForm_eq_neg_two`, `TauCeti.not_isPositiveDefiniteSub_euclideanL1Tent_three`, `TauCeti.not_exists_isFiniteMeasure_charFun_euclideanL1Tent_three`, `TauCeti.exists_slicePositiveDefinite_not_isPositiveDefiniteSub_three`.

**Sources**: [Cramér & Wold 1936](https://doi.org/10.1112/jlms/s1-11.4.290), *Some Theorems on Distribution Functions*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Lions--Magenes Evolution Theorem, Energy Identity, and Grönwall Estimate

`PaperLib.Analysis.Bochner.EvolutionSobolev.LionsMagenes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/EvolutionSobolev/LionsMagenes.lean) · 29 public theorems · 6 definitions · 1,439 lines

Let `V ↪ H ↪ V*` be a real Gelfand triple (`EvolutionGelfandTriple`), consisting of a real Banach space `V`, a real Hilbert space `H`, and a continuous linear injection `embed : V →L[ℝ] H` with dense range. For any exponents `p, q : ℝ≥0∞` and endpoints `a, b : ℝ`, we define the Lions--Magenes evolution space `InLionsSpace` of pairs `(u, u')` with `u ∈ L^p(a, b; V)` and `u' ∈ L^q(a, b; V*)` the weak time derivative of `embedDual ∘ u` on `(a, b)`; the main theorems assume `a < b`, `1 < p < ∞`, and Hölder conjugacy `1/p + 1/q = 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`EvolutionGelfandTriple`, `EvolutionGelfandTriple.toDual`, `EvolutionGelfandTriple.toDual_def`, `EvolutionGelfandTriple.embedDual`, `EvolutionGelfandTriple.embedDual_def`, `EvolutionGelfandTriple.toDual_apply`, `EvolutionGelfandTriple.embedDual_apply`, `EvolutionGelfandTriple.norm_toDual`, `EvolutionGelfandTriple.injective_toDual`, `EvolutionGelfandTriple.injective_embedDual`, `EvolutionGelfandTriple.flip_embedDual`, `EvolutionGelfandTriple.self`, `EvolutionGelfandTriple.sobolevH10`, `EvolutionGelfandTriple.not_surjective_sobolevH10_unitInterval`, `InLionsSpace`, `inLionsSpace_def`, `InLionsSpace.memLp`, `InLionsSpace.memLp_deriv`, `InLionsSpace.hasWeakTimeDerivOn`, `inLionsSpace_zero`, `inLionsSpace_of_contDiff`, `inLionsSpace_ramp`, `exists_nonzero_inLionsSpace`, `InLionsSpace.add`, `InLionsSpace.neg`, `InLionsSpace.sub`, `InLionsSpace.const_smul`, `InLionsSpace.integrableOn_pairing`, `exists_seq_contDiff_tendsto_lionsSpace`, `lionsMagenes_continuous_into_pivot`, `lionsMagenes_energy_identity`, `lionsMagenes_absolutelyContinuous_norm_sq`, `lionsMagenes_bilinear_ibp`, `lionsMagenes_gronwall_apriori`, `lionsMagenes_eq_zero_of_energy_le`

**Sources**: [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Bochner--Sobolev Weak Time Derivatives, FTC, Hölder Embedding, and Integration by Parts

`PaperLib.Analysis.Bochner.EvolutionSobolev.WeakTimeDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/EvolutionSobolev/WeakTimeDerivative.lean) · 32 public theorems · 1 definitions · 791 lines

For a real Banach space `X` and an open interval `(a, b) ⊂ ℝ`, this module develops the one-dimensional Bochner--Sobolev calculus for `W^{1,p}(a, b; X)` (`1 ≤ p ≤ ∞`):

1. **Weak time derivatives (`HasWeakTimeDerivOn`)**: specialization of distributional directional derivatives on `(a, b)` in direction `1 : ℝ` (`TauCeti.HasWeakLineDerivOn`), characterized equivalently against compactly supported smooth test functions `φ ∈ C_c^∞(a, b)` with `∫_{(a, b)} φ'(t) • u(t) dt = -∫_{(a, b)} φ(t) • u'(t) dt`, together with almost-everywhere uniqueness, linearity, continuous linear post-composition, and classical consistency.
2. **Bochner--Sobolev Fundamental Theorem of Calculus**: `u' ∈ L^1((a, b); X)` (in particular, `u' ∈ L^p((a, b); X)` for any `1 ≤ p ≤ ∞`) satisfies `HasWeakTimeDerivOn u u' a b` if and only if `u` agrees almost everywhere on `(a, b)` with `t ↦ x₀ + ∫_a^t u'(s) ds` for some `x₀ ∈ X`.
3. **Exact `C^{0, 1 - 1/p}([a, b]; X)` Hölder regularity and `W^{1,p} ↪ C([a, b]; X)` embedding**: every `u` with `u' ∈ L^p((a, b); X)` (`1 ≤ p ≤ ∞`) admits a unique continuous representative `v` on `[a, b]` satisfying `‖v t - v s‖ ≤ |t - s|^{1 - 1/p} ‖u'‖_{L^p(a, b; X)}` (including the Lipschitz endpoint `p = ∞` where `1 - 1/∞ = 1` and the `L^1` endpoint `p = 1` where `1 - 1/1 = 0`), as well as the sharp supremum-norm embedding bound from `W^{1,p}(a, b; X)` into `C([a, b]; X)`.
4. **Bilinear and scalar boundary integration by parts**: for any continuous bilinear pairing `B : X →L[ℝ] Y →L[ℝ] Z` of Banach spaces and `u', v' ∈ L^1((a, b))`, the continuous representatives satisfy `B(u(t), v(t)) - B(u(s), v(s)) = ∫_s^t (B(u'(r), v(r)) + B(u(r), v'(r)))` for all `s, t ∈ [a, b]`, proved directly by Fubini's theorem on the triangular regions of `[s, t] × [s, t]`.

**Main declarations**

- `Analysis.EvolutionSobolev.HasWeakTimeDerivOn`, `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_def`, `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_iff_testFunction`
- `Analysis.EvolutionSobolev.weakTimeDeriv_unique_ae`, `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_of_integral_rep`, `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_iff_exists_integral_rep`
- `Analysis.EvolutionSobolev.exists_holderContinuous_rep_of_memLp`, `Analysis.EvolutionSobolev.holderOnWith_of_hasWeakTimeDerivOn`, `Analysis.EvolutionSobolev.bochnerSobolev_supNorm_embedding`, `Analysis.EvolutionSobolev.exists_continuousMap_embedding_of_memLp`
- `Analysis.EvolutionSobolev.bochner_integration_by_parts`, `Analysis.EvolutionSobolev.bochner_integration_by_parts_smul`
- `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_ramp`, `Analysis.EvolutionSobolev.hasWeakTimeDerivOn_abs_smul`

**Sources**: [Lions & Magenes 1972](https://doi.org/10.1007/978-3-642-65217-2), *Non-Homogeneous Boundary Value Problems and Applications*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Hytönen, van Neerven, Veraar & Weis 2016](https://doi.org/10.1007/978-3-319-48520-1), *Analysis in Banach Spaces*; [Roubíček 2012](https://doi.org/10.1007/978-3-0348-0513-1), *Nonlinear Partial Differential Equations with Applications*


### Gil-Pelaez's Fourier–Stieltjes Cumulative Distribution Inversion Theorem

`PaperLib.Analysis.Bochner.GilPelaezInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/GilPelaezInversion.lean) · 23 public theorems · 3 definitions · 573 lines

Gil-Pelaez's inversion formula (J. Gil-Pelaez, *Note on the inversion theorem*, Biometrika 38 (1951), 481–482) recovers the cumulative distribution function of a Borel probability measure `μ` on `ℝ` directly from its characteristic function `charFun μ`, assigning weight `1 / 2` to any atom at the evaluation point `x`.

**Main declarations**

- `MeasureTheory.gilPelaezIntegrand`, `MeasureTheory.gilPelaezIntegrand_def`, `MeasureTheory.gilPelaezIntegrand_zero_right`, `MeasureTheory.gilPelaezIntegrand_zero_measure`, `MeasureTheory.gilPelaezIntegrand_eq_charFun_neg`, `MeasureTheory.gilPelaezIntegrand_eq_integral_sin_div`.
- `MeasureTheory.gilPelaezTruncated`, `MeasureTheory.gilPelaezTruncated_def`, `MeasureTheory.gilPelaezTruncated_same`, `MeasureTheory.gilPelaezTruncated_zero_measure`, `MeasureTheory.gilPelaezIntegral`, `MeasureTheory.gilPelaezIntegral_def`, `MeasureTheory.gilPelaezIntegral_zero_measure`.
- `MeasureTheory.integral_gilPelaezIntegrand_eq_integral_sineIntegral`, `MeasureTheory.tendsto_gilPelaezTruncated_eps_zero`, `MeasureTheory.gilPelaezTruncated_zero_eq_integral_sineIntegral_of_integrable_id`.
- `MeasureTheory.tendsto_gilPelaez_sineIntegral_atTop`, `MeasureTheory.tendsto_gilPelaezTruncated_zero_atTop`, `MeasureTheory.tendsto_gilPelaezTruncated_zero_atTop_of_null`, `MeasureTheory.tendsto_gilPelaezTruncated_zero_atTop_of_nullSingletonClass`.
- `MeasureTheory.gilPelaezIntegral_eq_measureReal_Iio_add_half`, `MeasureTheory.gilPelaezIntegral_eq_measureReal_Iio_of_null`, `MeasureTheory.gilPelaezIntegral_eq_measureReal_Iio_of_nullSingletonClass`.
- `MeasureTheory.gilPelaezTruncated_dirac_self`, `MeasureTheory.tendsto_gilPelaezTruncated_dirac_of_lt`, `MeasureTheory.tendsto_gilPelaezTruncated_dirac_of_gt`.

**Sources**: [Gil-Pelaez 1951](https://doi.org/10.1093/biomet/38.3-4.481), *Note on the Inversion Theorem*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions: A mathematical study of the Laplace-Gaussian law*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Klenke 2020](https://doi.org/10.1007/978-3-030-56402-5), *Probability Theory*


### Gil-Pelaez Fourier Inversion and Kolmogorov-Distance Transfer Inequality

`PaperLib.Analysis.Bochner.KolmogorovInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/KolmogorovInversion.lean) · 16 public theorems · 0 definitions · 707 lines

For two atomless Borel probability measures `μ` and `ν` on `ℝ` whose characteristic-function difference satisfies the one-sided logarithmic integrability condition `IntegrableOn (fun t ↦ ‖charFun μ t - charFun ν t‖ / t) (Set.Ioi 0)`, Paul Lévy's interval inversion formula combines with the Riemann–Lebesgue lemma as the lower endpoint tends to `-∞` to yield an exact Gil-Pelaez identity for `cdf μ x - cdf ν x` and a uniform Kolmogorov-distance transfer bound.

**Main declarations**

- `MeasureTheory.integrable_charFun_sub_div_I_mul`, `MeasureTheory.integral_norm_charFun_sub_div_eq_two_mul_Ioi`.
- `MeasureTheory.integrable_levyFreqMultiplier_mul_charFun_sub`, `MeasureTheory.measureReal_Ioc_sub_eq_integral_levyFreqMultiplier`, `MeasureTheory.measureReal_Ioc_sub_eq_re_integral_levyFreqMultiplier`.
- `MeasureTheory.cdf_sub_cdf_eq_neg_re_integral`.
- `MeasureTheory.abs_cdf_sub_cdf_le_inv_pi_mul_integral`, `MeasureTheory.bddAbove_range_abs_cdf_sub_cdf`, `MeasureTheory.iSup_abs_cdf_sub_cdf_le_inv_pi_mul_integral`, `MeasureTheory.iSup_abs_cdf_sub_cdf_le_split`.
- `MeasureTheory.nullSingletonClass_conv_right`, `MeasureTheory.nullSingletonClass_conv_left`.
- `MeasureTheory.integrableOn_norm_charFun_expMeasure_sub_div_Ioi`, `MeasureTheory.exists_probabilityMeasure_pair_kolmogorov_inversion_witness`, `MeasureTheory.not_integrableOn_norm_charFun_dirac_zero_sub_one_div_Ioi`, `MeasureTheory.exists_probabilityMeasure_pair_kolmogorov_inversion_counterexample`.

**Sources**: [Gil-Pelaez 1951](https://doi.org/10.1093/biomet/38.3-4.481), *Note on the Inversion Theorem*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions: A mathematical study of the Laplace-Gaussian law*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Paul Lévy's General Fourier–Stieltjes Inversion Theorem

`PaperLib.Analysis.Bochner.LevyInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/LevyInversion.lean) · 47 public theorems · 3 definitions · 929 lines

Whereas modulated Cesàro frequency averaging recovers singleton masses, integrating a characteristic function against the Fourier transform of an interval `[a, b]` recovers cumulative interval masses, assigning weight `1 / 2` to any atoms sitting at the endpoints `a` and `b`.

**Main declarations**

- `MeasureTheory.levyFreqMultiplier`, `MeasureTheory.levyFreqMultiplier_def`, `MeasureTheory.levyFreqMultiplier_same`, `MeasureTheory.levyFreqMultiplier_symm`, `MeasureTheory.levyFreqMultiplier_zero_right`, `MeasureTheory.continuous_levyFreqMultiplier`, `MeasureTheory.levyFreqMultiplier_of_ne_zero`, `MeasureTheory.norm_levyFreqMultiplier_le`, `MeasureTheory.norm_levyFreqMultiplier_le_of_le`.
- `MeasureTheory.levyInversionIntegral`, `MeasureTheory.levyInversionIntegral_def`, `MeasureTheory.levyInversionIntegral_zero_cutoff`, `MeasureTheory.levyInversionIntegral_same`, `MeasureTheory.levyInversionIntegral_zero_measure`, `MeasureTheory.levyInversionIntegral_neg_cutoff`, `MeasureTheory.levyInversionIntegral_symm`.
- `MeasureTheory.tendsto_integral_sinc_atBot`, `MeasureTheory.tendsto_integral_sinc_neg_self_atTop`, `MeasureTheory.abs_integral_sinc_zero_le_four`, `MeasureTheory.abs_integral_sinc_le`, `MeasureTheory.exists_pos_abs_integral_sinc_le`.
- `MeasureTheory.levySincWindow`, `MeasureTheory.levySincWindow_def`, `MeasureTheory.abs_levySincWindow_le`, `MeasureTheory.levyInversionIntegral_eq_integral_sinc_window`, `MeasureTheory.levyInversionIntegral_re`, `MeasureTheory.levyInversionIntegral_im`, `MeasureTheory.tendsto_levySincWindow_of_lt_left`, `MeasureTheory.tendsto_levySincWindow_left_endpoint`, `MeasureTheory.tendsto_levySincWindow_of_mem_Ioo`, `MeasureTheory.tendsto_levySincWindow_right_endpoint`, `MeasureTheory.tendsto_levySincWindow_of_gt_right`, `MeasureTheory.tendsto_levySincWindow_atTop`.
- `MeasureTheory.tendsto_levyInversionIntegral_atTop`, `MeasureTheory.tendsto_levyInversionIntegral_re_atTop`, `MeasureTheory.measureReal_Ioo_add_half_endpoints`, `MeasureTheory.tendsto_levyInversionIntegral_half_Ioc_add_Ico`.
- `MeasureTheory.measureReal_Ioo_eq_Ioc_of_null_endpoints`, `MeasureTheory.measureReal_Ioc_eq_Icc_of_null_endpoints`, `MeasureTheory.tendsto_levyInversionIntegral_of_null_endpoints`, `MeasureTheory.tendsto_levyInversionIntegral_of_nullSingletonClass`, `MeasureTheory.nullSingletonClass_of_integrable_charFun`, `MeasureTheory.integrable_levyFreqMultiplier_mul_charFun`, `MeasureTheory.measureReal_Ioc_eq_integral_levyFreqMultiplier_mul_charFun`, `MeasureTheory.measureReal_Ioc_eq_re_integral_levyFreqMultiplier_mul_charFun`, `MeasureTheory.measureReal_Ioc_eq_intervalIntegral_charFunDensity`.
- `MeasureTheory.tendsto_levyInversionIntegral_dirac_left`, `MeasureTheory.dirac_left_measureReal_Ioc_eq_zero`, `MeasureTheory.dirac_left_measureReal_Icc_eq_one`, `MeasureTheory.exists_probabilityMeasure_levyInversionIntegral_tendsto_half`.

**Sources**: [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions: A mathematical study of the Laplace-Gaussian law*; [Gil-Pelaez 1951](https://doi.org/10.1093/biomet/38.3-4.481), *Note on the Inversion Theorem*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Matrix-Valued Positive-Definite Kernels and Cramér's Spectral Density Theorem

`PaperLib.Analysis.Bochner.MatrixSpectralDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/MatrixSpectralDensity.lean) · 48 public theorems · 5 definitions · 1,173 lines

This module develops the theory of matrix-valued positive-definite kernels on additive commutative groups, the angular-frequency Fourier transform and inversion on finite-dimensional real inner product spaces, and Cramér's 1940 spectral density characterization for continuous entrywise `L¹` matrix-valued covariance functions:

1. **Matrix-valued positive-definite kernels (`Matrix.IsPosDefKernel`)**: a function `C : G → Matrix ι ι ℂ` on an additive commutative group `G` is positive definite when every finite block Hermitian form `∑ i, ∑ j, ∑ k, ∑ l, a i k * conj (a j l) * C (s k - s l) i j` is a nonnegative real number. We establish closure under zero, addition, nonnegative real scaling, and matrix congruence `h ↦ B * C h * Bᴴ`; scalar quadratic projections `h ↦ ∑ i, ∑ j, u i * conj (u j) * C h i j` into `TauCeti.IsPositiveDefiniteSub` (including diagonal entries); Hermitian reflection symmetry `C (-h) = (C h)ᴴ`; positive semidefiniteness of `C 0`; `1 × 1` equivalence with `TauCeti.IsPositiveDefiniteSub`; and the `2 × 2` Hermitian positive-semidefinite entrywise Cauchy–Schwarz / determinant inequalities (`Matrix.PosSemidef.norm_sq_le_mul_diag`, `Matrix.PosSemidef.diag_re_nonneg`, `Matrix.PosSemidef.diag_im_eq_zero`, `Matrix.PosSemidef.apply_eq_conj_swap`).
2. **Angular-frequency Euclidean Fourier transform and inversion**: on a finite-dimensional real inner product space `E`, we define the spectral density transform `MeasureTheory.spectralDensityTransform C ω = (2π)^{-d} ∫_E exp(-i ⟪ω, h⟫) C(h) dh` and the spectral covariance transform `MeasureTheory.spectralCovTransform f h = ∫_E exp(i ⟪ω, h⟫) f(ω) dω`, together with their entrywise matrix counterparts `Matrix.spectralDensityTransform` and `Matrix.spectralCovTransform`. Bridging to Mathlib's `𝓕` and `𝓕⁻` via the frequency scaling `ω ↦ (2π)⁻¹ • ω` yields linearity, conjugation laws, continuity on `L¹`, two-sided Fourier inversion, and `L¹` almost-everywhere (and continuous pointwise) uniqueness.
3. **Cramér's Spectral Density Theorem (1940)**:
- *Sufficiency* (`Matrix.continuous_and_isPosDefKernel_spectralCovTransform`): if `f : E → Matrix ι ι ℂ` is entrywise integrable and a.e. positive semidefinite, then `Matrix.spectralCovTransform f` is entrywise continuous and satisfies `Matrix.IsPosDefKernel`.
- *Necessity and inversion* (`Matrix.spectralDensityTransform_posSemidef_and_inversion`): if `C : E → Matrix ι ι ℂ` is entrywise continuous, entrywise integrable, and satisfies `Matrix.IsPosDefKernel C`, then `f = Matrix.spectralDensityTransform C` is entrywise continuous, entrywise integrable, everywhere positive semidefinite, and satisfies `Matrix.spectralCovTransform f h = C h` for all `h`.
- *Equivalence* (`Matrix.isPosDefKernel_iff_exists_posSemidef_spectralDensity`): characterization of `Matrix.IsPosDefKernel C` for entrywise continuous `L¹` matrix functions via existence of an entrywise integrable a.e. positive-semidefinite spectral density (and uniquely up to a.e. equality, or pointwise among continuous densities).
4. **Sharpness and non-vacuity witnesses on nontrivial carriers**: the Gaussian identity covariance `h ↦ exp (-‖h‖²) • 1` on `E = ℝ`, `ι = Fin 2` is positive definite with strictly positive Gaussian spectral density; `-1` fails `Matrix.IsPosDefKernel`; and the constant `1` matrix on `ℝ` is continuous and `IsPosDefKernel` yet admits no `L¹` spectral density by the Riemann–Lebesgue lemma, proving that the `L¹` hypothesis in Cramér's density theorem is sharp.

**Main declarations**

- `Matrix.IsPosDefKernel`, `Matrix.isPosDefKernel_def`, `Matrix.isPosDefKernel_iff`: matrix-valued positive-definite kernels on additive commutative groups.
- `Matrix.isPosDefKernel_zero`, `Matrix.IsPosDefKernel.add`, `Matrix.IsPosDefKernel.smul_nonneg`, `Matrix.IsPosDefKernel.conjTranspose_mul_mul`, `Matrix.IsPosDefKernel.isPositiveDefiniteSub_quadratic`, `Matrix.IsPosDefKernel.isPositiveDefiniteSub_diag`, `Matrix.IsPosDefKernel.apply_neg_eq_conjTranspose`, `Matrix.IsPosDefKernel.apply_eq_conj_neg_swap`, `Matrix.IsPosDefKernel.posSemidef_zero`, `Matrix.isPosDefKernel_iff_isPositiveDefiniteSub_finOne`: structural properties and `1 × 1` equivalence.
- `Matrix.PosSemidef.diag_re_nonneg`, `Matrix.PosSemidef.diag_im_eq_zero`, `Matrix.PosSemidef.apply_eq_conj_swap`, `Matrix.PosSemidef.norm_sq_le_mul_diag`: entrywise Hermitian positive-semidefinite Cauchy–Schwarz inequalities.
- `MeasureTheory.spectralDensityTransform`, `MeasureTheory.spectralDensityTransform_def`, `MeasureTheory.spectralDensityTransform_apply`, `MeasureTheory.spectralDensityTransform_eq_fourier`, `MeasureTheory.spectralCovTransform`, `MeasureTheory.spectralCovTransform_def`, `MeasureTheory.spectralCovTransform_apply`, `MeasureTheory.spectralCovTransform_eq_fourierInv`, `MeasureTheory.spectralCovTransform_spectralDensityTransform`, `MeasureTheory.spectralDensityTransform_spectralCovTransform`, `MeasureTheory.ae_eq_of_spectralCovTransform_eq`, `MeasureTheory.eq_of_spectralCovTransform_eq`: angular-frequency Fourier transform, inversion, and uniqueness.
- `Matrix.spectralDensityTransform`, `Matrix.spectralDensityTransform_def`, `Matrix.spectralDensityTransform_apply`, `Matrix.spectralCovTransform`, `Matrix.spectralCovTransform_def`, `Matrix.spectralCovTransform_apply`: entrywise matrix spectral transforms.
- `Matrix.continuous_and_isPosDefKernel_spectralCovTransform`, `Matrix.spectralDensityTransform_posSemidef_and_inversion`, `Matrix.isPosDefKernel_iff_exists_posSemidef_spectralDensity`: Cramér's Spectral Density Theorem (1940).
- `Matrix.isPosDefKernel_gaussianIdentity`, `Matrix.not_isPosDefKernel_neg_one`, `Matrix.exists_isPosDefKernel_and_not`, `Matrix.isPosDefKernel_const_one`, `Matrix.not_exists_integrable_spectralCovTransform_const_one`: positive, negative, and sharpness witnesses.

**Sources**: [Cramér 1940](https://doi.org/10.2307/1968827), *On the Theory of Stationary Random Processes*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Plancherel $L^2$ Absolute Continuity and Density Energy Theorem

`PaperLib.Analysis.Bochner.PlancherelDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/PlancherelDensity.lean) · 21 public theorems · 1 definitions · 671 lines

A finite Borel measure `μ` on `ℝ` has square-integrable characteristic function `MemLp (charFun μ) 2 volume` (equivalently `Integrable (fun ξ ↦ ‖charFun μ ξ‖ ^ 2) volume`) if and only if `μ` is absolutely continuous with respect to Lebesgue measure (`μ ≪ volume`) and its Radon–Nikodym derivative `x ↦ (μ.rnDeriv volume x).toReal` belongs to $L^2(\mathbb{R})$, in which case the Plancherel energy identity holds: $$\int_{\mathbb{R}} \left(\frac{\mathrm{d}\mu}{\mathrm{d}x}(x)\right)^2 \mathrm{d}x = \frac{1}{2\pi} \int_{\mathbb{R}} |\hat{\mu}(\xi)|^2 \,\mathrm{d}\xi.$$

**Main declarations**

- `MeasureTheory.memLp_charFun_two_iff_integrable_norm_sq`: equivalence between `MemLp (charFun μ) 2 volume` and `Integrable (fun ξ ↦ ‖charFun μ ξ‖ ^ 2) volume`.
- `MeasureTheory.eq_withDensity_ofReal_rnDeriv`, `MeasureTheory.charFun_eq_integral_rnDeriv`, `MeasureTheory.memLp_charFun_two_of_absolutelyContinuous`: Radon–Nikodym reconstruction, Fourier representation of `charFun μ`, and forward $L^2$ membership for `μ ≪ volume`.
- `MeasureTheory.absolutelyContinuous_of_memLp_charFun_two`, `MeasureTheory.memLp_rnDeriv_of_memLp_charFun_two`: converse absolute continuity and $L^2$ Radon–Nikodym regularity from `MemLp (charFun μ) 2 volume`.
- `MeasureTheory.memLp_charFun_two_iff`, `MeasureTheory.integrable_norm_charFun_sq_iff`: full two-way Plancherel $L^2$ characterizations.
- `MeasureTheory.integral_sq_rnDeriv_eq_inv_two_pi_mul_integral_norm_charFun_sq`, `MeasureTheory.integral_sq_rnDeriv_eq_inv_two_pi_mul_integral_norm_charFun_sq_of_ac`: Plancherel energy identity `∫ x, ((μ.rnDeriv volume x).toReal) ^ 2 = (2 * π)⁻¹ * ∫ ξ, ‖charFun μ ξ‖ ^ 2`.
- `MeasureTheory.memLp_charFun_two_of_norm_le_div_one_add_abs_rpow`, `MeasureTheory.absolutelyContinuous_and_memLp_rnDeriv_of_norm_le_div_one_add_abs_rpow`: algebraic decay corollary for `M > 1 / 2`.
- `MeasureTheory.isProbabilityMeasure_half_smul_restrict_Icc`, `MeasureTheory.memLp_charFun_half_smul_restrict_Icc`, `MeasureTheory.not_integrable_charFun_half_smul_restrict_Icc`, `MeasureTheory.integral_sq_rnDeriv_half_smul_restrict_Icc`, `MeasureTheory.integral_sq_rnDeriv_half_smul_restrict_Icc_pos`, `MeasureTheory.exists_probabilityMeasure_memLp_charFun_two_not_integrable`: compactly supported uniform law in $L^2 \setminus L^1$ with positive $L^2$ density energy.
- `MeasureTheory.not_absolutelyContinuous_dirac_zero_volume`, `MeasureTheory.not_memLp_charFun_dirac_zero_two`, `MeasureTheory.exists_probabilityMeasure_not_memLp_charFun_two`: Dirac sharpness counterexample.

**Sources**: [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions: A mathematical study of the Laplace-Gaussian law*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*


### Triangular Tent Kernels, Dyadic Convex Interpolation, and Pólya's Criterion

`PaperLib.Analysis.Bochner.PolyaCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/PolyaCriterion.lean) · 90 public theorems · 4 definitions · 1,072 lines

Flags: 2 formalization caveats

This module develops Pólya's convexity criterion for characteristic functions on `ℝ` and symmetric $\alpha$-stable laws ($\alpha \in (0, 1]$) via triangular tent kernels and dyadic convex interpolation:

1. **Tent kernels (`TauCeti.unnormalizedTent`, `TauCeti.tentKernel`)**: $\tau_a$, $\Lambda_a$, $L^2$ indicator overlap, positive definiteness, and the Fejér probability law.
2. **Dyadic convex interpolation (`TauCeti.dyadicTentWeight`, `TauCeti.dyadicTentComb`)**: antitonicity, limit $\inf_{t \ge 0} f(t)$, and exact nonnegative tent-comb approximation.
3. **Pólya's criterion, symmetric $\alpha$-stable laws, and sharpness**: representing measures, atomlessness, $\mathrm{e}^{-c |t|^{\alpha}}$ ($\alpha \in (0, 1]$), and sharpness witnesses.

**Main declarations**

- `TauCeti.unnormalizedTent`, `TauCeti.tentKernel`, `TauCeti.isPositiveDefiniteSub_tentKernel`.
- `TauCeti.dyadicTentWeight`, `TauCeti.dyadicTentComb`, `TauCeti.tendsto_dyadicTentComb`.
- `TauCeti.isPositiveDefiniteSub_of_polya`, `TauCeti.polya_criterion`, `TauCeti.nullSingletonClass_of_polya`, `TauCeti.existsUnique_probabilityMeasure_charFun_exp_neg_mul_abs_rpow`.

**Sources**: [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions: A mathematical study of the Laplace-Gaussian law*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Klenke 2020](https://doi.org/10.1007/978-3-030-56402-5), *Probability Theory*


### Gelfand–Raikov Character Separation, Signed Convolution, and Fourier–Stieltjes Uniqueness

`PaperLib.Analysis.Bochner.PontryaginSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/PontryaginSeparation.lean) · 76 public theorems · 7 definitions · 1,250 lines

Dualizing Bochner's representation theorem on a locally compact Hausdorff abelian (LCA) group `G` yields operational harmonic analysis on `G` itself without assuming Pontryagin biduality:

1. **Polish structure of second-countable locally compact groups** (`TopologicalSpace.polishSpace_of_locallyCompactGroup`, `TopologicalSpace.polishSpace_of_locallyCompactAddGroup`).
2. **Gelfand–Raikov character separation and trigonometric polynomials** (`PontryaginDual.exists_ne_one_of_ne_zero`, `PontryaginDual.exists_ne_one_of_ne_one`, `PontryaginDual.charBoundedContinuous`, `PontryaginDual.charPoly`, `PontryaginDual.separatesPoints_charPoly`).
3. **LCA characteristic functions of measures** (`MeasureTheory.Measure.pontryaginCharFun`): pushforward, product, and convolution multiplicativity, compact-open continuity, probability character rigidity and support containment, and Fourier–Stieltjes uniqueness.
4. **Jordan-decomposition convolution and Fourier–Stieltjes uniqueness of signed measures** (`MeasureTheory.SignedMeasure.conv`, `MeasureTheory.SignedMeasure.pontryaginCharFun`).
5. **Explicit separation witnesses on `ℝ` and `ℤ` and indiscrete `ZMod 2` Hausdorff sharpness**.

**Main declarations**

- `TopologicalSpace.polishSpace_of_locallyCompactGroup`, `TopologicalSpace.polishSpace_of_locallyCompactAddGroup`, `TopologicalSpace.standardBorelSpace_of_locallyCompactGroup`, `TopologicalSpace.standardBorelSpace_of_locallyCompactAddGroup`.
- `PontryaginDual.exists_ne_one_of_ne_zero`, `PontryaginDual.exists_ne_one_of_ne_one`, `PontryaginDual.charBoundedContinuous`, `PontryaginDual.charMonoidHom`, `PontryaginDual.charPoly`, `PontryaginDual.separatesPoints_charPoly`.
- `MeasureTheory.Measure.pontryaginCharFun`, `MeasureTheory.Measure.pontryaginCharFun_map`, `MeasureTheory.Measure.pontryaginCharFun_prod`, `MeasureTheory.Measure.pontryaginCharFun_conv`, `MeasureTheory.Measure.continuous_pontryaginCharFun_of_isTightMeasureSet`, `MeasureTheory.Measure.continuous_pontryaginCharFun_of_innerRegular`, `MeasureTheory.Measure.continuous_pontryaginCharFun`, `MeasureTheory.Measure.eq_one_ae_of_pontryaginCharFun_eq_one`, `MeasureTheory.Measure.support_subset_of_pontryaginCharFun_eq_one`, `MeasureTheory.Measure.ext_of_forall_pontryaginCharFun_eq`, `MeasureTheory.Measure.ext_of_forall_pontryaginCharFun_eq_of_innerRegular`.
- `MeasureTheory.SignedMeasure.conv`, `MeasureTheory.Measure.toSignedMeasure_conv`, `MeasureTheory.SignedMeasure.conv_comm`, `MeasureTheory.SignedMeasure.conv_assoc`, `MeasureTheory.SignedMeasure.add_conv`, `MeasureTheory.SignedMeasure.conv_add`, `MeasureTheory.SignedMeasure.smul_conv`, `MeasureTheory.SignedMeasure.conv_smul`, `MeasureTheory.SignedMeasure.conv_dirac_zero`, `MeasureTheory.SignedMeasure.dirac_zero_conv`, `MeasureTheory.SignedMeasure.pontryaginCharFun`, `MeasureTheory.Measure.pontryaginCharFun_toSignedMeasure`, `MeasureTheory.SignedMeasure.pontryaginCharFun_conv`, `MeasureTheory.SignedMeasure.ext_of_forall_pontryaginCharFun_eq`.
- `PontryaginDual.realChar`, `PontryaginDual.realChar_separation_witness`, `PontryaginDual.exists_signedMeasure_real_pontryaginCharFun_witness`, `PontryaginDual.int_separation_witness`, `PontryaginDual.eq_one_of_topologicalSpace_eq_top`, `PontryaginDual.indiscrete_addCommGroup_counterexample`, `PontryaginDual.indiscrete_zmod_two_counterexample`.

**Sources**: [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*


### Shift-Invariant Kernels, Bochner Spectral Feature Maps, and Characteristic MMD Identities

`PaperLib.Analysis.Bochner.PosDefInterop.ShiftInvariantBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/PosDefInterop/ShiftInvariantBridge.lean) · 26 public theorems · 4 definitions · 825 lines

This module establishes the harmonic-analytic interoperability bridge between subtraction-form positive-definite functions (`TauCeti.IsPositiveDefiniteSub`), Bochner spectral measures (`TauCeti.bochnerMeasure`), Gaussian-process covariance kernels (`ProbabilityTheory.IsCovarianceKernel`), reproducing kernel Hilbert spaces (`RKHS`), and kernel maximum mean discrepancy (`RKHS.mmd`):

1. **Shift-invariant positive-definiteness and origin-continuity upgrades**: proves the exact equivalences between `Matrix.PosSemidef (fun x y ↦ ψ (x - y))`, `ProbabilityTheory.IsCovarianceKernel (fun x y ↦ ψ (x - y))`, and `TauCeti.IsPositiveDefiniteSub`, together with the strict positive-definiteness equivalence and the upgrade from continuity at `0` to uniform continuity, joint continuity, and uniform diagonal boundedness `|ψ z| ≤ ψ 0`.
2. **Bochner `L²` spectral feature maps and canonical RKHS linear isometries**:
- Constructs the complex Fourier-atom feature map `bochnerFeatureLp Λ : V → Lp ℂ 2 Λ` sending `x ↦ (q ↦ fourierAtom (-x) q)` and proves that for `Λ = TauCeti.bochnerMeasure ψ` its `L²` inner product recovers `ψ (x - y)`, inducing the canonical `ℂ`-linear isometry `bochnerRKHSIsometry : H →ₗᵢ[ℂ] Lp ℂ 2 (TauCeti.bochnerMeasure ψ)`.
- Constructs the real cosine–sine spectral feature map `bochnerTrigFeatureLp Λ : V → WithLp 2 (Lp ℝ 2 Λ × Lp ℝ 2 Λ)` and induces the canonical `ℝ`-linear isometry `bochnerRealRKHSIsometry` out of any complete real scalar RKHS `H` with shift-invariant kernel `ψ (x - y)`.
3. **Bochner spectral integral identities for kernel MMD and full-support metricity**: proves automatic strong measurability of `RKHS.kerFun H · 1` for continuous shift-invariant kernels on finite-dimensional real inner-product spaces, establishes the spectral MMD identities `RKHS.mmd H P Q ^ 2 = ∫ q, ‖signedFourierTransform (P - Q) q‖² ∂Λ` and `RKHS.mmd H P Q ^ 2 = ∫ q, ‖charFun P ((-2π) • q) - charFun Q ((-2π) • q)‖² ∂Λ`, characterizes MMD metricity on `ProbabilityMeasure V` via `Measure.support Λ = Set.univ`, and deduces both `IsCharacteristicKernel` and `Matrix.IsStrictlyPosDef` whenever `Λ` is open-positive.
4. **Concrete shift-invariant kernel families and sharpness**: proves explicit Lebesgue spectral density, open-positivity, strict positive definiteness, and characteristicness of `ProbabilityTheory.rbfKernel c` (`c > 0`), bridges Pólya's convexity criterion, triangular tent kernels (`TauCeti.tentKernel`), and symmetric `α`-stable / Laplace kernels (`e^{-c |x - y|^α}`) into `IsCovarianceKernel` and `Matrix.IsStrictlyPosDef`, and exhibits the shift-invariant cosine kernel `cos(2π(x - y))` on `ℝ` where `δ_0 ≠ δ_1` has zero MMD.

**Main declarations**

- `MeasureTheory.PosDefInterop.shiftInvariantKernel_iff_posDefSub`, `MeasureTheory.PosDefInterop.isCovarianceKernel_shiftInvariant_iff_posDefSub`, `MeasureTheory.PosDefInterop.isStrictlyPosDef_shiftInvariant_ofReal_iff`, `MeasureTheory.PosDefInterop.uniformContinuous_and_bdd_of_continuousAt_zero`.
- `MeasureTheory.PosDefInterop.bochnerFeatureLp`, `MeasureTheory.PosDefInterop.bochnerRKHSIsometry`, `MeasureTheory.PosDefInterop.bochnerTrigFeatureLp`, `MeasureTheory.PosDefInterop.bochnerRealRKHSIsometry`.
- `MeasureTheory.PosDefInterop.mmdSq_bochner_spectral_integral_eq`, `MeasureTheory.PosDefInterop.mmdSq_bochner_charFun_integral_eq`, `MeasureTheory.PosDefInterop.mmd_metric_shiftInvariant_iff_bochnerSupport_eq_univ`, `MeasureTheory.PosDefInterop.isCharacteristic_and_strictlyPosDef_of_openPos_bochnerMeasure`.
- `MeasureTheory.PosDefInterop.isOpenPosMeasure_bochnerMeasure_rbfKernel`, `MeasureTheory.PosDefInterop.isStrictlyPosDef_and_characteristic_rbfKernel`, `MeasureTheory.PosDefInterop.isCovarianceKernel_shiftInvariant_of_polya`, `MeasureTheory.PosDefInterop.isCovarianceKernel_and_strictlyPosDef_tentKernel`, `MeasureTheory.PosDefInterop.isCovarianceKernel_exp_neg_mul_abs_rpow`, `MeasureTheory.PosDefInterop.isStrictlyPosDef_laplaceKernel`, `MeasureTheory.PosDefInterop.cosShiftInvariantKernel_not_characteristic`.

**Sources**: [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Wendland 2004](https://doi.org/10.1017/cbo9780511617539), *Scattered Data Approximation*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Bochner Temporal Poincaré and $L^2$-from-$L^\infty$ Inequalities on $[0, T]$

`PaperLib.Analysis.Bochner.TemporalPoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/TemporalPoincare.lean) · 8 public theorems · 0 definitions · 182 lines

This module establishes $L^2$-from-$L^\infty$ bounds on $[0, T]$ and Bochner temporal Poincaré inequalities (pointwise, $L^\infty$-from-$L^2$, and $L^2$-from-$L^2$) in both integral and derivative form, unconditionally under standard Lean axioms:

1. **Sharp $L^2$-from-$L^\infty$ bounds on $[0, T]$**: for $v : \mathbb{R} \to E$ into a normed abelian group with $\|v(t)\| \le M$ on $[0, T]$, $\int_0^T \|v(t)\|^2\,\mathrm{d}t \le T M^2$ and its square-root form.
2. **Bochner temporal Poincaré inequalities (integral form)**: for $v : \mathbb{R} \to E$ into a real normed vector space, $\left\|\int_0^t v(s)\,\mathrm{d}s\right\|^2 \le t \int_0^t \|v(s)\|^2\,\mathrm{d}s$, its $L^\infty$-from-$L^2$ consequence on $[0, T]$, and the integrated $L^2$-from-$L^2$ bound $\int_0^T \left\|\int_0^t v(s)\,\mathrm{d}s\right\|^2\, \mathrm{d}t \le \frac{T^2}{2}\int_0^T \|v(s)\|^2\,\mathrm{d}s$.
3. **Bochner temporal Poincaré inequalities (derivative form)**: when $E$ is complete and $u(0) = 0$ with $u'(s) = v(s)$ continuously on $[0, T]$, the fundamental theorem of calculus transfers all three estimates directly to $u$.

**Main results**

- `PaperLib.Analysis.Bochner.integral_norm_sq_le_mul_sq`, `PaperLib.Analysis.Bochner.sqrt_integral_norm_sq_le_sqrt_mul`: sharp $L^2$-from-$L^\infty$ bounds on $[0, T]$.
- `PaperLib.Analysis.Bochner.norm_integral_sq_le_mul_integral_sq`, `PaperLib.Analysis.Bochner.norm_integral_le_sqrt_mul_sqrt_integral_sq`, `PaperLib.Analysis.Bochner.integral_norm_primitive_sq_le_half_sq_mul`: Bochner temporal Poincaré inequalities in integral form.
- `PaperLib.Analysis.Bochner.norm_sq_le_mul_integral_deriv_sq`, `PaperLib.Analysis.Bochner.norm_le_sqrt_mul_sqrt_integral_deriv_sq`, `PaperLib.Analysis.Bochner.integral_norm_sq_le_half_sq_mul_integral_deriv_sq`: Bochner temporal Poincaré inequalities in derivative form (`HasDerivAt`).

**Literature-linked results**

- *theorem, close match* — L2-from-Linfty bounds and pointwise, Linfty-from-L2, and L2-from-L2 Bochner temporal Poincare inequalities on [0, T] in integral and HasDerivAt forms. (8 declarations; Lions & Magenes 1973; Brezis 2010; Evans 2010)

**Sources**: [Lions & Magenes 1973](https://doi.org/10.1007/978-3-642-65393-3), *Non-Homogeneous Boundary Value Problems and Applications*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Modulated Cesàro Frequency Averages and Wiener's Atomic Mass Theorem

`PaperLib.Analysis.Bochner.WienerAtom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Bochner/WienerAtom.lean) · 50 public theorems · 2 definitions · 950 lines

Averaging a modulated characteristic function over expanding symmetric frequency windows `[-T, T]` converts oscillating complex exponentials into dilations of `Real.sinc`, isolating individual point masses and, after measure symmetrization, the sum of squared atomic masses:

1. **Modulated Cesàro averages and symmetrization**: `MeasureTheory.charFunCesaroAvg` on `ℝ` and additive convolution with reflection `MeasureTheory.Measure.symmetrize` (`μ ∗ μ.map Neg.neg`).
2. **Translation reduction and sinc representation**: reduction to `x₀ = 0`, uniform bound `‖charFunCesaroAvg μ x₀ T‖ ≤ μ.real Set.univ`, and exact spatial sinc integral for `0 < T`.
3. **Paul Lévy's point-mass recovery formula**: recovery of singleton masses `μ.real {x₀}` on `ℝ` and affine hyperplane masses `μ.real {x : E | inner ℝ x v = c}` on real inner-product spaces.
4. **Symmetrized measure characteristic function and origin atom**: `charFun μ.symmetrize t = ‖charFun μ t‖ ^ 2`, summability of `(μ.real {x}) ^ 2`, and `μ.symmetrize.real {0} = ∑' x, (μ.real {x}) ^ 2`.
5. **Wiener's atomic mass theorem and atomlessness criteria**: quadratic Cesàro limit `∑' x, (μ.real {x}) ^ 2`, equivalence with `NullSingletonClass μ`, Riemann–Lebesgue atomlessness corollary, and `TauCeti.bochnerMeasure` counterparts.
6. **Separation witnesses**: pure point masses `Measure.dirac x₀` versus the standard Gaussian `ProbabilityTheory.gaussianReal 0 1` and uniform `volume.restrict (Set.Icc 0 1)` laws.

**Main declarations**

- `MeasureTheory.charFunCesaroAvg`, `MeasureTheory.charFunCesaroAvg_def`, `MeasureTheory.charFunCesaroAvg_zero_left`, `MeasureTheory.charFunCesaroAvg_zero_right`, `MeasureTheory.charFunCesaroAvg_zero_measure`, `MeasureTheory.charFunCesaroAvg_neg_right`.
- `MeasureTheory.Measure.symmetrize`, `MeasureTheory.Measure.symmetrize_def`, `MeasureTheory.Measure.isFiniteMeasure_symmetrize`, `MeasureTheory.Measure.isProbabilityMeasure_symmetrize`, `MeasureTheory.Measure.symmetrize_zero`, `MeasureTheory.Measure.symmetrize_dirac`.
- `MeasureTheory.charFun_map_sub_const`, `MeasureTheory.charFunCesaroAvg_eq_map_sub`, `MeasureTheory.norm_charFunCesaroAvg_le`, `MeasureTheory.charFunCesaroAvg_eq_integral_sinc`, `MeasureTheory.charFunCesaroAvg_re`, `MeasureTheory.charFunCesaroAvg_im`, `MeasureTheory.charFunCesaroAvg_dirac`.
- `MeasureTheory.tendsto_integral_sinc_mul_sub_atTop`, `MeasureTheory.tendsto_charFunCesaroAvg_atTop`, `MeasureTheory.tendsto_charFunCesaroAvg_re_atTop`, `MeasureTheory.tendsto_cesaro_charFun_smul_atTop`, `MeasureTheory.tendsto_cesaro_charFun_smul_re_atTop`.
- `MeasureTheory.charFun_map_neg`, `MeasureTheory.charFun_symmetrize_eq_mul_conj`, `MeasureTheory.charFun_symmetrize`, `MeasureTheory.summable_measureReal_singleton_sq`, `MeasureTheory.tsum_measureReal_singleton_sq_le`, `MeasureTheory.symmetrize_apply_zero_eq_tsum_sq`, `MeasureTheory.symmetrize_measureReal_singleton_zero`.
- `MeasureTheory.tendsto_cesaro_norm_charFun_sq`, `MeasureTheory.nullSingletonClass_iff_tendsto_cesaro_norm_charFun_sq`, `MeasureTheory.forall_measure_singleton_eq_zero_iff_tendsto_cesaro_norm_charFun_sq`, `MeasureTheory.tendsto_cesaro_norm_charFun_sq_zero_of_tendsto_cocompact`, `MeasureTheory.nullSingletonClass_of_tendsto_charFun_cocompact`, `MeasureTheory.nullSingletonClass_of_tendsto_charFun_atBot_atTop`.
- `TauCeti.tendsto_cesaro_norm_sq_bochnerMeasure`, `TauCeti.nullSingletonClass_bochnerMeasure_iff_tendsto_cesaro_norm_sq`, `TauCeti.nullSingletonClass_bochnerMeasure_of_tendsto_cocompact`.
- `MeasureTheory.not_nullSingletonClass_dirac_wiener_atom`, `MeasureTheory.cesaro_norm_charFun_sq_dirac`, `MeasureTheory.tendsto_cesaro_norm_charFun_sq_dirac`, `MeasureTheory.exists_probabilityMeasure_not_nullSingletonClass_cesaro_eq_one`, `MeasureTheory.tendsto_charFun_gaussianReal_zero_one_cocompact`, `MeasureTheory.nullSingletonClass_gaussianReal_zero_one`, `MeasureTheory.tendsto_cesaro_norm_charFun_sq_gaussianReal_zero_one`, `MeasureTheory.isProbabilityMeasure_volume_restrict_Icc_zero_one`, `MeasureTheory.charFun_volume_restrict_Icc_zero_one`, `MeasureTheory.norm_charFun_volume_restrict_Icc_zero_one`, `MeasureTheory.tendsto_charFun_volume_restrict_Icc_zero_one_cocompact`, `MeasureTheory.nullSingletonClass_volume_restrict_Icc_zero_one`, `MeasureTheory.tendsto_cesaro_norm_charFun_sq_volume_restrict_Icc_zero_one`, `MeasureTheory.exists_probabilityMeasure_nullSingletonClass_cesaro_eq_zero`.

**Sources**: [Wiener 1932](https://doi.org/10.2307/1968102), *Tauberian Theorems*; [Bochner 1933](https://doi.org/10.1007/bf01452844), *Monotone Funktionen, Stieltjessche Integrale und harmonische Analyse*; [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


