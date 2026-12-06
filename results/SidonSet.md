# Sidon Set

Area `PaperLib.Analysis.SidonSet` of DeepMind's PaperLib: 8 modules, 172 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 81 | Harmonic-Analytic Sidon Sets, $\Lambda(p)$ Spaces, and Structural Symmetries |
| `Pisier` | 11 | Pisier's Subgaussian $\Lambda(p)$ Characterization and Drury's Union Theorem |
| `RiderDerandomization` | 4 | Rider's De-randomization from Steinhaus Random Sidon to Sidon Sets |
| `Rudin` | 23 | Rudin's Subgaussian $\Lambda(p)$ Theorem and Dissociate Riesz-Product Witnesses |
| `Sharpness` | 7 | Sharpness of All-Exponent Quantification: A Non-Sidon $\Lambda(4)$ Sumset |
| `SteinhausContraction` | 17 | Gaussian-to-Steinhaus Randomization Contraction on the Unit Torus |
| `SteinhausDiscretization` | 17 | Cube Discretization, Hahn–Banach Weight Extraction, and Steinhaus Riesz Kernels |
| `SubgaussianTail` | 12 | Subgaussian Increment Tails and Gaussian Random Sidon Bounds |

### Harmonic-Analytic Sidon Sets, $\Lambda(p)$ Spaces, and Structural Symmetries

`PaperLib.Analysis.SidonSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/Basic.lean) · 81 public theorems · 9 definitions · 816 lines

Flags: 1 formalization caveat

This module develops the foundational standard Lean axioms harmonic-analytic framework for Sidon sets and $\Lambda(p)$ sets on the integer frequency lattice `d → ℤ` dual to the $d$-dimensional unit torus `UnitAddTorus d = (ℝ / ℤ)^d` equipped with its normalized Haar probability measure `UnitAddTorus.haarMeasure d`.

**Main declarations**

- `UnitAddTorus.haarMeasure`, `UnitAddTorus.trigPolyMap`, `UnitAddTorus.torusLpNorm`: normalized Haar probability measure, trigonometric polynomials $\sum_{\xi \in F} c_\xi e_\xi$, Fourier orthogonality, Parseval identity `UnitAddTorus.integral_norm_sq_trigPolyMap`, and $L^p(\mathbb{T}^d)$ norms with monotonicity in `p` and Minkowski's triangle inequality.
- `UnitAddTorus.IsSidonSetWith`, `UnitAddTorus.IsSidonSet`, `UnitAddTorus.IsLambdaSetWith`, `UnitAddTorus.IsLambdaSet`, `UnitAddTorus.HasSubgaussianLambdaWith`, `UnitAddTorus.HasSubgaussianLambda`: Sidon sets, $\Lambda(p)$ sets, subgaussian $\Lambda(p)$ growth, monotonicity, finite-set admissibility, frequency insertion, invariance under translation, negation, and coordinate bijections, and Minkowski finite-union closure for `HasSubgaussianLambda`.

**Literature-linked results**

- *theorem, close match* — Proves orthogonality of torus characters, Sidon-to-Lambda(p) monotonicity, translation and reflection invariance, and finite-union stability. (81 declarations; Rudin 1990; Dales, Aiena, Eschmeier et al. 2003)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Rudin 1960](https://doi.org/10.1512/iumj.1960.9.59013), *Trigonometric Series with Gaps*; [Dales, Aiena, Eschmeier et al. 2003](https://doi.org/10.1017/cbo9780511615429), *Introduction to Banach Algebras, Operators, and Harmonic Analysis*


### Pisier's Subgaussian $\Lambda(p)$ Characterization and Drury's Union Theorem

`PaperLib.Analysis.SidonSet.Pisier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/Pisier.lean) · 11 public theorems · 0 definitions · 170 lines

This module proves Pisier's 1978/1981 converse to Rudin's theorem unconditionally under standard Lean axioms across arbitrary finite-dimensional tori `UnitAddTorus d = (ℝ / ℤ)^d`, yielding the Rudin–Pisier characterization of Sidon sets and Drury's finite-union theorem:

