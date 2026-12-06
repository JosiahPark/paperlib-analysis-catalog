# Von Neumann Algebra — TorusFactor – Weights

Area `PaperLib.Analysis.VonNeumannAlgebra` of DeepMind's PaperLib: 103 modules, 3,090 public theorems, 807 definitions. This file is part 2 of 2 (18 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TorusFactor` | 14 | The Injective Type $\mathrm{II}_1$ Noncommutative 2-Torus Factor |
| `TracialApprox` | 4 | Finite-Dimensional Tracial Reduction, Polar Factorization, and AFD Unitary Approximation |
| `TracialCondExp` | 59 | Tracial Cyclic Vectors, Conditional Expectations, and Subgroup von Neumann Algebras |
| `TracialMonotonicity` | 17 | Spectral Tail Comparison and Tracial Power Monotonicity |
| `TracialSubadditivity` | 35 | Tracial Projection Subadditivity and Positive Chebyshev Spectral Truncation |
| `TypeClasses` | 65 | Von Neumann Algebra Type Classes, Center-Valued Determinants, and Projection Suprema |
| `TypeClassificationPillars` | 13 | Von Neumann Algebra Type Classification Pillars, Corollaries, and Sharpness Witnesses |
| `TypeII1` | 6 | General Type $\mathrm{II}_1$ Von Neumann Algebras, Halving, and Dyadic Towers |
| `TypeInMatrix` | 24 | Matrix Isomorphisms and Type $\mathrm{I}_n$ Center-Valued Trace & Determinant |
| `TypeOneAbelian` | 2 | Abelian Central-Support Decomposition for Type I Von Neumann Algebras |
| `TypeOneDecomposition` | 14 | Type I Von Neumann Algebra Decomposition (Takesaki V.1.27) |
| `TypeOneSummand` | 18 | Type I₁ Central Summands, Factor Primality, and Real Rank Zero |
| `TypeWitnesses` | 8 | Type Classification Base-Case and Sharpness Witnesses |
| `UltraweakImage` | 8 | Ultraweakly Closed Images of Normal $*$-Homomorphisms and Split Jordan Maps |
| `UnitaryBorelLog` | 8 | Unitary Borel Logarithms, Spectral Approximations, and Normal Spectral Distance |
| `UnitaryOrbitMajorization` | 37 | Unitary Orbit Convex Hulls and Tracial Majorization in von Neumann Algebras |
| `UnitaryReducingHalving` | 3 | Monotone Subequivalence and Reducing Halving for Unitaries |
| `Weights` | 51 | Weights, Subadditive Weights, and Monotone Net Convergence on Von Neumann Algebras |

### The Injective Type $\mathrm{II}_1$ Noncommutative 2-Torus Factor

`PaperLib.Analysis.VonNeumannAlgebra.TorusFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TorusFactor.lean) · 14 public theorems · 12 definitions · 1,322 lines

This module constructs the concrete Weyl representation of the noncommutative 2-torus von Neumann algebra `torusVonNeumannAlgebra θ` acting on `TorusHilbert := lp (fun _ : ℤ × ℤ ↦ ℂ) 2`:

1. Left and right Weyl unitaries `torusLeftCLM θ g` and `torusRightCLM θ h` satisfying the twisted commutation relation $L_\theta(0, 1) L_\theta(1, 0) = e^{i\theta} L_\theta(1, 0) L_\theta(0, 1)$ and mutual commutativity $[L_\theta(g), R_\theta(h)] = 0$.
2. The canonical vector state `torusVonNeumannTrace θ`, proved to be a normal faithful tracial state via weak-operator compactness.
3. Injectivity `isInjective_torusVonNeumannAlgebra θ` via an amenable mean on $\mathbb{Z}^2$ averaging onto the commutant and commutant invariance of injectivity, proved under standard Lean axioms.
4. Factoriality `isFactor_torusVonNeumannAlgebra` and Type $\mathrm{II}_1$ factor structure `isTypeII1Factor_torusVonNeumannAlgebra` whenever $\theta / (2\pi)$ is irrational.

**Main declarations**

- `VonNeumannAlgebra.TorusHilbert`, `VonNeumannAlgebra.torusDelta`, `VonNeumannAlgebra.torusLeftCLM`, `VonNeumannAlgebra.torusLeftCLM_mem_unitary`, `VonNeumannAlgebra.torusLeftCLM_comm_gen`.
- `VonNeumannAlgebra.torusVonNeumannAlgebra`, `VonNeumannAlgebra.torusVonNeumannAlgebra_def`, `VonNeumannAlgebra.torusLeftElem`, `VonNeumannAlgebra.coe_torusLeftElem`, `VonNeumannAlgebra.torusLeftElem_mem_unitary`, `VonNeumannAlgebra.torusLeftElem_comm_gen`, `VonNeumannAlgebra.torusVonNeumannTrace`, `VonNeumannAlgebra.isTracialState_torusVonNeumannTrace`, `VonNeumannAlgebra.isFaithful_torusVonNeumannTrace`.
- `VonNeumannAlgebra.isInjective_torusVonNeumannAlgebra`, `VonNeumannAlgebra.isFactor_torusVonNeumannAlgebra`, `VonNeumannAlgebra.isTypeII1Factor_torusVonNeumannAlgebra`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for concrete Weyl representation of the noncommutative 2-torus von Neumann algebra and its injective Type II_1 factor structure. (14 declarations; Rieffel 1981; Connes 1976; Murray & von Neumann 1943)

**Sources**: [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Rørdam & Størmer 2002](https://doi.org/10.1007/978-3-662-04825-2), *Classification of Nuclear C*-Algebras. Entropy in Operator Algebras*; [Rieffel 1981](https://doi.org/10.2140/pjm.1981.93.415), *C*-algebras associated with irrational rotations*; [Connes 1976](https://doi.org/10.2307/1971057), *Classification of injective factors. Cases II_1, II_infty, III_lambda, lambda != 1*; [Murray & von Neumann 1943](https://doi.org/10.2307/1969107), *On Rings of Operators. IV*


### Finite-Dimensional Tracial Reduction, Polar Factorization, and AFD Unitary Approximation

`PaperLib.Analysis.VonNeumannAlgebra.TracialApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TracialApprox.lean) · 4 public theorems · 0 definitions · 1,113 lines

This module provides three reusable tools for finite-dimensional and approximately finite-dimensional (`IsAFD`) concrete von Neumann algebras `M : VonNeumannAlgebra H`:

1. **Faithful-support central reduction**: for any finite-dimensional von Neumann algebra `M` and any tracial state `τ : M →ₚ[ℂ] ℂ` (not assumed faithful), restricting to the sum `z ∈ M.center` of minimal central projections where `τ z_k > 0` yields a nontrivial finite-dimensional corner `M_z = z M z` with a faithful tracial state `τ_z` preserving all unitary correlation moments `τ_z((z U_j)^* (z U_i)) = τ(U_j^* U_i)`.
2. **Finite-dimensional unitary polar decomposition**: every contraction `x` in a finite-dimensional concrete von Neumann algebra `M` factors as `x = v * p` with `v ∈ unitary M`, `0 ≤ p ≤ 1`, and `p * p = star x * x`.
3. **AFD unitary correlation approximation**: for any concrete von Neumann algebra `R` satisfying `R.IsAFD` and any tracial vector state `τ(x) = ⟨ξ₀, x ξ₀⟩` on `R`, the correlation matrix `(τ(U_j^* U_i))` of any finite tuple of unitaries `U : Fin n → unitary R` is arbitrarily well approximated in every entry by correlation matrices from finite-dimensional concrete von Neumann subalgebras `M ≤ R`.

**Main declarations**

