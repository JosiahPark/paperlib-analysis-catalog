# Besov Harmonic

Area `PaperLib.Analysis.BesovHarmonic` of DeepMind's PaperLib: 16 modules, 453 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicHardyBMO` | 49 | Atomic Hardy Banach Space and $\mathrm{BMO}$ Quotient Normed Space |
| `AubinLionsSimon` | 7 | Endpoint Aubin--Lions--Simon Compactness and Strauss Weak Continuity |
| `BesovRetractCouples` | 30 | Compatible Couples and Littlewood–Paley Analysis–Synthesis Retracts for Besov Scales |
| `BochnerEvolution` | 43 | Conjugate-Exponent Bochner--Gelfand Evolution Spaces |
| `ComplexBesselMultipliers` | 42 | Besov Mikhlin Multipliers, Imaginary Bessel Potentials, and Fractional Operators |
| `ComplexInterpolationScales` | 7 | Complex Interpolation Scales for Bessel-Potential Sobolev and Besov Spaces |
| `DistributionsFourierMult` | 44 | Open-Domain Restriction and Hörmander–Mikhlin Symbol Classes and Multipliers |
| `DomainBesov` | 26 | Open-Domain Besov Spaces by Restriction, Distributional Injection, and Extension Retracts |
| `FeffermanSteinDuality` | 23 | Fefferman–Stein $H^1$–$\mathrm{BMO}$ Banach-Space Duality |
| `HardyCalderonMaximal` | 24 | Calderón–Zygmund $H^1$ Boundedness and Nontangential Mollifier Maximal Bounds |
| `HardyMolecules` | 26 | Real-Variable Hardy Molecules and Molecular-to-Atomic Decomposition |
| `HomSobolevLp` | 45 | Homogeneous Riesz-Potential Sobolev Spaces `\dot{H}^{s, p}` and Square-Function Equivalence |
| `ParaproductComposition` | 12 | Hölder–Bony Paraproduct, Kato–Ponce Fractional Leibniz Rule, and Meyer Smooth Composition |
| `RealInterpolationScales` | 11 | Real Interpolation Scales for Besov, Bessel-Potential, and Open-Domain Besov Spaces |
| `TriebelLizorkin` | 52 | Inhomogeneous Triebel–Lizorkin Spaces, Completeness, Diagonal Isometry, and Jaw Embeddings |
| `TriebelSobolev` | 12 | Littlewood–Paley–Lizorkin Theorem, Dyadic Mihlin Multipliers, and Bessel Lifting |

### Atomic Hardy Banach Space and $\mathrm{BMO}$ Quotient Normed Space

`PaperLib.Analysis.BesovHarmonic.AtomicHardyBMO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/AtomicHardyBMO.lean) · 49 public theorems · 9 definitions · 943 lines

This module constructs the Banach-space realization of the real-variable `(1, q)` atomic Hardy space and the quotient normed space `BMO(E) / ℝ`, together with the clamping bound for `BMO` and concrete non-degenerate witnesses on `(ℝ, volume)`:

1. **Banach real atomic Hardy space (`MeasureTheory.AtomicHardySpace`)**: establishes countable `ℓ¹`-series completeness (`MeasureTheory.memAtomicHardy_tsum_of_summable`) via Cantor pairing, realizes the `(1, q)` atomic Hardy space `H^{1, q}_at(E; F)` (`1 ≤ q ≤ ∞`, `F` a real Banach space) as a complete normed subspace of `Lp F 1 volume`, equips it with the contractive embedding `toLpCLM : AtomicHardySpace E F q →L[ℝ] Lp F 1 volume` and the atomic embedding `ofAtom`, and proves density of the finite `ℝ`-linear span of `(1, q)`-atoms (`dense_span_atoms`).
2. **Quotient normed space `BMO(E) / ℝ` (`MeasureTheory.BMOQuotient`)**: builds the real normed quotient `bmoSubmodule E ⧸ bmoConstSubmodule E` of `TauCeti.MemBMO` functions modulo vanishing `BMO` seminorm (almost-everywhere constants on proper spaces), with exact norm `‖BMOQuotient.mk hb‖ = (TauCeti.bmoSeminorm b volume).toReal`, equivalence characterization `BMOQuotient.mk_eq_mk_iff`, and the clamping inequality `bmoSeminorm_clamp_le`.
3. **Concrete witnesses on `(ℝ, volume)`**: exact unit norm and non-vanishing of the Haar atom in `AtomicHardySpace ℝ ℝ q`, strict inclusion `H^{1, 2}_at(ℝ) ⊊ L¹(ℝ)`, and the unbounded `BMO` witness `x ↦ Real.log |x|`.

**Main declarations**

- `MeasureTheory.memAtomicHardy_tsum_of_summable`, `MeasureTheory.AtomicHardySpace`, `MeasureTheory.AtomicHardySpace.ext`, `MeasureTheory.AtomicHardySpace.toLp_injective`, `MeasureTheory.AtomicHardySpace.ofMem`, `MeasureTheory.AtomicHardySpace.coeFn_ofMem`, `MeasureTheory.AtomicHardySpace.ofAtom`, `MeasureTheory.AtomicHardySpace.coeFn_ofAtom`, `MeasureTheory.AtomicHardySpace.ofAtom_eq_ofMem`, `MeasureTheory.AtomicHardySpace.norm_def`, `MeasureTheory.AtomicHardySpace.ofReal_norm_eq`, `MeasureTheory.AtomicHardySpace.norm_ofMem`, `MeasureTheory.AtomicHardySpace.norm_ofAtom_le_one`, `MeasureTheory.AtomicHardySpace.norm_toLp_le`, `MeasureTheory.AtomicHardySpace.toLpCLM`, `MeasureTheory.AtomicHardySpace.toLpCLM_apply`, `MeasureTheory.AtomicHardySpace.norm_toLpCLM_le_one`, `MeasureTheory.AtomicHardySpace.completeSpace_atomicHardySpace`, `MeasureTheory.AtomicHardySpace.atomSpan`, `MeasureTheory.AtomicHardySpace.atomSpan_def`, `MeasureTheory.AtomicHardySpace.ofAtom_mem_atomSpan`, `MeasureTheory.AtomicHardySpace.dense_span_atoms`, `MeasureTheory.AtomicHardySpace.ext_of_ofAtom`.
- `MeasureTheory.bmoSubmodule`, `MeasureTheory.mem_bmoSubmodule_iff`, `MeasureTheory.bmoConstSubmodule`, `MeasureTheory.mem_bmoConstSubmodule_iff`, `MeasureTheory.mem_bmoConstSubmodule_iff_ae_const`, `MeasureTheory.BMOQuotient`, `MeasureTheory.BMOQuotient.mk`, `MeasureTheory.BMOQuotient.toQuot_mk`, `MeasureTheory.BMOQuotient.induction_on`, `MeasureTheory.BMOQuotient.norm_mk`, `MeasureTheory.BMOQuotient.mk_const`, `MeasureTheory.BMOQuotient.mk_congr_ae`, `MeasureTheory.BMOQuotient.mk_eq_zero_iff`, `MeasureTheory.BMOQuotient.mk_eq_mk_iff`, `MeasureTheory.bmoSeminorm_clamp_le`.
- `MeasureTheory.norm_ofAtom_realHaarAtom`, `MeasureTheory.ofAtom_realHaarAtom_ne_zero`, `MeasureTheory.indicator_Ioo_neg_one_one_toLp_not_mem_range_toLpCLM_real`, `MeasureTheory.memBMO_log_abs_real`, `MeasureTheory.not_memLp_top_log_abs_real`.

**Literature-linked results**

- *theorem, close match* — Proves completeness of the atomic Hardy space and quotient norm bounds for BMO. (49 declarations; Coifman 1974; Latter 1978; John & Nirenberg 1961; Fefferman & Stein 1972)

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman 1974](https://doi.org/10.4064/sm-51-3-269-274), *A real variable characterization of H^p*; [Latter 1978](https://doi.org/10.4064/sm-62-1-93-101), *A characterization of H^p(R^n) in terms of atoms*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*


### Endpoint Aubin--Lions--Simon Compactness and Strauss Weak Continuity

`PaperLib.Analysis.BesovHarmonic.AubinLionsSimon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/AubinLionsSimon.lean) · 7 public theorems · 0 definitions · 1,400 lines

