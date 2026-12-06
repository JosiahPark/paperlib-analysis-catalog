# Lieb Thirring

Area `PaperLib.Analysis.LiebThirring` of DeepMind's PaperLib: 14 modules, 327 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntisymmetricSpace` | 25 | Many-Fermion Spin-Configuration Space and Antisymmetric Hilbert Space |
| `AtomicAsymptotics` | 22 | Large-$Z$ Atomic Ground State Asymptotics: Fefferman–Seco, Bach, and Siedentop |
| `AtomicCore` | 10 | Smooth Compactly Supported Fermionic Atomic Core |
| `AtomicHamiltonian` | 18 | Self-Adjoint Atomic Coulomb Hamiltonian and Rayleigh–Ritz Ground State Energy |
| `CoulombBallIdentity` | 17 | Fefferman–de la Llave Coulomb Identity in Three Dimensions |
| `CoulombExchange` | 22 | Coulomb Exchange Energy, Hilbert–Schmidt Kernels, and Ball-Localized Spectral Identity |
| `DensityMatrix` | 28 | One-Body Density Matrices, Fourier–Sobolev Characterization, and Kinetic Energy |
| `Gaussian` | 10 | Normalized Gaussian State and Density-Matrix Equality Witness |
| `HartreeFockMuller` | 40 | Hartree–Fock and Müller Functionals on Fermionic One-Body Density Matrices |
| `HoffmannOstenhof` | 14 | Hoffmann–Ostenhof Inequality for One-Body Density Matrices |
| `RadialGroundState` | 28 | Weighted Radial Schrödinger Ground-State Energy |
| `SpinDensityMatrix` | 56 | Multi-Spin Fermionic One-Body Density Matrices and Spectral Square Roots |
| `ThomasFermi` | 14 | Semiclassical Thomas--Fermi Constant and Phase-Space Ball Integrals |
| `ThomasFermiHydrogen` | 23 | Spin-$1/2$ Thomas--Fermi Hydrogen Theory and the Schwinger Constant |

### Many-Fermion Spin-Configuration Space and Antisymmetric Hilbert Space

`PaperLib.Analysis.LiebThirring.AntisymmetricSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/AntisymmetricSpace.lean) · 25 public theorems · 8 definitions · 687 lines

This module constructs the non-relativistic $N$-fermion ($q$-spin) configuration space $\Omega_{N,q} = (\mathbb{R}^3)^N \times (\mathrm{Fin}\, N \to \mathrm{Fin}\, q)$ equipped with the product of $3N$-dimensional Lebesgue measure and counting measure, the full many-body Hilbert space $L^2(\Omega_{N,q}; \mathbb{C})$, its unitary particle-permutation representation, the closed antisymmetric (fermionic) subspace $\bigwedge_{n=1}^N L^2(\mathbb{R}^3 \times \mathrm{Fin}\, q; \mathbb{C})$, and the self-adjoint orthogonal antisymmetrizer projection $$P_{\mathrm{anti}} = \frac{1}{N!} \sum_{\pi \in S_N} \mathrm{sgn}(\pi)\, U_\pi.$$

**Main declarations**

- `LiebThirring.ManyBodySpinConfig`, `LiebThirring.manyBodyMeasure`, `LiebThirring.instSigmaFiniteManyBodyMeasure`, `LiebThirring.ManyBodySpace`: $N$-particle $q$-spin configuration space, $\sigma$-finite Lebesgue–counting product measure, and full $L^2$ Hilbert space.
- `LiebThirring.lintegral_manyBodyMeasure`, `LiebThirring.ae_manyBodyMeasure_iff`, `LiebThirring.memLp_two_manyBodyMeasure_of_forall`, `LiebThirring.memLp_two_slice_of_manyBodyMeasure`, `LiebThirring.integrable_manyBodyMeasure_of_forall`, `LiebThirring.integral_manyBodyMeasure`: spin-sum decomposition of Lebesgue integrals, almost-everywhere predicates, $L^2$ membership, and Bochner integrals on `ManyBodySpinConfig N q`.
- `LiebThirring.permSpinConfig`, `LiebThirring.measurePreserving_permSpinConfig`, `LiebThirring.permManyBodyLIE`, `LiebThirring.coeFn_permManyBodyLIE`, `LiebThirring.permManyBodyLIE_one`, `LiebThirring.permManyBodyLIE_mul`, `LiebThirring.permManyBodyLIE_symm`: measure-preserving joint position-spin permutations and unitary action of `Equiv.Perm (Fin N)` on `ManyBodySpace N q`.
- `LiebThirring.AntisymmetricSubspace`, `LiebThirring.mem_antisymmetricSubspace_iff`, `LiebThirring.AntisymmetricSpace`, `LiebThirring.isClosed_antisymmetricSubspace`, `LiebThirring.instCompleteSpaceAntisymmetricSpace`: closed fermionic subspace and induced complete Hilbert space.
- `LiebThirring.antisymmetrizeCLM`, `LiebThirring.antisymmetrizeCLM_mem`, `LiebThirring.antisymmetrizeCLM_eq_self`, `LiebThirring.isSelfAdjoint_antisymmetrizeCLM`, `LiebThirring.norm_antisymmetrizeCLM_apply_le`: self-adjoint contractive antisymmetrizer projection onto `AntisymmetricSubspace N q`.
- `LiebThirring.nontrivial_antisymmetricSpace`, `LiebThirring.nontrivial_antisymmetricSpace_zero`: non-degeneracy of `AntisymmetricSpace N q` for $q \ge 1$ and of the vacuum space `AntisymmetricSpace 0 q` for all $q \in \mathbb{N}$.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*


### Large-$Z$ Atomic Ground State Asymptotics: Fefferman–Seco, Bach, and Siedentop

`PaperLib.Analysis.LiebThirring.AtomicAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/AtomicAsymptotics.lean) · 22 public theorems · 1 definitions · 859 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module consolidates the canonical third-order asymptotic theorems for large neutral non-relativistic atoms with kinetic energy $T(\mathbf{p}) = \frac{1}{2}\mathbf{p}^2$ and spin multiplicity $q \ge 1$ under a single general published asymptotic pillar combined with our unconditional proof of Lieb's variational principle (`PaperLib.LiebThirring.atomicGroundStateEnergy_le_hartreeFockGroundStateEnergy`):

