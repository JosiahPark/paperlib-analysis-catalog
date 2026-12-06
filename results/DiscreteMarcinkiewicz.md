# Discrete Marcinkiewicz

Area `PaperLib.Analysis.DiscreteMarcinkiewicz` of DeepMind's PaperLib: 12 modules, 321 public theorems, 69 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CircularMetric` | 58 | Circular Metric, Doubling Measure, and Discrete Cauchy Kernel on `ZMod N` |
| `Counterexample` | 25 | Tensor-Power Counterexample to Dimension-Independent Marcinkiewicz Bounds |
| `DlvpKernel` | 20 | Smooth de la Vallée Poussin Dyadic Blocks on `ZMod N` |
| `DyadicBlocks` | 33 | Symmetric Representatives and Canonical Dyadic Frequency Blocks on `ZMod (2 * L)` |
| `FejerKernel` | 18 | Periodic Fejér Kernel and Dyadic Hörmander Estimates on `ZMod N` |
| `LittlewoodPaley1D` | 16 | 1D Smooth Littlewood–Paley Square-Function Inequalities on `ZMod N` |
| `MixedDiff` | 26 | Multi-Dimensional Discrete Multipliers and Mixed Forward Differences |
| `Multiplier` | 26 | Discrete Marcinkiewicz Multiplier Theorem on `Fin d → ZMod (2 * L)` |
| `SharpDyadic1D` | 13 | 1D Sharp Dyadic Littlewood–Paley Equivalence on `ZMod (2 * L)` |
| `SharpLittlewoodPaley` | 12 | Multi-Dimensional Rectangular Interval Projections and Sharp Littlewood–Paley Equivalence |
| `Variation` | 52 | Discrete Marcinkiewicz Dyadic Variation Operators |
| `VectorProjection` | 22 | Hilbert-Space-Valued 1D Interval Projections and Vector-Valued Riesz Inequality on `ZMod N` |

### Circular Metric, Doubling Measure, and Discrete Cauchy Kernel on `ZMod N`

`PaperLib.Analysis.DiscreteMarcinkiewicz.CircularMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/CircularMetric.lean) · 58 public theorems · 8 definitions · 970 lines

Equips $\mathbb{Z}/N\mathbb{Z}$ (`ZMod N`, `[NeZero N]`) with its canonical discrete topology, counting measure `Measure.count`, and circular metric `ZMod.circDist`, and develops the uniform Calderón–Zygmund kernel theory for the single-pole self-adjoint discrete Cauchy kernel `ZMod.discreteCauchyKernel` together with the exact interval projection identity.

**Main declarations**

- `ZMod.circDistNat`, `ZMod.circDist`, `ZMod.isQuasiMetric_circDist`, `ZMod.isDoublingQuasiMetricMeasure_circDist`: circular metric and sharp doubling (`K = 1`, `C_d = 3`, uniform in `N ≥ 1`), with sharpness on `ZMod 4`.
- `ZMod.norm_one_sub_stdAddChar_eq_two_mul_sin`, `ZMod.norm_one_sub_stdAddChar_le`, `ZMod.four_mul_circDist_div_le_norm_one_sub_stdAddChar`, `ZMod.norm_one_sub_stdAddChar_natMul_le`, `ZMod.sum_circDist_inv_sq_le`: sharp character modulus bounds and circular tail sums.
- `ZMod.discreteCauchyKernel`, `ZMod.star_discreteCauchyKernel_neg`, `ZMod.dft_discreteCauchyKernel`, `ZMod.norm_dft_discreteCauchyKernel_le`: single-pole self-adjoint discrete Cauchy kernel, exact DFT `(N - 1 - 2 k) / (2 N)`, and `≤ 1 / 2` bound.
- `ZMod.cyclicConvVec`, `ZMod.dft_cyclicConvVec`, `ZMod.sum_norm_cyclicConvVec_sq_le`, `ZMod.cyclicConvCLM`, `ZMod.opNorm_cyclicConvCLM_le`, `ZMod.adjoint_cyclicConvCLM`: vector-valued cyclic convolution on `Lp E 2 Measure.count`.
- `ZMod.discreteCauchyCLM`, `ZMod.opNorm_discreteCauchyCLM_le`, `ZMod.adjoint_discreteCauchyCLM`, `ZMod.norm_discreteCauchyKernel_sub_le`, `ZMod.sum_norm_discreteCauchyKernel_sub_le`, `ZMod.discreteCauchyKernelOp`, `ZMod.hasOffSupportKernel_discreteCauchyCLM`, `ZMod.satisfiesQuasiHormander_discreteCauchyCLM`: self-adjoint discrete Cauchy operator with uniform Hörmander constant `π / 4`.
- `ZMod.intervalProj`, `ZMod.dft_intervalProj_apply`, `ZMod.intervalProj_eq_smul_add_sub_cauchy`: Fourier interval projection and exact representation via modulated discrete Cauchy operators.

**Literature-linked results**

- *theorem, close match* — Uniform doubling constant bounds, Calderón-Zygmund size and gradient/Hörmander estimates for the discrete Cauchy kernel, and the exact interval projection identity on ℤ/Nℤ. (58 declarations; Coifman & Weiss 1977; Calderón & Zygmund 1952; Hörmander 1960)

**Sources**: [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Calderón & Zygmund 1952](https://doi.org/10.1007/bf02392130), *On the existence of certain singular integrals*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*


### Tensor-Power Counterexample to Dimension-Independent Marcinkiewicz Bounds

`PaperLib.Analysis.DiscreteMarcinkiewicz.Counterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/Counterexample.lean) · 25 public theorems · 6 definitions · 595 lines

