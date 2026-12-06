# Homogeneous Hardy

Area `PaperLib.Analysis.HomogeneousHardy` of DeepMind's PaperLib: 7 modules, 211 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Atom` | 46 | Admissible $(p, q, s)$-Atoms on the CR Heisenberg Group and Tempered Pairing |
| `AtomicDecomp` | 11 | Atomic Decomposition of $H^p(\mathbb{H}^n)$ and Sharpness Bounds |
| `AtomicEmbedding` | 11 | Forward Atomic Embedding in $H^p(\mathbb{H}^n)$ and Radial Gaussian Convolutions |
| `AtomicFourier` | 4 | Uniform Atomic Fourier Bounds and Canonical Atomic Fourier Consistency |
| `HardySpace` | 34 | Homogeneous Hardy Spaces $H^p(\mathbb{H}^n)$ and Grand Maximal Function |
| `Polynomial` | 36 | Homogeneous Polynomials on the Heisenberg Group and Homogeneous Taylor Bounds |
| `Schwartz` | 69 | Heisenberg Schwartz Space, Tempered Distributions, and Dilated Convolution Kernels |

### Admissible $(p, q, s)$-Atoms on the CR Heisenberg Group and Tempered Pairing

`PaperLib.Analysis.HomogeneousHardy.Atom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/Atom.lean) · 46 public theorems · 4 definitions · 1,134 lines

This module defines admissible triples `(p, q, s)` and $(p, q, s)$-atoms on `CRHeisenberg n`, develops their $L^1$, translation, and anisotropic Carnot dilation properties, introduces the Heisenberg Schwartz seminorm `heisenbergSchwartzNorm`, proves the uniform atomic pairing bound $\left|\int_{\mathbb{H}^n} a(x)\,\varphi(x)\,dV(x)\right| \le C\,\|\varphi\|_{\mathcal{S}, s+1}$ and unconditional convergence of $\ell^p$-weighted atomic series in `TemperedDist n`, and exhibits an explicit nontrivial $(1, \infty, 0)$-atom on `CRHeisenberg n`.

**Main declarations**

- `CRHeisenberg.IsAdmissibleTriple`: admissibility $0 < p \le 1 \le q \le \infty$, $p \ne q$, and $s \ge \lfloor Q (1/p - 1) \rfloor$, with `CRHeisenberg.IsAdmissibleTriple.s_nonneg`, `CRHeisenberg.IsAdmissibleTriple.q_ne_zero`, and `CRHeisenberg.IsAdmissibleTriple.tail_exponent_pos`.
- `CRHeisenberg.IsAtom`: $(p, q, s)$-atoms on `CRHeisenberg n` with $L^1$ bounds (`CRHeisenberg.IsAtom.eLpNorm_one_le`, `CRHeisenberg.IsAtom.integrable`, `CRHeisenberg.IsAtom.integral_norm_le`), $L^\infty$ bound (`CRHeisenberg.IsAtom.ae_norm_le_of_top`), continuous convenience constructor (`CRHeisenberg.IsAtom.of_continuous_top`), left translation invariance (`CRHeisenberg.IsAtom.leftTranslate`), and Carnot dilation equivariance (`CRHeisenberg.IsAtom.dilation`, `CRHeisenberg.IsAtom.toUnitBall`, `CRHeisenberg.IsAtom.ofUnitBall`).
- `CRHeisenberg.heisenbergSchwartzNorm`: the Heisenberg Schwartz norm $\|\varphi\|_{\mathcal{S}, N}$ with `CRHeisenberg.heisenbergSchwartzNorm_nonneg`, `CRHeisenberg.heisenbergSchwartzNorm_le_sup_seminorm`, and `CRHeisenberg.mul_norm_iteratedFDeriv_le_heisenbergSchwartzNorm`.
- `CRHeisenberg.exists_atom_schwartz_pairing_const`, `CRHeisenberg.exists_atom_seminorm_pairing_const`: uniform pairing bounds for $(p, q, s)$-atoms against `SchwartzSpace n`.
- `CRHeisenberg.summable_norm_of_summable_norm_rpow`, `CRHeisenberg.summable_atom_schwartz_pairing`, `CRHeisenberg.hasSum_toTemperedDist_of_atoms`, `CRHeisenberg.toTemperedDist_tsum_apply`: $\ell^p \hookrightarrow \ell^1$ summability ($0 < p \le 1$) and unconditional convergence of atomic series in `TemperedDist n`.
- `CRHeisenberg.simpleStepAtom`, `CRHeisenberg.isAtom_simpleStepAtom`: explicit nontrivial $(1, \infty, 0)$-atom on `CRHeisenberg n`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for admissible (p, q, s)-atoms on the CR Heisenberg group, Carnot dilation invariance, and tempered distribution pairings. (46 declarations; Folland & Stein 1982; Coifman & Weiss 1977)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Atomic Decomposition of $H^p(\mathbb{H}^n)$ and Sharpness Bounds

`PaperLib.Analysis.HomogeneousHardy.AtomicDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/AtomicDecomp.lean) · 11 public theorems · 0 definitions · 649 lines