Establishes Simon's `L^p` translation-equicontinuity compactness criterion on Banach triples, the critical `q = 1` endpoint compactness theorems (single `r < p` and simultaneous diagonal subsequence across all `1 ≤ r < p`) and uniform `C([a, b]; X₁)` Aubin--Lions--Simon compactness (`p = ∞`, `q > 1`), the Strauss--Lions--Magenes weak-in-time continuity lemma on reflexive Banach spaces, and the smooth sharpness witness at `q = 1, p = ∞` under standard Lean axioms.

**Main declarations**

- `MeasureTheory.exists_subseq_tendsto_compLp_of_translation_equicontinuous`, `MeasureTheory.exists_subseq_tendsto_compLp_of_tendsto_translation`: Simon's translation-equicontinuity compactness criterion in `L^p(a, b; X₁)`.
- `MeasureTheory.exists_subseq_tendsto_Lp_of_hasWeakLineDerivOn_L1`, `MeasureTheory.exists_subseq_forall_tendsto_Lp_of_hasWeakLineDerivOn_L1`, `MeasureTheory.exists_unique_continuousMap_and_subseq_tendsto_of_hasWeakLineDerivOn_Linfty`: critical `q = 1` endpoint compactness (single `r < p` and simultaneous diagonal subsequence) and uniform `C([a, b]; X₁)` Aubin--Lions--Simon compactness.
- `MeasureTheory.existsUnique_weakly_continuous_ae_eq_of_surjective_inclusionInDoubleDual`: Strauss--Lions--Magenes weak-in-time continuity lemma on reflexive Banach spaces.
- `MeasureTheory.exists_smooth_Linfty_L1_deriv_no_convergent_subseq_Linfty`: smooth sharpness counterexample showing `r < ∞` cannot be relaxed to `r = ∞` at `q = 1, p = ∞`.

**Literature-linked results**

- *theorem, exact match* — Proves endpoint Aubin-Lions-Simon compactness in Bochner L^p(0, T; B) spaces and Strauss weak continuity. (7 declarations; Simon 1986)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*


### Compatible Couples and Littlewood–Paley Analysis–Synthesis Retracts for Besov Scales

`PaperLib.Analysis.BesovHarmonic.BesovRetractCouples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/BesovRetractCouples.lean) · 30 public theorems · 12 definitions · 916 lines

Let `E` be a finite-dimensional real inner product space with Lebesgue measure, `F` be a complex Banach space, and `φ : ContDiffBump (0 : E)` be a radial bump generating the inhomogeneous Littlewood–Paley partition `(Δ_j)_{j ≥ 0}` and inhomogeneous Besov spaces `B^s_{p, q}(E; F)`. This module constructs the compatible Banach couples and Littlewood–Paley sequence retracts underlying both real and complex interpolation of Besov, Bessel-potential, and open-domain Besov scales under standard Lean axioms:

1. **Compatible Banach couples (`besovCouple`, `besselPotentialCouple`, `domainBesovCouple`)**: continuous injective distributional realizations assemble `(B^{s₀}_{p₀, q₀}, B^{s₁}_{p₁, q₁})` and `(H^{s₀, p₀}, H^{s₁, p₁})` as compatible couples in `𝓢'(E, F)`, and `(B^{s₀}_{p₀, q₀}(Ω), B^{s₁}_{p₁, q₁}(Ω))` as a compatible couple in the pointwise-convergence distribution space `𝓓(Ω, ℝ) →Lₚₜ[ℝ] F` via `BesovSpaceOn.toDistrOnPointwiseCLM`.
2. **Littlewood–Paley analysis–synthesis retract (`besovEnlargedBlock`, `besovAnalysisCLM`, `besovSynthesisCLM`)**: isometric analysis `u ↦ (2^{sj} Δ_j u)_j` and enlarged-cutoff dyadic synthesis `b ↦ ∑_k Δ̃_k (2^{-sk} b_k)` with operator norm bounded uniformly in `(p, q)`, satisfying `besovSynthesisCLM ∘L besovAnalysisCLM = id`, cross-parameter compatibility on tempered distributions, and compatible couple sum-space retracts `besovSumToWeightedLp` / `weightedLpToBesovSum`.
3. **Non-degenerate couple and retract witness (`exists_ne_zero_besovCouple_inter_and_retract`)**: nonzero Schwartz functions inhabit the intersection `(B^{s₀}_{p, q₀} ∩ B^{s₁}_{p, q₁})` with strictly positive analysis norm and exact synthesis reconstruction.

**Main declarations**

- `HarmonicAnalysis.BesovSpaceOn.toDistrOnPointwiseCLM`, `HarmonicAnalysis.besovCouple`, `HarmonicAnalysis.besselPotentialCouple`, `HarmonicAnalysis.domainBesovCouple`.
- `HarmonicAnalysis.besovEnlargedBlock`, `HarmonicAnalysis.besovEnlargedBlock_littlewoodPaleyBlock`, `HarmonicAnalysis.besovAnalysisCLM`, `HarmonicAnalysis.besovSynthesisCLM`, `HarmonicAnalysis.tendsto_sum_besovEnlargedBlock_besovSynthesisCLM`, `HarmonicAnalysis.exists_norm_besovSynthesisCLM_le`, `HarmonicAnalysis.toDistr_besovSynthesisCLM_eq_of_eq`, `HarmonicAnalysis.besovSynthesisCLM_besovAnalysisCLM`, `HarmonicAnalysis.besovSynthesisCLM_comp_besovAnalysisCLM`.
- `HarmonicAnalysis.besovSumToWeightedLp`, `HarmonicAnalysis.coe_sumSpaceEmbed_besovSumToWeightedLp`, `HarmonicAnalysis.weightedLpToBesovSum`, `HarmonicAnalysis.leftInverse_weightedLpToBesovSum`.
- `HarmonicAnalysis.exists_ne_zero_besovCouple_inter_and_retract`.

**Literature-linked results**