- `VonNeumannAlgebra.exists_minimalCenterBlockHom`: full matrix block isomorphism `M_n(ℂ) →⋆ₙₐ[ℂ] M` onto a minimal central projection summand `z M`.
- `VonNeumannAlgebra.exists_faithful_tracialCorner_of_finiteDimensional`: faithful-support corner reduction preserving unitary tracial moments.
- `VonNeumannAlgebra.exists_unitary_mul_abs_eq_of_finiteDimensional`: unitary polar decomposition for contractions in finite-dimensional concrete von Neumann algebras.
- `VonNeumannAlgebra.exists_finiteDimensional_unitaries_approx_of_isAFD`: approximation of AFD unitary correlation matrices by finite-dimensional tracial unitary correlation matrices.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for faithful-support central reduction, finite-dimensional polar factorization, and AFD unitary approximation. (4 declarations; Connes 1976; Murray & von Neumann 1943; Christensen 1980)

**Sources**: [Sinclair & Smith 2008](https://doi.org/10.1017/cbo9780511666230), *Finite von Neumann Algebras and Masas*; [Rørdam & Størmer 2002](https://doi.org/10.1007/978-3-662-04825-2), *Classification of Nuclear C*-Algebras. Entropy in Operator Algebras*; [Connes 1976](https://doi.org/10.2307/1971057), *Classification of injective factors. Cases II_1, II_infty, III_lambda, lambda != 1*; [Murray & von Neumann 1943](https://doi.org/10.2307/1969107), *On Rings of Operators. IV*; [Christensen 1980](https://doi.org/10.1007/bf02392125), *Near inclusions of C*-algebras*


### Tracial Cyclic Vectors, Conditional Expectations, and Subgroup von Neumann Algebras

`PaperLib.Analysis.VonNeumannAlgebra.TracialCondExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TracialCondExp.lean) · 59 public theorems · 12 definitions · 1,426 lines

This module develops the Hilbert-algebra structure, normal trace-preserving conditional expectations, Effros–Maréchal expectation continuity, and subgroup von Neumann algebras for concrete von Neumann algebras equipped with a tracial cyclic unit vector $(M, \Omega)$ under standard Lean axioms:

1. **Tracial cyclic vectors and Tomita involution** (`IsTracialCyclicVector`, `vectorTrace`, `tracialTomitaJ`, `tracialRightMul`): separating property, faithfulness of $\tau_\Omega$, the antiunitary involution $J(x\Omega) = x^*\Omega$, right multiplication operators $R_x = J x^* J \in M'$, and canonical realizations on $L(G)$ and GNS representations $L^2(M, \tau)$.
2. **Cyclic subspace operators and normal conditional expectation** (`cyclicLeftMul`, `cyclicRightMul`, `cyclicCompression`, `exists_lift_of_comm_cyclicRightMul`, `tracialCondExp`): commutant lifting from $L^2(N, \Omega)$ with operator-norm preservation $\|b\| \le \|S\|$, and the unique normal $\tau_\Omega$-preserving conditional expectation $\mathbb{E}_N : M \to N$ onto any von Neumann subalgebra $N \le M$.
3. **Haagerup–Winsløw conditional expectation continuity** (`tendsto_sotStar_tracialCondExp_of_tendsto`): on a separable Hilbert space, convergence $N_n \to N_0$ in the Effros–Maréchal topology among von Neumann subalgebras of $M$ implies strong-$*$ convergence $\mathbb{E}_{N_n}(x) \to \mathbb{E}_{N_0}(x)$ for every $x \in M$.
4. **Subgroup von Neumann algebras** (`subgroupVonNeumannAlgebra`): lattice bounds, boundary evaluations at $\bot$ and $\top$, Fourier-coefficient characterization inside $L(G)$, normal-subgroup invariance, and spatial conjugation equivariance.

**Main declarations**

- `VonNeumannAlgebra.IsTracialCyclicVector`, `VonNeumannAlgebra.vectorTrace`, `VonNeumannAlgebra.tracialTomitaJ`, `VonNeumannAlgebra.tracialRightMul`, `VonNeumannAlgebra.isCyclicVector_groupDelta_one`, `VonNeumannAlgebra.vectorTrace_groupDelta_one`, `VonNeumannAlgebra.isTracialCyclicVector_groupDelta_one`, `VonNeumannAlgebra.isTracialCyclicVector_gnsVector`.
- `VonNeumannAlgebra.tracialCyclicVec`, `VonNeumannAlgebra.tracialCyclicVec_coe`, `VonNeumannAlgebra.cyclicLeftMul`, `VonNeumannAlgebra.cyclicRightMul`, `VonNeumannAlgebra.cyclicCompression`, `VonNeumannAlgebra.exists_lift_of_comm_cyclicRightMul`, `VonNeumannAlgebra.tracialCondExp`, `VonNeumannAlgebra.tracialCondExp_apply_cyclicSubspace`, `VonNeumannAlgebra.tracialCondExp_apply_vec`, `VonNeumannAlgebra.tracialCondExp_one`, `VonNeumannAlgebra.tracialCondExp_mul_left`, `VonNeumannAlgebra.tracialCondExp_mul_right`, `VonNeumannAlgebra.vectorTrace_tracialCondExp`, `VonNeumannAlgebra.tracialCondExp_self`, `VonNeumannAlgebra.tracialCondExp_star`, `VonNeumannAlgebra.norm_tracialCondExp_le`.
- `VonNeumannAlgebra.tendsto_sotStar_tracialCondExp_of_tendsto`.
- `VonNeumannAlgebra.subgroupVonNeumannAlgebra`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_le_groupVonNeumannAlgebra`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_mono`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_bot`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_top`, `VonNeumannAlgebra.groupTrace_mul_star_leftRegularElem`, `VonNeumannAlgebra.mem_subgroupVonNeumannAlgebra_iff_fourier`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_normal_invariant`, `VonNeumannAlgebra.subgroupVonNeumannAlgebra_conj`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for tracial cyclic vectors, normal trace-preserving conditional expectations, Effros-Marechal continuity, and subgroup von Neumann algebras. (59 declarations; Takesaki 1972; Accardi & Cecchini 1982; Haagerup & Winsløw 1998; Feldman & Moore 1977)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Sinclair & Smith 2008](https://doi.org/10.1017/cbo9780511666230), *Finite von Neumann Algebras and Masas*; [Takesaki 1972](https://doi.org/10.1016/0022-1236(72)90004-3), *Conditional expectations in von Neumann algebras*; [Accardi & Cecchini 1982](https://doi.org/10.1016/0022-1236(82)90022-2), *Conditional expectations in von Neumann algebras and a theorem of Takesaki*; [Haagerup & Winsløw 1998](https://doi.org/10.1353/ajm.1998.0022), *The Effros-Maréchal topology in the space of von Neumann algebras*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*


### Spectral Tail Comparison and Tracial Power Monotonicity

`PaperLib.Analysis.VonNeumannAlgebra.TracialMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TracialMonotonicity.lean) · 17 public theorems · 5 definitions · 835 lines

This module proves spectral tail comparison and tracial power monotonicity for positive elements `0 ≤ b ≤ a` in a concrete von Neumann algebra `M : VonNeumannAlgebra H`:

1. For all real numbers `lam < mu`, the spectral projections satisfy $e_{(\mu, \infty)}(b) \wedge e_{[0, \lambda]}(a) = 0$ (`VonNeumannAlgebra.projMeet_spectralProjGt_spectralProjLe_eq_zero`), and for every tracial state `τ` on `M`, $\tau(e_{(\mu, \infty)}(b)) \le \tau(e_{(\lambda, \infty)}(a))$ (`VonNeumannAlgebra.trace_spectralProjGt_le_of_le`).
2. Integrating convex power increments via the Borel functional calculus yields $\tau(b^n) \le \tau(a^n)$ for every `n : ℕ` (`VonNeumannAlgebra.trace_pow_le_of_le`, together with `VonNeumannAlgebra.re_trace_pow_le_of_le` and `VonNeumannAlgebra.im_trace_pow_eq_zero`), without requiring normality of `τ`.
3. On $H_2 = \mathbb{C}^2$ (`EuclideanSpace ℂ (Fin 2)`) and $M_2 = \top$, explicit positive non-commuting operators `0 ≤ b ≤ a` witness that operator-order power monotonicity fails already at `n = 2` (`¬ (b ^ 2 ≤ a ^ 2)`), whereas $\tau(b^2) \le \tau(a^2)$ holds for every tracial state `τ` on $M_2$.

**Main declarations**

- `VonNeumannAlgebra.projMeet_spectralProjGt_spectralProjLe_eq_zero`: spectral tail-lower meet vanishing $e_{(\mu, \infty)}(b) \wedge e_{[0, \lambda]}(a) = 0$ for $0 \le b \le a$ and $\lambda < \mu$.
- `VonNeumannAlgebra.trace_spectralProjGt_le_of_le`: tracial spectral tail comparison $\tau(e_{(\mu, \infty)}(b)) \le \tau(e_{(\lambda, \infty)}(a))$ for $0 \le b \le a$ and $\lambda < \mu$.
- `VonNeumannAlgebra.im_trace_pow_eq_zero`, `VonNeumannAlgebra.trace_pow_le_of_le`, `VonNeumannAlgebra.re_trace_pow_le_of_le`: reality of positive power traces and tracial power monotonicity $\tau(b^n) \le \tau(a^n)$ for all $n \in \mathbb{N}$.
- `VonNeumannAlgebra.sqCounterexampleLowerMat`, `VonNeumannAlgebra.sqCounterexampleUpperMat`, `VonNeumannAlgebra.sqCounterexampleLower`, `VonNeumannAlgebra.sqCounterexampleUpper`, `VonNeumannAlgebra.sqCounterexample_nonneg_and_le`, `VonNeumannAlgebra.not_sq_le_sqCounterexample`, `VonNeumannAlgebra.trace_sq_le_sqCounterexample`, `VonNeumannAlgebra.exists_nonneg_le_not_sq_le_and_trace_sq_le`: explicit $2 \times 2$ counterexample to operator-order square monotonicity on $\mathbb{C}^2$ satisfying tracial square monotonicity.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for spectral tail projection comparison and tracial power monotonicity for ordered positive operators with 2x2 counterexamples. (17 declarations; Hiai & Petz 2006; Pisier & Xu 2003; Kosaki 1984)

**Sources**: [Hiai 2021](https://doi.org/10.1007/978-981-33-4199-9), *Quantum f-Divergences in von Neumann Algebras*; [Hiai 2021](https://doi.org/10.4171/elm/32), *Lectures on Selected Topics in von Neumann Algebras*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Pisier & Xu 2003](https://doi.org/10.1016/s1874-5849(03)80041-4), *Non-Commutative L-Spaces*; [Kosaki 1984](https://doi.org/10.1016/0022-1236(84)90025-9), *Applications of the complex interpolation method to a von Neumann algebra: Non-commutative Lp-spaces*


### Tracial Projection Subadditivity and Positive Chebyshev Spectral Truncation

`PaperLib.Analysis.VonNeumannAlgebra.TracialSubadditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TracialSubadditivity.lean) · 35 public theorems · 7 definitions · 638 lines

