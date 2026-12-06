# Retarded Layer Potential

Area `PaperLib.Analysis.RetardedLayerPotential` of DeepMind's PaperLib: 9 modules, 93 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 14 | Regular Exterior Domains, Euclidean Balls, and Weakly Singular Newtonian Integrals in `ℝ³` |
| `Defs` | 39 | Regular Exterior Domains and Retarded and Helmholtz Single-Layer Potentials in `ℝ³` |
| `ExteriorHelmholtzRellich` | 3 | Rellich's Lemma for Exterior Helmholtz Solutions in `ℝ³` |
| `ExteriorSommerfeldFlux` | 3 | Exterior Helmholtz Energy, Flux Cancellation, and Sommerfeld Energy Decay in `ℝ³` |
| `KirchhoffRepresentation` | 10 | Kirchhoff Retarded Single-Layer Representation and Time-Frequency Bridge in `ℝ³` |
| `LayerPotentialContinuity` | 3 | Global Continuity and Uniqueness-to-Representation Reduction for Helmholtz Potentials |
| `OutgoingWaves` | 12 | Outgoing Spherical Waves and Outgoing Helmholtz Single-Layer Potentials in `ℝ³` |
| `Sharpness` | 5 | Hypothesis-Sharpness Counterexamples for Retarded and Helmholtz Layer Potentials in `ℝ³` |
| `SphericalWave` | 4 | Archimedes' Hat-Box Formula and Exact Spherical Retarded Single-Layer Potentials in `ℝ³` |

### Regular Exterior Domains, Euclidean Balls, and Weakly Singular Newtonian Integrals in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/Basic.lean) · 14 public theorems · 3 definitions · 491 lines

Standard Lean axioms geometric and potential-theoretic foundations for three-dimensional Lipschitz, `C²`, and `C^∞` exterior domains, Euclidean ball benchmarks, positive finite two-dimensional Hausdorff boundary area, and weak singularity integrability and strict positivity of Newtonian single-layer boundary integrals.

**Main declarations**

- `Set.IsContDiffDomain.isLipschitzDomain`: smooth-to-Lipschitz domain inclusion (`1 ≤ n`).
- `TauCeti.isContDiffDomain_ball_three`, `TauCeti.isContDiffDomain_two_ball_three`, `TauCeti.isLipschitzDomain_ball_three`, `TauCeti.isPathConnected_compl_closedBall_three`, `TauCeti.isConnected_compl_closure_ball_three`, `TauCeti.euclideanHausdorffMeasure_frontier_ball_three`: smooth/Lipschitz regularity, exterior connectedness, and `4 * π * a ^ 2` surface area of Euclidean balls in `ℝ³`.
- `TauCeti.euclideanHausdorffMeasure_frontier_pos_and_lt_top`: positive finite `μHE[2]` boundary area on nonempty bounded Lipschitz domains in `ℝ³`.
- `TauCeti.integrableOn_inv_norm_closedBall_fin_two`, `TauCeti.setIntegral_inv_norm_closedBall_fin_two`, `TauCeti.integral_inv_norm_closedBall_fin_two_le`, `TauCeti.euclideanHausdorffMeasure_two_singleton`, `TauCeti.integrableOn_newtonianKernel_frontier`, `TauCeti.newtonianBoundaryIntegral_frontier_pos`: polar `L¹` integrability and exact `2 * π * r` evaluation for `‖y‖⁻¹` on two-dimensional closed balls, singleton nullity of `μHE[2]` in `ℝ³`, and `L¹(frontier D, μHE[2])` integrability and strict positivity of `newtonianBoundaryIntegral` across `ℝ³` (both on and off `frontier D`).

**Literature-linked results**

