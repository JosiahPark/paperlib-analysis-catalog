# Finite Field Restriction

Area `PaperLib.Analysis.FiniteFieldRestriction` of DeepMind's PaperLib: 16 modules, 511 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 137 | Foundations of Finite-Field Paraboloid Fourier Restriction |
| `Bilinear` | 39 | Epsilon-Removal and Three-Dimensional Bilinear Paraboloid Restriction |
| `FlatDiskConjecture` | 13 | Finite-Field Flat-Disk Restriction Conjecture, Geometry, and Endpoint Interpolation |
| `FourDimPillar` | 8 | Four-Dimensional Prime-Field Paraboloid Restriction Theorem and Sharpness |
| `GaussKernel` | 31 | Quadratic Gauss Sums, Paraboloid Kernel, and Six-Dimensional Additive Energy |
| `HighDimExtension` | 13 | High-Dimensional Paraboloid Fourier Extension and Bourgain Endpoint Bounds |
| `Kakeya` | 53 | Finite-Field Kakeya Maximal Operator and Elementary Bounds |
| `KakeyaPillar` | 6 | Ellenberg--Oberlin--Tao Finite-Field Kakeya Pillar and Paraboloid Interpolation |
| `ParaboloidEnergy` | 10 | High-Dimensional Paraboloid Additive Energy and Horizontal Slice Bounds |
| `ParaboloidThreeDim` | 30 | Three-Dimensional Paraboloid Fourier Restriction and Extension Bounds |
| `PrimeGridEnergy` | 2 | Prime-Field Planar Grid Energy and Intermediate-Regime Restriction Estimate |
| `PrimeGridIncidences` | 9 | Prime-Field Dyadic Grid Incidence Bounds |
| `PrimeThreeDim` | 10 | Prime-Field Three-Dimensional Paraboloid Fourier Restriction and Extension Bounds |
| `ThreeDimMaster` | 31 | Three-Dimensional Dyadic Decomposition, Master Bound, and Vinh Slice Estimate |
| `VarietyDuality` | 99 | Variety Fourier Extension Operators, Extended `L^p` Norms, Duality, and Interpolation |
| `VarietyRestriction` | 20 | General Stein--Tomas Estimate, Necessary Conditions, and `ZMod 3` Witnesses |

### Foundations of Finite-Field Paraboloid Fourier Restriction

`PaperLib.Analysis.FiniteFieldRestriction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/Basic.lean) · 137 public theorems · 14 definitions · 1,237 lines

Foundational definitions and analytic identities for Fourier restriction and extension on the paraboloid $P_{m + 1} = \{(\xi, \xi \cdot \xi) : \xi \in F^m\} \subset F^m \times F$ over a finite commutative ring $F$, equipped with counting measure on $F^m \times F$ and normalized surface measure $d\sigma$ assigning weight $|F|^{-m}$ to each point of $P_{m + 1}$.

**Main declarations**

- `FiniteFieldRestriction.dotProd`, `FiniteFieldRestriction.dotProdExt`, `FiniteFieldRestriction.coordSplitEquiv`: standard bilinear dot products on $F^m$ and $F^m \times F$ and the canonical coordinate-splitting equivalence $(F^m \times F) \simeq F^{m+1}$.
- `FiniteFieldRestriction.paraboloidLift`, `FiniteFieldRestriction.paraboloid`: the paraboloid graph map $\xi \mapsto (\xi, \xi \cdot \xi)$ and the finite paraboloid $P_{m + 1}$ of cardinality $|F|^m$.
- `FiniteFieldRestriction.ffFourier`, `FiniteFieldRestriction.ffConv`, `FiniteFieldRestriction.paraboloidExt`: discrete Fourier transform, additive convolution, Fourier-convolution identity, and the paraboloid Fourier extension operator $(f\,d\sigma)^\vee$.
- `FiniteFieldRestriction.ffLpNorm`, `FiniteFieldRestriction.paraboloidLpNorm`: counting-measure $L^r$ norms on finite types and normalized $L^r(P_{m + 1}, d\sigma)$ norms with homogeneity, Minkowski, Hölder, Cauchy--Schwarz, monotonicity, and support-bound APIs.
- `FiniteFieldRestriction.sliceAt`, `FiniteFieldRestriction.sliceEmbed`, `FiniteFieldRestriction.sliceSupport`, `FiniteFieldRestriction.paraboloidSliceLift`: horizontal slice restriction, embedding, support partition, and paraboloid lift.
- `FiniteFieldRestriction.sum_addChar_dotProdExt_eq_ite`, `FiniteFieldRestriction.sum_ffFourier_mul_star`, `FiniteFieldRestriction.sum_norm_ffFourier_sq`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le`: primitive character orthogonality, Plancherel/Parseval identities, and the Parseval $L^2 \to L^2$ restriction bound.
- `FiniteFieldRestriction.sum_paraboloidExt_mul_star_eq`, `FiniteFieldRestriction.ffFourier_bound_of_paraboloidExt_bound`, `FiniteFieldRestriction.paraboloidExt_bound_of_ffFourier_bound`, `FiniteFieldRestriction.paraboloidExt_bound_iff_ffFourier_bound`: exact adjoint identity and full extension--restriction duality for Hölder conjugate exponents.

**Literature-linked results**