Proves that no dimension-independent constant $C(p)$ can exist in the discrete Marcinkiewicz multiplier theorem on $(\mathbb{Z}/(2L)\mathbb{Z})^d$ for any $p \in (1, \infty) \setminus \{2\}$, contrasting sharply with the exact constant $1$ at $p = 2$ (`ZMod.discrete_marcinkiewicz_multiplier_two`).

**Main declarations**

- `ZMod.omega6`, `ZMod.omega6_eq_exp`, `ZMod.norm_omega6`, `ZMod.norm_omega6_sub_one`.
- `ZMod.counterexampleSymbol1D`, `ZMod.counterexampleSymbol`, `ZMod.isPeriodic2L_counterexampleSymbol`, `ZMod.dyadicVar_counterexampleSymbol_eq_one`, `ZMod.dyadicLocalVar_counterexampleSymbol_eq_one`.
- `ZMod.counterexampleOp1D`, `ZMod.piMultiplier_counterexampleSymbol_tensor`.
- `ZMod.counterexample_p2_exact`, `ZMod.not_dimIndependent_marcinkiewicz`.

**Literature-linked results**

- *theorem, close match* — Exact L^p norm lower bounds for tensor-power multipliers proving that no dimension-independent constant exists in the discrete Marcinkiewicz multiplier theorem for p ≠ 2. (25 declarations; Marcinkiewicz 1939; de Leeuw 1965)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*; [de Leeuw 1965](https://doi.org/10.2307/1970621), *On Lp Multipliers*


### Smooth de la Vallée Poussin Dyadic Blocks on `ZMod N`

`PaperLib.Analysis.DiscreteMarcinkiewicz.DlvpKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/DlvpKernel.lean) · 20 public theorems · 6 definitions · 441 lines

Constructs the smooth de la Vallée Poussin dyadic partition of unity on $\mathbb{Z}/N\mathbb{Z}$ (`ZMod N`, `[NeZero N]`): with $J = \lfloor \log_2 \lfloor N/2 \rfloor \rfloor$ (`ZMod.dlvpScaleCount`), blocks $\psi_0, \dots, \psi_J$ (`ZMod.dlvpKernel`) sum identically to the unit impulse $\delta_0$, have real nonnegative trapezoid differences in frequency with $\sum_j \widehat{\psi_j} = 1$ and $\sum_j |\widehat{\psi_j}(k)|^2 \le 1$, satisfy nearest-neighbor frequency orthogonality $\widehat{\psi_j} \widehat{\psi_l} = 0$ for $|j - l| \ge 2$, possess the exact reproducing family `ZMod.dlvpReprodKernel`, and satisfy the uniform top-block $L^1$ bound $\|\psi_J\|_1 \le 4$.

**Main declarations**

- `ZMod.dlvpScaleCount`, `ZMod.dlvpPartial`, `ZMod.dlvpKernel`, `ZMod.dlvpReprodKernel`, `ZMod.dlvpPartialHatReal`, `ZMod.dlvpKernelHatReal`: smooth dyadic blocks and frequency profiles.
- `ZMod.dlvpPartial_even`, `ZMod.star_dlvpPartial`, `ZMod.dlvpKernel_even`, `ZMod.star_dlvpKernel`, `ZMod.dlvpKernel_conj_neg`: evenness and reality symmetries.
- `ZMod.sum_dlvpKernel_eq_delta`, `ZMod.dft_dlvpPartial_eq`, `ZMod.dft_dlvpKernel_eq_ofReal`, `ZMod.dlvpKernelHatReal_nonneg`, `ZMod.sum_dft_dlvpKernel_eq_one`, `ZMod.sum_norm_dft_dlvpKernel_sq_le_one`, `ZMod.dft_dlvpKernel_mul_eq_zero_of_two_le_dist`, `ZMod.sum_dft_dlvpKernel_mul_reprod_eq_one`, `ZMod.sum_norm_dlvpKernel_last_le_four`: partition of unity, spectral orthogonality, reproducing identity, and top-block $L^1$ bound.

**Literature-linked results**

- *theorem, close match* — Impulse-sum partition of unity, nonnegativity and square-sum bounds in frequency, and uniform dyadic L^1 Hörmander estimates for de la Vallée Poussin blocks on ℤ/Nℤ. (20 declarations; Fejér 1903; Littlewood & Paley 1937; Hörmander 1960)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Edwards 1979](https://doi.org/10.1007/978-1-4612-6208-4), *Fourier Series*; [Fejér 1903](https://doi.org/10.1007/bf01447779), *Untersuchungen über Fouriersche Reihen*; [Littlewood & Paley 1937](https://doi.org/10.1112/plms/s2-42.1.52), *Theorems on Fourier Series and Power Series (II)*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*


### Symmetric Representatives and Canonical Dyadic Frequency Blocks on `ZMod (2 * L)`

`PaperLib.Analysis.DiscreteMarcinkiewicz.DyadicBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/DyadicBlocks.lean) · 33 public theorems · 6 definitions · 557 lines

