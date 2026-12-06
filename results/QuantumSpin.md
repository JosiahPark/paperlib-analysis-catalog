# Quantum Spin

Area `PaperLib.Analysis.QuantumSpin` of DeepMind's PaperLib: 13 modules, 376 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DuhamelFalkBruch` | 39 | Duhamel Inner Product, Peierls–Bogolubov, and Falk–Bruch Inequalities |
| `EuclideanKernels` | 20 | Continuum-Subordinated Euclidean Resolvent Lattice Kernels |
| `LatticePoisson` | 15 | Lattice Norm Inequalities, Basset $K_{1/2}$ Integral, and Shifted Jacobi--Poisson Summation |
| `LatticeWalks` | 54 | Lattice Nearest-Neighbour Random Walks and Torus Crossing Geometry |
| `MatrixReflectionPositivity` | 19 | Abstract Matrix Reflection Positivity Trace Inequality |
| `ReflectionPositivity` | 11 | Reflection-Positive Periodic Lattice Kernels |
| `SpinHamiltonians` | 56 | Quantum Spin-S Hamiltonians, Zero-Temperature Limits, and Trotter Correlation Inequalities |
| `SpinInteractions` | 14 | Isotropic $\ell^2$ Power-Law Kernels and Admissible Spin Interactions |
| `SpinOperators` | 87 | Spin-S Operators, Rodrigues Rotations, and Lattice Embeddings |
| `ThermodynamicLimit` | 9 | Thermodynamic Limit: Symmetries, Ground-State Limits, and Periodic Boundary Conditions |
| `TorusLattice` | 25 | Discrete Torus Lattice, Dual Torus Fourier Inversion, Laplacian & Plane Reflections |
| `VanHoveSubadditivity` | 23 | Van Hove Sequences, Block Subadditivity, and Thermodynamic Limit of Spin Systems |
| `WalkReflection` | 4 | Random-Walk Reflection Positivity and Odd-Mesh Scaling |

### Duhamel Inner Product, Peierls–Bogolubov, and Falk–Bruch Inequalities

`PaperLib.Analysis.QuantumSpin.DuhamelFalkBruch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/DuhamelFalkBruch.lean) · 39 public theorems · 6 definitions · 1,485 lines

Flags: 2 formalization caveats

This file develops finite-dimensional quantum statistical mechanics around the Gibbs state, the Bogoliubov–Duhamel inner product, Peierls–Bogolubov perturbation bounds, symmetrized trace inequalities, and the Falk–Bruch inequality.

**Main declarations**

- `QuantumSpin.gibbsPartition`, `QuantumSpin.gibbsPartition_pos`: Gibbs partition function and its positivity for nonempty Hermitian systems.
- `QuantumSpin.gibbsExpectation`, `QuantumSpin.gibbsExpectation_one`, `QuantumSpin.gibbsExpectation_conjTranspose_mul_self_nonneg`: normalized Gibbs state and positivity on $A^\dagger A$.
- `QuantumSpin.duhamelInner`, `QuantumSpin.duhamelInner_conj_symm`, `QuantumSpin.duhamelInner_self_nonneg`, `QuantumSpin.norm_duhamelInner_sq_le`: Bogoliubov–Duhamel inner product, conjugate symmetry, nonnegativity, and Cauchy–Schwarz.
- `QuantumSpin.duhamelInner_comm_left`, `QuantumSpin.duhamelInner_comm_eq_gibbs`, `QuantumSpin.gibbsExpectation_doubleComm_nonneg`, `QuantumSpin.convexOn_duhamelIntegrand`, `QuantumSpin.duhamelInner_self_le_symm_expectation`, `QuantumSpin.bogolubov_inequality`: commutator identities, integrand convexity, symmetrized bound, and Bogoliubov's inequality.
- `QuantumSpin.hasDerivAt_trace_exp_add_smul`, `QuantumSpin.hasDerivAt_trace_exp_add_smul_mul`, `QuantumSpin.convexOn_log_trace_exp_add`, `QuantumSpin.abs_log_trace_exp_add_sub_le`, `QuantumSpin.trace_exp_add_le_two_mul_of_commute`: trace exponential derivatives, log-trace convexity, Peierls–Bogolubov perturbation bound, and $\mathbb{Z}_2$-symmetric trace bounds.
- `QuantumSpin.falkBruchPhi`, `QuantumSpin.sqrt_le_falkBruchPhi`, `QuantumSpin.falkBruchPhi_le_sqrt_add`, `QuantumSpin.strictMonoOn_falkBruchPhi`, `QuantumSpin.concaveOn_falkBruchPhi`, `QuantumSpin.falkBruch_inequality`, `QuantumSpin.falkBruch_linear_inequality`: the Falk–Bruch function, its monotonicity and concavity, and the Falk–Bruch inequalities.

**Literature-linked results**

- *theorem, close match* — Peierls-Bogoliubov trace inequalities and Falk-Bruch correlation inequalities relating expectation values and Duhamel inner products. (39 declarations; Dyson, Lieb & Simon 1978; Fröhlich, Israel, Lieb & Simon 1978; Gustafson & Sigal 2020)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Gustafson & Sigal 2020](https://doi.org/10.1007/978-3-030-59562-3), *Mathematical Concepts of Quantum Mechanics*


### Continuum-Subordinated Euclidean Resolvent Lattice Kernels

`PaperLib.Analysis.QuantumSpin.EuclideanKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/EuclideanKernels.lean) · 20 public theorems · 15 definitions · 1,220 lines

