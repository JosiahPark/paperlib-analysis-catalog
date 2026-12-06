# Frequency Envelope

Area `PaperLib.Analysis.FrequencyEnvelope` of DeepMind's PaperLib: 14 modules, 339 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesselCommutator` | 3 | Fractional Kato–Ponce Commutator Estimates on `H^{s}(ℝ)` |
| `BesselMultiplier` | 75 | Fourier Multipliers, Differentiation, Embeddings, and Real Subspaces on `H^{s}(E, F)` |
| `ColeHopfInverse` | 22 | Reciprocal Shift and Global Real Cole–Hopf Inverse on `H^{s}(ℝ)` |
| `Commutator` | 20 | Tame Products, Low-Regularity Multiplication, and Fractional Commutators on `H^{s}` |
| `Envelope` | 109 | Littlewood–Paley Frequency Envelopes on Bessel-Potential Spaces |
| `EnvelopeCalculus` | 6 | Frequency-Envelope Dyadic Bounds and Product Estimates |
| `EnvelopeCommutator` | 1 | Frequency-Envelope Dyadic Commutator Estimate |
| `EnvelopeComposition` | 4 | Frequency-Envelope Composition Estimates on `H^{σ}(ℝ)` |
| `EnvelopeHardy` | 2 | Frequency-Envelope One-Sided Hardy Commutator Estimates |
| `HardyAlgebra` | 42 | Hilbert Transform, Hardy Projections, and Algebra Structure on `H^{s}` |
| `LowPassCommutator` | 1 | Uniform Low-Pass Commutator Estimate in `L²` |
| `SmoothComposition` | 24 | Smooth Real-Differentiable Composition on `H^{s}(ℝ)` |
| `SmoothCompositionLipschitz` | 4 | Local Lipschitz Continuity, Spatial Chain Rule, and Tame Bounds for `compSmooth` |
| `SobolevComposition` | 26 | Analytic Power Series Composition on `H^{s}(E)` |

### Fractional Kato–Ponce Commutator Estimates on `H^{s}(ℝ)`

`PaperLib.Analysis.FrequencyEnvelope.BesselCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/BesselCommutator.lean) · 3 public theorems · 1 definitions · 775 lines

This module constructs the fractional Kato–Ponce commutator `[⟨D⟩^{σ}, f] g` as a bounded bilinear operator `H^{σ}(ℝ) →L[ℂ] H^{σ - 1}(ℝ) →L[ℂ] L²(ℝ)` (`r > 1/2`, `σ ≥ r + 1`), proves its compatibility with `⟨D⟩^{σ}(f g) - f ⟨D⟩^{σ} g`, and establishes the sharp tame estimate `‖[⟨D⟩^{σ}, f] g‖_{L²} ≤ C (‖∂_x f‖_{H^r} ‖g‖_{H^{σ - 1}} + ‖f‖_{H^{σ}} ‖g‖_{H^r})`.

**Main declarations**

- `BesselPotentialSpace.besselCommCLM`: fractional Kato–Ponce commutator `[⟨D⟩^{σ}, f] g`.
- `BesselPotentialSpace.coeFn_fourier_besselCommCLM`: Fourier-kernel characterization of `besselCommCLM`.
- `BesselPotentialSpace.besselCommCLM_inclusion`: identification with `⟨D⟩^{σ}(f g) - f ⟨D⟩^{σ} g` for `f, g ∈ H^{σ}(ℝ)`.
- `BesselPotentialSpace.exists_norm_besselCommCLM_le`: sharp Kato–Ponce tame `L²` bound.

**Literature-linked results**

- *theorem, close match* — Boundedness and Kato–Ponce fractional commutator estimates for besselCommCLM on Sobolev–Bessel potential spaces. (3 declarations; Kato & Ponce 1988; Grafakos & Oh 2013; Li 2019)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Li 2019](https://doi.org/10.4171/rmi/1049), *On Kato–Ponce and fractional Leibniz*


### Fourier Multipliers, Differentiation, Embeddings, and Real Subspaces on `H^{s}(E, F)`

`PaperLib.Analysis.FrequencyEnvelope.BesselMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/BesselMultiplier.lean) · 75 public theorems · 8 definitions · 1,030 lines

This module develops bounded `L^∞` Fourier multipliers, unitary dispersive phase propagators, directional and 1D differentiation, continuous `C₀` / `L^∞` Sobolev embeddings, log-convexity interpolation, and real-valued subspaces on `H^{s}(E, F)`.

**Main declarations**

