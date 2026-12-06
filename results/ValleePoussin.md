# Vallee Poussin

Area `PaperLib.Analysis.ValleePoussin` of DeepMind's PaperLib: 8 modules, 331 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LambdaStatConv` | 19 | 1-Based Vallée-Poussin Blocks, $\lambda$-Statistical Convergence, and the Et–Bektaş Theorem |
| `Mean` | 94 | Generalized de la Vallée-Poussin Means and Strong Summability Spaces |
| `Modular` | 70 | Modular Calculus, Truncations, and Strict Convexity on `ValleePoussinLp` |
| `OrliczCompleteness` | 20 | Metric TVS Completeness and Luxemburg Gauge Dichotomy on `[V, λ, M, p]₀` |
| `OrliczInclusion` | 19 | Statistical, Linear-Growth Orlicz, and Variable-Exponent Inclusions |
| `OrliczParanorm` | 13 | F-Norm (Paranorm) and Joint Scalar Continuity on Vallée-Poussin Orlicz Spaces |
| `OrliczSpace` | 46 | Generalized de la Vallée-Poussin Orlicz Sequence Spaces |
| `Space` | 50 | Generalized de la Vallée-Poussin and Cesàro Sequence Spaces `V_λ(p)` and `ces_p` |

### 1-Based Vallée-Poussin Blocks, $\lambda$-Statistical Convergence, and the Et–Bektaş Theorem

`PaperLib.Analysis.ValleePoussin.LambdaStatConv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/LambdaStatConv.lean) · 19 public theorems · 3 definitions · 527 lines

This module develops 1-based generalized de la Vallée-Poussin index blocks `ValleePoussin.vpBlockPos`, proves asymptotic block density `tendsto_inv_mul_card_vpBlock` and `tendsto_inv_mul_card_vpBlockPos`, defines $\lambda$-statistical convergence `ValleePoussin.MemLambdaStatConv`, establishes limit uniqueness under unit asymptotic block density, and proves the Et–Bektaş theorem characterizing $S \subseteq S_\lambda$ via `0 < Filter.liminf (fun n ↦ lam n / (n + 1)) atTop`.

**Main declarations**

- `ValleePoussin.vpBlockPos`, `ValleePoussin.mem_vpBlockPos_iff`, `ValleePoussin.vpBlockPos_zero`, `ValleePoussin.vpBlockPos_cesaroWeight`, `ValleePoussin.vpBlockPos_subset_vpBlock`, `ValleePoussin.card_vpBlockPos_le_of_nonneg`, `ValleePoussin.tendsto_inv_mul_card_vpBlock`, `ValleePoussin.tendsto_inv_mul_card_vpBlockPos`.
- `ValleePoussin.IsLambdaStatConvergent`, `ValleePoussin.MemLambdaStatConv`, `ValleePoussin.IsLambdaStatConvergent.unique`, `ValleePoussin.IsLambdaStatConvergent.unique_vpBlock`, `ValleePoussin.IsLambdaStatConvergent.unique_vpBlockPos`.
- `ValleePoussin.memLambdaStatConv_cesaro_imp_vp_iff_liminf_pos`: the Et–Bektaş characterization.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin lambda-statistical convergence, Cesaro statistical comparison, and order-alpha extensions. (19 declarations; Fridy 1985; Fridy & Orhan 1993; Çolak & Bektaş 2011; Et, Çınar & Karakaş 2013)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Fridy 1985](https://doi.org/10.1524/anly.1985.5.4.301), *On statistical convergence*; [Çolak & Bektaş 2011](https://doi.org/10.1016/s0252-9602(11)60288-9), *lambda-Statistical convergence of order alpha*; [Savaş 2000](https://doi.org/10.14492/hokmj/1350912989), *Strong almost convergence and almost lambda-statistical convergence*; [Fridy & Orhan 1993](https://doi.org/10.2140/pjm.1993.160.43), *Lacunary statistical convergence*; [Et, Çınar & Karakaş 2013](https://doi.org/10.1186/1029-242x-2013-204), *On lambda-statistical convergence of order alpha of sequences of function*


### Generalized de la Vallée-Poussin Means and Strong Summability Spaces

`PaperLib.Analysis.ValleePoussin.Mean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/Mean.lean) · 94 public theorems · 14 definitions · 690 lines