Constructs the canonical symmetric integer frequency interval $I_L = [-L + 1, L] \cap \mathbb{Z}$, its bijection with $\mathbb{Z}/(2L)\mathbb{Z}$ via `ZMod.symmRep`, and the dyadic frequency partition $D(\ell) \cap I_L$ (`ZMod.dyadicBlock`) matching `lp37.tex:1496–1500`:

- $\ell = 0$: $D(0) \cap I_L = \{0\} \cap I_L$,
- $\ell > 0$: $D(\ell) \cap I_L = [2^{\ell - 1}, 2^\ell - 1] \cap I_L$,
- $\ell < 0$: $D(\ell) \cap I_L = [-2^{|\ell|} + 1, -2^{|\ell| - 1}] \cap I_L$.

**Main declarations**

- `ZMod.symmInterval`, `ZMod.symmRep`, `ZMod.symmRep_mem_symmInterval`, `ZMod.intCast_symmRep`, `ZMod.val_intCast_of_mem_symmInterval`, `ZMod.symmRep_intCast`, `ZMod.symmRep_injective`, `ZMod.circDistNat_eq_natAbs_symmRep`: bijection between $I_L$ and `ZMod (2 * L)`.
- `ZMod.dyadicBlock`, `ZMod.dyadicBlock_nonempty_iff`, `ZMod.activeDyadicIndices`, `ZMod.mem_activeDyadicIndices_iff`, `ZMod.disjoint_dyadicBlock`, `ZMod.biUnion_dyadicBlock_eq_symmInterval`: canonical dyadic partition of $I_L$.
- `ZMod.dyadicBlockLo`, `ZMod.dyadicBlockHi`, `ZMod.dyadicBlockLo_le_hi_and_lt`, `ZMod.mem_dyadicBlock_iff_val_mem_Icc`, `ZMod.existsUnique_activeDyadic_of_zmod`, `ZMod.val_le_val_iff_of_mem_dyadicBlock`, `ZMod.dyadicBlock_eq_Icc_min_max`: order-preserving modular endpoints for each active dyadic block.

**Literature-linked results**

- *theorem, close match* — Bijection, disjointness, covering, cardinality, and endpoint characterizations of canonical dyadic frequency blocks on ℤ/(2L)ℤ. (33 declarations; Littlewood & Paley 1931; Marcinkiewicz 1939)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Littlewood & Paley 1931](https://doi.org/10.1112/jlms/s1-6.3.230), *Theorems on Fourier Series and Power Series*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*


### Periodic Fejér Kernel and Dyadic Hörmander Estimates on `ZMod N`

`PaperLib.Analysis.DiscreteMarcinkiewicz.FejerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/FejerKernel.lean) · 18 public theorems · 4 definitions · 858 lines

Establishes the periodic Fejér kernel on $\mathbb{Z}/N\mathbb{Z}$ (`ZMod N`, `[NeZero N]`), its closed-form trigonometric expressions, exact triangular discrete Fourier transform, and purely algebraic single-scale and dyadic $L^1$ Hörmander bounds with explicit universal constants independent of the modulus $N \ge 1$.

**Main declarations**

- `ZMod.fejerKernelReal`, `ZMod.fejerKernel`: real- and complex-valued periodic Fejér kernels.
- `ZMod.fejerKernelReal_nonneg`, `ZMod.fejerKernelReal_even`, `ZMod.fejerKernel_even`, `ZMod.star_fejerKernel`: nonnegativity, evenness, and reality.
- `ZMod.fejerKernelReal_zero`, `ZMod.fejerKernelReal_of_ne_zero`, `ZMod.fejerKernelReal_eq_sin_div_sin`: exact closed-form geometric and $\sin^2/\sin^2$ formulas.
- `ZMod.sum_fejerKernelReal_eq_one`, `ZMod.dft_fejerKernel`: $L^1$ normalization and exact triangular DFT $\widehat{F_{N,M}}(m) = \max(0, 1 - d(m,0)/M)$ when $2M \le N + 1$.
- `ZMod.fejerFarConst`, `ZMod.fejerHormanderLowConst`: explicit universal Hörmander constants.
- `ZMod.sum_abs_fejerKernelReal_sub_le_low`, `ZMod.sum_abs_fejerKernelReal_sub_le_high`, `ZMod.sum_dyadic_fejerKernelReal_sub_le`: uniform single-scale and dyadic $L^1$ Hörmander estimates independent of $N$ and the number of dyadic scales.

**Literature-linked results**

- *theorem, exact match* — Closed-form trigonometric identities, exact triangular discrete Fourier transform, and modulus-independent single-scale and dyadic L^1 Hörmander estimates for the Fejér kernel on ℤ/Nℤ. (18 declarations; Fejér 1903; Hörmander 1960)

**Sources**: [Katznelson 2004](https://doi.org/10.1017/cbo9781139165372), *An Introduction to Harmonic Analysis*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Edwards 1979](https://doi.org/10.1007/978-1-4612-6208-4), *Fourier Series*; [Fejér 1903](https://doi.org/10.1007/bf01447779), *Untersuchungen über Fouriersche Reihen*; [Hörmander 1960](https://doi.org/10.1007/bf02547187), *Estimates for translation invariant operators in Lp spaces*


### 1D Smooth Littlewood–Paley Square-Function Inequalities on `ZMod N`

`PaperLib.Analysis.DiscreteMarcinkiewicz.LittlewoodPaley1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/LittlewoodPaley1D.lean) · 16 public theorems · 7 definitions · 825 lines

