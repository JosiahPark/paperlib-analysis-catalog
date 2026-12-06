# Ergodic Duality Principle

Area `PaperLib.Analysis.ErgodicDualityPrinciple` of DeepMind's PaperLib: 6 modules, 241 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirkhoffEnvelope` | 30 | Subadditive Birkhoff Gauges and Semi-Group Maximal Orbit Realization |
| `CesaroPotential` | 36 | Cesàro Coboundary Potentials for Birkhoff Sums and Averages |
| `ErgodicOptimization` | 16 | Unified Ergodic Optimization Duality and Oxtoby–Lorentz Uniform Ergodic Equivalence |
| `MeasureDuality` | 27 | Measure-Theoretic Ergodic Optimization and Oxtoby Duality on Compact Hausdorff Spaces |
| `NormDuality` | 38 | Operator-Theoretic Norm Ergodic Duality on Seminormed Spaces |
| `OrderUnit` | 94 | Order Units, Cohomological Ergodic Envelopes, and Invariant State Duality |

### Subadditive Birkhoff Gauges and Semi-Group Maximal Orbit Realization

`PaperLib.Analysis.ErgodicDualityPrinciple.BirkhoffEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/BirkhoffEnvelope.lean) · 30 public theorems · 0 definitions · 971 lines

This file connects the static cohomological ergodic envelopes of `OrderUnit` dynamically to the finite-horizon Birkhoff sums and averages of positive unital operators and continuous maps on compact spaces.

**Main declarations**

- `PositiveLinearMap.subadditive_orderUnitSup_birkhoffSum`: subadditivity of `n ↦ orderUnitSup u (birkhoffSum T id n f)`.
- `PositiveLinearMap.ergodicUpperEnvelope_le_orderUnitSup_birkhoffAverage`, `PositiveLinearMap.sInf_orderUnitSup_birkhoffAverage_eq_ergodicUpperEnvelope`, `PositiveLinearMap.tendsto_orderUnitSup_birkhoffAverage`: finite-horizon lower bound, infimum formula, and Fekete limit theorem for upper Birkhoff gauges.
- `PositiveLinearMap.orderUnitInf_birkhoffAverage_le_ergodicLowerEnvelope`, `PositiveLinearMap.sSup_orderUnitInf_birkhoffAverage_eq_ergodicLowerEnvelope`, `PositiveLinearMap.tendsto_orderUnitInf_birkhoffAverage`: symmetric results for lower Birkhoff gauges and `ergodicLowerEnvelope`.
- `PositiveLinearMap.tendsto_orderUnitSup_birkhoffAverage_sub_iff`: abstract Lorentz criterion characterizing uniform gauge convergence to `c • u` via `T`-invariant states.
- `ContinuousMap.birkhoffSum_koopman_apply`, `ContinuousMap.birkhoffAverage_koopman_apply`: evaluation of Koopman Birkhoff sums and averages as pointwise orbit sums and averages.
- `ContinuousMap.exists_forall_le_birkhoffAverage_and_tendsto`, `ContinuousMap.exists_forall_birkhoffAverage_le_and_tendsto`: calibrated maximal and minimal initial points on a nonempty compact space.
- `ContinuousMap.norm_birkhoffAverage_le_norm`, `ContinuousMap.isBoundedUnder_birkhoffAverage`, `ContinuousMap.isCoboundedUnder_birkhoffAverage`: uniform norm bound and filter boundedness and coboundedness guards for pointwise Birkhoff averages.
- `ContinuousMap.ergodicUpperEnvelope_koopman_eq_sInf_ciSup`, `ContinuousMap.ergodicUpperEnvelope_koopman_eq_sInf_birkhoffAverage`, `ContinuousMap.tendsto_ciSup_birkhoffAverage`, `ContinuousMap.ergodicUpperEnvelope_koopman_eq_sSup_limsup_birkhoffAverage`, `ContinuousMap.ergodicLowerEnvelope_koopman_eq_sSup_ciInf`, `ContinuousMap.ergodicLowerEnvelope_koopman_eq_sSup_birkhoffAverage`, `ContinuousMap.tendsto_ciInf_birkhoffAverage`, `ContinuousMap.ergodicLowerEnvelope_koopman_eq_sInf_liminf_birkhoffAverage`: topological and pointwise `limsup`/`liminf` variational formulas for Koopman envelopes.
- `ContinuousMap.tendstoUniformly_birkhoffAverage_iff_forall_tendsto`, `ContinuousMap.tendstoUniformly_birkhoffAverage_iff_ergodicEnvelopes_eq`, `ContinuousMap.tendstoUniformly_birkhoffAverage_iff_forall_coboundary_approx`: equivalence of uniform Cesàro convergence, pointwise Cesàro convergence, envelope collapse, and uniform coboundary approximation.
- `PositiveLinearMap.tendsto_orderUnitSup_birkhoffAverage_id_prod_fst`, `PositiveLinearMap.tendsto_orderUnitSup_birkhoffAverage_swap_prod_fst`, `ContinuousMap.exists_tendstoUniformly_birkhoffAverage_bool_not`, `ContinuousMap.exists_not_tendstoUniformly_birkhoffAverage_bool_id`: concrete non-vacuity and non-tautology witnesses on `ℝ × ℝ` and `Bool`.

**Literature-linked results**

- *theorem, close match* — Uniform convergence of Birkhoff averages to subadditive upper envelopes and Koopman-invariant order-unit envelopes. (30 declarations; Bousch 2001; Jenkinson 2006; Morris 2007)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic Optimization*; [Morris 2007](https://doi.org/10.1112/blms/bdl030), *A sufficient condition for the subordination principle in ergodic optimization*


### Cesàro Coboundary Potentials for Birkhoff Sums and Averages

`PaperLib.Analysis.ErgodicDualityPrinciple.CesaroPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/CesaroPotential.lean) · 36 public theorems · 3 definitions · 422 lines