Flags: 2 formalization caveats

Definition, summability, and reflection positivity of continuum-subordinated Euclidean lattice resolvent kernels on $\mathbb{Z}^d$:

- `QuantumSpin.euclidResolventKernel`, `QuantumSpin.euclidIntegrand_integrableOn_and_le`, `QuantumSpin.summable_euclidResolventKernel`: heat-kernel-subordinated Euclidean resolvent interaction on $\mathbb{Z}^d$ and exponential tail summability for $m^2 > 0$.
- `QuantumSpin.EuclidTransIndex`, `QuantumSpin.EuclidIndex`, `QuantumSpin.euclidModeEnergy`, `QuantumSpin.euclidRate`, `QuantumSpin.euclidWeight`, `QuantumSpin.euclidFeature`: transverse Jacobi--Poisson Fourier mode weights, decay rates, and half-torus reflection features.
- `QuantumSpin.periodicCoupling_euclidResolvent_eq`, `QuantumSpin.isReflectionPositiveKernel_euclidResolvent`: exact spectral-Poisson factorization of the periodized resolvent kernel across a torus hyperplane cut and reflection positivity at every lattice scale $\ell$.

**Public declarations** (extracted from source; the module docstring lists none)

`euclidResolventKernel`, `euclidResolventKernel_apply`, `euclidResolventKernel_zero`, `euclidResolventKernel_neg`, `euclidResolventKernel_flip_invariant`, `euclidResolventKernel_nonneg`, `euclidIntegrand_integrableOn_and_le`, `summable_euclidResolventKernel`, `EuclidTransIndex`, `EuclidIndex`, `euclidModeEnergy`, `euclidModeEnergy_def`, `euclidRate`, `euclidRate_def`, `euclidWeight`, `euclidWeight_def`, `euclidFeature`, `euclidFeature_def`, `euclidModeEnergy_ge`, `le_euclidRate`, `summable_exp_neg_trans_natAbs`, `euclidWeight_pos`, `exp_div_one_sub_exp_le`, `summable_euclidWeight`, `abs_euclidFeature_le_one`, `periodicCoupling_euclidResolvent_eq`, `isReflectionPositiveKernel_euclidResolvent`

**Literature-linked results**

- *theorem, close match* — Flip invariance, summability, exponential-integral representation, and reflection positivity of Euclidean lattice resolvent kernels. (20 declarations; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009; Dyson, Lieb & Simon 1978)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*


### Lattice Norm Inequalities, Basset $K_{1/2}$ Integral, and Shifted Jacobi--Poisson Summation