Establishes the uniform Hilbert-space-valued (and scalar) 1D smooth Littlewood–Paley square-function inequalities on $\mathbb{Z}/N\mathbb{Z}$ (`ZMod N`, `[NeZero N]`) for all $1 < p < \infty$, with explicit universal constants independent of the modulus $N \ge 1$ and the complex Hilbert space $E$:

- Applying `ZMod.lpSumNorm_le_of_quasiHormander` to the low-block vector operator `ZMod.dlvpLowCLM` (`j : Fin J`) via the dyadic Fejér Hörmander bound `ZMod.sum_dyadic_fejerKernelReal_sub_le` and Young's inequality to the top block `j = Fin.last J` ($\|\psi_J\|_1 \le 4$) yields the upper square-function bound `ZMod.littlewoodPaley_upper_bound`.
- Hilbert-space duality via the adjacent reproducing family `ZMod.dlvpReprodKernel` yields the reverse inequality `ZMod.littlewoodPaley_lower_bound`.

**Main declarations**

- `ZMod.dlvpHormanderConst`, `ZMod.DlvpLowFiber`, `ZMod.dlvpLowApply`, `ZMod.dlvpLowCLM`, `ZMod.dlvpLowKernelOp`, `ZMod.dlvpLowAdjKernelOp`, `ZMod.opNorm_dlvpLowCLM_le`, `ZMod.hasOffSupportKernel_dlvpLowCLM`, `ZMod.hasOffSupportKernel_adjoint_dlvpLowCLM`, `ZMod.satisfiesQuasiHormander_dlvpLowCLM`, `ZMod.satisfiesQuasiHormander_adjoint_dlvpLowCLM`: vector-valued low-block operator and Hörmander estimates for both $T$ and $T^*$.
- `ZMod.lpUpperConst`, `ZMod.littlewoodPaley_upper_bound`, `ZMod.littlewoodPaley_lower_bound`: uniform two-sided 1D smooth Littlewood–Paley inequalities for all $1 < p < \infty$.

**Literature-linked results**

- *theorem, close match* — Uniform modulus- and Hilbert-space-independent smooth 1D Littlewood-Paley upper and lower L^p inequalities on ℤ/Nℤ for 1 &lt; p &lt; ∞. (16 declarations; Littlewood & Paley 1931; Littlewood & Paley 1937; Coifman & Weiss 1977; Bourgain 1983)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Littlewood & Paley 1931](https://doi.org/10.1112/jlms/s1-6.3.230), *Theorems on Fourier Series and Power Series*; [Littlewood & Paley 1937](https://doi.org/10.1112/plms/s2-42.1.52), *Theorems on Fourier Series and Power Series (II)*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Bourgain 1983](https://doi.org/10.1007/bf02384306), *Some remarks on Banach spaces in which martingale difference sequences are unconditional*


### Multi-Dimensional Discrete Multipliers and Mixed Forward Differences

`PaperLib.Analysis.DiscreteMarcinkiewicz.MixedDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/MixedDiff.lean) · 26 public theorems · 6 definitions · 487 lines

Provides the discrete Fourier multiplier operator on `Fin d → ZMod N`, coordinatewise $2L$-periodicity bridges between `Fin d → ℤ` and `Fin d → ZMod (2 * L)`, and the exact multi-dimensional mixed forward difference operator $\Delta_1^{\alpha_1} \cdots \Delta_d^{\alpha_d}$ (`ZMod.mixedFwdDiff`):

1. **Discrete Fourier multipliers and $2L$-periodicity**: `ZMod.IsPeriodic2L`, `ZMod.aMod`, `ZMod.liftPeriodic`, `ZMod.piMultiplier`, `ZMod.piDFT_piMultiplier`, linearity, and the sharp $L^2$ Plancherel bound `ZMod.piMultiplier_p2_bound`.
2. **Exact mixed forward differences**: `ZMod.coordFwdDiff` and `ZMod.mixedFwdDiff`, defined symmetrically via the inclusion-exclusion sum over subsets of $\{i \in \mathrm{Fin}\, d : \alpha_i = \mathrm{true}\}$, with `ZMod.mixedFwdDiff_cons_false`, `ZMod.mixedFwdDiff_cons_true`, and multiplicative factorization `ZMod.mixedFwdDiff_prod` on separable tensor-product symbols.

**Main declarations**

- `ZMod.IsPeriodic2L`, `ZMod.isPeriodic2L_eq_of_cast_eq`, `ZMod.aMod`, `ZMod.liftPeriodic`, `ZMod.piMultiplier`, `ZMod.piDFT_piMultiplier`, `ZMod.piMultiplier_p2_bound`.
- `ZMod.coordFwdDiff`, `ZMod.mixedFwdDiff`, `ZMod.mixedFwdDiff_false`, `ZMod.mixedFwdDiff_zero`, `ZMod.mixedFwdDiff_congr`, `ZMod.mixedFwdDiff_cons_false`, `ZMod.mixedFwdDiff_cons_true`, `ZMod.mixedFwdDiff_sub`, `ZMod.mixedFwdDiff_smul`, `ZMod.mixedFwdDiff_prod`.

**Literature-linked results**

- *theorem, close match* — Linearity, commutativity, telescoping summation, and periodicity-bridge identities for discrete Fourier multipliers and mixed forward differences. (26 declarations; Marcinkiewicz 1939; de Leeuw 1965)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*; [de Leeuw 1965](https://doi.org/10.2307/1970621), *On Lp Multipliers*


### Discrete Marcinkiewicz Multiplier Theorem on `Fin d → ZMod (2 * L)`

`PaperLib.Analysis.DiscreteMarcinkiewicz.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/Multiplier.lean) · 26 public theorems · 4 definitions · 827 lines