Given a self-map $f : \alpha \to \alpha$ and an observable $g : \alpha \to M$, the accumulated Birkhoff sum $\mathrm{cesaroBirkhoffSum}(f, g, n, x) = \sum_{m=0}^{n-1} \sum_{k=0}^{m-1} g(f^{[k]}(x))$ and its normalized Cesàro potential $\mathrm{cesaroPotential}(R, f, g, n, x) = n^{-1} \cdot \mathrm{cesaroBirkhoffSum}(f, g, n, x)$ provide canonical explicit coboundary potentials relating point evaluations $g(x)$ to finite-horizon Birkhoff sums and Birkhoff averages along the orbit of $f$.

**Main declarations**

- `cesaroBirkhoffSum`: accumulated sum $\sum_{m < n} \mathrm{birkhoffSum}(f, g, m, x)$ of the first $n$ Birkhoff sums of $g$ along $f$.
- `nsmul_add_cesaroBirkhoffSum_apply_sub`: division-free coboundary identity expressing $\mathrm{birkhoffSum}(f, g, n, x)$ as $n \cdot g(x)$ plus the coboundary increment of `cesaroBirkhoffSum`.
- `birkhoffSum_add_comp_sub_apply`: telescoping Birkhoff sum identity for a perturbed observable $y \mapsto g(y) + u(f(y)) - u(y)$.
- `cesaroPotential`: normalized Cesàro coboundary potential $(n : R)^{-1} \bullet \mathrm{cesaroBirkhoffSum}(f, g, n, x)$.
- `add_cesaroPotential_apply_sub_eq_birkhoffAverage`: normalized Cesàro coboundary identity equating $g(x) + u_n(f(x)) - u_n(x)$ with $\mathrm{birkhoffAverage}(R, f, g, n, x)$ whenever $(n : R) \neq 0$.
- `birkhoffAverage_add_comp_sub_apply`: telescoping Birkhoff average identity for a coboundary perturbation.
- `Continuous.cesaroBirkhoffSum`, `Continuous.cesaroPotential`: continuity preservation for accumulated Birkhoff sums and Cesàro potentials.
- `LinearMap.map_cesaroBirkhoffSum_id`, `LinearMap.map_cesaroPotential_id`, `LinearMap.add_map_cesaroPotential_sub_eq_birkhoffAverage`, `LinearMap.sub_cesaroPotential_sub_map_eq_birkhoffAverage`: operator-orbit specializations for a linear endomorphism $T : E \to_R E$ with identity observable.
- `ContinuousMap.cesaroPotential`, `ContinuousMap.add_comp_cesaroPotential_sub_eq_birkhoffAverage`: bundled continuous-map Cesàro potential in $C(X, M)$ and its coboundary identity.
- `exists_cesaroBirkhoffSum_ne_zero`, `exists_cesaroPotential_ne_zero`: non-vacuity witnesses on nontrivial carriers.

