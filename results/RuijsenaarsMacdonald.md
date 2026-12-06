# Ruijsenaars Macdonald

Area `PaperLib.Analysis.RuijsenaarsMacdonald` of DeepMind's PaperLib: 13 modules, 212 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferenceAlgebra` | 60 | Skew-Monoid Difference Operators, Regular Shift Loci, and Abstract Wronski Formulas |
| `EllipticKernel` | 3 | Kajihara--Noumi Multiple Elliptic Hypergeometric Duality |
| `FrobeniusDeterminant` | 17 | Desnanot--Jacobi Condensation, the Frobenius Determinant, and Kajihara--Noumi Identities |
| `HirotaTheta` | 20 | Entire Solutions of Hirota's Three-Term Theta Functional Equation |
| `KajiharaExtension` | 4 | Parameter Extension of Kajihara--Noumi Duality for Canonical Hirota Functions |
| `KajiharaString` | 3 | String Specialization of Kajihara--Noumi Multiple Elliptic Hypergeometric Duality |
| `MacdonaldAlgebra` | 47 | Macdonald Algebra: Simultaneous Triangular Eigenbases and Higher-Order Macdonald Operators |
| `MacdonaldEigenbasis` | 7 | Macdonald Operator Dominance Triangularity, Separation, and Generic Eigenbasis |
| `MacdonaldWronskiSeries` | 17 | Macdonald One-Row Generating Polynomials, Wronski Recurrence, and Analytic Convergence |
| `RuijsenaarsCommutativity` | 4 | Commutativity of Ruijsenaars Difference Operators |
| `RuijsenaarsElliptic` | 1 | Elliptic Ruijsenaars Commutativity Identity |
| `RuijsenaarsSum` | 21 | Ruijsenaars Commutativity Sum: Gauge Covariance and Removable Singularity Infrastructure |
| `ThetaVanishing` | 8 | Theta Quasi-Periodic Zero-Counting and Shifted Theta Factorials |

### Skew-Monoid Difference Operators, Regular Shift Loci, and Abstract Wronski Formulas

`PaperLib.Analysis.RuijsenaarsMacdonald.DifferenceAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/DifferenceAlgebra.lean) · 60 public theorems · 11 definitions · 1,023 lines

This module develops three foundational algebraic and analytic tools for commuting families of difference operators:

1. **Skew-monoid difference operator algebras (`RuijsenaarsMacdonald.ShiftDiffOp`)**: for an additive monoid `M` acting on a `k`-algebra `R` via `act : Multiplicative M →* (R →ₐ[k] R)`, the ring and `k`-algebra of finite formal sums $\sum_{m \in M} r_m T^m$ with skewed multiplication $T^{m_1} r = \mathrm{act}(m_1)(r) T^{m_1}$, together with its canonical evaluation `k`-algebra homomorphism `evalHom` into $\mathrm{End}_k(R)$.
2. **Regular shift locus (`Complex.RegularShiftLocus`)**: the complement in $\mathbb{C}^n$ of the zero hyperplanes $\{x_i - x_j + k \delta = 0 \mid i \ne j,\, k \in \mathbb{Z}\}$ for a nonzero entire function $f : \mathbb{C} \to \mathbb{C}$, shown to be $\delta \mathbb{Z}^n$-invariant, dense, and nonempty, with faithful `evalHom` representation for $\delta \ne 0$.
3. **Abstract Wronski recurrence**: algebra membership (`RuijsenaarsMacdonald.wronski_mem_adjoin`), forward and symmetric Hessenberg determinant formulas (`RuijsenaarsMacdonald.wronski_det_eq`, `RuijsenaarsMacdonald.wronski_det_eq_symm`), and the explicit composition expansion (`RuijsenaarsMacdonald.wronski_composition_eq`) derived from a Wronski-type recurrence over a field $K$.

**Main declarations**

- `RuijsenaarsMacdonald.ShiftDiffOp`, `RuijsenaarsMacdonald.ShiftDiffOp.single`, `RuijsenaarsMacdonald.ShiftDiffOp.C`, `RuijsenaarsMacdonald.ShiftDiffOp.shiftOp`, `RuijsenaarsMacdonald.ShiftDiffOp.evalHom`: skew-monoid difference operator algebra and evaluation homomorphism.
- `Complex.RegularShiftLocus`, `Complex.mem_regularShiftLocus_add_zsmul`, `Complex.dense_regularShiftLocus`, `Complex.nonempty_regularShiftLocus`, `Complex.shiftAct`, `RuijsenaarsMacdonald.ShiftDiffOp.evalHom_shiftAct_injective`: regular shift locus, shift action, and faithfulness of evaluation for $\delta \ne 0$.
- `RuijsenaarsMacdonald.wronski_mem_adjoin`, `RuijsenaarsMacdonald.wronski_det_eq`, `RuijsenaarsMacdonald.wronski_det_eq_symm`, `RuijsenaarsMacdonald.wronski_composition_eq`: algebra membership, Hessenberg determinant formulas, and composition expansion from an abstract Wronski recurrence.

**Literature-linked results**

- *theorem, close match* — Ring structure, Finsupp injectivity, support composition rules, and specialization properties of shift-difference operators. (60 declarations; Ruijsenaars 1987; Hasegawa 1997; Komori 2009; Kato 1994)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Macdonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*; [Hasegawa 1997](https://doi.org/10.1007/s002200050137), *Ruijsenaars' Commuting Difference Operators as Commuting Transfer Matrices*; [Komori 2009](https://doi.org/10.3842/sigma.2009.054), *Kernel Functions for Difference Operators of Ruijsenaars Type and Their Applications*; [Kato 1994](https://doi.org/10.1007/bf02099422), *R-matrix arising from affine Hecke algebras and its application to Macdonald's difference operators*


### Kajihara--Noumi Multiple Elliptic Hypergeometric Duality

`PaperLib.Analysis.RuijsenaarsMacdonald.EllipticKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/EllipticKernel.lean) · 3 public theorems · 0 definitions · 682 lines