Proves the multi-dimensional discrete Marcinkiewicz multiplier theorem on $(\mathbb{Z}/(2L)\mathbb{Z})^d$ for all $d \in \mathbb{N}$, $L \ge 1$, and $1 < p < \infty$, together with the sharp $p = 2$ theorem with constant $1$:

1. **Multi-dimensional Abel summation by parts (`AbelSummation`)**: On any integer box $\prod_i [l_i, r_i]$, decomposes a symbol $a(\nu)$ into a signed sum over $\alpha \in \{\mathrm{false}, \mathrm{true}\}^d$ and $\mu \in \mathrm{abelBox}(\alpha, l, r)$ of mixed forward differences $\Delta^\alpha a(\mu)$ weighted by box-tail indicators $\mathbf{1}_{\forall i,\, \nu_i \le \mu_i}$ (`ZMod.abel_summation_box`), and bounds the total weight by `ZMod.iterSumOrSupLocal` (`ZMod.sum_abelBox_le_iterSumOrSupLocal`).
2. **Blockwise vector-valued bound (`BlockwiseBound`)**: Expands each dyadic block projection $P_k(T_a u)$ as a finite linear combination of rectangular interval projections applied to $P_k u$ (`ZMod.piSharpDyadicProj_piMultiplier_eq`), then uses weighted Cauchy–Schwarz and `ZMod.rectProj_vector_lp_bound` on the finite sigma type $\Sigma k,\, \mathrm{abelBox}(\alpha, l_k, r_k)$ plus Minkowski's inequality over $\alpha \in \{\mathrm{false}, \mathrm{true}\}^d$ to obtain `ZMod.piMultiplier_block_lp_bound` with constant $(2 \cdot \mathrm{intervalProjConst}(p))^d \cdot \mathrm{dyadicLocalVar}(d, L, a)$.
3. **Discrete Marcinkiewicz multiplier theorems (`MarcinkiewiczMultiplier`)**: Combining `ZMod.piSharpLittlewoodPaley_lower_bound`, `ZMod.piMultiplier_block_lp_bound`, and `ZMod.piSharpLittlewoodPaley_upper_bound` yields:
- `ZMod.discrete_marcinkiewicz_multiplier_local` (using `ZMod.dyadicLocalVar`),
- `ZMod.discrete_marcinkiewicz_multiplier` (using `ZMod.dyadicVar`),
- `ZMod.discrete_marcinkiewicz_multiplier_zmod` (for symbols on `Fin d → ZMod (2 * L)`),
- `ZMod.discrete_marcinkiewicz_multiplier_two_local`, `ZMod.discrete_marcinkiewicz_multiplier_two`, and `ZMod.discrete_marcinkiewicz_multiplier_two_zmod` (exact constant $1$ at $p = 2$).

**Main declarations**

- `ZMod.abelSet`, `ZMod.abelSign`, `ZMod.abelBox`.
- `ZMod.abel_summation_1D`, `ZMod.abel_summation_box`.
- `ZMod.sum_abelBox_le_iterSumOrSupLocal`, `ZMod.sum_norm_mixedFwdDiff_abelBox_le`.
- `ZMod.piSharpDyadicProj_piMultiplier_eq`, `ZMod.piMultiplier_block_lp_bound`.
- `ZMod.marcinkiewiczMultiplierConst`, `ZMod.discrete_marcinkiewicz_multiplier_local`, `ZMod.discrete_marcinkiewicz_multiplier`, `ZMod.discrete_marcinkiewicz_multiplier_zmod`, `ZMod.discrete_marcinkiewicz_multiplier_two_local`, `ZMod.discrete_marcinkiewicz_multiplier_two`, `ZMod.discrete_marcinkiewicz_multiplier_two_zmod`.

**Literature-linked results**

