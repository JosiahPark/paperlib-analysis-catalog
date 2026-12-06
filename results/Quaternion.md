# Quaternion

Area `PaperLib.Analysis.Quaternion` of DeepMind's PaperLib: 15 modules, 760 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AxialSphere` | 95 | Imaginary Unit $2$-Sphere, Complex Slice Embeddings, and Axial $2$-Spheres |
| `CrouzeixProblem` | 21 | Left Quaternionic Polynomial Calculus and the Quaternionic Crouzeix Problem |
| `Fredholm` | 43 | Fredholm, Weyl, and Browder Theory for Bounded Quaternionic Operators |
| `HilbertModule` | 107 | Quaternionic Hilbert Modules, Right-Linear Operators, and Real Hilbert Extensions |
| `NumericalRadius` | 47 | Quaternionic Numerical Range, Numerical Radius, and Kittaneh Inequalities |
| `RieszProjection` | 35 | Quaternionic Riesz Sphere Projections and Spectral Decomposition |
| `SSpectrum` | 84 | Quaternionic Quadratic $S$-Pencils, $S$-Spectrum, and $S$-Resolvent Equations |
| `SliceComplexification` | 52 | Complex Sliceification of Right Quaternionic Banach Spaces |
| `SliceRegular/Basic` | 66 | Cullen Left Slice Derivatives, Slice Regularity, and Power-Series Closure |
| `SliceRegular/CoefficientBounds` | 28 | Quaternionic Schwarz, Wiener, and Carathéodory Bounds and Extremal Families |
| `SliceRegular/Extension` | 13 | Gentili--Struppa Extension Lemma for Quaternionic Slice-Regular Functions |
| `SliceRegular/PowerSeries` | 72 | Global Slice Derivatives and Power-Series Expansions |
| `SliceRegular/Representation` | 24 | Gentili--Struppa Splitting Lemma, Slice Liouville Theorem, and Representation Formula |
| `SliceRegular/StarProduct` | 50 | Slice $\ast$-Product, Regular Conjugation, Symmetrization, and $\ast$-Inverses |
| `SliceRegular/Starlike` | 23 | Slice Starlike, Slice Convex, and Slice Close-to-Convex Functions |

### Imaginary Unit $2$-Sphere, Complex Slice Embeddings, and Axial $2$-Spheres

`PaperLib.Analysis.Quaternion.AxialSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/AxialSphere.lean) · 95 public theorems · 8 definitions · 1,013 lines

This module develops the geometric and algebraic slice decomposition of the real quaternions $\mathbb{H}$ underlying quaternionic slice analysis and the theory of the $S$-spectrum:

1. **Unit imaginary $2$-sphere (`Quaternion.imaginaryUnitSphere`)**: $\mathbb{S} = \{I \in \mathbb{H} \mid \mathrm{Re}(I) = 0 \text{ and } \|I\| = 1\}$, its algebraic characterization $I \in \mathbb{S} \iff I^2 = -1$, conjugation and inversion formulas, standard imaginary units, and compactness.
2. **Complex slice embeddings (`Quaternion.sliceEmbed`)**: For $I \in \mathbb{H}$, the $\mathbb{R}$-linear map $\iota_I(x + i y) = x + y I$ bundled as a continuous $\mathbb{R}$-linear map (`Quaternion.sliceEmbedCLM`), and for $I \in \mathbb{S}$ as an $\mathbb{R}$-linear isometry (`Quaternion.sliceLinearIsometry`) and unital $*$-algebra homomorphism (`Quaternion.sliceStarAlgHom`).
3. **Orthogonal slice frames, book decomposition, and unit-quaternion conjugacy**: Orthogonal frames $(1, I, J, I J)$ for $I, J \in \mathbb{S}$ with $\langle I, J \rangle = 0$, the splitting isomorphism $\mathbb{C} \times \mathbb{C} \simeq_L \mathbb{H}$ (`Quaternion.sliceSplitCLE`), the open-book decomposition $\mathbb{H} = \bigcup_{I \in \mathbb{S}} \iota_I(\mathbb{C})$, and transitive conjugation by unit-norm quaternions.
4. **Axial $2$-spheres (`Quaternion.sAxialSphere`) and axial symmetry (`Quaternion.IsAxiallySymmetric`)**: $[p] = \{q \in \mathbb{H} \mid \mathrm{Re}(q) = \mathrm{Re}(p) \text{ and } \|q\| = \|p\|\}$, slice parameterizations, Ostrowski's unit-conjugacy characterization, compactness, and closure properties of axially symmetric sets.

**Main declarations**

- `Quaternion.imaginaryUnitSphere`: the $2$-sphere $\mathbb{S} \subseteq \mathbb{H}$ of imaginary units.
- `Quaternion.sliceEmbed`, `Quaternion.sliceEmbedCLM`, `Quaternion.sliceLinearIsometry`, `Quaternion.sliceStarAlgHom`: complex slice embeddings $\mathbb{C} \to \mathbb{H}$.
- `Quaternion.sliceSplitCLE`: orthogonal splitting equivalence $(\mathbb{C} \times \mathbb{C}) \simeq_L[\mathbb{R}] \mathbb{H}$ along $I, J \in \mathbb{S}$.
- `Quaternion.sAxialSphere`: axial $2$-sphere $[p] \subseteq \mathbb{H}$ through $p$.
- `Quaternion.mem_sAxialSphere_iff_exists_norm_one_conj`: Ostrowski's theorem characterizing $[p]$ as the conjugacy orbit of $p$ under unit-norm quaternions.
- `Quaternion.IsAxiallySymmetric`: axial symmetry predicate for subsets of $\mathbb{H}$.

**Literature-linked results**

- *theorem, close match* — Characterization of the imaginary unit sphere via I^2 = -1, slice algebra homomorphisms, and real-orthogonal splitting of H. (95 declarations; Gentili, Stoppato & Struppa 2013; Gentili & Struppa 2007; Colombo, Sabadini & Struppa 2011)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*


### Left Quaternionic Polynomial Calculus and the Quaternionic Crouzeix Problem

`PaperLib.Analysis.Quaternion.CrouzeixProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/CrouzeixProblem.lean) · 21 public theorems · 4 definitions · 307 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines left-coefficient polynomial evaluation `Matrix.quatPolyEval` on quaternionic matrices, the uniform supremum norm `Matrix.quatUniformNormOn` on subsets of `ℍ`, compactness of finite-dimensional quaternionic matrix numerical ranges (`Matrix.isCompact_quatNumericalRange`), and the canonical open-problem predicates `Matrix.QuaternionicCrouzeixProblem` and `Matrix.QuaternionicCrouzeixConjectureFour` posed by K. Mahesh Krishna (2026), together with unconditional base-case and constant-lower-bound theorems.

