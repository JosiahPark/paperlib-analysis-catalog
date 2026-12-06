# Semilinear Elliptic Splitting

Area `PaperLib.Analysis.SemilinearEllipticSplitting` of DeepMind's PaperLib: 45 modules, 487 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AutonomousGroundState` | 9 | Autonomous Whole-Space Focusing NLS Theorems and Unconditional Corollaries |
| `BenciCeramiSplitting` | 11 | Benci--Cerami Profile-Splitting Theorem and Precompactness Corollaries |
| `BlShooting` | 9 | Kwong Shooting Trichotomy and Exponential Decay |
| `BrezisLieb` | 15 | Weak Compactness and Brezis--Lieb Splitting |
| `BubbleExtraction` | 1 | Iterative Bubble Extraction and Finite Termination for Benci--Cerami Splitting |
| `Defs/Domain` | 47 | Exterior Domains, Compact-Frontier Domains, and Focusing Critical Exponents |
| `Defs/Energy` | 51 | Mass Spheres, Focusing Schrödinger Energies, Weak Solutions, and the Nehari Manifold |
| `Defs/Symmetry` | 29 | Homogeneous Dirichlet Sobolev Symmetries: Extension, Translations, and Dilations |
| `DirectionalVirial` | 1 | Esteban--Lions Directional Virial Identity and Local Elliptic Bound |
| `DomainShift` | 12 | Compact-Frontier Domain Shifting, Limit Equations, and Palais--Smale Bounds |
| `EulerLagrange` | 6 | Euler--Lagrange Equation and Modulus Symmetry for Mass-Sphere Minimizers |
| `FrequencyMonotonicity` | 4 | Almgren--Garofalo--Lin Frequency Monotonicity |
| `GroundState/Defs` | 15 | Autonomous Ground-State Configurations and Mass-Subcritical Rescaling Definitions |
| `GroundState/Rescaling` | 13 | Mass-Subcritical Ground-State Rescaling and Vector Yukawa Gradient Asymptotics |
| `GroundStateRegularity` | 5 | Classical $C^2$ Regularity, Decay, and Positivity of Semilinear Elliptic Ground States |
| `HarnackPositivity` | 5 | Connected-Domain Harnack Strict Positivity for Elliptic Supersolutions |
| `KwongEllipticReg` | 5 | Elliptic Regularity, Positivity, Decay, and 1D Classification |
| `KwongFreqScale` | 10 | Exact Frequency Rescaling for Autonomous Elliptic Solutions |
| `KwongMovingPlanes` | 1 | Method of Moving Planes for Positive Decaying Solutions |
| `KwongRadialODE` | 9 | Kwong Shooting Partition for the Radial Ground-State ODE |
| `KwongRadialShot` | 19 | Global Radial Shooting Family and Linearized Variation |
| `KwongShooting` | 2 | Kwong's Non-Oscillation and Uniqueness Theorem for the Radial Ground-State ODE |
| `KwongSobolevTools` | 6 | Whole-Space Sobolev Embeddings and Lions' Vanishing Lemma |
| `KwongUniqueProof` | 1 | Proof of Kwong's Fixed-Frequency Ground-State Uniqueness Theorem |
| `KwongUniqueness` | 4 | Morse-Index-One Radial Ground-State Uniqueness (Kwong's Theorem) |
| `KwongWronskian` | 13 | Kwong Wronskian Identities and Clopenness of the One-Zero Crossing Set |
| `LionsEstimate` | 4 | Localized Lions Non-Vanishing Estimate and Gagliardo--Nirenberg Inequality |
| `LionsVanishing` | 8 | Global Sobolev Embeddings and Lions's Vanishing Lemma on `ℝ^N` |
| `MassMinimization` | 6 | Mass-Constrained Minimization for the Autonomous Focusing NLS |
| `MovingPlanes` | 1 | Gidas–Ni–Nirenberg Moving-Planes Symmetry for Autonomous Ground States |
| `NewtonianPotential` | 8 | Newtonian Potential Integrability, Distributional Poisson Equation, and Hölder Estimates |
| `OrbitalUniqueness` | 2 | Morse Index One and Orbital Uniqueness of Mass-Sphere Ground States |
| `PohozaevBoundedness` | 1 | Global Boundedness of Autonomous Whole-Space Focusing NLS Solutions |
| `PohozaevNehari` | 12 | Pohozaev--Nehari Multiplier Identities, Strict Nehari Action Excess, and Constrained Lower Bounds |
| `PohozaevVirial` | 1 | Whole-Space Pohozaev Virial Identity |
| `PotentialCompactness` | 2 | Admissible Potential Continuity and Weak-to-Dual Compactness |
| `ProfileSplitting` | 27 | Admissible Potentials, Palais--Smale Sequences, and Benci--Cerami Profile Splitting |
| `RadialDivergence` | 16 | Polar Integration, Radial Divergence Theorem, and Poincaré/Green/Rellich Identities |
| `RadialUniqueness` | 5 | Second Variation, Radial Test Functions, and Frequency Rescaling of Minimizers |
| `ShootingFlow` | 11 | Canonical Radial Ground-State Shooting Flow |
| `SingularODE` | 23 | Singular Radial ODE Solver and Stability Estimates |
| `SolitonWitness` | 35 | Explicit One-Dimensional Cubic Soliton and Monotone Potential Witnesses |
| `UniqueContinuation` | 3 | Unique Continuation and Proof of Esteban--Lions Nonexistence |
| `WeinsteinGagliardoNirenberg` | 17 | Weinstein's Sharp Mass-Critical Gagliardo--Nirenberg Inequality in Every Dimension |
| `YukawaAsymptotics` | 2 | Exact Yukawa Asymptotics and Berestycki–Lions Mass-Subcritical Ground State |

### Autonomous Whole-Space Focusing NLS Theorems and Unconditional Corollaries

`PaperLib.Analysis.SemilinearEllipticSplitting.AutonomousGroundState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/AutonomousGroundState.lean) · 9 public theorems · 0 definitions · 397 lines

Unconditional theorems under standard Lean axioms for the translation-invariant focusing nonlinear Schrödinger equation $-\Delta w + \lambda w = |w|^{p-2} w$ on $\mathbb{R}^N$ — Berestycki--Lions / Cazenave--Lions mass-constrained radial positive ground states with exact Yukawa asymptotics, Kwong fixed-frequency positive radial uniqueness and Nehari action minimization, the whole-space Pohozaev virial identity, and Esteban--Lions directional monotonicity nonexistence — together with their standard corollaries.

**Main declarations**

- `TauCeti.berestyckiLions_massGroundState`: mass-subcritical existence, orbital uniqueness, radial monotonicity, and exact Yukawa decay of autonomous ground states on $S_\rho(\mathbb{R}^N)$.
- `TauCeti.kwong_fixedFreq_uniqueness`: energy-subcritical existence, radial strict monotonicity, positive orbital uniqueness, and Nehari action minimization at fixed frequency $\lambda > 0$.
- `TauCeti.pohozaev_wholeSpace_identity`: energy-subcritical whole-space Pohozaev virial identity for every autonomous weak solution $v \in H^1(\mathbb{R}^N)$.
- `TauCeti.estebanLions_monotone_nonexistence`: Esteban--Lions directional monotonicity nonexistence for $-\Delta u + \lambda u - V u = |u|^{p-2} u$ on $\mathbb{R}^N$.
- `TauCeti.estebanLions_monotone_nonexistence_of_nonpos`: sign-dual Esteban--Lions nonexistence for $-\Delta u + \lambda u + V u = |u|^{p-2} u$ when $\partial_\nu V \le 0$ a.e.
- `TauCeti.not_isAutonomousGroundStateAt_of_nonpos`: frequency-positivity separation for autonomous ground-state configurations.
- `TauCeti.autonomousLimitSol_eq_zero_of_nonpos_freq`: nonpositive-frequency vanishing ($v = 0$) for every energy-subcritical autonomous whole-space weak solution at $\lambda \le 0$.
- `TauCeti.exists_massSphere_strict_lowerBound`, `TauCeti.exists_fixedFreq_nehari_action_lowerBound`: unconditional constrained mass-sphere lower bounds with strict non-attainment and fixed-frequency Nehari action identities and lower bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / AutonomousGroundState. (9 declarations; Berestycki & Lions 1983; Kwong 1989; Cazenave & Lions 1982; Esteban & Lions 1982)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Esteban & Lions 1982](https://doi.org/10.1017/s0308210500031607), *Existence and non-existence results for semilinear elliptic problems in unbounded domains*


### Benci--Cerami Profile-Splitting Theorem and Precompactness Corollaries

`PaperLib.Analysis.SemilinearEllipticSplitting.BenciCeramiSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/BenciCeramiSplitting.lean) · 11 public theorems · 0 definitions · 366 lines

Flags: 2 results depend on megatheorems

Pure-proof under standard Lean axioms of the Benci--Cerami / Struwe Palais--Smale profile-splitting theorem for stationary focusing nonlinear Schrödinger actions on open domains $\Omega \subseteq \mathbb{R}^N$ with compact topological frontier $\partial \Omega$, together with its standard consequences (exterior, whole-space, half-line, dual-norm, and Banach Fréchet specializations, negative-level exclusion, and ground-state action quantization / sub-ground-state strong $H_0^1(\Omega)$ precompactness).

**Main declarations**

- `TauCeti.benciCerami_profileSplitting`: theorem under standard Lean axioms establishing Benci--Cerami multi-bubble profile decomposition for every energy-subcritical weak Palais--Smale sequence at positive frequency $\lambda > 0$ on a compact-frontier open domain $\Omega \subseteq \mathbb{R}^N$ with an admissible potential $V$.
- `TauCeti.schrodingerAction_eq_of_isWeakSchrodingerSol`, `TauCeti.schrodingerAction_nonneg_of_isWeakSchrodingerSol`, `TauCeti.IsBenciCeramiDecompAt.level_nonneg`: proved under standard Lean axioms, Nehari action formula and nonnegativity.
- `TauCeti.benciCerami_profileSplitting_of_isExteriorOrWholeDomain`, `TauCeti.benciCerami_profileSplitting_fin_one_halfLine`: unconditional exterior, whole-space, and one-dimensional upper/lower half-line profile-splitting specializations.
- `TauCeti.benciCerami_profileSplitting_of_dual_tendsto_zero`, `TauCeti.benciCerami_profileSplitting_of_hasFDerivAt`: unconditional dual-operator and Banach Fréchet Palais--Smale profile-splitting specializations on compact-frontier domains.
- `TauCeti.not_isWeakPalaisSmaleSeq_of_level_neg`, `TauCeti.exists_groundStateAction_benciCerami_quantization`, `TauCeti.exists_subGroundState_tendsto_subseq`: negative-level exclusion, action quantization $c \ge E_\lambda(u_0) + h\,c_\infty(\lambda) \ge h\,c_\infty(\lambda) \ge 0$, and unconditional sub-ground-state strong $H_0^1(\Omega)$ precompactness.