1. **Zero-dimensional base case and single-exponent sharpness**:
- `UnitAddTorus.isSidonSet_iff_hasSubgaussianLambda_fin_zero`: equivalence between `IsSidonSet` and `HasSubgaussianLambda` on `Fin 0 → ℤ`.
- `UnitAddTorus.exists_infinite_isLambdaSetWith_four_not_isSidonSet`: existence of an infinite $\Lambda(4)$ set with constant `Real.sqrt 2` in `d → ℤ` (`[Nonempty d]`) that is not a Sidon set.
2. **Pisier's subgaussian $\Lambda(p)$ converse (`\label{thm:sidon-pisier}`)**:
- Combining `PaperLib.Analysis.SidonSet.SubgaussianTail`, `PaperLib.Analysis.SidonSet.SteinhausContraction`, and `PaperLib.Analysis.SidonSet.RiderDerandomization` on `S \ {0}` with `UnitAddTorus.IsSidonSetWith.insert` at `0` yields:
- `UnitAddTorus.HasSubgaussianLambdaWith.isSidonSetWith` (explicit Sidon constant)
- `UnitAddTorus.HasSubgaussianLambda.isSidonSet` (for arbitrary `[Fintype d]`)
- `UnitAddTorus.pisier_isSidonSet_of_hasSubgaussianLambda_fin` (for `Fin n → ℤ`).
3. **Rudin–Pisier equivalence and Drury's finite-union theorem**:
- `UnitAddTorus.isSidonSet_iff_hasSubgaussianLambda`: Rudin–Pisier equivalence for arbitrary finite index types `d`.
- `UnitAddTorus.IsSidonSet.union`, `UnitAddTorus.IsSidonSet.biUnion`, `UnitAddTorus.IsSidonSet.biUnion_finset`, `UnitAddTorus.IsSidonSet.iUnion`: Drury's 1970 finite-union closure theorem for Sidon sets deduced via Minkowski union closure of subgaussian $\Lambda(p)$ sets.
- `UnitAddTorus.not_hasSubgaussianLambda_evenOddPowFiveSumSet`: failure of subgaussian $\Lambda(p)$ growth on the $\Lambda(4)$ base-$5$ even–odd sumset.

**Main declarations**

- `UnitAddTorus.isSidonSet_iff_hasSubgaussianLambda_fin_zero`
- `UnitAddTorus.exists_infinite_isLambdaSetWith_four_not_isSidonSet`
- `UnitAddTorus.HasSubgaussianLambdaWith.isSidonSetWith`
- `UnitAddTorus.HasSubgaussianLambda.isSidonSet`
- `UnitAddTorus.pisier_isSidonSet_of_hasSubgaussianLambda_fin`
- `UnitAddTorus.isSidonSet_iff_hasSubgaussianLambda`
- `UnitAddTorus.IsSidonSet.union`, `UnitAddTorus.IsSidonSet.biUnion`, `UnitAddTorus.IsSidonSet.biUnion_finset`, `UnitAddTorus.IsSidonSet.iUnion`
- `UnitAddTorus.not_hasSubgaussianLambda_evenOddPowFiveSumSet`

**Literature-linked results**

- *theorem, close match* — Proves Pisier's converse equating Sidon sets with subgaussian Lambda(p) sets, establishes finite-union stability via Rider de-randomization, and separates Sidon sets from Lambda(4) sets. (11 declarations; Pisier 1983; Bourgain 1983; Marcus & Pisier 1984)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Pisier 1983](https://doi.org/10.1090/s0273-0979-1983-15092-9), *Arithmetic characterizations of Sidon sets*; [Bourgain 1983](https://doi.org/10.24033/bsmf.1996), *Propriétés de décomposition pour les ensembles de Sidon*; [Marcus & Pisier 1984](https://doi.org/10.1007/bf02392199), *Characterizations of almost surely continuous p-stable random Fourier series and strongly stationary processes*


### Rider's De-randomization from Steinhaus Random Sidon to Sidon Sets