**Main declarations**

- `Matrix.quatPolyEval`: left-coefficient evaluation `p.eval₂ (Matrix.scalar n) A = ∑ c_k A^k` of a quaternionic polynomial `p : Polynomial ℍ` at `A : Matrix n n ℍ`.
- `Matrix.quatUniformNormOn`: supremum norm `sup_{z ∈ S} ‖f z‖` of `f : ℍ → ℍ` over `S : Set ℍ`.
- `Matrix.isCompact_quatNumericalRange`: compactness of `A.quatNumericalRange` for every `A : Matrix n n ℍ` on a finite index type `n`.
- `Matrix.QuaternionicCrouzeixProblem`, `Matrix.QuaternionicCrouzeixConjectureFour`: open problem asking for a dimension-free constant `R ≥ 0` (and specifically `R = 4`) bounding `(A.quatPolyEval p).quatOpNorm` by `R` times the uniform norm of `z ↦ p.eval z` on `A.quatNumericalRange`.
- `Matrix.quaternionicCrouzeixProblem_of_four`, `Matrix.quatOpNorm_quatPolyEval_le_of_d_eq_zero`, `Matrix.quatOpNorm_quatPolyEval_le_of_d_eq_one`, `Matrix.quatOpNorm_quatPolyEval_le_four_mul_of_d_eq_one`, `Matrix.one_le_of_quaternionicCrouzeixBound`: implication from `R = 4`, unconditional proofs in dimensions `d = 0` and `d = 1`, and the universal lower bound `1 ≤ R` for any admissible Crouzeix constant `R`.

**Literature-linked results**

- *conjecture, exact match* — Open problem asking for a dimension-free constant R bounding the quaternionic operator norm of p(A) by R times the uniform norm of p on the quaternionic numerical range of A. (1 declaration; Crouzeix 2006; Kittaneh 2005; Zhang 1997)
- *conjecture, exact match* — Open conjecture asserting that the uniform quaternionic Crouzeix polynomial inequality holds across all dimensions with universal constant R = 4. (1 declaration; Crouzeix 2006; Kittaneh 2005; Zhang 1997)
- *theorem, close match* — Compactness of finite-dimensional quaternionic matrix numerical ranges, unconditional R=1 and R=4 proofs in dimensions d=0 and d=1, and universal lower bound of at least 1 on R. (21 declarations; Crouzeix 2006; Kittaneh 2005; Zhang 1997)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*; [Crouzeix 2006](https://doi.org/10.1016/j.jfa.2006.10.013), *Numerical range and functional calculus in Hilbert space*; [Kittaneh 2005](https://doi.org/10.4064/sm168-1-5), *Numerical radius inequalities for Hilbert space operators*


### Fredholm, Weyl, and Browder Theory for Bounded Quaternionic Operators

`PaperLib.Analysis.Quaternion.Fredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/Fredholm.lean) · 43 public theorems · 1 definitions · 739 lines

This module develops bounded Fredholm, Weyl, and Browder theory for right $\mathbb{H}$-linear operators `B : V →L[ℍᵐᵒᵖ] V` on a right quaternionic Banach space $V$ by transferring the real and complex Banach-space Fredholm theory from `PaperLib.Analysis.Fredholm.EssentialSpectrum` and `TauCeti.Analysis.Fredholm` across two canonical bridges:

1. **Realification bridge** (`B.restrictScalars ℝ : V →L[ℝ] V`, using `Module.finrank ℝ ℍᵐᵒᵖ = 4`):
- `Quaternion.isFredholmLinearMap_iff_isFredholm_restrictScalars`,
- `Quaternion.index_restrictScalars_quaternion`: $\mathrm{ind}(B|_{\mathbb{R}}) = 4\,\mathrm{ind}(B)$,
- `Quaternion.isWeylLinearMap_iff_isWeyl_restrictScalars`,
- `Quaternion.ascent_restrictScalars`, `Quaternion.descent_restrictScalars`,
- `Quaternion.isBrowderLinearMap_iff_isBrowder_restrictScalars`,
- `Quaternion.hasFiniteRange_iff_restrictScalars`.
2. **Slice complexification bridge** (`Quaternion.SliceComplex.liftCLM I B`, using `Module.finrank ℝ ℂ = 2`):
- `Quaternion.isFredholm_liftCLM_iff`, `Quaternion.index_liftCLM`,
- `Quaternion.isWeyl_liftCLM_iff`, `Quaternion.isBrowder_liftCLM_iff`,
- `Quaternion.isCompactOperator_liftCLM_iff`, `Quaternion.hasFiniteRange_liftCLM_iff`.
3. **Quaternionic Fredholm, Weyl, and Browder theorems** (covering Riesz splittings, compact perturbations, operator hierarchies, and commuting compact stability):
- Riesz direct-sum splitting `isTopCompl_range_ker_pow_of_isBrowderLinearMap`;
- finite-rank compactness, closed range, compact-perturbation stability of Fredholmness and index, multiplicativity of Fredholmness and index, and power formulas;
- the inclusion chain $\mathcal{G}(V) \subset \mathfrak{Br}(V) \subset \mathcal{W}(V) \subset \mathcal{F}(V)$;
- commuting compact perturbation stability of `IsBrowderLinearMap` (Kumari–Dharmarha, 2024).

**Main declarations**

- `Quaternion.finrank_real_quaternionOpposite`: `Module.finrank ℝ ℍᵐᵒᵖ = 4`.
- `Quaternion.isFredholmLinearMap_iff_isFredholm_restrictScalars`, `Quaternion.isWeylLinearMap_iff_isWeyl_restrictScalars`, `Quaternion.isBrowderLinearMap_iff_isBrowder_restrictScalars`: realification equivalences.
- `Quaternion.isFredholm_liftCLM_iff`, `Quaternion.isWeyl_liftCLM_iff`, `Quaternion.isBrowder_liftCLM_iff`: slice complexification equivalences.
- `Quaternion.isTopCompl_range_ker_pow_of_isBrowderLinearMap`: topological Riesz splitting.
- `Quaternion.isCompactOperator_of_hasFiniteRange_clm`, `Quaternion.isClosed_range_of_isFredholmLinearMap`, `Quaternion.isFredholmLinearMap_add_of_isCompactOperator`, `Quaternion.index_add_of_isCompactOperator`, `Quaternion.isFredholmLinearMap_mul`, `Quaternion.index_mul_clm`, `Quaternion.isFredholmLinearMap_pow`, `Quaternion.index_pow_clm`: Fredholm closure and index formulas.
- `Quaternion.isBrowderLinearMap_of_isUnit`, `Quaternion.isWeylLinearMap_of_isBrowderLinearMap`, `Quaternion.isFredholmLinearMap_of_isWeylLinearMap`: invertible–Browder–Weyl–Fredholm hierarchy.
- `Quaternion.isBrowderLinearMap_add_of_isCompactOperator_of_commute`, `Quaternion.isBrowderLinearMap_add_iff_of_isCompactOperator_of_commute`: commuting compact perturbation stability of the quaternionic Browder property.

**Literature-linked results**

- *theorem, close match* — Dimension-scaling identities linking real-restricted and quaternionic kernels/cokernels, Fredholm index formulas, and perturbation invariance. (43 declarations; Muraleetharan & Thirulogasanthar 2018; Abramovich & Aliprantis 2002; Colombo, Gantner & Kimsey 2018)

**Sources**: [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Muraleetharan & Thirulogasanthar 2018](https://doi.org/10.1063/1.5040017), *Fredholm operators and essential S-spectrum in the quaternionic setting*; [Abramovich & Aliprantis 2002](https://doi.org/10.1090/gsm/050), *An Invitation to Operator Theory*; [Colombo, Gantner & Kimsey 2018](https://doi.org/10.1007/978-3-030-03074-2), *Spectral Theory on the S-Spectrum for Quaternionic Operators*


### Quaternionic Hilbert Modules, Right-Linear Operators, and Real Hilbert Extensions

`PaperLib.Analysis.Quaternion.HilbertModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/HilbertModule.lean) · 107 public theorems · 7 definitions · 1,132 lines