- *theorem, close match* — Proves the Littlewood-Paley retract property identifying Besov spaces as complemented retracts of sequence spaces. (30 declarations; Triebel 1992; Calderón 1964)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Triebel 1992](https://doi.org/10.1007/978-3-0346-0419-2), *Theory of Function Spaces II*; [Calderón 1964](https://doi.org/10.4064/sm-24-2-113-190), *Intermediate spaces and interpolation, the complex method*


### Conjugate-Exponent Bochner--Gelfand Evolution Spaces

`PaperLib.Analysis.BesovHarmonic.BochnerEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/BochnerEvolution.lean) · 43 public theorems · 13 definitions · 964 lines

Develops the conjugate-exponent Banach--Gelfand evolution space `MeasureTheory.BochnerEvolutionSpace` (`W^{1, p, q}_ι(a, b)`) with Euclidean graph norm, Banach completeness, isometric compatibility with `TauCeti.EvolutionSpace` at `p = q = 2`, and general-`(p, q)` Lions--Magenes pivot trace and quadratic/polarized energy identities under standard Lean axioms.

**Main declarations**

- `MeasureTheory.BochnerEvolutionJet`, `MeasureTheory.bochnerEvolutionSubmodule`, `MeasureTheory.mem_bochnerEvolutionSubmodule_iff`, `MeasureTheory.BochnerEvolutionSpace`: conjugate-exponent Banach--Gelfand evolution space `W^{1, p, q}_ι(a, b)` with Euclidean graph norm, projections `valueL` and `timeDerivL`, completeness `MeasureTheory.BochnerEvolutionSpace.instCompleteSpace`, and isometric compatibility `MeasureTheory.BochnerEvolutionSpace.equivEvolutionSpace` at `p = q = 2`.
- `HasWeakLineDerivOn.norm_sq_of_gelfandDual_holder`, `HasWeakLineDerivOn.inner_of_gelfandDual_holder`, `HasWeakLineDerivOn.exists_continuousOn_ae_eq_of_gelfandDual_holder`, `HasWeakLineDerivOn.norm_sq_sub_norm_sq_eq_of_gelfandDual_holder`, `HasWeakLineDerivOn.inner_sub_inner_eq_integral_of_gelfandDual_holder`: weak product rules, continuous pivot trace existence, and energy identities on `(a, b)` for Hölder conjugate `1 < p, q < ∞`.
- `MeasureTheory.BochnerEvolutionSpace.toContinuousMap`, `MeasureTheory.BochnerEvolutionSpace.value_ae_eq_toContinuousMap`, `MeasureTheory.BochnerEvolutionSpace.toContinuousMap_eq_iff`, `MeasureTheory.BochnerEvolutionSpace.toContinuousMap_injective`, `MeasureTheory.BochnerEvolutionSpace.integrableOn_timeDeriv_apply_value`, `MeasureTheory.BochnerEvolutionSpace.norm_sq_sub_norm_sq_eq_integral`, `MeasureTheory.BochnerEvolutionSpace.norm_sq_sub_norm_sq_eq_setIntegral_Ioo`, `MeasureTheory.BochnerEvolutionSpace.inner_sub_inner_eq_integral`: general-`(p, q)` Lions--Magenes `C([a, b]; H)` trace operator and quadratic/polarized energy identities.

**Literature-linked results**

- *theorem, close match* — Proves integration-by-parts identities, continuous embedding into C([0, T]; H), and isometric completeness of evolution spaces. (43 declarations; Simon 1986; Pazy 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Simon 1986](https://doi.org/10.1007/bf01762360), *Compact sets in the space Lp(0, T; B)*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Besov Mikhlin Multipliers, Imaginary Bessel Potentials, and Fractional Operators

`PaperLib.Analysis.BesovHarmonic.ComplexBesselMultipliers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/ComplexBesselMultipliers.lean) · 42 public theorems · 8 definitions · 1,301 lines

This module builds on `PaperLib.Analysis.BesovHarmonic.DistributionsFourierMult` to develop endpoint Besov Mikhlin multipliers, the complex/imaginary Bessel potential group, and fractional potential operators and sharpness witnesses under standard Lean axioms:

1. **Endpoint inhomogeneous Mikhlin multipliers on Besov spaces**: uniform boundedness of `TauCeti.BesovSpace.inhomMihlinMultiplierCLM` on `B^s_{p, q}(E; F)` across `1 ≤ p, q ≤ ∞`, `s : ℝ`, and arbitrary complex Banach codomains `F`.
2. **Complex and imaginary Bessel potential group**: symbol `complexBesselSymbol`, continuous group `complexBesselPotential` on `𝓢'(E, F)`, polynomial-in-`|σ|` inhomogeneous Mikhlin bounds for `J^{iσ}`, and `L^p` automorphisms `HarmonicAnalysis.imaginaryBesselLpEquiv` with polynomial norm growth `C * (1 + |σ|) ^ N`.
3. **Fractional Laplacian, bundled Riesz potential, and sharpness witnesses**: high-frequency fractional Laplacian `H^{s, p}(E, F) →L[ℂ] L^p(E; F)`, whole-space Schwartz fractional Laplacian bound, bundled Hardy–Littlewood–Sobolev operator `HarmonicAnalysis.rieszPotentialLpCLM`, directional Riesz witnesses, and failure of `L¹(ℝ; ℂ)` boundedness of the Hilbert multiplier.

**Main declarations**

- `TemperedDistribution.MemBesov.inhomMihlinMultiplier`, `TauCeti.BesovSpace.inhomMihlinMultiplierCLM`, `TauCeti.BesovSpace.exists_norm_inhomMihlinMultiplierCLM_le`.
- `TemperedDistribution.complexBesselSymbol`, `TemperedDistribution.complexBesselPotential`, `HarmonicAnalysis.exists_isInhomMihlinSymbol_complexBesselSymbol_mul_I`, `HarmonicAnalysis.imaginaryBesselLpCLM`, `HarmonicAnalysis.imaginaryBesselLpEquiv`, `HarmonicAnalysis.exists_norm_imaginaryBesselLpCLM_le`.
- `HarmonicAnalysis.highFreqFracLapSymbol`, `HarmonicAnalysis.highFreqFracLapCLM`, `HarmonicAnalysis.exists_norm_fourierInv_fracLap_le`, `HarmonicAnalysis.rieszPotentialLpCLM`, `HarmonicAnalysis.coeFn_rieszPotentialLpCLM`, `HarmonicAnalysis.exists_isMihlinSymbol_rieszSymbol`, `HarmonicAnalysis.not_continuousAt_rieszSymbol_zero`, `HarmonicAnalysis.mihlinMultiplierLpCLM_rieszSymbol_ne_zero`, `HarmonicAnalysis.rieszSymbol_one_real`, `HarmonicAnalysis.exists_schwartz_not_integrable_rieszTransform_real`, `HarmonicAnalysis.not_exists_hilbertMultiplierL1CLM`.

**Literature-linked results**

- *theorem, close match* — Proves L^p and Besov boundedness of inhomogeneous Mihlin multipliers, purely imaginary Bessel potentials, and Hardy-Littlewood-Sobolev Riesz potentials. (42 declarations; Hörmander 1960; Stein 1971; Aronszajn & Smith 1961)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Aronszajn & Smith 1961](https://doi.org/10.5802/aif.116), *Theory of Bessel potentials. I*


### Complex Interpolation Scales for Bessel-Potential Sobolev and Besov Spaces

`PaperLib.Analysis.BesovHarmonic.ComplexInterpolationScales` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/ComplexInterpolationScales.lean) · 7 public theorems · 13 definitions · 1,468 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure, let `F` be a complex Banach or Hilbert space, and let `φ : ContDiffBump (0 : E)` be a smooth radial bump generating the inhomogeneous Littlewood–Paley partition `(Δ_j)_{j ≥ 0}` and inhomogeneous Besov spaces `B^s_{p, q}(E; F)`. This module establishes Calderón's complex interpolation isometry for Hilbert Sobolev spaces `[H^{s₀}(E, F), H^{s₁}(E, F)]_θ ≃L[ℂ] H^{(1 - θ) s₀ + θ s₁}(E, F)` and complex-by-real reiteration for global Besov and Bessel-potential scales, unconditionally under standard Lean axioms.

**Main declarations**

- `HarmonicAnalysis.hilbertSobolevComplexMethodEquiv`, `HarmonicAnalysis.toDistr_hilbertSobolevComplexMethodEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSum_hilbertSobolevComplexMethodEquiv_symm`, `HarmonicAnalysis.norm_hilbertSobolevComplexMethodEquiv`.
- `HarmonicAnalysis.besovComplexByRealReiterateEquiv`, `HarmonicAnalysis.toDistr_besovComplexByRealReiterateEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_besovComplexByRealReiterateEquiv_symm`, `HarmonicAnalysis.besselPotentialComplexByRealReiterateEquiv`, `HarmonicAnalysis.toDistr_besselPotentialComplexByRealReiterateEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_besselPotentialComplexByRealReiterateEquiv_symm`.