- *theorem, close match* — Parseval-Plancherel identities, paraboloid Fourier decay, and slice decomposition estimates over finite fields. (137 declarations; Mockenhaupt & Tao 2004; Iosevich & Koh 2009; Koh & Shen 2012)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*; [Koh & Shen 2012](https://doi.org/10.4171/rmi/672), *Sharp extension theorems and Falconer distance problems for algebraic curves in two dimensional vector spaces over finite fields*


### Epsilon-Removal and Three-Dimensional Bilinear Paraboloid Restriction

`PaperLib.Analysis.FiniteFieldRestriction.Bilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/Bilinear.lean) · 39 public theorems · 6 definitions · 1,464 lines

Flags: 1 formalization caveat

Planar coordinate bridge between `Fin 2 → F` and `F × F`, the finite-field paraboloid epsilon-removal lemma (with its dual Fourier extension corollary) in arbitrary dimension $m + 1 \ge 2$, and the three-dimensional bilinear Mockenhaupt--Tao restriction decomposition relating horizontal slice kernel convolutions to planar rectangles, nondegenerate trapezoids, and the bilinear configuration bound $\mathcal{B}(A, B)$.

**Main declarations**

- `FiniteFieldRestriction.fin2EquivProd`, `FiniteFieldRestriction.dotProd_eq_dotProd2`, `FiniteFieldRestriction.planarSliceSupport`, `FiniteFieldRestriction.sum_card_planarSliceSupport`: canonical coordinate equivalence `(Fin 2 → F) ≃ F × F`, dot-product bridge to `FiniteFieldIncidence.dotProd2`, and planar slice support projection with cardinality partition.
- `FiniteFieldRestriction.epsRemovalExponent`, `FiniteFieldRestriction.epsRemovalConst`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_of_eps_bound`, `FiniteFieldRestriction.paraboloidExt_le_of_eps_bound`: pointwise-in-$F$ epsilon-removal lemma converting restricted-type bounds with $q^\varepsilon$ loss into uniform strong-type $L^s \to L^2(P_{m + 1}, d\sigma)$ restriction and dual $L^2(P_{m + 1}, d\sigma) \to L^r$ extension estimates with constants independent of $|F|$.
- `FiniteFieldRestriction.sliceConv`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_bilinear`, `FiniteFieldRestriction.ffLpNorm_four_sliceConv_pow_four_le_rectangleCount`, `FiniteFieldRestriction.ffLpNorm_two_sliceConv_mul_sq_le_trapezoidCount`, `FiniteFieldRestriction.ffLpNorm_two_sliceConv_mul_sq_le_bilinearConfigBound`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_reduced_bilinear`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_sum_rectangleCount_rpow_one_fourth`: horizontal slice kernel convolutions, the bilinear Mockenhaupt--Tao inequality, the linear rectangle bound, the off-diagonal bilinear trapezoid and $\mathcal{B}(G_z, G_{z'})$ bounds, and the reduced bilinear restriction inequality.

**Literature-linked results**

- *theorem, close match* — Bilinear L^2 estimates, L^p interpolation, and epsilon-removal reduction lemmas on finite-field paraboloids. (39 declarations; Mockenhaupt & Tao 2004; Lewko 2014; Lewko 2019)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Finite-Field Flat-Disk Restriction Conjecture, Geometry, and Endpoint Interpolation

`PaperLib.Analysis.FiniteFieldRestriction.FlatDiskConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/FlatDiskConjecture.lean) · 13 public theorems · 3 definitions · 748 lines

Flags: states conjecture(s)

Formalization of the $2d$-dimensional finite-field flat disk $V_d = \{(u, u \cdot u, v, u \cdot v) : u, v \in F^{d - 1}\} \subseteq F^{2d}$ ($d \ge 1$, with $V_0 = \{0\}$), the open finite-field flat-disk restriction conjecture, its equivalence with the convex-hull formulation over the Mockenhaupt--Tao volume and $(d - 1)$-plane necessary conditions, a proof that the conjectured endpoint $L^{2d / (d - 1)} \to L^{2d / (d - 1)}$ implies the full range via Riesz--Thorin interpolation and monotonicity under standard Lean axioms, and concrete $\mathbb{F}_3$ witnesses on $V_2 \subseteq \mathbb{F}_3^4$.

**Main declarations**

- `FiniteFieldRestriction.flatDiskLift`, `FiniteFieldRestriction.flatDiskFinset`, `FiniteFieldRestriction.mem_flatDiskFinset_zero_iff`, `FiniteFieldRestriction.mem_flatDiskFinset_succ_iff`, `FiniteFieldRestriction.mem_flatDiskFinset_iff`, `FiniteFieldRestriction.card_flatDiskFinset_succ`, `FiniteFieldRestriction.card_flatDiskFinset`, `FiniteFieldRestriction.flatDiskFinset_nonempty`: the flat disk $V_d \subseteq F^{2d}$ and its defining quadratic equations and cardinality $|F|^{2d - 2}$ ($d \ge 1$).
- `FiniteFieldRestriction.FlatDiskRestrictionConjecture`, `FiniteFieldRestriction.FlatDiskRestrictionConjecture_def`, `FiniteFieldRestriction.flatDiskRestrictionConjecture_iff_necessary_conds`, `FiniteFieldRestriction.necessary_conds_of_uniform_flatDisk_extensionBestConst`: the canonical open conjecture as a `Prop`, equivalence with the four-vertex convex-hull region, and derivation of the volume and $(d - 1)$-plane necessary exponents from uniform extension bounds.
- `FiniteFieldRestriction.flatDiskRestrictionConjecture_of_endpoint`: Riesz--Thorin interpolation and exponent-monotonicity reduction from the diagonal endpoint $(2d/(d-1), 2d/(d-1))$ under standard Lean axioms.
- `FiniteFieldRestriction.card_flatDiskFinset_zmod3`, `FiniteFieldRestriction.extensionBestConst_flatDiskFinset_zmod3`: concrete non-degeneracy witnesses on $V_2 \subseteq \mathbb{F}_3^4$ under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — States the open finite-field paraboloid/flat-disk Fourier restriction conjecture across finite fields of odd characteristic. (1 declaration; Mockenhaupt & Tao 2004; Iosevich & Koh 2009)
- *theorem, close match* — Flat-disk cardinality formulas, necessary Knapp exponent checks, and endpoint verified regimes. (13 declarations; Mockenhaupt & Tao 2004; Iosevich & Koh 2009; Rogers 2001)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*; [Rogers 2001](https://doi.org/10.1080/00029890.2001.11919808), *The Finite Field Kakeya Problem*


### Four-Dimensional Prime-Field Paraboloid Restriction Theorem and Sharpness

`PaperLib.Analysis.FiniteFieldRestriction.FourDimPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/FourDimPillar.lean) · 8 public theorems · 0 definitions · 349 lines

Unconditional formalization of the Rudnev--Shkredov four-dimensional prime-field paraboloid Fourier restriction theorem (`L^2(P_4, dσ) → L^3(𝔽_p^4)` uniformly over odd prime fields), its best-constant and extended-exponent corollaries, explicit finite-field estimates over `ZMod 3` and `ZMod 5`, and an isotropic-line sharpness theorem proving that no uniform `L^2(P_4, dσ) → L^r(𝔽_p^4)` extension bound holds over odd prime fields for any exponent `0 < r < 3`.

**Main declarations**

- `FiniteFieldRestriction.rudnev_shkredov_paraboloid_four_dim_prime`: Rudnev--Shkredov four-dimensional prime-field paraboloid extension theorem (`L^2 → L^3`).
- `FiniteFieldRestriction.paraboloidExt_dim_four_prime_three_le`, `FiniteFieldRestriction.extensionBestConst_paraboloidFinset_dim_four_prime_three_le`, `FiniteFieldRestriction.extensionBestConst_paraboloidFinset_dim_four_prime_le`: universe-polymorphic, best-constant, and `3 ≤ r` corollaries.
- `FiniteFieldRestriction.paraboloidExt_le_sqrt_card_of_two_le`, `FiniteFieldRestriction.paraboloidExt_dim_four_zmod3_three_le`, `FiniteFieldRestriction.paraboloidExt_dim_four_zmod5_three_le`: explicit single-field bounds over finite commutative rings and over `ZMod 3` and `ZMod 5`.
- `FiniteFieldRestriction.not_bddAbove_paraboloidExt_dim_four_prime_of_lt_three`: sharpness theorem showing unboundedness of `R*_{P_4}(2 → r)` over odd prime fields whenever `0 < r < 3`.

**Literature-linked results**

- *theorem, close match* — Four-dimensional paraboloid restriction bounds via Rudnev-Shkredov incidence energy methods over prime and general finite fields. (8 declarations; Rudnev & Shkredov 2018; Lewko 2019; Mockenhaupt & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Rudnev & Shkredov 2018](https://doi.org/10.1016/j.aim.2018.10.002), *On the restriction problem for discrete paraboloid in lower dimension*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*


### Quadratic Gauss Sums, Paraboloid Kernel, and Six-Dimensional Additive Energy

`PaperLib.Analysis.FiniteFieldRestriction.GaussKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/GaussKernel.lean) · 31 public theorems · 3 definitions · 1,384 lines

