# Banach Ideal

Area `PaperLib.Analysis.BanachIdeal` of DeepMind's PaperLib: 11 modules, 445 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Asplund` | 41 | Asplund Sets and Asplund Operators |
| `Basic` | 89 | Abstract, Normed, Banach, Dual, and Classical Concrete Operator Ideals |
| `DualApproximation` | 5 | Grothendieck's Dual Characterization of the Approximation Property |
| `MujicaLinearization` | 68 | Mujica's Linearization Theorem for Bounded Holomorphic Maps |
| `PIntegral` | 48 | $p$-Integral Linear Operators ($1 \le p \le \infty$) |
| `PIntegralNuclear` | 7 | Relations Between $p$-Integral and $p$-Nuclear Operators ($1 \le p < \infty$) |
| `PNuclear` | 42 | $p$-Nuclear Linear Operators ($1 \le p < \infty$) |
| `Rosenthal` | 45 | Rosenthal Sets, Rosenthal's $\ell_1$ Dichotomy, and Rosenthal Operators |
| `RosenthalIdeal` | 9 | Rosenthal Operator Ideal |
| `WeakCompactHull` | 33 | Krein's theorem and balanced convex hulls in complex Banach spaces |
| `WeightedHolomorphic` | 58 | Weighted Banach Spaces of Holomorphic Functions and Linearization |

### Asplund Sets and Asplund Operators

`PaperLib.Analysis.BanachIdeal.Asplund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/Asplund.lean) · 41 public theorems · 4 definitions · 890 lines

A subset `s` of a complex normed space `F` is an *Asplund set* if it is bounded and for every countable subset `D ⊆ s`, the strong dual `StrongDual ℂ F` is separable with respect to uniform convergence on `D`. A bounded linear operator `T : E →L[ℂ] F` is an *Asplund operator* if `T '' closedBall 0 1` is an Asplund set.

**Main declarations**

- `NormedSpace.IsAsplundSet`, `NormedSpace.isAsplundSet_def`, `NormedSpace.isAsplundSet_iff_closedBall`: Asplund sets and their dual-unit-ball separability characterization.
- `NormedSpace.IsAsplundSet.closure_complexAbsConvexHull`: the closed balanced convex hull of an Asplund set in a complex normed space is Asplund.
- `NormedSpace.IsWeaklyCompactSet.isAsplundSet`: every relatively weakly compact set is Asplund.
- `ContinuousLinearMap.IsAsplundOperator`, `ContinuousLinearMap.asplundIdeal`, `ContinuousLinearMap.asplundBanachIdeal`: the closed, injective, and surjective Banach operator ideal $\mathcal{A}$ of Asplund operators, satisfying $\mathcal{W} \subseteq \mathcal{A}$.
- `ContinuousLinearMap.isAsplundOperator_iff_isAsplundSet_of_subset`: hull transfer criterion, together with positive (`ℂ`) and negative (`ℓ¹(ℕ, ℂ)`) witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Asplund sets and Asplund bounded linear operators between complex normed and Banach spaces. (41 declarations; Edgar 1980; Robertson 1992; Aron, Cascales & Kozhushkina 2011)

**Sources**: [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Edgar 1980](https://doi.org/10.1016/0047-259x(80)90064-0), *Asplund operators and A. E. convergence*; [Robertson 1992](https://doi.org/10.1007/bf02567068), *Asplund operators and holomorphic maps*; [Aron, Cascales & Kozhushkina 2011](https://doi.org/10.1090/s0002-9939-2011-10755-x), *The Bishop-Phelps-Bollobás theorem and Asplund operators*


### Abstract, Normed, Banach, Dual, and Classical Concrete Operator Ideals

`PaperLib.Analysis.BanachIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/Basic.lean) · 89 public theorems · 25 definitions · 1,433 lines

Pietsch's theory of complex operator ideals, normed/Banach operator ideals, dual operator ideals, and the five classical ideals $\mathcal{F}, \overline{\mathcal{F}}, \mathcal{K}, \mathcal{S}, \mathcal{W}$ between complex Banach spaces.