**Literature-linked results**

- *theorem, close match* — Megatheorem corollary in SemilinearEllipticSplitting / BenciCeramiSplitting: exists_groundStateAction_benciCerami_quantization. (1 declaration; Benci & Cerami 1987; Struwe 1984; Lions 1984)
- *theorem, close match* — Megatheorem corollary in SemilinearEllipticSplitting / BenciCeramiSplitting: exists_subGroundState_tendsto_subseq. (1 declaration; Benci & Cerami 1987; Struwe 1984; Lions 1984)
- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / BenciCeramiSplitting. (9 declarations; Benci & Cerami 1987; Struwe 1984; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Struwe 1984](https://doi.org/10.1007/bf01174186), *A global compactness result for elliptic boundary value problems involving limiting nonlinearities*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*


### Kwong Shooting Trichotomy and Exponential Decay

`PaperLib.Analysis.SemilinearEllipticSplitting.BlShooting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/BlShooting.lean) · 9 public theorems · 3 definitions · 1,115 lines

For all dimensions $N \ge 1$ and superlinear exponents $p > 2$, this module establishes the shooting trichotomy `(1, ∞) = shootNeg ⊔ shootGround ⊔ shootPos`, openness of `shootNeg` and `shootPos`, backwards ODE uniqueness at interior zeros/critical points, and exponential decay of every ground-state trajectory `α ∈ shootGround`.

**Public declarations** (extracted from source; the module docstring lists none)

`shootNeg`, `shootPos`, `shootGround`, `shoot_trichotomy`, `isOpen_shootNeg`, `isOpen_shootPos`, `radU_exp_decay_of_mem_shootGround`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / BlShooting. (9 declarations; Kwong 1989; Coffman 1972; McLeod & Serrin 1987)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Coffman 1972](https://doi.org/10.1007/bf00250684), *Uniqueness of the ground state solution for Δu − u + u³ = 0 and a variational characterization of other solutions*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*


### Weak Compactness and Brezis--Lieb Splitting

`PaperLib.Analysis.SemilinearEllipticSplitting.BrezisLieb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/BrezisLieb.lean) · 15 public theorems · 2 definitions · 1,435 lines

Hilbert weak sequential compactness and norm splitting on `H₀¹(Ω)` and `H¹(ℝ^N)`, local strong `L²` convergence and diagonal a.e. convergence subsequences, weak nullity of receding translations, and the Brezis--Lieb lemma plus Nemytskii derivative splitting for `|u|^{p-2} u`.

**Main declarations**

- `TauCeti.exists_weak_tendsto_subseq`, `TauCeti.tendsto_toWeakSpace_translateUniv_zero`, `TauCeti.tendsto_setIntegral_sq_sub_zero_of_weak`, `TauCeti.exists_subseq_ae_tendsto_of_weak`: weak compactness, receding translations, local Rellich convergence, and a.e. subsequences.
- `TauCeti.brezisLieb_tendsto`, `TauCeti.nemytskii_integrable_and_bound`, `TauCeti.nemytskii_splitting_dual`, `TauCeti.nemytskii_weak_tendsto`: Brezis--Lieb and Nemytskii derivative splitting.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / BrezisLieb. (15 declarations; Brézis & Lieb 1983; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*


### Iterative Bubble Extraction and Finite Termination for Benci--Cerami Splitting

`PaperLib.Analysis.SemilinearEllipticSplitting.BubbleExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/BubbleExtraction.lean) · 1 public theorems · 2 definitions · 1,333 lines

Complete proof of the Benci--Cerami / Struwe Palais--Smale profile-splitting theorem `TauCeti.benciCerami_profileSplitting_proof` on open domains $\Omega \subseteq \mathbb{R}^N$ with compact topological frontier $\partial \Omega$.

**Public declarations** (extracted from source; the module docstring lists none)

`benciCerami_profileSplitting_proof`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / BubbleExtraction. (1 declaration; Benci & Cerami 1987; Struwe 1984; Lions 1984; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Struwe 1984](https://doi.org/10.1007/bf01174186), *A global compactness result for elliptic boundary value problems involving limiting nonlinearities*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*


### Exterior Domains, Compact-Frontier Domains, and Focusing Critical Exponents

`PaperLib.Analysis.SemilinearEllipticSplitting.Defs.Domain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/Defs/Domain.lean) · 47 public theorems · 8 definitions · 332 lines

Geometric domain predicates and critical power-law scaling exponents for stationary focusing nonlinear Schrödinger equations $-\Delta u + \lambda u + V(x) u = |u|^{p-2} u$ on open domains $\Omega \subseteq \mathbb{R}^N$.

**Main declarations**

- `TauCeti.IsExteriorOrWholeDomain`, `TauCeti.IsCompactFrontierOpenDomain`: exterior or whole-space domains and open domains with compact topological frontier in $\mathbb{R}^N$, together with non-vacuity and separation witnesses.
- `TauCeti.massCriticalExponent`, `TauCeti.massSubcriticalScaleExp`, `TauCeti.sobolevCriticalExp`: mass-critical ($L^2$-critical) exponent $2_c(N) = 2 + 4 / N$, mass-subcritical scaling exponent $s(N, p)$, and Sobolev $H^1$-critical exponent $2^*(N) = 2 N / (N - 2)$.
- `TauCeti.IsMassSubcritical`, `TauCeti.IsEnergySubcritical`: mass-subcritical and energy-subcritical power regimes, algebraic identities, inclusion, and witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / Defs / Domain. (47 declarations; Benci & Cerami 1987; Weinstein 1983; Berestycki & Lions 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*


### Mass Spheres, Focusing Schrödinger Energies, Weak Solutions, and the Nehari Manifold

`PaperLib.Analysis.SemilinearEllipticSplitting.Defs.Energy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/Defs/Energy.lean) · 51 public theorems · 8 definitions · 760 lines

Variational functionals and weak-solution predicates for stationary focusing nonlinear Schrödinger equations $-\Delta u + \lambda u + V(x) u = |u|^{p-2} u$ on homogeneous Dirichlet Sobolev spaces $H_0^1(\Omega) = W_0^{1,2}(\Omega)$ over open domains $\Omega \subseteq \mathbb{R}^N$.

**Main declarations**

- `TauCeti.massSphere`: the $L^2(\Omega)$-mass sphere $S_\rho(\Omega)$, with non-vacuity, zero exclusion, oddness, zero-extension, translation, and fiber-dilation invariances.
- `TauCeti.autonomousEnergy`, `TauCeti.autonomousAction`: autonomous focusing energy $E_\infty$ and action $E_{\lambda,\infty}$ with zero, oddness, translation, zero-extension, and fiber-dilation formulas.
- `TauCeti.schrodingerEnergy`, `TauCeti.schrodingerAction`: potential-perturbed focusing energy $E$ and action $E_\lambda$, additive decompositions over $E_\infty$ / $E_{\lambda,\infty}$, and nonnegative-potential monotonicity.
- `TauCeti.IsWeakSchrodingerSol`, `TauCeti.IsAutonomousLimitSol`, `TauCeti.IsMassNehariMember`, `TauCeti.IsWeakSchrodingerSol.nehari_eq`: weak Dirichlet solutions, autonomous whole-space solutions, Nehari manifold membership, the Nehari identity, and non-vacuity/separation witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / Defs / Energy. (51 declarations; Berestycki & Lions 1983; Cazenave & Lions 1982; Benci & Cerami 1987)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*


### Homogeneous Dirichlet Sobolev Symmetries: Extension, Translations, and Dilations

`PaperLib.Analysis.SemilinearEllipticSplitting.Defs.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/Defs/Symmetry.lean) · 29 public theorems · 6 definitions · 507 lines

Algebraic bridges, value-map injectivity, zero-extension indicator formulas, spatial translations, spatial dilations, and $L^2$-norm-preserving fiber dilations on homogeneous Dirichlet Sobolev spaces $H_0^1(\Omega) = W_0^{1,2}(\Omega)$ and whole-space $H^1(\mathbb{R}^N) = W_0^{1,2}(\mathbb{R}^N)$.

**Main declarations**