`PaperLib.Analysis.SidonSet.RiderDerandomization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/RiderDerandomization.lean) · 4 public theorems · 1 definitions · 887 lines

This module proves Rider's 1975 de-randomization theorem (in Pisier's 1978/1981 Drury–Riesz product formulation) on arbitrary finite-dimensional unit tori `UnitAddTorus d = (ℝ / ℤ)^d`:

1. **Hahn–Banach weights and Steinhaus Riesz kernel**: imported from `PaperLib.Analysis.SidonSet.SteinhausDiscretization`.
2. **Finite Bessel estimate and Rider–Drury functional**: pairing two bounded weight families `μ₁, μ₂ : UnitAddTorus F → ↥D → ℂ` with `steinhausRieszKernel r` along the character homomorphism $\varphi_F \colon \mathbb{T}^d \to \mathbb{T}^F$ and bounding off-diagonal ternary frequencies via Bessel's and Cauchy–Schwarz's inequalities converts any Steinhaus random Sidon bound with constant $B$ into a deterministic Sidon bound with constant `UnitAddTorus.riderSidonConst B`.

**Main declarations**

- `UnitAddTorus.riderSidonConst`, `UnitAddTorus.riderSidonConst_def`, `UnitAddTorus.riderSidonConst_pos`
- `UnitAddTorus.IsSteinhausRandomSidonWith.isSidonSetWith`
- `UnitAddTorus.IsSteinhausRandomSidon.isSidonSet`

**Literature-linked results**

- *theorem, close match* — Proves positivity of riderSidonConst and deduces IsSidonSetWith and IsSidonSet from IsSteinhausRandomSidonWith on arbitrary finite-dimensional unit tori. (4 declarations; Rider 1975; Bourgain 1985)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Rider 1975](https://doi.org/10.1215/s0012-7094-75-04264-7), *Randomly continuous functions and Sidon sets*; [Bourgain 1985](https://doi.org/10.5802/aif.1003), *Sidon sets and Riesz products*


### Rudin's Subgaussian $\Lambda(p)$ Theorem and Dissociate Riesz-Product Witnesses

`PaperLib.Analysis.SidonSet.Rudin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/Rudin.lean) · 23 public theorems · 3 definitions · 886 lines

This module proves Rudin's 1960 theorem that every Sidon set `S ⊆ (d → ℤ)` satisfies the subgaussian $\Lambda(p)$ growth estimate $\|P\|_{L^p} \le K C \sqrt{p}\,\|P\|_{L^2}$ for all `p > 2`, together with the Riesz product theorem for dissociate sets and canonical infinite and negative witnesses.

**Main declarations**

- `UnitAddTorus.rudinSubgaussianConst`, `UnitAddTorus.IsSidonSetWith.torusLpNorm_le_rademacher`, `UnitAddTorus.exists_sign_torusLpNorm_two_mul_le`, `UnitAddTorus.IsSidonSetWith.hasSubgaussianLambdaWith`, `UnitAddTorus.IsSidonSet.hasSubgaussianLambda`: duality step, discrete Rademacher Khintchine inequality for even exponents, and Rudin's theorem with explicit constant $4 \sqrt{e} C$.
- `UnitAddTorus.IsDissociateSet`, `UnitAddTorus.IsDissociateSet.isSidonSetWith_two`, `UnitAddTorus.IsDissociateSet.isSidonSetWith_four`, `UnitAddTorus.IsDissociateSet.isSidonSet`: dissociate frequency sets and Riesz-product proof that every dissociate set is Sidon with constant `2` (and hence `4`).
- `UnitAddTorus.lacunaryPowThreeSet`, `UnitAddTorus.isSidonSet_lacunaryPowThreeSet`, `UnitAddTorus.hasSubgaussianLambda_lacunaryPowThreeSet`, `UnitAddTorus.not_hasSubgaussianLambda_univ`, `UnitAddTorus.not_isSidonSet_univ`: infinite lacunary witness $\{3^k e_{i_0} : k \in \mathbb{N}\}$ and Dirichlet-kernel $L^4 / L^2$ non-example showing `(Set.univ : Set (d → ℤ))` is neither subgaussian $\Lambda(p)$ nor Sidon.

**Literature-linked results**