Flags: 2 formalization caveats

Generalized de la Vallée-Poussin weights (`IsValleePoussinWeight`, 0-based with `lam 0 = 1`), index blocks (`vpBlock`), `cesaroWeight`, vector/absolute means (`vpMean`, `vpAbsMean`), and Leindler/Maddox spaces `[V, λ]₀`, `[V, λ]`, `[V, λ]_∞`, `w₀`, `w`, `w_∞`.

**Main declarations**

- `IsValleePoussinWeight`, `vpBlock`, `cesaroWeight`, `isValleePoussinWeight_cesaroWeight`.
- `vpMean`, `vpAbsMean`, `norm_vpMean_le_vpAbsMean`, `tendsto_vpAbsMean_of_pointwise`.
- `MemVpZero`, `MemVpConv`, `MemVpBounded`, `MemCesaroZero`, `MemCesaroConv`, `MemCesaroBounded`, `tendsto_vpAbsMean_const`, `unique_limit_of_memVpConv`.
- `vpZeroSubmodule`, `vpConvSubmodule`, `vpBoundedSubmodule`, `cesaroSubmodule_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin weights, trailing index blocks, strong summability spaces, and Cesaro specializations. (20 declarations; Leindler 1965; Maddox 1967; Pólya & Schoenberg 1958; Freedman, Sember & Raphael 1978)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin weights, trailing index blocks, strong summability spaces, and Cesaro specializations. (20 declarations; Leindler 1965; Maddox 1967; Pólya & Schoenberg 1958; Freedman, Sember & Raphael 1978)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin weights, trailing index blocks, strong summability spaces, and Cesaro specializations. (20 declarations; Leindler 1965; Maddox 1967; Pólya & Schoenberg 1958; Freedman, Sember & Raphael 1978)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin weights, trailing index blocks, strong summability spaces, and Cesaro specializations. (20 declarations; Leindler 1965; Maddox 1967; Pólya & Schoenberg 1958; Freedman, Sember & Raphael 1978)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin weights, trailing index blocks, strong summability spaces, and Cesaro specializations. (14 declarations; Leindler 1965; Maddox 1967; Pólya & Schoenberg 1958; Freedman, Sember & Raphael 1978)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Lindenstrauss & Tzafriri 1977](https://doi.org/10.1007/978-3-642-66557-8), *Classical Banach Spaces I*; [Leindler 1965](https://doi.org/10.1007/bf01904844), *Über die verallgemeinerte de la Vallée-Poussinsche summierbarkeit allgemeiner Orthogonalreihen*; [Maddox 1967](https://doi.org/10.1093/qmath/18.1.345), *Spaces of Strongly Summable Sequences*; [Pólya & Schoenberg 1958](https://doi.org/10.2140/pjm.1958.8.295), *Remarks on de la Vallée Poussin means and convex conformal maps of the circle*; [Freedman, Sember & Raphael 1978](https://doi.org/10.1112/plms/s3-37.3.508), *Some Cesàro-Type Summability Spaces*


### Modular Calculus, Truncations, and Strict Convexity on `ValleePoussinLp`

`PaperLib.Analysis.ValleePoussin.Modular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/Modular.lean) · 70 public theorems · 6 definitions · 830 lines

Flags: 3 formalization caveats

This module develops coordinate head/tail truncations (`coordHead`, `coordTail`), head/tail modulars (`vpHeadModular`, `vpTailModular`), uniform continuity of `vpTailModular` and `vpModular`, Shue's `p = 1` degeneracy on `CesaroLp`, Cantor--Tychonoff coordinatewise subsequence extraction, and strict convexity (`StrictConvexSpace ℝ`) of `ValleePoussinLp` for `1 < p`.