This module develops the operator-theoretic framework for right quaternionic Hilbert spaces (real inner product spaces carrying an isometric right `ℍ`-module structure compatible with real scalars), bounded right `ℍ`-linear operators, the canonical matrix-to-operator embedding on `PiLp 2 (fun _ : ι ↦ ℍ)`, and the quaternionic extension `Quaternion.Extension X` of a real Hilbert space `X`.

**Main declarations**

- `Quaternion.hermitianInner`: the `ℍ`-valued Hermitian inner product recovered from the real inner product via `1, i, j, k` right-shifts, together with sesquilinearity, conjugate symmetry, Cauchy--Schwarz (`Quaternion.norm_hermitianInner_le`), and coordinate specialization on `PiLp 2` (`Quaternion.hermitianInner_piLp_eq`).
- `ContinuousLinearMap.IsQuatRightLinear`: predicate for bounded real-linear endomorphisms commuting with right multiplication by quaternions, closed under algebra operations and the Hilbert-space adjoint (`ContinuousLinearMap.IsQuatRightLinear.adjoint`).
- `Matrix.toQuatCLM`: canonical right-`ℍ`-linear operator action of `Matrix ι ι ℍ` on `PiLp 2 (fun _ : ι ↦ ℍ)`, preserving algebra structure and mapping conjugate transpose to the Hilbert-space adjoint (`Matrix.adjoint_toQuatCLM`).
- `Quaternion.Extension`: four-component quaternionic extension `X ⊕ X i ⊕ X j ⊕ X k` of a real Hilbert space `X`, equipped with its induced real Hilbert structure and isometric `(ℍ, ℍᵐᵒᵖ)`- bimodule structure.
- `Quaternion.leftMulCLM`, `Quaternion.Extension.adjoint_leftMulCLM`, and `ContinuousLinearMap.quatExtend`: bounded left-multiplication operators by quaternions and norm-preserving right-`ℍ`-linear extensions of real Hilbert-space operators.

**Literature-linked results**

- *theorem, close match* — Sesquilinearity, Cauchy-Schwarz, isometric PiLp matrix realizations, and operator-norm preservation under quaternionic extension. (107 declarations; Viswanath 1971; Colombo, Sabadini & Struppa 2011; Zhang 1997)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Viswanath 1971](https://doi.org/10.2307/1995758), *Normal Operators on Quaternionic Hilbert Spaces*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Quaternionic Numerical Range, Numerical Radius, and Kittaneh Inequalities

`PaperLib.Analysis.Quaternion.NumericalRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/NumericalRadius.lean) · 47 public theorems · 6 definitions · 947 lines

Flags: 2 formalization caveats

This module defines the quaternionic numerical range `ContinuousLinearMap.quatNumericalRange` and numerical radius `ContinuousLinearMap.quatNumericalRadius` for bounded operators on right `ℍ`-Hilbert spaces, proves the self-adjoint and skew-adjoint operator-norm identities, establishes Halmos's `1 / 2` equivalence and the sharp quaternionic Kittaneh inequalities via Cartesian orthogonality in `ℍ`, transfers the theory to quaternionic matrices `Matrix n n ℍ` with operator norm `Matrix.quatOpNorm`, and constructs explicit Toeplitz--Hausdorff non-convexity and Kittaneh sharpness witnesses.

**Main declarations**

- `ContinuousLinearMap.quatNumericalRange`, `ContinuousLinearMap.quatNumericalRadius`: the unit-sphere Hermitian Rayleigh image in `ℍ` and its supremum norm.
- `ContinuousLinearMap.quatNumericalRadius_eq_opNorm_of_isSelfAdjoint`, `ContinuousLinearMap.quatNumericalRadius_eq_opNorm_of_adjoint_eq_neg`: exact equality `T.quatNumericalRadius = ‖T‖` for self-adjoint operators and right `ℍ`-linear skew-adjoint operators.
- `ContinuousLinearMap.half_opNorm_le_quatNumericalRadius`, `ContinuousLinearMap.quatNumericalRadius_eq_zero_iff`: Halmos's `1 / 2` lower bound and faithfulness of the quaternionic numerical radius on right `ℍ`-linear operators.
- `ContinuousLinearMap.half_sqrt_norm_adjoint_comp_add_le_quatNumericalRadius`, `ContinuousLinearMap.quatNumericalRadius_le_inv_sqrt_two_mul_sqrt_norm_adjoint_comp_add`, `ContinuousLinearMap.kittaneh_quatNumericalRadius_norm_chain`, `ContinuousLinearMap.inv_two_mul_sqrt_two_mul_sqrt_norm_adjoint_comp_add_le_quatNumericalRadius`: quaternionic Kittaneh two-sided inequalities bounding `T.quatNumericalRadius` in terms of `‖T† ∘L T + T ∘L T†‖`.
- `Matrix.quatNumericalRange`, `Matrix.quatNumericalRadius`, `Matrix.quatOpNorm`, `Matrix.quatAnticommutator`: matrix numerical range, numerical radius, induced `ℓ²` operator norm, anticommutator, and matrix Kittaneh bounds.
- `Matrix.not_convex_quatNumericalRange_diag_imI_fin_one`, `Matrix.not_convex_quatNumericalRange_fin_two`, `ContinuousLinearMap.not_convex_quatNumericalRange_fin_one`, `Matrix.exists_quatNumericalRadius_eq_kittaneh_upper_fin_two`: failure of Toeplitz--Hausdorff convexity over `ℍ` in dimensions `1` and `2`, and sharpness of the upper Kittaneh constant `1 / √2` on `Matrix (Fin 2) (Fin 2) ℍ`.

**Literature-linked results**

- *theorem, close match* — Two-to-one Halmos equivalence between numerical radius and operator norm together with quaternionic Kittaneh upper and lower norm inequalities. (47 declarations; Kittaneh 2005; Kittaneh 2003; Yamazaki 2007; Au-Yeung 1984)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Kittaneh 2005](https://doi.org/10.4064/sm168-1-5), *Numerical radius inequalities for Hilbert space operators*; [Kittaneh 2003](https://doi.org/10.4064/sm158-1-2), *A numerical radius inequality and an estimate for the numerical radius of the Frobenius companion matrix*; [Au-Yeung 1984](https://doi.org/10.1080/03081088408817611), *On the convexity of numerical range in quaternionic Hilbert spaces*; [Yamazaki 2007](https://doi.org/10.4064/sm178-1-5), *On upper and lower bounds of the numerical radius and an equality condition*


### Quaternionic Riesz Sphere Projections and Spectral Decomposition

`PaperLib.Analysis.Quaternion.RieszProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/RieszProjection.lean) · 35 public theorems · 5 definitions · 1,451 lines