This module establishes the Folland–Stein (1982) atomic decomposition of the homogeneous Hardy space $H^p(\mathbb{H}^n)$ ($0 < p \le 1$) on the CR Heisenberg group `CRHeisenberg n`, derives the general admissible $(p, q, s)$-atom and $p$-th power corollaries, and proves elementary base cases and sharpness bounds—all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- zero atoms and $(p, \infty, s) \Rightarrow (p, q, s)$ atom monotonicity;
- explicit atomic decompositions for the zero distribution, any single $(p, q, s)$-atom, and any finite linear combination of $(p, q, s)$-atoms;
- the Folland–Stein (1982, Theorem 3.30) $(p, \infty, s)$-atomic decomposition of every `f ∈ H^p(ℍ^n)`, together with its general admissible $(p, q, s)$ and $p$-th power corollaries;
- a sharpness counterexample proving that the indicator function of the Korányi unit ball `Metric.ball (1 : CRHeisenberg n) 1` (which is bounded and compactly supported, but violates vanishing moments) does not belong to `CRHeisenberg.MemHardySpace n p` for any `n : ℕ` and any `0 < p ≤ 1`.

**Main results**

- `PaperLib.CRHeisenberg.isAdmissibleTriple_top`, `PaperLib.CRHeisenberg.isAtom_zero`, `PaperLib.CRHeisenberg.IsAtom.of_top`: admissibility, zero-atom, and $(p, \infty, s)$-to-$(p, q, s)$ monotonicity lemmas.
- `PaperLib.CRHeisenberg.zero_has_atomicDecomposition`, `PaperLib.CRHeisenberg.exists_atomicDecomposition_of_finset_atoms`, `PaperLib.CRHeisenberg.exists_atomicDecomposition_of_single_atom`: base-case atomic decomposition theorems.
- `PaperLib.CRHeisenberg.follandStein_atomicDecomposition`: Folland–Stein (1982, Theorem 3.30) $(p, \infty, s)$-atomic decomposition of every `f ∈ H^p(ℍ^n)`, proved via the dyadic Calderón–Zygmund decomposition in `PaperLib.Analysis.HarmonicAnalysis.HomogeneousHardy.CalderonZygmundAtomic`.
- `PaperLib.CRHeisenberg.follandStein_atomicDecomposition_admissible`, `PaperLib.CRHeisenberg.follandStein_atomicDecomposition_rpow_p`: extensions to arbitrary admissible triples `(p, q, s)` and the $p$-th power coefficient estimate.
- `PaperLib.CRHeisenberg.integrable_indicator_ball_one`, `PaperLib.CRHeisenberg.not_memHardySpace_indicator_ball`: hypothesis-sharpness counterexample showing that dropping the vanishing-moment condition destroys $H^p(\mathbb{H}^n)$ membership for all `n : ℕ` and `0 < p ≤ 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for atomic decomposition of homogeneous Hardy spaces H^p(H^n) on the CR Heisenberg group and sharpness bounds. (8 declarations; Folland & Stein 1982; Coifman & Weiss 1977)
- *theorem, exact match* — Folland–Stein atomic decomposition theorem for homogeneous Hardy spaces H^p on the Heisenberg group (0 &lt; p &lt;= 1). (1 declaration; Folland & Stein 1982; Coifman & Weiss 1977)
- *theorem, close match* — Corollary of the Folland–Stein atomic decomposition extending to arbitrary admissible triples (p, q, s). (1 declaration; Folland & Stein 1982; Coifman & Weiss 1977)
- *theorem, close match* — Corollary of the Folland–Stein atomic decomposition giving the p-th power l^p coefficient bound. (1 declaration; Folland & Stein 1982; Coifman & Weiss 1977)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Forward Atomic Embedding in $H^p(\mathbb{H}^n)$ and Radial Gaussian Convolutions

`PaperLib.Analysis.HomogeneousHardy.AtomicEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/AtomicEmbedding.lean) · 11 public theorems · 3 definitions · 1,195 lines