**Literature-linked results**

- *theorem, close match* — Coboundary difference identities, supremum bounds, and invariant-integral preservation for Cesaro potentials. (36 declarations; Bousch 2001; Jenkinson 2006; Jenkinson 2018; Morris 2007)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic Optimization*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*; [Morris 2007](https://doi.org/10.1112/blms/bdl030), *A sufficient condition for the subordination principle in ergodic optimization*


### Unified Ergodic Optimization Duality and Oxtoby–Lorentz Uniform Ergodic Equivalence

`PaperLib.Analysis.ErgodicDualityPrinciple.ErgodicOptimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/ErgodicOptimization.lean) · 16 public theorems · 0 definitions · 272 lines

Given a continuous self-map `τ : C(X, X)` and a continuous real-valued observable `f : C(X, ℝ)` on a nonempty compact Hausdorff Borel space `X`, this file unifies the topological semi-group orbit and subadditive Birkhoff-gauge identities of `BirkhoffEnvelope` with the Riesz–Markov–Kakutani and weak-star Krein–Milman ergodic measure attainment theorems of `MeasureDuality`.

**Main declarations**

- `MeasureTheory.sSup_integral_measurePreserving_eq_sSup_integral_ergodic`, `MeasureTheory.sSup_integral_measurePreserving_eq_sInf_coboundary_ciSup`, `MeasureTheory.sSup_integral_measurePreserving_eq_sInf_ciSup_birkhoffAverage`, `MeasureTheory.sSup_integral_measurePreserving_eq_sSup_limsup_birkhoffAverage`, `MeasureTheory.tendsto_ciSup_birkhoffAverage_sSup_integral_ergodic`: direct five-way upper ergodic optimization duality equalities and Fekete limit theorem.
- `MeasureTheory.sInf_integral_measurePreserving_eq_sInf_integral_ergodic`, `MeasureTheory.sInf_integral_measurePreserving_eq_sSup_coboundary_ciInf`, `MeasureTheory.sInf_integral_measurePreserving_eq_sSup_ciInf_birkhoffAverage`, `MeasureTheory.sInf_integral_measurePreserving_eq_sInf_liminf_birkhoffAverage`, `MeasureTheory.tendsto_ciInf_birkhoffAverage_sInf_integral_ergodic`: direct five-way lower ergodic optimization duality equalities and Fekete limit theorem.
- `MeasureTheory.exists_ergodic_measure_and_orbit_eq_sSup`: joint primal–dual attainment of the ergodic maximum by an ergodic regular Borel probability measure and a calibrated orbit.
- `MeasureTheory.tendstoUniformly_birkhoffAverage_tfae`, `MeasureTheory.tendstoUniformly_birkhoffAverage_iff_forall_measurePreserving_integral_eq`, `MeasureTheory.tendstoUniformly_birkhoffAverage_iff_forall_ergodic_integral_eq`, `MeasureTheory.forall_tendsto_birkhoffAverage_iff_forall_ergodic_integral_eq`, `MeasureTheory.forall_ergodic_integral_eq_iff_exists_coboundary_approx`: Oxtoby–Lorentz five-way uniform ergodic equivalence (`List.TFAE` and direct pairwise `iff`s).

**Literature-linked results**

- *theorem, close match* — Existence of maximizing and minimizing ergodic invariant probability measures and Birkhoff-average minimax duality. (16 declarations; Jenkinson 2006; Jenkinson 2018; Bousch 2001; Oxtoby 1952)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic Optimization*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Oxtoby 1952](https://doi.org/10.1090/s0002-9904-1952-09580-x), *Ergodic sets*


### Measure-Theoretic Ergodic Optimization and Oxtoby Duality on Compact Hausdorff Spaces

`PaperLib.Analysis.ErgodicDualityPrinciple.MeasureDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/MeasureDuality.lean) · 27 public theorems · 6 definitions · 647 lines

On a compact Hausdorff Borel space `X` equipped with a continuous self-map `τ : C(X, X)`, the Riesz–Markov–Kakutani representation theorem identifies `ContinuousMap.koopman τ`-invariant states on `(C(X, ℝ), 1)` with regular `τ`-invariant Borel probability measures on `X`. Combining Banach–Alaoglu weak-star compactness of the invariant-state simplex in `WeakDual ℝ C(X, ℝ)`, the Krein–Milman theorem on exposed maximizing faces, Radon regularity inheritance under absolute continuity, and the characterization of ergodic probability measures as extreme points of invariant probability measures yields ergodic maximizing and minimizing regular Borel probability measures for every observable `f : C(X, ℝ)`.