Flags: 1 formalization caveat

For a bounded right $\mathbb{H}$-linear operator `A : V →L[ℍᵐᵒᵖ] V` on a right quaternionic Banach space $V$ and an isolated axial $2$-sphere $[q] \subseteq \sigma_S(A)$ (`Quaternion.IsIsolatedAxialSphere A q`), this module constructs the quaternionic Riesz spectral projection `Quaternion.rieszSphereProjection A q : V →L[ℍᵐᵒᵖ] V` by complexifying onto the canonical slice `SliceComplex stdI V`, forming the Dunford–Riesz projection `LinearPMap.rieszProjection` around $\{z_q, \bar{z}_q\}$, proving its symmetry under the orthogonal slice conjugation `SliceComplex.flipByConjJ`, and lifting it back to `V →L[ℍᵐᵒᵖ] V`.

**Main declarations**

- `Quaternion.IsIsolatedAxialSphere`: predicate for $[q]$ being an isolated axial $2$-sphere of $\sigma_S(A)$.
- `Quaternion.rieszSphereProjection`: the quaternionic Riesz projection $P_{[q]} \in \mathcal{B}(V)$.
- `Quaternion.restrictCLM`: restriction of a bounded right $\mathbb{H}$-linear operator to a closed invariant submodule.
- `Quaternion.sSpectrum_eq_union_of_isIdempotentElem_commute`: spectral splitting along commuting idempotents.
- `Quaternion.isUnit_sQuadraticPencil_add_rieszSphereProjection`: invertibility after Riesz perturbation.
- `Quaternion.hasFiniteRange_rieszSphereProjection_iff_isWeylLinearMap`: finite-rank/Weyl equivalence.

**Literature-linked results**

- *theorem, close match* — Idempotence, commutation with bounded right-linear operators, and direct-sum S-spectral decomposition for quaternionic Riesz projections. (35 declarations; Colombo, Gantner & Kimsey 2018; Colombo, Sabadini & Struppa 2011; Alpay, Colombo, Qian & Sabadini 2016)

**Sources**: [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Colombo, Gantner & Kimsey 2018](https://doi.org/10.1007/978-3-030-03074-2), *Spectral Theory on the S-Spectrum for Quaternionic Operators*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*; [Alpay, Colombo, Qian & Sabadini 2016](https://doi.org/10.1016/j.jfa.2016.06.009), *The H-infinity functional calculus based on the S-spectrum for quaternionic operators and for n-tuples of noncommuting operators*


### Quaternionic Quadratic $S$-Pencils, $S$-Spectrum, and $S$-Resolvent Equations

`PaperLib.Analysis.Quaternion.SSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SSpectrum.lean) · 84 public theorems · 8 definitions · 949 lines

Flags: 2 formalization caveats

This module develops the Colombo--Sabadini--Struppa theory of quadratic $S$-pencils, reciprocal $S$-pencils, the $S$-spectrum, left and right $S$-resolvent operators, and the Chebyshev--Neumann series on unital $\mathbb{R}$-algebras and complete normed $\mathbb{R}$-algebras:

1. **Quadratic and reciprocal $S$-pencils and $S$-spectrum**: $Q_r(A)$, $P_p(A)$, their inversion relation $Q_r(A) = \|r\|^2 P_{r^{-1}}(A)$ ($r \neq 0$), $\rho_S(A)$, and $\sigma_S(A)$.
2. **Axial symmetry, real spectral slice, and quaternionic scalars**: invariance along $[r]$ and under $\mathbb{R}$-algebra isomorphisms, $\sigma_S(A) \cap \mathbb{R} = \sigma_{\mathbb{R}}(A)$, $\sigma_S(c \cdot 1_B) = \{c\}$, and $\sigma_S(s) = [s]$ in $\mathbb{H}$ with $\sigma_S(\mathbf{i}) = \mathbb{S}$ and $\sigma_{\mathbb{R}}(\mathbf{i}) = \emptyset$.
3. **Left and right $S$-resolvents**: unique solutions $S_L^{-1}(r, A)$ and $S_R^{-1}(s, A)$ of the left and right $S$-resolvent equations and the mixed $S$-resolvent identity.
4. **Chebyshev--Neumann series and topology**: recurrence and growth bound for $c_n(p)$, $P_p(A)^{-1} = \sum_{n=0}^\infty c_n(p) A^n$ ($\|p\|\|A\| < 1$), openness of $\rho_S(A)$, and compactness of $\sigma_S(A)$.

**Main declarations**

- `Quaternion.sQuadraticPencil`, `Quaternion.sReciprocalPencil`: pencils $Q_r(A)$ and $P_p(A)$.
- `Quaternion.sResolventSet`, `Quaternion.sSpectrum`: $\rho_S(A)$ and $\sigma_S(A)$.
- `Quaternion.coe_real_mem_sSpectrum_iff`: real slice bridge $\sigma_S(A) \cap \mathbb{R} = \sigma_{\mathbb{R}}(A)$.
- `Quaternion.sSpectrum_quaternion`, `Quaternion.sSpectrum_imI`: $\sigma_S(s) = [s]$ and $\sigma_S(\mathbf{i}) = \mathbb{S}$ in $\mathbb{H}$.
- `Quaternion.sResolventLeft`, `Quaternion.sResolventRight`: $S_L^{-1}(r, A)$ and $S_R^{-1}(r, A)$.
- `Quaternion.existsUnique_left_sResolvent_equation`, `Quaternion.existsUnique_right_sResolvent_equation`, `Quaternion.sResolventRight_mul_sResolventLeft_sub_smul`: $S$-resolvent equations.
- `Quaternion.sChebyshevQuat`, `Quaternion.sChebyshevCoeff`, `Quaternion.ringInverse_sReciprocalPencil_eq_tsum`: Chebyshev--Neumann expansion of $P_p(A)^{-1}$.
- `Quaternion.isOpen_sResolventSet`, `Quaternion.isClosed_sSpectrum`, `Quaternion.isCompact_sSpectrum`: openness of $\rho_S(A)$ and compactness of $\sigma_S(A)$.

**Literature-linked results**

- *theorem, close match* — Compactness and nonemptiness of the S-spectrum, left/right S-resolvent equations, and Laurent series expansions on the S-resolvent set. (84 declarations; Colombo, Sabadini & Struppa 2011; Colombo, Gantner & Kimsey 2018; Alpay, Colombo, Qian & Sabadini 2016)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*; [Colombo, Gantner & Kimsey 2018](https://doi.org/10.1007/978-3-030-03074-2), *Spectral Theory on the S-Spectrum for Quaternionic Operators*; [Alpay, Colombo, Qian & Sabadini 2016](https://doi.org/10.1016/j.jfa.2016.06.009), *The H-infinity functional calculus based on the S-spectrum for quaternionic operators and for n-tuples of noncommuting operators*


### Complex Sliceification of Right Quaternionic Banach Spaces

`PaperLib.Analysis.Quaternion.SliceComplexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceComplexification.lean) · 52 public theorems · 10 definitions · 752 lines