This module develops closed-subspace and element-level projection meets, joins, and indexed infima and suprema inside a concrete von Neumann algebra `M : VonNeumannAlgebra H`, proves Kaplansky's projection parallelogram equivalence $p \vee q - q \sim_M p - p \wedge q$ together with tracial modularity and finite tracial subadditivity, constructs the Borel spectral projections $e_{[0, \lambda]}(x)$ and $e_{(\lambda, \infty)}(x)$ inside `M` for positive elements `0 ≤ x`, and establishes their spectral truncation bounds and the tracial Chebyshev inequality.

**Main declarations**

- `VonNeumannAlgebra.starProjection_iInf_mem`, `VonNeumannAlgebra.starProjection_inf_mem`, `VonNeumannAlgebra.starProjection_topologicalClosure_sup_mem`: closure of concrete von Neumann algebras under orthogonal projections onto intersections and closed sums of subspaces.
- `VonNeumannAlgebra.projMeet`, `VonNeumannAlgebra.projJoin`, `VonNeumannAlgebra.projInfFamily`, `VonNeumannAlgebra.projSupFamily`: binary meet and join and indexed infimum and supremum of projections inside `M`, together with De Morgan's law `VonNeumannAlgebra.one_sub_projInfFamily` and commuting-meet factorization `VonNeumannAlgebra.projMeet_eq_mul_of_commute`.
- `VonNeumannAlgebra.murrayVonNeumannEquiv_projJoin_sub_projMeet`, `VonNeumannAlgebra.trace_projJoin_add_projMeet`, `VonNeumannAlgebra.trace_projJoin_le_add`, `VonNeumannAlgebra.trace_one_sub_projInfFamily_eq`, `VonNeumannAlgebra.trace_one_sub_projInfFamily_le_sum`: Kaplansky's parallelogram equivalence and tracial modularity and finite subadditivity of projection joins.
- `VonNeumannAlgebra.spectralPVM_proj_spectralSetLe_bounds`, `VonNeumannAlgebra.spectralProjLe`, `VonNeumannAlgebra.spectralProjGt`, `VonNeumannAlgebra.commute_spectralProjLe_of_commute`, `VonNeumannAlgebra.commute_spectralProjLe`, `VonNeumannAlgebra.spectralProjGt_mul_mul_spectralProjLe`, `VonNeumannAlgebra.spectralProjLe_mul_le`, `VonNeumannAlgebra.le_spectralProjGt_mul`, `VonNeumannAlgebra.trace_proj_mul_proj_le`, `VonNeumannAlgebra.trace_spectralProjGt_le`: Borel spectral projections $e_{[0, \lambda]}(x)$ and $e_{(\lambda, \infty)}(x)$ in `M`, spectral compression inequalities, and the tracial Chebyshev bound.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for projection meets and joins, Kaplansky's parallelogram equivalence, tracial subadditivity, and positive Chebyshev spectral truncation. (35 declarations; Murray & von Neumann 1936; Kaplansky 1951; Cuculescu 1971)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Kaplansky 1951](https://doi.org/10.2140/pjm.1951.1.227), *A theorem on rings of operators*; [Cuculescu 1971](https://doi.org/10.1016/0047-259x(71)90027-3), *Martingales on von Neumann algebras*


### Von Neumann Algebra Type Classes, Center-Valued Determinants, and Projection Suprema

`PaperLib.Analysis.VonNeumannAlgebra.TypeClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeClasses.lean) · 65 public theorems · 11 definitions · 1,145 lines

Foundations (under standard Lean axioms) for Murray--von Neumann type classification predicates on concrete von Neumann algebras (`IsFinite`, `IsTypeIn`, `IsTypeII1`, `IsProperlyInfinite`, `HasNoTypeIOddSummand`, `HasNoTypeIFiniteSummand`), the commutative center and center-valued matrix determinant `centerMatrixDet`, normal faithful center-valued traces `IsCenterValuedTrace`, projection lattice suprema `projSupSet`, and existence of maximal abelian self-adjoint subalgebras containing any abelian von Neumann subalgebra.

**Main declarations**

- Commutative center and center-valued matrix determinant: `VonNeumannAlgebra.center_isAbelian`, `VonNeumannAlgebra.mul_comm_center`, `VonNeumannAlgebra.centerCommRing`, `VonNeumannAlgebra.centerMatrixDet`, `VonNeumannAlgebra.continuous_centerMatrixDet`, `VonNeumannAlgebra.centerMatrixDet_conj_unitary`.
- Type classification predicates and center-valued traces: `VonNeumannAlgebra.IsFinite`, `VonNeumannAlgebra.IsTypeIn`, `VonNeumannAlgebra.IsTypeII1`, `VonNeumannAlgebra.IsProperlyInfinite`, `VonNeumannAlgebra.HasNoTypeIOddSummand`, `VonNeumannAlgebra.HasNoTypeIFiniteSummand`, `VonNeumannAlgebra.IsCenterValuedTrace`, `VonNeumannAlgebra.isTypeII1_cornerVonNeumannAlgebra`, `VonNeumannAlgebra.IsTypeII1.hasNoTypeIFiniteSummand`, `VonNeumannAlgebra.IsTypeIn.exists_halving_of_even`.
- Projection suprema and MASAs: `VonNeumannAlgebra.projSupSubmodule`, `VonNeumannAlgebra.projSupSet`, `VonNeumannAlgebra.isStarProjection_projSupSet`, `VonNeumannAlgebra.projLe_projSupSet`, `VonNeumannAlgebra.projSupSet_projLe`, `VonNeumannAlgebra.exists_proj_apply_dist_lt_of_directedOn`, `VonNeumannAlgebra.exists_masa_ge_of_isAbelian`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Murray-von Neumann type classification predicates, center-valued determinants, and center-valued trace axioms. (65 declarations; Murray & von Neumann 1936; Murray & von Neumann 1937; Murray & von Neumann 1943; von Neumann 1949)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Murray & von Neumann 1937](https://doi.org/10.1090/s0002-9947-1937-1501899-4), *On Rings of Operators. II*; [Murray & von Neumann 1943](https://doi.org/10.2307/1969107), *On Rings of Operators. IV*; [von Neumann 1949](https://doi.org/10.2307/1969463), *On Rings of Operators. Reduction Theory*


### Von Neumann Algebra Type Classification Pillars, Corollaries, and Sharpness Witnesses

`PaperLib.Analysis.VonNeumannAlgebra.TypeClassificationPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeClassificationPillars.lean) · 13 public theorems · 2 definitions · 644 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Canonical structural theorems for the Murray--von Neumann type classification of concrete von Neumann algebras, together with derived corollaries and base-case / sharpness witnesses. Six of the seven classical pillars are proved unconditionally under standard Lean axioms via the companion `PaperLib.Analysis.VonNeumannAlgebra` modules, while the general center-valued trace existence theorem on arbitrary finite concrete von Neumann algebras remains registered as a peer-reviewed published `megatheorem`.

