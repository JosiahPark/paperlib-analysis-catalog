# Dirichlet Group

Area `PaperLib.Analysis.DirichletGroup` of DeepMind's PaperLib: 3 modules, 197 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BohrProjection` | 47 | Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials |
| `Ergodic` | 72 | Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples |
| `Polynomial` | 78 | Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén–Lindelöf Norm Equality |

### Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials

`PaperLib.Analysis.DirichletGroup.BohrProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletGroup/BohrProjection.lean) · 47 public theorems · 10 definitions · 1,110 lines

Bohr linear isometric correspondence $\mathcal{H}_\infty^J(\omega) \simeq_{\mathrm{li}} C_{E_{\omega, J}}(G)$ on any $\omega$-adapted compact commutative Dirichlet group $(G, \beta)$, with Haar, intrinsic ergodic mean-value, $\mathbb{Q}$-linearly independent, and finite-prime ordinary torus formulas for projection constants and unconditional monomial basis constants.

**Main declarations**

- `DirichletGroup.adaptedSpectrum`, `DirichletGroup.adaptedSpectrum_def`, `DirichletGroup.mem_adaptedSpectrum_iff`, `DirichletGroup.card_adaptedSpectrum_of_injOn`, `DirichletGroup.card_adaptedSpectrum`, `DirichletGroup.adaptedSpectrum_empty`, `DirichletGroup.adaptedSpectrum_mono`
- `DirichletGroup.bohrEquiv`, `DirichletGroup.bohrEquiv_symm_apply`, `DirichletGroup.bohrEquiv_apply_expChar`, `DirichletGroup.bohrEquiv_apply_sum`, `DirichletGroup.fourierCoeff_bohrEquiv_sum`, `DirichletGroup.fourierCoeff_bohrEquiv`, `DirichletGroup.projectionConstant_submodule_eq_trigPolySubmodule`, `DirichletGroup.monomialBasisConstant_eq_sidonConstant`
- `DirichletGroup.projectionConstant_submodule_eq_integral`, `DirichletGroup.projectionConstant_submodule_eq_integral_of_injective`, `DirichletGroup.toReal_projectionConstant_submodule_eq_integral`, `DirichletGroup.projectionConstant_submodule_le_sqrt_card`, `DirichletGroup.tendsto_mean_norm_sum_expChar_projectionConstant`, `DirichletGroup.tendsto_mean_norm_sum_cexp_projectionConstant`
- `DirichletGroup.piLpOneEquivSubmodule`, `DirichletGroup.piLpOneFinEquivSubmodule`, `DirichletGroup.norm_sum_smul_expChar_eq_sum_norm_of_linearIndependent`, `DirichletGroup.monomialBasisConstant_eq_one_of_linearIndependent`, `DirichletGroup.projectionConstant_submodule_eq_piLp_one_of_linearIndependent`, `DirichletGroup.projectionConstant_submodule_eq_torus_integral_of_linearIndependent`, `DirichletGroup.projectionConstant_submodule_eq_bessel_integral_of_linearIndependent`, `DirichletGroup.tendsto_toReal_projectionConstant_submodule_Icc_div_sqrt_of_linearIndependent`, `DirichletGroup.tendsto_toReal_projectionConstant_submodule_range_div_sqrt_of_linearIndependent`
- `DirichletGroup.ordinaryPrimeExpTrunc`, `DirichletGroup.ordinaryDelta`, `DirichletGroup.card_ordinaryDelta`, `DirichletGroup.ordinaryBohrTorusEquiv`, `DirichletGroup.projectionConstant_ordinarySubmodule_eq_torus_integral`, `DirichletGroup.projectionConstant_ordinarySubmodule_eq_countTorus_integral`, `DirichletGroup.monomialBasisConstant_ordinary_eq_torus_sidonConstant`, `DirichletGroup.monomialBasisConstant_ordinary_eq_countTorus_sidonConstant`
- `DirichletGroup.projectionConstant_leSubmodule_nat_eq_analyticLebesgueConst`, `DirichletGroup.ordinarySubmodule_one_two_witness`

**Literature-linked results**

- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.BohrProjection (Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.BohrProjection (Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.BohrProjection (Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.BohrProjection (Bohr Isometric Isomorphism and Projection Constants of Generalized Dirichlet Polynomials). (2 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Bayart 2002](https://doi.org/10.1007/s00605-002-0470-7), *Hardy Spaces of Dirichlet Series and Their Composition Operators*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Defant, García, Maestre & Pérez-García 2008](https://doi.org/10.1007/s00208-008-0246-z), *Bohr's strip for vector valued Dirichlet series*


### Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples

`PaperLib.Analysis.DirichletGroup.Ergodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletGroup/Ergodic.lean) · 72 public theorems · 14 definitions · 1,109 lines

Flags: 1 formalization caveat

Given a commutative topological group $G$, a map $\beta : \mathbb{R} \to G$ is a *Dirichlet map* (`DirichletGroup.IsDirichletMap`) if $\beta$ is a continuous group homomorphism from $(\mathbb{R}, +)$ into $G$ with dense range. For a real frequency family $\omega : \iota \to \mathbb{R}$, $\beta$ is *$\omega$-adapted* (`DirichletGroup.IsAdaptedDirichletMap`) if every imaginary-axis exponential $t \mapsto e^{-i \omega_j t}$ extends along $\beta$ to a continuous circle-valued character $h_{\omega_j} \in \widehat{G}$ (`DirichletGroup.adaptedChar`).

**Main declarations**