`PaperLib.Analysis.QuantumSpin.LatticePoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/LatticePoisson.lean) · 15 public theorems · 1 definitions · 493 lines

Analytic and lattice summation building blocks used for continuum-subordinated Euclidean lattice kernels on $\mathbb{Z}^d$:

- `QuantumSpin.update_neg_eq_zero_iff`, `QuantumSpin.sum_sq_update_neg`, `QuantumSpin.natAbs_cast_eq_abs`, `QuantumSpin.natAbs_cast_sq`, `QuantumSpin.natAbs_cast_le_sq`, `QuantumSpin.sq_sum_natAbs_le_mul_sum_sq`: coordinate-hyperplane flip invariance and $\ell^1$/$\ell^2$ integer-vector comparisons.
- `QuantumSpin.integrable_tsum_of_summable_norm`, `QuantumSpin.integrableOn_inv_sqrt_mul_exp_sub_inv`, `QuantumSpin.integral_inv_sqrt_mul_exp_sub_inv`: countable Fubini integrability criterion and the Laplace--Basset $K_{1/2}$ integral $\int_0^\infty \sigma^{-1/2} e^{-B\sigma - A/\sigma}\,d\sigma$.
- `QuantumSpin.summable_exp_neg_mul_natAbs`, `QuantumSpin.tsum_exp_neg_abs_int_shift`, `QuantumSpin.gaussTrigMode`, `QuantumSpin.abs_gaussTrigMode_le_one`, `QuantumSpin.summable_exp_neg_shifted_sq`, `QuantumSpin.tsum_exp_neg_mul_shifted_sq`, `QuantumSpin.tsum_fintype_prod`: shifted one-dimensional exponential/Gaussian sums, Jacobi--Poisson summation into real trigonometric modes, and finite-product `tsum` factorization.

**Public declarations** (extracted from source; the module docstring lists none)

`update_neg_eq_zero_iff`, `sum_sq_update_neg`, `natAbs_cast_eq_abs`, `natAbs_cast_sq`, `natAbs_cast_le_sq`, `sq_sum_natAbs_le_mul_sum_sq`, `integrable_tsum_of_summable_norm`, `integrableOn_inv_sqrt_mul_exp_sub_inv`, `integral_inv_sqrt_mul_exp_sub_inv`, `summable_exp_neg_mul_natAbs`, `tsum_exp_neg_abs_int_shift`, `gaussTrigMode`, `abs_gaussTrigMode_le_one`, `summable_exp_neg_shifted_sq`, `tsum_exp_neg_mul_shifted_sq`, `tsum_fintype_prod`

**Literature-linked results**

- *theorem, close match* — Lattice Euclidean norm inequalities, Basset K(1/2) integral evaluation, and shifted Jacobi-Poisson summation identities. (15 declarations; Biskup 2009; Fröhlich, Israel, Lieb & Simon 1978; Hörmander 2003)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*


### Lattice Nearest-Neighbour Random Walks and Torus Crossing Geometry

`PaperLib.Analysis.QuantumSpin.LatticeWalks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/LatticeWalks.lean) · 54 public theorems · 13 definitions · 905 lines

Flags: 2 formalization caveats

Nearest-neighbour random walks on $\mathbb{Z}^d$, their periodized torus counts, cut-hyperplane strip indices, walk reversal--reflection involutions, and half-torus embedding identities:

- `QuantumSpin.walkStep`, `QuantumSpin.walkCount`, `QuantumSpin.walkKernel`: unit steps, $N$-step walk counts, and the random-walk interaction kernel on $\mathbb{Z}^d$.
- `QuantumSpin.walkCount_even`, `QuantumSpin.walkCount_flip_invariant`, `QuantumSpin.walkCount_eq_card_walks`, `QuantumSpin.summable_walkKernel`: spatial symmetries, exact path counting, and summability for $0 \le \lambda < 1$.
- `QuantumSpin.walkPos`, `QuantumSpin.joinWalk`, `QuantumSpin.stripIdx`, `QuantumSpin.reflectZ`, `QuantumSpin.revReflectWalk`, `QuantumSpin.crossCount`: lattice trajectory positions, path concatenation, strip parity, integer reflections, and crossing counts.
- `QuantumSpin.liftRight`, `QuantumSpin.liftLeft`, `QuantumSpin.periodicCoupling_sub_torusReflect_eq`: canonical fundamental-domain lifts from the right half-torus and exact periodized walk representation across a torus cut hyperplane.

**Public declarations** (extracted from source; the module docstring lists none)

`walkStep`, `walkStep_apply`, `walkCount`, `walkCount_zero`, `walkCount_succ`, `walkKernel`, `walkKernel_apply`, `walkCount_even`, `walkCount_flip_invariant`, `walkCount_eq_card_walks`, `summable_and_tsum_walkCount`, `summable_walkKernel_prod`, `summable_walkKernel`, `walkPos`, `walkPos_def`, `walkPos_zero`, `walkPos_step`, `walkPos_end`, `walkPos_add`, `joinWalk`, `joinWalk_lt`, `joinWalk_mid`, `joinWalk_add`, `joinWalk_eq_of_splits`, `walkPos_joinWalk_le`, `walkPos_joinWalk_succ`, `walkPos_joinWalk_add_le`, `walkPos_congr_cast`, `stripIdx`, `stripIdx_def`, `reflectZ`, `reflectZ_def`, `reflectZ_apply_same`, `reflectZ_apply_ne`, `reflectZ_involutive`, `stripIdx_reflectZ`, `stripIdx_add_two_mul`, `stripIdx_step_diff`, `reflectStep`, `reflectStep_apply` …

**Literature-linked results**