This module establishes the forward atomic embedding into the homogeneous Hardy space $H^p(\mathbb{H}^n)$ ($0 < p \le 1$) on `CRHeisenberg n`, together with the normalized radial Gaussian Schwartz kernel and uniform atomic $L^1$ convolution bounds, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `CRHeisenberg.grandMaximalFn_toTemperedDistOfIntegrable_le_maximalFunction`: pointwise domination of `grandMaximalFn` by `TauCeti.maximalFunction` for $N \ge Q + 1$.
- `CRHeisenberg.exists_atom_hardyQuasiNorm_const`, `CRHeisenberg.memHardySpace_of_hasSum_atoms`, `CRHeisenberg.exists_atomicSeries_hardyQuasiNorm_const`, `CRHeisenberg.memHardySpace_simpleStepAtom`: uniform atomic $H^p$ bounds, forward atomic embedding with $H^p$ partial-sum convergence, and non-vacuity witness on `simpleStepAtom n`.
- `CRHeisenberg.gaussianSchwartz`, `CRHeisenberg.gaussianSchwartz_apply`, `CRHeisenberg.schwartzEval_gaussianSchwartz`, `CRHeisenberg.integral_schwartzEval_gaussianSchwartz`, `CRHeisenberg.schwartzEval_gaussianSchwartz_circleInvariant`, `CRHeisenberg.integrable_distConv_of_integrable`, `CRHeisenberg.exists_atom_conv_gaussian_l1_bound`: normalized radial Gaussian Schwartz kernel and uniform atomic $L^1$ convolution bounds.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for forward atomic embedding into H^p(H^n) and uniform radial Gaussian convolution bounds on the Heisenberg group. (11 declarations; Folland & Stein 1982; Coifman & Weiss 1977)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Uniform Atomic Fourier Bounds and Canonical Atomic Fourier Consistency

`PaperLib.Analysis.HomogeneousHardy.AtomicFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/AtomicFourier.lean) · 4 public theorems · 1 definitions · 369 lines

This module establishes uniform Bargmann-basis Fourier estimates for $(p, q, s)$-atoms on `CRHeisenberg n` independent of the atom center and radius, unconditional summability of $\ell^p$-weighted atomic Fourier series on every Bargmann basis vector, consistency with the classical group Fourier transform on $H^p(\mathbb{H}^n) \cap L^1(\mathbb{H}^n)$, and representation independence across distinct atomic decompositions of the same tempered distribution, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `CRHeisenberg.norm_heisenbergFourierTransform_atom_basis_uniform_le`: uniform Bargmann-basis Fourier bound for any $(p, q, s)$-atom `a` on `CRHeisenberg n`, independent of the atom center `x₀` and radius `R`.
- `CRHeisenberg.summable_heisenbergFourierTransform_atom_basis`: unconditional summability of `fun k ↦ β k • heisenbergFourierTransform lam n (a k) F_α` for any $\ell^p$-weighted sequence of admissible atoms ($0 < p \le 1$).
- `CRHeisenberg.hasSum_heisenbergFourierTransform_atom_basis_of_integrable`: canonical atomic Fourier consistency on $H^p(\mathbb{H}^n) \cap L^1(\mathbb{H}^n)$.
- `CRHeisenberg.tsum_heisenbergFourierTransform_atom_basis_congr`: representation independence of atomic Bargmann–Fourier series across any two admissible atomic decompositions of the same tempered distribution `f : TemperedDist n`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for uniform Bargmann-basis Fourier bounds for (p, q, s)-atoms and unconditional atomic Fourier series on the Heisenberg group. (4 declarations; Folland & Stein 1982; Coifman & Weiss 1977)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Homogeneous Hardy Spaces $H^p(\mathbb{H}^n)$ and Grand Maximal Function

`PaperLib.Analysis.HomogeneousHardy.HardySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/HardySpace.lean) · 34 public theorems · 5 definitions · 589 lines

Flags: 1 formalization caveat