- `BesselPotentialSpace.fourier_toLp_inclusion`, `BesselPotentialSpace.fourierMultiplierCLM`, `BesselPotentialSpace.phasePropagator`: bounded `L^∞` Fourier multipliers and unitary phase propagators on `H^{s}(E, F)`.
- `BesselPotentialSpace.lineDerivCLM`, `BesselPotentialSpace.derivCLM`: directional and 1D differentiation `H^{s} →L[ℂ] H^{s - 1}` and skew-symmetry in the `H^{s}` inner product.
- `BesselPotentialSpace.toZeroAtInftyCLM`, `BesselPotentialSpace.toLinftyCLM`, `BesselPotentialSpace.norm_inclusion_le_rpow_interpolate`, `BesselPotentialSpace.IsRealValued`: Sobolev `C₀` / `L^∞` embeddings, classical derivative compatibility (`s > 3/2`), log-convexity interpolation, and real-valued subspace with positive/negative `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Norm bounds, composition identities, differentiation compatibility, and Fourier-side symbol representations for Bessel-potential multipliers. (75 declarations; Kato & Ponce 1988; Bony 1981; Calderón & Vaillancourt 1971)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Calderón & Vaillancourt 1971](https://doi.org/10.2969/jmsj/02320374), *On the boundedness of pseudo-differential operators*


### Reciprocal Shift and Global Real Cole–Hopf Inverse on `H^{s}(ℝ)`

`PaperLib.Analysis.FrequencyEnvelope.ColeHopfInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/ColeHopfInverse.lean) · 22 public theorems · 5 definitions · 558 lines

Building on `PaperLib.Analysis.FrequencyEnvelope.SmoothCompositionLipschitz`, this module constructs the reciprocal shift `invOneAddSubOne` (`(1 + u)⁻¹ - 1`) and the global real Cole–Hopf inverse `twoLogNormOneAdd` (`2 ln |1 + u| = ln((1 + Re u)² + (Im u)²)`) on `H^{s}(ℝ)` (`s > 1/2`), restricted away from the singularity `-1 : ℂ` via a smooth cutoff parameterized by a lower nonvanishing threshold `c : ℝ`.

**Main declarations**

- `BesselPotentialSpace.invOneAddSubOne`: reciprocal shift `(1 + u)⁻¹ - 1` on `H^{s}(ℝ)`.
- `BesselPotentialSpace.twoLogNormOneAdd`: real Cole–Hopf inverse `2 ln |1 + u|` on `H^{s}(ℝ)`.
- `BesselPotentialSpace.toZeroAtInftyCLM_invOneAddSubOne`, `BesselPotentialSpace.toZeroAtInftyCLM_twoLogNormOneAdd`: pointwise evaluation on `{u | ∀ x, c ≤ ‖1 + u(x)‖}` (`c > 0`).
- `BesselPotentialSpace.IsRealValued.twoLogNormOneAdd`: real-valuedness of `twoLogNormOneAdd`.
- `BesselPotentialSpace.norm_one_add_expSubOne_hardyPosCLM`, `BesselPotentialSpace.twoLogNormOneAdd_expSubOne_hardyPosCLM`: exact Cole–Hopf modulus identity `|1 + (e^{P_+ u} - 1)| = e^{u/2}` and exact inversion `2 ln |1 + (e^{P_+ u} - 1)| = u` for real-valued `u ∈ H^{s}(ℝ)`.
- `BesselPotentialSpace.exists_norm_invOneAddSubOne_le`, `BesselPotentialSpace.exists_norm_twoLogNormOneAdd_le`, `BesselPotentialSpace.exists_norm_twoLogNormOneAdd_sub_le`, `BesselPotentialSpace.exists_norm_inclusion_twoLogNormOneAdd_sub_le`, `BesselPotentialSpace.exists_norm_invOneAddSubOne_tame_le`, `BesselPotentialSpace.exists_norm_twoLogNormOneAdd_tame_le`: uniform `H^{s}` ball bounds, local `H^{s}` and `L²` Lipschitz bounds, and tame `H^{σ}` bounds (`σ ≥ s > 3/2`).
- `BesselPotentialSpace.derivCLM_invOneAddSubOne`, `BesselPotentialSpace.derivCLM_twoLogNormOneAdd`: spatial chain rules (`s > 3/2`).

**Literature-linked results**

