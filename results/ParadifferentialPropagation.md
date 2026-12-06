# Paradifferential Propagation

Area `PaperLib.Analysis.ParadifferentialPropagation` of DeepMind's PaperLib: 11 modules, 254 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BonyDecomposition` | 12 | Bony's Bilinear Decomposition, Moser–Bony Tame Estimate, and Supercritical Besov Algebras |
| `DyadicModel` | 35 | Infinite-Dimensional Dyadic Sequence Realization and Paralinearization Ceiling |
| `DyadicParabolic` | 16 | Dyadic Parabolic Energy and Besov Transport–Reaction–Diffusion Estimates |
| `DyadicSchauder` | 15 | Dyadic Heat-Kernel Grönwall / Schauder Besov Smoothing and Absorption |
| `Garding` | 63 | Sharp Gårding Coercivity, Fefferman–Phong Gain, and Paradifferential Energy Forms |
| `KernelCommutator` | 14 | Dyadic Littlewood–Paley Kernel Commutators and Band-Limited Lipschitz Regularity |
| `Paraproduct` | 15 | Continuity of Bony's Paraproduct on Inhomogeneous Besov Spaces |
| `ResonantRemainder` | 7 | Continuity of Bony's Resonant Remainder and Negative-Smoothness Divergence |
| `SpectralPairing` | 16 | Spectral Minkowski Localization and Bony Paraproduct–Resonant Dyadic Blocks |
| `SymbolicCalculus` | 41 | Limited-Regularity Paradifferential Symbolic Calculus and Elliptic Bootstrap |
| `TransportCommutator` | 20 | Bahouri–Chemin–Danchin Dyadic Besov Transport Commutator Estimates |

### Bony's Bilinear Decomposition, Moser–Bony Tame Estimate, and Supercritical Besov Algebras

`PaperLib.Analysis.ParadifferentialPropagation.BonyDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/BonyDecomposition.lean) · 12 public theorems · 3 definitions · 707 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F`, `F₁`, `F₂`, `F₃` be complex Banach spaces. Combining the continuity of Bony's low-high paraproduct under `L^∞` modulation with the continuity of the near-diagonal resonant remainder for positive smoothness `s > 0`, this module proves the exact Bony decomposition `B(u, v) = T_B(u, v) + T_{B.flip}(v, u) + R_B(u, v)` on `L^∞ ∩ B^s_{p, q}`, the Moser–Bony tame linear-growth estimate, supercritical and critical continuous `L^∞` embeddings of `BesovSpace`, and Banach-algebra multiplication closure with an active `(ℝ, ℂ)` non-vacuity witness.

**Main declarations**

- `TauCeti.BesovSpace.bonyDecomp_toDistr`, `TauCeti.BesovSpace.memBesov_holderL_of_linfty`, `TauCeti.BesovSpace.bonyDecomp_eq`: distributional and `BesovSpace` Bony bilinear decomposition for `u, v ∈ L^∞ ∩ B^s_{p, q}` (`0 < s`).
- `TauCeti.BesovSpace.exists_norm_bony_tame_le`: Moser–Bony tame linear-growth estimate `‖B(u, v)‖ ≤ C * ‖B‖ * (‖u‖_{L^∞} * ‖v‖_{B^s_{p, q}} + ‖u‖_{B^s_{p, q}} * ‖v‖_{L^∞})`.
- `TauCeti.BesovSpace.toLinftyOfSupercriticalCLM`, `TauCeti.BesovSpace.bilinearCLM`, `TauCeti.BesovSpace.mulCLM`, `TauCeti.BesovSpace.exists_norm_mulCLM_le`, `TauCeti.BesovSpace.exists_ne_zero_mulCLM_real_complex`: supercritical (`s > n / p`) and critical (`s = n / p`, `q = 1`) `L^∞` embedding, bilinear pairing, Banach-algebra product, and `(ℝ, ℂ)` non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Proves Bony's decomposition into low-high paraproducts plus resonant remainder, Moser-Bony tame estimates, and supercritical Besov algebra structure. (12 declarations; Bony 1981; Kato & Ponce 1988)

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*


### Infinite-Dimensional Dyadic Sequence Realization and Paralinearization Ceiling