**Literature-linked results**

- *theorem, close match* — Proves the Calderon complex interpolation formulas for Bessel-potential Sobolev and Besov function spaces. (7 declarations; Calderón 1964; Triebel 1992)

**Sources**: [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Calderón 1964](https://doi.org/10.4064/sm-24-2-113-190), *Intermediate spaces and interpolation, the complex method*; [Triebel 1992](https://doi.org/10.1007/978-3-0346-0419-2), *Theory of Function Spaces II*


### Open-Domain Restriction and Hörmander–Mikhlin Symbol Classes and Multipliers

`PaperLib.Analysis.BesovHarmonic.DistributionsFourierMult` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/DistributionsFourierMult.lean) · 44 public theorems · 8 definitions · 835 lines

This module develops distributional open-domain restriction, Hörmander–Mikhlin symbol algebras, and `L^p` / Bessel-potential Hörmander–Mikhlin multiplier operators on a finite-dimensional real inner product space `E` under standard Lean axioms:

1. **Open-domain restriction continuity and vanishing kernel**: pointwise, weak-star/pointwise convergence, and strong-dual continuity of `TemperedDistribution.toDistributionOnLM`, together with the characterization of `ker (toDistributionOnLM Ω)` by distributional vanishing on `Ω` and support containment in `Ωᶜ`, and closedness in `𝓢'(E, F)`.
2. **Homogeneous and inhomogeneous Hörmander–Mikhlin symbol classes**: predicates `HarmonicAnalysis.IsMihlinSymbol` and `HarmonicAnalysis.IsInhomMihlinSymbol`, inclusion, temperate growth of smooth inhomogeneous symbols of all orders, full algebraic permanence (`+`, `-`, `•`, `star`, `*` with constant `2 ^ N * A₁ * A₂`), and degree-`0` positively homogeneous symbols.
3. **Hörmander–Mikhlin boundedness on `L^p` and Bessel-potential spaces**: unique extension `HarmonicAnalysis.mihlinMultiplierLpCLM` on `L^p(E; F)` (`1 < p < ∞`, Hilbert `F`) agreeing almost everywhere with `MeasureTheory.Lp.fourierMultiplierCLM` on `L² ∩ L^p` with norm bound `C * A`, commutation with `TemperedDistribution.besselPotential`, and lifted operators `HarmonicAnalysis.mihlinMultiplierBesselCLM` on `H^{s, p}(E, F)`.

**Main declarations**

- `TemperedDistribution.toDistributionOnEvalCLM`, `TemperedDistribution.toDistributionOnPointwiseCLM`, `TemperedDistribution.strongToDistributionOnCLM`, `TemperedDistribution.toDistributionOnLM_eq_zero_iff_isVanishingOn`, `TemperedDistribution.toDistributionOnLM_eq_zero_iff_dsupport_subset`, `TemperedDistribution.isClosed_ker_toDistributionOnLM`.
- `HarmonicAnalysis.IsMihlinSymbol`, `HarmonicAnalysis.IsInhomMihlinSymbol`, `HarmonicAnalysis.IsInhomMihlinSymbol.isMihlinSymbol`, `HarmonicAnalysis.hasTemperateGrowth_of_forall_isInhomMihlinSymbol`, `HarmonicAnalysis.exists_isMihlinSymbol_of_smul_eq`.
- `HarmonicAnalysis.mihlinMultiplierLpCLM`, `HarmonicAnalysis.exists_norm_mihlinMultiplierLpCLM_le`, `HarmonicAnalysis.mihlinMultiplierBesselCLM`, `HarmonicAnalysis.exists_norm_mihlinMultiplierBesselCLM_le`.

**Literature-linked results**

- *theorem, close match* — Proves L^p boundedness of Hormander-Mihlin Fourier multipliers and symbolic calculus estimates. (44 declarations; Hörmander 1960; Stein 1971)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Open-Domain Besov Spaces by Restriction, Distributional Injection, and Extension Retracts

`PaperLib.Analysis.BesovHarmonic.DomainBesov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/DomainBesov.lean) · 26 public theorems · 10 definitions · 535 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure, `F` be a complex Banach space, and `Ω : Opens E` be an open subset of `E`. Relative to a smooth radial bump `φ : ContDiffBump (0 : E)` generating the inhomogeneous Besov space `TauCeti.BesovSpace F φ s p q`, this module constructs open-domain Besov spaces `HarmonicAnalysis.BesovSpaceOn F φ Ω s p q` (`B^s_{p, q}(Ω; F)`) by distributional restriction and establishes their Banach, functorial, and retraction properties under standard Lean axioms:

1. **Closed global vanishing subspace (`HarmonicAnalysis.vanishingSubmodule`)**: the `ℂ`-linear subspace `𝒩^s_{p, q}(Ω) = {u ∈ B^s_{p, q}(E; F) | toDistributionOnLM Ω u.toDistr = 0}` is closed in `B^s_{p, q}(E; F)` and coincides with the subspace of Besov distributions whose classical distributional support lies in `Ωᶜ` (and at `Ω = ⊤` equals `⊥`).
2. **Quotient Banach space and distributional injection (`HarmonicAnalysis.BesovSpaceOn`)**: the quotient `B^s_{p, q}(Ω; F) = B^s_{p, q}(E; F) ⧸ 𝒩^s_{p, q}(Ω)` is a complex Banach space whose quotient projection `quotientCLM` has operator norm at most `1`, satisfies the infimal extension norm characterization `‖v‖ = sInf {‖U‖ | quotientCLM U = v}`, and carries an injective descended `ℂ`-linear restriction map `toDistrOnLM : B^s_{p, q}(Ω; F) →ₗ[ℂ] 𝓓'(Ω, F)`.
3. **Domain scale inclusions and Banach extension retracts**: global Besov scale inclusions descend to continuous linear maps `BesovSpaceOn F φ Ω s p q →L[ℂ] BesovSpaceOn F φ Ω s' p q'` whenever `s' ≤ s` and `q ≤ q'` (or `s' < s` and arbitrary `1 ≤ q, q' ≤ ∞`), and any continuous linear right inverse `ℰ_Ω` of `quotientCLM` exhibits `B^s_{p, q}(Ω; F)` as a complemented Banach retract of `B^s_{p, q}(E; F)` with two-sided norm bounds `‖v‖ ≤ ‖ℰ_Ω v‖ ≤ ‖ℰ_Ω‖ * ‖v‖`.
4. **Whole-space isometry and non-vacuity witnesses**: `B^s_{p, q}(⊤; F)` is linearly isometric to `B^s_{p, q}(E; F)` (giving an explicit norm-`1` extension operator), and for every nonempty open `Ω ⊆ E` and nontrivial `F`, smooth compactly supported bumps in `Ω` give nonzero elements of `B^s_{p, q}(Ω; F)`.

**Main declarations**

- `HarmonicAnalysis.vanishingSubmodule`, `HarmonicAnalysis.mem_vanishingSubmodule_iff`, `HarmonicAnalysis.mem_vanishingSubmodule_iff_dsupport_subset`, `HarmonicAnalysis.isClosed_vanishingSubmodule`, `HarmonicAnalysis.vanishingSubmodule_top`.
- `HarmonicAnalysis.BesovSpaceOn`, `HarmonicAnalysis.BesovSpaceOn.quotientCLM`, `HarmonicAnalysis.BesovSpaceOn.norm_quotientCLM_le_one`, `HarmonicAnalysis.BesovSpaceOn.norm_eq_csInf_extension`, `HarmonicAnalysis.BesovSpaceOn.toDistrOnLM`, `HarmonicAnalysis.BesovSpaceOn.toDistrOnLM_injective`.
- `HarmonicAnalysis.BesovSpaceOn.inclusionOfLE`, `HarmonicAnalysis.BesovSpaceOn.inclusionOfLT`, `HarmonicAnalysis.BesovSpaceOn.norm_le_extension_and_le_opNorm`, `HarmonicAnalysis.BesovSpaceOn.retractProjCLM`, `HarmonicAnalysis.BesovSpaceOn.retractEquivOfExtension`.
- `HarmonicAnalysis.BesovSpaceOn.equivTop`, `HarmonicAnalysis.BesovSpaceOn.exists_ne_zero_of_nonempty`, `HarmonicAnalysis.BesovSpaceOn.nontrivial_of_nonempty`.