- *theorem, close match* — Combinatorial parity, reflection bijections across hyperplane cuts, and periodized torus walk-kernel identities. (54 declarations; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*


### Abstract Matrix Reflection Positivity Trace Inequality

`PaperLib.Analysis.QuantumSpin.MatrixReflectionPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/MatrixReflectionPositivity.lean) · 19 public theorems · 7 definitions · 959 lines

Finite-dimensional matrix reflection positivity trace bounds via the Lie--Trotter product formula and product-measure Cauchy--Schwarz integration:

- `QuantumSpin.conjMat`: entrywise complex conjugation of a complex matrix.
- `QuantumSpin.trace_exp_reflectionPositivity_diag_nonneg`, `QuantumSpin.trace_exp_reflectionPositivity_diag_im`: positivity and reality of the reflection-symmetric diagonal traces.
- `QuantumSpin.trace_exp_reflectionPositivity_integral`: integral-form reflection positivity trace inequality for `NormedSpace.exp (A ⊗ₖ 1 + 1 ⊗ₖ B + ∫ i, C i ⊗ₖ D i ∂μ)`.
- `QuantumSpin.trace_exp_reflectionPositivity_sum`: finite-sum specialization for nonnegative weights `w : ι → ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`conjMat`, `conjMat_apply`, `conjMat_zero`, `conjMat_one`, `conjMat_add`, `conjMat_sub`, `conjMat_mul`, `conjMat_smul_real`, `conjMat_conjMat`, `conjMat_kronecker`, `trace_conjMat`, `exp_conjMat`, `trace_exp_reflectionPositivity_diag_nonneg`, `trace_exp_reflectionPositivity_diag_im`, `trace_exp_reflectionPositivity_diag_nonneg'`, `trace_exp_reflectionPositivity_diag_im'`, `trace_exp_reflectionPositivity_integral`, `trace_exp_reflectionPositivity_sum`

**Literature-linked results**

- *theorem, close match* — Abstract matrix reflection-positivity trace inequalities proved via Lie-Trotter product formulas and Cauchy-Schwarz. (19 declarations; Dyson, Lieb & Simon 1978; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*


### Reflection-Positive Periodic Lattice Kernels

`PaperLib.Analysis.QuantumSpin.ReflectionPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/ReflectionPositivity.lean) · 11 public theorems · 9 definitions · 1,486 lines

Reflection-positive periodic interaction kernels on `d`-dimensional discrete tori:

- `QuantumSpin.IsReflectionPositiveKernel`: even, flip-invariant, summable interaction admitting bounded finite-measure integral representations on every even torus `2 * m`.
- `QuantumSpin.IsReflectionPositiveKernel.of_integrable_sq`: constructor from `L²(μ)` witnesses.
- `QuantumSpin.IsReflectionPositiveKernel.zero`, `.smul_nonneg`, `.add`, `.finset_sum`: convex cone and finite-sum closure.
- `QuantumSpin.nnKernel`, `QuantumSpin.isReflectionPositiveKernel_nn`: nearest-neighbour kernel.
- `QuantumSpin.yukawaKernel`, `QuantumSpin.isReflectionPositiveKernel_yukawa`: Yukawa kernel.
- `QuantumSpin.l1PowerKernel`, `QuantumSpin.isReflectionPositiveKernel_l1Power`: $\ell^1$ power-law.

**Public declarations** (extracted from source; the module docstring lists none)

`IsReflectionPositiveKernel`, `IsReflectionPositiveKernel.of_integrable_sq`, `IsReflectionPositiveKernel.zero`, `IsReflectionPositiveKernel.smul_nonneg`, `IsReflectionPositiveKernel.add`, `IsReflectionPositiveKernel.finset_sum`, `nnKernel`, `nnKernel_apply`, `isReflectionPositiveKernel_nn`, `yukawaKernel`, `yukawaKernel_apply`, `isReflectionPositiveKernel_yukawa`, `l1PowerKernel`, `l1PowerKernel_apply`, `isReflectionPositiveKernel_l1Power`

**Literature-linked results**

- *theorem, close match* — Cone closure properties and explicit verification of reflection positivity for nearest-neighbor, Yukawa, and power-law kernels. (11 declarations; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009; Dyson, Lieb & Simon 1978)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*


### Quantum Spin-S Hamiltonians, Zero-Temperature Limits, and Trotter Correlation Inequalities

`PaperLib.Analysis.QuantumSpin.SpinHamiltonians` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/SpinHamiltonians.lean) · 56 public theorems · 13 definitions · 1,258 lines

Flags: 6 formalization caveats

Finite-volume and torus-periodized quantum spin-$S$ Heisenberg-type Hamiltonians on $\mathbb{Z}^d$, their partition functions, free energies per site, finite-temperature Gibbs states, ground-state free energies and expectations, zero-temperature limits as $\beta \to \infty$, concavity and magnetic-field reflection symmetry of the free energy, XXZ magnetization conservation, and Lie--Trotter transverse spin correlation bounds.

**Main declarations**

- `QuantumSpin.spinHamiltonian`, `QuantumSpin.periodicSpinHamiltonian`: finite-volume and torus-periodized spin-$S$ Hamiltonians.
- `QuantumSpin.spinPartition`, `QuantumSpin.finiteFreeEnergy`, `QuantumSpin.groundStateFreeEnergy`, `QuantumSpin.finiteGibbsState`, `QuantumSpin.groundStateExpectation` and their periodic counterparts.
- `QuantumSpin.isHermitian_spinHamiltonian`, `QuantumSpin.isHermitian_periodicSpinHamiltonian`, `QuantumSpin.norm_spinOp_le`, `QuantumSpin.norm_siteOp_spinOp_le`: Hermiticity and operator-norm bounds.
- `QuantumSpin.abs_finiteFreeEnergy_sub_groundState_le`, `QuantumSpin.abs_periodicFreeEnergy_sub_groundState_le`, `QuantumSpin.tendsto_finiteFreeEnergy_atTop`, `QuantumSpin.tendsto_finiteGibbsState_atTop`, `QuantumSpin.tendsto_periodicFreeEnergy_atTop`, `QuantumSpin.tendsto_periodicGibbsState_atTop`: quantitative zero-temperature free-energy bounds and $\beta \to \infty$ limits.
- `QuantumSpin.concaveOn_finiteFreeEnergy`, `QuantumSpin.finiteFreeEnergy_neg_field`, `QuantumSpin.exists_unitary_spinFlip_spinHamiltonian`, `QuantumSpin.commute_sum_spinOp_two_spinHamiltonian_zero`: concavity, global spin-flip symmetry, and XXZ magnetization conservation.
- `QuantumSpin.norm_finiteGibbsState_spinTwo_le_spinOne`, `QuantumSpin.norm_periodicGibbsState_spinTwo_le_spinOne`, `QuantumSpin.norm_periodicGibbsState_spinTwo_le_spinOne_of_le`, `QuantumSpin.norm_groundStateExpectation_spinTwo_le_spinOne`, `QuantumSpin.norm_periodicGroundStateExpectation_spinTwo_le_spinOne`, `QuantumSpin.norm_periodicGroundStateExpectation_spinTwo_le_spinOne_of_le`: Lie--Trotter correlation inequalities comparing $S^{(2)}$ and $S^{(1)}$ two-point expectations.

**Literature-linked results**

- *theorem, close match* — Hermiticity, partition positivity, zero-temperature free-energy convergence, and Trotter-type correlation bounds on lattice spin Hamiltonians. (56 declarations; Dyson, Lieb & Simon 1978; Fröhlich, Israel, Lieb & Simon 1978; Gustafson & Sigal 2020)

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Gustafson & Sigal 2020](https://doi.org/10.1007/978-3-030-59562-3), *Mathematical Concepts of Quantum Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*


### Isotropic $\ell^2$ Power-Law Kernels and Admissible Spin Interactions

`PaperLib.Analysis.QuantumSpin.SpinInteractions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/SpinInteractions.lean) · 14 public theorems · 2 definitions · 733 lines

Isotropic $\ell^2$ power-law lattice interactions on $\mathbb{Z}^d$, their mass-subordinated reflection positivity via `QuantumSpin.euclidResolventKernel`, and the inductive convex cone of admissible reflection-positive quantum spin interactions:

- `QuantumSpin.l2PowerKernel`, `QuantumSpin.summable_l2PowerKernel`, `QuantumSpin.l2Power_eq_integral_euclidResolvent`, `QuantumSpin.l2Weight_integrableOn_and_tsum`, `QuantumSpin.isReflectionPositiveKernel_l2Power`: isotropic $\ell^2$ power-law interaction $a \|z\|_2^{-s} \mathbf{1}_{\{z \neq 0\}}$, summability for $s > d$, mass-parameter Laplace subordination over `euclidResolventKernel`, and reflection positivity at every lattice scale.
- `QuantumSpin.SpinInteraction`, `QuantumSpin.SpinInteraction.isReflectionPositiveKernel`, `QuantumSpin.SpinInteraction.even`, `QuantumSpin.SpinInteraction.flip_invariant`, `QuantumSpin.SpinInteraction.summable`, `QuantumSpin.SpinInteraction.nonneg`: inductive convex cone generated by nearest-neighbour, Yukawa, $\ell^1$ power-law, nearest-neighbour random-walk, continuum Euclidean resolvent, and $\ell^2$ power-law interactions closed under odd-integer subsampling.

**Public declarations** (extracted from source; the module docstring lists none)

`l2PowerKernel`, `l2PowerKernel_apply`, `l2PowerKernel_zero`, `l2PowerKernel_neg`, `l2PowerKernel_flip_invariant`, `l2PowerKernel_nonneg`, `summable_l2PowerKernel`, `l2Power_eq_integral_euclidResolvent`, `l2Weight_integrableOn_and_tsum`, `isReflectionPositiveKernel_l2Power`, `SpinInteraction`, `SpinInteraction.isReflectionPositiveKernel`, `SpinInteraction.even`, `SpinInteraction.flip_invariant`, `SpinInteraction.summable`, `SpinInteraction.nonneg`

**Literature-linked results**

- *theorem, close match* — Mass-subordinated Euclidean integral representation, summability, and reflection positivity of isotropic l2 power-law interactions. (14 declarations; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009; Dyson, Lieb & Simon 1978)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*


### Spin-S Operators, Rodrigues Rotations, and Lattice Embeddings

`PaperLib.Analysis.QuantumSpin.SpinOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/SpinOperators.lean) · 87 public theorems · 14 definitions · 1,480 lines

Flags: 1 formalization caveat

Finite-dimensional matrix representation of quantum spin-$S$ systems ($S = \mathrm{twoS}/2 \in \frac{1}{2}\mathbb{N}$), spatial $\mathrm{SO}(3)$ rotations, multi-site lattice embeddings, and the Lie--Trotter trace domination inequality.

**Main definitions**

- `QuantumSpin.spinVal`: spin quantum number $S = \mathrm{twoS} / 2$.
- `QuantumSpin.spinPlus`, `QuantumSpin.spinMinus`: spin raising and lowering matrices $S^\pm$.
- `QuantumSpin.spinOp`, `QuantumSpin.vecSpinOp`: Cartesian spin matrices $S^{(k)}$ and $a \cdot S$.
- `QuantumSpin.rodriguesRotate`, `QuantumSpin.spinRotation`: Rodrigues rotation and $\exp(-i \, a \cdot S) \in \mathrm{U}(2S + 1)$.
- `QuantumSpin.siteOp`, `QuantumSpin.piSumEquiv`, `QuantumSpin.siteProdUnitary`: lattice embeddings.
- `QuantumSpin.EntryDom`: entrywise domination $|A_{ij}| \le \mathrm{Re}(B_{ij})$.

**Main results**

- `QuantumSpin.norm_spinOp_two_entry_le_spinOp_one`: $|S^{(2)}_{ij}| \le \mathrm{Re}(S^{(1)}_{ij})$.
- `QuantumSpin.comm_vecSpinOp`, `QuantumSpin.spinOp_casimir`: $\mathfrak{su}(2)$ relations.
- `QuantumSpin.exp_neg_I_smul_vecSpinOp_mul_exp`: unitary conjugation of $b \cdot S$ by $a \cdot S$.
- `QuantumSpin.exists_unitary_spinFlip`, `QuantumSpin.exists_unitary_spinPerm`: sign flips & perms.
- `QuantumSpin.lieTrotter_add`, `QuantumSpin.norm_trace_mul_exp_diagonal_add_le`: Lie--Trotter.

**Literature-linked results**

- *theorem, close match* — Spin commutation relations, Casimir norm identities, SO(3) rotation covariance, and site-operator algebra. (87 declarations; Dyson, Lieb & Simon 1978; Gustafson & Sigal 2020; Kadison & Ringrose 1997)

**Sources**: [Bratteli & Robinson 1987](https://doi.org/10.1007/978-3-662-02520-8), *Operator Algebras and Quantum Statistical Mechanics 1*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Gustafson & Sigal 2020](https://doi.org/10.1007/978-3-030-59562-3), *Mathematical Concepts of Quantum Mechanics*; [Kadison & Ringrose 1997](https://doi.org/10.1090/gsm/015), *Fundamentals of the Theory of Operator Algebras. Volume I*


### Thermodynamic Limit: Symmetries, Ground-State Limits, and Periodic Boundary Conditions

`PaperLib.Analysis.QuantumSpin.ThermodynamicLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/ThermodynamicLimit.lean) · 9 public theorems · 2 definitions · 689 lines