- **Unified Fefferman–Seco–Bach third-order enclosure** (`PaperLib.LiebThirring.feffermanSeco_atomic_thirdOrder_bounds`, `\label{thm:lt-aa-fefferman-seco-bounds}`, the sole live external megatheorem in this cluster): for every fixed spin multiplicity $q \ge 1$, letting $$E_{\mathrm{FS}}(q, Z) = \left(\frac{q}{2}\right)^{2/3} e_{\mathrm{TF}} Z^{7/3} + \frac{q}{4} Z^2 - \frac{9 + q}{11} \left(\frac{q}{2}\right)^{1/3} c_{\mathrm{S}} Z^{5/3},$$ we have for every $\varepsilon > 0$ and all sufficiently large $Z$, $$E_{\mathrm{FS}}(q, Z) - \varepsilon Z^{5/3} \le E_{\mathrm{Q}}(q, Z) \qquad\text{and}\qquad E_{\mathrm{HF}}(q, Z) \le E_{\mathrm{FS}}(q, Z) + \varepsilon Z^{5/3}.$$

**Megatheorems (literature results taken as axioms)**

- `feffermanSeco_atomic_thirdOrder_bounds` — Fefferman–Seco–Bach Third-Order Atomic Energy Bounds (1990, 1993, 1994) [Fefferman & Seco 1990; Fefferman & Seco 1994; Bach 1993; Siedentop 2009]

**Main declarations**

- Published external pillar: `PaperLib.LiebThirring.feffermanSeco_atomic_thirdOrder_bounds`.
- Model definition and algebraic lemmas: `PaperLib.LiebThirring.feffermanSecoModel`, `PaperLib.LiebThirring.feffermanSecoModel_def`, `PaperLib.LiebThirring.feffermanSecoModel_two`, `PaperLib.LiebThirring.feffermanSecoModel_zero_right`, `PaperLib.LiebThirring.feffermanSecoModel_zero_left`.
- `@[megatheorem_corollary]` consequences: `PaperLib.LiebThirring.atomicGroundStateEnergy_asymptotics_of_pos`, `PaperLib.LiebThirring.hartreeFockGroundStateEnergy_asymptotics_of_pos`, `LiebThirring.feffermanSeco_atomicGroundState_asymptotics`, `LiebThirring.bach_atomicGroundState_sub_hartreeFock_isLittleO`, `LiebThirring.hartreeFockGroundStateEnergy_asymptotics`, `LiebThirring.mullerGroundStateEnergy_asymptotics`, `LiebThirring.atomicGroundStateEnergy_sub_mullerGroundStateEnergy_isLittleO`, `LiebThirring.isLittleO_of_sandwiched_muller_hartreeFock`.
- Unmarked theorems (under standard Lean axioms): `PaperLib.LiebThirring.feffermanSeco_thirdOrder_bounds_zero`, `PaperLib.LiebThirring.not_feffermanSeco_thirdOrder_bounds_of_neg_eps`, `LiebThirring.siedentop_muller_sub_hartreeFock_isLittleO`, `LiebThirring.atomicGroundStateEnergy_sub_hartreeFockGroundStateEnergy_zero`, `LiebThirring.mullerGroundStateEnergy_sub_hartreeFockGroundStateEnergy_zero`, `LiebThirring.feffermanSeco_model_zero`, `LiebThirring.mullerGroundStateEnergy_sub_hartreeFockGroundStateEnergy_isBigO_cube`, `LiebThirring.atomicGroundStateEnergy_zero_spin`, `LiebThirring.not_feffermanSeco_asymptotics_zero_spin`, `LiebThirring.exists_hartreeFockEnergy_lt_mullerEnergy_of_not_le_one`.

**Literature-linked results**