**Main declarations**

- `ContinuousLinearMap.OperatorIdeal`: abstract Pietsch operator ideals with components `component E F : Submodule ℂ (E →L[ℂ] F)`, `@[ext]` extensionality, `PartialOrder`, and ideal properties `OperatorIdeal.IsClosed`, `OperatorIdeal.IsInjective`, `OperatorIdeal.IsSurjective`.
- `ContinuousLinearMap.NormedOperatorIdeal`, `ContinuousLinearMap.NormedOperatorIdeal.Carrier`, `ContinuousLinearMap.BanachOperatorIdeal`, `ContinuousLinearMap.OperatorIdeal.toBanachOperatorIdeal`: normed and Banach operator ideals with `Carrier E F` normed spaces and contractive embeddings into `E →L[ℂ] F`.
- `ContinuousLinearMap.OperatorIdeal.dual`, `ContinuousLinearMap.NormedOperatorIdeal.dual`, `ContinuousLinearMap.BanachOperatorIdeal.dual`: dual operator ideals via `precomp ℂ T`.
- `ContinuousLinearMap.IsSeparableOperator`, `ContinuousLinearMap.isClosed_setOfPred_isWeaklyCompact`: separable operators and norm-closedness of weakly compact operators via Gantmacher's criterion.
- `ContinuousLinearMap.finiteRankIdeal`, `ContinuousLinearMap.approximableIdeal`, `ContinuousLinearMap.compactIdeal`, `ContinuousLinearMap.separableIdeal`, `ContinuousLinearMap.weaklyCompactIdeal`, and Banach ideal lifts: inclusions, closedness, non-closedness of `finiteRankIdeal` on `lp (fun _ : ℕ ↦ ℂ) 2`, injectivity and surjectivity of `compactIdeal`, `separableIdeal`, `weaklyCompactIdeal`, and Pietsch's dual-ideal identities $\mathcal{F}^{\mathrm{dual}} = \mathcal{F}$, $\overline{\mathcal{F}}^{\mathrm{dual}} = \overline{\mathcal{F}}$, $\mathcal{K}^{\mathrm{dual}} = \mathcal{K}$, and $\mathcal{W}^{\mathrm{dual}} = \mathcal{W}$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for abstract, normed, Banach, dual, and classical concrete operator ideals on complex Banach spaces. (89 declarations; Grothendieck 1955; Lassalle & Turco 2013; Berezhnoĭ & Maligranda 2005)

**Sources**: [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Lassalle & Turco 2013](https://doi.org/10.1016/j.jfa.2013.07.001), *The Banach ideal of A-compact operators and related approximation properties*; [Berezhnoĭ & Maligranda 2005](https://doi.org/10.4153/cjm-2005-035-0), *Representation of Banach Ideal Spaces and Factorization of Operators*


### Grothendieck's Dual Characterization of the Approximation Property

`PaperLib.Analysis.BanachIdeal.DualApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/DualApproximation.lean) · 5 public theorems · 2 definitions · 317 lines

Establishes Grothendieck's characterization of the approximation property for dual complex Banach spaces (`Grothendieck 1955`; `Megginson 1998, Theorem 3.4.35`): the strong dual `StrongDual ℂ E` of a complex Banach space `E` has the approximation property if and only if every compact linear operator from `E` into any complex Banach space `F` is a norm limit of bounded finite-rank operators.

**Main declarations**

- `ContinuousLinearMap.approximable_of_isCompactOperator_of_hasApproximationProperty_dual`: if `StrongDual ℂ E` has the approximation property, every compact operator `S : E →L[ℂ] F` into any complex Banach space `F` (in an arbitrary universe) is approximable.
- `ContinuousLinearMap.hasApproximationProperty_strongDual_iff`: `TauCeti.HasApproximationProperty ℂ (StrongDual ℂ E)` holds iff every compact operator `S : E →L[ℂ] F` into any complex Banach space `F` is a norm limit of finite-rank operators.
- `ContinuousLinearMap.hasApproximationProperty_strongDual_hilbert`: every complex Hilbert space `H` has a strong dual satisfying the approximation property.
- `ContinuousLinearMap.hasApproximationProperty_strongDual_lp_two_witness`: concrete infinite-dimensional witness verifying the dual approximation property on `StrongDual ℂ (lp (fun _ : ℕ ↦ ℂ) 2)` and approximability of all compact operators out of it.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Grothendieck's dual characterization of the approximation property for strong duals of complex Banach spaces. (5 declarations; Grothendieck 1955; Ryan 2002)

**Sources**: [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*


### Mujica's Linearization Theorem for Bounded Holomorphic Maps

`PaperLib.Analysis.BanachIdeal.MujicaLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/MujicaLinearization.lean) · 68 public theorems · 19 definitions · 1,469 lines