- *theorem, close match* — Sobolev stability, vanishing-at-infinity embeddings, and tame norm estimates for the global Cole–Hopf reciprocal and logarithmic transforms. (22 declarations; Cole 1951; Li 2019; Fefferman, McCormick, Robinson & Rodrigo 2014)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Cole 1951](https://doi.org/10.1090/qam/42889), *On a quasi-linear parabolic equation occurring in aerodynamics*; [Li 2019](https://doi.org/10.4171/rmi/1049), *On Kato–Ponce and fractional Leibniz*; [Fefferman, McCormick, Robinson & Rodrigo 2014](https://doi.org/10.1016/j.jfa.2014.03.021), *Higher order commutator estimates and local existence for the non-resistive MHD equations and related models*


### Tame Products, Low-Regularity Multiplication, and Fractional Commutators on `H^{s}`

`PaperLib.Analysis.FrequencyEnvelope.Commutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/Commutator.lean) · 20 public theorems · 8 definitions · 945 lines

This module develops Moser–Bony tame products, weighted low-regularity multiplication `H^{s} × H^{r} → H^{r}` (`finrank ℝ E + 2 |r| < 2 s`), one-sided Hardy commutators `[P_±, f] g`, opposite-sign `L²` derivative commutators `[P_+, a] ∂_x w`, and fractional Kato–Ponce commutators `[J^σ, f] g` on `H^{s}(E)`.

**Main declarations**

- `BesselPotentialSpace.exists_norm_mul_tame_le`: Moser–Bony tame product estimate on `L^∞ ∩ H^{σ}(E)` (`σ ≥ 0`).
- `BesselPotentialSpace.mulOfAbsLtCLM`, `BesselPotentialSpace.mulLowCLM`: low-regularity multiplication `H^{s} × H^{r} → H^{r}` (`finrank ℝ E + 2 |r| < 2 s`) and `H^{s} × H^{s - 2} → H^{s - 2}`.
- `BesselPotentialSpace.hardyPosCommCLM`, `BesselPotentialSpace.hardyNegCommCLM`, `BesselPotentialSpace.hardyPosDerivCommL2CLM`: one-sided Hardy commutators and opposite-sign `L²` commutator `[P_+, a] ∂_x w`.
- `BesselPotentialSpace.besselCommCLM`, `BesselPotentialSpace.exists_norm_besselCommCLM_le`: fractional Kato–Ponce commutator `[J^σ, f] g` on `H^{σ}(ℝ) × H^{σ - 1}(ℝ)`.

**Literature-linked results**

- *theorem, close match* — Tame product bounds, low-regularity multiplication estimates, Coifman–Meyer bilinear bounds, and fractional derivative commutator inequalities. (20 declarations; Coifman & Meyer 1975; Kato & Ponce 1988; Li 2019; Bourgain & Li 2014)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Meyer 1975](https://doi.org/10.1090/s0002-9947-1975-0380244-8), *On commutators of singular integrals and bilinear singular integrals*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Li 2019](https://doi.org/10.4171/rmi/1049), *On Kato–Ponce and fractional Leibniz*; [Bourgain & Li 2014](https://doi.org/10.57262/die/1408366784), *On an endpoint Kato-Ponce inequality*


### Littlewood–Paley Frequency Envelopes on Bessel-Potential Spaces

`PaperLib.Analysis.FrequencyEnvelope.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/Envelope.lean) · 109 public theorems · 11 definitions · 1,458 lines

Flags: 1 formalization caveat

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure, `F` be a complex Hilbert space, and `φ : ContDiffBump (0 : E)` be a smooth radial bump generating the inhomogeneous Littlewood–Paley partition `(ψₖ)_{k ≥ 0}`. Using the Hilbert–Plancherel isomorphism `B^s_{2, 2}(E; F) ≃L[ℂ] H^{s}(E, F)`, this module develops frequency envelopes on `H^{s}(E, F)`:

- dyadic block projections `BesselPotentialSpace.dyadicBlock` (`P_k`) and `BesselPotentialSpace.dyadicBlockCLM`, together with low-pass and high-pass splitting operators `BesselPotentialSpace.lowPassCLM` (`P_{< N}`) and `BesselPotentialSpace.highPassCLM` (`P_{≥ N} = I - P_{< N}`), satisfying two-sided Hilbert–Plancherel norm equivalence, uniform boundedness, strong convergence, low-frequency Bernstein upgrades, and high-frequency tail bounds;
- the dyadic profile `BesselPotentialSpace.dyadicProfile` (`a_k^{(σ)}(u) = 2^{σ k} ‖P_k u‖_{L²}`), slowly varying sequences `BesselPotentialSpace.IsSlowlyVaryingEnvelope`, admissible envelopes `BesselPotentialSpace.IsAdmissibleEnvelope`, the guarded envelope-boundedness predicate `BesselPotentialSpace.HasEnvelopeBound`, and the envelope norm `BesselPotentialSpace.envelopeNorm` with its algebra, higher-Sobolev and low-pass membership, norm recovery, and high-pass tail estimates;
- the canonical `δ`-admissible frequency envelope `BesselPotentialSpace.canonicalEnvelope` and its unconditionally strictly positive perturbation `BesselPotentialSpace.canonicalPosEnvelope`, satisfying dominance, slow variation, two-sided `ℓ²` equivalence, global `ℓ²`-Lipschitz continuity, and uniform high-frequency tail vanishing along convergent sequences in `H^{σ}(E, F)`;
- nontrivial positive and negative witnesses on `(ℝ, ℂ)` demonstrating non-vacuity and sharpness of `IsAdmissibleEnvelope` and `HasEnvelopeBound`.

**Main declarations**