- `TauCeti.W1p.inner_gradient_eq_setIntegral`, `TauCeti.W1p0.ext_value`, `TauCeti.W1p0.valueL_injective`, `TauCeti.W1p0.value_extendByZeroL_top_ae`, `TauCeti.W1p0.gradient_extendByZeroL_top_ae`, `TauCeti.W1p0.norm_sq_eq`: weak-gradient $L^2$ set-integral pairing, injectivity of the $H_0^1(\Omega) \to L^2(\Omega)$ value map, zero-extension indicator formulas, and the $H_0^1(\Omega)$ graph-norm identity.
- `TauCeti.W1p0.translateUniv`: whole-space spatial translation linear isometry $T_y : H^1(\mathbb{R}^N) \simeq_{\ell i} H^1(\mathbb{R}^N)$ sending $u$ to $x \mapsto u(x - y)$, with a.e. value/gradient formulas, group action laws, and $L^2$/$L^p$ invariances.
- `TauCeti.W1p0.dilateUniv`: whole-space spatial dilation continuous linear isomorphism $D_t : H^1(\mathbb{R}^N) \simeq_L H^1(\mathbb{R}^N)$ sending $u$ to $x \mapsto u(t x)$ ($t > 0$), with a.e. value/gradient formulas, multiplicative group laws, and Jacobian scaling identities.
- `TauCeti.W1p0.fiberDilateUniv`: $L^2$-norm-preserving fiber dilation $u_t = t^{N/2} D_t u \in H^1(\mathbb{R}^N)$ ($t > 0$) with exact value and gradient norm laws.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / Defs / Symmetry. (29 declarations; Cazenave & Lions 1982; Weinstein 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*


### Esteban--Lions Directional Virial Identity and Local Elliptic Bound

`PaperLib.Analysis.SemilinearEllipticSplitting.DirectionalVirial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/DirectionalVirial.lean) · 1 public theorems · 0 definitions · 1,072 lines

Establishes `exists_c1h2_zeroSet_pos_and_laplacian_bound`: positive zero-set measure and local Laplacian bound for $C^1 \cap H^2$ whole-space weak NLS solutions under monotone potentials.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_c1h2_zeroSet_pos_and_laplacian_bound`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / DirectionalVirial. (1 declaration; Esteban & Lions 1982; Garofalo & Lin 1986; Garofalo & Lin 1987)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Esteban & Lions 1982](https://doi.org/10.1017/s0308210500031607), *Existence and non-existence results for semilinear elliptic problems in unbounded domains*; [Garofalo & Lin 1986](https://doi.org/10.1512/iumj.1986.35.35015), *Monotonicity properties of variational integrals, A_p weights and unique continuation*; [Garofalo & Lin 1987](https://doi.org/10.1002/cpa.3160400305), *Unique continuation for elliptic operators: A geometric-variational approach*


### Compact-Frontier Domain Shifting, Limit Equations, and Palais--Smale Bounds

`PaperLib.Analysis.SemilinearEllipticSplitting.DomainShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/DomainShift.lean) · 12 public theorems · 5 definitions · 697 lines

Geometric ball-absorption estimates on compact-frontier open domains $\Omega \subseteq \mathbb{R}^N$, whole-space test-function shifting into $H_0^1(\Omega)$, passage to autonomous whole-space limit solutions along receding translations, positive energy-norm gaps for nontrivial autonomous solutions, and uniform $H_0^1(\Omega)$ boundedness of weak Palais--Smale sequences.

**Main declarations**

- `SemilinearEllipticSplitting.DomainShift.autonomousResidual`: autonomous Euler--Lagrange pairing $\langle \nabla u, \nabla \psi \rangle + \lambda \langle u, \psi \rangle - \int_{\mathbb{R}^N} |u|^{p-2} u \psi \, dx$ on $H^1(\mathbb{R}^N)$.
- `SemilinearEllipticSplitting.DomainShift.eventually_ball_subset_of_compactFrontier`: receding centers whose unit balls meet a compact-frontier open domain $\Omega$ eventually absorb arbitrarily large metric balls inside $\Omega$.
- `SemilinearEllipticSplitting.DomainShift.exists_approx_translateUniv_extendByZeroL`: strong $H^1(\mathbb{R}^N)$ approximation of receding whole-space translates $T_{z_n} w$ by zero-extensions from $H_0^1(\Omega)$.
- `SemilinearEllipticSplitting.DomainShift.isAutonomousLimitSol_of_translate_weak_ae`: weak and a.e. limits of recentered asymptotically critical remainders solve $-\Delta w + \lambda w = |w|^{p-2} w$ on $\mathbb{R}^N$.
- `SemilinearEllipticSplitting.DomainShift.exists_norm_sq_pos_of_isAutonomousLimitSol`: uniform positive lower bound on $\|w\|^2$ for nontrivial autonomous whole-space solutions.
- `SemilinearEllipticSplitting.DomainShift.exists_norm_le_of_isWeakPalaisSmaleSeq`: uniform $H_0^1(\Omega)$ boundedness of weak Palais--Smale sequences at positive frequency $\lambda > 0$ with nonnegative admissible potential.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / DomainShift. (12 declarations; Benci & Cerami 1987; Struwe 1984; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Struwe 1984](https://doi.org/10.1007/bf01174186), *A global compactness result for elliptic boundary value problems involving limiting nonlinearities*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*


### Euler--Lagrange Equation and Modulus Symmetry for Mass-Sphere Minimizers

`PaperLib.Analysis.SemilinearEllipticSplitting.EulerLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/EulerLagrange.lean) · 6 public theorems · 1 definitions · 620 lines

Every minimizer of $E_\infty$ on the $L^2$-mass sphere $S_\rho(\mathbb{R}^N)$ satisfies the autonomous focusing NLS Euler--Lagrange equation $-\Delta u + \lambda u = |u|^{p-2} u$ weakly with strictly positive Lagrange multiplier $\lambda > 0$. Moreover, the pointwise absolute value $|u|$ belongs to $H^1(\mathbb{R}^N)$, preserves $S_\rho(\mathbb{R}^N)$, does not increase $E_\infty$, and for any minimizer $u$ solves the same equation with the same frequency $\lambda > 0$.

**Main declarations**

- `TauCeti.exists_pos_freq_isAutonomousLimitSol_of_minimizer`: Euler--Lagrange equation with $\lambda > 0$ for every mass-sphere minimizer.
- `TauCeti.absW1p0`: pointwise absolute value $|u| \in H^1(\mathbb{R}^N)$.
- `TauCeti.value_absW1p0_ae`, `TauCeti.norm_value_absW1p0`, `TauCeti.norm_gradient_absW1p0_le`, `TauCeti.autonomousEnergy_absW1p0_le`: $L^2$, Dirichlet, and energy properties of `absW1p0`.
- `TauCeti.absW1p0_minimizer_and_sol`: minimizer and Euler--Lagrange preservation under `absW1p0`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / EulerLagrange. (6 declarations; Cazenave & Lions 1982; Berestycki & Lions 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Giusti 2003](https://doi.org/10.1142/5002), *Direct Methods in the Calculus of Variations*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*


### Almgren--Garofalo--Lin Frequency Monotonicity

`PaperLib.Analysis.SemilinearEllipticSplitting.FrequencyMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/FrequencyMonotonicity.lean) · 4 public theorems · 0 definitions · 942 lines

Proves `zero_on_ball_of_sphere_sq_eq_zero`, `frequency_mono_on_pos_sphere`, `sphere_sq_growth_bound`, and `ball_sq_doubling_and_reverse_poincare` for $|\Delta u| \le M|u|$.

**Public declarations** (extracted from source; the module docstring lists none)

`zero_on_ball_of_sphere_sq_eq_zero`, `frequency_mono_on_pos_sphere`, `sphere_sq_growth_bound`, `ball_sq_doubling_and_reverse_poincare`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / FrequencyMonotonicity. (4 declarations; Garofalo & Lin 1986; Garofalo & Lin 1987; Jerison & Kenig 1985)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Garofalo & Lin 1986](https://doi.org/10.1512/iumj.1986.35.35015), *Monotonicity properties of variational integrals, A_p weights and unique continuation*; [Garofalo & Lin 1987](https://doi.org/10.1002/cpa.3160400305), *Unique continuation for elliptic operators: A geometric-variational approach*; [Jerison & Kenig 1985](https://doi.org/10.2307/1971205), *Unique Continuation and Absence of Positive Eigenvalues for Schrodinger Operators*


### Autonomous Ground-State Configurations and Mass-Subcritical Rescaling Definitions

`PaperLib.Analysis.SemilinearEllipticSplitting.GroundState.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/GroundState/Defs.lean) · 15 public theorems · 6 definitions · 256 lines

Autonomous radial positive ground-state configurations $(w, w_{\mathrm{rad}}, m, \lambda_\infty, c_1)$ for the translation-invariant focusing nonlinear Schrödinger equation $-\Delta w + \lambda_\infty w = |w|^{p-2} w$ on $\mathbb{R}^N$, together with the mass-subcritical rescaled family ($w_{k\rho^2}$, $w_{k\rho^2,\mathrm{rad}}$, $m_{k\rho^2}$, $\lambda_{k\rho^2}$, $c_k$) and its definitional and normalization APIs.

**Main declarations**

- `TauCeti.IsAutonomousGroundStateAt`: autonomous radial positive ground-state configuration $(w, w_{\mathrm{rad}}, m, \lambda_\infty, c_1)$ at exponent $p$ and mass $\rho$ on $\mathbb{R}^N$.
- `TauCeti.rescaledGroundState`, `TauCeti.rescaledGroundStateRad`, `TauCeti.rescaledGroundStateEnergy`, `TauCeti.rescaledGroundStateFreq`, `TauCeti.rescaledYukawaPrefactor`: mass-subcritical rescaled ground-state family and its radial profile, energy, frequency, and Yukawa prefactor, with `_def`, `_one`, and a.e. value lemmas.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / GroundState / Defs. (15 declarations; Berestycki & Lions 1983; Cazenave & Lions 1982; Kwong 1989)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*


### Mass-Subcritical Ground-State Rescaling and Vector Yukawa Gradient Asymptotics

`PaperLib.Analysis.SemilinearEllipticSplitting.GroundState.Rescaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/GroundState/Rescaling.lean) · 13 public theorems · 0 definitions · 691 lines

Unconditional mass-subcritical rescaling laws for autonomous whole-space focusing nonlinear Schrödinger ground states on $\mathbb{R}^N$, together with Yukawa prefactor limits, scalar radial decay, and vector Yukawa gradient asymptotics as $\|x\| \to \infty$.

**Main declarations**

- `TauCeti.IsAutonomousGroundStateAt.rescaled_mem_massSphere`, `TauCeti.IsAutonomousGroundStateAt.rescaled_isAutonomousLimitSol`, `TauCeti.IsAutonomousGroundStateAt.rescaled_freq_pos`, `TauCeti.IsAutonomousGroundStateAt.rescaled_bddBelow`, `TauCeti.IsAutonomousGroundStateAt.autonomousEnergy_rescaledGroundState`, `TauCeti.IsAutonomousGroundStateAt.sInf_autonomousEnergy_rescaled`, `TauCeti.IsAutonomousGroundStateAt.rescaled_energy_neg`: exact mass-subcritical rescaling laws.
- `TauCeti.tendsto_rescaledYukawaPrefactor_one`, `TauCeti.IsMassSubcritical.tendsto_rescaledYukawaPrefactor_zero_right`, `TauCeti.IsAutonomousGroundStateAt.tendsto_rescaledGroundStateRad_yukawa`, `TauCeti.IsAutonomousGroundStateAt.tendsto_deriv_rescaledGroundStateRad_yukawa`, `TauCeti.IsAutonomousGroundStateAt.tendsto_gradient_yukawa`, `TauCeti.IsAutonomousGroundStateAt.tendsto_gradient_rescaled_yukawa`: Yukawa prefactor limits, scalar radial decay, and vector Yukawa gradient asymptotics on $\mathbb{R}^N$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / GroundState / Rescaling. (13 declarations; Berestycki & Lions 1983; Cazenave & Lions 1982; Kwong 1989)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*


### Classical $C^2$ Regularity, Decay, and Positivity of Semilinear Elliptic Ground States

`PaperLib.Analysis.SemilinearEllipticSplitting.GroundStateRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/GroundStateRegularity.lean) · 5 public theorems · 2 definitions · 1,499 lines