- `DirichletGroup.IsDirichletMap`, `DirichletGroup.isDirichletMap_iff`, `DirichletGroup.IsAdaptedDirichletMap`, `DirichletGroup.isAdaptedDirichletMap_iff`, `DirichletGroup.charLift_unique`, `DirichletGroup.adaptedChar`, `DirichletGroup.adaptedChar_apply_map`, `DirichletGroup.adaptedChar_eq_iff`, `DirichletGroup.adaptedChar_injective`
- `DirichletGroup.pullbackBCF`, `DirichletGroup.norm_pullbackBCF`, `DirichletGroup.sSup_range_norm_comp_eq_norm`, `DirichletGroup.existsUnique_freq_of_continuous_hom`, `DirichletGroup.existsUnique_freq_of_pontryaginDual`, `DirichletGroup.freqOf`, `DirichletGroup.freqOf_spec`, `DirichletGroup.freqOf_injective`, `DirichletGroup.freqOf_eq_zero_iff`
- `DirichletGroup.tendsto_ergodic_mean_circle_exp`, `DirichletGroup.tendsto_ergodic_mean_complex`, `DirichletGroup.tendsto_ergodic_mean_real`, `DirichletGroup.denseRange_iff_forall_pontryaginDual_comp_eq_one`
- `DirichletGroup.circleDirichletMap`, `DirichletGroup.DiscreteReal`, `DirichletGroup.BohrReal`, `DirichletGroup.bohrMap`, `DirichletGroup.kroneckerTorusMap`, `DirichletGroup.linearIndependent_rat_log_nth_prime`, `DirichletGroup.primeExpVec`, `DirichletGroup.log_eq_sum_primeExpVec`, `DirichletGroup.ordinaryKroneckerMap`

**Literature-linked results**

- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Ergodic (Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Ergodic (Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Ergodic (Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Ergodic (Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Ergodic (Dirichlet Groups, Ergodic Mean-Value Formula, and Canonical Examples). (12 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Bayart 2002](https://doi.org/10.1007/s00605-002-0470-7), *Hardy Spaces of Dirichlet Series and Their Composition Operators*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Defant, García, Maestre & Pérez-García 2008](https://doi.org/10.1007/s00208-008-0246-z), *Bohr's strip for vector valued Dirichlet series*


### Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén–Lindelöf Norm Equality

`PaperLib.Analysis.DirichletGroup.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DirichletGroup/Polynomial.lean) · 78 public theorems · 13 definitions · 864 lines

Flags: 1 formalization caveat

Foundations of generalized Dirichlet polynomials $\sum_{j \in J} a_j e^{-\omega_j s}$ and their boundary restrictions $\sum_{j \in J} a_j e^{-i \omega_j t}$ in $C_b(\mathbb{R}, \mathbb{C})$ (`ℝ →ᵇ ℂ`): boundary exponential characters `expChar`, finite-dimensional and cutoff subspaces, ergodic mean-value orthogonality and coefficient extraction, canonical `Module.Basis` and `UnconditionalSchauderBasis` (`monomialBasisConstant`), and Phragmén–Lindelöf half-plane norm identities with negative-frequency sharpness counterexamples.

**Main declarations**

- `DirichletPolynomial.expChar`, `DirichletPolynomial.expChar_add`, `DirichletPolynomial.expChar_neg`, `DirichletPolynomial.norm_expChar`, `DirichletPolynomial.expChar_injective`.
- `DirichletPolynomial.spanSubmodule`, `DirichletPolynomial.submodule`, `DirichletPolynomial.natCutoffFinset`, `DirichletPolynomial.leSubmodule`, `DirichletPolynomial.posNatCutoffFinset`, `DirichletPolynomial.ordinarySubmodule`, `DirichletPolynomial.ordinaryLeSubmodule`.
- `DirichletPolynomial.tendsto_mean_expChar`, `DirichletPolynomial.tendsto_mean_mul_expChar_neg`, `DirichletPolynomial.norm_coeff_le_norm_sum`, `DirichletPolynomial.linearIndependent_expChar`.
- `DirichletPolynomial.basis`, `DirichletPolynomial.finrank_submodule`, `DirichletPolynomial.unconditionalBasis`, `DirichletPolynomial.monomialBasisConstant`, `DirichletPolynomial.monomialBasisConstant_le_iff`, `DirichletPolynomial.monomialBasisConstant_eq_iSup_unimodular`.
- `DirichletPolynomial.evalHalfPlane`, `DirichletPolynomial.norm_evalHalfPlane_le_norm_of_re_nonneg`, `DirichletPolynomial.sSup_norm_evalHalfPlane_re_pos`, `DirichletPolynomial.sSup_norm_evalHalfPlane_re_nonneg`, `DirichletPolynomial.not_bddAbove_norm_exp_of_neg`.

**Literature-linked results**

- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (15 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)
- *theorem, close match* — Proved results on Dirichlet groups, Bohr compactification projections, ergodic character adaptations, and generalized Dirichlet polynomials in DirichletGroup.Polynomial (Generalized Dirichlet Polynomials, Mean-Value Orthogonality, and Phragmén-Lindelöf Norm Equality). (3 declarations; Bayart 2002; Balasubramanian, Calado & Queffélec 2006; Defant, García, Maestre & Pérez-García 2008)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Bayart 2002](https://doi.org/10.1007/s00605-002-0470-7), *Hardy Spaces of Dirichlet Series and Their Composition Operators*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Defant, García, Maestre & Pérez-García 2008](https://doi.org/10.1007/s00208-008-0246-z), *Bohr's strip for vector valued Dirichlet series*