`PaperLib.Analysis.ParadifferentialPropagation.DyadicModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/DyadicModel.lean) · 35 public theorems · 9 definitions · 700 lines

This module constructs an infinite-dimensional dyadic sequence realization on `ℕ → ℂ` of the limited-regularity paradifferential symbolic calculus from `PaperLib.Analysis.ParadifferentialPropagation.SymbolicCalculus`, proving the sharp Bony paralinearization regularity ceiling and providing concrete negative non-tautology witnesses:

- `Microlocal.dyadicSeqScale`: infinite-dimensional dyadic extended $\ell^2$-Sobolev scale on `ℕ → ℂ` over phase space `ℕ` with gauge $\|u\|_{H^s} = (\sum_{j=0}^\infty 2^{2 s j} \|u_j\|_{\mathrm{e}}^2)^{1/2} \in [0, \infty]$.
- `Microlocal.dyadicMulOp`, `Microlocal.dyadicSymbolSubmodule`, `Microlocal.dyadicDiagAdjoint`, `Microlocal.dyadicParadiffCalculus`, and `Microlocal.hasParadiffPoissonBracket_dyadic`: bounded dyadic multiplier symbols $\Gamma^m(\mathbb{N})$, diagonal formal adjoints, and limited-regularity paradifferential calculi for every $\rho > 0$ (with Poisson-bracket refinement for $\rho > 1$).
- `Microlocal.dyadicEllipticSymbol`, `Microlocal.dyadicRoughRemainder`, `Microlocal.dyadicCeilingSolution`, and `Microlocal.exists_dyadic_paralinearization_ceiling`: rough paralinearization remainder $E_\rho : H^0 \to H^\rho$ and nonzero solution $u \in H^0$ of $T^{(m)}(p) u + E_\rho u = 0$ satisfying $u \in H^{\rho + m}$ yet $\|u\|_{H^{\theta + m}} = \infty$ for every $\theta > \rho$, together with negative non-tautology witnesses for left/right parametrices and sub-unit Poisson-bracket refinements.

**Main declarations**

- `Microlocal.dyadicSeqScale`, `Microlocal.dyadicMulOp`, `Microlocal.dyadicSymbolSubmodule`, `Microlocal.dyadicDiagAdjoint`: dyadic extended $\ell^2$-Sobolev scale, multiplier operators, order-$m$ symbol submodules, and conjugate-linear diagonal formal adjoint on `ℕ → ℂ`.
- `Microlocal.dyadicParadiffCalculus`, `Microlocal.hasParadiffPoissonBracket_dyadic`: infinite-dimensional dyadic `ParadiffCalculus` for $\rho > 0$ and Poisson-bracket refinement for $\rho > 1$.
- `Microlocal.dyadicEllipticSymbol`, `Microlocal.dyadicRoughRemainder`, `Microlocal.dyadicCeilingSolution`, `Microlocal.exists_dyadic_paralinearization_ceiling`: canonical elliptic symbol, rank-one rough paralinearization remainder, and sharp $H^{\rho + m}$ ceiling witness.
- `Microlocal.not_isLeftParametrixMod_zero_dyadicSeqScale`, `Microlocal.not_hasParadiffPoissonBracket_of_le_one`, `Microlocal.not_isRightParametrixMod_zero_dyadicSeqScale`: negative non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Instantiates the abstract paradifferential symbolic calculus on dyadic sequences and proves sharpness of Bony's paralinearization regularity ceiling. (35 declarations; Bony 1981; Beals 1977)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Beals 1977](https://doi.org/10.1215/s0012-7094-77-04402-7), *Characterization of pseudodifferential operators and applications*


### Dyadic Parabolic Energy and Besov Transport–Reaction–Diffusion Estimates

`PaperLib.Analysis.ParadifferentialPropagation.DyadicParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/DyadicParabolic.lean) · 16 public theorems · 6 definitions · 1,436 lines

This module bridges distributional linear transport–reaction–diffusion PDEs on `ℝⁿ` with the abstract dyadic parabolic Schauder engine of `DyadicSchauder` and the Bahouri–Chemin–Danchin transport commutator theorem of `TransportCommutator`:

1. **Regularized Hilbert-space Grönwall–Duhamel ODE inequality** (`TauCeti.BesovSpace.norm_le_exp_duhamel_of_re_inner_deriv_le`): differentiating the smooth regularization `√(‖w τ‖² + η²)` (`η > 0`) on `[t₁, t₂]` and sending `η → 0⁺` converts the inner-product differential inequality `Re ⟨w τ, w' τ⟩ ≤ (M - r) ‖w τ‖² + F τ ‖w τ‖` into the exact exponential Duhamel bound `‖w t‖ ≤ e^{M (t - t₁)} (e^{-r (t - t₁)} ‖w t₁‖ + ∫_{t₁}^t e^{-r (t - τ)} F τ dτ)` without dividing by `‖w τ‖` where `w τ = 0`.
2. **Continuous block evaluation, Euclidean Besov Laplacian, and annular Bernstein coercivity** (`TauCeti.BesovSpace.blockCLM`, `TauCeti.BesovSpace.euclideanBesovLaplacianCLM`, `TauCeti.BesovSpace.re_inner_block_euclideanBesovLaplacianCLM`, `TauCeti.BesovSpace.exists_annular_laplacian_block_coercivity`): Schwartz density in `B^{s + 2}_{2, 1}(ℝⁿ; ℂ)` lifts Green's `L²` identity to every dyadic block `Δ_j u`, and reverse Bernstein on dyadic annuli `j + 1 ≥ 1` yields strictly positive viscosity dissipation `dyadicHeatRate c₀ j * ‖u.block j‖²` across all `j : ℕ`.
3. **Euclidean Bony scalar action and real-drift divergence integration by parts** (`TauCeti.BesovSpace.euclideanSupercriticalToLinftyCLM`, `TauCeti.BesovSpace.euclideanBonyActionCLM`, `TauCeti.BesovSpace.exists_re_inner_real_drift_block_le`): for any real-valued supercritical drift `a : Fin n → B^{n/2 + 1}_{2, 1}(ℝⁿ; ℂ)`, distributional integration by parts on `‖Δ_j u‖²` bounds `Re ⟨Δ_j u, a · ∇ Δ_j u⟩_{L²}` by `C_div (∑_i ‖∂_i a_i‖_{B^{n/2}_{2, 1}}) ‖Δ_j u‖_{L²}²`, while `euclideanBonyActionCLM` splits `Δ_j (a · ∇ u)` into `a · ∇ Δ_j u + euclideanTransportCommutatorBlock`.
4. **Distributional parabolic Besov PDE Duhamel and short-window Schauder energy theorems** (`TauCeti.BesovSpace.IsParabolicBesovSolutionOn`, `TauCeti.BesovSpace.parabolic_besov_pde_block_duhamel`, `TauCeti.BesovSpace.parabolic_besov_pde_energy`, `TauCeti.BesovSpace.exists_nontrivial_isParabolicBesovSolutionOn_1D`): derives the blockwise exponential Duhamel estimate and closed short-window `L^∞_t B^s_{2, 1} ∩ L¹_t B^{s + 2}_{2, 1}` Schauder energy bound directly from the genuine distributional PDE on `[t₁, t₂]`, verified by an active 1D solution witness with simultaneously nonzero drift gradient, paraproduct potential, and high-frequency solution.

**Main declarations**

- `TauCeti.BesovSpace.norm_le_exp_duhamel_of_re_inner_deriv_le`
- `TauCeti.BesovSpace.blockCLM`, `TauCeti.BesovSpace.euclideanBesovLaplacianCLM`, `TauCeti.BesovSpace.re_inner_block_euclideanBesovLaplacianCLM`, `TauCeti.BesovSpace.exists_annular_laplacian_block_coercivity`
- `TauCeti.BesovSpace.euclideanSupercriticalToLinftyCLM`, `TauCeti.BesovSpace.euclideanBonyActionCLM`, `TauCeti.BesovSpace.block_sum_euclideanBonyActionCLM_eq`, `TauCeti.BesovSpace.exists_re_inner_real_drift_block_le`
- `TauCeti.BesovSpace.IsParabolicBesovSolutionOn`, `TauCeti.BesovSpace.parabolic_besov_pde_block_duhamel`, `TauCeti.BesovSpace.parabolic_besov_pde_energy`, `TauCeti.BesovSpace.exists_nontrivial_isParabolicBesovSolutionOn_1D`

**Literature-linked results**

- *theorem, close match* — Proves regularized Hilbert-space Gronwall-Duhamel inequalities and inhomogeneous Besov a priori estimates for transport-reaction-diffusion PDEs. (16 declarations; Bahouri, Chemin & Danchin 2011; Bony 1981; DiPerna & Lions 1989)