Every Sobolev-subcritical weak solution $u \in H^1(\mathbb{R}^N)$ of $-\Delta u + \lambda u = |u|^{p-2} u$ ($N \ge 1$, $\lambda > 0$, $2 < p$, and $p < 2N/(N - 2)$ when $N \ge 3$) admits a globally $C^2$ classical representative $g$ with $g = u$ and $\nabla g = \nabla u$ almost everywhere, solving $-\Delta g + \lambda g = |g|^{p-2} g$ pointwise and decaying to $0$ at infinity. Nonnegative nontrivial classical solutions (for any $N \in \mathbb{N}$ and $\lambda > 0$) are strictly positive everywhere and (for $p > 2$ and decaying solutions) decay exponentially at any rate $c \in (0, \sqrt{\lambda})$. In the mass-subcritical regime $2 < p < 2 + 4/N$, every mass-sphere minimizer is sign-definite (either strictly positive or strictly negative everywhere). All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Analysis.SemilinearEllipticSplitting.exists_c2_rep_of_weak_sol`: $C^2$ classical representative, pointwise PDE, weak-gradient agreement, and decay at infinity for every Sobolev-subcritical weak solution $u \in H^1(\mathbb{R}^N)$ of $-\Delta u + \lambda u = |u|^{p-2} u$.
- `PaperLib.Analysis.SemilinearEllipticSplitting.exists_c2_rep_of_isAutonomousLimitSol`: specialization to `TauCeti.IsAutonomousLimitSol` in the energy-subcritical regime.
- `PaperLib.Analysis.SemilinearEllipticSplitting.exists_exp_decay_of_c2_pos_sol`: exponential decay at any rate $c \in (0, \sqrt{\lambda})$ for nonnegative decaying $C^2$ solutions ($p > 2$).
- `PaperLib.Analysis.SemilinearEllipticSplitting.pos_of_nonneg_nonzero_c2_sol`: strict positivity of nonnegative nontrivial $C^2$ solutions via the strong minimum principle.
- `PaperLib.Analysis.SemilinearEllipticSplitting.sign_definite_c2_rep_of_minimizer`: sign definiteness and strictly positive or negative $C^2$ representative for every mass-sphere minimizer ($2 < p < 2 + 4/N$).

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / GroundStateRegularity. (5 declarations; Berestycki & Lions 1983; Gidas, Ni & Nirenberg 1979; Moser 1960)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Gidas, Ni & Nirenberg 1979](https://doi.org/10.1007/bf01221125), *Symmetry and related properties via the maximum principle*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*


### Connected-Domain Harnack Strict Positivity for Elliptic Supersolutions

`PaperLib.Analysis.SemilinearEllipticSplitting.HarnackPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/HarnackPositivity.lean) · 5 public theorems · 2 definitions · 1,091 lines

Proves bounded $H^1(\Omega)$ product and exponential composition rules, connected-domain strict positivity for continuous representatives of nonnegative local weak elliptic supersolutions of $-\Delta u + c(x) u \ge 0$ in dimension $N \ge 1$ with $c_+ \in L_{\mathrm{loc}}^q(\Omega)$ ($q > \max(1, N / 2)$), and its specialization to weak solutions $u \in H_0^1(\Omega)$ of $-\Delta u + \lambda u + V(x) u = |u|^{p-2} u$ ($N \ge 2$, $p > 2$, $V \in L_{\mathrm{loc}}^q$, $q > N / 2$).

**Main declarations**

- `PaperLib.Analysis.SemilinearEllipticSplitting.exists_w1p_mul_of_ae_abs_le`: bounded product rule in $H^1(\Omega)$ with weak Leibniz formula.
- `PaperLib.Analysis.SemilinearEllipticSplitting.exists_w1p_exp_of_ae_abs_le`: bounded exponential composition in $H^1(\Omega)$ on finite-measure domains.
- `PaperLib.Analysis.SemilinearEllipticSplitting.weakSupersol_pos_of_preconnected`: connected-domain strict positivity for weak elliptic supersolutions $-\Delta u + c(x) u \ge 0$ with $c_+ \in L_{\mathrm{loc}}^q(\Omega)$, $q > \max(1, N / 2)$.
- `PaperLib.Analysis.SemilinearEllipticSplitting.weakLinearSupersol_pos_of_preconnected`: linear supersolution form for $c \in L_{\mathrm{loc}}^q(\Omega)$, $q > \max(1, N / 2)$.
- `PaperLib.Analysis.SemilinearEllipticSplitting.weakSchrodingerSol_pos_of_preconnected`: connected-domain strict positivity for continuous representatives of nonnegative weak Schrödinger solutions.

**Literature-linked results**

- *theorem, close match* — Bounded Sobolev calculus and Moser-Trudinger-Stampacchia Harnack strict positivity for weak elliptic supersolutions. (5 declarations; Moser 1961; Trudinger 1967; Stampacchia 1965)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Moser 1961](https://doi.org/10.1002/cpa.3160140329), *On Harnack's theorem for elliptic differential equations*; [Trudinger 1967](https://doi.org/10.1002/cpa.3160200406), *On Harnack type inequalities and their application to quasilinear elliptic equations*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Elliptic Regularity, Positivity, Decay, and 1D Classification

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongEllipticReg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongEllipticReg.lean) · 5 public theorems · 5 definitions · 1,498 lines

Moser $L^s$ bootstrap, De Giorgi--Schauder $C^2$ regularity, strong positivity, exponential decay for positive whole-space weak solutions of $-\Delta u + u = |u|^{p-2} u$ in the energy-subcritical regime, together with the explicit hyperbolic-secant classification in dimension $N = 1$.

**Main declarations**

- `TauCeti.kwong_classical_regularity_one`: every nonzero a.e.-nonnegative weak solution at $\lambda = 1$ admits a globally positive $C^2$ representative solving $-\Delta g + g = g^{p-1}$ classically with exponential decay at infinity.
- `TauCeti.kwongSechProfile`: the explicit 1D ground-state radial profile $r \mapsto (p/2)^{1/(p-2)} \cosh\bigl(\tfrac{p-2}{2} r\bigr)^{-2/(p-2)}$.
- `TauCeti.kwong_unique_one_dim`: in dimension $N = 1$, every positive decaying $C^2$ solution of $-\Delta g + g = g^{p-1}$ is a translate of `kwongSechProfile`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongEllipticReg. (5 declarations; Berestycki & Lions 1983; Kwong 1989; Moser 1960)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*


### Exact Frequency Rescaling for Autonomous Elliptic Solutions

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongFreqScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongFreqScale.lean) · 10 public theorems · 1 definitions · 429 lines

Exact scaling bijection $S_\lambda u(x) = \lambda^{1/(p-2)} u(\sqrt{\lambda}\,x)$ transferring weak solutions, Nehari manifold membership, autonomous actions, translations, signs, and nonnegativity between $\lambda = 1$ and arbitrary $\lambda > 0$.

**Main declarations**

- `TauCeti.kwongScaleSol`: frequency-rescaling map $S_\lambda u$.
- `TauCeti.kwong_scaleSol_autonomousAction`: exact action scaling law.
- `TauCeti.kwong_scaleSol_isMassNehariMember_iff`: invariance of Nehari membership.
- `TauCeti.kwong_scaleSol_isAutonomousLimitSol_iff`: invariance of autonomous weak solutions.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongFreqScale. (10 declarations; Kwong 1989; Cazenave & Lions 1982)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*


### Method of Moving Planes for Positive Decaying Solutions

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongMovingPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongMovingPlanes.lean) · 1 public theorems · 4 definitions · 752 lines

Alexandrov--Serrin--Gidas--Ni--Nirenberg moving-plane symmetry for positive decaying $C^2$ solutions of $-\Delta g + g = g^{p-1}$ on $\mathbb{R}^N$ ($N \ge 2$, $p > 2$).

**Main declarations**

- `TauCeti.kwong_movingPlanes_radial`: every positive decaying $C^2$ solution of $-\Delta g + g = g^{p-1}$ on $\mathbb{R}^N$ ($N \ge 2$, $p > 2$) with exponential decay is radially symmetric and strictly radially decreasing about some center $y \in \mathbb{R}^N$, with radial profile solving $u'' + \frac{N-1}{r} u' - u + u^{p-1} = 0$, $u'(0) = 0$, and exponential decay of both $u$ and $|u'|$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongMovingPlanes. (1 declaration; Gidas, Ni & Nirenberg 1979; Serrin 1971; Kwong 1989)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Gidas, Ni & Nirenberg 1979](https://doi.org/10.1007/bf01221125), *Symmetry and related properties via the maximum principle*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*


### Kwong Shooting Partition for the Radial Ground-State ODE

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongRadialODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongRadialODE.lean) · 9 public theorems · 4 definitions · 1,256 lines

Establishes the shooting partition $(1, \infty) = N \sqcup P \sqcup G$ for radial solutions of $u'' + \frac{n}{r} u' - u + |u|^{q-1} u = 0$, openness and disjointness of $N$ and $P$, characterization of $G$ (positive strictly decreasing decaying solutions), and exponential decay on $G$.

**Public declarations** (extracted from source; the module docstring lists none)

`kwong_pow_mul_deriv_hasDerivAt`, `kwong_radialShot_mul_pow_hasDerivAt`, `kwong_gronwall_zero_of_ode`, `kwongNset`, `kwongPset`, `kwongGset`, `zero_notMem_kwongGset`, `kwong_Nset_isOpen`, `kwong_Pset_isOpen`, `kwong_Nset_disjoint_Pset`, `kwong_mem_Gset_of_not_mem`, `kwong_Gset_exp_decay`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongRadialODE. (9 declarations; Kwong 1989; Coffman 1972; McLeod & Serrin 1987)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Coffman 1972](https://doi.org/10.1007/bf00250684), *Uniqueness of the ground state solution for Δu − u + u³ = 0 and a variational characterization of other solutions*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*


### Global Radial Shooting Family and Linearized Variation

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongRadialShot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongRadialShot.lean) · 19 public theorems · 16 definitions · 1,498 lines

Global well-posedness, uniqueness, Lipschitz dependence on the initial value $\alpha$, and $C^1$ linearized variation $v = \partial_\alpha u$ for the radial elliptic ODE $$u''(r) + \frac{n}{r} u'(r) - u(r) + |u(r)|^{q-1} u(r) = 0, \qquad u(0) = \alpha,\; u'(0) = 0$$ with $n \in \mathbb{N}$ and $q > 1$.