- *theorem, exact match* — Multi-dimensional Abel summation by parts, the discrete Marcinkiewicz multiplier theorem on (ℤ/(2L)ℤ)^d for 1 &lt; p &lt; ∞, and the sharp L^2 multiplier bound with constant one. (26 declarations; Marcinkiewicz 1939; Littlewood & Paley 1937; de Leeuw 1965)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*; [Littlewood & Paley 1937](https://doi.org/10.1112/plms/s2-42.1.52), *Theorems on Fourier Series and Power Series (II)*; [de Leeuw 1965](https://doi.org/10.2307/1970621), *On Lp Multipliers*


### 1D Sharp Dyadic Littlewood–Paley Equivalence on `ZMod (2 * L)`

`PaperLib.Analysis.DiscreteMarcinkiewicz.SharpDyadic1D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/SharpDyadic1D.lean) · 13 public theorems · 5 definitions · 636 lines

Flags: 1 formalization caveat

Establishes the uniform Hilbert-space-valued 1D sharp dyadic Littlewood–Paley square-function equivalence on $\mathbb{Z}/(2L)\mathbb{Z}$ (`ZMod (2 * L)`, $L \ge 1$) for all $1 < p < \infty$, with explicit constants independent of $L$ and the complex Hilbert space $E$:

- Each sharp dyadic projection `ZMod.sharpDyadicProj` onto `ZMod.dyadicBlock L ℓ` is supported on at most two adjacent smooth de la Vallée Poussin blocks (`ZMod.smoothIdx₁`, `ZMod.smoothIdx₂`), and each smooth block covers at most $3$ (resp. $2$) sharp blocks.
- Combining `ZMod.intervalProj_vector_lp_bound` with `ZMod.littlewoodPaley_upper_bound` yields `ZMod.sharpLittlewoodPaley_upper_bound_1D` with constant `ZMod.sharpLPUpperConst p = 4 * intervalProjConst p * lpUpperConst p`.
- Exact frequency-domain orthogonality of the sharp dyadic partition yields the reverse inequality `ZMod.sharpLittlewoodPaley_lower_bound_1D` by Hilbert-space duality with constant `ZMod.sharpLPLowerConst p = sharpLPUpperConst (p / (p - 1))`.

**Main declarations**

- `ZMod.sharpDyadicProj`, `ZMod.dft_sharpDyadicProj_apply`, `ZMod.sum_sharpDyadicProj_eq`: 1D sharp dyadic projection and exact partition-of-unity resolution.
- `ZMod.smoothIdx₁`, `ZMod.smoothIdx₂`: at-most-two smooth de la Vallée Poussin blocks covering each sharp dyadic block.
- `ZMod.sharpLPUpperConst`, `ZMod.sharpLPLowerConst`, `ZMod.sharpLittlewoodPaley_upper_bound_1D`, `ZMod.sharpLittlewoodPaley_lower_bound_1D`: uniform two-sided 1D sharp Littlewood–Paley inequalities for all $1 < p < \infty$.

**Literature-linked results**

- *theorem, exact match* — Uniform L- and Hilbert-space-independent 1D sharp dyadic Littlewood-Paley upper and lower L^p bounds on ℤ/(2L)ℤ for 1 &lt; p &lt; ∞. (13 declarations; Littlewood & Paley 1931; Littlewood & Paley 1937; Riesz 1928)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Littlewood & Paley 1931](https://doi.org/10.1112/jlms/s1-6.3.230), *Theorems on Fourier Series and Power Series*; [Littlewood & Paley 1937](https://doi.org/10.1112/plms/s2-42.1.52), *Theorems on Fourier Series and Power Series (II)*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*


### Multi-Dimensional Rectangular Interval Projections and Sharp Littlewood–Paley Equivalence

`PaperLib.Analysis.DiscreteMarcinkiewicz.SharpLittlewoodPaley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/SharpLittlewoodPaley.lean) · 12 public theorems · 3 definitions · 647 lines

Flags: 1 formalization caveat

Lifts the 1D vector-valued Riesz inequality (`ZMod.intervalProj_vector_lp_bound`) and 1D sharp dyadic Littlewood–Paley equivalence (`ZMod.sharpLittlewoodPaley_upper_bound_1D`, `ZMod.sharpLittlewoodPaley_lower_bound_1D`) to arbitrary finite dimension $d \in \mathbb{N}$ on $(\mathbb{Z}/N\mathbb{Z})^d$ (and $(\mathbb{Z}/(2L)\mathbb{Z})^d$ for $L \ge 1$) for arbitrary complex Hilbert spaces $E$ and all $1 < p < \infty$:

1. **`ZMod.rectIntervalProj`**: recursively iterates `ZMod.intervalProj` across coordinates `0, 1, ..., d - 1` on `(Fin d → ZMod N) → E`, with Fourier characterization `ZMod.piDFT_rectIntervalProj` on complex-valued functions and scalar homogeneity `ZMod.rectIntervalProj_smul`.
2. **`ZMod.rectProj_vector_lp_bound`**: iterating `ZMod.intervalProj_vector_lp_bound` across coordinates by Fubini yields the $d$-dimensional vector-valued rectangular Riesz bound with constant `(intervalProjConst p) ^ d`.
3. **`ZMod.piSharpDyadicProj` and $d$-dimensional sharp Littlewood–Paley equivalence**: iterating the 1D Hilbert-space-valued bounds with fiber `PiLp 2` over the tail dyadic indices yields `ZMod.piSharpLittlewoodPaley_upper_bound` with constant `(sharpLPUpperConst p) ^ d` and `ZMod.piSharpLittlewoodPaley_lower_bound` with constant `(sharpLPLowerConst p) ^ d`.