Flags: 1 formalization caveat

Quadratic Gauss sums over finite fields of odd characteristic, the explicit evaluation and uniform decay of the off-origin paraboloid surface kernel $K = (d\sigma)^\vee - \delta_0$, the Stein--Tomas $L^2$--$L^1$ restriction inequality, the horizontal slice $L^4$ kernel convolution estimate, the fourth-moment additive energy bound for the paraboloid extension operator, and the six-dimensional paraboloid additive energy bound.

**Main declarations**

- `FiniteFieldRestriction.quadGaussSum`, `FiniteFieldRestriction.quadGaussSum_eq_gaussSum`, `FiniteFieldRestriction.quadGaussSum_eq_quadraticChar_mul`, `FiniteFieldRestriction.quadGaussSum_mul_neg`, `FiniteFieldRestriction.norm_quadGaussSum_sq`, `FiniteFieldRestriction.norm_quadGaussSum_eq_sqrt_card`, `FiniteFieldRestriction.quadGaussSum_sq`, `FiniteFieldRestriction.quadGaussSum_pow_four`: quadratic Gauss sums, comparison with Mathlib's `gaussSum` for `quadraticChar`, scaling, modulus $|F|^{1/2}$, and square/fourth-power laws.
- `FiniteFieldRestriction.paraboloidKernel`, `FiniteFieldRestriction.paraboloidExt_one_zero`, `FiniteFieldRestriction.paraboloidExt_one_eq_add_paraboloidKernel`, `FiniteFieldRestriction.paraboloidKernel_of_snd_eq_zero`, `FiniteFieldRestriction.paraboloidKernel_of_snd_ne_zero`, `FiniteFieldRestriction.norm_paraboloidKernel_le`: the off-origin surface kernel $K = (d\sigma)^\vee - \delta_0$, its evaluation by completing the square, and its uniform $q^{-m/2}$ decay bound.
- `FiniteFieldRestriction.ofReal_paraboloidLpNorm_two_sq_eq`, `FiniteFieldRestriction.paraboloidLpNorm_two_sq_eq_add_conv_paraboloidKernel`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_add_ffLpNorm_one`: the $TT^*$ convolution identity and the Stein--Tomas $L^2$--$L^1$ restriction inequality.
- `FiniteFieldRestriction.ffConv_sliceEmbed_eq_zero_of_snd_eq`, `FiniteFieldRestriction.ffConv_sliceEmbed_eq_of_snd_ne`, `FiniteFieldRestriction.ffLpNorm_four_ffConv_sliceEmbed_le`, `FiniteFieldRestriction.ffLpNorm_four_ffConv_paraboloidKernel_le`: exact slice kernel evaluation and the horizontal slice $L^4$ convolution inequalities.
- `FiniteFieldRestriction.ffLpNorm_four_paraboloidExt_le_addEnergy`: fourth-moment extension bound in terms of `Finset.addEnergy`.
- `FiniteFieldRestriction.addEnergy_paraboloid_six_le`: the six-dimensional paraboloid additive energy bound over any finite field of odd characteristic.

**Literature-linked results**

- *theorem, close match* — Exact quadratic Gauss-sum modulus evaluations and L^4 Stein-Tomas kernel decay on finite-field paraboloids. (31 declarations; Mockenhaupt & Tao 2004; Iosevich & Koh 2009; Koh & Shen 2012)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*; [Koh & Shen 2012](https://doi.org/10.4171/rmi/672), *Sharp extension theorems and Falconer distance problems for algebraic curves in two dimensional vector spaces over finite fields*


### High-Dimensional Paraboloid Fourier Extension and Bourgain Endpoint Bounds

`PaperLib.Analysis.FiniteFieldRestriction.HighDimExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/HighDimExtension.lean) · 13 public theorems · 0 definitions · 1,412 lines

Fourier extension bounds on the paraboloid $P_{m + 1} = \{(\xi, \xi \cdot \xi) : \xi \in F^m\} \subset F^m \times F$ over finite fields $F$ of odd characteristic across all dimensions $d = m + 1 \ge 2$, proved under standard Lean axioms:

- **2D sharp $L^2 \to L^4$ extension (`m = 1`, `d = 2`)**: `paraboloidExt_dim_two_four_le` ($R^*_{P_2}(2 \to 4) \le 2^{1/4}$).
- **General odd-dimensional Stein--Tomas extension (`m ≥ 1`)**: `paraboloidExt_odd_dim_stein_tomas_le` proving $R^*_{P_{m + 1}}(2 \to r) \le \sqrt{2}$ for every $r \ge (2(m + 1) + 2)/m$ via `VarietyRestriction.extensionBestConst_two_le_stein_tomas`.
- **Six-dimensional paraboloid extension (`m = 5`, `d = 6`)**: `paraboloidExt_dim_six_8_3_add_le` proving $R^*_{P_6}(2 \to 8/3 + \varepsilon) \le C_\varepsilon$ for every $\varepsilon > 0$ via restricted-type bounds and epsilon-removal.
- **Bourgain dyadic level-set endpoint engine (zero $\varepsilon$ loss)**:
- `paraboloidExt_dim_four_28_9_le`: sharp $L^2(P_4, d\sigma) \to L^{28/9}(F^3 \times F)$ extension in dimension $4$ ($m = 3$).
- `paraboloidExt_high_dim_endpoint_le`, `paraboloidExt_even_dim_ge_eight_le`, `paraboloidExt_dim_4l_add_3_not_isSquare_le`: endpoint $L^2(P_{m + 1}, d\sigma) \to L^{(2(m + 1) + 4)/(m + 1)}(F^m \times F)$ extension for all $m \ge 6$ when $m$ is odd (all even dimensions $d \ge 8$) or $m \equiv 2 \pmod{4}$ with $-1 \notin (F^\times)^2$ (dimensions $d = 4\ell + 3 \ge 7$ with $-1$ non-square).
- **Nontrivial `ZMod 3` witnesses** in dimensions $d = 2, 4, 6, 7, 8$.