- *theorem, close match* — Establishes Rademacher comparison and L^{2m} bounds yielding HasSubgaussianLambda for Sidon sets, and proves lacunaryPowThreeSet is an infinite Sidon set. (23 declarations; Rudin 1960; Rudin 1990)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Rudin 1960](https://doi.org/10.1512/iumj.1960.9.59013), *Trigonometric Series with Gaps*


### Sharpness of All-Exponent Quantification: A Non-Sidon $\Lambda(4)$ Sumset

`PaperLib.Analysis.SidonSet.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/Sharpness.lean) · 7 public theorems · 4 definitions · 477 lines

This module constructs under standard Lean axioms an infinite subset of `d → ℤ`—the base-$5$ even–odd sumset $\{(5^{2j} + 5^{2k + 1})\delta_{i_0} : j, k \in \mathbb{N}\}$—that is unconditionally a $\Lambda(4)$ set with constant $\sqrt{2}$, yet fails to be a Sidon set. This demonstrates that boundedness of the $\Lambda(p)$ constant at a single exponent $p = 4 > 2$ does not imply the Sidon property, so the quantification over all $p > 2$ with $O(\sqrt{p})$ growth in Pisier's theorem is essential.

**Main declarations**

- `UnitAddTorus.evenOddPowFiveSumSet`: the frequency set of vectors vanishing outside `i₀` with `i₀`-coordinate $5^{2j} + 5^{2k + 1}$ (`j k : ℕ`).
- `UnitAddTorus.evenOddPowFiveSumSet_infinite`: `evenOddPowFiveSumSet i₀` is infinite.
- `UnitAddTorus.isLambdaSetWith_four_evenOddPowFiveSumSet`, `UnitAddTorus.isLambdaSet_four_evenOddPowFiveSumSet`: `evenOddPowFiveSumSet i₀` is a $\Lambda(4)$ set with constant `Real.sqrt 2`.
- `UnitAddTorus.not_isSidonSet_evenOddPowFiveSumSet`: `evenOddPowFiveSumSet i₀` is not a Sidon set (proved via $2^m \times 2^m$ Walsh–Hadamard sign matrices).

**Literature-linked results**

- *theorem, close match* — Proves evenOddPowFiveSumSet is infinite and belongs to Lambda(4) via bounded 2-fold representation multiplicity while failing the Sidon property. (7 declarations; Rudin 1960; Cartwright & McMullen 1981)

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Erdös & Turán 1941](https://doi.org/10.1112/jlms/s1-16.4.212), *On a Problem of Sidon in Additive Number Theory, and on some Related Problems*; [Rudin 1960](https://doi.org/10.1512/iumj.1960.9.59013), *Trigonometric Series with Gaps*; [Cartwright & McMullen 1981](https://doi.org/10.2140/pjm.1981.96.301), *A structural criterion for the existence of infinite Sidon sets*


### Gaussian-to-Steinhaus Randomization Contraction on the Unit Torus

`PaperLib.Analysis.SidonSet.SteinhausContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/SteinhausContraction.lean) · 17 public theorems · 6 definitions · 789 lines

Flags: 1 formalization caveat

This module defines the Steinhaus random Sidon property on `UnitAddTorus d` and proves the contraction step connecting Pisier's Gaussian random Sidon inequality to Steinhaus random Fourier series:

1. **Steinhaus coordinates and random Sidon predicate**: for finite `F ⊆ (d → ℤ)` and `t : UnitAddTorus F`, `UnitAddTorus.steinhausCoord F t ξ` equals the unit-modulus Steinhaus phase `e^{2π i t_ξ}` for `ξ ∈ F` and `0` otherwise. A set `S` satisfies `UnitAddTorus.IsSteinhausRandomSidonWith S B` if every finite `S`-polynomial satisfies $\sum_{\xi \in F} \|c_\xi\| \le B\,\mathbb{E}_t\bigl\|\sum_{\xi \in F} \omega_\xi(t)\,c_\xi\,e_\xi\bigr\|_\infty$.
2. **Coordinatewise rotation invariance and Gaussian truncation**: rotating each 2D Gaussian pair `(g (ξ, 0), g (ξ, 1))` by `steinhausCoord F t ξ` defines a linear isometry equivalence of `EuclideanSpace ℝ (F × Fin 2)` preserving `stdGaussian`. Truncating the complex Gaussian weights at height `M = 16 * gaussianSidonConst C` leaves an `L²` tail contributing at most `(1 / 8) * ∑ ξ ∈ F, ‖c ξ‖`.
3. **Convexity contraction to extreme Steinhaus phases**: representing any complex multiplier `|b_ξ| ≤ 1` as the midpoint of two unit-modulus circle points and shifting `t` along Haar measure `haarMeasure F` proves by induction over `F` that bounded multipliers contract under Steinhaus expectation, yielding `UnitAddTorus.HasSubgaussianLambdaWith.steinhaus_random_sidon`.

**Main declarations**