**Main declarations**

- `ZMod.rectIntervalProj`, `ZMod.rectIntervalProj_zero`, `ZMod.rectIntervalProj_succ`, `ZMod.rectIntervalProj_smul`, `ZMod.piDFT_rectIntervalProj`: multi-dimensional rectangular frequency projections.
- `ZMod.rectProj_vector_lp_bound`: $d$-dimensional vector-valued rectangular Riesz inequality with constant `(intervalProjConst p) ^ d`.
- `ZMod.activeDyadicTuples`, `ZMod.piSharpDyadicProj`, `ZMod.piDFT_piSharpDyadicProj`: active multi-dimensional dyadic index tuples and sharp dyadic projections.
- `ZMod.piSharpLittlewoodPaley_upper_bound`, `ZMod.piSharpLittlewoodPaley_lower_bound`: two-sided $d$-dimensional sharp dyadic Littlewood–Paley square-function equivalence.

**Literature-linked results**

- *theorem, exact match* — Iterative Fubini/Hilbert-space lifts establishing uniform multi-dimensional rectangular Riesz projection bounds and sharp Littlewood-Paley equivalence on (ℤ/(2L)ℤ)^d. (12 declarations; Littlewood & Paley 1937; Marcinkiewicz 1939; Calderón 1950)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Muscalu & Schlag 2013](https://doi.org/10.1017/cbo9781139047081), *Classical and Multilinear Harmonic Analysis*; [Littlewood & Paley 1937](https://doi.org/10.1112/plms/s2-42.1.52), *Theorems on Fourier Series and Power Series (II)*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*; [Calderón 1950](https://doi.org/10.2307/1990538), *On a Theorem of Marcinkiewicz and Zygmund*


### Discrete Marcinkiewicz Dyadic Variation Operators

`PaperLib.Analysis.DiscreteMarcinkiewicz.Variation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/Variation.lean) · 52 public theorems · 11 definitions · 1,045 lines

Flags: 5 formalization caveats

Establishes the exact total and local discrete Marcinkiewicz variation operators on `Fin d → ℤ` matching `lp37.tex:1529–1702`:

- `ZMod.eraseMax`, `ZMod.sumOrSup`, `ZMod.sumOrSupLocal`: 1D sum-or-sup operators $\sum_{\nu \in A}^\beta$ and $\sum_{\nu \in A}^{\beta, 1}$.
- `ZMod.iterSumOrSup`, `ZMod.iterSumOrSupLocal`: iterated $d$-dimensional sum-or-sup operators with nonnegativity, monotonicity, empty-block vanishing, subadditivity, and multiplicative factorization on nonnegative tensor products (`ZMod.iterSumOrSup_prod`, `ZMod.iterSumOrSupLocal_prod`).
- `ZMod.dyadicBlockLocalVar`, `ZMod.dyadicBlockVar`, `ZMod.dyadicLocalVar`, `ZMod.dyadicVar`: blockwise and uniform local/total Marcinkiewicz variation.
- Core structural theorems:
- pointwise dominance `ZMod.norm_le_dyadicLocalVar`,
- blockwise congruence `ZMod.dyadicBlockLocalVar_congr` (`lp37.tex` Lemma `z22c`),
- evaluation at the origin `ZMod.dyadicBlockLocalVar_zero` (`lp37.tex` Lemma `z22`),
- local-to-total dominance `ZMod.dyadicLocalVar_le_dyadicVar`,
- periodic local-to-total comparison `ZMod.dyadicVar_le_four_pow_mul_localVar` (`lp37.tex` Lemma `y31`).

**Main declarations**

- `ZMod.eraseMax`, `ZMod.eraseMax_subset`, `ZMod.eraseMax_Icc`.
- `ZMod.sumOrSup`, `ZMod.sumOrSupLocal`, `ZMod.iterSumOrSup`, `ZMod.iterSumOrSupLocal`.
- `ZMod.iterSumOrSup_prod`, `ZMod.iterSumOrSupLocal_prod`.
- `ZMod.dyadicBlockLocalVar`, `ZMod.dyadicBlockVar`, `ZMod.dyadicLocalVar`, `ZMod.dyadicVar`.
- `ZMod.norm_le_dyadicLocalVar`, `ZMod.dyadicBlockLocalVar_congr`, `ZMod.dyadicBlockLocalVar_zero`, `ZMod.dyadicLocalVar_le_dyadicVar`, `ZMod.dyadicVar_le_four_pow_mul_localVar`.

**Literature-linked results**

- *theorem, close match* — Nonnegativity, monotonicity, empty-block vanishing, subadditivity, and multiplicativity estimates for iterated sum-or-sup and discrete Marcinkiewicz variation operators. (52 declarations; Marcinkiewicz 1939; de Leeuw 1965)

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Edwards 1982](https://doi.org/10.1007/978-1-4613-8156-3), *Fourier Series*; [Marcinkiewicz 1939](https://doi.org/10.4064/sm-8-1-78-91), *Sur les multiplicateurs des séries de Fourier*; [de Leeuw 1965](https://doi.org/10.2307/1970621), *On Lp Multipliers*


### Hilbert-Space-Valued 1D Interval Projections and Vector-Valued Riesz Inequality on `ZMod N`

`PaperLib.Analysis.DiscreteMarcinkiewicz.VectorProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteMarcinkiewicz/VectorProjection.lean) · 22 public theorems · 3 definitions · 547 lines