**Main declarations**

- `MeasureTheory.integrable_continuousMap`: every continuous real-valued function on a compact Borel space is integrable against any finite measure.
- `MeasureTheory.integralPositiveLinearMap`: integration against a finite Borel measure on a compact space as a positive linear functional `C(X, ℝ) →ₚ[ℝ] ℝ`.
- `MeasureTheory.isInvariantState_integralPositiveLinearMap`: a `τ`-invariant probability measure induces a `ContinuousMap.koopman τ`-invariant state on `(C(X, ℝ), 1)`.
- `MeasureTheory.eq_of_regular_forall_integral_continuousMap_eq`: two regular Borel measures on a compact Hausdorff space having equal integrals on all `C(X, ℝ)` coincide.
- `MeasureTheory.existsUnique_regular_measurePreserving_isProbabilityMeasure_of_isInvariantState`: every `ContinuousMap.koopman τ`-invariant state on a compact Hausdorff Borel space is represented by a unique regular `τ`-invariant Borel probability measure.
- `MeasureTheory.exists_ergodic_regular_isProbabilityMeasure_integral_eq_ergodicUpperEnvelope`, `MeasureTheory.exists_ergodic_regular_isProbabilityMeasure_integral_eq_ergodicLowerEnvelope`: attainment of the upper and lower cohomological ergodic envelopes by ergodic regular Borel probability measures.
- `MeasureTheory.exists_ergodic_regular_isProbabilityMeasure`: Krylov–Bogoliubov existence of an ergodic regular `τ`-invariant Borel probability measure on a nonempty compact Hausdorff space.
- `MeasureTheory.integral_le_ergodicUpperEnvelope_of_measurePreserving`, `MeasureTheory.ergodicLowerEnvelope_le_integral_of_measurePreserving`, `MeasureTheory.sSup_integral_measurePreserving_eq_ergodicUpperEnvelope`, `MeasureTheory.sSup_integral_ergodic_eq_ergodicUpperEnvelope`, `MeasureTheory.sInf_integral_measurePreserving_eq_ergodicLowerEnvelope`, `MeasureTheory.sInf_integral_ergodic_eq_ergodicLowerEnvelope`: variational identities over all invariant and all ergodic Borel probability measures.
- `MeasureTheory.forall_measurePreserving_integral_eq_iff_ergodicEnvelopes_eq`, `MeasureTheory.forall_ergodic_integral_eq_iff_ergodicEnvelopes_eq`: Oxtoby unique-mean characterizations across invariant measures, ergodic measures, and cohomological envelopes.
- `MeasureTheory.indicatorTrueContinuousMap`, `MeasureTheory.swapBoolContinuousMap`, `MeasureTheory.ergodic_continuousMap_id_dirac_bool`, `MeasureTheory.dirac_true_ne_dirac_false_bool`, `MeasureTheory.ergodicEnvelopes_id_indicatorTrue_bool`, `MeasureTheory.ergodicEnvelopes_swapBoolContinuousMap`, `MeasureTheory.integral_eq_of_measurePreserving_swapBoolContinuousMap`, `MeasureTheory.existsUnique_measurePreserving_isProbabilityMeasure_swapBool`: finite-space contrast witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Existence of invariant measures realizing extreme ergodic integrals and weak-star state-measure duality. (27 declarations; Jenkinson 2006; Oxtoby 1952; Yosida & Kakutani 1941; Bruck 1979)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Cornfeld, Fomin & Sinai 1982](https://doi.org/10.1007/978-1-4615-6927-5), *Ergodic Theory*; [Glasner 2003](https://doi.org/10.1090/surv/101), *Ergodic Theory via Joinings*; [Jenkinson 2006](https://doi.org/10.3934/dcds.2006.15.197), *Ergodic Optimization*; [Yosida & Kakutani 1941](https://doi.org/10.2307/1968993), *Operator-Theoretical Treatment of Markoff's Process and Mean Ergodic Theorem*; [Oxtoby 1952](https://doi.org/10.1090/s0002-9904-1952-09580-x), *Ergodic sets*; [Bruck 1979](https://doi.org/10.1007/bf02764907), *A simple proof of the mean ergodic theorem for nonlinear contractions in Banach spaces*


### Operator-Theoretic Norm Ergodic Duality on Seminormed Spaces

`PaperLib.Analysis.ErgodicDualityPrinciple.NormDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/NormDuality.lean) · 38 public theorems · 3 definitions · 762 lines

Given a continuous $\mathbb{K}$-linear operator $T : E \to_L[\mathbb{K}] E$ on a seminormed space $E$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, the operator Cesàro averages $\mathrm{birkhoffAverage}(\mathbb{K}, T, \mathrm{id}, n, x) = n^{-1} \sum_{k=0}^{n-1} T^k x$ govern norm ergodic convergence through the interplay between the ergodic coboundary subspace $\mathcal{B}_T = \mathrm{ran}(I - T)$ (`ContinuousLinearMap.ergodicCoboundarySubmodule`) and the space of $T^*$-invariant continuous linear functionals $\varphi \in E^*$ ($\varphi \circ T = \varphi$).

**Main declarations**

- `ContinuousLinearMap.ergodicCoboundarySubmodule`: the ergodic coboundary submodule $\mathrm{ran}(I - T) = \{u - T u \mid u \in E\}$ of $T : E \to_L[\mathbb{K}] E$.
- `ContinuousLinearMap.hilbertComplexOfOneSub`, `ContinuousLinearMap.ergodicCoboundarySubmodule_eq_hilbertComplex_coboundaryInAmbient`, `ContinuousLinearMap.ergodicCoboundarySubmodule_comap_eq_hilbertComplex_coboundarySubmodule`, `ContinuousLinearMap.mem_ergodicCoboundarySubmodule_iff_mem_hilbertComplex_coboundarySubmodule`: two-term graded `LinearPMap.HilbertComplex` bridge on Hilbert spaces.
- `ContinuousLinearMap.comp_eq_self_iff_forall_ergodicCoboundary_eq_zero`, `ContinuousLinearMap.comp_eq_self_iff_forall_closure_ergodicCoboundary_eq_zero`: characterization of $T^*$-invariant dual functionals as the annihilator of $\mathcal{B}_T$ and of $\overline{\mathcal{B}_T}$.
- `ContinuousLinearMap.mem_topologicalClosure_ergodicCoboundarySubmodule_iff`: bipolar characterization of $\overline{\mathcal{B}_T}$ by $T^*$-invariant continuous linear functionals.
- `ContinuousLinearMap.norm_apply_le_infDist_ergodicCoboundarySubmodule`, `ContinuousLinearMap.exists_invariant_dual_eq_infDist`, `ContinuousLinearMap.infDist_ergodicCoboundarySubmodule_eq_iInf`, `ContinuousLinearMap.infDist_ergodicCoboundarySubmodule_eq_sSup_dual`: quantitative Hahn–Banach dual distance formula with attainment.
- `ContinuousLinearMap.subadditive_norm_birkhoffSum`, `ContinuousLinearMap.infDist_ergodicCoboundarySubmodule_le_norm_birkhoffAverage`, `ContinuousLinearMap.tendsto_norm_birkhoffAverage_infDist_ergodicCoboundarySubmodule`, `ContinuousLinearMap.sInf_norm_birkhoffAverage_eq_infDist_ergodicCoboundarySubmodule`, `ContinuousLinearMap.sInf_norm_birkhoffAverage_eq_sSup_dual`: Fekete subadditivity and four-way norm ergodic duality for contractions.
- `ContinuousLinearMap.tendsto_birkhoffAverage_zero_tfae`, `ContinuousLinearMap.tendsto_birkhoffAverage_zero_iff_mem_closure_ergodicCoboundary`, `ContinuousLinearMap.tendsto_birkhoffAverage_zero_iff_forall_invariant_dual_eq_zero`: four-way norm-ergodic vanishing equivalence.
- `ContinuousLinearMap.tendsto_birkhoffAverage_fixedPt_tfae`, `ContinuousLinearMap.tendsto_birkhoffAverage_iff_sub_mem_closure_ergodicCoboundary`, `ContinuousLinearMap.tendsto_birkhoffAverage_iff_forall_invariant_dual_eq`: Yosida–Kakutani–Sine fixed-point convergence criterion.
- `ContinuousLinearMap.swapCLM`, `ContinuousLinearMap.norm_swapCLM_le_one`, `ContinuousLinearMap.one_neg_one_mem_ergodicCoboundarySubmodule_swapCLM`, `ContinuousLinearMap.not_ergodicCoboundarySubmodule_le_ker_swapCLM`, `ContinuousLinearMap.infDist_one_neg_one_ergodicCoboundarySubmodule_swapCLM`, `ContinuousLinearMap.tendsto_birkhoffAverage_swapCLM_one_neg_one`, `ContinuousLinearMap.infDist_one_one_ergodicCoboundarySubmodule_swapCLM`, `ContinuousLinearMap.one_one_notMem_closure_ergodicCoboundarySubmodule_swapCLM`: non-vacuity and non-tautology witnesses for coordinate swap on $\mathbb{K} \times \mathbb{K}$.

**Literature-linked results**

- *theorem, close match* — Mean ergodic convergence and Hahn-Banach norm duality against ergodic coboundary subspaces. (38 declarations; Emilion 1985; Yosida & Kakutani 1941; Lorentz 1948; Bruck 1979)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Emilion 1985](https://doi.org/10.1016/0022-1236(85)90037-0), *Mean-bounded operators and mean ergodic theorems*; [Yosida & Kakutani 1941](https://doi.org/10.2307/1968993), *Operator-Theoretical Treatment of Markoff's Process and Mean Ergodic Theorem*; [Lorentz 1948](https://doi.org/10.1007/bf02393648), *A contribution to the theory of divergent sequences*; [Bruck 1979](https://doi.org/10.1007/bf02764907), *A simple proof of the mean ergodic theorem for nonlinear contractions in Banach spaces*


### Order Units, Cohomological Ergodic Envelopes, and Invariant State Duality

`PaperLib.Analysis.ErgodicDualityPrinciple.OrderUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ErgodicDualityPrinciple/OrderUnit.lean) · 94 public theorems · 11 definitions · 984 lines