**Main declarations**

- `coordHead`, `coordTail`, `coordHead_add_coordTail`, `coordHead_eq_sum_single`: coordinate head and tail truncations on `ℕ → E`.
- `vpHeadModular`, `vpTailModular`, `vpHeadModular_add_vpTailModular_eq_vpModular`, `vpTailModular_add_rpow_le`, `rpow_vpTailModular_sub_le`: head and tail modulars, splitting, and Minkowski inequalities on tail blocks.
- `ValleePoussinLp.coordHead`, `ValleePoussinLp.coordTail`, `ValleePoussinLp.tendsto_vpTailModular_zero`, `ValleePoussinLp.tendsto_norm_coordTail_zero`, `ValleePoussinLp.tendsto_coordHead`, `ValleePoussinLp.coordHead_eq_sum_single`: bundled truncations and tail convergence.
- `ValleePoussinLp.exists_vpTailModular_add_sub_lt`, `ValleePoussinLp.exists_vpModular_add_sub_lt`: uniform continuity of `vpTailModular` (uniformly in `M`) and `vpModular` on modular-bounded sets.
- `memVpLp_cesaroWeight_one_iff`: Shue's `p = 1` degeneracy (`ces₁ = {0}`).
- `ValleePoussinLp.exists_strictMono_tendsto_apply_of_norm_le`, `ValleePoussinLp.eq_of_vpAbsMean_eq_and_norm_add_eq`, `ValleePoussinLp.strictConvexSpace`: Cantor--Tychonoff diagonal extraction and strict convexity (`StrictConvexSpace ℝ`).

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (20 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)
- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (20 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)
- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (20 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)
- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (10 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Leindler 1965](https://doi.org/10.1007/bf01904844), *Über die verallgemeinerte de la Vallée-Poussinsche summierbarkeit allgemeiner Orthogonalreihen*; [Ng & Lee 1978](https://doi.org/10.14708/cm.v20i2.5915), *Cesàro sequence spaces of nonabsolute type*; [Ruckle 1973](https://doi.org/10.4153/cjm-1973-102-9), *FK Spaces in Which the Sequence of Coordinate Vectors is Bounded*; [Cui, Meng & Płuciennik 2000](https://doi.org/10.1007/s10012-000-0201-8), *Banach-Saks Property and Property (beta) in Cesàro Sequence Spaces*; [Cui & Hudzik 2001](https://doi.org/10.1016/s0362-546x(01)00389-3), *Packing constant for Cesaro sequence spaces*


### Metric TVS Completeness and Luxemburg Gauge Dichotomy on `[V, λ, M, p]₀`

`PaperLib.Analysis.ValleePoussin.OrliczCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/OrliczCompleteness.lean) · 20 public theorems · 4 definitions · 666 lines

Flags: 1 formalization caveat

This module packages the null generalized de la Vallée-Poussin Orlicz sequence space `ValleePoussin.VpOrliczZeroSpace` as a metric topological vector space (`MetricSpace`, `IsTopologicalAddGroup`, `ContinuousSMul 𝕜`) and proves its `CompleteSpace` instance when `E` is complete and `M` satisfies `M.GlobalDelta2`, together with unconditional completeness of the small null space `ValleePoussin.VpOrliczSmallZeroSpace` (`∀ ρ > 0`) for every `OrliczFun M`. It also defines the `≤ 1` Luxemburg gauge `ValleePoussin.vpOrliczLuxemburgNorm` and proves the sharp `1 ≤ p k` triangle-inequality dichotomy (`vpOrliczLuxemburgNorm_add_le` vs. `not_triangle_vpOrliczLuxemburgGauge_half`).

**Main declarations**

- `ValleePoussin.VpOrliczZeroSpace`, `ValleePoussin.MemVpOrliczSmallZero`, `ValleePoussin.memVpOrliczZero_iff_memVpOrliczSmallZero_of_globalDelta2`, `ValleePoussin.VpOrliczSmallZeroSpace`.
- `ValleePoussin.VpOrliczZeroSpace.instMetricSpace`, `ValleePoussin.VpOrliczZeroSpace.instIsTopologicalAddGroup`, `ValleePoussin.VpOrliczZeroSpace.instContinuousSMul`, `ValleePoussin.VpOrliczZeroSpace.instCompleteSpace`, `ValleePoussin.complete_of_cauchy_memVpOrliczSmallZero`.
- `ValleePoussin.vpOrliczLuxemburgNorm`, `ValleePoussin.vpOrliczLuxemburgNorm_add_le`, `ValleePoussin.not_triangle_vpOrliczLuxemburgGauge_half`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (20 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Mursaleen, Khan & Qamaruddin 1999](https://doi.org/10.1515/dema-1999-0115), *Difference sequence spaces defined by Orlicz functions*; [Bhardwaj & Singh 2000](https://doi.org/10.1515/dema-2000-0314), *Some sequence spaces defined by Orlicz functions*; [Mursaleen & Alotaibi 2010](https://doi.org/10.1016/j.aml.2010.10.014), *Statistical summability and approximation by de la Vallée-Poussin mean*; [Gadjiev & Orhan 2002](https://doi.org/10.1216/rmjm/1030539612), *Some Approximation Theorems via Statistical Convergence*


### Statistical, Linear-Growth Orlicz, and Variable-Exponent Inclusions

`PaperLib.Analysis.ValleePoussin.OrliczInclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/OrliczInclusion.lean) · 19 public theorems · 2 definitions · 571 lines