Linearization of bounded holomorphic mappings on open subsets of complex normed spaces via the geometric predual $\mathcal{G}^\infty(U)$ (`Muj-91, Thm. 2.1`; `JimRuiSep-22, §1–2`).

**Main declarations**

- `TauCeti.BoundedHolomorphicFunctions.postcomp`, `TauCeti.BoundedHolomorphicFunctions.smulLeft`, `TauCeti.BoundedHolomorphicFunctions.compHolomorphic`, `TauCeti.BoundedHolomorphicFunctions.const`: functorial postcomposition, rank-one scalar multiplication, holomorphic pullback, and constant bounded holomorphic mappings.
- `TauCeti.BoundedHolomorphicFunctions.evalFunctional`, `TauCeti.BoundedHolomorphicFunctions.geometricPredual`: point evaluation functionals $\delta(x) \in H^\infty(U)^*$ and the Banach geometric predual $\mathcal{G}^\infty(U) = \overline{\mathrm{span}}\{\delta(x) : x \in U\}$.
- `TauCeti.BoundedHolomorphicFunctions.mujicaMap`: the universal holomorphic map $g_U \in H^\infty(U, \mathcal{G}^\infty(U))$ with $g_U(U) \subseteq S_{\mathcal{G}^\infty(U)}$.
- `TauCeti.BoundedHolomorphicFunctions.predualDualEquiv`: the isometric isomorphism $J_U : H^\infty(U) \simeq_{\mathrm{li}} \mathcal{G}^\infty(U)^*$.
- `TauCeti.BoundedHolomorphicFunctions.linearization`, `TauCeti.BoundedHolomorphicFunctions.linearizationEquiv`: unique linearization $T_f \in \mathcal{L}(\mathcal{G}^\infty(U), F)$ factoring $f = T_f \circ g_U$ with $\|T_f\| = \|f\|_\infty$.
- `TauCeti.BoundedHolomorphicFunctions.predualMap`, `TauCeti.BoundedHolomorphicFunctions.transpose`: predual pullback $\widehat{h}$ for holomorphic $h : V \to U$ (`JimRuiSep-22, Cor. 1.4`) and holomorphic transpose $f^t = J_U^{-1} \circ T_f^*$ (`JimRuiSep-22, Prop. 1.11`).
- `TauCeti.BoundedHolomorphicFunctions.closedBall_subset_closure_complexAbsConvexHull_mujicaMap`: the closed unit ball of $\mathcal{G}^\infty(U)$ lies in the closed balanced convex hull of $g_U(U)$ when $U \neq \emptyset$ (`Muj-91, Thm. 2.1(c)`), together with range-type operator characterizations of $T_f$ (`Muj-91, Props. 3.1, 3.4`; `JimRuiSep-22, Cor. 2.11`) and infinite-dimensional witnesses on the unit ball of $\ell^2$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Mujica's linearization theorem and the geometric predual for spaces of bounded holomorphic mappings on complex normed spaces. (68 declarations; Mujica 1991; Bierstedt & Summers 1993)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Mujica 1991](https://doi.org/10.1090/s0002-9947-1991-1000146-2), *Linearization of Bounded Holomorphic Mappings on Banach Spaces*; [Bierstedt & Summers 1993](https://doi.org/10.1017/s1446788700036983), *Biduals of weighted Banach spaces of analytic functions*