- `UnitAddTorus.steinhausCoord`, `UnitAddTorus.steinhausCoord_def`
- `UnitAddTorus.IsSteinhausRandomSidonWith`, `UnitAddTorus.IsSteinhausRandomSidon`
- `UnitAddTorus.steinhausSidonConst`, `UnitAddTorus.steinhausSidonConst_pos`
- `UnitAddTorus.HasSubgaussianLambdaWith.steinhaus_random_sidon`
- `UnitAddTorus.HasSubgaussianLambda.steinhaus_random_sidon`

**Literature-linked results**

- *theorem, close match* — Proves Steinhaus-Gaussian contraction bounds and derives IsSteinhausRandomSidonWith from subgaussian Lambda(p) hypotheses. (17 declarations; Marcus & Pisier 1984; Pisier 1983)

**Sources**: [Muscalu & Schlag 2013](https://doi.org/10.1017/cbo9781139047081), *Classical and Multilinear Harmonic Analysis*; [Marcus & Pisier 1984](https://doi.org/10.1007/bf02392199), *Characterizations of almost surely continuous p-stable random Fourier series and strongly stationary processes*; [Salem & Zygmund 1947](https://doi.org/10.1073/pnas.33.11.333), *On Lacunary Trigonometric Series*; [Pisier 1983](https://doi.org/10.1090/s0273-0979-1983-15092-9), *Arithmetic characterizations of Sidon sets*


### Cube Discretization, Hahn–Banach Weight Extraction, and Steinhaus Riesz Kernels

`PaperLib.Analysis.SidonSet.SteinhausDiscretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/SteinhausDiscretization.lean) · 17 public theorems · 12 definitions · 1,315 lines

Flags: 2 formalization caveats

This module develops the two harmonic-analytic tools underlying Rider's 1975 de-randomization theorem (in Pisier's 1978/1981 Drury–Riesz product formulation) on finite-dimensional unit tori `UnitAddTorus d = (ℝ / ℤ)^d`:

1. **Cube discretization and finite-dimensional Hahn–Banach extraction**: partitioning `UnitAddTorus F` into $L^{|F|}$ cubes and pairing a Steinhaus random Sidon inequality with a norm-dominating finite torus net `D : Finset (UnitAddTorus d)` (with constant `C ≥ 0`) via `exists_extension_of_le_sublinear` produces measurable `D`-supported weights `μ : UnitAddTorus F → ↥D → ℂ` with total variation at most `(C / (1 - η)) * max B 0` whose Steinhaus-averaged Fourier transforms approximate any bounded target sequence on `F` within `ε > 0` (`UnitAddTorus.exists_steinhaus_hahn_banach_weights_general`), together with its specialization `UnitAddTorus.exists_steinhaus_hahn_banach_weights` at `(C, η, ε) = (2, 1 / 4, 1 / 16)`.
2. **Steinhaus Riesz product kernel**: for any finite index type `ι` (`[Fintype ι]`) and parameter `0 < r ≤ 1`, the trigonometric polynomial kernel $K_r(u) = r^{-1}\bigl((R_1(u) - 1) + i(R_2(u) - 1)\bigr)$ on `UnitAddTorus ι` satisfies `\|K_r\|_{L^1(\mathbb{T}^\iota)} \le 4 / r` and expands over ternary frequencies `steinhausRieszFreq ε : ι → ℤ` (`{-1, 0, 1}^ι`) with `k_r(0) = 0`, `k_r(+e_η) = 1`, `k_r(-e_η) = 0`, and `‖k_r(ε)‖ ≤ r / 2` whenever at least two coordinates of `ε` are nonzero.

**Main declarations**

- `UnitAddTorus.exists_steinhaus_hahn_banach_weights_general`, `UnitAddTorus.exists_steinhaus_hahn_banach_weights`
- `UnitAddTorus.steinhausRieszFreq`, `UnitAddTorus.steinhausRieszFreq_def`, `UnitAddTorus.steinhausRieszFreq_injective`
- `UnitAddTorus.steinhausRieszSupportCard`, `UnitAddTorus.steinhausRieszSupportCard_def`
- `UnitAddTorus.steinhausRieszKernel`, `UnitAddTorus.steinhausRieszKernel_def`, `UnitAddTorus.continuous_steinhausRieszKernel`, `UnitAddTorus.integral_norm_steinhausRieszKernel_le`
- `UnitAddTorus.steinhausRieszCoeff`, `UnitAddTorus.steinhausRieszCoeff_def`, `UnitAddTorus.steinhausRieszKernel_eq_sum`, `UnitAddTorus.steinhausRieszCoeff_of_supportCard_zero`, `UnitAddTorus.steinhausRieszCoeff_single_two`, `UnitAddTorus.steinhausRieszCoeff_single_zero`, `UnitAddTorus.norm_steinhausRieszCoeff_of_two_le_supportCard`

**Literature-linked results**

- *theorem, close match* — Extracts bounded Hahn-Banach weights reproducing Fourier coefficients on Sidon sets and controls high-frequency Fourier coefficients of Steinhaus Riesz products. (16 declarations; Rider 1975; Bourgain 1985)

**Sources**: [Dales, Aiena, Eschmeier et al. 2003](https://doi.org/10.1017/cbo9780511615429), *Introduction to Banach Algebras, Operators, and Harmonic Analysis*; [Rider 1975](https://doi.org/10.1215/s0012-7094-75-04264-7), *Randomly continuous functions and Sidon sets*; [Bourgain 1985](https://doi.org/10.5802/aif.1003), *Sidon sets and Riesz products*


### Subgaussian Increment Tails and Gaussian Random Sidon Bounds

`PaperLib.Analysis.SidonSet.SubgaussianTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/SidonSet/SubgaussianTail.lean) · 12 public theorems · 8 definitions · 912 lines