This module establishes the main inclusion theorems and sharpness counterexamples for generalized de la Vallée-Poussin Orlicz sequence spaces:

1. `[V, λ, M, 1] ⊆ S_λ` (`ValleePoussin.isLambdaStatConvergent_of_memVpOrliczConv_one`);
2. `PaperLib.MusielakOrliczSeq.OrliczFun.HasLinearUpperBound` (with convexity extension `forall_nonneg_le_mul`), the inclusion `[V, λ, id, p] ⊆ [V, λ, M, p]` (and `0`, `∞` variants) under `M.HasLinearUpperBound`, the witness `OrliczFun.linearFrac` (`t ↦ t ^ 2 / (t + 1)`) satisfying both `GlobalDelta2` and `HasLinearUpperBound`, and the separation witness showing `OrliczFun.power 2 le_rfl` satisfies `GlobalDelta2` yet fails `HasLinearUpperBound` and fails `[C, 1] ⊆ [C, 1, t²]`;
3. Variable-exponent inclusion `[V, λ, M, q] ⊆ [V, λ, M, p]` (and `0`, `∞` variants) whenever `0 < p k ≤ q k` and `BddAbove (Set.range fun k ↦ q k / p k)`, via splitting at `1` and Hölder's inequality (handling both `μ = 1` and `0 < μ < 1`).

**Main declarations**