**Main declarations**

- `FiniteFieldRestriction.paraboloidExt_dim_two_four_le`: $d = 2$, $r = 4$ extension bound.
- `FiniteFieldRestriction.paraboloidExt_odd_dim_stein_tomas_le`: general Stein--Tomas bound for $r \ge (2(m + 1) + 2)/m$.
- `FiniteFieldRestriction.paraboloidExt_dim_six_8_3_add_le`: $d = 6$, $r = 8/3 + \varepsilon$ extension bound.
- `FiniteFieldRestriction.paraboloidExt_dim_four_28_9_le`: $d = 4$, $r = 28/9$ endpoint extension bound.
- `FiniteFieldRestriction.paraboloidExt_high_dim_endpoint_le`, `FiniteFieldRestriction.paraboloidExt_even_dim_ge_eight_le`, `FiniteFieldRestriction.paraboloidExt_dim_4l_add_3_not_isSquare_le`: high-dimensional endpoint extension bounds for $d \ge 8$ even and $d = 4\ell + 3 \ge 7$ ($-1 \notin (F^\times)^2$).
- `FiniteFieldRestriction.paraboloidExt_zmod3_dim2_four_le`, `FiniteFieldRestriction.paraboloidExt_zmod3_dim4_28_9_le`, `FiniteFieldRestriction.paraboloidExt_zmod3_dim6_8_3_add_le`, `FiniteFieldRestriction.paraboloidExt_zmod3_dim7_18_7_le`, `FiniteFieldRestriction.paraboloidExt_zmod3_dim7_8_3_le`, `FiniteFieldRestriction.paraboloidExt_zmod3_dim8_5_2_le`: `ZMod 3` witnesses.

**Literature-linked results**

- *theorem, close match* — Sharp higher-dimensional paraboloid restriction estimates across even and odd dimensions and characteristic-3 barriers. (13 declarations; Mockenhaupt & Tao 2004; Lewko 2014; Iosevich & Koh 2009)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*


### Finite-Field Kakeya Maximal Operator and Elementary Bounds

`PaperLib.Analysis.FiniteFieldRestriction.Kakeya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/Kakeya.lean) · 53 public theorems · 5 definitions · 1,253 lines

Flags: 2 formalization caveats

Foundational definitions and unconditional estimates under standard Lean axioms for the Kakeya maximal operator over a finite ring or finite field $F$ in dimension $d = m + 1 \ge 1$: non-horizontal affine lines $\ell(z_0, v) \subset F^m \times F$, the Kakeya maximal function $h^* : F^m \to \mathbb{R}$, extended-exponent norms $\| \cdot \|_{L^r(F^m, dv)}$ and $\| \cdot \|_{L^p(F^m \times F, dm)}$, the Kakeya best constants $K_{F, d}(p \to r)$, ring-equivalence invariance, the elementary endpoints $K_{F, d}(1 \to \infty) = 1$ and $K_{F, 1}(1 \to r) = 1$, the planar $d = 2$ Córdoba $L^2$ bound $K_{F, 2}(2 \to 2) \le \sqrt{2}$, sharpness lower bounds, prime-field unboundedness obstructions, and non-degeneracy witnesses over $\mathbb{F}_3$.

**Main declarations**

- `FiniteFieldRestriction.kakeyaLine`: non-horizontal affine line $\ell(z_0, v)$ in $F^m \times F$.
- `FiniteFieldRestriction.kakeyaMaximal`: Kakeya maximal function $h^*(v)$ on $F^m$.
- `FiniteFieldRestriction.kakeyaDirLpNorm`, `FiniteFieldRestriction.kakeyaDomLpNorm`: extended-exponent $L^r(F^m, dv)$ and $L^p(F^m \times F, dm)$ norms.
- `FiniteFieldRestriction.kakeyaBestConst`, `FiniteFieldRestriction.kakeyaBestConst_nonneg`, `FiniteFieldRestriction.kakeyaDirLpNorm_kakeyaMaximal_le`, `FiniteFieldRestriction.kakeyaBestConst_le_iff`, `FiniteFieldRestriction.kakeyaBestConst_congr_ringEquiv`: Kakeya best constants and ring-equivalence invariance.
- `FiniteFieldRestriction.kakeyaBestConst_one_top`, `FiniteFieldRestriction.kakeyaBestConst_dim_one_one`, `FiniteFieldRestriction.kakeyaBestConst_dim_one_le`, `FiniteFieldRestriction.kakeyaBestConst_planar_two_le`: elementary endpoints and the planar $L^2$ bound $K_{F, 2}(2 \to 2) \le \sqrt{2}$.
- `FiniteFieldRestriction.kakeyaBestConst_ge_const_one`, `FiniteFieldRestriction.kakeyaBestConst_ge_single_line`, `FiniteFieldRestriction.not_bddAbove_kakeyaBestConst_of_gt_dim`, `FiniteFieldRestriction.not_bddAbove_kakeyaBestConst_of_gt_line_exp`: sharpness lower bounds and prime-field unboundedness obstructions.

**Literature-linked results**

- *theorem, close match* — Finite-field Kakeya maximal norm monotonicity, polynomial-method bounds, and endpoint scaling relations. (53 declarations; Rogers 2001; Saraf & Sudan 2008; Ellenberg, Oberlin & Tao 2009; Mockenhaupt & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Rogers 2001](https://doi.org/10.1080/00029890.2001.11919808), *The Finite Field Kakeya Problem*; [Saraf & Sudan 2008](https://doi.org/10.2140/apde.2008.1.375), *Improved lower bound on the size of Kakeya sets over finite fields*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya Set and Maximal Conjectures for Algebraic Varieties over Finite Fields*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*


### Ellenberg--Oberlin--Tao Finite-Field Kakeya Pillar and Paraboloid Interpolation

`PaperLib.Analysis.FiniteFieldRestriction.KakeyaPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/KakeyaPillar.lean) · 6 public theorems · 1 definitions · 536 lines