- *theorem, exact match* — Unified spin-q Fefferman-Seco-Bach two-sided third-order asymptotic enclosure (E_FS(q, Z) - eps Z^(5/3) &lt;= E_Q(q, Z) and E_HF(q, Z) &lt;= E_FS(q, Z) + eps Z^(5/3) for q >= 1), which combined with Lieb's variational principle E_Q &lt;= E_HF yields both Fefferman-Seco's quantum expansion and Bach's correlation-energy theorem. (1 declaration; Fefferman & Seco 1990; Fefferman & Seco 1994; Bach 1993; Siedentop 2009)
- *theorem, close match* — General spin-q Fefferman-Seco-Schwinger model definition, algebraic specializations, and third-order asymptotics for E_Q(q, Z) and E_HF(q, Z) deduced via Lieb's variational principle. (7 declarations; Fefferman & Seco 1990; Fefferman & Seco 1994; Bach 1993; Siedentop 2009)
- *theorem, exact match* — Fefferman-Seco large-Z neutral atomic ground-state energy asymptotic expansion combining the leading Thomas-Fermi Z^(7/3) term, Scott (1/2) Z^2 correction, and Dirac-Schwinger -c_S Z^(5/3) correction up to o(Z^(5/3)), deduced as a corollary of the general spin-q third-order bounds and Lieb's variational principle. (1 declaration; Fefferman & Seco 1990; Fefferman & Seco 1994)
- *theorem, exact match* — Bach's correlation-energy theorem establishing o(Z^(5/3)) agreement between the neutral atomic quantum ground-state energy and the Hartree-Fock ground-state energy as Z -> infty for arbitrary positive spin multiplicity, deduced as a corollary of the general spin-q third-order bounds and Lieb's variational principle. (1 declaration; Bach 1993; Lieb 1981)
- *theorem, exact match* — Siedentop's large-Z asymptotic theorem establishing o(Z^(5/3)) agreement between the neutral atomic Müller density-matrix ground-state energy and the Hartree-Fock ground-state energy for arbitrary positive spin multiplicity. (1 declaration; Siedentop 2009; Frank, Lieb, Seiringer & Siedentop 2007)
- *theorem, close match* — Asymptotic o(Z^(5/3)) agreement between the neutral atomic quantum ground-state energy and the Müller density-matrix ground-state energy deduced by combining Bach's Hartree-Fock correlation bound with Siedentop's Müller-to-Hartree-Fock asymptotics. (1 declaration; Bach 1993; Siedentop 2009)
- *theorem, close match* — Large-Z neutral spin-half Hartree-Fock ground-state energy expansion through the Thomas-Fermi, Scott, and Dirac-Schwinger Z^(5/3) scale deduced from Fefferman-Seco's quantum asymptotics and Bach's correlation-energy theorem. (1 declaration; Fefferman & Seco 1994; Bach 1993)
- *theorem, close match* — Large-Z neutral spin-half Müller density-matrix ground-state energy expansion through the Thomas-Fermi, Scott, and Dirac-Schwinger Z^(5/3) scale deduced from Fefferman-Seco, Bach, and Siedentop. (1 declaration; Fefferman & Seco 1994; Siedentop 2009)
- … 2 more in `data/results.jsonl.gz`

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Fefferman & Seco 1990](https://doi.org/10.1090/s0273-0979-1990-15969-5), *On the energy of a large atom*; [Fefferman & Seco 1994](https://doi.org/10.1006/aima.1994.1060), *On the Dirac and Schwinger Corrections to the Ground-State Energy of an Atom*; [Bach 1993](https://doi.org/10.1007/bf02097395), *Accuracy of mean field approximations for atoms and molecules*; [Siedentop 2009](https://doi.org/10.1088/1751-8113/42/8/085201), *The asymptotic behaviour of the ground state energy of the Müller functional for heavy atoms*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*; [Lieb 1981](https://doi.org/10.1103/physrevlett.46.457), *Variational Principle for Many-Fermion Systems*


### Smooth Compactly Supported Fermionic Atomic Core

`PaperLib.Analysis.LiebThirring.AtomicCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/AtomicCore.lean) · 10 public theorems · 7 definitions · 662 lines

This module defines the single-nucleus $N$-electron Coulomb potential $$V_{N,Z}(\mathbf{x}) = -\sum_{n=1}^N \frac{Z}{\|\mathbf{x}_n\|} + \sum_{1 \le m &lt; n \le N} \frac{1}{\|\mathbf{x}_m - \mathbf{x}_n\|}$$ on `CoulombEigenfunction.Config N`, constructs the smooth compactly supported antisymmetric core `LiebThirring.atomicCore N q Z` of the non-relativistic $N$-fermion ($q$-spin) atomic Schrödinger operator on `LiebThirring.AntisymmetricSpace N q`, proves density of `(atomicCore N q Z).domain`, establishes the orthonormal-basis Dirichlet–Coulomb integration-by-parts identity `LiebThirring.inner_atomicCore_eq_sum`, and deduces formal self-adjointness (symmetry) of `atomicCore N q Z`.

**Main declarations**

- `LiebThirring.atomicCoulombPotential`, `LiebThirring.atomicCoulombPotential_def`, `LiebThirring.atomicCoulombPotential_eq`, `LiebThirring.atomicCoulombPotential_zero_zero`: single-nucleus $N$-electron Coulomb potential and its explicit sum expansion.
- `LiebThirring.IsSmoothCompactAntisym`, `LiebThirring.isSmoothCompactAntisym_def`, `LiebThirring.isSmoothCompactAntisym_iff`: predicate for smooth compactly supported antisymmetric wavefunctions on `ManyBodySpinConfig N q`.
- `LiebThirring.atomicCore`, `LiebThirring.mem_atomicCore_domain_iff`, `LiebThirring.coe_atomicCore_apply_ae`: smooth compactly supported antisymmetric partial linear core $\mathring{H}_{N,Z} = -\frac{1}{2}\Delta + V_{N,Z}$ on `AntisymmetricSpace N q`.
- `LiebThirring.dense_atomicCore_domain`, `LiebThirring.inner_atomicCore_eq_sum`, `LiebThirring.isFormalAdjoint_atomicCore`: density of the core domain, Dirichlet–Coulomb sesquilinear form identity along any orthonormal basis of `Config N`, and formal self-adjointness.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*


### Self-Adjoint Atomic Coulomb Hamiltonian and Rayleigh–Ritz Ground State Energy

`PaperLib.Analysis.LiebThirring.AtomicHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/AtomicHamiltonian.lean) · 18 public theorems · 7 definitions · 839 lines

Flags: 1 formalization caveat

This module proves the uniform Hardy–Coulomb lower bound $\mathring{H}_{N,Z} \ge -2 Z^2 N$ on `LiebThirring.atomicCore N q Z`, defines the self-adjoint non-relativistic $N$-fermion ($q$-spin) atomic Coulomb Hamiltonian $H_{N,Z}$ on `LiebThirring.AntisymmetricSpace N q` via the Friedrichs extension, defines the neutral quantum ground state energy $$E_{\mathrm{Q}}(q, Z) = \inf \mathrm{Re}\bigl(\sigma(H_{Z,Z})\bigr),$$ proves nonemptiness and uniform semiboundedness of the spectrum via the resolvent spectral mapping theorem and continuous functional calculus, establishes the Rayleigh–Ritz variational characterization of $E_{\mathrm{Q}}(q, Z)$, and evaluates the vacuum base case $E_{\mathrm{Q}}(q, 0) = 0$.

**Main declarations**