This module defines the grand maximal function `CRHeisenberg.grandMaximalFn`, the homogeneous Hardy space predicate `CRHeisenberg.MemHardySpace`, and the quasi-norm `CRHeisenberg.hardyQuasiNorm` for $0 < p \le 1$ on `CRHeisenberg n`, establishes lower semicontinuity, measurability, $p$-subadditivity, left-translation invariance (`CRHeisenberg.distLeftTranslate`), and Carnot dilation reduction (`CRHeisenberg.lintegral_rpow_grandMaximalFn_atom_eq_unitBall`) to unit-ball atoms.

**Main declarations**

- `CRHeisenberg.hardySchwartzOrder`, `CRHeisenberg.grandMaximalFn`, `CRHeisenberg.measurable_grandMaximalFn`, `CRHeisenberg.grandMaximalFn_tsum_le`: the canonical Schwartz order, grand maximal function, lower semicontinuity, measurability, and countable subadditivity on `TemperedDist n`.
- `CRHeisenberg.MemHardySpace`, `CRHeisenberg.hardyQuasiNorm`, `CRHeisenberg.hardyQuasiNorm_smul`, `CRHeisenberg.hardyQuasiNorm_add_rpow_le`: Hardy space membership, quasi-norm, homogeneity, and $p$-triangle inequality.
- `CRHeisenberg.distLeftTranslate`, `CRHeisenberg.distConv_distLeftTranslate`, `CRHeisenberg.grandMaximalFn_distLeftTranslate`, `CRHeisenberg.memHardySpace_distLeftTranslate_iff`, `CRHeisenberg.hardyQuasiNorm_distLeftTranslate`: distributional left translation and exact invariance of $H^p(\mathbb{H}^n)$.
- `CRHeisenberg.distConv_toTemperedDistOfIntegrable_dilation`, `CRHeisenberg.lintegral_rpow_grandMaximalFn_atom_eq_unitBall`: Carnot scaling law reducing any $(p, q, s)$-atom to its unit-ball pullback.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the grand maximal function, homogeneous Hardy spaces H^p(H^n), and Hardy quasi-norms on the CR Heisenberg group. (34 declarations; Folland & Stein 1982; Coifman & Weiss 1977)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*


### Homogeneous Polynomials on the Heisenberg Group and Homogeneous Taylor Bounds

`PaperLib.Analysis.HomogeneousHardy.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/Polynomial.lean) · 36 public theorems · 9 definitions · 1,410 lines

This module defines the finite-dimensional complex vector spaces $\mathcal{P}_s(\mathbb{H}^n)$ of homogeneous polynomials of degree $\le s$ on `CRHeisenberg n`, establishes their invariance under Carnot dilations, left/right group translations, and inversion, constructs the homogeneous Taylor polynomial $P_{x_0, s}\varphi \in \mathcal{P}_s(\mathbb{H}^n)$ with local weighted and unweighted Korányi-norm remainder estimates, and proves uniform weighted $L^2(w\,dV)$ norm equivalence on $\mathcal{P}_s(\mathbb{H}^n)$.

**Main declarations**

- `CRHeisenberg.HomogMultiIndex`, `CRHeisenberg.HomogMultiIndex.homogDegree`, `CRHeisenberg.homogMonomial`, `CRHeisenberg.homogPolySubmodule`: homogeneous multi-indices $J = (j^{(1)}, j^{(2)}, j^{(0)})$, homogeneous degree $|j^{(1)}| + |j^{(2)}| + 2j^{(0)}$, monomials $(z, t)^J$, and $\mathcal{P}_s(\mathbb{H}^n)$.
- `CRHeisenberg.finiteDimensional_homogPolySubmodule`, `CRHeisenberg.dilation_mem_homogPolySubmodule`, `CRHeisenberg.leftTranslate_mem_homogPolySubmodule`, `CRHeisenberg.rightTranslate_mem_homogPolySubmodule`, `CRHeisenberg.inv_mem_homogPolySubmodule`: finite dimensionality and invariance under dilations, left/right translations, and inversion.
- `CRHeisenberg.homogTaylorPolyAtOne`, `CRHeisenberg.homogTaylorPoly`, `CRHeisenberg.homogTaylorPoly_mem`, `CRHeisenberg.norm_sub_homogTaylorPolyAtOne_le`, `CRHeisenberg.norm_sub_homogTaylorPoly_le`: homogeneous Taylor approximations and local Korányi remainder bounds.
- `CRHeisenberg.uniform_weighted_l2_norm_equiv_homogPoly`: uniform weighted $L^2(w\,dV)$ norm equivalence on $\mathcal{P}_s(\mathbb{H}^n)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for homogeneous polynomials and homogeneous Taylor polynomial bounds on the CR Heisenberg group. (36 declarations; Folland & Stein 1982; Folland 1975)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Bonfiglioli, Lanconelli & Uguzzoni 2007](https://doi.org/10.1007/978-3-540-71897-0), *Stratified Lie Groups and Potential Theory for their Sub-Laplacians*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Folland 1975](https://doi.org/10.1007/bf02386204), *Subelliptic estimates and function spaces on nilpotent Lie groups*


### Heisenberg Schwartz Space, Tempered Distributions, and Dilated Convolution Kernels

`PaperLib.Analysis.HomogeneousHardy.Schwartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HomogeneousHardy/Schwartz.lean) · 69 public theorems · 19 definitions · 1,430 lines