For any imaginary unit $I \in \mathbb{S} \subseteq \mathbb{H}$, restricting the right $\mathbb{H}$-action of a right quaternionic Banach space $V$ along the slice embedding $\iota_I : \mathbb{C} \hookrightarrow \mathbb{H}$ equips a wrapper type `Quaternion.SliceComplex I V` with a canonical complex Banach space structure (`NormedSpace ℂ`, `CompleteSpace`), avoiding any typeclass diamond with `Module ℍᵐᵒᵖ V`.

**Main declarations**

- `Quaternion.SliceComplex`: complex slice wrapper over an imaginary unit $I \in \mathbb{S}$.
- `Quaternion.SliceComplex.equivR`: canonical real linear isometry `SliceComplex I V ≃ₗᵢ[ℝ] V`.
- `Quaternion.SliceComplex.liftCLM`, `Quaternion.SliceComplex.liftAlgHom`: slice complexification of bounded right quaternionic linear operators.
- `Quaternion.SliceComplex.conjJ`, `Quaternion.SliceComplex.exists_liftCLM_iff_commute_conjJ`: orthogonal slice conjugation $v \mapsto v \cdot J$ characterizing right $\mathbb{H}$-linearity.
- `Quaternion.isUnit_liftCLM_iff`, `Quaternion.liftCLM_sQuadraticPencil`, `Quaternion.mem_sSpectrum_sliceEmbed_iff`: spectral slice equivalence.
- `Quaternion.sSpectrum_eq_sSpectrum_restrictScalars`, `Quaternion.isOpen_sResolventSet_clm`, `Quaternion.isClosed_sSpectrum_clm`, `Quaternion.isCompact_sSpectrum_clm`, `Quaternion.sSpectrum_nonempty_clm`: topological and nonemptiness properties of $\sigma_S(A)$ on right quaternionic Banach spaces.

**Literature-linked results**

- *theorem, close match* — Isometric complexification functoriality, spectrum correspondence with real operators, and operator-lifting characterizations via conjJ commutation. (52 declarations; Colombo, Sabadini & Struppa 2011; Ghiloni & Perotti 2010; Colombo, Gantner & Kimsey 2018)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus*; [Ghiloni & Perotti 2010](https://doi.org/10.1016/j.aim.2010.08.015), *Slice regular functions on real alternative algebras*; [Colombo, Gantner & Kimsey 2018](https://doi.org/10.1007/978-3-030-03074-2), *Spectral Theory on the S-Spectrum for Quaternionic Operators*


### Cullen Left Slice Derivatives, Slice Regularity, and Power-Series Closure

`PaperLib.Analysis.Quaternion.SliceRegular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/Basic.lean) · 66 public theorems · 7 definitions · 755 lines

Flags: 1 formalization caveat

This module develops the foundational definitions and algebraic/analytic closure theory of Gentili and Struppa's Cullen-inspired quaternionic left slice-regular functions on top of `PaperLib.Analysis.Quaternion.AxialSphere`:

1. **Left slice derivatives, slice-regular functions, and slice domains**: Real Fréchet differentiability of $w \mapsto f(\iota_I(w))$ with derivative $h \mapsto \iota_I(h) b$ (`PaperLib.Quaternion.HasLeftSliceDerivAt`, `PaperLib.Quaternion.leftSliceDeriv`), slice preimages $U_I = \iota_I^{-1}(U)$ (`PaperLib.Quaternion.slicePreimage`), slice regularity (`PaperLib.Quaternion.IsLeftSliceRegularOn`), and slice domains (`PaperLib.Quaternion.IsSliceDomain`), requiring openness, connectedness, intersection with $\mathbb{R}$, and connectedness of every complex slice preimage $U_I$ for $I \in \mathbb{S}$.
2. **Cullen--Cauchy--Riemann equations, quotient limits, and power-series closure**: Equivalence between left slice differentiability, the Cullen--Cauchy--Riemann equation, and the punctured quotient limit $\iota_I(h)^{-1}(f(\iota_I(z + h)) - f(\iota_I(z))) \to b$; algebraic closure, monomials, polynomials, and convergent power series $\sum_{n=0}^\infty q^n a_n$ on $B_{\mathbb{H}}(0, R)$; and failure of slice differentiability for conjugation $q \mapsto \bar{q}$.

**Main declarations**

- `PaperLib.Quaternion.sliceRightMulCLM`, `PaperLib.Quaternion.HasLeftSliceDerivAt`, `PaperLib.Quaternion.leftSliceDeriv`: pointwise left slice derivative along $I \in \mathbb{H}$.
- `PaperLib.Quaternion.slicePreimage`, `PaperLib.Quaternion.IsLeftSliceRegularOn`, `PaperLib.Quaternion.IsSliceDomain`: slice preimages, left slice-regular functions, and slice domains.
- `PaperLib.Quaternion.hasLeftSliceDerivAt_iff_cullen_cauchy_riemann`, `PaperLib.Quaternion.hasLeftSliceDerivAt_iff_tendsto_inv_mul`: Cullen--Cauchy--Riemann and quotient-limit characterizations.
- `PaperLib.Quaternion.isLeftSliceRegularOn_tsum_pow_mul_const`: slice regularity of convergent right-coefficient quaternionic power series on open balls centered at $0$.

**Literature-linked results**

- *theorem, close match* — Uniqueness of Cullen slice derivatives, Cullen--Cauchy--Riemann and quotient-limit characterizations, slice domain witnesses, and algebraic and power-series closure. (66 declarations; Gentili & Struppa 2007; Gentili, Stoppato & Struppa 2013; Gentili & Struppa 2006)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili & Struppa 2006](https://doi.org/10.1016/j.crma.2006.03.015), *A new approach to Cullen-regular functions of a quaternionic variable*


### Quaternionic Schwarz, Wiener, and Carathéodory Bounds and Extremal Families

`PaperLib.Analysis.Quaternion.SliceRegular.CoefficientBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/CoefficientBounds.lean) · 28 public theorems · 3 definitions · 640 lines