- *theorem, close match* — Positive finite 2D Hausdorff boundary measure, Euclidean ball area formulas, and weak singularity integrability of Newtonian boundary kernels in R3. (14 declarations; Bamberger, Ha Duong & Nédélec 1986; Yang, Zhang & Zhang 2018)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Yang, Zhang & Zhang 2018](https://doi.org/10.1016/j.jde.2018.07.033), *Uniqueness in inverse acoustic and electromagnetic scattering by penetrable obstacles with embedded objects*


### Regular Exterior Domains and Retarded and Helmholtz Single-Layer Potentials in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/Defs.lean) · 39 public theorems · 11 definitions · 489 lines

Foundational carriers, differential operators, boundary integral potentials, and radiation conditions for three-dimensional time-domain acoustic and frequency-domain Helmholtz exterior scattering on Lipschitz, `C²`, and `C^∞` domains.

**Main declarations**

- `Set.IsContDiffDomain`: open subsets whose frontier admits local tangent `C^n` epigraph boundary charts in rigid coordinates (`n = 2` for `C²` domains, `n = ∞` for smooth domains), complementing `Set.IsLipschitzDomain`.
- `TauCeti.newtonianBoundaryIntegral`: weakly singular Newtonian single-layer integral `∫ y in S, (4 * π * ‖x - y‖)⁻¹ ∂μHE[2]` on `ℝ³`.
- `TauCeti.acousticWaveOp`, `TauCeti.SatisfiesClassicalWaveEq`: three-dimensional acoustic wave operator `c⁻¹ ^ 2 * ∂_{tt} u - Δ_x u` and classical `C²` wave equation predicate.
- `TauCeti.retardedSingleLayerPotential`, `TauCeti.SolvesRetardedSingleLayerBIE`, `TauCeti.IsCausalExteriorWaveSolution`: Kirchhoff retarded single-layer potential on `frontier D`, retarded boundary integral equation, and causal classical exterior Dirichlet wave solution with finite local `L²` energy up to `frontier D`.
- `TauCeti.outgoingHelmholtzKernel`, `TauCeti.helmholtzSingleLayerOn`, `TauCeti.helmholtzSingleLayerPotential`, `TauCeti.SatisfiesOutgoingSommerfeld`: outgoing 3D Helmholtz fundamental solution `exp (-i (ξ / c) ‖x - y‖) / (4 * π * ‖x - y‖)`, Helmholtz single-layer potential, and outgoing Sommerfeld radiation condition.

**Literature-linked results**

- *theorem, close match* — Basic symmetry, time-translation, linearity, and boundary domain properties of causal retarded and Helmholtz single-layer potentials. (39 declarations; Bamberger, Ha Duong & Nédélec 1986; Bamberger, Ha Duong & Nédélec 1986)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080139), *Formulation variationnelle pour le calcul de la diffraction d'une onde acoustique par une surface rigide*


### Rellich's Lemma for Exterior Helmholtz Solutions in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.ExteriorHelmholtzRellich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/ExteriorHelmholtzRellich.lean) · 3 public theorems · 1 definitions · 1,014 lines

Spherical-harmonic mode ODE reduction, radial ODE decay uniqueness, and Rellich's exterior uniqueness theorem for classical `C²` solutions of the homogeneous Helmholtz equation `Δ w + k² w = 0` on `{x : EuclideanSpace ℝ (Fin 3) | R₀ < ‖x‖}` satisfying the `L²`-sphere decay condition `r² ∫_{S²} ‖w(r θ)‖² dσ(θ) → 0` as `r → ∞`, under standard Lean axioms.

**Main declarations**