- `LiebThirring.atomicLowerBound`, `LiebThirring.atomicLowerBound_def`, `LiebThirring.atomicLowerBound_zero_left`, `LiebThirring.atomicLowerBound_zero_right`, `LiebThirring.hasLowerBound_atomicCore`: explicit lower bound $\gamma_{N,Z} = -2 Z^2 N$ on the smooth compactly supported antisymmetric core via the three-dimensional Hardy inequality.
- `LiebThirring.atomicHamiltonian`, `LiebThirring.atomicHamiltonian_def`, `LiebThirring.le_atomicHamiltonian`, `LiebThirring.dense_atomicHamiltonian_domain`, `LiebThirring.isFormalAdjoint_atomicHamiltonian`, `LiebThirring.hasLowerBound_atomicHamiltonian`, `LiebThirring.isSelfAdjoint_atomicHamiltonian`, `LiebThirring.exists_seq_tendsto_energy_atomicHamiltonian`: Friedrichs self-adjoint $N$-fermion atomic Coulomb Hamiltonian $H_{N,Z}$, preservation of the lower bound $-2 Z^2 N$, and core energy-norm approximation.
- `LiebThirring.atomicGroundStateEnergy`, `LiebThirring.atomicGroundStateEnergy_def`, `LiebThirring.bddBelow_re_atomicHamiltonian_spectrum`, `LiebThirring.nonempty_atomicHamiltonian_spectrum_zero`, `LiebThirring.nonempty_atomicHamiltonian_spectrum`, `LiebThirring.atomicGroundStateEnergy_eq_sInf_rayleigh`, `LiebThirring.atomicLowerBound_le_atomicGroundStateEnergy`, `LiebThirring.atomicGroundStateEnergy_zero`: neutral ground state energy $E_{\mathrm{Q}}(q, Z)$, spectral nonemptiness, Rayleigh–Ritz variational principle, $-2 Z^3$ lower bound, and exact vacuum value $E_{\mathrm{Q}}(q, 0) = 0$.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*; [Bach 1993](https://doi.org/10.1007/bf02097395), *Accuracy of mean field approximations for atoms and molecules*


### Fefferman–de la Llave Coulomb Identity in Three Dimensions

`PaperLib.Analysis.LiebThirring.CoulombBallIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/CoulombBallIdentity.lean) · 17 public theorems · 2 definitions · 645 lines

This module proves the three-dimensional Fefferman–de la Llave representation of the Coulomb kernel $|x - y|^{-1}$ as a positive superposition of overlapping open-ball indicators: $$\frac{1}{|x - y|} = \frac{1}{\pi} \int_0^\infty \frac{dr}{r^5} \int_{\mathbb{R}^3} \mathbf{1}_{B_r(z)}(x)\,\mathbf{1}_{B_r(z)}(y)\,dz.$$

**Main declarations**

- `LiebThirring.ballIndicator`, `LiebThirring.ballIndicator_def`, `LiebThirring.ballIndicator_apply`: open-ball indicator $\mathbf{1}_{B_r(z)}(x) \in \{0, 1\}$ on $\mathbb{R}^3$.
- `LiebThirring.ballIndicator_nonneg`, `LiebThirring.ballIndicator_le_one`, `LiebThirring.ballIndicator_sq`, `LiebThirring.ballIndicator_symm`: elementary pointwise bounds, idempotence, and center-point symmetry.
- `LiebThirring.measurable_ballIndicator_uncurry`, `LiebThirring.measurable_ballIndicator`: joint measurability in $(r, z, x)$ and spatial measurability in $x$.
- `LiebThirring.lintegral_ballIndicator_self_eq`, `LiebThirring.lintegral_ballIndicator_mul_eq`, `LiebThirring.integrable_ballIndicator_mul`, `LiebThirring.integral_ballIndicator_mul_eq`: exact Lebesgue and Bochner evaluations of the two-ball intersection volume in $\mathbb{R}^3$.
- `LiebThirring.integrableOn_ballIndicator_coulomb`, `LiebThirring.feffermanDeLaLlave_real`, `LiebThirring.lintegral_ballIndicator_self_eq_top`, `LiebThirring.feffermanDeLaLlave_ennreal`, `LiebThirring.feffermanDeLaLlave_zero_single`: Bochner and `ℝ≥0∞` Fefferman–de la Llave identities, diagonal divergence, and unit-separation evaluation witness.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Fefferman & de la Llave 1986](https://doi.org/10.4171/rmi/30), *Relativistic Stability of Matter - I*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*


### Coulomb Exchange Energy, Hilbert–Schmidt Kernels, and Ball-Localized Spectral Identity

`PaperLib.Analysis.LiebThirring.CoulombExchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/CoulombExchange.lean) · 22 public theorems · 4 definitions · 772 lines

Flags: 1 formalization caveat

Operator-kernel and exchange-energy foundations on spin-position $L^2$ spaces:

1. **Complex 3D $W^{1,2}$ Hardy and Young–Hardy bounds** on $W^{1,2}(\mathbb{R}^3; \mathbb{C})$.
2. **Canonical Hilbert–Schmidt kernel `hilbertSchmidtKernel`** in $L^2(\mu \otimes \mu)$, linearity, isometry, rank-one evaluation, and $L^2(\mu \otimes \mu)$ spectral convergence.
3. **Coulomb exchange energy and Fefferman–de la Llave ball-localized spectral identity** on $L^2(\mathbb{R}^3 \times \mathrm{Fin}\,q; \mathbb{C})$.

**Main declarations**