**Main declarations**

- `TauCeti.kwongRadialNonlin`, `TauCeti.kwongRadialNonlinDeriv`, `TauCeti.kwongRadialPot`: the odd $C^1$ nonlinearity $f(t) = |t|^{q-1}t - t$, its derivative $f'(t) = q|t|^{q-1} - 1$, and its potential $F(t) = |t|^{q+1}/(q+1) - t^2/2$.
- `TauCeti.kwongRadialShot`, `TauCeti.kwongRadialShotDeriv`: global radial shooting solution $u(\cdot;\alpha)$ and its derivative $u'(\cdot;\alpha)$ on $[0, \infty)$.
- `TauCeti.kwong_radialShot_eq_of_contDiff`: uniqueness matching any $C^2$ radial solution.
- `TauCeti.kwong_radialShot_lipschitz`: local uniform Lipschitz dependence of $(u, u')$ on $\alpha$.
- `TauCeti.kwong_radialShot_exists_variation`: existence of the global linearized variation $(v, v') = (\partial_\alpha u, \partial_\alpha u')$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongRadialShot. (19 declarations; Kwong 1989; McLeod & Serrin 1987; Peletier & Serrin 1983)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*; [Peletier & Serrin 1983](https://doi.org/10.1007/bf00250651), *Uniqueness of positive solutions of semilinear equations in ℝ^n*


### Kwong's Non-Oscillation and Uniqueness Theorem for the Radial Ground-State ODE

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongShooting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongShooting.lean) · 2 public theorems · 0 definitions · 1,482 lines

Proves Kwong's (1989) uniqueness theorem for positive radial decaying solutions of $u'' + \frac{n}{r} u' - u + u^q = 0$ in the energy-subcritical regime $\frac{n + 1}{q + 1} > \frac{n - 1}{2}$, via Pohozaev positivity, monotonicity of $-r u' / u$, Wronskian non-oscillation of the shooting variation $v = \partial_\alpha u$, and shooting neighborhood separation.

**Public declarations** (extracted from source; the module docstring lists none)

`kwong_Gset_subsingleton`, `kwong_radialODE_unique`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongShooting. (2 declarations; Kwong 1989; McLeod & Serrin 1987; McLeod 1993)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*; [McLeod 1993](https://doi.org/10.1090/s0002-9947-1993-1201323-x), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n, II*


### Whole-Space Sobolev Embeddings and Lions' Vanishing Lemma

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongSobolevTools` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongSobolevTools.lean) · 6 public theorems · 3 definitions · 1,285 lines

Lattice unit-cube coverings of $\mathbb{R}^N$, bounded overlap estimates for lattice balls, whole-space Sobolev embeddings $H^1(\mathbb{R}^N) \hookrightarrow L^q(\mathbb{R}^N)$ in every dimension $N \ge 1$ up to the critical exponent $2^*(N)$, and Lions' vanishing lemma for bounded sequences in $H^1(\mathbb{R}^N)$.

**Main declarations**

- `TauCeti.kwongUnitCube`: lattice-shifted half-open unit cube $Q_k$.
- `TauCeti.kwongLatticePt`: integer lattice point $k \in \mathbb{Z}^N \subset \mathbb{R}^N$.
- `TauCeti.kwong_memLp_of_le_sobolevCritical`: whole-space Sobolev embedding $H^1(\mathbb{R}^N) \hookrightarrow L^q(\mathbb{R}^N)$ for $2 \le q \le 2^*(N)$ (and all $2 \le q < \infty$ when $N \le 2$).
- `TauCeti.kwong_lions_vanishing_exists_cube`: Lions' vanishing lemma extracting a lattice unit cube carrying a quantitative lower bound on $\|u\|_{L^2(Q_k)}$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongSobolevTools. (6 declarations; Lions 1984; Lions 1984; Lions 1985)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*; [Lions 1985](https://doi.org/10.4171/rmi/6), *The Concentration-Compactness Principle in the Calculus of Variations. The limit case, Part 1*


### Proof of Kwong's Fixed-Frequency Ground-State Uniqueness Theorem

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongUniqueProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongUniqueProof.lean) · 1 public theorems · 0 definitions · 630 lines

Assembles the energy-subcritical Nehari minimizer (`PaperLib.Analysis.PDE.NehariMinimization`), classical $C^2$ regularity, positivity, and 1D classification (`KwongEllipticReg`), Gidas--Ni--Nirenberg moving-plane radial symmetry (`KwongMovingPlanes`), Kwong's radial ODE shooting uniqueness (`KwongShooting`), and exact frequency rescaling (`KwongFreqScale`) to prove `TauCeti.kwong_fixedFreq_uniqueness_proof`.

**Main declarations**

- `TauCeti.kwong_fixedFreq_uniqueness_proof`: complete proof under standard Lean axioms of existence, $C^2$ strict radial monotonicity, positive orbital uniqueness up to translation, and Nehari action minimization with classification up to sign and translation for $-\Delta w + \lambda w = |w|^{p-2} w$ on $\mathbb{R}^N$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongUniqueProof. (1 declaration; Kwong 1989; Gidas, Ni & Nirenberg 1979; Berestycki & Lions 1983)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Gidas, Ni & Nirenberg 1979](https://doi.org/10.1007/bf01221125), *Symmetry and related properties via the maximum principle*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*


### Morse-Index-One Radial Ground-State Uniqueness (Kwong's Theorem)

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongUniqueness.lean) · 4 public theorems · 1 definitions · 1,231 lines

For all dimensions $N \ge 1$ and superlinear exponents $p > 2$, this module proves uniqueness of positive decreasing radial ground states $u$ of $$u''(r) + \frac{N - 1}{r} u'(r) = u(r) - u(r)^{p - 1}, \qquad u(0) = \alpha > 1,\quad u'(0) = 0,$$ among solutions whose linearized variation $\varphi = \partial_\alpha u$ has at most one zero on $(0, \infty)$.

**Main declarations**

- `TauCeti.local_shooting_of_morseOne_shootGround`: local shooting at any Morse-index-one ground-state parameter $\alpha \in \mathcal{G}$: $(\alpha - \varepsilon, \alpha) \subseteq$ $\mathcal{P}$ and $(\alpha, \alpha + \varepsilon) \subseteq \mathcal{N}_1$.
- `TauCeti.shootGround_unique_of_morseOne`: topological connectedness proof that any two Morse-index-one parameters $\alpha_1, \alpha_2 \in \mathcal{G}$ coincide.
- `TauCeti.radialGround_unique_of_morseOne`: uniqueness of $C^2$ positive strictly-decreasing Morse-index-one radial ground states on $[0, \infty)$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongUniqueness. (4 declarations; Kwong 1989; Coffman 1972; McLeod & Serrin 1987)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Coffman 1972](https://doi.org/10.1007/bf00250684), *Uniqueness of the ground state solution for Δu − u + u³ = 0 and a variational characterization of other solutions*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*


### Kwong Wronskian Identities and Clopenness of the One-Zero Crossing Set

`PaperLib.Analysis.SemilinearEllipticSplitting.KwongWronskian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/KwongWronskian.lean) · 13 public theorems · 4 definitions · 941 lines

For all dimensions $N \ge 1$ and superlinear exponents $p > 2$, this module establishes Kwong's weighted Wronskian identities for the radial shooting flow `radU` and its linearized variation `radPhi`, and proves that the one-zero crossing set `shootNegOne` ($\mathcal{N}_1$) is clopen in the crossing set `shootNeg` ($\mathcal{N}$).

**Main declarations**

- `TauCeti.radWronskian`, `TauCeti.hasDerivAt_wronskian_u_phi`, `TauCeti.exists_first_zero_radPhi_of_mem_shootGround`: weighted Wronskian $W(u, \varphi)$ and existence of the first zero $\tau_1 > 0$ of $\varphi$ for every $\alpha \in \mathcal{G}$.
- `TauCeti.kwongV`, `TauCeti.kwongV'`, `TauCeti.hasDerivAt_wronskian_kwongV_phi`, `TauCeti.kwong_wronskian_strictAnti`: Kwong's auxiliary function $v_k = r u' + k u$ and strict monotonicity of $W(v_{k_1}, \varphi)$ on $[\tau_1, T]$.
- `TauCeti.shootNegOne`, `TauCeti.isOpen_shootNegOne`, `TauCeti.isClosed_in_shootNeg_shootNegOne`: clopenness of the one-zero crossing set $\mathcal{N}_1$ in $\mathcal{N}$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / KwongWronskian. (13 declarations; Kwong 1989; Coffman 1972; McLeod 1993)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Coffman 1972](https://doi.org/10.1007/bf00250684), *Uniqueness of the ground state solution for Δu − u + u³ = 0 and a variational characterization of other solutions*; [McLeod 1993](https://doi.org/10.1090/s0002-9947-1993-1201323-x), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n, II*


### Localized Lions Non-Vanishing Estimate and Gagliardo--Nirenberg Inequality

`PaperLib.Analysis.SemilinearEllipticSplitting.LionsEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/LionsEstimate.lean) · 4 public theorems · 5 definitions · 1,195 lines

Localized Sobolev--Lions concentration estimates, global $H^1(\mathbb{R}^N) \hookrightarrow L^p(\mathbb{R}^N)$ embeddings, and the mass-subcritical Gagliardo--Nirenberg inequality on $\mathbb{R}^N$ for $N \ge 1$ and $2 < p < 2 + 4 / N$.

**Main declarations**

- `TauCeti.memLp_value_of_isMassSubcritical`, `TauCeti.integrable_abs_rpow_value_of_isMassSubcritical`: global $L^p(\mathbb{R}^N)$ membership and $|u|^p$-integrability for every $u \in H^1(\mathbb{R}^N)$ in the mass-subcritical regime.
- `TauCeti.exists_lions_nonvanishing_estimate`: Lions localized $L^2$-supremum bound controlling $\int_{\mathbb{R}^N} |u|^p \, dx$ by $\sup_{y \in \mathbb{R}^N} \int_{B(y, R)} |u|^2 \, dx$ and $\|u\|_{H^1(\mathbb{R}^N)}^2$.
- `TauCeti.exists_gagliardoNirenberg_massSubcritical`: mass-subcritical Gagliardo--Nirenberg inequality on $\mathbb{R}^N$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / LionsEstimate. (4 declarations; Lions 1984; Lions 1984; Weinstein 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*


### Global Sobolev Embeddings and Lions's Vanishing Lemma on `ℝ^N`

`PaperLib.Analysis.SemilinearEllipticSplitting.LionsVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/LionsVanishing.lean) · 8 public theorems · 3 definitions · 982 lines