Flags: 1 formalization caveat

Generalized quaternionic Schwarz lemma, quaternionic Wiener / Rocchetta--Gentili--Sarfatti coefficient bound, quaternionic Carathéodory coefficient bounds, and canonical slice-regular extremal families (`Quaternion.sliceMoebius`, `Quaternion.sliceGeometric`, `Quaternion.sliceKoebe`) on the open unit ball $B_{\mathbb{H}}(0, 1)$, proved under standard Lean axioms.

**Main declarations**

- `Quaternion.norm_le_pow_of_isLeftSliceRegularOn_ball`, `Quaternion.norm_le_pow_of_isLeftSliceRegularOn_ball_of_iteratedSliceDeriv`: generalized quaternionic Schwarz lemma for zeros of order $\ge n$ at $0$.
- `Quaternion.norm_sliceTaylorCoeff_le_one_sub_norm_sq`: quaternionic Wiener / Rocchetta--Gentili--Sarfatti bound $\|p_k\| \le 1 - \|f(0)\|^2$.
- `Quaternion.norm_sliceTaylorCoeff_le_two_mul_re_zero`, `Quaternion.norm_sliceTaylorCoeff_le_two_mul_one_sub_re_zero`: quaternionic Carathéodory coefficient bounds for $\mathrm{Re}(f) \ge 0$ and $\mathrm{Re}(f) \le 1$.
- `Quaternion.sliceMoebius`, `Quaternion.sliceGeometric`, `Quaternion.sliceKoebe`, `Quaternion.norm_sliceTaylorCoeff_sliceMoebius_one_eq`, `Quaternion.caratheodory_bound_sharpness_witness`: canonical extremal families and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Quaternionic Schwarz lemma, Wiener and Caratheodory Maclaurin coefficient inequalities, and sharp slice Mobius/Koebe extremal bounds. (28 declarations; Bisi & Stoppato 2012; Sabadini, Alpay, Bolotnikov & Colombo 2015; Gentili, Stoppato & Struppa 2013)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Bisi & Stoppato 2012](https://doi.org/10.1512/iumj.2012.61.5076), *The Schwarz-Pick lemma for slice regular functions*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Sabadini, Alpay, Bolotnikov & Colombo 2015](https://doi.org/10.1512/iumj.2015.64.5456), *Self-mappings of the quaternionic unit ball: multiplier properties, Schwarz-Pick inequality, and Nevanlinna--Pick interpolation problem*


### Gentili--Struppa Extension Lemma for Quaternionic Slice-Regular Functions

`PaperLib.Analysis.Quaternion.SliceRegular.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/Extension.lean) · 13 public theorems · 1 definitions · 333 lines

Flags: 1 formalization caveat

This module develops the Gentili--Struppa Extension Lemma on top of `PaperLib.Analysis.Quaternion.SliceRegular.Representation`, providing the canonical representation-formula extension operator `Quaternion.sliceExtend` from a single complex slice $\iota_I(\mathbb{C})$ to all of $\mathbb{H}$:

- **Canonical slice extension (`Quaternion.sliceExtend`)**: extends any slice datum $\varphi : \mathbb{C} \to \mathbb{H}$ along $I \in \mathbb{H}$ via the Gentili--Struppa formula $\mathrm{ext}_I(\varphi)(q) = \tfrac{1}{2}(\varphi(z) + \varphi(\bar{z})) + \tfrac{1}{2} I_q (I (\varphi(\bar{z}) - \varphi(z)))$, agreeing with $\varphi$ on $\iota_I(\mathbb{C})$ whenever $I \in \mathbb{S}$.
- **Extension Lemma**: any $\varphi : \mathbb{C} \to \mathbb{H}$ satisfying the Cullen--Cauchy--Riemann equation on $U_I$ (in particular, any orthogonal splitting $\iota_I \circ F + (\iota_I \circ G) J$ or single-slice holomorphic map $\iota_I \circ F$) extends via `Quaternion.sliceExtend` to a left slice-regular function on any axially symmetric domain $U$.
- **Norm bound and uniqueness**: the pointwise estimate $\|\mathrm{ext}_I(\varphi)(q)\| \le \|\varphi(z)\| + \|\varphi(\bar{z})\|$ gives the uniform factor-$2$ supremum bound on axially symmetric sets, and on axially symmetric slice domains the extension is the unique left slice-regular function extending $\varphi$ from $U_I$.

**Main declarations**

- `Quaternion.sliceExtend`: canonical Gentili--Struppa extension operator from a slice to $\mathbb{H}$.
- `Quaternion.sliceExtend_sliceEmbed`: $\mathrm{ext}_I(\varphi)(\iota_I(z)) = \varphi(z)$ for $I \in \mathbb{S}$.
- `Quaternion.isLeftSliceRegularOn_sliceExtend`, `Quaternion.isLeftSliceRegularOn_sliceExtend_split`, `Quaternion.isLeftSliceRegularOn_sliceExtend_sliceEmbed`: Gentili--Struppa Extension Lemma.
- `Quaternion.norm_sliceExtend_le_add`, `Quaternion.norm_sliceExtend_le`: norm estimates for slice extensions.
- `Quaternion.sliceExtend_eqOn_of_isLeftSliceRegularOn`: uniqueness of the slice-regular extension on axially symmetric slice domains.

**Literature-linked results**

- *theorem, close match* — Gentili-Struppa Extension Lemma proving left slice regularity, real-slice agreement, and uniqueness of slice extensions. (13 declarations; Colombo, Gentili, Sabadini & Struppa 2009; Gentili, Stoppato & Struppa 2013; Gentili & Struppa 2007)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Colombo, Gentili, Sabadini & Struppa 2009](https://doi.org/10.1016/j.aim.2009.06.015), *Extension results for slice regular functions of a quaternionic variable*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*


### Global Slice Derivatives and Power-Series Expansions

`PaperLib.Analysis.Quaternion.SliceRegular.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/PowerSeries.lean) · 72 public theorems · 4 definitions · 1,132 lines