**Literature-linked results**

- *theorem, close match* — Proves Stein-Rychkov extension retract theorems identifying domain Besov spaces as complemented retracts of whole-space Besov spaces. (26 declarations; Triebel 1992; Maz'ya 2011)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Adams & Hedberg 1996](https://doi.org/10.1007/978-3-662-03282-4), *Function Spaces and Potential Theory*; [Triebel 1992](https://doi.org/10.1007/978-3-0346-0419-2), *Theory of Function Spaces II*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*


### Fefferman–Stein $H^1$–$\mathrm{BMO}$ Banach-Space Duality

`PaperLib.Analysis.BesovHarmonic.FeffermanSteinDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/FeffermanSteinDuality.lean) · 23 public theorems · 13 definitions · 1,192 lines

This module establishes the real-variable Fefferman–Stein Banach-space duality between the atomic Hardy Banach space `AtomicHardySpace E ℝ 2` and the quotient space `BMOQuotient E` (`BMO(E) / ℝ`) on an arbitrary finite-dimensional real inner product space `E` equipped with Lebesgue measure, together with completeness of `BMOQuotient E` and an explicit non-degenerate duality example on `(ℝ, volume)`:

1. **Inner-product-space transport and universal pairing bound**: transports the John–Nirenberg `(1, q)`-atomic `BMO` pairing (`1 < q ≤ ∞`) from `EuclideanSpace ℝ (Fin d)` to `E`, defines the positive forward pairing constant `feffermanSteinUpperConst E`, and proves the universal bound `abs_integral_mul_le_of_memBMO_of_memAtomicHardy` via `BMO` truncation and dominated convergence.
2. **Forward continuous linear operator and `(1, ∞)`-atom lower bound**: extends the atomic pairing by density to `bmoToDualAtomicHardyCLM : BMOQuotient E →L[ℝ] StrongDual ℝ (AtomicHardySpace E ℝ 2)` with `‖bmoToDualAtomicHardyCLM‖ ≤ feffermanSteinUpperConst E`, and proves the converse lower bound `2⁻¹ * ‖q‖ ≤ ‖bmoToDualAtomicHardyCLM q‖`.
3. **Converse Riesz–gluing representation, duality isomorphism, and completeness of `BMO`**: constructs a representing `BMO` function for any continuous linear functional on `AtomicHardySpace E ℝ 2` by Riesz representation on zero-mean `L²` spaces of concentric balls and compatible gluing (`exists_memBMO_representing_dual_atomicHardy`), assembles the topological `ℝ`-linear isomorphism `bmoQuotientEquivDualAtomicHardy : BMOQuotient E ≃L[ℝ] StrongDual ℝ (AtomicHardySpace E ℝ 2)`, and deduces `CompleteSpace (BMOQuotient E)`.
4. **Concrete duality example on `(ℝ, volume)`**: constructs the symmetric radial `(1, ∞)`-atom `realRadialAtom`, computes `∫ x, Real.log |x| * realRadialAtom x = Real.log 2`, evaluates the Fefferman–Stein pairing on `Real.log |x|`, and proves `BMOQuotient.mk memBMO_log_abs_real ≠ 0`.

**Main declarations**

- `MeasureTheory.exists_enorm_integral_mul_le_bmoSeminorm_of_innerProductSpace`, `MeasureTheory.feffermanSteinUpperConst`, `MeasureTheory.feffermanSteinUpperConst_pos`, `MeasureTheory.abs_integral_mul_le_of_memBMO_of_memAtomicHardy`.
- `MeasureTheory.bmoToDualAtomicHardyCLM`, `MeasureTheory.bmoToDualAtomicHardyCLM_mk_ofAtom`, `MeasureTheory.eq_bmoToDualAtomicHardyCLM_of_mk_ofAtom`, `MeasureTheory.norm_bmoToDualAtomicHardyCLM_apply_le`, `MeasureTheory.norm_bmoToDualAtomicHardyCLM_le`, `MeasureTheory.half_norm_le_norm_bmoToDualAtomicHardyCLM`.
- `MeasureTheory.exists_memBMO_representing_dual_atomicHardy`, `MeasureTheory.bmoToDualAtomicHardyCLM_surjective`, `MeasureTheory.bmoToDualAtomicHardyCLM_injective`, `MeasureTheory.bmoQuotientEquivDualAtomicHardy`, `MeasureTheory.bmoQuotientEquivDualAtomicHardy_apply`, `MeasureTheory.bmoQuotientEquivDualAtomicHardy_mk_ofAtom`, `MeasureTheory.norm_bmoQuotientEquivDualAtomicHardy_le`, `MeasureTheory.norm_bmoQuotientEquivDualAtomicHardy_symm_le`, `MeasureTheory.completeSpace_bmoQuotient`.
- `MeasureTheory.realRadialAtom`, `MeasureTheory.realRadialAtom_def`, `MeasureTheory.realRadialAtom_of_notMem`, `MeasureTheory.isBallHardyAtom_top_realRadialAtom`, `MeasureTheory.isBallHardyAtom_realRadialAtom`, `MeasureTheory.integral_log_abs_mul_realRadialAtom`, `MeasureTheory.bmoQuotientEquivDualAtomicHardy_log_abs_realRadialAtom`, `MeasureTheory.mk_memBMO_log_abs_real_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves the Fefferman-Stein Banach-space isomorphism between the dual of H^1(R^d) and BMO(R^d). (23 declarations; Fefferman & Stein 1972; John & Nirenberg 1961)

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [John & Nirenberg 1961](https://doi.org/10.1002/cpa.3160140317), *On functions of bounded mean oscillation*


### Calderón–Zygmund $H^1$ Boundedness and Nontangential Mollifier Maximal Bounds

`PaperLib.Analysis.BesovHarmonic.HardyCalderonMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/HardyCalderonMaximal.lean) · 24 public theorems · 4 definitions · 1,212 lines

Builds on `PaperLib.Analysis.BesovHarmonic.HardyMolecules` to prove:

1. Calderón–Zygmund operators satisfying atom cancellation map `(1, 2)`-atoms to `(1, 2, δ)`-molecules and extend boundedly to `H^{1, 2}_at → H^{1, 2}_at`, yielding unconditional `H^{1, 2}_at` boundedness of Riesz and Hilbert transforms;
2. `C¹` mollifiers supported in the unit ball generate nontangential maximal operators bounded from `H^{1, ∞}_at` to `L¹`, with concrete non-degenerate witnesses on `(ℝ, volume)`.

**Main declarations**

- `MeasureTheory.IsCalderonZygmundOperator.{integrable_of_isBallHardyAtom, isHardyMolecule_of_isBallHardyAtom,exists_hardyExtension,exists_eAtomicHardyNorm_le}`, `MeasureTheory.integral_rieszTransform_eq_zero_of_isBallHardyAtom`, `MeasureTheory.exists_eAtomicHardyNorm_{rieszTransform_le,hilbertTransform_le}`.
- `MeasureTheory.{mollifierConv,mollifierConv_def,mollifierNontangentialMaximal}`, `MeasureTheory.mollifierNontangentialMaximal_{def,eq_iSup,zero,const_smul,real_smul,add_le}`, `MeasureTheory.measurable_mollifierNontangentialMaximal`, `MeasureTheory.mollifierNontangentialMaximal_tsum_le`, `MeasureTheory.exists_{lintegral,eLpNorm_one}_mollifierNontangentialMaximal_le`.
- `MeasureTheory.{realHaarAtomComplex,realHaarAtomComplex_def}`, `MeasureTheory.isBallHardyAtom_{top,two}_realHaarAtomComplex`, `MeasureTheory.{memAtomicHardy,eAtomicHardyNorm}_hilbertTransform_realHaarAtomComplex*`, `MeasureTheory.exists_mollifierNontangentialMaximal_real`.

**Literature-linked results**

- *theorem, close match* — Proves H^1 boundedness of Calderon-Zygmund operators and L^1 nontangential maximal bounds on Hardy spaces. (24 declarations; Fefferman & Stein 1972; Calderón & Zygmund 1952)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Calderón & Zygmund 1952](https://doi.org/10.1007/bf02392130), *On the existence of certain singular integrals*


### Real-Variable Hardy Molecules and Molecular-to-Atomic Decomposition

`PaperLib.Analysis.BesovHarmonic.HardyMolecules` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/HardyMolecules.lean) · 26 public theorems · 4 definitions · 1,024 lines

Formalizes real-variable `(1, q, ε)`-molecules (`MeasureTheory.IsHardyMolecule`), the Taibleson–Weiss molecular-to-atomic decomposition into `MeasureTheory.MemAtomicHardy`, the inclusion of zero-mean Schwartz functions as `(1, q, ε)`-molecules (and hence into atomic Hardy spaces), and a concrete non-degenerate molecule witness on `(ℝ, volume)`.

**Main declarations**

- `MeasureTheory.IsHardyMolecule`, `isHardyMolecule_def`, `isHardyMolecule_iff`, `IsHardyMolecule.{integrable,integral_eq_zero,congr_ae,mono_const,const_smul,neg}`, `IsHardyMolecule.{mono_exponent,eLpNorm_one_restrict_ball_le,eLpNorm_one_restrict_annulus_le}`, `isHardyMolecule_zero`, `IsBallHardyAtom.isHardyMolecule`.
- `MeasureTheory.hardyMoleculeAtomicConst`, `hardyMoleculeAtomicConst_def`, `hardyMoleculeAtomicConst_pos`, `IsHardyMolecule.{memAtomicHardy,eAtomicHardyNorm_le}`, `exists_eAtomicHardyNorm_le_of_isHardyMolecule`.
- `SchwartzMap.exists_isHardyMolecule_of_integral_eq_zero`, `SchwartzMap.memAtomicHardy_of_integral_eq_zero`.
- `MeasureTheory.gaussianOddMolecule`, `gaussianOddMolecule_def`, `isHardyMolecule_gaussianOddMolecule`, `not_isBallHardyAtom_gaussianOddMolecule`, `memAtomicHardy_gaussianOddMolecule`, `eAtomicHardyNorm_gaussianOddMolecule_pos`, `exists_isHardyMolecule_not_isBallHardyAtom_real`.

**Literature-linked results**

- *theorem, close match* — Proves that every (1, q, eps)-molecule lies in H_at^1 with norm controlled by the explicit molecular constant. (26 declarations; Coifman & Weiss 1977; Latter 1978; Coifman 1974)

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Latter 1978](https://doi.org/10.4064/sm-62-1-93-101), *A characterization of H^p(R^n) in terms of atoms*; [Coifman 1974](https://doi.org/10.4064/sm-51-3-269-274), *A real variable characterization of H^p*


### Homogeneous Riesz-Potential Sobolev Spaces `\dot{H}^{s, p}` and Square-Function Equivalence

`PaperLib.Analysis.BesovHarmonic.HomSobolevLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/HomSobolevLp.lean) · 45 public theorems · 16 definitions · 1,239 lines

Flags: 1 formalization caveat

For a finite-dimensional real inner product space `E` and complex Banach or Hilbert space `F`, we develop under standard Lean axioms:

1. **Homogeneous Riesz-potential Sobolev spaces `\dot{H}^{s, p}_φ(E; F)`:** we define the dyadic Riesz symbols `TemperedDistribution.homRieszBlockSymbol`, the dyadic Riesz blocks `TemperedDistribution.homRieszBlock`, membership `TemperedDistribution.MemHomSobolevLp` (together with its partial-sum convergence characterization `memHomSobolevLp_iff_tendsto`), the seminorm `TemperedDistribution.homSobolevLpSeminorm`, and the complex normed space `TemperedDistribution.HomSobolevLpSpace F φ s p` equipped with the linear isometry `HomSobolevLpSpace.toLpₗᵢ`, the zero-order isometric identification `HomSobolevLpSpace.zeroOrderEquivLp` (with transparent compatibility alias `equivLpZero`), and the homogeneous Littlewood–Paley blocks `HomSobolevLpSpace.block`. (Note that for `s ≥ dim E / p`, realized distributions `\dot{H}^{s, p} ∩ 𝓢'_h` form a dense proper normed subspace of the quotient modulo polynomials.)
2. **Homogeneous Littlewood–Paley square-function characterization and zero-order comparison:** for `[Nontrivial E]`, `1 < p < ∞`, `s : ℝ`, and complex Hilbert `F`, combining the disjoint dyadic Mihlin–Hörmander residue-class multiplier machinery from `PaperLib.Analysis.BesovHarmonic.TriebelSobolev` with homogeneous Littlewood–Paley theory yields the two-sided square-function equivalences `TemperedDistribution.exists_homSobolevLp_squareFunction_equiv` and `TemperedDistribution.exists_memHomSobolevLp_squareFunction_equiv`, together with the canonical zero-order comparison isomorphism `HomSobolevLpSpace.equivTriebelLizorkinZero` between `\dot{H}^{0, p}_φ(E; F)` and `F^0_{p, 2}(E; F)` intertwining `zeroOrderEquivLp` with `HarmonicAnalysis.TriebelLizorkinSpace.equivLpZero`.
3. **Simultaneous non-vacuity witness:** `HarmonicAnalysis.TriebelLizorkinSpace.exists_nonzero_triebel_bessel_homSobolev` exhibits a single nonzero frequency-localized Schwartz function representing elements of `F^s_{p, 2}`, `H^{s, p}`, and `\dot{H}^{s, p}_φ` all with strictly positive norms.

**Main declarations**

- `TemperedDistribution.homRieszBlockSymbol`, `TemperedDistribution.homRieszBlock`, `TemperedDistribution.MemHomSobolevLp`, `TemperedDistribution.memHomSobolevLp_iff_tendsto`, `TemperedDistribution.homSobolevLpSeminorm`, `TemperedDistribution.HomSobolevLpSpace`.
- `TemperedDistribution.HomSobolevLpSpace.toLpₗᵢ`, `TemperedDistribution.HomSobolevLpSpace.zeroOrderEquivLp`, `TemperedDistribution.HomSobolevLpSpace.equivTriebelLizorkinZero`, `TemperedDistribution.HomSobolevLpSpace.block`.
- `TemperedDistribution.exists_homSobolevLp_squareFunction_equiv`, `TemperedDistribution.exists_memHomSobolevLp_squareFunction_equiv`.
- `HarmonicAnalysis.TriebelLizorkinSpace.exists_nonzero_triebel_bessel_homSobolev`.

**Literature-linked results**

- *theorem, close match* — Proves Littlewood-Paley square-function norm equivalences and order-zero L^p isometric isomorphism. (45 declarations; Triebel 1983; Stein 1971)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Adams & Hedberg 1996](https://doi.org/10.1007/978-3-662-03282-4), *Function Spaces and Potential Theory*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


### Hölder–Bony Paraproduct, Kato–Ponce Fractional Leibniz Rule, and Meyer Smooth Composition

`PaperLib.Analysis.BesovHarmonic.ParaproductComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/ParaproductComposition.lean) · 12 public theorems · 4 definitions · 1,469 lines

Let `E` be a finite-dimensional real inner product space with Lebesgue measure, `F₁, F₂, G` be complex Banach spaces, and `φ : ContDiffBump (0 : E)` generate `TauCeti.BesovSpace`. This module proves under standard Lean axioms:

1. **General `L^{p₁}` Hölder–Bony paraproduct (`TauCeti.BesovSpace.paraproductLpCLM`)**: for `s ∈ ℝ`, `1 ≤ p₁, p₂, p, q ≤ ∞` with `p₁⁻¹ + p₂⁻¹ = p⁻¹`, and continuous `ℂ`-bilinear `B`, `T^B_f v` is continuous bilinear `L^{p₁} × B^s_{p₂, q} → B^s_{p, q}` with norm bound `C(E, φ, s) ‖B‖ ‖f‖_{L^{p₁}} ‖v‖_{B^s_{p₂, q}}`.
2. **Full-exponent Besov Kato–Ponce rule (`TauCeti.BesovSpace.bonyKatoPonce`)**: for `s > 0` and Hölder triples `p₁⁻¹ + p₂⁻¹ = p⁻¹ = r₁⁻¹ + r₂⁻¹`, compatible `u ∈ B^s_{r₁, q} ∩ L^{p₁}` and `v ∈ B^s_{p₂, q} ∩ L^{r₂}` satisfy `Π^B(u, v) = B(u, v)` in `𝓢'(E, G)` with norm bound `C(E, φ, s) ‖B‖ (‖u‖_{L^{p₁}} ‖v‖_{B^s_{p₂, q}} + ‖u‖_{B^s_{r₁, q}} ‖v‖_{L^{r₂}})`.
3. **Meyer smooth composition (`TauCeti.BesovSpace.exists_memBesov_comp_of_linfty`)**: for `s > 0`, `1 ≤ p, q ≤ ∞`, and `G ∈ C^∞_ℝ(ℂ; ℂ)` with `G 0 = 0`, every `u ∈ B^s_{p, q}(E; ℂ)` with `‖f‖_{L^∞} ≤ R` has `G ∘ f ∈ L^p ∩ B^s_{p, q}` and `‖G ∘ f‖_{B^s_{p, q}} ≤ C ‖u‖`.
4. **Non-vacuity witnesses and necessity of `G(0) = 0`**: nonzero Schwartz witnesses for `z ↦ z ^ 2`, and `1 ∉ B^s_{p, q}(E; ℂ)` when `dim_ℝ E ≥ 1`, `s > 0`, and `1 ≤ p < ∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`paraproductLpCLM`, `hasSum_paraproductBlock_lp`, `tendsto_sum_paraproductBlock_lp`, `exists_norm_paraproductLpCLM_le`, `toLpOfPosCLM`, `toLpOfPosCLM_def`, `coe_toLpOfPosCLM`, `tendsto_sum_block_toLpOfPosCLM`, `bonyKatoPonce`, `bonyKatoPonce_def`, `toDistr_bonyKatoPonce`, `exists_norm_bonyKatoPonce_le`, `exists_memBesov_comp_of_linfty`, `exists_ne_zero_comp_sq_schwartz`, `not_memBesov_const_one_of_pos`

**Literature-linked results**

- *theorem, close match* — Proves Holder-Bony paraproduct boundedness, the Kato-Ponce fractional Leibniz rule, and Meyer smooth composition theorems. (12 declarations; Bony 1981; Kato & Ponce 1988; Bahouri, Chemin & Danchin 2011)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Real Interpolation Scales for Besov, Bessel-Potential, and Open-Domain Besov Spaces

`PaperLib.Analysis.BesovHarmonic.RealInterpolationScales` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/RealInterpolationScales.lean) · 11 public theorems · 21 definitions · 1,068 lines

Let `E` be a finite-dimensional real inner product space with Lebesgue measure, `F` be a complex Banach space, and `φ : ContDiffBump (0 : E)` be a radial bump generating the inhomogeneous Littlewood–Paley partition `(Δ_j)_{j ≥ 0}` and Besov spaces `B^s_{p, q}(E; F)`. Building on the compatible couples and Littlewood–Paley analysis–synthesis retract in `PaperLib.Analysis.BesovHarmonic.BesovRetractCouples`, this module establishes Peetre's real `K`-method interpolation theory across Besov, Bessel-potential Sobolev, and open-domain Besov scales unconditionally under standard Lean axioms:

1. **Peetre real `K`-method interpolation of Besov spaces (`besovKMethodEquiv`)**: for `s₀ ≠ s₁`, `θ ∈ (0, 1)`, and `1 ≤ p, q₀, q₁, q ≤ ∞`, `(B^{s₀}_{p, q₀}(E; F), B^{s₁}_{p, q₁}(E; F))_{θ, q} ≃L[ℂ] B^{(1 - θ)s₀ + θ s₁}_{p, q}(E; F)` preserving underlying tempered distributions.
2. **Peetre real `K`-method interpolation of Bessel-potential Sobolev spaces (`besselPotentialKMethodEquiv`, `hilbertSobolevKMethodEquiv`)**: Lions–Peetre reiteration on the ambient Besov couple yields `(H^{s₀, p}(E, F), H^{s₁, p}(E, F))_{θ, q} ≃L[ℂ] B^{(1 - θ)s₀ + θ s₁}_{p, q}(E; F)`, and at `p = q = 2` for complex Hilbert `F` gives `(H^{s₀}(E, F), H^{s₁}(E, F))_{θ, 2} ≃L[ℂ] H^{(1 - θ)s₀ + θ s₁}(E, F)`.
3. **Open-domain Besov real interpolation under extension retracts (`domainBesovKMethodEquiv`)**: compatible endpoint extension operators `ℰ₀, ℰ₁` right-inverse to `BesovSpaceOn.quotientCLM` induce `(B^{s₀}_{p, q₀}(Ω; F), B^{s₁}_{p, q₁}(Ω; F))_{θ, q} ≃L[ℂ] B^{(1 - θ)s₀ + θ s₁}_{p, q}(Ω; F)` preserving open-domain distributions.
4. **Real interpolation scale witnesses**: nontrivial Schwartz witness in `(H^0(ℝ, ℂ), H^2(ℝ, ℂ))_{1/2, 2} ≃L[ℂ] H^1(ℝ, ℂ)`, and a lacunary dyadic strictness witness showing `(H^0(ℝ, ℂ), H^2(ℝ, ℂ))_{1/2, 1} ≃L[ℂ] B^1_{2, 1}(ℝ; ℂ)` embeds strictly into `H^1(ℝ, ℂ)`.

**Main declarations**

- `HarmonicAnalysis.besovKMethodEquiv`, `HarmonicAnalysis.toDistr_besovKMethodEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_besovKMethodEquiv_symm`.
- `HarmonicAnalysis.besselPotentialKMethodEquiv`, `HarmonicAnalysis.toDistr_besselPotentialKMethodEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_besselPotentialKMethodEquiv_symm`, `HarmonicAnalysis.hilbertSobolevKMethodEquiv`, `HarmonicAnalysis.toDistr_hilbertSobolevKMethodEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_hilbertSobolevKMethodEquiv_symm`.
- `HarmonicAnalysis.domainBesovKMethodEquiv`, `HarmonicAnalysis.toDistrOnPointwiseCLM_domainBesovKMethodEquiv`, `HarmonicAnalysis.sumSpaceEmbed_toSumₗ_domainBesovKMethodEquiv_symm`.
- `HarmonicAnalysis.exists_ne_zero_hilbertSobolevKMethod_witness`, `HarmonicAnalysis.exists_hilbertSobolev_not_mem_besselPotentialKMethod_one`, `HarmonicAnalysis.not_surjective_besselPotentialKMethod_one_to_hilbert`.

**Literature-linked results**

- *theorem, close match* — Proves exact real-interpolation identifications between Bessel-potential couples, open-domain couples, and Besov spaces. (11 declarations; Bergh & Löfström 1976; Calderón 1964)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Calderón 1964](https://doi.org/10.4064/sm-24-2-113-190), *Intermediate spaces and interpolation, the complex method*


### Inhomogeneous Triebel–Lizorkin Spaces, Completeness, Diagonal Isometry, and Jaw Embeddings

`PaperLib.Analysis.BesovHarmonic.TriebelLizorkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/TriebelLizorkin.lean) · 52 public theorems · 13 definitions · 1,464 lines