**Megatheorems (literature results taken as axioms)**

- `kadisonRingrose_centerValuedTrace_exists` — Existence, uniqueness, and projection comparison via the center-valued trace [Kadison & Ringrose 1997; Murray & von Neumann 1936; Murray & von Neumann 1937]

**Main declarations**

- Published pillar (`megatheorem`):
- `PaperLib.VonNeumannAlgebra.kadisonRingrose_centerValuedTrace_exists`
- Derived corollary depending on the center-valued trace pillar (`@[megatheorem_corollary]`):
- `PaperLib.VonNeumannAlgebra.kadison_masa_equal_partition`
- Proved structural theorems and corollaries (standard Lean axioms only):
- `PaperLib.VonNeumannAlgebra.kadisonRingrose_central_type_decomposition`
- `PaperLib.VonNeumannAlgebra.kadisonRingrose_properlyInfinite_halving`
- `PaperLib.VonNeumannAlgebra.kadison_diagonalization_cstarMatrix_of_isAbelian`
- `PaperLib.VonNeumannAlgebra.kadison_masa_subprojection_trace_smul`
- `PaperLib.VonNeumannAlgebra.exists_twisted_unitaries_of_isTypeII1`
- `PaperLib.VonNeumannAlgebra.fillmore_properlyInfinite_four_symmetries`
- `PaperLib.VonNeumannAlgebra.isTypeIn_exists_unitary_diagonal`
- Unmarked base-case and sharpness witnesses (standard Lean axioms only):
- `PaperLib.VonNeumannAlgebra.kadison_diagonalization_one_by_one`
- `PaperLib.VonNeumannAlgebra.properlyInfinite_halving_top_lp_nat`
- `PaperLib.VonNeumannAlgebra.not_exists_isCenterValuedTrace_top_lp_nat`
- `PaperLib.VonNeumannAlgebra.not_exists_twisted_unitaries_of_isAbelian_half`
- `PaperLib.VonNeumannAlgebra.not_four_symmetries_top_euclideanSpace_one`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for canonical Murray-von Neumann type classification structural theorems, corollaries, and sharpness witnesses. (12 declarations; Kadison & Ringrose 1997; Murray & von Neumann 1936; Murray & von Neumann 1937; Fillmore 1966)
- *theorem, exact match* — Existence and uniqueness of the normal faithful center-valued trace on finite von Neumann algebras and projection comparison via the trace. (1 declaration; Kadison & Ringrose 1997; Murray & von Neumann 1936; Murray & von Neumann 1937)
- *theorem, close match* — Corollary partitioning the identity into equal-trace orthogonal projections inside a maximal abelian subalgebra of a Type II_1 algebra. (1 declaration; Kadison & Ringrose 1997; Grove & Pedersen 1984)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Stratila & Zsido 2019](https://doi.org/10.1017/9781108654975), *Lectures on von Neumann Algebras*; [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Murray & von Neumann 1937](https://doi.org/10.1090/s0002-9947-1937-1501899-4), *On Rings of Operators. II*; [Fillmore 1966](https://doi.org/10.4153/cjm-1966-090-5), *On Products of Symmetries*; [Grove & Pedersen 1984](https://doi.org/10.1016/0022-1236(84)90053-3), *Diagonalizing matrices over C(X)*


### General Type $\mathrm{II}_1$ Von Neumann Algebras, Halving, and Dyadic Towers

`PaperLib.Analysis.VonNeumannAlgebra.TypeII1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeII1.lean) · 6 public theorems · 2 definitions · 630 lines

This module develops the general (non-factor, non-separable) projection-halving and dyadic-tower theory of concrete Type $\mathrm{II}_1$ von Neumann algebras `M : VonNeumannAlgebra H`, building on the canonical predicate `VonNeumannAlgebra.IsTypeII1` from `PaperLib.Analysis.VonNeumannAlgebra.TypeClasses` and the factor-to-Type-$\mathrm{II}_1$ bridge `VonNeumannAlgebra.isTypeII1_of_isTypeII1Factor` from `PaperLib.Analysis.VonNeumannAlgebra.TypeWitnesses`:

1. **Structural properties and permanence**: convenience accessors (`IsTypeII1.one_ne_zero`, `IsTypeII1.isProjectionFinite`), corner permanence (`IsTypeII1.cornerVonNeumannAlgebra`), and rejection of finite-dimensional algebras (`not_isTypeII1_of_finiteDimensional`).
2. **General projection halving (`exists_orth_equiv_add_eq_of_no_abelian`)**: every projection in a concrete von Neumann algebra without nonzero abelian projections splits into two orthogonal Murray–von Neumann equivalent halves.
3. **Compatible dyadic matrix-unit towers (`exists_dyadic_matrixUnits_of_isTypeII1`)**: every concrete Type $\mathrm{II}_1$ von Neumann algebra admits an arbitrarily deep compatible dyadic matrix-unit system.

**Main declarations**

- `VonNeumannAlgebra.IsTypeII1.one_ne_zero`, `VonNeumannAlgebra.IsTypeII1.isProjectionFinite`, `VonNeumannAlgebra.not_isTypeII1_of_finiteDimensional`, `VonNeumannAlgebra.IsTypeII1.cornerVonNeumannAlgebra`.
- `VonNeumannAlgebra.exists_orth_equiv_add_eq_of_no_abelian`: general Type II projection halving.
- `VonNeumannAlgebra.exists_dyadic_matrixUnits_of_isTypeII1`: compatible dyadic matrix-unit tower.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for general projection-halving and dyadic matrix-unit tower theory for non-factor Type II_1 von Neumann algebras. (6 declarations; Murray & von Neumann 1936; Murray & von Neumann 1937; Murray & von Neumann 1943)

**Sources**: [Sinclair & Smith 2008](https://doi.org/10.1017/cbo9780511666230), *Finite von Neumann Algebras and Masas*; [Sunder 1987](https://doi.org/10.1007/978-1-4613-8669-8), *An Invitation to von Neumann Algebras*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Murray & von Neumann 1937](https://doi.org/10.1090/s0002-9947-1937-1501899-4), *On Rings of Operators. II*; [Murray & von Neumann 1943](https://doi.org/10.2307/1969107), *On Rings of Operators. IV*


### Matrix Isomorphisms and Type $\mathrm{I}_n$ Center-Valued Trace & Determinant

`PaperLib.Analysis.VonNeumannAlgebra.TypeInMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeInMatrix.lean) · 24 public theorems · 8 definitions · 1,390 lines