### $p$-Integral Linear Operators ($1 \le p \le \infty$)

`PaperLib.Analysis.BanachIdeal.PIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/PIntegral.lean) · 48 public theorems · 6 definitions · 1,400 lines

Flags: 1 formalization caveat

For $1 \le p \le \infty$, a bounded linear operator $T : E \to F$ between complex Banach spaces is *$p$-integral* ($T \in \mathcal{I}_p(E, F)$) if $\kappa_F \circ T$ factors through the formal identity $I^\mu_{\infty, p} : L_\infty(\mu) \to L_p(\mu)$ of a probability measure space $(\Omega, \Sigma, \mu)$ as $\kappa_F \circ T = A \circ I^\mu_{\infty, p} \circ B$, normed by $\iota_p(T) = \inf \{ \|A\| \|B\| \}$.

**Main declarations**

- `MeasureTheory.Lp.inclusionCLM`: canonical inclusion $I^\mu_{q, p} : L_q(\mu) \to L_p(\mu)$ for $1 \le p \le q \le \infty$, a norm-one contraction for probability measures.
- `ContinuousLinearMap.IsPIntegralOperator`, `ContinuousLinearMap.pIntegralNorm`: $p$-integral operators and the $p$-integral norm $\iota_p$, plus arbitrary-universe pushforward `IsPIntegralOperator.of_probabilityMeasure` via `E → ℂ`.
- `ContinuousLinearMap.IsPIntegralOperator.tsum`, `ContinuousLinearMap.pIntegralNorm_tsum_le`: weight-balanced `Measure.sum` gluing on sigma probability spaces, triangle inequality, and Banach completeness.
- `ContinuousLinearMap.IsPIntegralOperator.mono_exponent`, `ContinuousLinearMap.pIntegralNorm_mono_exponent`, `ContinuousLinearMap.IsPIntegralOperator.isWeaklyCompact`: monotonicity in $p$ and weak compactness for $1 \le p < \infty$.
- `ContinuousLinearMap.pIntegralIdeal`, `ContinuousLinearMap.pIntegralNormedIdeal`, `ContinuousLinearMap.pIntegralBanachIdeal`: the Banach operator ideal $(\mathcal{I}_p, \iota_p)$, together with self-duality $(\mathcal{I}_1, \iota_1)^{\mathrm{dual}} = (\mathcal{I}_1, \iota_1)$ and positive/negative witnesses on `ℂ` and `ℓ¹(ℕ, ℂ)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for p-integral linear operators and their factorization norms between complex Banach spaces. (48 declarations; Cohen 1973; Grothendieck 1955)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Relations Between $p$-Integral and $p$-Nuclear Operators ($1 \le p < \infty$)