- Hardy bounds: `LiebThirring.hardy_ineq_w12Complex_three_sub`, `LiebThirring.integrable_and_integral_div_norm_w12Complex_le`.
- Hilbert–Schmidt kernel: `LiebThirring.hilbertSchmidtKernel`, `LiebThirring.hilbertSchmidtIntegralCLM_hilbertSchmidtKernel`, `LiebThirring.eq_hilbertSchmidtKernel_of_hilbertSchmidtIntegralCLM_eq`, `LiebThirring.norm_hilbertSchmidtKernel`, `LiebThirring.hilbertSchmidtKernel_rankOne`, `LiebThirring.coeFn_hilbertSchmidtKernel_rankOne`, `LiebThirring.summable_sq_of_isHilbertSchmidt_hasSum`, `LiebThirring.hasSum_hilbertSchmidtKernel_of_hasSum`.
- Coulomb exchange energy: `LiebThirring.exchangeEnergyENorm`, `LiebThirring.exchangeEnergy`, `LiebThirring.exchangeEnergyENorm_eq_ballIndicator_lintegral`, `LiebThirring.lintegral_ballIndicator_hilbertSchmidtKernel_sq_eq_tsum`, `LiebThirring.exchangeEnergyENorm_rankOne_self`.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Fefferman & de la Llave 1986](https://doi.org/10.4171/rmi/30), *Relativistic Stability of Matter - I*; [Bach 1993](https://doi.org/10.1007/bf02097395), *Accuracy of mean field approximations for atoms and molecules*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*


### One-Body Density Matrices, Fourier–Sobolev Characterization, and Kinetic Energy

`PaperLib.Analysis.LiebThirring.DensityMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/DensityMatrix.lean) · 28 public theorems · 9 definitions · 1,483 lines

Flags: 1 formalization caveat

Spectral, Sobolev, and Fourier infrastructure for trace-class positive one-body density matrices `γ : L²(E; ℂ) →L[ℂ] L²(E; ℂ)` on a finite-dimensional real inner product space `E` with Lebesgue measure `volume`.

**Main declarations**

- Spectral decomposition: `LiebThirring.exists_spectral_decomposition_of_isPositive_traceClass`, `LiebThirring.eigenvalue_le_one_of_le_one`, `LiebThirring.hasSum_spectral_apply`.
- Fourier–Sobolev characterization: `LiebThirring.w12ToL2`, `LiebThirring.dirichletEnergy`, `LiebThirring.lintegral_norm_sq_mul_bochnerPlancherel_eq_dirichletEnergy`, `LiebThirring.integrable_norm_sq_mul_bochnerPlancherel`, `LiebThirring.integral_norm_sq_mul_bochnerPlancherel_eq_dirichletEnergy`, `LiebThirring.exists_w12Complex_of_lintegral_norm_sq_mul_bochnerPlancherel_lt_top`.
- One-body density: `LiebThirring.oneBodyDensity`, `LiebThirring.oneBodyDensity_nonneg`, `LiebThirring.integrable_oneBodyDensity`, `LiebThirring.integral_oneBodyDensity_eq_nuclearENorm`, `LiebThirring.oneBodyDensity_ae_eq_tsum_of_spectral`, `LiebThirring.lintegral_mul_oneBodyDensity_eq_tsum`.
- Kinetic energy: `LiebThirring.momentumOperator`, `LiebThirring.kineticEnergyENorm`, `LiebThirring.kineticEnergy`, `LiebThirring.kineticEnergyENorm_eq_tsum_fourier`, `LiebThirring.exists_w12_spectral_decomposition_of_kineticEnergyENorm_ne_top`.
- Non-vacuity witness: `LiebThirring.exists_fermionic_densityMatrix_pos_kineticEnergy`.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*; [Hoffmann-Ostenhof & Hoffmann-Ostenhof 1977](https://doi.org/10.1103/physreva.16.1782), *"Schrödinger inequalities" and asymptotic behavior of the electron density of atoms and molecules*


### Normalized Gaussian State and Density-Matrix Equality Witness

`PaperLib.Analysis.LiebThirring.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/Gaussian.lean) · 10 public theorems · 3 definitions · 627 lines

Constructs the normalized radial Gaussian state `g(x) = (2 / π)^(d / 4) * exp (-‖x‖²)` on an arbitrary nontrivial finite-dimensional real inner product space `E` of dimension `d ≥ 1`, lifts it into `TauCeti.W1p (volume : Measure E) ⊤ 2`, and computes its exact rank-one density-matrix invariants and Hoffmann–Ostenhof equality.

**Main declarations**