Lattice ball-covering estimates on `ℝ^N`, global subcritical, critical (`N ≥ 3`), and Morrey (`N = 1`) Sobolev embeddings for `H¹(ℝ^N) = W_0^{1,2}(ℝ^N)`, and Lions's concentration-compactness vanishing lemma for energy-subcritical exponents `2 < p < 2*(N)`.

**Main declarations**

- `TauCeti.exists_global_subcritical_eLpNorm_le`, `TauCeti.memLp_value_of_subcritical_gain`, `TauCeti.exists_global_sobolev_rpow_le`: unified global subcritical Sobolev embeddings in every dimension `N ≥ 1`.
- `TauCeti.exists_global_critical_eLpNorm_le`, `TauCeti.exists_global_morrey_eLpNorm_top_le`: endpoint global Sobolev embeddings at `r = 2*(N)` (`N ≥ 3`) and `r = ∞` (`N = 1`).
- `TauCeti.exists_lions_vanishing_bound`, `TauCeti.tendsto_integral_abs_rpow_zero_of_vanishing`: Lions's vanishing lemma on `ℝ^N`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / LionsVanishing. (8 declarations; Lions 1984; Lions 1984; Lions 1985)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*; [Lions 1985](https://doi.org/10.4171/rmi/12), *The Concentration-Compactness Principle in the Calculus of Variations. The Limit Case, Part 2*


### Mass-Constrained Minimization for the Autonomous Focusing NLS

`PaperLib.Analysis.SemilinearEllipticSplitting.MassMinimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/MassMinimization.lean) · 6 public theorems · 2 definitions · 1,070 lines

Existence of mass-constrained energy minimizers for $E_\infty(u) = \frac{1}{2} \|\nabla u\|_{L^2}^2

**Main declarations**

- `TauCeti.exists_autonomousEnergy_coercive`: coercivity of $E_\infty$ on $S_\rho(\mathbb{R}^N)$.
- `TauCeti.bddBelow_autonomousEnergy_massSphere`: lower boundedness on $S_\rho(\mathbb{R}^N)$.
- `TauCeti.sInf_autonomousEnergy_massSphere_neg`: strict negativity $I(\rho) < 0$.
- `TauCeti.sInf_autonomousEnergy_massSphere_scaling`: exact scaling law for $I(\rho)$.
- `TauCeti.sInf_autonomousEnergy_strict_subadd`: strict subadditivity $I(\rho) < I(a) + I(b)$.
- `TauCeti.exists_massSphere_minimizer`: attainment of $I(\rho)$ on $S_\rho(\mathbb{R}^N)$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / MassMinimization. (6 declarations; Cazenave & Lions 1982; Lions 1984; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30422-x), *The concentration-compactness principle in the Calculus of Variations. The Locally compact case, part 2*


### Gidas–Ni–Nirenberg Moving-Planes Symmetry for Autonomous Ground States

`PaperLib.Analysis.SemilinearEllipticSplitting.MovingPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/MovingPlanes.lean) · 1 public theorems · 3 definitions · 901 lines

Every strictly positive $C^2$ decaying solution $g : \mathbb{R}^N \to \mathbb{R}$ ($N \ge 1$, $p > 2$, $\lambda > 0$) of $-\Delta g + \lambda g = |g|^{p-2} g$ is radially symmetric and strictly decreasing about a unique global maximizer $y \in \mathbb{R}^N$, with $C^2$ radial profile $w_{\mathrm{rad}}(r) = g(y + r e_0)$ satisfying $w_{\mathrm{rad}}'(0) = 0$ and the radial ODE $-w_{\mathrm{rad}}''(r) - \frac{N-1}{r} w_{\mathrm{rad}}'(r) + \lambda w_{\mathrm{rad}}(r) = w_{\mathrm{rad}}(r)^{p-1}$ for all $r > 0$.

**Main declarations**

- `TauCeti.exists_radial_profile_of_c2_pos_sol`: Gidas–Ni–Nirenberg radial symmetry, strict monotonicity, $C^2$ regularity, decay, and the radial ODE.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / MovingPlanes. (1 declaration; Gidas, Ni & Nirenberg 1979; Serrin 1971)

**Sources**: [Protter & Weinberger 1984](https://doi.org/10.1007/978-1-4612-5282-5), *Maximum Principles in Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Gidas, Ni & Nirenberg 1979](https://doi.org/10.1007/bf01221125), *Symmetry and related properties via the maximum principle*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*


### Newtonian Potential Integrability, Distributional Poisson Equation, and Hölder Estimates

`PaperLib.Analysis.SemilinearEllipticSplitting.NewtonianPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/NewtonianPotential.lean) · 8 public theorems · 0 definitions · 1,100 lines

Analytic estimates for the Newtonian potential $G_N \star g$ in dimensions $N \ge 3$ and the planar Newtonian potential $G_2 \star g$ on $\mathbb{C}$ with $L^r$ compactly supported sources.

**Main declarations**

- `TauCeti.integral_norm_rpow_compl_closedBall`: exact exterior radial integral of $\|x\|^s$ outside a closed ball for $s < -\dim E$.
- `TauCeti.integrableOn_abs_log_norm_rpow_closedBall`: integrability of $|\log \|z\||^q$ on any closed disc in $\mathbb{C}$ for $q > 0$.
- `TauCeti.locallyIntegrable_convolution_of_hasCompactSupport`: local integrability of $K \star g$ for locally integrable $K$ and integrable compactly supported $g$.
- `TauCeti.integral_laplacian_mul_newtonianKernel_convolution_of_integrable`: distributional Poisson identity $-\Delta (G_n \star g) = g$ for $n \ge 3$ and integrable compactly supported $g$.
- `TauCeti.integral_laplacian_mul_planarNewtonianKernel_convolution_of_integrable`: distributional Poisson identity $-\Delta (G_2 \star g) = g$ on $\mathbb{C}$ for integrable compactly supported $g$.
- `TauCeti.memLp_newtonianKernel_convolution`: Hardy–Littlewood–Sobolev $L^{nr/(n-2r)}$ estimate for $G_n \star g$ when $n \ge 3$ and $1 < r < n / 2$.
- `TauCeti.exists_holder_bound_newtonianKernel_convolution`: global $\alpha$-Hölder estimate for $G_n \star g$ when $n \ge 3$, $0 < \alpha < 1$, and $g \in L^{n/(2-\alpha)}(\mathbb{R}^n)$ has compact support.
- `TauCeti.exists_holder_bound_planarNewtonianKernel_convolution`: global $\alpha$-Hölder estimate for $G_2 \star g$ on $\mathbb{C}$ when $0 < \alpha < 1$ and $g \in L^{2/(2-\alpha)}(\mathbb{C})$ has compact support.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / NewtonianPotential. (8 declarations; Calderon & Zygmund 1956; Stampacchia 1965)

**Sources**: [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Calderon & Zygmund 1956](https://doi.org/10.2307/2372517), *On Singular Integrals*; [Stampacchia 1965](https://doi.org/10.5802/aif.204), *Le problème de Dirichlet pour les équations elliptiques du second ordre à coefficients discontinus*


### Morse Index One and Orbital Uniqueness of Mass-Sphere Ground States

`PaperLib.Analysis.SemilinearEllipticSplitting.OrbitalUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/OrbitalUniqueness.lean) · 2 public theorems · 0 definitions · 1,388 lines

This module proves that any rescaled positive radial mass-sphere minimizer at frequency $\lambda = 1$ has radial Morse index one (its linearized radial variation `radPhi` vanishes at most once on $(0, \infty)$), and deduces the existence of a canonical centered positive strictly decreasing $C^2$ radial mass-sphere minimizer together with full orbital uniqueness up to sign and spatial translation.

**Main declarations**

- `TauCeti.morseOne_of_rescaled_minimizer`: any frequency-$\lambda = 1$ radial mass-sphere minimizer satisfies the Kwong Morse-index-one non-oscillation property for `radPhi`.
- `TauCeti.exists_centered_radial_minimizer_and_orbital_uniqueness`: existence of a centered positive strictly-decreasing $C^2$ radial mass-sphere minimizer $(w, w_{\mathrm{rad}}, \lambda)$ and uniqueness of all mass-sphere minimizers up to sign and spatial translation.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / OrbitalUniqueness. (2 declarations; Kwong 1989; Cazenave & Lions 1982; Weinstein 1983)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*


### Global Boundedness of Autonomous Whole-Space Focusing NLS Solutions