`PaperLib.Analysis.BanachIdeal.PIntegralNuclear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/PIntegralNuclear.lean) · 7 public theorems · 2 definitions · 1,408 lines

Establishes the standard inclusion, factorization, and finite-dimensional coincidence theorems between $p$-nuclear and $p$-integral operators (`DisJarTon-95, §§5.24, 5.26, 5.27`) for $1 \le p < \infty$:

**Main declarations**

- `ContinuousLinearMap.IsPNuclearOperator.isPIntegralOperator`, `ContinuousLinearMap.pIntegralNorm_le_pNuclearNorm`, `ContinuousLinearMap.pNuclearIdeal_le_pIntegralIdeal`: every $p$-nuclear operator is $p$-integral with $\iota_p(T) \le \nu_p(T)$ (`DisJarTon-95, Cor. 5.24 (c)`).
- `ContinuousLinearMap.IsPIntegralOperator.clm_comp_isCompactOperator`, `ContinuousLinearMap.isPNuclearOperator_iff_exists_compact_isPIntegralOperator`: a bounded linear operator into a complex Banach space is $p$-nuclear iff it factors as $K \circ S$ with $S \in \mathcal{I}_p(E, G)$ and $K \in \mathcal{K}(G, F)$ (`DisJarTon-95, Thm. 5.27`).
- `ContinuousLinearMap.IsPIntegralOperator.isPNuclearOperator_of_finiteDimensional`, `ContinuousLinearMap.pNuclearNorm_eq_pIntegralNorm_of_finiteDimensional`: on finite-dimensional targets, $\mathcal{N}_p(E, F) = \mathcal{I}_p(E, F)$ isometrically with $\nu_p = \iota_p$ (`DisJarTon-95, Thm. 5.26`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for inclusion, factorization, and finite-dimensional coincidence relations between p-nuclear and p-integral operators. (7 declarations; Cohen 1973; Reinov 1982)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Reinov 1982](https://doi.org/10.1002/mana.19821090112), *Approximation properties of order p and the existence of non-p-nuclear operators with p-nuclear second adjoints*


### $p$-Nuclear Linear Operators ($1 \le p < \infty$)

`PaperLib.Analysis.BanachIdeal.PNuclear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/PNuclear.lean) · 42 public theorems · 6 definitions · 1,091 lines

Flags: 1 formalization caveat

For $1 \le p < \infty$, a bounded linear operator $T : E \to F$ between complex Banach spaces is *$p$-nuclear* ($T \in \mathcal{N}_p(E, F)$) if it factors as $T = A \circ M_\lambda \circ B$ where $B \in \mathcal{L}(E, \ell_\infty)$, $A \in \mathcal{L}(\ell_p, F)$, and $M_\lambda \in \mathcal{L}(\ell_\infty, \ell_p)$ is diagonal multiplication by $\lambda \in \ell_p$, normed by $\nu_p(T) = \inf \{ \|A\| \|M_\lambda\| \|B\| \}$.

**Main declarations**