This module proves the full Kajihara--Noumi multiple elliptic hypergeometric duality transformation (`RuijsenaarsMacdonald.kajiharaNoumi_duality`) for every nonzero entire solution `f` of Hirota's three-term addition equation (`Complex.IsHirotaEntire`), together with its natural-multiple specialization `RuijsenaarsMacdonald.kajiharaNoumi_duality_nat` and a concrete elliptic non-vacuity witness at $\tau = i$.

**Main declarations**

- `RuijsenaarsMacdonald.kajiharaNoumi_duality`: the general $(m, n, r)$ Kajihara--Noumi duality identity for any `Complex.IsHirotaEntire f` under the balancing condition $\sum_i a_i = \sum_k b_k$ and nonvanishing denominators.
- `RuijsenaarsMacdonald.kajiharaNoumi_duality_nat`: specialization of Kajihara--Noumi duality at $a_i = M_i \delta$ and $b_k = N_k \delta$ with $\sum_i M_i = \sum_k N_k$.
- `RuijsenaarsMacdonald.kajiharaNoumi_duality_elliptic_witness`: domain-authentic elliptic witness at $\tau = i$, $m = n = 2$, $r = 1$ with explicit nonvanishing denominators.

**Literature-linked results**

- *theorem, close match* — Elliptic Kajihara-Noumi kernel identities and theta-function specialization witnesses for multivariable difference operators. (3 declarations; Kajihara & Noumi 2003; Rosengren 2003; Rains 2010; Spiridonov 2008)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Kajihara & Noumi 2003](https://doi.org/10.1016/s0019-3577(03)90054-1), *Multiple elliptic hypergeometric series. An approach from the Cauchy determinant*; [Rosengren 2003](https://doi.org/10.1016/s0001-8708(03)00071-9), *Elliptic hypergeometric series on root systems*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*


### Desnanot--Jacobi Condensation, the Frobenius Determinant, and Kajihara--Noumi Identities

`PaperLib.Analysis.RuijsenaarsMacdonald.FrobeniusDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/FrobeniusDeterminant.lean) · 17 public theorems · 3 definitions · 1,475 lines

This module develops the elliptic determinant machinery underlying the Ruijsenaars--Macdonald difference operators of type $A$: Desnanot--Jacobi (Dodgson) condensation over an arbitrary commutative ring, the Frobenius Cauchy-type elliptic determinant evaluation for any odd Riemann theta function, the Kajihara--Noumi shift-generating identity, the `(DD)` kernel sum identity, and the Noumi--Sano functional key identity.

**Main declarations**

- `Matrix.det_mul_det_inner_eq`: Desnanot--Jacobi condensation over any commutative ring.
- `diffProd`, `frobeniusMatrix`: theta difference product $\Delta(x)$ and Frobenius matrix, with `_def`, `_apply`, `_zero`, `_one`, `_two`, `_succ`, `_transpose`, and `_submatrix` API lemmas.
- `frobeniusMatrix_det_eq_of_generic`, `frobeniusMatrix_det_eq_complex`: Frobenius's elliptic determinant identity over an arbitrary field under generic nonvanishing and over $\mathbb{C}$.
- `frobenius_shift_generating_eq_of_generic`, `frobenius_shift_generating_eq`: Kajihara--Noumi shift-generating identity over a generic field and over $\mathbb{C}$.
- `ruijsenaars_kernel_DD_sum_of_generic`, `ruijsenaars_kernel_DD_sum`: the `(DD)` kernel sum identity over a generic field with $\lambda$ and over $\mathbb{C}$ without $\lambda$.
- `oddRiemannTheta_key_identity`: Noumi--Sano functional key identity over $\mathbb{C}$ for entire odd Riemann theta functions with $f'(0) \ne 0$.

**Literature-linked results**

- *theorem, close match* — Frobenius elliptic Cauchy determinant evaluation, Desnanot-Jacobi Dodgson condensation matrix identity, and inductive proof. (17 declarations; Ruijsenaars 1987; Rosengren & Schlosser 2003; Rosengren & Schlosser 2006; Abeles 2008)

**Sources**: [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Lawden 1989](https://doi.org/10.1007/978-1-4757-3980-0), *Elliptic Functions and Applications*; [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*; [Rosengren & Schlosser 2003](https://doi.org/10.1016/s0019-3577(03)90058-9), *Summations and transformations for multiple basic and elliptic hypergeometric series by determinant evaluations*; [Rosengren & Schlosser 2006](https://doi.org/10.1112/s0010437x0600203x), *Elliptic determinant evaluations and the Macdonald identities for affine root systems*; [Abeles 2008](https://doi.org/10.1016/j.laa.2007.11.022), *Dodgson condensation: The historical and mathematical development of an experimental method*; [Liu 2004](https://doi.org/10.1016/j.aim.2004.07.006), *A three-term theta function identity and its applications*


### Entire Solutions of Hirota's Three-Term Theta Functional Equation

`PaperLib.Analysis.RuijsenaarsMacdonald.HirotaTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/HirotaTheta.lean) · 20 public theorems · 1 definitions · 1,471 lines