**Sources**: [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


### Dyadic Heat-Kernel Grönwall / Schauder Besov Smoothing and Absorption

`PaperLib.Analysis.ParadifferentialPropagation.DyadicSchauder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/DyadicSchauder.lean) · 15 public theorems · 2 definitions · 483 lines

Flags: 1 formalization caveat

Abstract dyadic heat-kernel Duhamel–Grönwall smoothing estimate and small-perturbation absorption inequalities on inhomogeneous Besov scales `L^∞_t B^s_{p, 1} ∩ L^1_t B^{s + 2}_{p, 1}`.

**Main declarations**

- `TauCeti.BesovSpace.dyadicHeatRate`, `TauCeti.BesovSpace.dyadicHeatRate_def`, `TauCeti.BesovSpace.dyadicHeatRate_zero`, `TauCeti.BesovSpace.dyadicHeatRate_succ`, `TauCeti.BesovSpace.dyadicHeatRate_nonneg`: dyadic parabolic dissipation rate and `@[simp]` API.
- `TauCeti.BesovSpace.schauderDyadicConstant`, `TauCeti.BesovSpace.schauderDyadicConstant_def`, `TauCeti.BesovSpace.schauderDyadicConstant_pos`, `TauCeti.BesovSpace.schauderDyadicConstant_nonneg`: explicit Schauder smoothing constant.
- `TauCeti.BesovSpace.schauder_dyadic_smoothing`, `TauCeti.BesovSpace.schauder_dyadic_smoothing_absorption`, `TauCeti.BesovSpace.schauder_dyadic_smoothing_absorption_half`: dyadic Schauder smoothing and absorption inequalities.
- `TauCeti.BesovSpace.exists_pos_schauder_dyadic_smoothing_witness`, `TauCeti.BesovSpace.not_uniform_smoothing_without_dissipation`: active witness and `c = 0` sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves abstract dyadic heat-kernel Duhamel-Gronwall smoothing estimates and small-perturbation absorption inequalities on Besov scales. (15 declarations; Bahouri, Chemin & Danchin 2011; Ladyzhenskaya, Solonnikov & Ural'tseva 1968)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Krylov 1996](https://doi.org/10.1090/gsm/012), *Lectures on Elliptic and Parabolic Equations in Hölder Spaces*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Ladyzhenskaya, Solonnikov & Ural'tseva 1968](https://doi.org/10.1090/mmono/023), *Linear and Quasi-linear Equations of Parabolic Type*


### Sharp Gårding Coercivity, Fefferman–Phong Gain, and Paradifferential Energy Forms

`PaperLib.Analysis.ParadifferentialPropagation.Garding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/Garding.lean) · 63 public theorems · 10 definitions · 1,026 lines

Log-convex Sobolev Hilbert scales, Gårding lower bounds with fractional or integer gain (Lax–Nirenberg sharp Gårding at $\sigma = 1$ and Fefferman–Phong at $\sigma = 2$), Friedrichs sum-of-squares positivity, strict elliptic Gårding coercivity via log-convex interpolation, shifted Lax–Milgram stability, dyadic Hilbert realizations on `lp (fun _ : ℕ ↦ ℂ) 2`, and symmetrized Duhamel–Grönwall energy bounds for skew-principal evolution equations.

**Main declarations**

- `Microlocal.SobolevEnergyScale`, `Microlocal.HasGardingLowerBoundWith`, `Microlocal.HasGardingLowerBound`, `Microlocal.HasSharpGarding`, `Microlocal.HasFeffermanPhong`.
- `Microlocal.re_inner_ge_sum_sq_sub_of_remainder`, `Microlocal.SobolevEnergyScale.exists_strict_elliptic_garding_coercivity`, `Microlocal.shiftedOp`, `Microlocal.norm_embed_le_shiftedOp`, `Microlocal.injective_shiftedOp`.
- `Microlocal.dyadicEmbed`, `Microlocal.dyadicSobolevSeminorm`, `Microlocal.dyadicEnergyScale`, `Microlocal.dyadicMultiplierOp`, `Microlocal.hasGardingLowerBound_dyadicMultiplierOp`, `Microlocal.not_hasGardingLowerBound_neg_dyadicPow`, `Microlocal.not_hasGardingLowerBoundWith_neg_dyadicPow`, `Microlocal.not_hasSharpGarding_neg_dyadicPow`.
- `Microlocal.norm_sq_le_duhamel_of_skew_evolution_within`, `Microlocal.norm_sq_le_gronwall_of_skew_evolution_within`, `Microlocal.norm_sq_le_duhamel_of_skew_evolution`, `Microlocal.norm_sq_le_gronwall_of_skew_evolution`.

**Literature-linked results**