Flags: 1 formalization caveat

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F` be a complex Banach space. Relative to a smooth radial bump `φ : ContDiffBump (0 : E)` generating the inhomogeneous Littlewood–Paley blocks `(Δⱼ)_{j ≥ 0}`, this module develops inhomogeneous Triebel–Lizorkin spaces under standard Lean axioms:

1. **Pointwise `ℓ^q` mixed norms and Banach space `F^s_{p, q}(E; F)`** (`1 ≤ p ≤ ∞`, `1 ≤ q ≤ ∞`): mixed sequence `TemperedDistribution.triebelMixedSeq`, membership `TemperedDistribution.MemTriebelMixedLp`, bundled Banach space `HarmonicAnalysis.TriebelLizorkinSpace F φ s p q` equipped with the mixed `L^p(ℓ^q_s)` norm (agreeing with `F^s_{p, q}(E; F)` from `PaperLib.Analysis.TriebelLizorkin.Basic` for `1 ≤ p < ∞`, and forming the mixed `L^∞(ℓ^q_s)` Banach space at `p = ∞`), continuous injective embeddings into `B^s_{p, ∞}(E; F)` and `𝓢'(E, F)`, Banach completeness `instCompleteSpace`, and continuous scale inclusions across `s' ≤ s`, `q ≤ q'` and `s' < s` for arbitrary fine indices `1 ≤ q, q' ≤ ∞`.
2. **Diagonal Besov isometry, diagonal Bessel lifting, and Minkowski jaw embeddings** (`1 ≤ p < ∞`, `1 ≤ q ≤ ∞`):
- linear isometry `HarmonicAnalysis.TriebelLizorkinSpace.equivBesovSpaceDiag : TriebelLizorkinSpace F φ s p p ≃ₗᵢ[ℂ] BesovSpace F φ s p p`;
- diagonal Bessel-potential lifting isomorphism `HarmonicAnalysis.TriebelLizorkinSpace.besselPotentialDiagEquiv : TriebelLizorkinSpace F φ s p p ≃L[ℂ] TriebelLizorkinSpace F φ (s - t) p p`;
- norm-`≤ 1` Minkowski jaw embeddings `BesovSpace F φ s p (min p q) →L[ℂ] TriebelLizorkinSpace F φ s p q →L[ℂ] BesovSpace F φ s p (max p q)` and nontriviality `nontrivial_of_lt_top` for nontrivial `F`.