This module defines `Complex.IsHirotaEntire` for nonzero entire functions $f : \mathbb{C} \to \mathbb{C}$ satisfying the three-term Hirota--Riemann identity $$ f(z + \alpha) f(z - \alpha) f(\beta + \gamma) f(\beta - \gamma) + f(z + \beta) f(z - \beta) f(\gamma + \alpha) f(\gamma - \alpha) + f(z + \gamma) f(z - \gamma) f(\alpha + \beta) f(\alpha - \beta) = 0, $$ derives oddness, simple zero at the origin ($f(0) = 0$ and $f'(0) \neq 0$), and countability of the zero set, bridges `UpperHalfPlane.jacobiOddTheta` with `EllipticGamma.oddTheta 1`, and proves the complete Weierstrass classification theorem (`Complex.IsHirotaEntire.classification`): every solution is of the form $C e^{c z^2} \theta(b z)$ where $\theta$ is either `EllipticGamma.oddTheta 1 τ` for some $\tau \in \mathbb{H}$, `Complex.sin`, or `id`.

**Main declarations**

- `Complex.IsHirotaEntire`, `Complex.isHirotaEntire_def`, `Complex.isHirotaEntire_iff`: predicate for nonzero entire functions satisfying Hirota's three-term addition identity, with `IsHirotaEntire.of_isOddRiemannTheta` and gauge invariance `IsHirotaEntire.const_mul_exp_sq_comp_mul`.
- `Complex.IsHirotaEntire.map_zero`, `Complex.IsHirotaEntire.map_neg`, `Complex.IsHirotaEntire.isOddRiemannTheta`, `Complex.IsHirotaEntire.deriv_zero_ne_zero`, `Complex.IsHirotaEntire.countable_zeroSet`: core deductions from `IsHirotaEntire`.
- `UpperHalfPlane.exists_const_mul_jacobiOddTheta_eq_oddTheta`: proportionality between `UpperHalfPlane.jacobiOddTheta` and `EllipticGamma.oddTheta 1` on $\mathbb{C}$.
- `Complex.IsHirotaEntire.classification`: complete classification of `IsHirotaEntire` solutions into elliptic (`EllipticGamma.oddTheta 1 τ`), trigonometric (`Complex.sin`), and rational (`id`) families up to $C e^{c z^2}$ and argument dilation.
- `Complex.isHirotaEntire_oddTheta`, `Complex.isHirotaEntire_jacobiOddTheta`, `Complex.isHirotaEntire_sin`, `Complex.isHirotaEntire_id`, `Complex.not_isHirotaEntire_one`, `Complex.not_isHirotaEntire_cube`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Verification of the Hirota addition equation for odd Jacobi theta, trigonometric, and rational degenerations. (20 declarations; Liu 2006; Liu 2004; Rosengren & Schlosser 2006; Ruijsenaars 1987)

**Sources**: [Lawden 1989](https://doi.org/10.1007/978-1-4757-3980-0), *Elliptic Functions and Applications*; [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Liu 2006](https://doi.org/10.1016/j.aim.2006.10.005), *An addition formula for the Jacobian theta function and its applications*; [Liu 2004](https://doi.org/10.1016/j.aim.2004.07.006), *A three-term theta function identity and its applications*; [Rosengren & Schlosser 2006](https://doi.org/10.1112/s0010437x0600203x), *Elliptic determinant evaluations and the Macdonald identities for affine root systems*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*


### Parameter Extension of Kajihara--Noumi Duality for Canonical Hirota Functions

`PaperLib.Analysis.RuijsenaarsMacdonald.KajiharaExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/KajiharaExtension.lean) · 4 public theorems · 2 definitions · 1,325 lines

This module extends the terminating string specialization `RuijsenaarsMacdonald.kajiharaNoumi_duality_neg_nat` from `KajiharaString.lean` to arbitrary complex balancing parameters $\sum_i a_i = \sum_k b_k$ for the three canonical nonzero entire solutions of Hirota's three-term addition equation: `UpperHalfPlane.jacobiOddTheta`, `Complex.sin`, and `id`.

**Main declarations**

- `RuijsenaarsMacdonald.kajiharaNoumi_duality_jacobiOddTheta`: general $(m'+1, n'+1, r)$ Kajihara--Noumi duality for `UpperHalfPlane.jacobiOddTheta` ($\tau \in \mathbb{H}$).
- `RuijsenaarsMacdonald.kajiharaNoumi_duality_sin`: general $(m'+1, n'+1, r)$ Kajihara--Noumi duality for `Complex.sin`.
- `RuijsenaarsMacdonald.kajiharaNoumi_duality_id`: general $(m'+1, n'+1, r)$ Kajihara--Noumi duality for `id`.
- `RuijsenaarsMacdonald.exists_avoiding_shift`: existence of a complex shift avoiding finitely many translates of the zero set of a nonzero entire function.

**Literature-linked results**

- *theorem, close match* — Analytic continuation of Kajihara-Noumi kernel summation identities beyond polynomial degrees via shift-avoidance. (4 declarations; Kajihara & Noumi 2003; Warnaar 2002; Rosengren 2003; Rains 2007)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Kajihara & Noumi 2003](https://doi.org/10.1016/s0019-3577(03)90054-1), *Multiple elliptic hypergeometric series. An approach from the Cauchy determinant*; [Warnaar 2002](https://doi.org/10.1007/s00365-002-0501-6), *Summation and transformation formulas for elliptic hypergeometric series*; [Rosengren 2003](https://doi.org/10.1016/s0001-8708(03)00071-9), *Elliptic hypergeometric series on root systems*; [Rains 2007](https://doi.org/10.1007/s11139-007-9055-3), *Limits of elliptic hypergeometric integrals*


### String Specialization of Kajihara--Noumi Multiple Elliptic Hypergeometric Duality

`PaperLib.Analysis.RuijsenaarsMacdonald.KajiharaString` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/KajiharaString.lean) · 3 public theorems · 2 definitions · 861 lines

This module defines the Kajihara--Noumi multiple elliptic hypergeometric summand `RuijsenaarsMacdonald.kajiharaNoumiTerm` and sum `RuijsenaarsMacdonald.kajiharaNoumiSum`, and proves the terminating string specialization `RuijsenaarsMacdonald.kajiharaNoumi_duality_neg_nat` at $a_i = -M_i \delta$ and $b_k = -N_k \delta$ ($\sum M_i = \sum N_k$) by specializing `RuijsenaarsMacdonald.ruijsenaars_kernel_DD_sum` to the strings $x_i + s \delta$ ($0 \le s < M_i$) and $y_k + (t + 1) \delta$ ($0 \le t < N_k$).

**Main declarations**

- `RuijsenaarsMacdonald.kajiharaNoumiTerm`, `RuijsenaarsMacdonald.kajiharaNoumiTerm_def`: single multi-index summand of the Kajihara--Noumi elliptic hypergeometric series.
- `RuijsenaarsMacdonald.kajiharaNoumiSum`, `RuijsenaarsMacdonald.kajiharaNoumiSum_def`: sum of `kajiharaNoumiTerm` over all $\mu : \mathrm{Fin}\,m \to \mathbb{N}$ with $\sum_i \mu_i = r$.
- `RuijsenaarsMacdonald.kajiharaNoumi_duality_neg_nat`: terminating string specialization of Kajihara--Noumi duality at $a_i = -M_i \delta$, $b_k = -N_k \delta$ derived from `RuijsenaarsMacdonald.ruijsenaars_kernel_DD_sum` under string non-vanishing hypotheses.

**Literature-linked results**

- *theorem, close match* — Kernel duality identities and negative-integer q-Pochhammer specializations of Kajihara-Noumi sums. (3 declarations; Kajihara & Noumi 2003; Rosengren & Schlosser 2003; Rains 2010; Spiridonov 2008)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Macdonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; [Kajihara & Noumi 2003](https://doi.org/10.1016/s0019-3577(03)90054-1), *Multiple elliptic hypergeometric series. An approach from the Cauchy determinant*; [Rosengren & Schlosser 2003](https://doi.org/10.1016/s0019-3577(03)90058-9), *Summations and transformations for multiple basic and elliptic hypergeometric series by determinant evaluations*; [Rains 2010](https://doi.org/10.4007/annals.2010.171.169), *Transformations of elliptic hypergeometric integrals*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*


### Macdonald Algebra: Simultaneous Triangular Eigenbases and Higher-Order Macdonald Operators

`PaperLib.Analysis.RuijsenaarsMacdonald.MacdonaldAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/MacdonaldAlgebra.lean) · 47 public theorems · 7 definitions · 1,227 lines

This module develops the core operator-algebraic infrastructure for the trigonometric Ruijsenaars--Macdonald commuting family:

1. **Simultaneous triangular eigenbases (`LinearMap.existsUnique_triangular_eigenvector`)**: given a basis `b : Module.Basis α K V` indexed by a finite partial order `α` and a family of pairwise commuting, upper-triangular linear endomorphisms `T r` whose joint eigenvalues `c r` separate `α`, there exists a unique simultaneous eigenbasis `P` unitriangularly expanding in `b`.
2. **Higher-order Macdonald $q$-difference operators**: coordinate-subset $q$-shifts `MvPolynomial.qShiftSubset`, cleared weights `RuijsenaarsMacdonald.clearedWeightR`, Vandermonde-cleared higher Macdonald operators `RuijsenaarsMacdonald.macdonaldClearedHigherOp`, antisymmetric Vandermonde division `RuijsenaarsMacdonald.exists_symmetric_mul_vandermondeProd_of_antisymmetric` over characteristic-zero fields, symmetric-polynomial restriction `RuijsenaarsMacdonald.macdonaldHigherSymmOp`, and higher Macdonald eigenvalues `RuijsenaarsMacdonald.macdonaldHigherEigenvalue`.

**Main declarations**

- `LinearMap.existsUnique_triangular_eigenvector`: existence and uniqueness of a simultaneous unitriangular eigenbasis for commuting upper-triangular operators with separating eigenvalues.
- `MvPolynomial.qShiftSubset`: coordinate-subset $q$-shift $R$-algebra endomorphism on `MvPolynomial σ R`, with monomial, homogeneity, renaming, and evaluation APIs.
- `RuijsenaarsMacdonald.clearedWeightR`, `RuijsenaarsMacdonald.macdonaldClearedHigherOp`: Vandermonde-cleared weights and higher-order Macdonald $q$-difference operators (`RuijsenaarsMacdonald.macdonaldClearedHigherOp_zero`, `RuijsenaarsMacdonald.macdonaldClearedHigherOp_one`, `RuijsenaarsMacdonald.macdonaldClearedHigherOp_gt`).
- `RuijsenaarsMacdonald.betaWeight`, `RuijsenaarsMacdonald.antisymmetric_eq_sum_alternant`, `RuijsenaarsMacdonald.exists_symmetric_mul_vandermondeProd_of_antisymmetric`, `RuijsenaarsMacdonald.macdonaldHigherSymmOp`, `RuijsenaarsMacdonald.macdonaldHigherEigenvalue`: antisymmetric Vandermonde division over characteristic-zero fields, restricted higher Macdonald operators on `TauCeti.symmetricHomogeneousSubmodule`, and higher Macdonald eigenvalues.

**Literature-linked results**

- *theorem, close match* — Triangular action on monomial symmetric functions, spectral eigenvalues, and unique eigenvector existence in Macdonald algebra. (47 declarations; Kirillov & Noumi 1998; Sahi 1999; Kuznetsov & Sklyanin 1996; Letzter & Stokman 2008)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Macdonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Sahi 1999](https://doi.org/10.2307/121102), *Nonsymmetric Koornwinder Polynomials and Duality*; [Kuznetsov & Sklyanin 1996](https://doi.org/10.1088/0305-4470/29/11/014), *Separation of variables for the Ruijsenaars model and a new integral representation for the Macdonald polynomials*; [Letzter & Stokman 2008](https://doi.org/10.1112/plms/pdm055), *Macdonald difference operators and Harish-Chandra series*; [Lamers, Pasquier & Serban 2022](https://doi.org/10.1007/s00220-022-04318-9), *Spin-Ruijsenaars, q-Deformed Haldane–Shastry and Macdonald Polynomials*


### Macdonald Operator Dominance Triangularity, Separation, and Generic Eigenbasis

`PaperLib.Analysis.RuijsenaarsMacdonald.MacdonaldEigenbasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/MacdonaldEigenbasis.lean) · 7 public theorems · 0 definitions · 1,030 lines

This module proves dominance upper-triangularity for the symmetric-restricted higher Macdonald operators `RuijsenaarsMacdonald.macdonaldHigherSymmOp`, complex and generic eigenvalue separation, the existence and uniqueness of generic monic Macdonald polynomials over $\mathrm{Frac}(\mathbb{Q}[X_0, X_1])$, and a concrete two-variable rational non-vacuity witness.

**Main declarations**

- `RuijsenaarsMacdonald.macdonaldHigherSymmOp_msymmBasis_sub_mem_span`: in the monomial symmetric basis `TauCeti.msymmBasis (Fin n) K d`, `RuijsenaarsMacdonald.macdonaldHigherSymmOp n r d q t` is upper triangular for dominance order with exact diagonal eigenvalue `RuijsenaarsMacdonald.macdonaldHigherEigenvalue`.
- `RuijsenaarsMacdonald.macdonaldHigherEigenvalue_injOn_complex_youngDiagram`, `RuijsenaarsMacdonald.macdonaldHigherEigenvalue_injOn_complex`: over $\mathbb{C}$ with $0 < \lVert q \rVert < 1$ and $0 < \lVert t \rVert < 1$, the higher eigenvalues separate distinct partitions of `d` with at most `n` parts.
- `RuijsenaarsMacdonald.macdonaldHigherEigenvalue_one_injOn_fractionRing_youngDiagram`, `RuijsenaarsMacdonald.macdonaldHigherEigenvalue_one_injOn_fractionRing`: over $\mathrm{Frac}(\mathbb{Q}[X_0, X_1])$ with $q = X_0$ and $t = X_1$, the first eigenvalue already separates distinct partitions with at most `n` parts.
- `RuijsenaarsMacdonald.existsUnique_macdonaldPoly_fractionRing`: existence and uniqueness of generic monic Macdonald polynomials over $\mathrm{Frac}(\mathbb{Q}[X_0, X_1])$.
- `RuijsenaarsMacdonald.macdonaldHigherSymmOp_fin_two_witness_rat`: concrete rational witness at $n = 2$, $d = 2$, $(q, t) = (1/2, 1/3)$ exhibiting a nonzero lower-dominance off-diagonal term.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of symmetric Macdonald polynomial eigenfunctions over the complex numbers and fraction rings. (7 declarations; Sahi 1999; Garsia & Haglund 2001; Kirillov & Noumi 1998; Mimachi & Noumi 1997)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Macdonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; [Sahi 1999](https://doi.org/10.2307/121102), *Nonsymmetric Koornwinder Polynomials and Duality*; [Garsia & Haglund 2001](https://doi.org/10.1073/pnas.071043398), *A positivity result in the theory of Macdonald polynomials*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Mimachi & Noumi 1997](https://doi.org/10.2748/tmj/1178225058), *An integral representation of eigenfunctions for Macdonald's q-difference operators*; [Letzter & Stokman 2008](https://doi.org/10.1112/plms/pdm055), *Macdonald difference operators and Harish-Chandra series*


### Macdonald One-Row Generating Polynomials, Wronski Recurrence, and Analytic Convergence

`PaperLib.Analysis.RuijsenaarsMacdonald.MacdonaldWronskiSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/MacdonaldWronskiSeries.lean) · 17 public theorems · 1 definitions · 596 lines