- *theorem, close match* — Proves log-convex interpolation coercivity, shifted Lax-Milgram stability, Friedrichs sum-of-squares positivity, and Duhamel-Gronwall skew-energy bounds. (63 declarations; Gårding 1953; Lax & Nirenberg 1966; Fefferman & Phong 1978)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Gårding 1953](https://doi.org/10.7146/math.scand.a-10364), *Dirichlet's problem for linear elliptic partial differential equations*; [Lax & Nirenberg 1966](https://doi.org/10.1002/cpa.3160190409), *On stability for difference schemes; a sharp form of Gårding's inequality*; [Fefferman & Phong 1978](https://doi.org/10.1073/pnas.75.10.4673), *On positivity of pseudo-differential operators*


### Dyadic Littlewood–Paley Kernel Commutators and Band-Limited Lipschitz Regularity

`PaperLib.Analysis.ParadifferentialPropagation.KernelCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/KernelCommutator.lean) · 14 public theorems · 3 definitions · 1,106 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F` be a complex Banach space. This module develops the kernel-level commutator and frequency-cutoff regularity infrastructure underlying paradifferential transport commutator estimates on inhomogeneous Besov spaces `TauCeti.BesovSpace`:

1. **Dyadic Littlewood–Paley kernel commutator bound (`[Δ_j, g] f`)**: for any bounded Lipschitz multiplier `g : E → ℂ` with Lipschitz constant `M ≥ 0` and any `f ∈ L^p(E; F)` (`1 ≤ p ≤ ∞`), the commutator `Δ_j (g · f) - g · Δ_j f` is represented by an `L^p(E; F)` function with norm bounded by `(∫ y, ‖y‖ * ‖𝓕⁻ ψ_j(y)‖) * M * ‖f‖_p`, and uniformly by `C_φ * 2^{-j} * M * ‖f‖_p` via first-moment kernel scaling of `𝓕⁻ ψ_j` and Young's convolution inequality.
2. **Constant-multiplier vanishing and active `(ℝ, ℂ)` witness**: `[Δ_j, c] f = 0` for constant multipliers `c`, whereas frequency-shifting a low-pass Schwartz function by an oscillatory bounded Lipschitz multiplier produces a nonzero commutator `[Δ_0, g] f ≠ 0` for every `1 ≤ p ≤ ∞` and every bump `φ : ContDiffBump (0 : ℝ)`.
3. **Scale-invariant band-limited Lipschitz regularity and high-pass reverse Bernstein**: any `h ∈ L^∞(E; ℂ)` with spectrum in `closedBall 0 R` (`R > 0`) and distributional partial derivatives `∂_{b m} h ∈ L^∞(E; ℂ)` admits a Lipschitz representative with constant independent of `R`; subtracting the zeroth Littlewood–Paley block `truncation ... 1 a` yields the high-pass reverse Bernstein estimate `‖a - Δ_0 a‖_{B^{σ + 1}_{p, 1}} ≤ C * ∑ k, ‖∂_{b k} a‖_{B^σ_{p, 1}}`.

**Main declarations**

- `TauCeti.BesovSpace.exists_littlewoodPaleyBlock_commutator_exact_le`, `TauCeti.BesovSpace.exists_littlewoodPaleyBlock_commutator_le`: exact-constant and uniform dyadic `L^p` commutator bounds for `[Δ_j, g] f` against bounded Lipschitz multipliers.
- `TauCeti.BesovSpace.littlewoodPaleyBlock_commutator_const_eq_zero`: vanishing of `[Δ_j, c] f` for constant multipliers `c`.
- `TauCeti.BesovSpace.exists_ne_zero_littlewoodPaleyBlock_commutator_real_complex`: active non-vacuity witness for `[Δ_0, g] f ≠ 0` on `(ℝ, ℂ)` for every `1 ≤ p ≤ ∞`.
- `TauCeti.BesovSpace.exists_lipschitz_rep_of_isVanishingOn_fourier`: scale-invariant Lipschitz representative for band-limited `L^∞` functions controlled by their `L^∞` gradient.
- `TauCeti.BesovSpace.exists_norm_sub_truncation_one_le`: high-pass reverse Bernstein bound controlling `‖a - Δ_0 a‖_{B^{σ + 1}_{p, 1}}` by `∑ k, ‖∂_{b k} a‖_{B^σ_{p, 1}}`.

**Literature-linked results**

- *theorem, close match* — Proves kernel-level dyadic Littlewood-Paley commutator [Delta_j, g] bounds, band-limited Lipschitz regularity, and high-pass reverse Bernstein estimates. (14 declarations; Bahouri, Chemin & Danchin 2011; Bony 1981; Kato & Ponce 1988)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Kato & Ponce 1988](https://doi.org/10.1002/cpa.3160410704), *Commutator estimates and the euler and navier‐stokes equations*


### Continuity of Bony's Paraproduct on Inhomogeneous Besov Spaces

`PaperLib.Analysis.ParadifferentialPropagation.Paraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/Paraproduct.lean) · 15 public theorems · 4 definitions · 868 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F`, `F₁`, `F₂`, `F₃` be complex Banach spaces. Building on the annular spectral localization of Bony paraproduct blocks from `PaperLib.Analysis.ParadifferentialPropagation.SpectralPairing`, this module constructs the canonical embedding `MeasureTheory.Lp.toBesovSpaceCLM` of `Lᵖ(E; F)` into `B^0_{p, ∞}(E; F)`, proves annular dyadic synthesis on `TauCeti.BesovSpace`, and bundles Bony's low-high paraproduct as a continuous `ℂ`-bilinear operator both under `L^∞` modulation across all smoothness orders `s ∈ ℝ` (`TauCeti.BesovSpace.paraproductLinftyCLM`) and under negative-smoothness Besov modulation `t < 0` (`TauCeti.BesovSpace.paraproductNegCLM`).

**Main declarations**

- `MeasureTheory.Lp.toBesovSpaceCLM`, `MeasureTheory.Lp.exists_norm_toBesovSpaceCLM_le`: continuous linear embedding `L^p(E; F) →L[ℂ] B^0_{p, ∞}(E; F)` with `φ`-only operator norm bound.
- `TauCeti.BesovSpace.paraproductLinftyCLM`, `TauCeti.BesovSpace.tendsto_sum_paraproductBlock_linfty`, `TauCeti.BesovSpace.exists_norm_paraproductLinftyCLM_le`: continuity, distributional series convergence, and uniform norm bound for Bony's paraproduct with `L^∞` modulation across all `s ∈ ℝ` and `1 ≤ p, q ≤ ∞`.
- `TauCeti.BesovSpace.paraproductNegCLM`, `TauCeti.BesovSpace.tendsto_sum_paraproductBlock_neg`, `TauCeti.BesovSpace.exists_norm_paraproductNegCLM_le`: continuity, distributional series convergence, and uniform norm bound for Bony's paraproduct with `B^t_{p₁, q₁}` modulation (`t < 0`).

**Literature-linked results**

- *theorem, close match* — Proves annular dyadic summability and Besov continuity of Bony's low-high paraproduct in both positive and negative smoothness regimes. (15 declarations; Bony 1981; Bahouri, Chemin & Danchin 2011)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Continuity of Bony's Resonant Remainder and Negative-Smoothness Divergence

`PaperLib.Analysis.ParadifferentialPropagation.ResonantRemainder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/ResonantRemainder.lean) · 7 public theorems · 2 definitions · 745 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F₁`, `F₂`, `F₃` be complex Banach spaces. Using the ball spectral localization of near-diagonal resonant blocks, this module proves continuity and absolute `Lᵖ` summability of Bony's resonant remainder `R_B(u, v)` for positive total smoothness `0 < s₁ + s₂` (`TauCeti.BesovSpace.resonantRemainderCLM`) as well as at the critical zero-sum endpoint `s₁ + s₂ = 0`, `q₁⁻¹ + q₂⁻¹ = 1` into `B^0_{p, ∞}` (`TauCeti.BesovSpace.resonantRemainderZeroCLM`), and establishes sharpness for `s₁ + s₂ < 0` on `(ℝ, ℂ)` via modulated Schwartz wavepackets whose zero-frequency integral diverges.

**Main declarations**

- `TauCeti.BesovSpace.resonantRemainderCLM`, `TauCeti.BesovSpace.summable_norm_resonantBlock`, `TauCeti.BesovSpace.tendsto_sum_resonantBlock`, `TauCeti.BesovSpace.exists_norm_resonantRemainderCLM_le`: continuity, absolute `Lᵖ` summability, distributional convergence, and uniform norm bound for `0 < s₁ + s₂`.
- `TauCeti.BesovSpace.resonantRemainderZeroCLM`, `TauCeti.BesovSpace.summable_norm_resonantBlock_of_add_eq_zero`, `TauCeti.BesovSpace.exists_norm_resonantRemainderZeroCLM_le`: critical `s₁ + s₂ = 0`, `q₁⁻¹ + q₂⁻¹ = 1` continuity into `B^0_{p, ∞}(E; F₃)`.
- `TauCeti.BesovSpace.exists_schwartz_seq_besov_bdd_tendsto_integral_mul_atTop`: sharpness witness on `(ℝ, ℂ)` for `s₁ + s₂ < 0`.

**Literature-linked results**

- *theorem, close match* — Proves absolute L^p summability and Besov continuity of Bony's resonant remainder for s_1 + s_2 > 0 plus divergence witnesses at nonpositive sum. (7 declarations; Bony 1981; Bahouri, Chemin & Danchin 2011)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Spectral Minkowski Localization and Bony Paraproduct–Resonant Dyadic Blocks

`PaperLib.Analysis.ParadifferentialPropagation.SpectralPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/SpectralPairing.lean) · 16 public theorems · 3 definitions · 838 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F₁`, `F₂`, `F₃` be complex Banach spaces. This module proves spectral Minkowski localization for Hölder-paired band-limited and annular-limited `Lᵖ` functions in `𝓢'(E, F₃)`, defines the canonical dyadic separation offset `ContDiffBump.bonyOffset` (`M_φ ≥ 2`), introduces Bony's paraproduct blocks `MeasureTheory.Lp.paraproductBlock` and near-diagonal resonant blocks `MeasureTheory.Lp.resonantBlock`, establishes the exact finite partial-sum Bony telescoping identity, and derives the annular/ball Fourier support bounds for each block family.

**Main declarations**

- `TemperedDistribution.isVanishingOn_fourier_holderL_closedBall_compl`, `TemperedDistribution.isVanishingOn_fourier_holderL_ball`, `TemperedDistribution.isVanishingOn_fourier_holderL_annulus`: spectral Minkowski localization of Hölder-paired band-limited and annular-limited `Lᵖ` functions.
- `ContDiffBump.bonyOffset`, `ContDiffBump.two_le_bonyOffset`, `ContDiffBump.two_pow_sub_bonyOffset_mul_rOut_le`: canonical separation offset `M_φ ≥ 2` and dyadic radius separation inequality.
- `MeasureTheory.Lp.paraproductBlock`, `MeasureTheory.Lp.resonantBlock`, `MeasureTheory.Lp.sum_holderL_eq_paraproduct_add_resonant`: paraproduct and resonant block operators on dyadic `Lᵖ` sequences and exact finite partial-sum telescoping identity.
- `TemperedDistribution.isVanishingOn_fourier_paraproductBlock`, `TemperedDistribution.isVanishingOn_fourier_resonantBlock`: annular spectral localization of paraproduct blocks and ball spectral localization of resonant blocks.

**Literature-linked results**

- *theorem, close match* — Proves spectral Minkowski localization in tempered distributions establishing ball and annular Fourier support containment for Bony blocks. (16 declarations; Bony 1981; Bahouri, Chemin & Danchin 2011)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Limited-Regularity Paradifferential Symbolic Calculus and Elliptic Bootstrap

`PaperLib.Analysis.ParadifferentialPropagation.SymbolicCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/SymbolicCalculus.lean) · 41 public theorems · 10 definitions · 731 lines

This module formalizes Bony's limited-regularity paradifferential symbolic calculus on extended-norm microlocal Sobolev scales, order-filtered bounded operator algebras, Poisson-bracket commutator refinements, self-adjoint operator splittings, and paradifferential elliptic parametrix inversion with arbitrary-order iterated bootstrap:

- `Microlocal.ExtendedSobolevScale`: extended-norm microlocal Sobolev scales $\|u\|_{H^s} \in [0, \infty]$ and wavefront sets $\mathrm{WF}^s(u) \subseteq \mathcal{P}$ on a complex module `Dist`, together with global Sobolev membership `MemExtendedSobolev`, Sobolev submodules `sobolevSubmodule`, and analytic-order operator submodules `boundedOpSubmodule` ($\mathcal{L}^\mu(\mathcal{D})$).
- `Microlocal.ParadiffCalculus` and `Microlocal.HasParadiffPoissonBracket`: limited-regularity ($\rho > 0$, $\rho_1 = \min(1, \rho)$) paradifferential symbolic calculi $(\Gamma^m_\rho, T^{(m)}, (\cdot)^*, \mathrm{ess\,supp})$, order-filtration composition laws, commutator gain, Poisson-bracket subprincipal commutator refinement for $\rho > 1$, and self-adjoint or skew-adjoint splittings (`symmetrizeOp`, `skewPartOp`).
- `Microlocal.IsLeftParametrixMod` and `Microlocal.IsRightParametrixMod`: paradifferential elliptic parametrix regularity, single-step $\theta$-gain bounds ($\theta \le \sigma$), arbitrary $t \ge 0$ iterated elliptic bootstrap ($\sigma > 0$), and microlocal elliptic cutoff regularity.

**Main declarations**

- `Microlocal.ExtendedSobolevScale`, `Microlocal.ExtendedSobolevScale.MemExtendedSobolev`, `Microlocal.ExtendedSobolevScale.sobolevSubmodule`, `Microlocal.ExtendedSobolevScale.boundedOpSubmodule`: extended-norm microlocal Sobolev scales and order-filtered operator algebras $\mathcal{L}^\mu(\mathcal{D})$.
- `Microlocal.ParadiffCalculus`, `Microlocal.HasParadiffPoissonBracket`, `Microlocal.ParadiffCalculus.symmetrizeOp`, `Microlocal.ParadiffCalculus.skewPartOp`: paradifferential symbolic calculus of regularity $\rho > 0$, Poisson-bracket refinement, and self-adjoint splitting.
- `Microlocal.IsLeftParametrixMod`, `Microlocal.IsRightParametrixMod`, `Microlocal.IsLeftParametrixMod.elliptic_bound_single_step`, `Microlocal.IsLeftParametrixMod.elliptic_bootstrap`: paradifferential elliptic parametrix bounds and iterated arbitrary-gain bootstrap.

**Literature-linked results**

- *theorem, close match* — Proves limited-regularity composition and Poisson-bracket commutator formulas, self-adjoint splittings, and arbitrary-order iterated elliptic parametrix bootstrap. (41 declarations; Bony 1981; Taylor 1991; Beals 1977)

**Sources**: [Hörmander 2007](https://doi.org/10.1007/978-3-540-49938-1), *The Analysis of Linear Partial Differential Operators III*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7049-7), *Partial Differential Equations III*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Beals 1977](https://doi.org/10.1215/s0012-7094-77-04402-7), *Characterization of pseudodifferential operators and applications*


### Bahouri–Chemin–Danchin Dyadic Besov Transport Commutator Estimates

`PaperLib.Analysis.ParadifferentialPropagation.TransportCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ParadifferentialPropagation/TransportCommutator.lean) · 20 public theorems · 4 definitions · 1,282 lines