Formalization of the Ellenberg--Oberlin--Tao finite-field Kakeya maximal estimate $K_{F, d}(d \to d) \le C_d$ ($d = m + 1 \ge 3$) proved under standard Lean axioms from `FiniteFieldIncidence.ellenberg_oberlin_tao_kakeya_maximal`, its universe-polymorphic finite-field interface covering all $d \ge 2$ ($m \ge 1$), and Riesz--Thorin interpolation against the $L^1 \to L^\infty$ endpoint $K_{F, d}(1 \to \infty) = 1$ under standard Lean axioms to obtain the paraboloid-critical Kakeya bounds $$K_{F, d}\Bigl(\frac{r}{r - 2} \longrightarrow \frac{r(d - 1)}{2}\Bigr) \le C_d^{2d / (r(d - 1))}$$ for all real $r \ge \frac{2d}{d - 1}$. Also records the $d = 2$ ($m = 1$) interpolated bound with explicit constant $(\sqrt{2})^{4 / r}$ for $r \ge 4$ proved under standard Lean axioms.

**Main declarations**

- `FiniteFieldRestriction.ellenberg_oberlin_tao_kakeya_maximal`: Ellenberg--Oberlin--Tao critical $L^d \to L^d$ Kakeya bound ($d = m + 1 \ge 3$) proved under standard Lean axioms.
- `FiniteFieldRestriction.kakeyaBestConst_self_le`: universe-polymorphic critical Kakeya bound for every $m \ge 1$ ($d = m + 1 \ge 2$).
- `FiniteFieldRestriction.kakeyaBestConst_paraboloid_interp_of_self_le`: Riesz--Thorin interpolation under standard Lean axioms deriving the paraboloid-critical Kakeya range from any critical $L^d \to L^d$ bound.
- `FiniteFieldRestriction.kakeyaBestConst_paraboloid_interp_dim_two_le`: $d = 2$ ($m = 1$) interpolated Kakeya estimate $K_{F, 2}(r / (r - 2) \to r / 2) \le (\sqrt{2})^{4 / r}$ ($r \ge 4$) under standard Lean axioms.
- `FiniteFieldRestriction.kakeyaBestConst_paraboloid_interp_le`: interpolated Kakeya maximal estimate for all $m \ge 1$ and $r \ge 2(m + 1)/m$.
- `FiniteFieldRestriction.kakeyaBestConst_paraboloid_interp_zmod3_six`: non-degeneracy witness over $\mathbb{F}_3$ at $r = 6$ under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Ellenberg-Oberlin-Tao Kakeya maximal estimate specialization and implication for paraboloid restriction bounds. (6 declarations; Ellenberg, Oberlin & Tao 2009; Lewko 2019; Saraf & Sudan 2008)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya Set and Maximal Conjectures for Algebraic Varieties over Finite Fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*; [Saraf & Sudan 2008](https://doi.org/10.2140/apde.2008.1.375), *Improved lower bound on the size of Kakeya sets over finite fields*


### High-Dimensional Paraboloid Additive Energy and Horizontal Slice Bounds

`PaperLib.Analysis.FiniteFieldRestriction.ParaboloidEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/ParaboloidEnergy.lean) · 10 public theorems · 0 definitions · 1,411 lines

Additive energy and horizontal-slice $L^4$ bounds for the paraboloid $P_{m + 1} = \{(\xi, \xi \cdot \xi) : \xi \in F^m\} \subset F^m \times F$ over finite fields $F$ of odd characteristic in arbitrary dimension:

- **2D exact fourth-moment energy bound (`m = 1`, `d = 2`)**: direct evaluation of `ffLpNorm 4 (paraboloidExt e f)` showing $\| (f\,d\sigma)^\vee \|_{L^4} \le 2^{1/4} \|f\|_{L^2}$ via character orthogonality and additive energy $E(P_2, P_2) \le 2 |F|^2$.
- **General `m`-dimensional hyperplane variance and non-isotropic triples** (`1 ≤ m`): variance bound for affine hyperplanes in $F^m$ and the Cauchy--Schwarz upper bound on non-isotropic orthogonal triples in $A^3$.
- **Isotropic cone Fourier decay and zero-distance pairs** (`1 ≤ m`): exact evaluation and uniform Fourier bound on the isotropic cone $C_0 = \{w \in F^m : w \cdot w = 0\}$ for both odd $m$ and elliptic even $m \equiv 2 \pmod{4}$ with $-1$ non-square in $F$, yielding the uniform upper bound $|F|^{-1} |A|^2 + |F|^{(m - 1)/2} |A|$ on isotropic pairs in $A \times A$.
- **Unified paraboloid additive energy** (`addEnergy_paraboloid_le`): for $1 \le m$ and either $m$ odd or $m \equiv 2 \pmod{4}$ with $-1 \notin (F^\times)^2$, $E[E, E] \le 2 (|F|^{-1} |E|^3 + |F|^{(m - 1)/2} |E|^2)$ for every $E \subseteq P_{m + 1}$.
- **Horizontal slice $L^4$ and restricted-type $L^2(P_{m + 1})$ restriction bounds**: slice-level $L^4$ kernel convolution estimate and the resulting restricted-type restriction estimate `paraboloidLpNorm_two_ffFourier_le_slice_energy`, together with nontrivial `ZMod 3` witnesses.

**Main declarations**

- `FiniteFieldRestriction.ffLpNorm_four_paraboloidExt_dim_two_le`: sharp $L^2 \to L^4$ paraboloid extension bound in dimension $2$ ($m = 1$) with constant $2^{1/4}$.
- `FiniteFieldRestriction.hyperplane_variance_le`, `FiniteFieldRestriction.nonisotropic_triples_le`: hyperplane incidence variance and non-isotropic orthogonal triple count bound for $1 \le m$.
- `FiniteFieldRestriction.isotropic_pairs_le`: isotropic pair count bound for $1 \le m$ when $m$ is odd or $m \equiv 2 \pmod{4}$ with $-1$ non-square.
- `FiniteFieldRestriction.addEnergy_paraboloid_le`: unified paraboloid additive energy bound for $E \subseteq P_{m + 1}$.
- `FiniteFieldRestriction.ffLpNorm_four_sliceConv_le`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_slice_energy`: slice $L^4$ convolution bound and restricted-type $L^2(P_{m + 1}, d\sigma)$ Fourier restriction bound for $2 \le m$.

**Literature-linked results**

- *theorem, close match* — Additive energy of finite-field paraboloid subsets, isotropic pair counting, and hyperplane variance bounds. (10 declarations; Rudnev & Shkredov 2018; Lewko 2014; Lewko 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Rudnev & Shkredov 2018](https://doi.org/10.1016/j.aim.2018.10.002), *On the restriction problem for discrete paraboloid in lower dimension*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Three-Dimensional Paraboloid Fourier Restriction and Extension Bounds

`PaperLib.Analysis.FiniteFieldRestriction.ParaboloidThreeDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/ParaboloidThreeDim.lean) · 30 public theorems · 2 definitions · 870 lines

Unconditional strong-type Fourier restriction and extension inequalities on the three-dimensional finite-field paraboloid $P_3 = \{(\xi, \xi \cdot \xi) : \xi \in F^2\} \subset F^2 \times F$ over finite fields $F$ of odd characteristic in which $-1$ is not a square:

- **Arbitrary finite fields** (`-1` not a square): five-regime table bound, restricted-type exponent $s_0 = 32 / 23$, strong-type restriction for $1 \le s < 32 / 23$, and strong-type extension $R^*_{P_3}(2 \to r) \le C_r$ for every $r > 32 / 9$ (including $18 / 5 - \varepsilon_0$ with $\varepsilon_0 = 1 / 45 > 0$) with constants depending only on $r$.
- **Ring-isomorphism transport**: invariance of `paraboloidExt`, `paraboloidLpNorm`, `ffLpNorm`, `IsSquare (-1)`, and `AddChar.IsPrimitive` under ring isomorphisms $\varphi : F \simeq+* F'$.
- **Witnesses and necessity**: active `ZMod 3` witness at $r = 4$, and an asymptotic isotropic-line Knapp counterexample over primes $p \equiv 1 \pmod{4}$ proving that `¬ IsSquare (-1)` is necessary for every extension bound $R^*_{P_3}(2 \to r) \lesssim_r 1$ with $0 < r < 4$.

**Main declarations**

- `FiniteFieldRestriction.arbitraryFieldTableTerm`, `FiniteFieldRestriction.arbitraryFieldTableTerm_def`, `FiniteFieldRestriction.arbitraryFieldTableTerm_zero_zero`, `FiniteFieldRestriction.arbitraryFieldTableTerm_nonneg`, `FiniteFieldRestriction.arbitraryFieldTableTerm_le_rpow_23_32`, `FiniteFieldRestriction.masterBoundRHS_le_regime_two`, `FiniteFieldRestriction.masterBoundRHS_le_regime_three`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_regime_one`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_regime_four`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_regime_five`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_arbitraryFieldTable_of_regular`, `FiniteFieldRestriction.arbitraryFieldTableConst`, `FiniteFieldRestriction.arbitraryFieldTableConst_def`, `FiniteFieldRestriction.arbitraryFieldTableConst_apply`, `FiniteFieldRestriction.arbitraryFieldTableConst_pos`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_arbitraryFieldTable`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_rpow_23_32`, `FiniteFieldRestriction.paraboloidLpNorm_ffFourier_le_of_lt_32_23`, `FiniteFieldRestriction.paraboloidExt_le_of_gt_32_9`, `FiniteFieldRestriction.paraboloidExt_three_dim_le_of_gt_32_9`, `FiniteFieldRestriction.exists_eps_paraboloidExt_three_dim_le_18_5_sub`: five-regime arbitrary-field table and unconditional $r > 32 / 9$ (and $18 / 5 - \varepsilon_0$) extension theorems.
- `FiniteFieldRestriction.ringChar_ne_two_of_not_isSquare`, `FiniteFieldRestriction.isSquare_neg_one_ringEquiv_iff`, `FiniteFieldRestriction.isPrimitive_compRingEquiv_iff`, `FiniteFieldRestriction.dotProd_comp_ringEquiv`, `FiniteFieldRestriction.dotProdExt_comp_ringEquiv`, `FiniteFieldRestriction.paraboloidExt_comp_ringEquiv`, `FiniteFieldRestriction.ffLpNorm_comp_equiv`, `FiniteFieldRestriction.paraboloidLpNorm_comp_ringEquiv`, `FiniteFieldRestriction.paraboloidExt_bound_of_ringEquiv`: ring-isomorphism transport API.
- `FiniteFieldRestriction.paraboloidExt_zmod3_four`, `FiniteFieldRestriction.exists_isotropicLine_paraboloidExt_counterexample`: nontrivial `ZMod 3` witness and necessity counterexample for `¬ IsSquare (-1)`.

**Literature-linked results**

- *theorem, close match* — Arbitrary-field 3D paraboloid L^p extension estimates via Stevens-de Zeeuw incidence geometry. (30 declarations; Lewko 2014; Stevens & de Zeeuw 2017; Mockenhaupt & Tao 2004; Lewko 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Prime-Field Planar Grid Energy and Intermediate-Regime Restriction Estimate

`PaperLib.Analysis.FiniteFieldRestriction.PrimeGridEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/PrimeGridEnergy.lean) · 2 public theorems · 4 definitions · 763 lines

Unconditional (under standard Lean axioms) prime-field intermediate-regime bound on $\|\widehat{g}\|_{L^2(P_3, d\sigma)}$ over prime fields `ZMod p` in which `-1` is not a square ($p \equiv 3 \pmod{4}$). By combining the dyadic grid intersection estimate from `PrimeGridIncidences` with the Stevens--de Zeeuw rich-line bound and Vinh's point--line incidence bound, we prove the log-free `99 / 41` planar rectangle estimate on `|A| ≤ p ^ (26 / 21)` and deduce the analytic intermediate-regime estimate for `ffFourier e g`.

**Main declarations**

- `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_prime_regime_two`: unconditional intermediate prime-field bound on `paraboloidLpNorm 2 (ffFourier e g)` over `ZMod p` when `-1` is not a square.
- `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_zmod3_prime_regime_two`: active `ZMod 3` witness instantiating `paraboloidLpNorm_two_ffFourier_le_prime_regime_two`.

**Literature-linked results**

- *theorem, close match* — Prime-field grid additive-energy bounds supporting sharp 3D restriction estimates. (2 declarations; Rudnev & Shkredov 2018; Stevens & de Zeeuw 2017; Lewko 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Rudnev & Shkredov 2018](https://doi.org/10.1016/j.aim.2018.10.002), *On the restriction problem for discrete paraboloid in lower dimension*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Prime-Field Dyadic Grid Incidence Bounds

`PaperLib.Analysis.FiniteFieldRestriction.PrimeGridIncidences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/PrimeGridIncidences.lean) · 9 public theorems · 12 definitions · 1,239 lines

Orthogonal-frame incidence transfer and dyadic grid intersection bounds over prime fields `ZMod p` in which `-1` is not a square ($p \equiv 3 \pmod{4}$). By rotating each orthogonal line pair via an orientation-preserving orthogonal frame and combining the Lund--Pham--Vinh direction-sensitive incidence theorem, the symmetric Stevens--de Zeeuw Cartesian product incidence theorem, and Vinh's point--line incidence bound across dyadic line-richness buckets, we establish the dyadic grid intersection sum bound `exists_const_dyadicGridInter_sum_le` used in the prime-field planar rectangle decomposition.

**Main declarations**

- `FiniteFieldRestriction.dyadicLines`, `FiniteFieldRestriction.dyadicLines_def`, `FiniteFieldRestriction.mem_dyadicLines_iff`, `FiniteFieldRestriction.mem_dyadic_log`: dyadic line-richness buckets `[a, 2a)` in a fixed direction and logarithmic bucket membership.
- `FiniteFieldRestriction.gridInter`, `FiniteFieldRestriction.gridInter_def`, `FiniteFieldRestriction.mem_gridInter_iff`, `FiniteFieldRestriction.gridInter_comm`: points of `A` lying simultaneously on lines from two line families.
- `FiniteFieldRestriction.exists_const_dyadicGridInter_sum_le`: uniform dyadic grid intersection sum bound over prime fields `ZMod p` with `¬ IsSquare (-1 : ZMod p)` under standard Lean axioms.
- `FiniteFieldRestriction.exists_prime_zmod_dyadicGridInter_witness`, `FiniteFieldRestriction.gridInter_zmod3_witness`: joint-satisfiability witness for `exists_const_dyadicGridInter_sum_le` using primes `p ≡ 3 [MOD 4]` and concrete `ZMod 3` grid-intersection witness.

**Literature-linked results**

- *theorem, close match* — Point-line incidence bounds for dyadic grids over F_p via Stevens-de Zeeuw and Rudnev incidence theorems. (9 declarations; Stevens & de Zeeuw 2017; Rudnev & Shkredov 2018; Mockenhaupt & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Rudnev & Shkredov 2018](https://doi.org/10.1016/j.aim.2018.10.002), *On the restriction problem for discrete paraboloid in lower dimension*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*


### Prime-Field Three-Dimensional Paraboloid Fourier Restriction and Extension Bounds

`PaperLib.Analysis.FiniteFieldRestriction.PrimeThreeDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/PrimeThreeDim.lean) · 10 public theorems · 1 definitions · 384 lines

Unconditional strong-type Fourier restriction and extension inequalities on the three-dimensional finite-field paraboloid $P_3 = \{(\xi, \xi \cdot \xi) : \xi \in F^2\} \subset F^2 \times F$ over finite fields $F$ of prime order $|F| = p$ in which $-1$ is not a square ($p \equiv 3 \pmod{4}$):

- **Prime-field four-regime table** (`ZMod p`, `-1` not a square): piecewise bound combining Stein--Tomas, the intermediate prime-grid energy estimate, Vinh's slice-rectangle bound, and Parseval.
- **Strong-type restriction and extension** ($s_0 = 188 / 135$, $r > 188 / 53$): log-free restricted-type bound with exponent $135 / 188$, epsilon-removal strong-type restriction for $1 \le s < 188 / 135$, strong-type extension $R^*_{P_3}(2 \to r) \le C_r$ for every $r > 188 / 53$ over `ZMod p`, transport to arbitrary prime-order finite fields $F$ via `ZMod.ringEquivOfPrime`, and specialization at $r = 188 / 53 + \varepsilon$.
- **Witness over `ZMod 3`**: active extension estimate at $r = 71 / 20$ strictly between $188 / 53$ and $32 / 9$.

**Main declarations**

- `FiniteFieldRestriction.primeFieldTableTerm`, `FiniteFieldRestriction.primeFieldTableTerm_def`, `FiniteFieldRestriction.primeFieldTableTerm_nonneg`, `FiniteFieldRestriction.primeFieldTableTerm_le_rpow_135_188`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_primeFieldTable`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_rpow_135_188`, `FiniteFieldRestriction.paraboloidLpNorm_ffFourier_le_of_lt_188_135`, `FiniteFieldRestriction.paraboloidExt_zmod_le_of_gt_188_53`, `FiniteFieldRestriction.paraboloidExt_three_dim_prime_le_of_gt_188_53`, `FiniteFieldRestriction.paraboloidExt_three_dim_prime_le_188_53_add`: prime-field four-regime table and general prime-order extension theorems for $r > 188 / 53$.
- `FiniteFieldRestriction.exists_paraboloidExt_zmod3_seventyone_twentieths`: nontrivial `ZMod 3` witness at $r = 71 / 20$.

**Literature-linked results**

- *theorem, close match* — Improved 3D prime-field paraboloid L^p extension bounds beyond the Mockenhaupt-Tao threshold. (10 declarations; Stevens & de Zeeuw 2017; Rudnev & Shkredov 2018; Lewko 2014; Lewko 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Rudnev & Shkredov 2018](https://doi.org/10.1016/j.aim.2018.10.002), *On the restriction problem for discrete paraboloid in lower dimension*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Three-Dimensional Dyadic Decomposition, Master Bound, and Vinh Slice Estimate

`PaperLib.Analysis.FiniteFieldRestriction.ThreeDimMaster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/ThreeDimMaster.lean) · 31 public theorems · 4 definitions · 1,271 lines

Three-dimensional dyadic horizontal-slice and common-regularity decomposition for finite subsets $G \subseteq F^2 \times F$, the five-term general-field master bound for $\|\widehat{g}\|_{L^2(P_3, d\sigma)}$, and the unconditional Vinh slice-rectangle estimate yielding $|F|^{3/16} |G|^{5/8}$ in the regime $|G| \le |F|^{5/2}$ over any finite field of odd characteristic in which $-1$ is not a square.

**Main declarations**

- `FiniteFieldRestriction.nonemptySlices`, `FiniteFieldRestriction.HasComparableSliceSizes`, `FiniteFieldRestriction.HasCommonRegularity`: predicates capturing uniform dyadic horizontal slice cardinalities and common regularity (either all slices $c$-irregular or all slices $(k, c)$-regular at a common scale $k > 0$) for subsets $G \subseteq (Fin 2 \to F) \times F$.
- `FiniteFieldRestriction.exists_dyadic_regular_irregular_decomposition`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_of_dyadic_pieces`, `FiniteFieldRestriction.nat_log_two_sq_add_two_cube_le_rpow`: partition of any three-dimensional support $G$ into at most $(\log_2(|F|^2) + 2)^3$ pairwise disjoint nonempty pieces with comparable slice sizes and common $4$-regularity, the resulting triangle-inequality reduction, and absorption of the polylogarithmic piece count into $|F|^\varepsilon$.
- `FiniteFieldRestriction.masterBoundRHS`, `FiniteFieldRestriction.bilinearConfigBound_le_of_commonRegularity`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_masterBound`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_masterBound_general`: the five-term general-field master bound both for a single dyadically reduced piece (without logarithmic loss) and for arbitrary supports $G$.
- `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_vinh_slice_bound`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_le_vinh_rpow_five_eighths`: unconditional Vinh slice-rectangle restriction inequality giving $O(|F|^{3/16} |G|^{5/8})$ for all $|G| \le |F|^{5/2}$ without dyadic decomposition.
- `FiniteFieldRestriction.witness_zmod3_slice_predicates`, `FiniteFieldRestriction.paraboloidLpNorm_two_ffFourier_zmod3_vinh`: nontrivial witnesses over $\mathbb{F}_3$ certifying non-vacuity and positivity/negativity of the slice predicates.

**Literature-linked results**

- *theorem, close match* — Dyadic regularity pigeonholing deriving 3D paraboloid extension estimates from incidence master bounds. (31 declarations; Mockenhaupt & Tao 2004; Lewko 2014; Stevens & de Zeeuw 2017; Lewko 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Lewko 2014](https://doi.org/10.1016/j.aim.2014.11.008), *New restriction estimates for the 3-d paraboloid over finite fields*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Lewko 2019](https://doi.org/10.4171/jems/910), *Finite field restriction estimates based on Kakeya maximal operator estimates*


### Variety Fourier Extension Operators, Extended `L^p` Norms, Duality, and Interpolation

`PaperLib.Analysis.FiniteFieldRestriction.VarietyDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/VarietyDuality.lean) · 99 public theorems · 12 definitions · 1,335 lines

Flags: 2 formalization caveats

Canonical Fourier restriction and extension operators on an arbitrary subset $V \subseteq F^n$ over a finite commutative ring $F$ equipped with normalized surface probability measure $d\sigma_V$, extended-$L^p$ norms and exact extension/restriction best constants, a paraboloid coordinate bridge to `paraboloidExt`, exact Hölder duality, exponent monotonicity, finite-measure Riesz--Thorin interpolation, the $RR^*$ convolution identity, and Plancherel on $F^n$.

**Main declarations**

- `FiniteFieldRestriction.varietyFourier`, `FiniteFieldRestriction.varietyConv`, `FiniteFieldRestriction.varietyExt`: discrete Fourier transform, additive convolution, and the variety Fourier extension operator $(f\,d\sigma_V)^\vee$ on $F^n$.
- `FiniteFieldRestriction.ambientLpNorm`, `FiniteFieldRestriction.varietyLpNorm`, `FiniteFieldRestriction.varietySurfaceMeasure`, `FiniteFieldRestriction.extensionBestConst`, `FiniteFieldRestriction.restrictionBestConst`: extended-$L^p$ norms on $F^n$ and $(V, d\sigma_V)$, measure-theoretic `eLpNorm` bridges, and optimal extension/restriction constants $R^*_V(p \to r)$ and $R_V(a \to b)$.
- `FiniteFieldRestriction.paraboloidFinset`, `FiniteFieldRestriction.extensionBestConst_paraboloidFinset_le_iff`: coordinate-split embedding of `paraboloid F m` into $F^{m + 1}$ and equivalence of extension bounds.
- `FiniteFieldRestriction.extensionBestConst_eq_restrictionBestConst`, `FiniteFieldRestriction.extensionBestConst_anti_left`, `FiniteFieldRestriction.extensionBestConst_anti_right`, `FiniteFieldRestriction.finite_riesz_thorin`, `FiniteFieldRestriction.extensionBestConst_interpolate_le`, `FiniteFieldRestriction.varietyLpNorm_two_sq_varietyFourier_eq`, `FiniteFieldRestriction.sum_norm_varietyFourier_sq`, `FiniteFieldRestriction.varietyFourier_varietyExt_one`: exact duality, exponent monotonicity, finite-measure Riesz--Thorin interpolation, $RR^*$ convolution identity, and Plancherel on $F^n$.

**Literature-linked results**

- *theorem, close match* — Tomas-Stein TT* duality equating extension and restriction operator norms on arbitrary finite-field varieties. (99 declarations; Mockenhaupt & Tao 2004; Iosevich & Koh 2009; Koh & Shen 2012)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*; [Koh & Shen 2012](https://doi.org/10.4171/rmi/672), *Sharp extension theorems and Falconer distance problems for algebraic curves in two dimensional vector spaces over finite fields*


### General Stein--Tomas Estimate, Necessary Conditions, and `ZMod 3` Witnesses

`PaperLib.Analysis.FiniteFieldRestriction.VarietyRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/FiniteFieldRestriction/VarietyRestriction.lean) · 20 public theorems · 3 definitions · 1,254 lines

Flags: 1 formalization caveat

General Stein--Tomas $L^2$ variety restriction theorem, Mockenhaupt--Tao single-field volume and affine-subspace lower bounds and uniform-in-$q$ exponent necessary conditions, and nontrivial paraboloid witnesses over $\mathbb{F}_3$. Publicly re-exports `PaperLib.Analysis.FiniteFieldRestriction.VarietyDuality`.

**Main declarations**

- `FiniteFieldRestriction.varietyKernel`, `FiniteFieldRestriction.extensionBestConst_two_le_stein_tomas`: off-origin surface kernel $K_V$ and general Stein--Tomas $L^2$ variety restriction estimate.
- `FiniteFieldRestriction.extensionBestConst_ge_volume_of_two_le`, `FiniteFieldRestriction.extensionBestConst_ge_volume`, `FiniteFieldRestriction.extensionBestConst_ge_affineSubspace`, `FiniteFieldRestriction.necessary_exponents_of_uniform_extensionBestConst`, `FiniteFieldRestriction.necessary_r_ge_of_uniform_extensionBestConst`, `FiniteFieldRestriction.necessary_r_eq_top_of_uniform_extensionBestConst`: Mockenhaupt--Tao volume, affine-subspace, and uniform-in-$q$ exponent necessary conditions.
- `FiniteFieldRestriction.card_paraboloidFinset_zmod3`, `FiniteFieldRestriction.extensionBestConst_paraboloidFinset_zmod3_two_four_le`, `FiniteFieldRestriction.extensionBestConst_paraboloidFinset_zmod3_two_four_ge`, `FiniteFieldRestriction.paraboloidExt_zmod3_two_four_le`: concrete witnesses on the 3-dimensional paraboloid over $\mathbb{F}_3$.

**Literature-linked results**

- *theorem, close match* — Knapp-type necessary exponent conditions and surface-measure decay lower bounds for finite-field variety restriction. (20 declarations; Mockenhaupt & Tao 2004; Iosevich & Koh 2009; Koh & Shen 2012)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Iosevich & Koh 2009](https://doi.org/10.1007/s00209-009-0580-1), *Extension theorems for paraboloids in the finite field setting*; [Koh & Shen 2012](https://doi.org/10.4171/rmi/672), *Sharp extension theorems and Falconer distance problems for algebraic curves in two dimensional vector spaces over finite fields*