Thermodynamic properties of the infinite-volume free energy per site $f(\beta, h)$ and ground-state energy per site $e_0(h)$ for quantum spin-$S$ systems on $\mathbb{Z}^d$ with summable lattice couplings $J = (J_0, J_1, J_2)$, together with convergence of torus-periodized free energies and ground-state energies as $\ell \to \infty$.

**Main declarations**

- `QuantumSpin.tendsto_thermoLimitFreeEnergy_atTop`: zero-temperature convergence $f(\beta, h) \to e_0(h)$ as $\beta \to \infty$.
- `QuantumSpin.concaveOn_thermoLimitFreeEnergy`, `QuantumSpin.thermoLimitFreeEnergy_neg_field`, `QuantumSpin.concaveOn_thermoLimitGroundStateFreeEnergy`, `QuantumSpin.thermoLimitGroundStateFreeEnergy_neg_field`: concavity and evenness in $h$ of the thermodynamic free energy and ground-state energy.
- `QuantumSpin.tendstoUniformlyOn_periodicFreeEnergy`, `QuantumSpin.tendstoLocallyUniformly_periodicFreeEnergy`, `QuantumSpin.tendsto_periodicFreeEnergy`, `QuantumSpin.tendsto_periodicGroundStateFreeEnergy`: uniform, locally uniform, pointwise, and zero-temperature convergence of periodic-torus free energies on $\mathbb{T}_\ell^d$ to the thermodynamic limit as $\ell \to \infty$.