This module develops the one-row Macdonald generating polynomials `RuijsenaarsMacdonald.macdonaldHWeight` $$g_l(\xi; q, t) = \sum_{\nu_0 + \cdots + \nu_{n-1} = l} \left(\prod_{i=0}^{n-1} \frac{(t; q)_{\nu_i}}{(q; q)_{\nu_i}}\right) \xi_0^{\nu_0} \cdots \xi_{n-1}^{\nu_{n-1}},$$ their formal power-series product expansion, their Wronski $q$-difference recurrence with the elementary symmetric polynomials, the formal functional equation $E(\xi; u) G(\xi; u) = E(\xi; t u) G(\xi; q u)$ in $K[[u]]$, and complex analytic convergence of both Cauchy's $q$-binomial series and the one-row generating series on open discs over $\mathbb{C}$.

**Main declarations**

- `RuijsenaarsMacdonald.macdonaldHWeight`: the degree-$l$ one-row generating symmetric polynomial $g_l(\xi; q, t)$ in `MvPolynomial (Fin n) K`, with `RuijsenaarsMacdonald.macdonaldHWeight_def`, `RuijsenaarsMacdonald.macdonaldHWeight_zero`, `RuijsenaarsMacdonald.isSymmetric_macdonaldHWeight`, `RuijsenaarsMacdonald.isHomogeneous_macdonaldHWeight`, `RuijsenaarsMacdonald.macdonaldHWeight_one_right_of_pos`, and `RuijsenaarsMacdonald.macdonaldHWeight_self_eq_hsymm`.
- `RuijsenaarsMacdonald.macdonaldHWeight_powerSeries_eq_prod`, `RuijsenaarsMacdonald.macdonaldHWeight_eval_powerSeries_eq_prod`: universal and evaluated product expansions in power series.
- `RuijsenaarsMacdonald.sum_esymm_mul_macdonaldHWeight_wronski`: Wronski $q$-difference recurrence $\sum_{r=0}^l (-1)^r (1 - t^r q^{l - r}) e_r(X) g_{l - r}(X; q, t) = 0$.
- `RuijsenaarsMacdonald.macdonaldHWeight_eval_powerSeries_qdiff`: formal power-series $q$-difference equation $E(\xi; u) G(\xi; u) = E(\xi; t u) G(\xi; q u)$.
- `RuijsenaarsMacdonald.hasSum_qBinomialSeries_evalAt`: Cauchy's analytic $q$-binomial theorem on $\mathbb{C}$.
- `RuijsenaarsMacdonald.hasSum_eval_macdonaldHWeight_mul_pow`, `RuijsenaarsMacdonald.summable_eval_macdonaldHWeight_mul_pow`, `RuijsenaarsMacdonald.tsum_eval_macdonaldHWeight_mul_pow`: analytic convergence and infinite-product formula for the one-row generating series on $\mathbb{C}$.
- `RuijsenaarsMacdonald.sum_esymm_mul_macdonaldHWeight_wronski_one_fin_two_rat`: concrete rational witness at $l = 1$, $n = 2$.