- `lp.diagInftyToLp`, `lp.norm_diagInftyToLp_eq`, `lp.isCompactOperator_diagInftyToLp`: diagonal multiplication $M_\lambda : \ell_\infty(\iota, \mathbb{C}) \to \ell_p(\iota, \mathbb{C})$ with $\|M_\lambda\| = \|\lambda\|_{\ell_p}$ and compactness for $\iota = \mathbb{N}$, $p < \infty$.
- `ContinuousLinearMap.IsPNuclearOperator`, `ContinuousLinearMap.pNuclearNorm`: $p$-nuclear operators and the $p$-nuclear norm $\nu_p$.
- `ContinuousLinearMap.IsPNuclearOperator.tsum`, `ContinuousLinearMap.pNuclearNorm_tsum_le`: weight-balanced countable $\ell_p$ gluing, yielding the triangle inequality and Banach completeness.
- `ContinuousLinearMap.IsPNuclearOperator.isCompactOperator`, `ContinuousLinearMap.IsPNuclearOperator.mono_exponent`, `ContinuousLinearMap.pNuclearNorm_mono_exponent`: compactness ($\mathcal{N}_p \subseteq \mathcal{K}$) and exponent monotonicity ($\mathcal{N}_p \subseteq \mathcal{N}_q$ with $\nu_q \le \nu_p$ for $1 \le p \le q < \infty$).
- `ContinuousLinearMap.pNuclearIdeal`, `ContinuousLinearMap.pNuclearNormedIdeal`, `ContinuousLinearMap.pNuclearBanachIdeal`: the Banach operator ideal $(\mathcal{N}_p, \nu_p)$, plus positive (`ℂ`) and negative (`ℓ²(ℕ, ℂ)`) witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for p-nuclear linear operators and their factorization norms between complex Banach spaces. (42 declarations; Cohen 1973; Reinov 1982; Grothendieck 1955)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Cohen 1973](https://doi.org/10.1007/bf01427941), *Absolutely p-summing, p-nuclear operators and their conjugates*; [Reinov 1982](https://doi.org/10.1002/mana.19821090112), *Approximation properties of order p and the existence of non-p-nuclear operators with p-nuclear second adjoints*; [Grothendieck 1955](https://doi.org/10.1090/memo/0016), *Produits tensoriels topologiques et espaces nucléaires*


### Rosenthal Sets, Rosenthal's $\ell_1$ Dichotomy, and Rosenthal Operators

`PaperLib.Analysis.BanachIdeal.Rosenthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/Rosenthal.lean) · 45 public theorems · 5 definitions · 1,472 lines

A subset `s` of a complex normed space `F` is a *Rosenthal set* if it is bounded and every sequence in `s` admits a weakly Cauchy subsequence. A bounded linear operator `T : E →L[ℂ] F` is a *Rosenthal operator* if `T '' closedBall 0 1` is a Rosenthal set.

**Main declarations**

- `NormedSpace.IsWeaklyCauchy`: `n ↦ f (u n)` is Cauchy for every `f : StrongDual 𝕜 F`.
- `NormedSpace.IsRosenthalSet`: boundedness together with existence of weakly Cauchy subsequences.
- `ContinuousLinearMap.IsRosenthalOperator`: `IsRosenthalSet (T '' Metric.closedBall 0 1)`.
- `ContinuousLinearMap.isClosed_setOfPred_isRosenthalOperator`: norm limits of Rosenthal operators are Rosenthal.
- `ContinuousLinearMap.IsRosenthalOperator.of_injective_of_isClosed_range_comp` and `ContinuousLinearMap.IsRosenthalOperator.of_comp_surjective`: injectivity and surjectivity between complex Banach spaces.
- `ContinuousLinearMap.IsWeaklyCompact.isRosenthalOperator`: weakly compact operators are Rosenthal.
- `NormedSpace.rosenthal_combinatorial_lemma`: Rosenthal's combinatorial lemma via finite-family diagonalization.
- `NormedSpace.exists_strictMono_real_l1_bound_of_not_exists_isWeaklyCauchy` and `NormedSpace.rosenthal_l1_dichotomy`: Rosenthal's real $\ell_1$ dichotomy.
- `NormedSpace.IsRosenthalSet.closure_convexHull_balancedHull`: the closed balanced convex hull of a Rosenthal set in a complex Banach space is Rosenthal.
- `ContinuousLinearMap.isRosenthalOperator_iff_isRosenthalSet_of_subset`: hull transfer, together with positive (`ℂ`) and negative (`lp _ 1`) witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Rosenthal sets, Rosenthal's l_1 dichotomy, and Rosenthal bounded linear operators on complex Banach spaces. (45 declarations; Rosenthal 1974; Diestel, Jarchow & Tonge 1995)

**Sources**: [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Rosenthal 1974](https://doi.org/10.1073/pnas.71.6.2411), *A Characterization of Banach Spaces Containing l_1*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*


### Rosenthal Operator Ideal

`PaperLib.Analysis.BanachIdeal.RosenthalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/RosenthalIdeal.lean) · 9 public theorems · 2 definitions · 110 lines

This module packages the class of Rosenthal operators between complex Banach spaces into a closed, injective, and surjective Banach operator ideal `ContinuousLinearMap.rosenthalBanachIdeal` satisfying $\mathcal{W} \subseteq \mathcal{R}$, together with positive ($\mathrm{id}_{\mathbb{C}}$) and negative ($\mathrm{id}_{\ell_1}$) membership witnesses.

**Main declarations**