**Literature-linked results**

- *theorem, close match* — Concavity, field-reversal symmetry, zero-temperature convergence, and torus-periodized uniform convergence of infinite-volume free energies. (9 declarations; Dyson, Lieb & Simon 1978; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*


### Discrete Torus Lattice, Dual Torus Fourier Inversion, Laplacian & Plane Reflections

`PaperLib.Analysis.QuantumSpin.TorusLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/TorusLattice.lean) · 25 public theorems · 12 definitions · 808 lines

Discrete `d`-dimensional torus geometry, dual Brillouin-zone Fourier analysis, periodized couplings, discrete torus Laplacians, and hyperplane reflections:

- `QuantumSpin.TorusSite`, `QuantumSpin.dualAngle`, `QuantumSpin.dualSite`: sites on `(ℤ / ℓℤ)^d` and dual Brillouin-zone momenta in `(-π, π]^d`.
- `QuantumSpin.sum_exp_dualSite_sub_mul`, `QuantumSpin.torusFourier_inversion`: discrete torus Fourier orthogonality and inversion.
- `QuantumSpin.periodicCoupling`, `QuantumSpin.torusLaplacian`, `QuantumSpin.inner_neg_torusLaplacian`, `QuantumSpin.torusLaplacian_cos`: periodized couplings, discrete Laplacian, summation by parts, and cosine eigenfunction identity.
- `QuantumSpin.torusReflect`, `QuantumSpin.torusRightPred`, `QuantumSpin.TorusHalf`, `QuantumSpin.torusSiteEquivSumHalf`: hyperplane reflections and half-torus decomposition.

**Public declarations** (extracted from source; the module docstring lists none)

`TorusSite`, `dualAngle`, `dualAngle_def`, `dualSite`, `dualSite_apply`, `dualAngle_mem_Ioc`, `dualZeroIdx`, `dualSite_zero_idx`, `dualPiIdx`, `dualSite_pi_idx`, `dualAngle_add_half`, `dualSite_add_half`, `sum_exp_dualSite_sub_mul`, `torusFourier_inversion`, `periodicCoupling`, `periodicCoupling_def`, `summable_periodicCoupling_of_summable`, `periodicCoupling_neg`, `torusLaplacian`, `inner_neg_torusLaplacian`, `dualSite_sub_eq_mod_two_pi`, `torusLaplacian_cos`, `torusReflect`, `torusReflect_apply_same`, `torusReflect_apply_ne`, `torusHalfCoord`, `torusHalfCoord_def`, `torusRightPred`, `TorusHalf`, `torusHalf_lt`, `torusReflect_involutive`, `torusReflect_right_iff_not_right`, `torusReflect_sub_eq`, `sub_torusReflect_dir_val`, `torusSiteEquivSumHalf`, `torusSiteEquivSumHalf_symm_inl`, `torusSiteEquivSumHalf_symm_inr`

**Literature-linked results**

- *theorem, close match* — Dual torus Fourier orthogonality and inversion, spectral eigenvalues of the torus Laplacian, and reflection partition into half-tori. (25 declarations; Biskup 2009; Fröhlich, Israel, Lieb & Simon 1978; Dyson, Lieb & Simon 1978)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*


### Van Hove Sequences, Block Subadditivity, and Thermodynamic Limit of Spin Systems

`PaperLib.Analysis.QuantumSpin.VanHoveSubadditivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/VanHoveSubadditivity.lean) · 23 public theorems · 12 definitions · 1,488 lines