Flags: 2 formalization caveats

Derives Talagrand-type subgaussian increment tails and Gaussian random Sidon lower bounds from `UnitAddTorus.HasSubgaussianLambdaWith` on arbitrary finite-dimensional tori `UnitAddTorus d`:

1. **Markov-moment subgaussian increment tail**: any subset $S \subseteq (d \to \mathbb{Z})$ satisfying `HasSubgaussianLambdaWith S C` yields `ProbabilityTheory.HasSubgaussianTailOn` for the real trigonometric process on `EuclideanSpace ℝ (F × Fin 2)`.
2. **Finite torus $\delta$-net**: explicit finite grid `torusGridFinset d M` on `UnitAddTorus d` approximating arbitrary points within $1/M$ per coordinate and giving uniform lower bounds on $\sup_{y \in D_M} \mathrm{Re}(P(x + y))$.
3. **Gaussian random Sidon inequality**: combining `ProbabilityTheory.integral_sup'_le_gamma2_of_centered`, `ProbabilityTheory.gamma2_le_const_mul_gaussianWidthFinset`, and `ProbabilityTheory.sudakov_fernique_le` shows that whenever `0 ∉ S` and `HasSubgaussianLambdaWith S C`, every $S$-polynomial satisfies $\sum_{\xi \in F} \|c_\xi\| \le K_{\mathrm{G}}(C)\, \mathbb{E}_g\bigl\|\sum_{\xi \in F} c_\xi G_\xi(g) e_\xi\bigr\|_\infty$ for i.i.d. complex standard normal coefficients $G_\xi(g) = g_{(\xi, 0)} + i\,g_{(\xi, 1)}$.

**Main declarations**

- `UnitAddTorus.torusGridPoint`, `UnitAddTorus.torusGridFinset`, `UnitAddTorus.torusGridFinset_nonempty`, `UnitAddTorus.mem_torusGridFinset`, `UnitAddTorus.exists_torusGridFinset_norm_le`
- `UnitAddTorus.complexGaussCoeff`, `UnitAddTorus.gaussianSidonConst`, `UnitAddTorus.gaussianSidonConst_pos`
- `UnitAddTorus.HasSubgaussianLambdaWith.gaussian_sidon`

**Literature-linked results**

- *theorem, close match* — Derives exponential tail bounds from subgaussian Lambda(p) estimates and deduces Gaussian random Fourier supremum lower bounds. (12 declarations; Marcus & Pisier 1984; Rudin 1990)

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Marcus & Pisier 1984](https://doi.org/10.1007/bf02392199), *Characterizations of almost surely continuous p-stable random Fourier series and strongly stationary processes*; [Salem & Zygmund 1947](https://doi.org/10.1073/pnas.33.11.333), *On Lacunary Trigonometric Series*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*