This module identifies $\mathcal{S}(\mathbb{H}^n)$ on `CRHeisenberg n` with the Euclidean Schwartz space `𝓢(EuclideanSpace ℝ (Fin (2 * n + 1)), ℂ)` via `CRHeisenberg.euclidCoords`, constructs canonical embeddings of $L^1$ and bounded measurable functions into `TemperedDist n`, develops left/right translations, inversion, and anisotropic Carnot dilations as continuous linear maps on `SchwartzSpace n` with explicit seminorm bounds, and studies `schwartzConvKernel` and `distConv`.

**Main declarations**

- `CRHeisenberg.SchwartzSpace`, `CRHeisenberg.TemperedDist`, `CRHeisenberg.schwartzEval`: Heisenberg Schwartz space, tempered distributions, and evaluation via `euclidCoords`.
- `CRHeisenberg.isSmoothRapidDecay_iff_mem_schwartz`, `CRHeisenberg.integrable_schwartzEval`: identification of `HomogeneousGroup.IsSmoothRapidDecay` with `SchwartzSpace n` and Haar integrability of Schwartz test functions.
- `CRHeisenberg.toTemperedDistOfIntegrable`, `CRHeisenberg.toTemperedDistOfBounded`: canonical embeddings of Haar-integrable and uniformly bounded measurable functions into `TemperedDist n`.
- `CRHeisenberg.schwartzLeftTranslate`, `CRHeisenberg.schwartzRightTranslate`, `CRHeisenberg.schwartzInv`, `CRHeisenberg.schwartzDilation`: group translations, inversion, and positive Carnot dilations on `SchwartzSpace n` with explicit seminorm bounds (`CRHeisenberg.seminorm_schwartzDilation_le`, `CRHeisenberg.seminorm_schwartzLeftTranslate_le`).
- `CRHeisenberg.schwartzConvKernel`, `CRHeisenberg.continuous_schwartzConvKernel`, `CRHeisenberg.schwartzConvKernel_translate_left`, `CRHeisenberg.schwartzConvKernel_dilation`, `CRHeisenberg.seminorm_schwartzConvKernel_le`: dilated convolution kernel $y \mapsto r^{-Q}\varphi(\delta_{r^{-1}}(y^{-1} x))$, its continuity, equivariance laws, and explicit Schwartz seminorm bounds.
- `CRHeisenberg.distConv`, `CRHeisenberg.continuous_distConv`, `CRHeisenberg.distConv_toTemperedDistOfIntegrable`: distributional convolution $(f * \varphi_r)(x)$, its continuity, and Haar integral formula.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Heisenberg Schwartz space, tempered distributions, and dilated convolution kernels on the CR Heisenberg group. (69 declarations; Folland & Stein 1982; Fischer & Ruzhansky 2016)

**Sources**: [Thangavelu 1998](https://doi.org/10.1007/978-1-4612-1772-5), *Harmonic Analysis on the Heisenberg Group*; [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis*; [Folland & Stein 1982](https://doi.org/10.1515/9780691222455), *Hardy Spaces on Homogeneous Groups. (MN-28), Volume 28*; [Fischer & Ruzhansky 2016](https://doi.org/10.1007/978-3-319-29558-9), *Quantization on Nilpotent Lie Groups*