- `ContinuousLinearMap.rosenthalIdeal`: the operator ideal $\mathcal{R}$ of Rosenthal operators.
- `ContinuousLinearMap.mem_rosenthalIdeal_iff`: membership characterization via `IsRosenthalOperator`.
- `ContinuousLinearMap.isClosed_rosenthalIdeal`, `ContinuousLinearMap.isInjective_rosenthalIdeal`, `ContinuousLinearMap.isSurjective_rosenthalIdeal`: closedness, injectivity, and surjectivity of $\mathcal{R}$.
- `ContinuousLinearMap.weaklyCompactIdeal_le_rosenthalIdeal`: inclusion $\mathcal{W} \subseteq \mathcal{R}$.
- `ContinuousLinearMap.rosenthalBanachIdeal`, `ContinuousLinearMap.rosenthalBanachIdeal_toOperatorIdeal`: the Banach operator ideal $(\mathcal{R}, \|\cdot\|)$.
- `ContinuousLinearMap.rosenthalIdeal_id_complex_mem`, `ContinuousLinearMap.rosenthalIdeal_id_lp_one_notMem`: positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for the closed, injective, and surjective Banach operator ideal of Rosenthal operators. (9 declarations; Rosenthal 1974; Albiac & Kalton 2016)

**Sources**: [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Rosenthal 1974](https://doi.org/10.1073/pnas.71.6.2411), *A Characterization of Banach Spaces Containing l_1*; [Albiac & Kalton 2016](https://doi.org/10.1007/978-3-319-31557-7), *Topics in Banach Space Theory*


### Krein's theorem and balanced convex hulls in complex Banach spaces

`PaperLib.Analysis.BanachIdeal.WeakCompactHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/WeakCompactHull.lean) · 33 public theorems · 6 definitions · 865 lines

This file develops complex balanced convex hulls (`NormedSpace.complexAbsConvexHull`) and relatively weakly compact sets (`NormedSpace.IsWeaklyCompactSet`) in complex normed and Banach spaces, proving **Krein's theorem**: the closed balanced convex hull of a relatively weakly compact subset of a complex Banach space is again relatively weakly compact.

**Main declarations**

- `NormedSpace.complexAbsConvexHull`, `NormedSpace.complexAbsConvexHull_def`, `NormedSpace.subset_complexAbsConvexHull`, `NormedSpace.balanced_complexAbsConvexHull`, `NormedSpace.convex_complexAbsConvexHull`, `NormedSpace.complexAbsConvexHull_min`: definition and hull API for `convexHull ℝ (balancedHull ℂ s)`.
- `NormedSpace.totallyBounded_complexAbsConvexHull`, `NormedSpace.isCompact_closure_complexAbsConvexHull`, `NormedSpace.isSeparable_closure_complexAbsConvexHull`: permanence of total boundedness, compactness of the closure, and separability.
- `NormedSpace.IsWeaklyCompactSet`, `NormedSpace.isWeaklyCompactSet_def`, `NormedSpace.isWeaklyCompactSet_iff`: relative weak compactness in complex normed spaces.
- `NormedSpace.IsWeaklyCompactSet.closure_complexAbsConvexHull`: **Krein's theorem**, via Eberlein–Šmulian, separable reduction, weak-star metrizability of `C(K₀, ℝ)*` and `F₀*`, Riesz–Markov–Kakutani representation, dominated convergence, and Krein–Šmulian.
- `ContinuousLinearMap.isCompactOperator_iff_totallyBounded_of_hull`, `ContinuousLinearMap.isCompactOperator_iff_isCompact_closure_of_hull`, `ContinuousLinearMap.isWeaklyCompact_iff_isWeaklyCompactSet_of_hull`, `ContinuousLinearMap.isSeparable_image_closedBall_iff_of_hull`: operator-hull transfer equivalences.
- `ContinuousLinearMap.id_lp_two_isWeaklyCompact_hull_witness`, `ContinuousLinearMap.rankOne_lp_two_hull_witness`: concrete witnesses on `lp (fun _ : ℕ ↦ ℂ) 2`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for complex balanced convex hulls, relatively weakly compact sets, and Krein's theorem in complex Banach spaces. (33 declarations; Megginson 1998; Brezis 2010)

**Sources**: [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Weighted Banach Spaces of Holomorphic Functions and Linearization

`PaperLib.Analysis.BanachIdeal.WeightedHolomorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BanachIdeal/WeightedHolomorphic.lean) · 58 public theorems · 23 definitions · 1,420 lines