Derives uniform $L^p$ bounds ($1 < p < \infty$, independent of modulus $N \ge 1$ and Hilbert space $E$) on $\mathbb{Z}/N\mathbb{Z}$ from the Coifman–Weiss Calderón–Zygmund theorem (`PaperLib.CoifmanWeiss.eLpNorm_le_of_quasiHormander` and `PaperLib.CoifmanWeiss.eLpNorm_le_of_adjoint_quasiHormander`) applied to `ZMod.discreteCauchyCLM`, obtaining:

1. A general uniform Coifman–Weiss $L^p$ wrapper `ZMod.czZModConst` and `ZMod.lpSumNorm_le_of_quasiHormander` valid for all $1 < p < \infty$ (interpolating $1 < p < 2$, direct $L^2$ at $p = 2$, and adjoint duality for $2 < p < \infty$), plus the discrete Young inequality `ZMod.lpSumNorm_cyclicConvVec_le_mul`.
2. Uniform $L^p$ boundedness of the discrete Cauchy operator `ZMod.discreteCauchy_lp_bound` with explicit constant `ZMod.cauchyLpConst p` independent of $N$ and $E$.
3. Uniform $L^p$ boundedness of Fourier interval projections `ZMod.intervalProj_lp_bound` with explicit constant `ZMod.intervalProjConst p = 1 + 2 * cauchyLpConst p`.
4. The vector-valued Riesz / Carleson inequality `ZMod.intervalProj_vector_lp_bound` for arbitrary finite families of intervals `[a j, b j]` and functions `f : ι → ZMod N → E`.

**Main declarations**

- `ZMod.eLpNorm_count_eq_rpow_sum`: exact identification of `eLpNorm` on `(ZMod N, Measure.count)` with finite $L^p$ sums `(∑ x, ‖f x‖ ^ p) ^ (1 / p)`.
- `ZMod.lpSumNorm_add_le`, `ZMod.lpSumNorm_sub_le`, `ZMod.lpSumNorm_finset_sum_le`, `ZMod.lpSumNorm_smul`, `ZMod.lpSumNorm_cyclicTranslate`, `ZMod.lpSumNorm_freqModulate`, `ZMod.lpSumNorm_cyclicConvVec_le_mul`: discrete $L^p$ norm inequalities, translation and modulation isometries, and Young's convolution inequality.
- `ZMod.czZModConst`, `ZMod.czZModConst_two`, `ZMod.czZModConst_nonneg`, `ZMod.czZModConst_pos`, `ZMod.lpSumNorm_le_of_quasiHormander`: unified $1 < p < \infty$ Coifman–Weiss bound on `ZMod N`.
- `ZMod.cauchyLpConst`, `ZMod.cauchyLpConst_two`, `ZMod.discreteCauchy_lp_bound`: uniform Hilbert-space-valued $L^p$ bound for `cyclicConvVec (discreteCauchyKernel N)`.
- `ZMod.intervalProjConst`, `ZMod.intervalProjConst_two`, `ZMod.intervalProjConst_pos`, `ZMod.intervalProj_lp_bound`, `ZMod.intervalProj_vector_lp_bound`: uniform 1D interval projection and vector-valued Riesz/Carleson inequalities on `ZMod N`.

**Literature-linked results**

- *theorem, exact match* — Uniform L^p bounds (1 &lt; p &lt; ∞, independent of modulus N and complex Hilbert space) for discrete Cauchy singular integrals and 1D interval projections on ℤ/Nℤ. (22 declarations; Riesz 1928; Coifman & Weiss 1977; Bourgain 1983; Calderón 1950)

**Sources**: [Coifman & Weiss 1971](https://doi.org/10.1007/bfb0058946), *Analyse Harmonique Non-Commutative sur Certains Espaces Homogenes*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Duoandikoetxea 2000](https://doi.org/10.1090/gsm/029), *Fourier Analysis*; [Riesz 1928](https://doi.org/10.1007/bf01171098), *Sur les fonctions conjuguées*; [Coifman & Weiss 1977](https://doi.org/10.1090/s0002-9904-1977-14325-5), *Extensions of Hardy spaces and their use in analysis*; [Bourgain 1983](https://doi.org/10.1007/bf02384306), *Some remarks on Banach spaces in which martingale difference sequences are unconditional*; [Calderón 1950](https://doi.org/10.2307/1990538), *On a Theorem of Marcinkiewicz and Zygmund*