**Main declarations**

- `TemperedDistribution.triebelMixedSeq`, `TemperedDistribution.MemTriebelMixedLp`, `TemperedDistribution.MemTriebelMixedLp.toTriebelLizorkinSpace`.
- `HarmonicAnalysis.TriebelLizorkinSpace`, `HarmonicAnalysis.TriebelLizorkinSpace.instCompleteSpace`, `HarmonicAnalysis.TriebelLizorkinSpace.toBesovTopCLM`, `HarmonicAnalysis.TriebelLizorkinSpace.toDistrCLM`, `HarmonicAnalysis.TriebelLizorkinSpace.inclusionOfLE`, `HarmonicAnalysis.TriebelLizorkinSpace.inclusionOfLT`.
- `HarmonicAnalysis.TriebelLizorkinSpace.equivBesovSpaceDiag`, `HarmonicAnalysis.TriebelLizorkinSpace.besselPotentialDiagEquiv`, `TauCeti.BesovSpace.toTriebelLizorkinOfMinCLM`, `HarmonicAnalysis.TriebelLizorkinSpace.toBesovOfMaxCLM`, `HarmonicAnalysis.TriebelLizorkinSpace.nontrivial_of_lt_top`.

**Literature-linked results**

- *theorem, close match* — Proves completeness, diagonal Besov identity F^s_{p,p} = B^s_{p,p}, Bessel lifting, and Jawerth/Sobolev embeddings. (52 declarations; Triebel 1983; Triebel 1992)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Triebel 1992](https://doi.org/10.1007/978-3-0346-0419-2), *Theory of Function Spaces II*


### Littlewood–Paley–Lizorkin Theorem, Dyadic Mihlin Multipliers, and Bessel Lifting

`PaperLib.Analysis.BesovHarmonic.TriebelSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BesovHarmonic/TriebelSobolev.lean) · 12 public theorems · 7 definitions · 1,136 lines

For a finite-dimensional real inner product space `E` and complex Hilbert space `F`, we establish under standard Lean axioms:

1. **Disjoint dyadic Mihlin multipliers on `ℓ²`-valued Hilbert spaces:**
- `HarmonicAnalysis.eLpNorm_tsum_sq_eq_iSup`: monotone exhaustion of countable `ℓ²`-valued square-function `eLpNorm` norms by finite partial sums;
- `HarmonicAnalysis.exists_mihlin_residue_lp`: residue-class summation of dyadically localized Schwartz symbols with `M`-step disjoint supports and Mihlin derivative bounds yields uniform `L^p` Fourier multipliers (`1 < p < ∞`);
- `HarmonicAnalysis.eLpNorm_square_le_of_mihlin_residue`: square-function transfer inequality for families of `L^2` Fourier multipliers factored through residue-class `ℓ²`-valued Mihlin multipliers.
2. **Littlewood–Paley–Lizorkin theorem (`F^s_{p, 2}(E; F) ≃L[ℂ] H^{s, p}(E; F)`) and Bessel lifting:** for `[Nontrivial E]`, `1 < p < ∞`, `s : ℝ`, and complex Hilbert `F`, we prove `HarmonicAnalysis.TriebelLizorkinSpace.equivBesselPotentialSpace`, the zero-order identification `HarmonicAnalysis.TriebelLizorkinSpace.equivLpZero : F^0_{p, 2}(E; F) ≃L[ℂ] L^p(E; F)`, the `q = 2` Bessel-potential lifting isomorphism `HarmonicAnalysis.TriebelLizorkinSpace.besselPotentialTwoEquiv`, and the inverse distributional action `HarmonicAnalysis.TriebelLizorkinSpace.toDistr_besselPotentialDiagEquiv_symm`.

**Main declarations**

- `HarmonicAnalysis.eLpNorm_tsum_sq_eq_iSup`, `HarmonicAnalysis.exists_mihlin_residue_lp`, `HarmonicAnalysis.eLpNorm_square_le_of_mihlin_residue`.
- `HarmonicAnalysis.TriebelLizorkinSpace.equivBesselPotentialSpace`, `HarmonicAnalysis.TriebelLizorkinSpace.equivLpZero`, `HarmonicAnalysis.TriebelLizorkinSpace.besselPotentialTwoEquiv`, `HarmonicAnalysis.TriebelLizorkinSpace.toDistr_besselPotentialDiagEquiv_symm`.

**Literature-linked results**

- *theorem, close match* — Proves the Littlewood-Paley-Lizorkin theorem, dyadic Mihlin multiplier bounds, and Bessel potential isomorphism. (12 declarations; Triebel 1983; Hörmander 1960; Stein 1971)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*