Weighted Banach spaces $\mathcal{H}_v(U, F)$ of holomorphic mappings on an open subset $U$ of a complex normed space $E$ with values in a complex normed space $F$, together with their geometric predual $\mathcal{G}_v(U) \subseteq \mathcal{H}_v(U)^*$ and canonical linearization $T_f \in \mathcal{L}(\mathcal{G}_v(U), F)$ (`BieSum-93`; `BonDomLin-01`; `GupBaw-16`).

**Main declarations**

- `WeightedHolomorphicFunctions.HolomorphicWeight`: strictly positive continuous weight $v : U \to (0, \infty)$ on an open set $U \subseteq E$.
- `WeightedHolomorphicFunctions.WeightedHolomorphic`: the space $\mathcal{H}_v(U, F)$ of holomorphic maps $f : U \to F$ with finite weighted supremum norm $\|f\|_v = \sup_{x \in U} v(x) \|f(x)\|$, complete whenever $F$ is complete.
- `WeightedHolomorphicFunctions.postcomp`, `WeightedHolomorphicFunctions.smulLeft`, `WeightedHolomorphicFunctions.compHolomorphic`: postcomposition with bounded linear operators, rank-one scalar products $h \cdot y$, and weighted holomorphic pullback.
- `WeightedHolomorphicFunctions.evalFunctional`, `WeightedHolomorphicFunctions.geometricPredual`, `WeightedHolomorphicFunctions.canonicalMap`: point evaluation functionals $\delta_x \in \mathcal{H}_v(U)^*$, the closed subspace $\mathcal{G}_v(U) = \overline{\mathrm{span}_{\mathbb{C}}\{\delta_x : x \in U\}}$, and the universal map $\Delta_v \in \mathcal{H}_v(U, \mathcal{G}_v(U))$ with $\|\Delta_v\|_v \le 1$.
- `WeightedHolomorphicFunctions.predualDualEquiv`: the isometric isomorphism $J_v : \mathcal{H}_v(U) \simeq_{\mathrm{li}} \mathcal{G}_v(U)^*$, together with norm attainment $g_x(x) = \|\delta_x\|$ (`WeightedHolomorphicFunctions.exists_norm_attaining_evalFunctional`).
- `WeightedHolomorphicFunctions.linearization`, `WeightedHolomorphicFunctions.linearizationEquiv`: unique continuous linear operator $T_f \in \mathcal{L}(\mathcal{G}_v(U), F)$ satisfying $T_f \circ \Delta_v = f$ and $\|T_f\| = \|f\|_v$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weighted Banach spaces of holomorphic functions, associated weights, and geometric preduals. (58 declarations; Bierstedt & Summers 1993; Bierstedt, Bonet & Taskinen 1998; Bonet, Domański, Lindström & Taskinen 1998; Montes-Rodríguez 2000)

**Sources**: [Dineen 1999](https://doi.org/10.1007/978-1-4471-0869-6), *Complex Analysis on Infinite Dimensional Spaces*; [Defant & Floret 1993](https://doi.org/10.1016/s0304-0208(08)x7019-7), *Tensor Norms and Operator Ideals*; [Bierstedt & Summers 1993](https://doi.org/10.1017/s1446788700036983), *Biduals of weighted Banach spaces of analytic functions*; [Bierstedt, Bonet & Taskinen 1998](https://doi.org/10.4064/sm-127-2-137-168), *Associated weights and spaces of holomorphic functions*; [Bonet, Domański, Lindström & Taskinen 1998](https://doi.org/10.1017/s1446788700001336), *Composition operators between weighted Banach spaces of analytic functions*; [Montes-Rodríguez 2000](https://doi.org/10.1112/s0024610700008875), *Weighted Composition Operators on Weighted Banach Spaces of Analytic Functions*