- `LiebThirring.gaussianStateFun`: explicit real Gaussian `x ↦ (2 / π)^(d / 4) * exp (-‖x‖²)`.
- `LiebThirring.gaussianW1p`, `LiebThirring.gaussianW1p_value_ae`, `LiebThirring.gaussianW1p_gradient_ae`, `LiebThirring.norm_gaussianW1p_eq_one`, `LiebThirring.norm_gradient_gaussianW1p_sq`: Sobolev `W^{1,2}(E; ℝ)` representative of `g` with `‖g‖₂ = 1` and `‖∇ g‖₂² = Module.finrank ℝ E`.
- `LiebThirring.gaussianDensityMatrix`, `LiebThirring.gaussianDensityMatrix_spec`: rank-one projection `γ_g` satisfying `0 ≤ γ_g ≤ 1`, `γ_g.nuclearENorm = 1`, `oneBodyDensity γ_g =ᵐ g²`, and `0 < kineticEnergy γ_g = Module.finrank ℝ E`.
- `LiebThirring.hoffmannOstenhof_gaussian`: specialization of `LiebThirring.hoffmannOstenhof_rankOne` showing exact Hoffmann–Ostenhof equality for `γ_g` with strictly positive kinetic energy `d`.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Hoffmann-Ostenhof & Hoffmann-Ostenhof 1977](https://doi.org/10.1103/physreva.16.1782), *"Schrödinger inequalities" and asymptotic behavior of the electron density of atoms and molecules*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*


### Hartree–Fock and Müller Functionals on Fermionic One-Body Density Matrices

`PaperLib.Analysis.LiebThirring.HartreeFockMuller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/HartreeFockMuller.lean) · 40 public theorems · 7 definitions · 1,479 lines

Flags: 2 formalization caveats

This module defines the spin-summed nuclear Coulomb attraction energy, the direct Coulomb (Hartree) energy $D[\rho_\gamma]$, the fermionic Hartree–Fock functional $\mathcal{E}^{\mathrm{HF}}(\gamma)$, the Müller functional $\mathcal{E}^{\mathrm{M}}(\gamma)$, and their neutral atomic ground-state energies $E_{\mathrm{HF}}(q, Z)$ and $E_{\mathrm{M}}(q, Z)$ on admissible one-body density matrices $\mathfrak{Q}$ and $\mathfrak{Q}_Z$ over $\Sigma_q(\mathbb{R}^3) = \mathbb{R}^3 \times \mathrm{Fin}\, q$.

**Main declarations**

- Nuclear and direct energies: `LiebThirring.spinOneBodyDensity_zero_ae`, `LiebThirring.spinKineticEnergy_zero`, `LiebThirring.spinNuclearAttraction`, `LiebThirring.spinNuclearAttraction_def`, `LiebThirring.spinNuclearAttraction_zero_charge`, `LiebThirring.spinNuclearAttraction_zero_op`, `LiebThirring.directCoulombEnergy`, `LiebThirring.directCoulombEnergy_def`, `LiebThirring.directCoulombEnergy_zero`, `LiebThirring.directCoulombEnergy_nonneg`, `LiebThirring.directCoulombEnergy_spinOneBodyDensity_zero`.
- Hardy finiteness on $\mathfrak{Q}$: `LiebThirring.integrable_and_integral_spinOneBodyDensity_div_norm_sub`, `LiebThirring.spinNuclearAttraction_le_of_pos`, `LiebThirring.integrable_directCoulomb_of_isAdmissibleDensityMatrix`, `LiebThirring.directCoulombEnergy_le_of_isAdmissibleDensityMatrix`, `LiebThirring.exchangeEnergyENorm_posSqrt_le`, `LiebThirring.exchangeEnergyENorm_posSqrt_ne_top`, `LiebThirring.exchangeEnergy_posSqrt_le`, `LiebThirring.exchangeEnergyENorm_le_of_spectral_le`, `LiebThirring.exchangeEnergyENorm_self_le_posSqrt`, `LiebThirring.exchangeEnergyENorm_self_ne_top`, `LiebThirring.exchangeEnergy_self_le_posSqrt`, `LiebThirring.exchangeEnergyENorm_posSqrt_comp_one_sub_le_posSqrt`, `LiebThirring.exchangeEnergyENorm_posSqrt_comp_one_sub_ne_top`, `LiebThirring.exchangeEnergy_posSqrt_comp_one_sub_le_posSqrt`.
- Hartree–Fock and Müller energies and ground states: `LiebThirring.hartreeFockEnergy`, `LiebThirring.hartreeFockEnergy_def`, `LiebThirring.hartreeFockEnergy_zero_op`, `LiebThirring.mullerEnergy`, `LiebThirring.mullerEnergy_def`, `LiebThirring.mullerEnergy_zero_op`, `LiebThirring.mullerEnergy_le_hartreeFockEnergy`, `LiebThirring.mullerEnergy_ge_of_isParticleBoundedDensityMatrix`, `LiebThirring.hartreeFockEnergy_ge_of_isParticleBoundedDensityMatrix`, `LiebThirring.hartreeFockGroundStateEnergy`, `LiebThirring.hartreeFockGroundStateEnergy_def`, `LiebThirring.mullerGroundStateEnergy`, `LiebThirring.mullerGroundStateEnergy_def`, `LiebThirring.bddBelow_mullerEnergy_image`, `LiebThirring.bddBelow_hartreeFockEnergy_image`, `LiebThirring.mullerGroundStateEnergy_le_hartreeFockGroundStateEnergy`, `LiebThirring.mullerGroundStateEnergy_nonpos`, `LiebThirring.hartreeFockGroundStateEnergy_nonpos`, `LiebThirring.mullerGroundStateEnergy_zero`, `LiebThirring.hartreeFockGroundStateEnergy_zero`.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*; [Bach 1993](https://doi.org/10.1007/bf02097395), *Accuracy of mean field approximations for atoms and molecules*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*


### Hoffmann–Ostenhof Inequality for One-Body Density Matrices

`PaperLib.Analysis.LiebThirring.HoffmannOstenhof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/HoffmannOstenhof.lean) · 14 public theorems · 3 definitions · 1,164 lines

Flags: 1 formalization caveat

Establishes the two-function Euclidean norm `√(u² + v²)` in `TauCeti.W1p (volume : Measure E) ⊤ 2`, the Hoffmann–Ostenhof inequality `‖∇ √ρ_γ‖₂² ≤ kineticEnergy γ` for positive trace-class density matrices `γ : L²(E; ℂ) →L[ℂ] L²(E; ℂ)` with finite kinetic energy, and exact equality attainment on rank-one projections onto real nonnegative states.

**Main declarations**