Let `E` be a finite-dimensional real inner product space equipped with Lebesgue measure and let `F` be a complex Banach space. Building on the dyadic Littlewood–Paley kernel commutator bounds, band-limited Lipschitz regularity, and high-pass reverse Bernstein estimates in `PaperLib.Analysis.ParadifferentialPropagation.KernelCommutator`, this module constructs Bony's scalar action and dyadic transport commutator operators on inhomogeneous Besov spaces `TauCeti.BesovSpace` and proves the sharp gradient-controlled weighted-`ℓ¹` commutator estimates.

**Main declarations**

- `TauCeti.BesovSpace.bonyActionCLM`, `TauCeti.BesovSpace.bonyActionCLM_apply`: Bony scalar action `B^{n/p + 1}_{p, 1}(E; ℂ) × B^{s - 1}_{p, 1}(E; F) → B^{s - 1}_{p, 1}(E; F)`.
- `TauCeti.BesovSpace.commutatorBlock`, `TauCeti.BesovSpace.commutatorBlock_def`, `TauCeti.BesovSpace.commutatorBlock_add_left`, `TauCeti.BesovSpace.commutatorBlock_add_right`: dyadic scalar commutator block `[Δ_j, a] v ∈ Lᵖ(E; F)` and its algebraic `@[simp]` API.
- `TauCeti.BesovSpace.transportCommutatorBlock`, `TauCeti.BesovSpace.transportCommutatorBlock_def`, `TauCeti.BesovSpace.euclideanTransportCommutatorBlock`, `TauCeti.BesovSpace.euclideanTransportCommutatorBlock_def`: dyadic transport commutator blocks on general inner product spaces and Euclidean `B^s_{2, 1}(ℝⁿ; ℂ)`.
- `TauCeti.BesovSpace.exists_tsum_commutatorBlock_le`, `TauCeti.BesovSpace.exists_tsum_transportCommutatorBlock_le`, `TauCeti.BesovSpace.exists_tsum_euclideanTransportCommutatorBlock_le`: gradient-controlled Bahouri–Chemin–Danchin weighted-`ℓ¹` commutator estimates.
- `TauCeti.BesovSpace.exists_ne_zero_transportCommutatorBlock_real_complex`: active non-vacuity witness on `(ℝ, ℂ)`.

**Literature-linked results**

- *theorem, close match* — Proves Bahouri-Chemin-Danchin inhomogeneous Besov transport commutator bounds coupling gradient loss to supercritical velocity regularity. (20 declarations; Bahouri, Chemin & Danchin 2011; Bony 1981; DiPerna & Lions 1989)

**Sources**: [Triebel 1983](https://doi.org/10.1007/978-3-0346-0416-1), *Theory of Function Spaces*; [Taylor 1991](https://doi.org/10.1007/978-1-4612-0431-2), *Pseudodifferential Operators and Nonlinear PDE*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Bony 1981](https://doi.org/10.24033/asens.1404), *Calcul symbolique et propagation des singularités pour les équations aux dérivées partielles non linéaires*; [DiPerna & Lions 1989](https://doi.org/10.1007/bf01393835), *Ordinary differential equations, transport theory and Sobolev spaces*