- `RetardedLayerPotential.sphericalHarmonicMode_ode`: projecting a real `C²` exterior Helmholtz solution `Δ u + k² u = 0` on `{x | R₀ < ‖x‖}` against any degree-`n` harmonic polynomial `p ∈ MvPolynomial.harmonicSubmodule (Fin 3) ℝ n` yields a `C²` radial mode function `a : ℝ → ℝ` on `(R₀, ∞)` solving `a'' + (2 / r) a' + (k² - n (n + 1) / r²) a = 0`.
- `RetardedLayerPotential.eq_zero_of_radial_spherical_ode_decay`: if `a ∈ C²((R₀, ∞))` solves `a'' + (2 / r) a' + (k² - N / r²) a = 0` with `k ≠ 0`, `N ≥ 0`, `R₀ ≥ 0`, and `r a(r) → 0` as `r → ∞`, then `a(r) = 0` for all `r > R₀`.
- `RetardedLayerPotential.eq_zero_of_ball_compl_helmholtz_of_tendsto_sphere_l2`: Rellich's theorem on `{x : EuclideanSpace ℝ (Fin 3) | R₀ < ‖x‖}`: every `C²` complex solution of `Δ w + k² w = 0` with `k ≠ 0` and `r² ∫_{S²} ‖w(r θ)‖² dσ(θ) → 0` vanishes identically on `{x | R₀ < ‖x‖}`.

**Literature-linked results**

- *theorem, close match* — Spherical-harmonic mode ODE reduction and Rellich's exterior L2 uniqueness lemma for homogeneous Helmholtz solutions in R3. (3 declarations; Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015; Yang, Zhang & Zhang 2018)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Colton & Kress 2013](https://doi.org/10.1137/1.9781611973167), *Integral Equation Methods in Scattering Theory*; [Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015](https://doi.org/10.1016/j.crma.2015.10.015), *A Rellich type theorem for the Helmholtz equation in a conical domain*; [Yang, Zhang & Zhang 2018](https://doi.org/10.1016/j.jde.2018.07.033), *Uniqueness in inverse acoustic and electromagnetic scattering by penetrable obstacles with embedded objects*


### Exterior Helmholtz Energy, Flux Cancellation, and Sommerfeld Energy Decay in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.ExteriorSommerfeldFlux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/ExteriorSommerfeldFlux.lean) · 3 public theorems · 4 definitions · 1,260 lines