This file develops the abstract order-unit and Hahn–Banach cohomological duality framework for positive linear operators `T : E →ₚ[ℝ] E` fixing an order unit `u : E` in an ordered real vector space `E`.

**Main declarations**

- `IsOrderUnit`: predicate that `u : E` dominates every element of `E` up to a nonnegative real scalar multiple.
- `orderUnitSup`, `orderUnitInf`: upper and lower order-unit gauges attached to `u`.
- `ContinuousMap.isOrderUnit_one`, `ContinuousMap.orderUnitSup_one_eq_ciSup`, `ContinuousMap.orderUnitInf_one_eq_ciInf`, `ContinuousMap.koopman`: specialization to `1 : C(X, ℝ)` and composition operators on continuous functions.
- `PositiveLinearMap.IsInvariantState`: positive linear functionals `φ : E →ₚ[ℝ] ℝ` normalized by `φ u = 1` and invariant under `T` (`φ.comp T = φ`).
- `PositiveLinearMap.ergodicUpperEnvelope`, `PositiveLinearMap.ergodicLowerEnvelope`: upper and lower cohomological ergodic envelopes of an observable `f : E`.
- `PositiveLinearMap.exists_isInvariantState_apply_eq_ergodicUpperEnvelope`, `PositiveLinearMap.exists_isInvariantState_apply_eq_ergodicLowerEnvelope`, `PositiveLinearMap.sSup_isInvariantState_eq_ergodicUpperEnvelope`, `PositiveLinearMap.sInf_isInvariantState_eq_ergodicLowerEnvelope`, `PositiveLinearMap.forall_isInvariantState_apply_eq_iff`: Hahn–Banach cohomological ergodic duality theorems.

**Literature-linked results**

- *theorem, close match* — Hahn-Banach extension of invariant positive states, supremum-infimum duality, and order-unit stability. (94 declarations; Kakutani 1941; Bousch 2001; Jenkinson 2018; Emilion 1985)

**Sources**: [Schaefer 1974](https://doi.org/10.1007/978-3-642-65970-6), *Banach Lattices and Positive Operators*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kakutani 1941](https://doi.org/10.2307/1968915), *Concrete Representation of Abstract (L)-Spaces and the Mean Ergodic Theorem*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Jenkinson 2018](https://doi.org/10.1017/etds.2017.142), *Ergodic optimization in dynamical systems*; [Emilion 1985](https://doi.org/10.1016/0022-1236(85)90037-0), *Mean-bounded operators and mean ergodic theorems*