Flags: 1 formalization caveat

Global slice derivatives (`Quaternion.sliceDeriv`, `Quaternion.iteratedSliceDeriv`), Maclaurin coefficients (`Quaternion.sliceTaylorCoeff`), convergent power-series expansions on balls, Cauchy-product and regular-conjugation coefficient formulas, and the slice quotient conjugation map (`Quaternion.sliceQuotientMap`) for left slice-regular functions on quaternionic domains, proved under standard Lean axioms.

**Main declarations**

- `Quaternion.sliceDeriv`, `Quaternion.iteratedSliceDeriv`, `Quaternion.sliceTaylorCoeff`: global slice derivatives, iterated derivatives, and Maclaurin coefficients.
- `Quaternion.hasSum_sliceTaylorCoeff`, `Quaternion.tsum_sliceTaylorCoeff_eq`, `Quaternion.summable_norm_sliceTaylorCoeff_mul_pow`, `Quaternion.sliceTaylorCoeff_tsum_pow_mul_const`, `Quaternion.eqOn_of_sliceTaylorCoeff_eq`, `Quaternion.sliceTaylorCoeff_sliceMul`, `Quaternion.sliceTaylorCoeff_regularConj`, `Quaternion.sliceTaylorCoeff_sliceSymmetrize`: ball power-series convergence, uniqueness, and slice-algebra coefficient formulas.
- `Quaternion.sliceQuotientMap`, `Quaternion.sliceInv_eq_inv_comp_sliceQuotientMap`, `Quaternion.sliceInv_sliceMul_eq_inv_mul_comp_sliceQuotientMap`, `Quaternion.sliceQuotientMap_regularConj_comp`, `Quaternion.sliceQuotientMap_comp_regularConj`: slice quotient representation and involution on axially symmetric slice domains.

**Literature-linked results**

- *theorem, close match* — Term-by-term slice differentiation and uniform convergence of quaternionic Maclaurin power series on centered balls. (72 declarations; Gentili & Struppa 2007; Gentili, Stoppato & Struppa 2013; Stoppato 2012; Colombo, Sabadini & Struppa 2016)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Stoppato 2012](https://doi.org/10.1016/j.aim.2012.05.023), *A new series expansion for slice regular functions*; [Colombo, Sabadini & Struppa 2016](https://doi.org/10.1007/978-3-319-49265-0), *Entire Slice Regular Functions*


### Gentili--Struppa Splitting Lemma, Slice Liouville Theorem, and Representation Formula

`PaperLib.Analysis.Quaternion.SliceRegular.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/Representation.lean) · 24 public theorems · 3 definitions · 625 lines

This module develops the structural theorems of quaternionic left slice-regular functions on top of `PaperLib.Analysis.Quaternion.SliceRegular.Basic`:

1. **Gentili--Struppa Splitting Lemma and Slice Liouville Theorem**: Orthogonal splitting $f(\iota_I(z)) = \iota_I(F(z)) + \iota_I(G(z)) J$ (`Quaternion.sliceSplitFst`, `Quaternion.sliceSplitSnd`), equivalence with complex holomorphicity of $F$ and $G$, and constancy of bounded entire left slice-regular functions.
2. **Identity Principle, Gentili--Struppa Representation Formula, and Spherical Zeros Dichotomy**: Slice topology of axially symmetric slice domains, identity theorem from real-axis accumulation, reconstructing $f(\iota_I(z))$ from a single reference slice $J \in \mathbb{S}$, and the spherical zeros dichotomy on each axial $2$-sphere $[q]$.

**Main declarations**

- `Quaternion.sliceSplitFst`, `Quaternion.sliceSplitSnd`, `Quaternion.hasLeftSliceDerivAt_iff_hasDerivAt_sliceSplit`, `Quaternion.forall_exists_hasLeftSliceDerivAt_iff_differentiableOn_sliceSplit`: Gentili--Struppa Splitting Lemma.
- `Quaternion.eq_const_of_isLeftSliceRegularOn_univ_of_norm_le`, `Quaternion.isLeftSliceRegularOn_univ_and_bounded_iff_exists_const`: Slice Liouville Theorem.
- `Quaternion.eqOn_of_isLeftSliceRegularOn_of_accPt_real`, `Quaternion.eqOn_of_isLeftSliceRegularOn_of_eqOn_real`: Identity Principle.
- `Quaternion.leftSliceRegular_representation_formula`: Gentili--Struppa Representation Formula.
- `Quaternion.spherical_zeros_dichotomy_of_isLeftSliceRegularOn`: Spherical Zeros Dichotomy.

**Literature-linked results**

- *theorem, close match* — Gentili-Struppa Splitting Lemma, axially symmetric Representation Formula, identity principle, and slice Liouville theorem. (24 declarations; Gentili & Struppa 2007; Colombo, Gentili & Sabadini 2009; Gentili, Stoppato & Struppa 2022; Colombo, Gentili, Sabadini & Struppa 2009)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*; [Colombo, Gentili & Sabadini 2009](https://doi.org/10.1007/s10455-009-9191-7), *A Cauchy kernel for slice regular functions*; [Gentili, Stoppato & Struppa 2022](https://doi.org/10.1007/978-3-031-07531-5), *Regular Functions of a Quaternionic Variable*; [Colombo, Gentili, Sabadini & Struppa 2009](https://doi.org/10.1016/j.aim.2009.06.015), *Extension results for slice regular functions of a quaternionic variable*


### Slice $\ast$-Product, Regular Conjugation, Symmetrization, and $\ast$-Inverses

`PaperLib.Analysis.Quaternion.SliceRegular.StarProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/StarProduct.lean) · 50 public theorems · 4 definitions · 961 lines

Flags: 3 formalization caveats

This module develops the noncommutative algebra of quaternionic left slice-regular functions on axially symmetric slice domains on top of `PaperLib.Analysis.Quaternion.SliceRegular.Extension`:

1. **Slice $\ast$-product (`Quaternion.sliceMul`)**: $(f \ast g)(q) = f(q)\,g(f(q)^{-1} q f(q))$ when $f(q) \ne 0$ and $0$ otherwise, with splitting formula along every orthogonal frame $(I, J)$, closure of left slice regularity, associativity, bilinearity, unit laws, axial-sphere norm bound $\|f \ast g(q)\| \le \|f(q)\| M$, and explicit non-pointwise / non-commutativity witnesses.
2. **Regular conjugate (`Quaternion.regularConj`), symmetrization (`Quaternion.sliceSymmetrize`), and $\ast$-inverse (`Quaternion.sliceInv`)**: canonical representation-formula conjugate $f^c(q) = \overline{\alpha(z)} + I_q \overline{\beta(z)}$ (satisfying $f^c(t) = \overline{f(t)}$ on $\mathbb{R}$), orthogonal splitting formulas, closure of left slice regularity, involutivity $(f^c)^c = f$, axial-sphere norm preservation $\exists p \in [q],\,\|f^c(q)\| = \|f(p)\|$, commutativity $f^c \ast f = f \ast f^c = f^s$, two-sided norm estimates for $f^c$ and $f^s$, slice regularity and two-sided inversion identities for $f^{-\ast}(q) = f^s(q)^{-1} f^c(q)$ on zero-free domains, and the quantitative estimate $\|f^{-\ast}(q)\| \le M / \delta^2$.

**Main declarations**

- `Quaternion.sliceMul`: noncommutative slice $\ast$-product of quaternionic functions.
- `Quaternion.sliceMul_sliceEmbed`, `Quaternion.IsLeftSliceRegularOn.sliceMul`, `Quaternion.sliceMul_assoc`, `Quaternion.sliceMul_add`, `Quaternion.add_sliceMul`, `Quaternion.norm_sliceMul_le`: splitting formula, slice regularity, algebra laws, and norm bound for `Quaternion.sliceMul`.
- `Quaternion.regularConj`, `Quaternion.regularConj_sliceEmbed`, `Quaternion.IsLeftSliceRegularOn.regularConj`, `Quaternion.exists_mem_sAxialSphere_norm_regularConj_eq`, `Quaternion.norm_regularConj_le`, `Quaternion.le_norm_regularConj`: regular conjugate, slice regularity, and axial-sphere norm preservation.
- `Quaternion.sliceSymmetrize`, `Quaternion.sliceSymmetrize_sliceEmbed`, `Quaternion.sliceMul_regularConj_comm`, `Quaternion.IsLeftSliceRegularOn.sliceSymmetrize`, `Quaternion.norm_sliceSymmetrize_le`, `Quaternion.le_norm_sliceSymmetrize`: slice symmetrization $f^s = f \ast f^c$.
- `Quaternion.sliceInv`, `Quaternion.sliceInv_sliceEmbed`, `Quaternion.IsLeftSliceRegularOn.sliceInv`, `Quaternion.sliceMul_sliceInv`, `Quaternion.sliceInv_sliceMul`, `Quaternion.norm_sliceInv_le`: slice $\ast$-inverse $f^{-\ast}(q) = f^s(q)^{-1} f^c(q)$ and quantitative norm bound.

**Literature-linked results**

- *theorem, close match* — Associativity of the star product, star-Leibniz rule for Cullen derivatives, zero-locus factorization, and Laurent star-inverse identities. (50 declarations; Gentili, Stoppato & Struppa 2013; Gentili, Stoppato & Struppa 2022; Alpay, Colombo & Sabadini 2016)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gohberg, Goldberg & Kaashoek 2003](https://doi.org/10.1007/978-3-0348-7980-4), *Basic Classes of Linear Operators*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili, Stoppato & Struppa 2022](https://doi.org/10.1007/978-3-031-07531-5), *Regular Functions of a Quaternionic Variable*; [Alpay, Colombo & Sabadini 2016](https://doi.org/10.1007/978-3-319-42514-6), *Slice Hyperholomorphic Schur Analysis*


### Slice Starlike, Slice Convex, and Slice Close-to-Convex Functions

`PaperLib.Analysis.Quaternion.SliceRegular.Starlike` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Quaternion/SliceRegular/Starlike.lean) · 23 public theorems · 3 definitions · 611 lines

Quaternionic slice-normalized, slice-starlike, and slice-close-to-convex functions on the open unit ball $B_{\mathbb{H}}(0, 1)$, together with the Xu--Ren coefficient bounds and sharpness witnesses given by the slice Koebe and shifted slice geometric families, proved under standard Lean axioms.

**Main declarations**

- `Quaternion.IsSliceNormalized`, `Quaternion.IsSliceStarlike`, `Quaternion.IsSliceCloseToConvex`: canonical definitions on $B_{\mathbb{H}}(0, 1)$ with definitional unfolding and basic structural API.
- `Quaternion.IsSliceStarlike.norm_sliceTaylorCoeff_le`: Xu--Ren coefficient bound $\|p_k(f)\| \le k$ for slice-starlike functions ($k \ge 1$).
- `Quaternion.norm_sliceTaylorCoeff_le_one_of_isSliceStarlike_id_mul_sliceDeriv`: coefficient bound $\|p_k(f)\| \le 1$ when $q \mapsto q \partial_c f(q)$ is slice starlike ($k \ge 1$).
- `Quaternion.IsSliceCloseToConvex.norm_sliceTaylorCoeff_le`: Xu--Ren coefficient bound $\|p_k(f)\| \le k$ for slice-close-to-convex functions ($k \ge 1$).
- `Quaternion.isSliceStarlike_sliceKoebe`, `Quaternion.isSliceCloseToConvex_sliceKoebe`, `Quaternion.id_mul_sliceDeriv_id_mul_sliceGeometric`, `Quaternion.isSliceStarlike_id_mul_sliceDeriv_id_mul_sliceGeometric`: extremal and sharpness witnesses on the unit sphere $\|u\| = 1$.

**Literature-linked results**

- *theorem, close match* — Sharp growth and coefficient characterizations for slice starlike and close-to-convex functions on the unit ball of H. (23 declarations; Gentili, Stoppato & Struppa 2013; Gentili, Stoppato & Struppa 2022; Bisi & Stoppato 2012)

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili, Stoppato & Struppa 2022](https://doi.org/10.1007/978-3-031-07531-5), *Regular Functions of a Quaternionic Variable*; [Bisi & Stoppato 2012](https://doi.org/10.1512/iumj.2012.61.5076), *The Schwarz-Pick lemma for slice regular functions*