- `LiebThirring.sqrtSumSqW1p`, `LiebThirring.value_sqrtSumSqW1p_ae`, `LiebThirring.gradient_sqrtSumSqW1p_ae`, `LiebThirring.norm_sq_gradient_sqrtSumSqW1p_le_ae`, `LiebThirring.norm_gradient_sqrtSumSqW1p_sq_le`: two-function Euclidean norm `√(u² + v²)` in `W^{1,2}(E; ℝ)` and its pointwise and `L²` gradient bounds.
- `LiebThirring.finite_sum_hoffmannOstenhof`, `LiebThirring.finite_sum_hoffmannOstenhof_integral`: finite-rank complex Hoffmann–Ostenhof inequality.
- `LiebThirring.sqrtOneBodyDensity`, `LiebThirring.value_sqrtOneBodyDensity_ae`, `LiebThirring.hoffmannOstenhof`, `LiebThirring.hoffmannOstenhof_integral`, `LiebThirring.sq_norm_gradient_sqrtOneBodyDensity_eq_integral`: the Hoffmann–Ostenhof inequality `‖∇ √ρ_γ‖₂² ≤ Tr(-Δ γ)`.
- `LiebThirring.hoffmannOstenhof_rankOne`, `LiebThirring.exists_hoffmannOstenhof_eq_pos`: rank-one equality attainment for arbitrary nonnegative `u ∈ W^{1,2}(E; ℝ)` and non-vacuity witness with `0 ≤ γ ≤ 1` and strictly positive kinetic energy.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Hoffmann-Ostenhof & Hoffmann-Ostenhof 1977](https://doi.org/10.1103/physreva.16.1782), *"Schrödinger inequalities" and asymptotic behavior of the electron density of atoms and molecules*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*


### Weighted Radial Schrödinger Ground-State Energy

`PaperLib.Analysis.LiebThirring.RadialGroundState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/RadialGroundState.lean) · 28 public theorems · 6 definitions · 1,479 lines

Flags: 2 formalization caveats

Formalizes the 1D weighted radial Schrödinger quadratic form `H_d = -∂_t^2 - t^{-1} ∂_t + d^2 / (4 t^2) + t^d` on `L^2((0, ∞), t dt)` (`d ≥ 1`), its ground-state energy `e_d`, logarithmic cutoff density of `C_c^1((0, ∞))`, ground-state factorization, exact values `e_1 = Real.airyAiNegZero 1` and `e_2 = 4`, and equivalence with `-Δ + |x|^d` on `L^2(ℝ^{d+2})`.

**Public declarations** (extracted from source; the module docstring lists none)

`InRadialFormDomain`, `InRadialFormDomain_def`, `inRadialFormDomain_zero`, `integrableOn_mul_deriv_of_sq_div_and_deriv_sq_mul`, `tendsto_atTop_zero_of_sq_div_and_deriv_sq_mul`, `tendsto_nhdsGT_zero_of_sq_div_and_deriv_sq_mul`, `integral_mul_deriv_eq_zero`, `sq_le_two_mul_integral_abs_mul_deriv`, `exists_norm_le_of_sq_div_and_deriv_sq_mul`, `exists_compactSupport_approx_radialFormDomain`, `radialQuadFormParam`, `radialQuadFormParam_def`, `radialQuadFormParam_zero`, `radialQuadForm`, `radialQuadForm_def`, `radialQuadForm_zero`, `radialGroundStateEnergy`, `radialGroundStateEnergy_def`, `radialQuadFormParam_eq_sum`, `exists_inRadialFormDomain`, `exists_not_inRadialFormDomain`, `radialGroundStateEnergy_le`, `radialGroundStateEnergy_mul_le_radialQuadForm`, `radialGroundStateEnergy_pos`, `sInf_radialQuadFormParam_eq`, `radialGroundStateEnergy_eq_of_positive_eigenfunction`, `isGreatest_airyAi_zeros`, `airyAi_pos_of_gt_neg_airyAiNegZero`, `radialGroundStateEnergy_one`, `radialGroundStateEnergy_two`, `schrodingerRayleighInf`, `schrodingerRayleighInf_def`, `radialGroundStateEnergy_eq_schrodingerRayleighInf`

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*


### Multi-Spin Fermionic One-Body Density Matrices and Spectral Square Roots

`PaperLib.Analysis.LiebThirring.SpinDensityMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/SpinDensityMatrix.lean) · 56 public theorems · 13 definitions · 1,460 lines

Extension of `PaperLib.Analysis.LiebThirring.DensityMatrix` to `q`-component spin-position Hilbert spaces `L²(E × Fin q; ℂ)` equipped with `spinMeasure E q = volume.prod Measure.count`, including spin slicing and embedding operators, spatial multipliers and indicator projections, spin-summed one-body density and non-relativistic kinetic energy `tr((1/2) p² γ)`, `W^{1,2}` spectral decomposition, admissible fermionic 1-pdm predicates, and spectral square-root expansions for `γ.posSqrt` and `(γ ∘L (1 - γ)).posSqrt`.

**Main declarations**