- `ValleePoussin.isLambdaStatConvergent_of_memVpOrliczConv_one`, `ValleePoussin.memLambdaStatConv_of_memVpOrliczConv_one`.
- `PaperLib.MusielakOrliczSeq.OrliczFun.HasLinearUpperBound`, `PaperLib.MusielakOrliczSeq.OrliczFun.HasLinearUpperBound.forall_nonneg_le_mul`, `PaperLib.MusielakOrliczSeq.OrliczFun.linearFrac`, `PaperLib.MusielakOrliczSeq.OrliczFun.globalDelta2_linearFrac`, `PaperLib.MusielakOrliczSeq.OrliczFun.hasLinearUpperBound_linearFrac`, `PaperLib.MusielakOrliczSeq.OrliczFun.not_hasLinearUpperBound_power_two`.
- `ValleePoussin.memVpOrliczZero_of_power_one`, `ValleePoussin.memVpOrliczConv_of_power_one`, `ValleePoussin.memVpOrliczBounded_of_power_one`, `ValleePoussin.not_subset_vpOrlicz_cesaro_power_two`.
- `ValleePoussin.vpOrliczMean_le_add_rpow_of_le_exponent`, `ValleePoussin.memVpOrliczZero_of_le_exponent`, `ValleePoussin.memVpOrliczConv_of_le_exponent`, `ValleePoussin.memVpOrliczBounded_of_le_exponent`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (19 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Mursaleen, Khan & Qamaruddin 1999](https://doi.org/10.1515/dema-1999-0115), *Difference sequence spaces defined by Orlicz functions*; [Bhardwaj & Singh 2000](https://doi.org/10.1515/dema-2000-0314), *Some sequence spaces defined by Orlicz functions*; [Mursaleen & Alotaibi 2010](https://doi.org/10.1016/j.aml.2010.10.014), *Statistical summability and approximation by de la Vallée-Poussin mean*; [Gadjiev & Orhan 2002](https://doi.org/10.1216/rmjm/1030539612), *Some Approximation Theorems via Statistical Convergence*


### F-Norm (Paranorm) and Joint Scalar Continuity on Vallée-Poussin Orlicz Spaces

`PaperLib.Analysis.ValleePoussin.OrliczParanorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/OrliczParanorm.lean) · 13 public theorems · 1 definitions · 427 lines

Flags: 1 formalization caveat

This module defines the Musielak–Orlicz F-norm `ValleePoussin.vpOrliczFNorm` \[ g(x) = \inf\Bigl\{r > 0 \;\Big|\; \forall n,\; \bigl(t_n^{B,\lambda}(M, p, r; x)\bigr)^{1 / \max(1, \sup_k p_k)} \le r\Bigr\} \] on generalized de la Vallée-Poussin Orlicz sequence spaces, establishing nonnegativity, symmetry, the triangle inequality on `[V, λ, M, p]_∞`, definiteness when `0 < lam n` and every coordinate belongs to some block, scalar submultiplicativity `g(c • x) ≤ max 1 ‖c‖ * g(x)`, and joint continuity of scalar multiplication `(c, x) ↦ c • x` on `[V, λ, M, p]₀`.

**Main declarations**

- `ValleePoussin.vpOrliczFNorm`, `ValleePoussin.vpOrliczFNorm_nonneg`, `ValleePoussin.vpOrliczFNorm_neg`, `ValleePoussin.vpOrliczFNorm_zero`, `ValleePoussin.vpOrliczFNorm_le_of_forall_le`, `ValleePoussin.nonempty_vpOrliczFNormSet_of_memVpOrliczBounded`, `ValleePoussin.vpOrliczMean_rpow_le_of_vpOrliczFNorm_lt`.
- `ValleePoussin.vpOrliczFNorm_add_le`, `ValleePoussin.vpOrliczFNorm_eq_zero_iff`, `ValleePoussin.vpOrliczFNorm_eq_zero_iff_of_memVpOrliczZero`, `ValleePoussin.vpOrliczFNorm_smul_le_max`.
- `ValleePoussin.tendsto_vpOrliczFNorm_smul_zero_of_memVpOrliczZero`, `ValleePoussin.exists_vpOrliczFNorm_smul_sub_smul_lt`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (13 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Mursaleen, Khan & Qamaruddin 1999](https://doi.org/10.1515/dema-1999-0115), *Difference sequence spaces defined by Orlicz functions*; [Bhardwaj & Singh 2000](https://doi.org/10.1515/dema-2000-0314), *Some sequence spaces defined by Orlicz functions*; [Mursaleen & Alotaibi 2010](https://doi.org/10.1016/j.aml.2010.10.014), *Statistical summability and approximation by de la Vallée-Poussin mean*; [Gadjiev & Orhan 2002](https://doi.org/10.1216/rmjm/1030539612), *Some Approximation Theorems via Statistical Convergence*


### Generalized de la Vallée-Poussin Orlicz Sequence Spaces

`PaperLib.Analysis.ValleePoussin.OrliczSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/OrliczSpace.lean) · 46 public theorems · 7 definitions · 476 lines