- `BesselPotentialSpace.dyadicBlock`, `BesselPotentialSpace.dyadicBlockCLM`, `BesselPotentialSpace.lowPassCLM`, `BesselPotentialSpace.highPassCLM`: Littlewood–Paley dyadic block, low-pass, and high-pass operators on `H^{s}(E, F)`.
- `BesselPotentialSpace.exists_norm_sq_equiv_tsum_dyadicBlock`, `BesselPotentialSpace.exists_norm_lowPassCLM_le`, `BesselPotentialSpace.tendsto_lowPassCLM`, `BesselPotentialSpace.tendsto_highPassCLM`, `BesselPotentialSpace.exists_norm_lowPassCLM_le_rpow`, `BesselPotentialSpace.exists_norm_highPassCLM_sq_le`: Hilbert–Plancherel equivalence, strong approximation, Bernstein upgrade, and high-frequency tail bounds.
- `BesselPotentialSpace.dyadicProfile`, `BesselPotentialSpace.IsSlowlyVaryingEnvelope`, `BesselPotentialSpace.IsAdmissibleEnvelope`, `BesselPotentialSpace.HasEnvelopeBound`, `BesselPotentialSpace.envelopeNorm`: frequency-envelope definitions and guarded norm API.
- `BesselPotentialSpace.hasEnvelopeBound_inclusion_of_isSlowlyVaryingEnvelope`, `BesselPotentialSpace.hasEnvelopeBound_lowPassCLM`, `BesselPotentialSpace.exists_envelopeNorm_lowPassCLM_le`, `BesselPotentialSpace.exists_norm_le_envelopeNorm_mul`, `BesselPotentialSpace.exists_norm_highPassCLM_sq_le_of_hasEnvelopeBound`: higher-Sobolev and low-pass envelope stability, norm recovery, and tail bounds.
- `BesselPotentialSpace.canonicalEnvelope`, `BesselPotentialSpace.canonicalPosEnvelope`, `BesselPotentialSpace.isAdmissibleEnvelope_canonicalEnvelope`, `BesselPotentialSpace.isAdmissibleEnvelope_canonicalPosEnvelope`, `BesselPotentialSpace.exists_tsum_canonicalEnvelope_sq_equiv`, `BesselPotentialSpace.exists_tsum_canonicalEnvelope_sub_sq_le`, `BesselPotentialSpace.exists_tsum_canonicalEnvelope_tail_lt_of_tendsto`: canonical frequency envelope construction, `ℓ²` equivalence, global Lipschitz continuity, and uniform tail vanishing.
- `BesselPotentialSpace.exists_isAdmissibleEnvelope_real_complex`, `BesselPotentialSpace.not_isAdmissibleEnvelope_const_one_real_complex`, `BesselPotentialSpace.exists_not_hasEnvelopeBound_real_complex`: nontrivial positive and negative witnesses on `(ℝ, ℂ)`.

**Literature-linked results**

- *theorem, close match* — Existence and admissibility of canonical frequency envelopes, Plancherel block bounds, and uniform high-frequency tail vanishing. (109 declarations; Tao 2001; Krieger 2004; Krieger 2003)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Krieger 2004](https://doi.org/10.1007/s00220-004-1088-5), *Global Regularity of Wave Maps from R2+1 to H2. Small Energy*; [Krieger 2003](https://doi.org/10.1007/s00220-003-0836-2), *Global Regularity of Wave Maps from R 3+1 to Surfaces*


### Frequency-Envelope Dyadic Bounds and Product Estimates

`PaperLib.Analysis.FrequencyEnvelope.EnvelopeCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/EnvelopeCalculus.lean) · 6 public theorems · 0 definitions · 739 lines

Building on the Littlewood–Paley frequency envelopes in `PaperLib.Analysis.FrequencyEnvelope.Envelope` and the Sobolev algebra structure in `PaperLib.Analysis.FrequencyEnvelope.Commutator`, this module proves:

1. **Fourier-side dyadic bounds**: `L²` contraction `‖P_k u‖_{L²} ≤ ‖inclusion hs u‖`, reverse Bernstein decay `‖P_k u‖_{L²} ≤ (2 / φ.rIn)^s 2^{-s k} ‖u‖_{H^s}`, and derivative Bernstein bound `‖P_k (∂_x u)‖_{L²} ≤ 2π φ.rOut 2^k ‖P_k u‖_{L²}`.
2. **Envelope product estimates**: Moser–Bony `L^∞` and `H^s` frequency-envelope product bounds for `mulCLM` (`0 < δ < σ`), plus the one-sided linear bound for `(1 + u) r = r + u r`.

**Main declarations**

- `BesselPotentialSpace.norm_dyadicBlock_le_norm_inclusion`, `BesselPotentialSpace.norm_dyadicBlock_le_rpow_norm`, `BesselPotentialSpace.norm_dyadicBlock_derivCLM_le`: Fourier-side `L²` dyadic block bounds.
- `BesselPotentialSpace.exists_envelopeNorm_mulCLM_linfty_le`, `BesselPotentialSpace.exists_envelopeNorm_mulCLM_le`, `BesselPotentialSpace.exists_envelopeNorm_add_mulCLM_le`: envelope product estimates.

**Literature-linked results**

- *theorem, close match* — Frequency-envelope calculus bounds for inclusions, derivatives, Linfty–Hs products, and bilinear multiplication in slowly varying envelopes. (6 declarations; Tao 2001; Fefferman, McCormick, Robinson & Rodrigo 2014; Tao 2001)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Fefferman, McCormick, Robinson & Rodrigo 2014](https://doi.org/10.1016/j.jfa.2014.03.021), *Higher order commutator estimates and local existence for the non-resistive MHD equations and related models*; [Tao 2001](https://doi.org/10.1353/ajm.2001.0035), *Multilinear weighted convolution of L 2 functions, and applications to nonlinear dispersive equations*


### Frequency-Envelope Dyadic Commutator Estimate

`PaperLib.Analysis.FrequencyEnvelope.EnvelopeCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/EnvelopeCommutator.lean) · 1 public theorems · 0 definitions · 987 lines

Building on the Littlewood–Paley frequency envelopes in `PaperLib.Analysis.FrequencyEnvelope.Envelope` and the commutator operators in `PaperLib.Analysis.FrequencyEnvelope.Commutator`, this module proves the sharp gradient-controlled dyadic commutator estimate on `H^{σ}(ℝ)`:

- For `σ ≥ s > 3/2` and `0 < δ < σ`, there exists `C ≥ 0` (depending on `φ`, `s`, `σ`, `δ`) such that for any `δ`-slowly varying sequence `c`, any `f, g ∈ H^{σ}(ℝ)` with `HasEnvelopeBound φ σ c f` and `HasEnvelopeBound φ σ c g`, and every `k : ℕ`, `2^{σ k} ‖[P_k, f] ∂_x g‖_{L²}` `≤ C c_k (‖∂_x f‖_{L^∞} ‖g‖_{H_c^σ} + ‖∂_x g‖_{L^∞} ‖f‖_{H_c^σ})`.

**Main declarations**

- `BesselPotentialSpace.exists_dyadicProfile_commutator_derivCLM_le`: envelope dyadic commutator estimate for `[P_k, f] ∂_x g`.

**Literature-linked results**

- *theorem, close match* — Sharp frequency-envelope commutator bound for dyadic profiles of [P_k f, dx g] via Kato–Ponce and Littlewood–Paley decompositions. (1 declaration; Tao 2001; Kato & Ponce 1988; Lenzmann & Schikorra 2018)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Lenzmann & Schikorra 2018](https://doi.org/10.1016/j.na.2018.10.017), *Sharp commutator estimates via harmonic extensions*


### Frequency-Envelope Composition Estimates on `H^{σ}(ℝ)`

`PaperLib.Analysis.FrequencyEnvelope.EnvelopeComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/EnvelopeComposition.lean) · 4 public theorems · 2 definitions · 996 lines

Building on `PaperLib.Analysis.FrequencyEnvelope.Envelope`, `PaperLib.Analysis.FrequencyEnvelope.SmoothCompositionLipschitz`, and `PaperLib.Analysis.FrequencyEnvelope.ColeHopfInverse`, this module establishes frequency-envelope preservation and tame linear-in-envelope bounds under smooth nonlinear composition `u ↦ F ∘ u` (`F 0 = 0`) on `H^{σ}(ℝ)` (`σ ≥ s > 3/2`, `0 < δ < min σ 1`):

1. **General smooth composition (`exists_envelopeNorm_compSmooth_le`)**: for any `ContDiff ℝ ∞ F` with `F 0 = 0`, and any `M ≥ 0`, there exists `C ≥ 0` such that whenever `u ∈ H^{σ}(ℝ)` satisfies `‖inclusion hsσ u‖ ≤ M` and `HasEnvelopeBound φ σ c u` for a `δ`-slowly varying envelope `c`, `compSmooth hσ F hF hF0 u` satisfies `HasEnvelopeBound φ σ c` with `envelopeNorm φ σ c (compSmooth hσ F hF hF0 u) ≤ C * envelopeNorm φ σ c u`. The proof uses Meyer's telescopic decomposition `F(u) = ∑_{j ≥ 0} (F(S_{j+1} u) - F(S_j u))`:
- high-frequency tail (`j ≥ k`) via local `L²` Lipschitz continuity of `compSmooth`;
- low-frequency terms (`j < k`) via the fundamental theorem of calculus in `H^N(ℝ)` (`N = ⌊σ⌋₊ + 2 > σ + δ`), tame `H^N` composition bounds (`exists_norm_compSmooth_tame_le`), Moser–Bony tame products (`exists_norm_mul_tame_le`), and reverse Bernstein `L²` decay of `P_k`.
2. **Exponential shift (`exists_envelopeNorm_expSubOne_le`)**: immediate corollary for `expSubOne`.
3. **Reciprocal shift & real Cole–Hopf inverse (`exists_envelopeNorm_invOneAddSubOne_le`, `exists_envelopeNorm_twoLogNormOneAdd_le`)**: immediate corollaries for `invOneAddSubOne` and `twoLogNormOneAdd` under uniform separation `∀ x, c₀ ≤ ‖1 + u(x)‖` (`c₀ > 0`).

**Main declarations**

- `BesselPotentialSpace.exists_envelopeNorm_compSmooth_le`: frequency-envelope bound for `compSmooth` (`σ ≥ s > 3/2`, `0 < δ < 1`).
- `BesselPotentialSpace.exists_envelopeNorm_expSubOne_le`: frequency-envelope bound for `expSubOne`.
- `BesselPotentialSpace.exists_envelopeNorm_invOneAddSubOne_le`: frequency-envelope bound for `invOneAddSubOne`.
- `BesselPotentialSpace.exists_envelopeNorm_twoLogNormOneAdd_le`: frequency-envelope bound for `twoLogNormOneAdd`.

**Literature-linked results**

- *theorem, close match* — Frequency-envelope persistence under smooth nonlinear compositions, exponential shifts, reciprocal shifts, and the global Cole–Hopf transform. (4 declarations; Tao 2001; Bony 1981; Cole 1951)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Cole 1951](https://doi.org/10.1090/qam/42889), *On a quasi-linear parabolic equation occurring in aerodynamics*


### Frequency-Envelope One-Sided Hardy Commutator Estimates

`PaperLib.Analysis.FrequencyEnvelope.EnvelopeHardy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/EnvelopeHardy.lean) · 2 public theorems · 0 definitions · 580 lines