`PaperLib.Analysis.SemilinearEllipticSplitting.PohozaevBoundedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/PohozaevBoundedness.lean) · 1 public theorems · 3 definitions · 893 lines

Establishes that every energy-subcritical autonomous whole-space weak solution $v \in H^1(\mathbb{R}^N)$ of $-\Delta v + \lambda v = |v|^{p-2} v$ is globally essentially bounded: there exists $M \ge 0$ such that $|v(x)| \le M$ for almost every $x \in \mathbb{R}^N$.

**Main declarations**

- `TauCeti.exists_ae_abs_value_le_of_isAutonomousLimitSol`: global $L^\infty$ bound for any energy-subcritical autonomous whole-space weak solution.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / PohozaevBoundedness. (1 declaration; Moser 1960; Brezis & Nirenberg 1983; Berestycki & Lions 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Moser 1960](https://doi.org/10.1002/cpa.3160130308), *A new proof of de Giorgi's theorem concerning the regularity problem for elliptic differential equations*; [Brezis & Nirenberg 1983](https://doi.org/10.1002/cpa.3160360405), *Positive solutions of nonlinear elliptic equations involving critical sobolev exponents*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*


### Pohozaev--Nehari Multiplier Identities, Strict Nehari Action Excess, and Constrained Lower Bounds

`PaperLib.Analysis.SemilinearEllipticSplitting.PohozaevNehari` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/PohozaevNehari.lean) · 12 public theorems · 0 definitions · 658 lines

Lagrange-multiplier energy identities and positivity for focusing nonlinear Schrödinger weak solutions on open domains $\Omega \subseteq \mathbb{R}^N$, the whole-space Pohozaev--Nehari--energy identity and ground-state frequency scaling in the mass-subcritical regime, non-strict and strict Nehari action comparisons against whole-space autonomous ground states, and the constrained lower bound and strict absence of $S_\rho(\Omega)$-minimizers.

**Main declarations**

- `TauCeti.IsWeakSchrodingerSol.lagrangeMultiplier_mul_sq`, `TauCeti.IsWeakSchrodingerSol.lagrangeMultiplier_pos`: Lagrange-multiplier energy identity and positivity for weak Schrödinger solutions on $S_\rho(\Omega)$.
- `TauCeti.pohozaev_nehari_mul_norm_value_sq_eq`, `TauCeti.pohozaev_nehari_norm_value_sq_eq_of_ne_zero`, `TauCeti.groundState_freq_eq_rpow_two_mul`, `TauCeti.groundState_freq_eq_rpow_of_sqrt`: unconditional Pohozaev--Nehari--energy identity, $L^2$-norm formula, and mass-subcritical ground-state frequency scaling laws.
- `TauCeti.autonomousAction_le_schrodingerAction_of_isMassNehariMember`, `TauCeti.autonomousAction_lt_schrodingerAction_of_isMassNehariMember`: non-strict and strict Nehari action comparisons against whole-space Nehari minimizers.
- `TauCeti.IsAutonomousGroundStateAt.le_schrodingerEnergy_of_mem_massSphere`, `TauCeti.IsAutonomousGroundStateAt.lt_schrodingerEnergy_of_mem_massSphere`, `TauCeti.IsAutonomousGroundStateAt.ne_schrodingerEnergy_of_mem_massSphere`, `TauCeti.IsAutonomousGroundStateAt.not_exists_massSphere_minimizer`: constrained lower bound and strict absence of $S_\rho(\Omega)$-minimizers.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / PohozaevNehari. (12 declarations; Berestycki & Lions 1983; Cazenave & Lions 1982; Brezis & Nirenberg 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Brezis & Nirenberg 1983](https://doi.org/10.1002/cpa.3160360405), *Positive solutions of nonlinear elliptic equations involving critical sobolev exponents*


### Whole-Space Pohozaev Virial Identity

`PaperLib.Analysis.SemilinearEllipticSplitting.PohozaevVirial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/PohozaevVirial.lean) · 1 public theorems · 6 definitions · 1,320 lines

Proves the whole-space Pohozaev identity for every energy-subcritical autonomous weak solution $v \in H^1(\mathbb{R}^N)$ of $-\Delta v + \lambda v = |v|^{p-2} v$: $$ \frac{N - 2}{2} \|\nabla v\|_{L^2(\mathbb{R}^N)}^2 + \frac{N}{2} \lambda \|v\|_{L^2(\mathbb{R}^N)}^2 = \frac{N}{p} \int_{\mathbb{R}^N} |v(x)|^p \, dx. $$

**Main declarations**