Foundations (under standard Lean axioms) for concrete matrix von Neumann algebra $*$-isomorphisms, matrix-unit decompositions, Type $\mathrm{I}_n$ reduction to $M_n(Z(M))$, center-valued determinants on Type $\mathrm{I}_n$ von Neumann algebras, and existence of normal faithful center-valued traces on Type $\mathrm{I}_n$ algebras.

**Main declarations**

- Concrete matrix and matrix-unit isomorphisms: `VonNeumannAlgebra.cstarMatrixEquivMatrixVNA`, `VonNeumannAlgebra.matrixUnitsEquivCStarMatrix`, `VonNeumannAlgebra.matrixUnitsEquivCStarMatrix_apply_diag_of_commute`, `VonNeumannAlgebra.exists_matrixUnitSystem_of_orthog_equiv`, `VonNeumannAlgebra.centerEquivAbelianCorner`.
- Type $\mathrm{I}_n$ structure, center-valued determinant, and normal trace: `VonNeumannAlgebra.typeInEquivCStarMatrixCenter`, `VonNeumannAlgebra.IsTypeIn.exists_starAlgEquiv_cstarMatrix_center`, `VonNeumannAlgebra.centerValuedDet`, `VonNeumannAlgebra.centerValuedDet_conj_unitary`, `VonNeumannAlgebra.continuous_centerValuedDet`, `VonNeumannAlgebra.IsTypeIn.exists_isCenterValuedTrace`, `VonNeumannAlgebra.IsTypeIn.isFinite`, `VonNeumannAlgebra.IsProperlyInfinite.hasNoTypeIFiniteSummand`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for matrix-unit isomorphisms reducing Type I_n von Neumann algebras to M_n(Z(M)) with center-valued traces and determinants. (24 declarations; Murray & von Neumann 1936; von Neumann 1949; Grove & Pedersen 1984)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [von Neumann 1949](https://doi.org/10.2307/1969463), *On Rings of Operators. Reduction Theory*; [Grove & Pedersen 1984](https://doi.org/10.1016/0022-1236(84)90053-3), *Diagonalizing matrices over C(X)*


### Abelian Central-Support Decomposition for Type I Von Neumann Algebras

`PaperLib.Analysis.VonNeumannAlgebra.TypeOneAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeOneAbelian.lean) · 2 public theorems · 2 definitions · 930 lines

This module proves the first structural step of the Type $\mathrm{I}$ classification theorem (Takesaki I, Theorem V.1.27) for concrete von Neumann algebras `M : VonNeumannAlgebra H` on a complex Hilbert space `H`, working strictly under standard Lean axioms:

1. Strong-operator convergence (`HasSum`) of pairwise orthogonal projection families in `M` to their projection supremum `projSupFamily`.
2. Every nonzero central projection `z` in a Type $\mathrm{I}$ concrete von Neumann algebra `M` dominates a nonzero central projection `z'` that decomposes as the strong-operator orthogonal sum of a nonempty family `e : ι → M` of pairwise orthogonal, mutually Murray–von Neumann equivalent, nonzero abelian projections each having central support `z'`.

**Main declarations**

- `VonNeumannAlgebra.projSupFamily_hasSum_of_pairwise_mul_eq_zero_typeOne`: strong-operator `HasSum` convergence of pairwise orthogonal projections in `M` to `projSupFamily`.
- `VonNeumannAlgebra.exists_central_projSupFamily_abelian_of_isTypeI`: central-support abelian projection decomposition below any nonzero central projection of a Type $\mathrm{I}$ concrete von Neumann algebra.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for abelian central-support decomposition as the first step of the Type I von Neumann algebra classification theorem. (2 declarations; Murray & von Neumann 1936; von Neumann 1949; Kaplansky 1951)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Stratila & Zsido 2019](https://doi.org/10.1017/9781108654975), *Lectures on von Neumann Algebras*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [von Neumann 1949](https://doi.org/10.2307/1969463), *On Rings of Operators. Reduction Theory*; [Kaplansky 1951](https://doi.org/10.2140/pjm.1951.1.227), *A theorem on rings of operators*


### Type I Von Neumann Algebra Decomposition (Takesaki V.1.27)

`PaperLib.Analysis.VonNeumannAlgebra.TypeOneDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeOneDecomposition.lean) · 14 public theorems · 7 definitions · 1,189 lines

This module proves the global structure theorem for Murray–von Neumann Type $\mathrm{I}$ concrete von Neumann algebras `M : VonNeumannAlgebra H` on an arbitrary complex Hilbert space `H`, working strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Spatial unitary conjugation yields canonical unital `⋆`-algebra and bounded linear isomorphisms `M ≃⋆ₐ[ℂ] N` and `M ≃L[ℂ] N` preserving operator norms, and Murray–von Neumann Type $\mathrm{I}$ is invariant under arbitrary unital `⋆`-algebra isomorphisms.
2. Every concrete von Neumann algebra `M : VonNeumannAlgebra H` is Murray–von Neumann Type $\mathrm{I}$ if and only if there exist an index type `Γ`, a nonempty index family `I α`, nontrivial complex Hilbert spaces `K α`, nontrivial commutative von Neumann algebras `A α : VonNeumannAlgebra (K α)`, and a Hilbert-space unitary equivalence `U : H ≃ₗᵢ[ℂ] lp (fun α : Γ ↦ lp (fun _ : I α ↦ K α) 2) 2` conjugating `M` onto the $\ell^\infty$-direct sum $\bigoplus_{\alpha \in \Gamma}^{\ell^\infty} (A_\alpha \bar{\otimes} \mathcal{B}(\ell^2(I_\alpha)))$.
3. Concrete non-vacuity and sharpness witnesses demonstrate both multi-block Type $\mathrm{I}$ decompositions with varying block dimensions and non-factor commutative bases, as well as the canonical decomposition of the non-factor diagonal algebra on $\mathbb{C}^2$.

**Main declarations**