Van Hove sequences on $\mathbb{Z}^d$, boundary-to-volume ratio bounds for lattice cubes and boxes, summable-coupling boundary estimates, multi-cube block decomposition of quantum spin-$S$ partition functions, and uniform/locally uniform convergence of finite-volume and ground-state free energies along arbitrary van Hove sequences.

**Main declarations**

- `QuantumSpin.IsVanHoveSequence`, `QuantumSpin.vanHoveBoundary`: van Hove sequences and lattice boundary sets on $\mathbb{Z}^d$.
- `QuantumSpin.cubeVanHove`, `QuantumSpin.boxVanHove`, `QuantumSpin.isVanHoveSequence_cube`, `QuantumSpin.tendsto_boundary_boxVanHove`, `QuantumSpin.tendsto_card_atTop_of_isVanHoveSequence`: centered cubes $[-n, n]^d$, positive boxes $[0, \ell)^d$, boundary-to-volume convergence, and divergence of volume $|\Lambda_n| \to \infty$ in positive dimension.
- `QuantumSpin.exists_coupling_boundary_const`, `QuantumSpin.abs_finiteFreeEnergy_sub_cube_le`: summable interaction boundary estimates and cube block-decomposition free-energy comparison.
- `QuantumSpin.thermoLimitFreeEnergy`, `QuantumSpin.thermoLimitGroundStateFreeEnergy`: infinite-volume free energy per site $f(\beta, h)$ and ground-state energy per site $e_0(h)$.
- `QuantumSpin.tendstoUniformlyOn_finiteFreeEnergy_of_folner`, `QuantumSpin.tendstoUniformlyOn_finiteFreeEnergy_vanHove`, `QuantumSpin.tendstoLocallyUniformly_finiteFreeEnergy_vanHove`, `QuantumSpin.tendsto_finiteFreeEnergy_vanHove`, `QuantumSpin.tendsto_groundStateFreeEnergy_vanHove`: existence and Følner/van Hove independence of the thermodynamic limit at positive and zero temperature.