- `TauCeti.pohozaev_wholeSpace_identity_proof`: complete proof under standard Lean axioms of the whole-space Pohozaev virial identity.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / PohozaevVirial. (1 declaration; Berestycki & Lions 1983; Brezis & Nirenberg 1983; Esteban & Lions 1982)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Brezis & Nirenberg 1983](https://doi.org/10.1002/cpa.3160360405), *Positive solutions of nonlinear elliptic equations involving critical sobolev exponents*; [Esteban & Lions 1982](https://doi.org/10.1017/s0308210500031607), *Existence and non-existence results for semilinear elliptic problems in unbounded domains*


### Admissible Potential Continuity and Weak-to-Dual Compactness

`PaperLib.Analysis.SemilinearEllipticSplitting.PotentialCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/PotentialCompactness.lean) · 2 public theorems · 0 definitions · 838 lines

Global $L^q$ bilinear boundedness and weak-to-dual compactness for admissible nonnegative potentials $V \in L^q(\mathbb{R}^N)$ on $H^1(\mathbb{R}^N) = W_0^{1,2}(\mathbb{R}^N)$, proved under standard Lean axioms:

- `SemilinearEllipticSplitting.PotentialCompactness.exists_potential_mul_bound`: $(u, v) \mapsto V u v \in L^1(\mathbb{R}^N)$ with a uniform $H^1(\mathbb{R}^N)$ bilinear bound.
- `SemilinearEllipticSplitting.PotentialCompactness.exists_potential_weak_null_dual_bound`: if $v_n \rightharpoonup 0$ weakly in $H^1(\mathbb{R}^N)$, then $\sup_{\|w\| \le 1} \int_{\mathbb{R}^N} |V v_n w| \to 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_potential_mul_bound`, `exists_potential_weak_null_dual_bound`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / PotentialCompactness. (2 declarations; Benci & Cerami 1987; Lions 1984; Brézis & Lieb 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*; [Brézis & Lieb 1983](https://doi.org/10.1090/s0002-9939-1983-0699419-3), *A Relation Between Pointwise Convergence of Functions and Convergence of Functionals*


### Admissible Potentials, Palais--Smale Sequences, and Benci--Cerami Profile Splitting

`PaperLib.Analysis.SemilinearEllipticSplitting.ProfileSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/ProfileSplitting.lean) · 27 public theorems · 4 definitions · 508 lines

Admissible nonnegative potentials, weak-formulation Palais--Smale sequences, multi-bubble Benci--Cerami profile decompositions, zero-bubble strong $H_0^1(\Omega)$ precompactness, and dual and Banach Fréchet Palais--Smale bridges for stationary focusing nonlinear Schrödinger equations $-\Delta u + \lambda u + V(x) u = |u|^{p-2} u$ on homogeneous Dirichlet Sobolev spaces $H_0^1(\Omega) = W_0^{1,2}(\Omega)$.

**Main declarations**

- `PaperLib.IsAdmissiblePotential`: nonnegative potentials $V \in L^q(\mathbb{R}^N)$ at admissible exponents $q \ge \max(N / 2, 1)$ ($q \ne 1$ when $N = 2$, and $V(x) \to 0$ as $\|x\| \to \infty$ when $q = \infty$).
- `PaperLib.IsWeakPalaisSmaleSeq`: weak-formulation Palais--Smale sequences for `TauCeti.schrodingerAction` at level $c$ in $H_0^1(\Omega)$.
- `PaperLib.IsBenciCeramiDecompAt`, `PaperLib.HasBenciCeramiDecomp`: multi-bubble Benci--Cerami profile decompositions in $H^1(\mathbb{R}^N)$ with action and $L^2$-mass splitting.
- `PaperLib.IsBenciCeramiDecompAt.tendsto_norm_sub_zero_of_zero_bubbles`: unconditional strong $H_0^1(\Omega)$ convergence $u_{k(n)} \to u_0$ when the bubble count is $h = 0$.
- `PaperLib.isWeakPalaisSmaleSeq_of_dual_tendsto_zero`, `PaperLib.IsPalaisSmaleSeqAt.isWeakPalaisSmaleSeq`, `PaperLib.isWeakPalaisSmaleSeq_of_hasFDerivAt`: dual-operator and Banach Fréchet Palais--Smale bridges into `PaperLib.IsWeakPalaisSmaleSeq`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / ProfileSplitting. (27 declarations; Benci & Cerami 1987; Struwe 1984; Lions 1984)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Benci & Cerami 1987](https://doi.org/10.1007/bf00282048), *Positive solutions of some nonlinear elliptic problems in exterior domains*; [Struwe 1984](https://doi.org/10.1007/bf01174186), *A global compactness result for elliptic boundary value problems involving limiting nonlinearities*; [Lions 1984](https://doi.org/10.1016/s0294-1449(16)30428-0), *The concentration-compactness principle in the Calculus of Variations. The locally compact case, part 1.*


### Polar Integration, Radial Divergence Theorem, and Poincaré/Green/Rellich Identities

`PaperLib.Analysis.SemilinearEllipticSplitting.RadialDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/RadialDivergence.lean) · 16 public theorems · 0 definitions · 1,249 lines

Polar coordinates, radial divergence theorem, and Poincaré, Green, and Rellich identities on Euclidean balls $B_r(0) \subset \mathbb{R}^N$.

**Public declarations** (extracted from source; the module docstring lists none)

`polar_integral_eq`, `setIntegral_ball_eq_polar`, `integrableOn_polar_Ioo`, `setIntegral_ball_sub_eq_intervalIntegral`, `continuous_sphere_integral_of_continuous`, `ae_polar_of_ae_ball`, `continuous_gradient_of_contDiff`, `continuous_radial_flux`, `radial_divergence_ball`, `radial_divergence_ball_of_coord_weak_derivs`, `integral_deriv_mul_primitive_eq_sub_of_le`, `poincare_ball_ineq`, `green_ball_identity`, `hasDerivAt_sphere_sq_integral`, `hasDerivAt_weighted_sphere_sq_integral`, `rellich_ball_identity`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / RadialDivergence. (16 declarations; Berestycki & Lions 1983; Serrin 1971)

**Sources**: [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*; [Grisvard 2011](https://doi.org/10.1137/1.9781611972030), *Elliptic Problems in Nonsmooth Domains*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Serrin 1971](https://doi.org/10.1007/bf00250468), *A symmetry problem in potential theory*


### Second Variation, Radial Test Functions, and Frequency Rescaling of Minimizers

`PaperLib.Analysis.SemilinearEllipticSplitting.RadialUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/RadialUniqueness.lean) · 5 public theorems · 0 definitions · 1,162 lines

This module establishes the variational second-variation infrastructure needed to connect mass-sphere minimization (`MassMinimization`, `EulerLagrange`, `GroundStateRegularity`, `MovingPlanes`) with Kwong's radial ODE uniqueness theory (`KwongUniqueness`).

**Main declarations**

- `TauCeti.secondVariation_nonneg_of_minimizer`: nonnegativity of the second variation quadratic form on $L^2$-orthogonal bounded compactly supported perturbations at any positive mass-sphere minimizer.
- `TauCeti.exists_w1p0_radial_of_lipschitz`, `TauCeti.radial_integral_eq`: lifting compactly supported radial Lipschitz functions on $[0, \infty)$ to $H_0^1(\mathbb{R}^{n+1})$ and polar integration formula.
- `TauCeti.autonomousEnergy_smul_dilateUniv`, `TauCeti.rescaled_minimizer_lam_one`: exact mass-sphere and energy scaling rescaling any positive radial minimizer to frequency $\lambda = 1$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / RadialUniqueness. (5 declarations; Kwong 1989; Cazenave & Lions 1982; Weinstein 1983)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*


### Canonical Radial Ground-State Shooting Flow

`PaperLib.Analysis.SemilinearEllipticSplitting.ShootingFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/ShootingFlow.lean) · 11 public theorems · 8 definitions · 663 lines

Using the unified singular radial ODE solver in `SingularODE`, this module constructs the global shooting flow `(radU, radV)` and its linearized variation `(radPhi, radPhi')` for $$u''(r) + \frac{N - 1}{r} u'(r) = g(u(r)), \qquad u(0) = \alpha,\quad u'(0) = 0,$$ where $g(u) = u - (\max(0, u))^{p - 1}$.

**Public declarations** (extracted from source; the module docstring lists none)

`radEnergy`, `radBox`, `radU`, `radV`, `radU_spec`, `radPhi`, `radPhi'`, `radPhi_spec`, `radU_lipschitz_in_alpha`, `radPhi_uniform_continuous_in_alpha`, `radU_taylor_in_alpha`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / ShootingFlow. (11 declarations; Kwong 1989; Coffman 1972; McLeod & Serrin 1987)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Coffman 1972](https://doi.org/10.1007/bf00250684), *Uniqueness of the ground state solution for Δu − u + u³ = 0 and a variational characterization of other solutions*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*


### Singular Radial ODE Solver and Stability Estimates

`PaperLib.Analysis.SemilinearEllipticSplitting.SingularODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/SingularODE.lean) · 23 public theorems · 15 definitions · 1,215 lines

This module develops a unified global solver and quantitative stability theory for singular radial second-order ODEs $$y''(r) + \frac{N - 1}{r} y'(r) = H(r, y(r)), \qquad y(0) = y_0,\quad y'(0) = 0,$$ valid for all dimensions $N \ge 1$ and continuous, uniformly $y$-Lipschitz forcing $H$.

**Public declarations** (extracted from source; the module docstring lists none)

`gExt`, `gExtDeriv`, `gClamp`, `gClampDeriv`, `gLipConst`, `globalNonautSol`, `singularSolPair`, `singularSolPair_spec`, `singularODE_dist_bound`, `singularODE_unique_on`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / SingularODE. (23 declarations; Kwong 1989; Peletier & Serrin 1983; McLeod & Serrin 1987)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*; [Peletier & Serrin 1983](https://doi.org/10.1007/bf00250651), *Uniqueness of positive solutions of semilinear equations in ℝ^n*; [McLeod & Serrin 1987](https://doi.org/10.1007/bf00275874), *Uniqueness of positive radial solutions of Δu + f(u) = 0 in ℝ^n*


### Explicit One-Dimensional Cubic Soliton and Monotone Potential Witnesses

`PaperLib.Analysis.SemilinearEllipticSplitting.SolitonWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/SolitonWitness.lean) · 35 public theorems · 5 definitions · 1,315 lines

Under standard Lean axioms, analytical base-case witnesses for the whole-space autonomous nonlinear Schrödinger ground-state theory, Pohozaev virial identity, Esteban--Lions monotonicity nonexistence, and Benci--Cerami profile splitting on $\mathbb{R}^N$.

**Main declarations**

- `TauCeti.sechSolitonRad`, `TauCeti.sechSoliton`, `TauCeti.fixedFreqSechSoliton`: explicit 1D focusing cubic soliton $w(x) = \sqrt{2} / \cosh(x_0)$ and its frequency-rescaled family $w_\lambda = \sqrt{\lambda}\,D_{\sqrt{\lambda}} w$, with $C^2$ regularity, strict monotonicity, exact Yukawa limits, exact $L^2$/$H^1$/$L^4$ integrals, autonomous weak PDE, $C^1 \cap H^2$ regularity, Pohozaev identity, and receding/stationary Benci--Cerami decompositions.
- `TauCeti.zero_pohozaev_eq`, `TauCeti.arctan_potential_properties_dim1`, `TauCeti.not_isWeakSchrodingerSol_arctan_dim1`: Pohozaev $v = 0$ base case and 1D Esteban--Lions nonexistence base case for $V(x) = \arctan(x_0)$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / SolitonWitness. (35 declarations; Berestycki & Lions 1983; Cazenave & Lions 1982; Esteban & Lions 1982)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Esteban & Lions 1982](https://doi.org/10.1017/s0308210500031607), *Existence and non-existence results for semilinear elliptic problems in unbounded domains*


### Unique Continuation and Proof of Esteban--Lions Nonexistence

`PaperLib.Analysis.SemilinearEllipticSplitting.UniqueContinuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/UniqueContinuation.lean) · 3 public theorems · 0 definitions · 1,160 lines

Proves `ucp_dim_one`, `ucp_dim_ge_two`, and `estebanLions_monotone_nonexistence_proof`.

**Public declarations** (extracted from source; the module docstring lists none)

`ucp_dim_one`, `ucp_dim_ge_two`, `estebanLions_monotone_nonexistence_proof`

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / UniqueContinuation. (3 declarations; Esteban & Lions 1982; Garofalo & Lin 1986; Garofalo & Lin 1987; Jerison & Kenig 1985)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Volpert 2011](https://doi.org/10.1007/978-3-0346-0537-3), *Elliptic Partial Differential Equations*; [Esteban & Lions 1982](https://doi.org/10.1017/s0308210500031607), *Existence and non-existence results for semilinear elliptic problems in unbounded domains*; [Garofalo & Lin 1986](https://doi.org/10.1512/iumj.1986.35.35015), *Monotonicity properties of variational integrals, A_p weights and unique continuation*; [Garofalo & Lin 1987](https://doi.org/10.1002/cpa.3160400305), *Unique continuation for elliptic operators: A geometric-variational approach*; [Jerison & Kenig 1985](https://doi.org/10.2307/1971205), *Unique Continuation and Absence of Positive Eigenvalues for Schrodinger Operators*


### Weinstein's Sharp Mass-Critical Gagliardo--Nirenberg Inequality in Every Dimension

`PaperLib.Analysis.SemilinearEllipticSplitting.WeinsteinGagliardoNirenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/WeinsteinGagliardoNirenberg.lean) · 17 public theorems · 4 definitions · 985 lines

Proves Weinstein's sharp mass-critical Gagliardo--Nirenberg inequality in every positive dimension $N \ge 1$ for real $u \in H^1(\mathbb{R}^N; \mathbb{R})$ and complex $u \in H^1(\mathbb{R}^N; \mathbb{C})$ (as pairs $(u_{\mathrm{re}}, u_{\mathrm{im}}) \in H^1(\mathbb{R}^N)^2$ or classical $C^1$ maps $u : \mathbb{R}^N \to \mathbb{C}$ with $u, \nabla u \in L^2$), directly from the (under standard Lean axioms) Nehari ground state $Q$ (`PaperLib.Analysis.PDE.exists_nehari_minimizer`) and whole-space Pohozaev identity (`TauCeti.pohozaev_wholeSpace_identity_proof`): $$ \int_{\mathbb{R}^N} |u(x)|^{2 + 4/N} \, dx \le \frac{N + 2}{N} \left(\frac{\|u\|_{L^2(\mathbb{R}^N)}}{\|Q\|_{L^2(\mathbb{R}^N)}}\right)^{4/N} \|\nabla u\|_{L^2(\mathbb{R}^N)}^2, $$ with exact equality attained at $u = Q$.

**Main declarations**

- `TauCeti.isEnergySubcritical_massCritical`: $p = 2 + 4 / N$ is energy-subcritical for $N \ge 1$.
- `TauCeti.weinsteinGroundState`: canonical nonzero a.e.-nonnegative mass-critical ground state $Q \in H^1(\mathbb{R}^N)$ solving $-\Delta Q + Q = |Q|^{4/N} Q$, with positivity, $L^{2 + 4/N}$ membership, and Pohozaev--Nehari identities (`weinsteinGroundState_norm_gradient_sq`, `weinsteinGroundState_integral_rpow`, `weinsteinGroundState_autonomousAction`, `weinsteinGroundState_autonomousEnergy`).
- `TauCeti.weinstein_gagliardoNirenberg_real`, `TauCeti.weinstein_gagliardoNirenberg_real_eq_groundState`: sharp Weinstein Gagliardo--Nirenberg inequality and integrability for real $u \in H^1(\mathbb{R}^N)$, with equality at $u = Q$.
- `TauCeti.weinstein_gagliardoNirenberg_complex_pair`, `TauCeti.weinstein_gagliardoNirenberg_complex_contDiff`: sharp complex Weinstein Gagliardo--Nirenberg inequality and integrability via smooth diamagnetic regularization and Fatou.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / WeinsteinGagliardoNirenberg. (17 declarations; Weinstein 1983; Cazenave & Lions 1982; Berestycki & Lions 1983)

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Struwe 1996](https://doi.org/10.1007/978-3-662-03212-1), *Variational Methods*; [Weinstein 1983](https://doi.org/10.1007/bf01208265), *Nonlinear Schrödinger equations and sharp interpolation estimates*; [Cazenave & Lions 1982](https://doi.org/10.1007/bf01403504), *Orbital stability of standing waves for some nonlinear Schrödinger equations*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*


### Exact Yukawa Asymptotics and Berestycki–Lions Mass-Subcritical Ground State

`PaperLib.Analysis.SemilinearEllipticSplitting.YukawaAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SemilinearEllipticSplitting/YukawaAsymptotics.lean) · 2 public theorems · 0 definitions · 882 lines

This module proves the exact exponential Yukawa asymptotics for any shooting ground state `radU N hN hp α` (`α ∈ shootGround`) and its radial derivative `radV`, rescales them to arbitrary frequency $\lambda_\infty > 0$, and assembles the complete proof under standard Lean axioms of `TauCeti.berestyckiLions_massGroundState`.

**Main declarations**

- `TauCeti.tendsto_radU_yukawa_of_mem_shootGround`: exact Yukawa asymptotics for `radU` and `radV` at frequency $\lambda = 1$ with a strictly positive prefactor $c_1 > 0$.
- `TauCeti.berestyckiLions_massGroundState_proof`: complete proof under standard Lean axioms of `TauCeti.berestyckiLions_massGroundState`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural results for SemilinearEllipticSplitting / YukawaAsymptotics. (2 declarations; Berestycki & Lions 1983; Kwong 1989)

**Sources**: [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Ambrosetti & Malchiodi 2007](https://doi.org/10.1017/cbo9780511618260), *Nonlinear Analysis and Semilinear Elliptic Problems*; [Berestycki & Lions 1983](https://doi.org/10.1007/bf00250555), *Nonlinear scalar field equations, I existence of a ground state*; [Kwong 1989](https://doi.org/10.1007/bf00251502), *Uniqueness of positive solutions of Δu − u + u^p = 0 in ℝ^n*