Building on the Littlewood–Paley frequency envelopes in `PaperLib.Analysis.FrequencyEnvelope.Envelope` and the one-sided Hardy commutators in `PaperLib.Analysis.FrequencyEnvelope.Commutator`, this module proves the frequency-envelope one-sided Hardy commutator estimates on `H^{σ}(ℝ)`:

- For `σ ≥ s > 3/2` and `0 < δ < σ`, there exists `C ≥ 0` (depending on `φ`, `s`, `σ`, `δ`) such that for any `δ`-slowly varying sequence `c`, any `f ∈ H^{σ}(ℝ)` with `HasEnvelopeBound φ σ c f`, and any `g ∈ H^{s}(ℝ)`, the commutators `[P_+, f] ∂_x g` and `[P_-, f] ∂_x g` satisfy `HasEnvelopeBound φ σ c` with `‖[P_±, f] ∂_x g‖_{H_c^σ} ≤ C ‖f‖_{H_c^σ} ‖g‖_{H^s}`.

**Main declarations**

- `BesselPotentialSpace.exists_envelopeNorm_hardyPosCommCLM_derivCLM_le`, `BesselPotentialSpace.exists_envelopeNorm_hardyNegCommCLM_derivCLM_le`: envelope one-sided Hardy commutator estimates for `[P_±, f] ∂_x g`.

**Literature-linked results**

- *theorem, close match* — Frequency-envelope bounds for positive and negative Hardy projection commutators with first derivatives on Hs. (2 declarations; Tao 2001; Ky 2012; Bényi & Torres 2013)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Ky 2012](https://doi.org/10.1090/s0002-9947-2012-05727-8), *Bilinear decompositions and commutators of singular integral operators*; [Bényi & Torres 2013](https://doi.org/10.1090/s0002-9939-2013-11689-8), *Compact bilinear operators and commutators*


### Hilbert Transform, Hardy Projections, and Algebra Structure on `H^{s}`

`PaperLib.Analysis.FrequencyEnvelope.HardyAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/HardyAlgebra.lean) · 42 public theorems · 3 definitions · 531 lines

This module develops the Hilbert transform, the Hardy frequency projections `P_±`, the supercritical Sobolev algebra product `mulCLM`, Hardy spectrum closure, and the quadratic null identity `g · ℋ g = (-i) (P_+ g)^2 + i (P_- g)^2` on `H^{s}`.

**Main declarations**

- `BesselPotentialSpace.hilbertTransformCLM`, `BesselPotentialSpace.hardyPosCLM`, `BesselPotentialSpace.hardyNegCLM`: Hilbert transform and Hardy projections `P_±` on `H^{s}(ℝ)`.
- `BesselPotentialSpace.mulCLM`, `BesselPotentialSpace.derivCLM_mulCLM`: supercritical Sobolev algebra multiplication on `H^{s}(E)` (`finrank ℝ E < 2 * s`) and Leibniz rule.
- `BesselPotentialSpace.hardyNegCLM_mulCLM_hardyPosCLM`, `BesselPotentialSpace.hardyPosCLM_mulCLM_hardyNegCLM`, `BesselPotentialSpace.mulCLM_hilbertTransformCLM_eq`, `BesselPotentialSpace.hardyPosCLM_mulCLM_hilbertTransformCLM`: Hardy spectrum closure and quadratic null identity.

**Literature-linked results**

- *theorem, close match* — L2 isometry, skew-adjointness, involution H2 = -I, idempotence, orthogonality, and symbol identities for Hardy projections on Hs. (42 declarations; Coifman & Meyer 1975; Ky 2012; Taylor 2002)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Coifman & Meyer 1975](https://doi.org/10.1090/s0002-9947-1975-0380244-8), *On commutators of singular integrals and bilinear singular integrals*; [Ky 2012](https://doi.org/10.1090/s0002-9947-2012-05727-8), *Bilinear decompositions and commutators of singular integral operators*; [Taylor 2002](https://doi.org/10.1090/s0002-9939-02-06723-0), *Commutator estimates*


### Uniform Low-Pass Commutator Estimate in `L²`

`PaperLib.Analysis.FrequencyEnvelope.LowPassCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/LowPassCommutator.lean) · 1 public theorems · 1 definitions · 566 lines

Building on the Littlewood–Paley low-pass projections in `PaperLib.Analysis.FrequencyEnvelope.Envelope` and the Sobolev algebra and multiplier operators in `PaperLib.Analysis.FrequencyEnvelope.Commutator`, this module proves the scale-invariant `L²` commutator bound for `[P_{< N}, a] ∂_x w`:

- For `s > 3/2`, there exists `C ≥ 0` (depending only on the bump `φ`) such that for all `a, w ∈ H^{s}(ℝ)` and all `N : ℕ`, `‖[P_{< N}, a] ∂_x w‖_{L²} ≤ C ‖∂_x a‖_{L^∞} ‖w‖_{L²}`.

**Main declarations**