Boundary-vanishing `H¹` gradient integrability, zero radial radiation flux on exterior spheres, and quadratic `L²` sphere decay (Rellich's theorem) for exterior solutions of the homogeneous three-dimensional Helmholtz equation under standard Lean axioms.

**Main declarations**

- `RetardedLayerPotential.integrableOn_sq_norm_gradient_of_exteriorHelmholtz`: local `L²` gradient integrability up to the boundary on `(ball 0 R \ closure D) ∩ {x | w x ≠ 0}` for exterior `C²` Helmholtz solutions vanishing on `frontier D`.
- `RetardedLayerPotential.integral_sphere_radiationFlux_eq_zero`: vanishing of the radial radiation flux integral `∫ θ, (u₁ ⟪θ, ∇ u₂⟫ - u₂ ⟪θ, ∇ u₁⟫) ∂toSphere` on every enclosing sphere `r > R₀`.
- `RetardedLayerPotential.tendsto_sq_mul_integral_sphere_norm_sq_of_exteriorHelmholtz_sommerfeld`: `r ^ 2 * ∫ θ, ‖w (r • θ)‖ ^ 2 → 0` as `r → ∞` for exterior `C²` Helmholtz solutions satisfying `SatisfiesOutgoingSommerfeld`.

**Literature-linked results**

- *theorem, close match* — Boundary-vanishing H1 gradient integrability, zero radial radiation flux, and quadratic L2 sphere decay for exterior Sommerfeld Helmholtz solutions. (3 declarations; Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015; Yang, Zhang & Zhang 2018)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Colton & Kress 2013](https://doi.org/10.1137/1.9781611973167), *Integral Equation Methods in Scattering Theory*; [Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015](https://doi.org/10.1016/j.crma.2015.10.015), *A Rellich type theorem for the Helmholtz equation in a conical domain*; [Yang, Zhang & Zhang 2018](https://doi.org/10.1016/j.jde.2018.07.033), *Uniqueness in inverse acoustic and electromagnetic scattering by penetrable obstacles with embedded objects*


### Kirchhoff Retarded Single-Layer Representation and Time-Frequency Bridge in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.KirchhoffRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/KirchhoffRepresentation.lean) · 10 public theorems · 1 definitions · 548 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

Canonical missing-pillar megatheorem (`TauCeti.bambergerHaDuongSayas_retardedSingleLayer`), standard Lean axioms theorems for Rellich–Sommerfeld exterior Helmholtz uniqueness and single-layer potential representation (`TauCeti.coltonKress_exteriorHelmholtz_singleLayer`), and the unconditional Fubini–Fourier time-frequency bridge for three-dimensional causal retarded and outgoing Helmholtz single-layer potentials on exterior domains in `ℝ³`.

**Megatheorems (literature results taken as axioms)**

- `bambergerHaDuongSayas_retardedSingleLayer` — Bamberger–Ha Duong and Sayas Causal Retarded Single-Layer Representation and Solvability [Bamberger, Ha Duong & Nédélec 1986]

**Main declarations**

- `TauCeti.bambergerHaDuongSayas_retardedSingleLayer`: canonical megatheorem for causal retarded single-layer Kirchhoff representation, causal boundary integral density uniqueness on bounded Lipschitz domains with connected exterior, and smooth (`C^∞`) causal solvability with uniform space-time Lipschitz boundary density bounds on semi-infinite time horizons `(-∞, T]`.
- `TauCeti.eq_retardedSingleLayerPotential_of_isCausalExteriorWaveSolution`, `TauCeti.eq_retardedSingleLayerPotential_of_mem_compl_closure`, `TauCeti.retardedSingleLayerBIE_unique_of_causal`, `TauCeti.exists_causalExteriorWaveSolution_and_lipschitz_density_of_smooth`: ergonomic `@[megatheorem_corollary]` projections and smooth-domain specialization of the causal retarded single-layer theory.
- `TauCeti.coltonKress_exteriorHelmholtz_singleLayer`: theorem (under standard Lean axioms) for Rellich–Sommerfeld exterior Dirichlet uniqueness and single-layer potential representation of outgoing exterior Helmholtz solutions at nonzero real frequencies `ξ ≠ 0`.
- `TauCeti.eq_zero_of_exteriorHelmholtz_sommerfeld`, `TauCeti.eq_helmholtzSingleLayerPotential_of_sommerfeld`: unconditional (standard Lean axioms) specializations of exterior Helmholtz uniqueness and single-layer representation.
- `TauCeti.fourier_retardedSingleLayerPotential_eq_helmholtzSingleLayerPotential`, `TauCeti.fourier_retardedSingleLayerPotential_eq_of_continuousOn`: unmarked standard Lean axioms Fubini identities intertwining temporal `e^{-i ξ t}` Fourier transformation of the retarded single-layer potential with `TauCeti.helmholtzSingleLayerPotential` away from `frontier D`.
- `TauCeti.fourier_eq_helmholtzSingleLayerPotential_of_isCausalExteriorWaveSolution`: `@[megatheorem_corollary]` Fourier–Kirchhoff-to-Helmholtz single-layer representation for causal exterior wave solutions on `(closure D)ᶜ`.
- *:
- `\label{thm:rlp-bamberger-haduong-sayas}` (Bamberger–Ha Duong, 1986, *Math. Methods Appl. Sci.* 8, pp. 405–433, Theorems 1–2; Sayas, 2016, *Retarded Potentials and Time Domain Boundary Integral Equations*, Springer, Propositions 1.4.2, 1.5.1, 2.5.1 and Theorem 3.3.1; Chazarain and Piriou, 1982, *Introduction to the Theory of Linear Partial Differential Equations*, Chapter 5): `TauCeti.bambergerHaDuongSayas_retardedSingleLayer`, `TauCeti.eq_retardedSingleLayerPotential_of_isCausalExteriorWaveSolution`, `TauCeti.eq_retardedSingleLayerPotential_of_mem_compl_closure`, `TauCeti.retardedSingleLayerBIE_unique_of_causal`, `TauCeti.exists_causalExteriorWaveSolution_and_lipschitz_density_of_smooth`.
- `\label{thm:rlp-colton-kress-helmholtz}` (Colton and Kress, 2013, *Inverse Acoustic and Electromagnetic Scattering Theory*, 3rd ed., Springer, Theorems 2.5, 3.7, and 3.12; McLean, 2000, *Strongly Elliptic Systems and Boundary Integral Equations*, Cambridge University Press, Chapters 7 and 9): `TauCeti.coltonKress_exteriorHelmholtz_singleLayer`, `TauCeti.eq_zero_of_exteriorHelmholtz_sommerfeld`, `TauCeti.eq_helmholtzSingleLayerPotential_of_sommerfeld`.
- `\label{cor:rlp-fourier-kirchhoff-helmholtz}`: `TauCeti.fourier_retardedSingleLayerPotential_eq_helmholtzSingleLayerPotential`, `TauCeti.fourier_retardedSingleLayerPotential_eq_of_continuousOn`, `TauCeti.fourier_eq_helmholtzSingleLayerPotential_of_isCausalExteriorWaveSolution`.

**Literature-linked results**

- *theorem, close match* — Colton-Kress exterior Helmholtz representation, Sommerfeld uniqueness, and Fourier time-frequency retarded single-layer equivalence theorems. (5 declarations; Bamberger, Ha Duong & Nédélec 1986; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Bamberger-Ha Duong and Sayas causal retarded single-layer Kirchhoff representation and coercivity in weighted Laplace-Sobolev spaces. (1 declaration; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, close match* — Retarded single-layer representation for causal exterior wave solutions derived from the Bamberger-Ha Duong-Sayas megatheorem. (1 declaration; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, close match* — Pointwise exterior Kirchhoff representation on the complement of closure D from the retarded single-layer megatheorem. (1 declaration; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, close match* — Existence of causal exterior wave solutions and Lipschitz boundary densities for smooth exterior acoustic scatterers. (1 declaration; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, close match* — Fourier time-to-frequency bridge equating causal retarded single-layer solutions with outgoing Helmholtz single-layer potentials. (1 declaration; Bamberger, Ha Duong & Nédélec 1986; Bamberger, Ha Duong & Nédélec 1986)
- *theorem, close match* — Uniqueness of the boundary density for causal solutions of the time-domain retarded single-layer integral equation. (1 declaration; Bamberger, Ha Duong & Nédélec 1986)

**Sources**: [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080139), *Formulation variationnelle pour le calcul de la diffraction d'une onde acoustique par une surface rigide*


### Global Continuity and Uniqueness-to-Representation Reduction for Helmholtz Potentials

`PaperLib.Analysis.RetardedLayerPotential.LayerPotentialContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/LayerPotentialContinuity.lean) · 3 public theorems · 2 definitions · 551 lines

Standard Lean axioms surface integrability, global continuity across the boundary, and uniqueness-to-representation reduction for three-dimensional outgoing Helmholtz single-layer potentials on nonempty bounded Lipschitz domains in `ℝ³`.

**Main declarations**

- `RetardedLayerPotential.integrableOn_frontier_of_continuousOn`: every function continuous on the boundary of a nonempty bounded Lipschitz domain `D ⊂ ℝ³` is `μHE[2]`-integrable on `frontier D`.
- `RetardedLayerPotential.continuous_helmholtzSingleLayerPotential`: for any continuous boundary density `φ` on `frontier D`, the outgoing Helmholtz single-layer potential `TauCeti.helmholtzSingleLayerPotential D c ξ φ` is globally continuous on `ℝ³`, including across `frontier D`.
- `RetardedLayerPotential.eq_helmholtzSingleLayerPotential_of_uniqueness`: any exterior classical outgoing Helmholtz solution agreeing with `TauCeti.helmholtzSingleLayerPotential D c ξ φ` on `frontier D` coincides with it throughout `(interior D)ᶜ`, given exterior Dirichlet uniqueness.

**Literature-linked results**

- *theorem, close match* — Surface integrability, global boundary continuity, and uniqueness-to-representation reduction for 3D Helmholtz single-layer potentials. (3 declarations; Bamberger, Ha Duong & Nédélec 1986; Bamberger, Ha Duong & Nédélec 1986)

**Sources**: [Colton & Kress 2013](https://doi.org/10.1137/1.9781611973167), *Integral Equation Methods in Scattering Theory*; [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080139), *Formulation variationnelle pour le calcul de la diffraction d'une onde acoustique par une surface rigide*


### Outgoing Spherical Waves and Outgoing Helmholtz Single-Layer Potentials in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.OutgoingWaves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/OutgoingWaves.lean) · 12 public theorems · 1 definitions · 893 lines

Flags: 1 formalization caveat

Standard Lean axioms hyperbolic and elliptic regularity, exact wave/Helmholtz equations, and outgoing Sommerfeld radiation conditions for three-dimensional outgoing spherical waves, the outgoing Helmholtz fundamental solution `outgoingHelmholtzKernel`, and general outgoing Helmholtz single-layer potentials `helmholtzSingleLayerOn`.

**Main declarations**

- `TauCeti.outgoingSphericalWave`, `TauCeti.satisfiesClassicalWaveEq_outgoingSphericalWave`: exact cancellation of `acousticWaveOp` on three-dimensional outgoing spherical waves with `C²` temporal profiles.
- `TauCeti.contDiffOn_outgoingHelmholtzKernel_offDiag`, `TauCeti.contDiffOn_outgoingHelmholtzKernel`, `TauCeti.outgoingHelmholtzKernel_eq_cos_sin`, `TauCeti.laplacian_outgoingHelmholtzKernel`, `TauCeti.satisfiesOutgoingSommerfeld_outgoingHelmholtzKernel`: smoothness, homogeneous Helmholtz PDE, and outgoing Sommerfeld radiation of `outgoingHelmholtzKernel`.
- `TauCeti.contDiffOn_helmholtzSingleLayerOn`, `TauCeti.laplacian_helmholtzSingleLayerOn`, `TauCeti.satisfiesOutgoingSommerfeld_helmholtzSingleLayerOn`: exterior `C^∞` regularity, homogeneous Helmholtz PDE on `(closure S)ᶜ`, and outgoing Sommerfeld radiation for `helmholtzSingleLayerOn S c ξ φ` on any bounded `S ⊆ ℝ³` and `φ ∈ L¹(S, μHE[2]; ℂ)`.

**Literature-linked results**

- *theorem, close match* — Exact acoustic wave equations, Helmholtz fundamental solution identities, and outgoing Sommerfeld radiation decay for spherical waves. (12 declarations; Bamberger, Ha Duong & Nédélec 1986; Heras 2016)

**Sources**: [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Heras 2016](https://doi.org/10.1088/0143-0807/37/6/065204), *The Helmholtz theorem and retarded fields*


### Hypothesis-Sharpness Counterexamples for Retarded and Helmholtz Layer Potentials in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/Sharpness.lean) · 5 public theorems · 0 definitions · 651 lines

Counterexamples (under standard Lean axioms) establishing the necessity of each key analytical hypothesis in causal retarded single-layer Kirchhoff representation (`bambergerHaDuongSayas_retardedSingleLayer`) and Rellich–Sommerfeld exterior Helmholtz uniqueness (`coltonKress_exteriorHelmholtz_singleLayer`).

**Main declarations**

- `TauCeti.sharpness_boundary_continuity_retardedSingleLayer`: dropping exterior continuity up to `frontier D` breaks Kirchhoff single-layer representation even when the exterior wave equation, Dirichlet boundary values, causality, and local finite energy all hold.
- `TauCeti.sharpness_causality_retardedSingleLayerBIE`: dropping temporal causality breaks uniqueness of the retarded single-layer boundary integral equation at interior Dirichlet eigenfrequencies (`g(t, y) = sin (π * c * t)` on `ball 0 1`).
- `TauCeti.sharpness_nonzero_frequency_exteriorHelmholtz`: dropping `ξ ≠ 0` breaks Rellich–Sommerfeld exterior Dirichlet uniqueness at zero frequency (`w(x) = 1 - ‖x‖⁻¹` on `ball 0 1`).
- `TauCeti.not_satisfiesOutgoingSommerfeld_incomingHelmholtzKernel`, `TauCeti.sharpness_sommerfeld_radiation_exteriorHelmholtz`: incoming Helmholtz fundamental solutions fail `SatisfiesOutgoingSommerfeld` at every nonzero frequency, and dropping `SatisfiesOutgoingSommerfeld` breaks exterior Dirichlet uniqueness on `ball 0 1` at `ξ = π * c`.

**Literature-linked results**

- *theorem, close match* — Hypothesis-sharpness counterexamples showing necessity of causality, radiation decay, and smoothness assumptions in exterior scattering. (5 declarations; Bamberger, Ha Duong & Nédélec 1986; Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015)

**Sources**: [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Colton & Kress 2012](https://doi.org/10.1007/978-1-4614-4942-3), *Inverse Acoustic and Electromagnetic Scattering Theory*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Bonnet-Ben Dhia, Fliss, Hazard & Tonnoir 2015](https://doi.org/10.1016/j.crma.2015.10.015), *A Rellich type theorem for the Helmholtz equation in a conical domain*


### Archimedes' Hat-Box Formula and Exact Spherical Retarded Single-Layer Potentials in `ℝ³`

`PaperLib.Analysis.RetardedLayerPotential.SphericalWave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RetardedLayerPotential/SphericalWave.lean) · 4 public theorems · 0 definitions · 569 lines

Standard Lean axioms spherical-averaging identities and causal exterior wave solution verification for spatially uniform retarded single-layer potentials on Euclidean balls `ball y₀ a ⊂ ℝ³`.

**Main declarations**

- `TauCeti.retardedSingleLayerPotential_ball_uniform`: Archimedes' hat-box evaluation of `retardedSingleLayerPotential (ball y₀ a) c (fun τ _ ↦ g₀ τ)` across `ℝ³ × ℝ`.
- `TauCeti.newtonianBoundaryIntegral_frontier_ball_three`: closed-form Newtonian potential of a sphere (`a` inside and on `closedBall y₀ a`, `a ^ 2 / ‖x - y₀‖` outside).
- `TauCeti.continuousOn_and_waveEq_retardedSingleLayerPotential_ball_uniform`: joint continuity on `(interior (ball y₀ a))ᶜ × ℝ` and classical exterior wave equation on `(closure (ball y₀ a))ᶜ` for any `C¹` temporal profile `g₀ : ℝ → ℝ`.
- `TauCeti.isCausalExteriorWaveSolution_retardedSingleLayerPotential_ball_uniform`: full causal classical exterior Dirichlet wave solution and retarded BIE verification on `ball y₀ a` for any causal `C¹` temporal profile `g₀ : ℝ → ℝ`.

**Literature-linked results**

- *theorem, close match* — Archimedes hat-box spherical averaging identities and exact closed-form retarded single-layer potentials on Euclidean spheres. (4 declarations; Bamberger, Ha Duong & Nédélec 1986; Heras 2016)

**Sources**: [Sayas 2016](https://doi.org/10.1007/978-3-319-26645-9), *Retarded Potentials and Time Domain Boundary Integral Equations*; [Colton & Kress 2013](https://doi.org/10.1137/1.9781611973167), *Integral Equation Methods in Scattering Theory*; [Bamberger, Ha Duong & Nédélec 1986](https://doi.org/10.1002/mma.1670080127), *Formulation variationnelle espace‐temps pour le calcul par potentiel retardé de la diffraction d'une onde acoustique (I)*; [Heras 2016](https://doi.org/10.1088/0143-0807/37/6/065204), *The Helmholtz theorem and retarded fields*