- `VonNeumannAlgebra.unitaryConjVonNeumannStarAlgEquiv`, `VonNeumannAlgebra.unitaryConjVonNeumannStarAlgEquiv_apply`, `VonNeumannAlgebra.unitaryConjVonNeumannStarAlgEquiv_symm_apply`, `VonNeumannAlgebra.norm_unitaryConjVonNeumannStarAlgEquiv`, `VonNeumannAlgebra.unitaryConjVonNeumannContinuousLinearEquiv`, `VonNeumannAlgebra.unitaryConjVonNeumannContinuousLinearEquiv_apply`, `VonNeumannAlgebra.unitaryConjVonNeumannContinuousLinearEquiv_symm_apply`, `VonNeumannAlgebra.norm_unitaryConjVonNeumannContinuousLinearEquiv`: spatial unitary conjugation isomorphisms and norm preservation between concrete von Neumann algebras.
- `VonNeumannAlgebra.isTypeI_iff_of_starAlgEquiv`: invariance of Murray–von Neumann Type $\mathrm{I}$ under unital `⋆`-algebra isomorphisms.
- `VonNeumannAlgebra.isTypeI_of_unitaryEquiv_piInftyVNA_indexedMatrixVNA`, `VonNeumannAlgebra.exists_unitaryEquiv_piInftyVNA_indexedMatrixVNA_of_isTypeI`, `VonNeumannAlgebra.isTypeI_iff_unitaryEquiv_piInftyVNA_indexedMatrixVNA`: the full Type $\mathrm{I}$ classification theorem.
- `VonNeumannAlgebra.isTypeI_twoBlockMixedMatrixVNA_witness`, `VonNeumannAlgebra.exists_unitaryEquiv_diagVonNeumannAlgebra`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for global structure and decomposition theorem for Murray-von Neumann Type I concrete von Neumann algebras. (14 declarations; Murray & von Neumann 1936; von Neumann 1949; Bing-Ren 1992)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [von Neumann 1949](https://doi.org/10.2307/1969463), *On Rings of Operators. Reduction Theory*; [Bing-Ren 1992](https://doi.org/10.1142/1635), *Introduction to Operator Algebras*


### Type I₁ Central Summands, Factor Primality, and Real Rank Zero

`PaperLib.Analysis.VonNeumannAlgebra.TypeOneSummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeOneSummand.lean) · 18 public theorems · 7 definitions · 1,177 lines

This module develops three fundamental structural properties of concrete von Neumann algebras `M : VonNeumannAlgebra H` on a complex Hilbert space `H`:

1. **Real rank zero** (`VonNeumannAlgebra.hasRealRankZero`): every concrete von Neumann algebra `M` has Brown–Pedersen real rank zero (`CStarAlgebra.HasRealRankZero M`), proved via the Borel functional calculus (`ContinuousLinearMap.borelCalculus`) by truncating small spectral values to `ε / 3`. Consequently, self-adjoint elements of `M` lie in the norm closure of the real span of $*$-projections (`VonNeumannAlgebra.mem_closure_realSpan_isStarProjection`).
2. **Factor primality** (`VonNeumannAlgebra.isPrimeRing_of_isFactor`): on a nontrivial Hilbert space `H`, every factor `M` (`M.center = ⊥`) is a prime ring (`IsPrimeRing M`), proved via the orthogonal projection `c(b)` onto the central-orbit subspace $K(b) = \overline{\mathrm{span}_{\mathbb{C}}\{r(b v) : r \in M,\, v \in H\}}$.
3. **Peirce nondegeneracy and Martindale additivity without Type $\mathrm{I}_1$ central summands** (`VonNeumannAlgebra.HasTypeIOneCentralSummand`, `VonNeumannAlgebra.exists_proj_peirce_nondegenerate_of_not_hasTypeIOneCentralSummand`, `VonNeumannAlgebra.map_add_of_bijective_mul_of_not_hasTypeIOneCentralSummand`, `VonNeumannAlgebra.ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand`): whenever `M` has no nonzero central abelian projection, Zorn's lemma and polar decomposition produce a $*$-projection `e : M` whose left and right Peirce corners are nondegenerate, so every multiplicative bijection out of `M` onto an associative ring is additive.

**Main declarations**

- `VonNeumannAlgebra.HasTypeIOneCentralSummand`, `VonNeumannAlgebra.hasTypeIOneCentralSummand_def`, `VonNeumannAlgebra.hasTypeIOneCentralSummand_iff`.
- `VonNeumannAlgebra.hasRealRankZero`, `VonNeumannAlgebra.mem_closure_realSpan_isStarProjection`.
- `VonNeumannAlgebra.isPrimeRing_of_isFactor`.
- `VonNeumannAlgebra.exists_proj_peirce_nondegenerate_of_not_hasTypeIOneCentralSummand`, `VonNeumannAlgebra.map_add_of_bijective_mul_of_not_hasTypeIOneCentralSummand`, `VonNeumannAlgebra.ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand`, `VonNeumannAlgebra.ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand_def`, `VonNeumannAlgebra.ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand_apply`, `VonNeumannAlgebra.ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand_symm_apply_apply`, `VonNeumannAlgebra.apply_ringEquivOfBijectiveMulOfNotHasTypeIOneCentralSummand_symm_apply`.
- `VonNeumannAlgebra.isPrimeRing_top_euclideanSpace_two`, `VonNeumannAlgebra.not_hasTypeIOneCentralSummand_top_euclideanSpace_two`, `VonNeumannAlgebra.map_add_of_bijective_mul_top_euclideanSpace_two`, `VonNeumannAlgebra.hasTypeIOneCentralSummand_diagVonNeumannAlgebra`, `VonNeumannAlgebra.diagScaleNormMap`, `VonNeumannAlgebra.diagScaleNormMap_def`, `VonNeumannAlgebra.diagScaleNormMap_apply`, `VonNeumannAlgebra.not_map_add_diagScaleNormMap`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Type I_1 central summands, factor primality, Brown-Pedersen real rank zero, and multiplicative-bijection additivity. (18 declarations; Brown & Pedersen 1991; Murray & von Neumann 1936; Jacobson & Rickart 1950)

**Sources**: [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*; [Bing-Ren 1992](https://doi.org/10.1142/1635), *Introduction to Operator Algebras*; [Brown & Pedersen 1991](https://doi.org/10.1016/0022-1236(91)90056-b), *C∗-algebras of real rank zero*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Jacobson & Rickart 1950](https://doi.org/10.1090/s0002-9947-1950-0038335-x), *Jordan homomorphisms of rings*


### Type Classification Base-Case and Sharpness Witnesses

`PaperLib.Analysis.VonNeumannAlgebra.TypeWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/TypeWitnesses.lean) · 8 public theorems · 1 definitions · 294 lines

Concrete operator-algebraic witnesses (under standard Lean axioms) showing nontriviality and sharpness of the Murray--von Neumann type predicates defined in `PaperLib.Analysis.VonNeumannAlgebra.TypeClasses`:

- $\mathcal{B}(\mathbb{C}^n)$ ($n \ge 1$) is of Type $\mathrm{I}_n$, finite, not Type $\mathrm{II}_1$, and not properly infinite.
- The diagonal von Neumann algebra $\ell^\infty(\{0, 1\})$ on $\mathbb{C}^2$ is of Type $\mathrm{I}_1$.
- $\mathcal{B}(\ell^2(\mathbb{N}))$ is properly infinite.
- Every Type $\mathrm{II}_1$ factor in the dimension-function sense satisfies `IsTypeII1`.

**Main declarations**

- `VonNeumannAlgebra.isTypeIn_top_euclideanSpace`
- `VonNeumannAlgebra.isFinite_top_euclideanSpace`
- `VonNeumannAlgebra.isTypeIn_one_diagVonNeumannAlgebra`
- `VonNeumannAlgebra.isProperlyInfinite_top_lp_nat`
- `VonNeumannAlgebra.isMinimalProjection_of_isAbelianProjection_of_isProjectionCentral`
- `VonNeumannAlgebra.isTypeII1_of_isTypeII1Factor`
- `VonNeumannAlgebra.not_isTypeII1_top_euclideanSpace`
- `VonNeumannAlgebra.not_isProperlyInfinite_top_euclideanSpace`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for concrete finite-dimensional, diagonal, and infinite-dimensional witnesses for Murray-von Neumann type predicates. (8 declarations; Murray & von Neumann 1936; Murray & von Neumann 1943; von Neumann 1949)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Sunder 1987](https://doi.org/10.1007/978-1-4613-8669-8), *An Invitation to von Neumann Algebras*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*; [Murray & von Neumann 1943](https://doi.org/10.2307/1969107), *On Rings of Operators. IV*; [von Neumann 1949](https://doi.org/10.2307/1969463), *On Rings of Operators. Reduction Theory*


### Ultraweakly Closed Images of Normal $*$-Homomorphisms and Split Jordan Maps

`PaperLib.Analysis.VonNeumannAlgebra.UltraweakImage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/UltraweakImage.lean) · 8 public theorems · 7 definitions · 891 lines

This module establishes the Kadison–Ringrose ultraweak closedness theorem (Proposition 7.1.15) for ultraweakly continuous non-unital $*$-homomorphisms, non-unital $*$-anti-homomorphisms, and orthogonally split sums $\sigma_1 + \sigma_2$ between concrete von Neumann algebras, together with the resulting corner and ambient von Neumann algebra constructions.

**Main declarations**

- `VonNeumannAlgebra.IsNonUnitalStarHom.exists_central_kernel_projection`, `VonNeumannAlgebra.IsNonUnitalStarAntiHom.exists_central_kernel_projection`: central support projection $z \in Z(M)$ of an ultraweakly continuous $*$-(anti-)homomorphism $\sigma$ (whose complement $1 - z$ is the central projection of $\ker(\sigma)$).
- `VonNeumannAlgebra.IsNonUnitalStarHom.isClosed_image_ultraweakOfCLM`, `VonNeumannAlgebra.IsNonUnitalStarAntiHom.isClosed_image_ultraweakOfCLM`, `VonNeumannAlgebra.isClosed_image_ultraweakOfCLM_add_of_mul_eq_zero`: ultraweak closedness of ranges.
- `VonNeumannAlgebra.cornerVonNeumannAlgebraOfHomAddAntiHom`, `VonNeumannAlgebra.mem_cornerVonNeumannAlgebraOfHomAddAntiHom_iff`, `VonNeumannAlgebra.vonNeumannAlgebraOfHomAddAntiHom`, `VonNeumannAlgebra.mem_vonNeumannAlgebraOfHomAddAntiHom_iff`, `VonNeumannAlgebra.vonNeumannAlgebraOfHomAddAntiHom_le`: concrete von Neumann algebra structures on the ranges of orthogonally split sums.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for ultraweak closedness of images of normal *-homomorphisms, *-anti-homomorphisms, and orthogonally split Jordan maps. (8 declarations; Størmer 1965; Jacobson & Rickart 1950; Sakai 1998)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Størmer 1965](https://doi.org/10.1090/s0002-9947-1965-0185463-5), *On the Jordan structure of C*-algebras*; [Jacobson & Rickart 1950](https://doi.org/10.1090/s0002-9947-1950-0038335-x), *Jordan homomorphisms of rings*; [Sakai 1998](https://doi.org/10.1007/978-3-642-61993-9), *C*-Algebras and W*-Algebras*


### Unitary Borel Logarithms, Spectral Approximations, and Normal Spectral Distance

`PaperLib.Analysis.VonNeumannAlgebra.UnitaryBorelLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/UnitaryBorelLog.lean) · 8 public theorems · 7 definitions · 1,171 lines