- `BesselPotentialSpace.exists_norm_lowPassCLM_commutator_derivCLM_le`: uniform-in-`N` low-pass commutator estimate `[P_{< N}, a] ∂_x w` in `L²`.

**Literature-linked results**

- *theorem, close match* — Quantitative norm bound for the low-pass frequency-cutoff commutator [P_N f, dx g] in Hs Sobolev spaces. (1 declaration; Tao 2001; Kato & Ponce 1988; Coifman & Meyer 1975)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Tao 2001](https://doi.org/10.1007/pl00005588), *Global Regularity of Wave Maps II. Small Energy in Two Dimensions*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*; [Coifman & Meyer 1975](https://doi.org/10.1090/s0002-9947-1975-0380244-8), *On commutators of singular integrals and bilinear singular integrals*


### Smooth Real-Differentiable Composition on `H^{s}(ℝ)`

`PaperLib.Analysis.FrequencyEnvelope.SmoothComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/SmoothComposition.lean) · 24 public theorems · 6 definitions · 1,365 lines

Building on `PaperLib.Analysis.FrequencyEnvelope.SobolevComposition` and the Fourier–Gagliardo equivalence `TauCeti.RealFracSobolev.gagliardoLIntegral_eq_mul_fourier`, this module develops:

1. **Real-linear conjugation and real/imaginary part operators** `complexConjRCLM`, `realPartRCLM`, `imagPartRCLM` (`H^{s}(E) →L[ℝ] H^{s}(E)`) and the **1D derivative norm lifting lemmas** `exists_bessel_of_hasWeakLineDerivOn` and `exists_bessel_of_hasDerivAt` (`H^{s}(ℝ)` from `L²` and weak/classical `∂_x` in `H^{s - 1}(ℝ)`).
2. **Global smooth real-differentiable composition `compSmooth`** (`u ↦ F ∘ u`) on `H^{s}(ℝ)` for `s > 1/2` and any smooth (`ContDiff ℝ ∞`) map `F : ℂ → ℂ` with `F 0 = 0`, proved via:
- Fourier–Gagliardo Lipschitz contraction in the base range `0 < s < 1`,
- step-`1/4` strong induction on `s ≥ 1` using the weak chain rule `∂_x (F ∘ u) = ∂_1 F(u) (Re u)_x + ∂_2 F(u) (Im u)_x` and `mulOfAbsLtCLM`,
- uniform `H^{s}(ℝ)` ball bounds `exists_norm_compSmooth_le`, compatibility with Sobolev inclusions `inclusion_compSmooth`, and preservation of real-valuedness `IsRealValued.compSmooth`.

**Main declarations**

- `BesselPotentialSpace.complexConjRCLM`, `BesselPotentialSpace.realPartRCLM`, `BesselPotentialSpace.imagPartRCLM`: continuous `ℝ`-linear conjugation, real-part, and imaginary-part operators on `H^{s}(E)`.
- `BesselPotentialSpace.complexConjRCLM_eq_self_iff_isRealValued`, `BesselPotentialSpace.isClosed_isRealValued`: fixed-point characterization and closedness of `IsRealValued` in `H^{s}(E)`.
- `BesselPotentialSpace.exists_bessel_of_hasWeakLineDerivOn`, `BesselPotentialSpace.exists_bessel_of_hasDerivAt`: `H^{s}(ℝ)` norm lifting from `L²` and `∂_x ∈ H^{s - 1}(ℝ)`.
- `BesselPotentialSpace.compSmooth`: smooth real-differentiable composition `F ∘ u` on `H^{s}(ℝ)` (`s > 1/2`).
- `BesselPotentialSpace.toZeroAtInftyCLM_compSmooth`: pointwise evaluation `(F ∘ u)(x) = F(u(x))`.
- `BesselPotentialSpace.exists_norm_compSmooth_le`: uniform `H^{s}` bound on balls `‖u‖ ≤ M`.
- `BesselPotentialSpace.IsRealValued.compSmooth`: preservation of real-valuedness.

**Literature-linked results**

- *theorem, close match* — Sobolev boundedness, continuous embedding stability, and preservation of real-valued Hs functions under smooth composition maps. (24 declarations; Bony 1981; Li 2019; Cruz-Uribe & Naibo 2016)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Tartar 2007](https://doi.org/10.1007/978-3-540-71483-5), *An Introduction to Sobolev Spaces and Interpolation Spaces*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Li 2019](https://doi.org/10.4171/rmi/1049), *On Kato–Ponce and fractional Leibniz*; [Cruz-Uribe & Naibo 2016](https://doi.org/10.57262/die/1465912605), *Kato-Ponce inequalities on weighted and variable Lebesgue spaces*


### Local Lipschitz Continuity, Spatial Chain Rule, and Tame Bounds for `compSmooth`

`PaperLib.Analysis.FrequencyEnvelope.SmoothCompositionLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/SmoothCompositionLipschitz.lean) · 4 public theorems · 1 definitions · 1,357 lines

Building on `PaperLib.Analysis.FrequencyEnvelope.SmoothComposition`, this module establishes the quantitative stability, differentiation, and higher-regularity propagation laws for smooth real-differentiable composition `BesselPotentialSpace.compSmooth` (`u ↦ F ∘ u`) on `H^{s}(ℝ)`:

1. **`exists_norm_inclusion_compSmooth_sub_le`**: local `L²(ℝ)` Lipschitz continuity under uniform `L^∞` bounds (`s > 1/2`).
2. **`exists_norm_compSmooth_sub_le`**: local `H^{s}(ℝ)` Lipschitz continuity on bounded `H^{s}(ℝ)` balls (`s > 1/2`), proved via Fourier–Gagliardo second-difference contraction (`1/2 < s < 1`) and step-`1/4` weak-chain-rule induction (`s ≥ 1`).
3. **`derivCLM_compSmooth`**: classical spatial chain rule on `H^{s}(ℝ)` (`s > 3/2`).
4. **`exists_norm_compSmooth_tame_le`**: tame higher-regularity bound `‖compSmooth hσ F hF hF0 u‖ ≤ C * ‖u‖` on `{u ∈ H^{σ}(ℝ) : ‖inclusion hsσ u‖ ≤ M}` (`σ ≥ s > 3/2`), proved via Moser–Bony tame products and 1D derivative lifting.

**Main declarations**

- `BesselPotentialSpace.exists_norm_inclusion_compSmooth_sub_le`: local `L²(ℝ)` Lipschitz bound for `compSmooth` (`s > 1/2`).
- `BesselPotentialSpace.exists_norm_compSmooth_sub_le`: local `H^{s}(ℝ)` Lipschitz bound for `compSmooth` (`s > 1/2`).
- `BesselPotentialSpace.derivCLM_compSmooth`: spatial chain rule for `compSmooth` (`s > 3/2`).
- `BesselPotentialSpace.exists_norm_compSmooth_tame_le`: tame `H^{σ}(ℝ)` bound for `compSmooth` (`σ ≥ s > 3/2`).

**Literature-linked results**

- *theorem, close match* — Local Lipschitz continuity of smooth composition on Hs, spatial chain rule dx F(u) = F'(u) dx u, and tame difference bounds. (4 declarations; Bony 1981; Li 2019; Fefferman, McCormick, Robinson & Rodrigo 2014)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Tartar 2007](https://doi.org/10.1007/978-3-540-71483-5), *An Introduction to Sobolev Spaces and Interpolation Spaces*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Li 2019](https://doi.org/10.4171/rmi/1049), *On Kato–Ponce and fractional Leibniz*; [Fefferman, McCormick, Robinson & Rodrigo 2014](https://doi.org/10.1016/j.jfa.2014.03.021), *Higher order commutator estimates and local existence for the non-resistive MHD equations and related models*


### Analytic Power Series Composition on `H^{s}(E)`

`PaperLib.Analysis.FrequencyEnvelope.SobolevComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FrequencyEnvelope/SobolevComposition.lean) · 26 public theorems · 4 definitions · 646 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and `s > dim E / 2`. Using the Banach algebra structure `BesselPotentialSpace.mulCLM`, this module constructs:

1. **Exponential composition `expSubOne hs u`** (`e^u - 1`) on `H^{s}(E)` via the absolutely convergent power series `∑_{n ≥ 0} ((n + 1)!)⁻¹ u^{n + 1}` in `H^{s}(E)`, establishing pointwise compatibility `toZeroAtInftyCLM (expSubOne u) x = exp(toZeroAtInftyCLM u x) - 1`, exact norm bounds (`‖e^u - 1‖_{H^s} ≤ ‖u‖_{H^s} e^{C ‖u‖_{H^s}}`), local `H^s` and `L²` Lipschitz continuity, tame higher-regularity bounds (`σ ≥ s`), real-valuedness preservation, Hardy positive-spectrum preservation (`P_+(e^{P_+ u} - 1) = e^{P_+ u} - 1`), and the spatial chain rule `∂_x (e^u - 1) = (1 + (e^u - 1)) ∂_x u` for `s > 3/2`.
2. **Small-ball analytic logarithm `logOneAdd hs u`** (`log(1 + u)`) on `H^{s}(E)` whenever `‖mulCLM hs‖ * ‖u‖ < 1`, satisfying `expSubOne hs (logOneAdd hs u) = u` and preserving `hardyPosCLM` (`P_+`).

**Main declarations**

- `BesselPotentialSpace.powMul`: iterated Sobolev product `u^{n + 1}` in `H^{s}(E)`.
- `BesselPotentialSpace.expSubOne`: exponential composition `e^u - 1` on `H^{s}(E)`.
- `BesselPotentialSpace.logOneAdd`: analytic power-series logarithm `log(1 + u)` on a small ball.

**Literature-linked results**

- *theorem, close match* — Norm estimates for Sobolev powers, convergence of analytic power series without constant term, and exponential/logarithmic inverse identities. (26 declarations; Bony 1981; Grafakos & Oh 2013; Bourgain & Li 2014)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Linares & Ponce 2014](https://doi.org/10.1007/978-1-4939-2181-2), *Introduction to Nonlinear Dispersive Equations*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Grafakos & Oh 2013](https://doi.org/10.1080/03605302.2013.822885), *The Kato-Ponce Inequality*; [Bourgain & Li 2014](https://doi.org/10.57262/die/1408366784), *On an endpoint Kato-Ponce inequality*