**Literature-linked results**

- *theorem, close match* — Asymptotic vanishing of boundary-to-volume ratios along Van Hove sequences, block subadditivity, and existence of the thermodynamic limit. (23 declarations; Biskup 2009; Dyson, Lieb & Simon 1978; Fröhlich, Israel, Lieb & Simon 1978)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*; [Dyson, Lieb & Simon 1978](https://doi.org/10.1007/bf01106729), *Phase transitions in quantum spin systems with isotropic and nonisotropic interactions*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*


### Random-Walk Reflection Positivity and Odd-Mesh Scaling

`PaperLib.Analysis.QuantumSpin.WalkReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/QuantumSpin/WalkReflection.lean) · 4 public theorems · 11 definitions · 1,196 lines

Reflection positivity of the nearest-neighbour random-walk Green's function kernel `QuantumSpin.walkKernel` and odd-mesh lattice subsampling invariance:

- `QuantumSpin.IsReflectionPositiveKernel.of_nonneg_tsum`: constructor for reflection positivity from a countable nonnegative `tsum` decomposition.
- `QuantumSpin.isReflectionPositiveKernel_walk`: reflection positivity of `walkKernel d c lam` for `0 ≤ c` and `0 ≤ lam < 1` via the middle-crossing walk-splitting bijection.
- `QuantumSpin.isReflectionPositiveKernel_oddScale`, `QuantumSpin.isReflectionPositiveKernel_oddScale_walk`: reflection positivity of odd-integer subsamplings `z ↦ J ((2 * k + 1 : ℤ) • z)` and scaled random-walk kernels on `(2 * k + 1)⁻¹ ℤ^d`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsReflectionPositiveKernel.of_nonneg_tsum`, `isReflectionPositiveKernel_walk`, `isReflectionPositiveKernel_oddScale`, `isReflectionPositiveKernel_oddScale_walk`

**Literature-linked results**

- *theorem, close match* — Reflection positivity of the nearest-neighbor random-walk Green kernel and preservation under odd-mesh lattice rescaling. (4 declarations; Fröhlich, Israel, Lieb & Simon 1978; Biskup 2009)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems*; [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Fröhlich, Israel, Lieb & Simon 1978](https://doi.org/10.1007/bf01940327), *Phase transitions and reflection positivity. I. General theory and long range lattice models*; [Biskup 2009](https://doi.org/10.1007/978-3-540-92796-9_1), *Reflection Positivity and Phase Transitions in Lattice Spin Models*