Borel functional calculus results (under standard Lean axioms) for unitary, self-adjoint, and normal operators in concrete von Neumann algebras and $C^*$-algebras:

- Existence of a self-adjoint Borel logarithm $h \in \{u\}'' \le M$ with $0 \le h \le 1$, $\sigma_{\mathbb{R}}(h) \subseteq [0, 1]$, and $\exp(2\pi i h) = u$ for every unitary $u \in M$.
- Norm approximation of any unitary in $M$ by finite-spectrum unitaries in $M$.
- Finite orthogonal spectral-projection decomposition of any finite-spectrum unitary in $M$.
- Spectral perturbation bound: for a normal element $b$ of a $C^*$-algebra and any $\lambda \in \sigma(a)$, the distance from $\lambda$ to $\sigma(b)$ is at most $\|a - b\|$.
- Self-adjoint Borel sign decomposition, positive spectral cutoffs, and generation of a von Neumann algebra by its projections (commutant criterion).

**Main declarations**

- `VonNeumannAlgebra.norm_sub_ge_of_mem_spectrum_of_forall_le`
- `VonNeumannAlgebra.exists_spectrum_dist_le_norm_sub`
- `VonNeumannAlgebra.exists_unitary_borelLog_spectrum_Icc`
- `VonNeumannAlgebra.exists_finiteSpectrum_unitary_approx`
- `VonNeumannAlgebra.exists_orthogonal_proj_sum_of_finite_spectrum_unitary`
- `VonNeumannAlgebra.exists_proj_selfAdjoint_sign_split`
- `VonNeumannAlgebra.exists_proj_pos_cutoff`
- `VonNeumannAlgebra.mem_commutant_of_forall_commute_isStarProjection`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Borel functional calculus logarithms of unitaries, finite-spectrum unitary approximations, and normal spectral distance bounds. (8 declarations; Fuglede 1950; Putnam 1951; Brown & Pedersen 1991)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/015), *Fundamentals of the Theory of Operator Algebras. Volume I*; [Arveson 1976](https://doi.org/10.1007/978-1-4612-6371-5), *An Invitation to C*-Algebras*; [Fuglede 1950](https://doi.org/10.1073/pnas.36.1.35), *A Commutativity Theorem for Normal Operators*; [Putnam 1951](https://doi.org/10.2307/2372180), *On Normal Operators in Hilbert Space*; [Brown & Pedersen 1991](https://doi.org/10.1016/0022-1236(91)90056-b), *C∗-algebras of real rank zero*


### Unitary Orbit Convex Hulls and Tracial Majorization in von Neumann Algebras

`PaperLib.Analysis.VonNeumannAlgebra.UnitaryOrbitMajorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/UnitaryOrbitMajorization.lean) · 37 public theorems · 4 definitions · 673 lines

Flags: **2 megatheorems** (stated, not proved) · 3 results depend on megatheorems

This module develops unitary orbits, shifted positive-part spectral truncations, and tracial majorization on concrete von Neumann algebras, proves commutative and scalar base cases together with hypothesis-sharpness counterexamples on the diagonal algebra on $\mathbb{C}^2$ under standard Lean axioms, and states the two published theorems of F. Hiai and Y. Nakamura (*Trans. Amer. Math. Soc.* **323** (1991), 1–38, Theorems 2.1 and 6.4) characterizing the ultraweak and operator-norm closed convex hulls of unitary orbits of self-adjoint operators together with their corollaries.

**Megatheorems (literature results taken as axioms)**

- `hiaiNakamura_tracial_majorization_iff` — Hiai–Nakamura tracial majorization theorem [Hiai & Nakamura 1991; Hiai 2021]
- `hiaiNakamura_ultraweakClosure_convexHull_unitaryOrbit_eq_closure` — Hiai–Nakamura norm–ultraweak closure theorem for unitary orbits [Hiai & Nakamura 1991]

**Main declarations**

- **Unitary orbits** (`namespace PaperLib.VonNeumannAlgebra`): `PaperLib.VonNeumannAlgebra.unitaryOrbit`, `PaperLib.VonNeumannAlgebra.mem_unitaryOrbit_iff`, `PaperLib.VonNeumannAlgebra.self_mem_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.nonempty_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.norm_eq_of_mem_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.isBounded_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.isBounded_convexHull_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.isSelfAdjoint_of_mem_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.unitaryOrbit_of_comm`, `PaperLib.VonNeumannAlgebra.unitaryOrbit_algebraMap`.
- **Shifted positive parts and tracial majorization** (`namespace PaperLib.VonNeumannAlgebra`): `PaperLib.VonNeumannAlgebra.shiftedPosPart`, `PaperLib.VonNeumannAlgebra.shiftedPosPart_nonneg`, `PaperLib.VonNeumannAlgebra.isSelfAdjoint_shiftedPosPart`, `PaperLib.VonNeumannAlgebra.shiftedPosPart_algebraMap`, `PaperLib.VonNeumannAlgebra.shiftedPosPart_conj_unitary`, `PaperLib.VonNeumannAlgebra.IsTraciallyMajorizedBy`, `PaperLib.VonNeumannAlgebra.isTraciallyMajorizedBy_iff`, `PaperLib.VonNeumannAlgebra.IsTraciallyMajorizedBy.refl`, `PaperLib.VonNeumannAlgebra.IsTraciallyMajorizedBy.trans`, `PaperLib.VonNeumannAlgebra.isTraciallyMajorizedBy_iff_complexOrder`, `PaperLib.VonNeumannAlgebra.isTraciallyMajorizedBy_of_mem_unitaryOrbit`, `PaperLib.VonNeumannAlgebra.isTraciallyMajorizedBy_algebraMap_re_map`.
- **Base cases and sharpness counterexamples under standard Lean axioms**: `PaperLib.VonNeumannAlgebra.ultraweakClosure_singleton`, `PaperLib.VonNeumannAlgebra.ultraweakClosure_convexHull_unitaryOrbit_eq_closure_of_comm`, `PaperLib.VonNeumannAlgebra.isTraciallyMajorizedBy_algebraMap_iff`, `PaperLib.VonNeumannAlgebra.mem_ultraweakClosure_convexHull_unitaryOrbit_algebraMap_iff`, `PaperLib.VonNeumannAlgebra.exists_not_isFactor_isTraciallyMajorizedBy_not_mem_ultraweakClosure`, `PaperLib.VonNeumannAlgebra.exists_not_isFaithful_isTraciallyMajorizedBy_algebraMap_ne`.
- **Hiai–Nakamura (1991) megatheorems and corollaries**: `PaperLib.VonNeumannAlgebra.hiaiNakamura_tracial_majorization_iff`, `PaperLib.VonNeumannAlgebra.hiaiNakamura_ultraweakClosure_convexHull_unitaryOrbit_eq_closure`, `PaperLib.VonNeumannAlgebra.mem_ultraweakClosure_convexHull_unitaryOrbit_iff_mem_closure`, `PaperLib.VonNeumannAlgebra.mem_closure_convexHull_unitaryOrbit_iff_isTraciallyMajorizedBy`, `PaperLib.VonNeumannAlgebra.algebraMap_re_map_mem_closure_convexHull_unitaryOrbit`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for unitary orbits, shifted positive-part spectral truncations, tracial majorization, and commutative sharpness witnesses. (34 declarations; Hiai & Nakamura 1991; Hiai 2021; Kadison & Ringrose 1997)
- *theorem, exact match* — Hiai-Nakamura characterization of the ultraweak closure of the convex hull of a self-adjoint unitary orbit via tracial majorization. (1 declaration; Hiai & Nakamura 1991; Hiai 2021)
- *theorem, exact match* — Hiai-Nakamura theorem equating the ultraweak and operator-norm closures of the convex hull of a self-adjoint unitary orbit in sigma-finite von Neumann algebras. (1 declaration; Hiai & Nakamura 1991)
- *theorem, close match* — Corollary giving membership equivalence between ultraweak and norm closures of the convex hull of a self-adjoint unitary orbit. (1 declaration; Hiai & Nakamura 1991)
- *theorem, close match* — Corollary characterizing norm-closure membership in the convex hull of a unitary orbit by tracial majorization. (1 declaration; Hiai & Nakamura 1991; Hiai 2021)
- *theorem, close match* — Corollary recovering Dixmier-type scalar trace approximation in the norm closure of the convex hull of a self-adjoint unitary orbit. (1 declaration; Hiai & Nakamura 1991; Kadison & Ringrose 1997)

**Sources**: [Hiai 2021](https://doi.org/10.4171/elm/32), *Lectures on Selected Topics in von Neumann Algebras*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Hiai & Nakamura 1991](https://doi.org/10.1090/s0002-9947-1991-0984856-9), *Closed Convex Hulls of Unitary Orbits in von Neumann Algebras*; [Hiai 2021](https://doi.org/10.1007/978-981-33-4199-9), *Quantum f-Divergences in von Neumann Algebras*; [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*


### Monotone Subequivalence and Reducing Halving for Unitaries

`PaperLib.Analysis.VonNeumannAlgebra.UnitaryReducingHalving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/UnitaryReducingHalving.lean) · 3 public theorems · 4 definitions · 1,399 lines