Flags: 1 formalization caveat

This module defines the generalized de la Vallée-Poussin Orlicz means `ValleePoussin.vpOrliczMean` and sequence spaces `[V, λ, M, p]₀`, `[V, λ, M, p]`, and `[V, λ, M, p]_∞` (`ValleePoussin.MemVpOrliczZero`, `ValleePoussin.MemVpOrliczConv`, `ValleePoussin.MemVpOrliczBounded`) over arbitrary seminormed spaces `E`, establishes their `𝕜`-submodule structures `vpOrliczZeroSubmodule`, `vpOrliczConvSubmodule`, and `vpOrliczBoundedSubmodule` for arbitrary positive exponents `p : ℕ → ℝ` without boundedness assumptions, and proves solidity and monotonicity of `[V, λ, M, p]₀` and `[V, λ, M, p]_∞`.

**Main declarations**

- `ValleePoussin.vpOrliczMean`, `ValleePoussin.vpOrliczMean_zero`, `ValleePoussin.vpOrliczMean_nonneg`, `ValleePoussin.vpOrliczMean_neg`, `ValleePoussin.vpOrliczMean_mono`, `ValleePoussin.vpOrliczMean_anti_radius`, `ValleePoussin.vpOrliczMean_smul_norm`, `ValleePoussin.vpOrliczMean_add_le_sum`, `ValleePoussin.vpOrliczMean_add_le_two_max`.
- `ValleePoussin.MemVpOrliczZero`, `ValleePoussin.MemVpOrliczConv`, `ValleePoussin.MemVpOrliczBounded`, closure laws, `of_norm_le`, `vpOrliczZeroSubmodule`, `vpOrliczConvSubmodule`, `vpOrliczBoundedSubmodule`, and lattice inclusions.
- `ValleePoussin.isSolidSeqSpace_memVpOrliczZero`, `ValleePoussin.isMonotoneSeqSpace_memVpOrliczZero`, `ValleePoussin.isSolidSeqSpace_memVpOrliczBounded`, `ValleePoussin.isMonotoneSeqSpace_memVpOrliczBounded`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (20 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (20 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)
- *theorem, exact match* — Proves theorems and lemmas for generalized de la Vallee-Poussin Musielak-Orlicz sequence spaces, F-norms, Delta_2 TVS completeness, and statistical/linear-growth inclusions. (6 declarations; Maddox 1986; Mursaleen & Alotaibi 2010; Gadjiev & Orhan 2002)

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Maddox 1986](https://doi.org/10.1017/s0305004100065968), *Sequence spaces defined by a modulus*; [Mursaleen, Khan & Qamaruddin 1999](https://doi.org/10.1515/dema-1999-0115), *Difference sequence spaces defined by Orlicz functions*; [Bhardwaj & Singh 2000](https://doi.org/10.1515/dema-2000-0314), *Some sequence spaces defined by Orlicz functions*; [Mursaleen & Alotaibi 2010](https://doi.org/10.1016/j.aml.2010.10.014), *Statistical summability and approximation by de la Vallée-Poussin mean*; [Gadjiev & Orhan 2002](https://doi.org/10.1216/rmjm/1030539612), *Some Approximation Theorems via Statistical Convergence*


### Generalized de la Vallée-Poussin and Cesàro Sequence Spaces `V_λ(p)` and `ces_p`

`PaperLib.Analysis.ValleePoussin.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ValleePoussin/Space.lean) · 50 public theorems · 9 definitions · 739 lines

Flags: 1 formalization caveat

This module develops variable- and constant-exponent generalized de la Vallée-Poussin `p`-summable sequence spaces on any seminormed/normed abelian group `E`, specializing to the classical Cesàro sequence spaces `ces_p` (`cesaroWeight`).

**Main declarations**

- `MemVpVarLp`, `memVpVarLp_iff`, `memVpVarLp_const_iff`: variable-exponent membership predicate `∑' k, (vpAbsMean lam x k) ^ (q k) < ∞` (`Summable`).
- `MemVpLp`, `memVpLp_def`, `memVpLp_iff`, `memVpLp_iff_memVpVarLp`, `memVpLp_cesaroWeight_iff`: constant-exponent membership predicate, closure laws (`MemVpLp.zero`, `MemVpLp.neg`, `MemVpLp.smul`, `MemVpLp.add`, `MemVpLp.sub`, `MemVpLp.of_norm_le`), `memVpLp_single`, and `vpLpSubmodule`.
- `vpModular`, `vpModular_def`, `vpModular_nonneg`, `vpModular_zero`, `vpModular_neg`, `vpModular_smul`, `vpModular_mono`, `vpModular_add_rpow_le`: convex modular and Minkowski inequality via `lp`.
- `ValleePoussinLp`, `CesaroLp`, `ValleePoussinLp.ext`, `NormedAddCommGroup`, `NormedSpace`, `CompleteSpace`: canonical Banach sequence space `V_λ(p)` and `ces_p`.
- `ValleePoussinLp.norm_def`, `ValleePoussinLp.norm_rpow_eq_vpModular`, `ValleePoussinLp.vpModular_le_one_iff_norm_le_one`, `ValleePoussinLp.vpModular_eq_one_iff_norm_eq_one`, `ValleePoussinLp.vpAbsMean_le_norm`, `ValleePoussinLp.norm_apply_le_lam_mul_norm`: norm, modular, and coordinate estimates.
- `ValleePoussinLp.evalCLM`, `ValleePoussinLp.evalCLM_apply`, `ValleePoussinLp.norm_evalCLM_le`, `ValleePoussinLp.tendsto_weak_eval`, `ValleePoussinLp.tendsto_apply_of_tendsto_weak`: continuous coordinate evaluations and weak-to-coordinate convergence.
- `ValleePoussinLp.single`, `ValleePoussinLp.single_apply`, `ValleePoussinLp.norm_single_pos`, `ValleePoussinLp.norm_single_zero`, `ValleePoussinLp.norm_single_zero_one_pos_and_zero`, `ValleePoussinLp.cesaroLp_norm_witnesses`: coordinate unit vectors and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (20 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)
- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (20 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)
- *theorem, exact match* — Proves theorems and lemmas for de la Vallee-Poussin and Cesaro sequence spaces V_lambda(p) and ces_p, modular head/tail truncations, and strict convexity. (10 declarations; Ng & Lee 1978; Cui, Meng & Płuciennik 2000; Cui & Hudzik 2001)

**Sources**: [Boos & Cass 2000](https://doi.org/10.1093/oso/9780198501657.001.0001), *Classical and Modern Methods in Summability*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Leindler 1965](https://doi.org/10.1007/bf01904844), *Über die verallgemeinerte de la Vallée-Poussinsche summierbarkeit allgemeiner Orthogonalreihen*; [Ng & Lee 1978](https://doi.org/10.14708/cm.v20i2.5915), *Cesàro sequence spaces of nonabsolute type*; [Ruckle 1973](https://doi.org/10.4153/cjm-1973-102-9), *FK Spaces in Which the Sequence of Coordinate Vectors is Bounded*; [Cui, Meng & Płuciennik 2000](https://doi.org/10.1007/s10012-000-0201-8), *Banach-Saks Property and Property (beta) in Cesàro Sequence Spaces*; [Cui & Hudzik 2001](https://doi.org/10.1016/s0362-546x(01)00389-3), *Packing constant for Cesaro sequence spaces*