- Spin-position measure space: `LiebThirring.SpinSpace`, `LiebThirring.spinMeasure`, `LiebThirring.instSigmaFiniteSpinMeasure`, `LiebThirring.lintegral_spinMeasure`, `LiebThirring.lintegral_spinMeasure_eq_lintegral_sum`, `LiebThirring.integral_spinMeasure`, `LiebThirring.integral_spinMeasure_eq_integral_sum`.
- Spin slicing and embedding operators: `LiebThirring.spinSliceCLM`, `LiebThirring.spinEmbedCLM`, `LiebThirring.coeFn_spinSliceCLM`, `LiebThirring.coeFn_spinEmbedCLM`, `LiebThirring.spinSliceCLM_comp_spinEmbedCLM_self`, `LiebThirring.spinSliceCLM_comp_spinEmbedCLM_of_ne`, `LiebThirring.sum_spinEmbedCLM_comp_spinSliceCLM`, `LiebThirring.adjoint_spinSliceCLM`, `LiebThirring.adjoint_spinEmbedCLM`, `LiebThirring.inner_eq_sum_spinSliceCLM`, `LiebThirring.norm_sq_eq_sum_spinSliceCLM`.
- Spatial multipliers and indicator projections: `LiebThirring.spinSpatialMulCLM`, `LiebThirring.spinSpatialIndicatorCLM`, `LiebThirring.coeFn_spinSpatialIndicatorCLM`, `LiebThirring.isSelfAdjoint_spinSpatialIndicatorCLM`, `LiebThirring.spinSpatialIndicatorCLM_comp_self`, `LiebThirring.norm_spinSpatialIndicatorCLM_le_one`.
- Spin-summed one-body density and kinetic energy: `LiebThirring.spinDiagonalBlock`, `LiebThirring.nuclearENorm_eq_sum_spinDiagonalBlock`, `LiebThirring.spinOneBodyDensity`, `LiebThirring.integral_spinOneBodyDensity_eq_nuclearENorm`, `LiebThirring.spinOneBodyDensity_ae_eq_tsum_of_spectral`, `LiebThirring.spinKineticEnergyENorm`, `LiebThirring.spinKineticEnergy`, `LiebThirring.exists_w12_spin_spectral_decomposition`.
- Admissible fermionic 1-pdm predicates and witness: `LiebThirring.IsAdmissibleDensityMatrix`, `LiebThirring.IsParticleBoundedDensityMatrix`, `LiebThirring.exists_admissibleDensityMatrix_pos_kineticEnergy`.
- Spectral square-root expansions on a Hilbert space: `LiebThirring.comp_one_sub_nonneg`, `LiebThirring.nuclearENorm_comp_one_sub_le`, `LiebThirring.isHilbertSchmidt_of_nonneg_traceClass`, `LiebThirring.isHilbertSchmidt_posSqrt_of_traceClass`, `LiebThirring.isHilbertSchmidt_posSqrt_comp_one_sub`, `LiebThirring.hasSum_posSqrt_apply`, `LiebThirring.hasSum_posSqrt_mul_one_sub_apply`.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Frank, Lieb, Seiringer & Siedentop 2007](https://doi.org/10.1103/physreva.76.052517), *Müller’s exchange-correlation energy in density-matrix-functional theory*; [Bach 1993](https://doi.org/10.1007/bf02097395), *Accuracy of mean field approximations for atoms and molecules*


### Semiclassical Thomas--Fermi Constant and Phase-Space Ball Integrals

`PaperLib.Analysis.LiebThirring.ThomasFermi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/ThomasFermi.lean) · 14 public theorems · 2 definitions · 425 lines

This module develops the semiclassical Thomas--Fermi constant $C_d^{\mathrm{TF}}$, computes the phase-space ball kinetic integral $(2\pi)^{-d} \int_{\|p\| \le 1} (1 - \|p\|^2)\,dp$ and its rescaled negative-part counterpart, proves the exact scaling optimization giving $C_d^{\mathrm{TF}} / M^{2/d}$, and proves the elementary Young-type weighted-sum infimum identity $a b^x = \frac{x^x}{(1+x)^{1+x}} \inf_{\lambda > 0} \lambda^{-x}(a + \lambda b)^{1+x}$.

**Main declarations**

- `LiebThirring.thomasFermiConst`, `LiebThirring.thomasFermiConst_pos`, `LiebThirring.thomasFermiConst_one`, `LiebThirring.thomasFermiConst_two`: the semiclassical Thomas--Fermi constant $C_d^{\mathrm{TF}}$, positivity for $d \ge 1$, and exact evaluations in dimensions $1$ and $2$.
- `LiebThirring.ballKineticIntegral`, `LiebThirring.ballKineticIntegral_eq`, `LiebThirring.ballKineticIntegral_pos`: the normalized unit-ball kinetic integral $(2\pi)^{-d} \int_{\|p\| \le 1} (1 - \|p\|^2)\,dp$ and its Gamma-function evaluation.
- `LiebThirring.integrable_min_zero_norm_sq_sub`, `LiebThirring.integral_min_zero_norm_sq_sub`: integrability and exact rescaled evaluation of $(2\pi)^{-d} \int_{\mathbb{R}^d} \min(0, \|p\|^2 - t^2)\,dp$.
- `LiebThirring.thomasFermi_opt_identity`, `LiebThirring.thomasFermi_le_of_forall_scaling`: exact scaling optimization yielding $C_d^{\mathrm{TF}} / M^{2/d}$.
- `LiebThirring.rpow_mul_le_weighted_sum`, `LiebThirring.rpow_mul_eq_weighted_sum_opt`, `LiebThirring.rpow_mul_eq_sInf_weighted_sum`: elementary Young/power infimum identity.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Lieb & Thirring 1975](https://doi.org/10.1103/physrevlett.35.687), *Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter*


### Spin-$1/2$ Thomas--Fermi Hydrogen Theory and the Schwinger Constant

`PaperLib.Analysis.LiebThirring.ThomasFermiHydrogen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LiebThirring/ThomasFermiHydrogen.lean) · 23 public theorems · 10 definitions · 747 lines

Flags: 3 formalization caveats

This module develops the spin-$1/2$ Thomas--Fermi functional $\mathcal{E}_Z^{\mathrm{TF}}(\rho)$, the hydrogen ground state energy $e_{\mathrm{TF}}$, the Dirac exchange constant $c_{\mathrm{D}} = \frac{3}{4}(3/\pi)^{1/3}$, the $\varepsilon$-perturbed Thomas--Fermi--Dirac--Schwinger functional, and the variational Schwinger constant $c_{\mathrm{S}}$ governing the $Z^{5/3}$ exchange--semiclassical atomic energy correction.

**Main declarations**

- `LiebThirring.thomasFermiKineticConst`, `LiebThirring.thomasFermiKineticConst_pos`, `LiebThirring.thomasFermiKineticConst_eq_thomasFermiConst`: spin-$1/2$ kinetic constant and bridge to `LiebThirring.thomasFermiConst 3`.
- `LiebThirring.IsThomasFermiDensity`, `LiebThirring.IsThomasFermiDensity.integrable_div_norm`, `LiebThirring.IsThomasFermiDensity.integrable_rpow_four_thirds`: admissible densities and Coulomb/$L^{4/3}$ integrability.
- `LiebThirring.thomasFermiEnergy`, `LiebThirring.thomasFermiHydrogenEnergy`, `LiebThirring.bddBelow_thomasFermiHydrogenEnergy`, `LiebThirring.thomasFermiHydrogenEnergy_neg`: Thomas--Fermi functional and boundedness below and strict negativity of $e_{\mathrm{TF}}$.
- `LiebThirring.diracExchangeConst`, `LiebThirring.thomasFermiDiracSchwingerFunctional`, `LiebThirring.thomasFermiDiracSchwingerInf`, `LiebThirring.bddBelow_thomasFermiDiracSchwingerSet`, `LiebThirring.schwingerConst`, `LiebThirring.tendsto_thomasFermiDiracSchwinger_quotient`, `LiebThirring.le_schwingerConst_of_isThomasFermiMinimizer`, `LiebThirring.schwingerConst_pos`: Dirac exchange constant, perturbed variational problem, and properties of $c_{\mathrm{S}}$.

**Sources**: [Lieb & Seiringer 2009](https://doi.org/10.1017/cbo9780511819681), *The Stability of Matter in Quantum Mechanics*; [Frank, Laptev & Weidl 2022](https://doi.org/10.1017/9781009218436), *Schrödinger Operators: Eigenvalues and Lieb–Thirring Inequalities*; [Lieb 1981](https://doi.org/10.1103/revmodphys.53.603), *Thomas-Fermi and related theories of atoms and molecules*; [Fefferman & Seco 1994](https://doi.org/10.1006/aima.1994.1060), *On the Dirac and Schwinger Corrections to the Ground-State Energy of an Atom*; [Fefferman & Seco 1990](https://doi.org/10.1090/s0273-0979-1990-15969-5), *On the energy of a large atom*