Develops the projection-comparison and spectral-median machinery underlying Fillmore's theorem (P. A. Fillmore, *On products of symmetries*, Canad. J. Math. 18 (1966), 897–900):

**Main results**

- `PaperLib.VonNeumannAlgebra.murrayVonNeumannSubequiv_projSupFamily_of_monotone`: the supremum of a monotone increasing sequence of projections each Murray–von Neumann subequivalent to a fixed projection `A` is itself subequivalent to `A`.
- `PaperLib.VonNeumannAlgebra.exists_reducing_halving_of_isProperlyInfinite`: every unitary in a properly infinite concrete von Neumann algebra commutes with a projection `E` satisfying `E ~ 1 - E ~ 1`.
- `PaperLib.VonNeumannAlgebra.exists_countable_reducing_partition_of_isProperlyInfinite`: every unitary in a properly infinite concrete von Neumann algebra commutes with a countable orthogonal partition of unity `(f n)` with `f n ~ 1` for every `n`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for monotone projection subequivalence and reducing halving partitions for unitaries in properly infinite von Neumann algebras. (3 declarations; Fillmore 1966; Halmos & Kakutani 1958; Murray & von Neumann 1936)

**Sources**: [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/016), *Fundamentals of the Theory of Operator Algebras. Volume II*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10453-8), *Theory of Operator Algebras III*; [Fillmore 1966](https://doi.org/10.4153/cjm-1966-090-5), *On Products of Symmetries*; [Halmos & Kakutani 1958](https://doi.org/10.1090/s0002-9904-1958-10156-1), *Products of symmetries*; [Murray & von Neumann 1936](https://doi.org/10.2307/1968693), *On Rings of Operators*


### Weights, Subadditive Weights, and Monotone Net Convergence on Von Neumann Algebras

`PaperLib.Analysis.VonNeumannAlgebra.Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VonNeumannAlgebra/Weights.lean) · 51 public theorems · 12 definitions · 1,355 lines

This module develops Vigier's monotone net convergence theorem and the general theory of weights and subadditive weights on concrete von Neumann algebras `M : VonNeumannAlgebra H`:

- `VonNeumannAlgebra.exists_isLUB_of_directedOn_of_bddAbove`, `VonNeumannAlgebra.tendsto_sot_of_isLUB_directedOn`, and `VonNeumannAlgebra.tendsto_ultraweak_of_isLUB_directedOn`: every nonempty upward-directed, order-bounded family of self-adjoint operators in `M` admits a least upper bound in `M` and converges to it in both the strong operator topology and the ultraweak ($\sigma$-weak) topology.
- `VonNeumannAlgebra.IsSubadditiveWeight`, `VonNeumannAlgebra.IsWeight`, `VonNeumannAlgebra.PreservesDirectedSuprema`, and `VonNeumannAlgebra.IsSigmaWeaklyLowerSemicontinuous`: subadditive weights, additive weights, directed-supremum preservation, and $\sigma$-weak lower semi-continuity on `M₊`, with full `_def`, `_iff`, sublevel-closedness, and net-convergence APIs.
- `IsSubadditiveWeight.preservesDirectedSuprema_of_isSigmaWeaklyLowerSemicontinuous`: every $\sigma$-weakly lower semi-continuous subadditive weight on `M` preserves directed suprema.
- `LinearIsometryEquiv.conjVonNeumannAlgebra`, `LinearIsometryEquiv.conjOrderIso`, `LinearIsometryEquiv.conjUltraweakHomeomorph`, and `VonNeumannAlgebra.exists_linearIsometryEquiv_lp_two_of_separable_infiniteDimensional`: unitary conjugation of concrete von Neumann algebras, preservation of weights and order/ultraweak properties, and canonical identification of any separable infinite-dimensional complex Hilbert space with $\ell^2(\mathbb{N}, \mathbb{C})$.
- `VonNeumannAlgebra.vectorWeight` and concrete positive/negative witnesses.

**Main declarations**

- `VonNeumannAlgebra.exists_isLUB_of_directedOn_of_bddAbove`
- `VonNeumannAlgebra.tendsto_sot_of_isLUB_directedOn`
- `VonNeumannAlgebra.tendsto_ultraweak_of_isLUB_directedOn`
- `VonNeumannAlgebra.IsSubadditiveWeight`
- `VonNeumannAlgebra.IsWeight`
- `VonNeumannAlgebra.PreservesDirectedSuprema`
- `VonNeumannAlgebra.IsSigmaWeaklyLowerSemicontinuous`
- `IsSubadditiveWeight.preservesDirectedSuprema_of_isSigmaWeaklyLowerSemicontinuous`
- `LinearIsometryEquiv.conjVonNeumannAlgebra`
- `LinearIsometryEquiv.conjOrderIso`
- `LinearIsometryEquiv.conjUltraweakHomeomorph`
- `VonNeumannAlgebra.preservesDirectedSuprema_conjWeight_iff`
- `VonNeumannAlgebra.exists_linearIsometryEquiv_lp_two_of_separable_infiniteDimensional`
- `VonNeumannAlgebra.vectorWeight`

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Vigier monotone net convergence, weights, subadditive weights, directed suprema, and sigma-weak lower semicontinuity. (51 declarations; Haagerup 1979; Haagerup 1979; Sakai 1991)

**Sources**: [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Haagerup 1979](https://doi.org/10.1016/0022-1236(79)90053-3), *Operator valued weights in von Neumann algebras, I*; [Haagerup 1979](https://doi.org/10.1016/0022-1236(79)90072-7), *Operator valued weights in von Neumann algebras, II*; [Sakai 1991](https://doi.org/10.1017/cbo9780511662218), *Operator Algebras in Dynamical Systems*