**Literature-linked results**

- *theorem, close match* — Wronski generating-series identities, symmetry, homogeneity, and specialization properties of Macdonald h-weights. (17 declarations; Kajihara & Noumi 2003; Kirillov & Noumi 1998; Garsia & Haglund 2001; Mimachi & Noumi 1997)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kajihara & Noumi 2003](https://doi.org/10.1016/s0019-3577(03)90054-1), *Multiple elliptic hypergeometric series. An approach from the Cauchy determinant*; [Kirillov & Noumi 1998](https://doi.org/10.1215/s0012-7094-98-09301-2), *Affine Hecke algebras and raising operators for Macdonald polynomials*; [Garsia & Haglund 2001](https://doi.org/10.1073/pnas.071043398), *A positivity result in the theory of Macdonald polynomials*; [Mimachi & Noumi 1997](https://doi.org/10.2748/tmj/1178225058), *An integral representation of eigenfunctions for Macdonald's q-difference operators*


### Commutativity of Ruijsenaars Difference Operators

`PaperLib.Analysis.RuijsenaarsMacdonald.RuijsenaarsCommutativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/RuijsenaarsCommutativity.lean) · 4 public theorems · 0 definitions · 900 lines

This module establishes the trigonometric (`RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_sin`) and rational (`RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_id`) Ruijsenaars commutativity identities, combines them with the elliptic identity `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_jacobiOddTheta` and `Complex.IsHirotaEntire.classification` to obtain the general theorem `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg` for every nonzero entire solution of Hirota's three-term addition equation, and deduces the multiplicative trigonometric identity `RuijsenaarsMacdonald.ruijsenaarsCommSum_trig`.

**Main declarations**

- `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_sin`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_id`: trigonometric and rational Ruijsenaars commutativity identities.
- `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg`: general commutativity identity for an arbitrary `Complex.IsHirotaEntire` function.
- `RuijsenaarsMacdonald.ruijsenaarsCommSum_trig`: multiplicative trigonometric commutativity identity in variables $z_1, \dots, z_m$ and parameters $q, t \in \mathbb{C}^\times$.

**Literature-linked results**

- *theorem, close match* — Vanishing of the Ruijsenaars commutator sum in rational, trigonometric, and general theta-function specializations. (4 declarations; Ruijsenaars 1987; Hasegawa 1997; Komori & Hikami 1997; Komori 2009)

**Sources**: [Macdonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*; [Hasegawa 1997](https://doi.org/10.1007/s002200050137), *Ruijsenaars' Commuting Difference Operators as Commuting Transfer Matrices*; [Komori & Hikami 1997](https://doi.org/10.1088/0305-4470/30/12/021), *Quantum integrability of the generalized elliptic Ruijsenaars models*; [Komori 2009](https://doi.org/10.3842/sigma.2009.054), *Kernel Functions for Difference Operators of Ruijsenaars Type and Their Applications*


### Elliptic Ruijsenaars Commutativity Identity

`PaperLib.Analysis.RuijsenaarsMacdonald.RuijsenaarsElliptic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/RuijsenaarsElliptic.lean) · 1 public theorems · 0 definitions · 478 lines

This module proves the scalar Ruijsenaars commutativity identity for the classical odd Jacobi theta function `UpperHalfPlane.jacobiOddTheta` (`RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_jacobiOddTheta`). On the open dense locus of generic tuples (`RuijsenaarsMacdonald.GoodTuple`), strong induction on `m` reduces the difference between the `(\kappa, \delta)` and `(-\kappa, -\delta)` sums to a doubly periodic entire function in the first variable via `RuijsenaarsMacdonald.exists_entire_periodic_commDiff`, which is constant by compactness of the period torus and Liouville's theorem; coordinatewise perturbation through `GoodX`-safe values bridges to the arithmetic progression $x_k = k \kappa$, where only a single interval term survives on each side and the two terms match via index reversal.

**Main declarations**

- `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_jacobiOddTheta`: invariance of `RuijsenaarsMacdonald.ruijsenaarsCommSum τ.jacobiOddTheta p x κ δ` under `(κ, δ) ↦ (-κ, -δ)`.

**Literature-linked results**

- *theorem, close match* — Exact commutativity of elliptic Ruijsenaars difference operators for Jacobi odd theta functions. (1 declaration; Ruijsenaars 1987; Komori & Hikami 1997; Komori 2009; Hasegawa 1997)

**Sources**: [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Lawden 1989](https://doi.org/10.1007/978-1-4757-3980-0), *Elliptic Functions and Applications*; [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*; [Komori & Hikami 1997](https://doi.org/10.1088/0305-4470/30/12/021), *Quantum integrability of the generalized elliptic Ruijsenaars models*; [Komori 2009](https://doi.org/10.3842/sigma.2009.054), *Kernel Functions for Difference Operators of Ruijsenaars Type and Their Applications*; [Hasegawa 1997](https://doi.org/10.1007/s002200050137), *Ruijsenaars' Commuting Difference Operators as Commuting Transfer Matrices*


### Ruijsenaars Commutativity Sum: Gauge Covariance and Removable Singularity Infrastructure

`PaperLib.Analysis.RuijsenaarsMacdonald.RuijsenaarsSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/RuijsenaarsSum.lean) · 21 public theorems · 6 definitions · 1,258 lines

This module defines the scalar Ruijsenaars commutativity sum `RuijsenaarsMacdonald.ruijsenaarsCommSum`, proves its base-case identities and exponential-quadratic Hirota gauge covariance, and builds the shared analytic removable-singularity and open-dense continuity-extension infrastructure used in `PaperLib.Analysis.RuijsenaarsMacdonald.RuijsenaarsElliptic` and `PaperLib.Analysis.RuijsenaarsMacdonald.RuijsenaarsCommutativity`.

**Main declarations**

- `RuijsenaarsMacdonald.ruijsenaarsCommSum`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_def`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_zero`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_gt`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_card`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_const_mul_exp_sq_comp_mul`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_comp_equiv`: definition, base cases, permutation invariance, and exponential-quadratic gauge covariance of the Ruijsenaars commutativity sum.
- `RuijsenaarsMacdonald.commRatio`, `RuijsenaarsMacdonald.GoodX`, `RuijsenaarsMacdonald.embedPair`, `RuijsenaarsMacdonald.exists_entire_periodic_commDiff`: ratio form, generic node separation predicate, pair embedding, and removable-singularity entire periodic extension of the commutativity difference in the first variable.
- `RuijsenaarsMacdonald.isOpen_dense_ne_zero_affine`, `RuijsenaarsMacdonald.isOpen_dense_biInter`, `RuijsenaarsMacdonald.GoodKD`, `RuijsenaarsMacdonald.GoodTuple`, `RuijsenaarsMacdonald.isOpen_dense_goodTuple`, `RuijsenaarsMacdonald.ruijsenaarsCommSum_eq_neg_of_dense_goodTuple`: open-dense nonvanishing loci and continuity extension from generic tuples.

**Literature-linked results**

- *theorem, close match* — Gauge-invariance, cardinality reductions, and algebraic transformations of Ruijsenaars commutator sums. (21 declarations; Ruijsenaars 1987; Kajihara & Noumi 2003; Warnaar 2002; Spiridonov 2008)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Ruijsenaars 1987](https://doi.org/10.1007/bf01207363), *Complete integrability of relativistic Calogero-Moser systems and elliptic function identities*; [Kajihara & Noumi 2003](https://doi.org/10.1016/s0019-3577(03)90054-1), *Multiple elliptic hypergeometric series. An approach from the Cauchy determinant*; [Warnaar 2002](https://doi.org/10.1007/s00365-002-0501-6), *Summation and transformation formulas for elliptic hypergeometric series*; [Spiridonov 2008](https://doi.org/10.1070/rm2008v063n03abeh004533), *Essays on the theory of elliptic hypergeometric functions*


### Theta Quasi-Periodic Zero-Counting and Shifted Theta Factorials

`PaperLib.Analysis.RuijsenaarsMacdonald.ThetaVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/RuijsenaarsMacdonald/ThetaVanishing.lean) · 8 public theorems · 1 definitions · 578 lines

This module proves the theta quasi-periodic zero-counting theorem (`UpperHalfPlane.eq_zero_of_quasiPeriodic_of_vanishes`) and develops the $\delta$-shifted theta factorial `RuijsenaarsMacdonald.thetaShiftFac` used in the Kajihara--Noumi multiple elliptic hypergeometric duality theorem.

**Main declarations**

- `UpperHalfPlane.eq_zero_of_quasiPeriodic_of_vanishes`: an entire function satisfying $F(z + 1) = \varepsilon F(z)$ ($\varepsilon^2 = 1$) and $F(z + \tau) = c_0 e^{-2\pi i d z} F(z)$ ($c_0 \ne 0$) that vanishes at $d + 1$ points pairwise inequivalent modulo $\mathbb{Z}\tau + \mathbb{Z}$ vanishes identically on $\mathbb{C}$.
- `UpperHalfPlane.exists_quasiPeriodic_vanishes_on_fin_ne_zero`: sharpness witness showing that $d$ zeros do not force vanishing when $\tau = i$ and $d = 1$.
- `RuijsenaarsMacdonald.thetaShiftFac`: the $\delta$-shifted theta factorial $[z]_k = \prod_{m=0}^{k-1} f(z + m\delta)$, with `thetaShiftFac_def`, `thetaShiftFac_zero`, `thetaShiftFac_one`, `thetaShiftFac_succ`, `thetaShiftFac_succ'`, and `thetaShiftFac_ne_zero_iff`.

**Literature-linked results**

- *theorem, close match* — Argument-principle vanishing theorem proving identically zero quasi-periodic entire functions with excess zeros. (8 declarations; Liu 2006; Liu 2004; Rosengren & Schlosser 2006; Rains 2007)

**Sources**: [Akhiezer 1990](https://doi.org/10.1090/mmono/079), *Elements of the Theory of Elliptic Functions*; [Weil 1976](https://doi.org/10.1007/978-3-642-66209-6), *Elliptic Functions according to Eisenstein and Kronecker*; [Lawden 1989](https://doi.org/10.1007/978-1-4757-3980-0), *Elliptic Functions and Applications*; [Liu 2006](https://doi.org/10.1016/j.aim.2006.10.005), *An addition formula for the Jacobian theta function and its applications*; [Liu 2004](https://doi.org/10.1016/j.aim.2004.07.006), *A three-term theta function identity and its applications*; [Rosengren & Schlosser 2006](https://doi.org/10.1112/s0010437x0600203x), *Elliptic determinant evaluations and the Macdonald identities for affine root systems*; [Rains 2007](https://doi.org/10.1007/s11139-007-9055-3), *Limits of elliptic hypergeometric integrals*


