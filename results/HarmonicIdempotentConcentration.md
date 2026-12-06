# Harmonic Idempotent Concentration

Area `PaperLib.Analysis.HarmonicIdempotentConcentration` of DeepMind's PaperLib: 16 modules, 307 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BohrRegularity` | 28 | Chordal Bohr Sets and Bourgain Regularity on `ZMod q` |
| `BohrSetDescent` | 5 | Green–Konyagin Bohr-Set Descent on Prime `ZMod q` |
| `BonamiRevesz` | 21 | The Bonami–Révész Peaking Gap-Idempotent Theorem and Torus Concentration |
| `BonamiReveszProof` | 2 | Complete Proof of the Bonami–Révész Peaking Gap-Idempotent Theorem |
| `CyclicCorollaries` | 32 | Convolution-Idempotent Characterizations and Green–Konyagin / Littlewood Corollaries |
| `CyclicIdempotent` | 33 | Cyclic Idempotents and the Green–Konyagin Test Pair on `ZMod q` |
| `DirichletKernel` | 16 | Symmetric Dirichlet Kernel Bounds and Elementary Taylor Estimates |
| `DirichletPeaking` | 1 | Dirichlet-Kernel Peaking Profiles for Non-Even Exponents $p > 2$ |
| `FejerDirichlet` | 23 | Unconditional Peaking of Taylor Dirichlet Kernels and Fejér Polynomials |
| `GapPeakingAmplify` | 13 | Equidistribution Realization for Large-Gap Taylor Idempotents |
| `GreenKonyagin` | 29 | The Green–Konyagin Cyclic Littlewood Megatheorem and McGehee–Pigno–Smith $L^1$ Theorem |
| `LittlewoodL1` | 1 | McGehee–Pigno–Smith Solution of Littlewood's $L^1$ Norm Conjecture |
| `PeakingCorollaries` | 24 | Symmetries, Dichotomy Characterizations, and Corollaries of Gap-Idempotent Peaking |
| `RelativeChang` | 11 | Inverse DFT Setup and Relative Chang Decomposition on `ZMod q` |
| `TaylorIdempotent` | 67 | Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra |
| `TriadicPeaking` | 1 | Triadic Peaking Amplification for Gap Taylor Idempotents |

### Chordal Bohr Sets and Bourgain Regularity on `ZMod q`

`PaperLib.Analysis.HarmonicIdempotentConcentration.BohrRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/BohrRegularity.lean) · 28 public theorems · 4 definitions · 891 lines

Flags: 1 formalization caveat

This module develops chordal Bohr sets on $\mathbb{Z}/q\mathbb{Z}$ ($q \neq 0$), their pigeonhole cardinality and doubling bounds, and Bourgain's full regularity lemma via a 1D greedy interval chain covering argument:

1. Elementary real exponential/logarithmic inequalities and unit-circle character Lipschitz bounds.
2. Chordal Bohr sets `ZMod.bohrSet` on `ZMod q`, grid pigeonhole lower bound `ZMod.card_le_grid_pow_mul_card_bohrSet`, and uniform doubling bound `ZMod.card_bohrSet_le_pow_mul_half`.
3. Greedy 1D interval chain selection and full Bourgain regularity `ZMod.exists_regular_bohrSet`, together with translation smoothness for `ZMod.bohrAvg` and Fourier-amplitude phase decay for `ZMod.charAvg`.

**Main declarations**

- `ZMod.bohrSet`, `ZMod.bohrAvg`, `ZMod.charAvg`
- `ZMod.card_le_grid_pow_mul_card_bohrSet`, `ZMod.card_bohrSet_le_pow_mul_half`
- `ZMod.exists_regular_bohrSet`, `ZMod.abs_bohrAvg_add_sub_le`, `ZMod.norm_stdAddChar_sub_one_mul_charAvg_le`

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BohrRegularity (Chordal Bohr Sets and Bourgain Regularity on ZMod q). (15 declarations; Green & Konyagin 2009; Bourgain 1999; Chang 2002; Sanders 2012)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BohrRegularity (Chordal Bohr Sets and Bourgain Regularity on ZMod q). (13 declarations; Green & Konyagin 2009; Bourgain 1999; Chang 2002; Sanders 2012)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Chang 2002](https://doi.org/10.1215/s0012-7094-02-11331-3), *A polynomial bound in Freiman's theorem*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov–Ruzsa lemma*


### Green–Konyagin Bohr-Set Descent on Prime `ZMod q`

`PaperLib.Analysis.HarmonicIdempotentConcentration.BohrSetDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/BohrSetDescent.lean) · 5 public theorems · 1 definitions · 983 lines

This module combines Bourgain regularity (`BohrRegularity`) and relative Chang decomposition (`RelativeChang`) to prove the Green–Konyagin cyclic Littlewood polylogarithmic lower bound on prime cyclic groups `ZMod q`:

1. Prime-modulus discrete intermediate value theorem `ZMod.exists_abs_le_of_sum_eq_zero_of_step` and positive level-set extraction `ZMod.exists_pos_subset_of_regular_bohrSet`.
2. Dyadic scale pigeonholing `ZMod.exists_dyadic_scale`.
3. Iterative regular Bohr-set descent proving `ZMod.log_le_mul_l1_cube_log_pow` and the complete proof under standard Lean axioms `ZMod.greenKonyagin_polylog_bound_proof` for every `α < 1 / 3`.

**Main declarations**

- `ZMod.exists_abs_le_of_sum_eq_zero_of_step`, `ZMod.exists_pos_subset_of_regular_bohrSet`
- `ZMod.exists_dyadic_scale`
- `ZMod.log_le_mul_l1_cube_log_pow`, `ZMod.greenKonyagin_polylog_bound_proof`

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BohrSetDescent (Green-Konyagin Bohr-Set Descent on Prime ZMod q). (5 declarations; Green & Konyagin 2009; Bourgain 1999; Chang 2002; Sanders 2012)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Chang 2002](https://doi.org/10.1215/s0012-7094-02-11331-3), *A polynomial bound in Freiman's theorem*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov–Ruzsa lemma*


### The Bonami–Révész Peaking Gap-Idempotent Theorem and Torus Concentration

`PaperLib.Analysis.HarmonicIdempotentConcentration.BonamiRevesz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/BonamiRevesz.lean) · 21 public theorems · 1 definitions · 1,172 lines

This module formalizes the Bonami–Révész peaking gap-idempotent theorem on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$), proves sharp unconditional obstructions and base-case identities under standard Lean axioms, and derives torus arc lifting and product-dilation consequences:

1. **Peaking gap-idempotent formulation** (`AddCircle.HasGapPeakingAt`): local $(1 - \varepsilon)$ $L^p([0, 1])$ concentration of Taylor idempotents $T_H$ with arbitrarily large frequency gaps on arbitrary high-density measurable subsets of $[\alpha - \delta, \alpha + \delta]$.
2. **Singleton base case and $L^2$ Parseval gap obstruction** (`AddCircle.integral_Icc_taylorIdempotent_singleton_eq`, `AddCircle.integral_Icc_taylorIdempotent_sq_le_of_hasFreqGapsGt`, `AddCircle.not_hasGapPeakingAt_two`): singleton Taylor idempotents have exact uniform $2\delta$-proportional local $L^p$ mass, and any frequency-gap Taylor idempotent with gaps $> N$ satisfies $\int_{[\alpha - \delta, \alpha + \delta]} \|T_H(\bar{x})\|^2\,dx \le \bigl(4\delta + \frac{4}{\pi^2 \delta (N + 1)^2}\bigr) \int_0^1 \|T_H(\bar{x})\|^2\,dx$, refuting `AddCircle.HasGapPeakingAt 2 α` for every $\alpha \in \mathbb{R}$.
3. **Cosine-majorant $2/3$ obstruction and even-exponent failure at $\alpha = 1/2$** (`AddCircle.integral_half_sub_add_le_two_thirds_of_re_fourierCoeff_nonneg`, `AddCircle.integral_half_sub_add_taylorIdempotent_pow_two_mul_le`, `AddCircle.not_hasGapPeakingAt_half_two_mul`): for every $m \ge 1$, $H \subset \mathbb{N}$, and $\delta \le 1/6$, $\int_{[1/2 - \delta, 1/2 + \delta]} \|T_H(\bar{x})\|^{2m}\,dx \le \frac{2}{3} \int_0^1 \|T_H(\bar{x})\|^{2m}\,dx$, refuting `HasGapPeakingAt (2 * m) (1 / 2)`.
4. **Torus arc lifting and product-dilation assembly** (`AddCircle.HasGapPeakingAt.exists_torus_arc_peaking_half`, `AddCircle.HasGapPeakingAt.exists_torus_peaking_half`, `AddCircle.HasGapPeakingAt.exists_product_taylorIdempotent`) and the Bonami–Révész peaking theorem (`AddCircle.bonamiRevesz_peaking_idempotent`) with its specializations.

**Main declarations**

- `AddCircle.HasGapPeakingAt`, `AddCircle.hasGapPeakingAt_iff`, `AddCircle.HasGapPeakingAt.pos`, `AddCircle.not_hasGapPeakingAt_of_nonpos`: peaking gap-idempotent property and positivity.
- `AddCircle.integral_Icc_taylorIdempotent_singleton_eq`, `AddCircle.integral_Icc_taylorIdempotent_sq_le_of_hasFreqGapsGt`, `AddCircle.not_hasGapPeakingAt_two`: proved under standard Lean axioms, singleton $L^p$ identity, $L^2$ triangle-tent Parseval gap obstruction, and impossibility at $p = 2$ for every center $\alpha \in \mathbb{R}$.
- `AddCircle.integral_half_sub_add_le_two_thirds_of_re_fourierCoeff_nonneg`, `AddCircle.integral_half_sub_add_taylorIdempotent_pow_two_mul_le`, `AddCircle.not_hasGapPeakingAt_half_two_mul`: unconditional $2/3$ cosine-envelope obstruction and impossibility at $(2m, 1/2)$ for $m \ge 1$.
- `AddCircle.HasGapPeakingAt.exists_torus_arc_peaking_half`, `AddCircle.HasGapPeakingAt.exists_torus_peaking_half`, `AddCircle.HasGapPeakingAt.exists_product_taylorIdempotent`: proved under standard Lean axioms, conditional torus arc concentration and product-dilation assembly.
- `AddCircle.bonamiRevesz_peaking_idempotent`, `AddCircle.hasGapPeakingAt_zero`, `AddCircle.hasGapPeakingAt_half`, `AddCircle.hasGapPeakingAt_one_zero`, `AddCircle.hasGapPeakingAt_one_half`, `AddCircle.exists_torus_arc_peaking_half`, `AddCircle.exists_torus_peaking_half`, `AddCircle.exists_product_taylorIdempotent_zero`, `AddCircle.exists_product_taylorIdempotent_half`: Bonami–Révész peaking gap-idempotent theorem and its specializations.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BonamiRevesz (The Bonami-Révész Peaking Gap-Idempotent Theorem and Torus Concentration). (15 declarations; Bonami & Révész 2009; McGehee, Pigno & Smith 1981; Green & Konyagin 2009)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BonamiRevesz (The Bonami-Révész Peaking Gap-Idempotent Theorem and Torus Concentration). (6 declarations; Bonami & Révész 2009; McGehee, Pigno & Smith 1981; Green & Konyagin 2009)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Bonami & Révész 2009](https://doi.org/10.1353/ajm.0.0065), *Integral concentration of idempotent trigonometric polynomials with gaps*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*


### Complete Proof of the Bonami–Révész Peaking Gap-Idempotent Theorem

`PaperLib.Analysis.HarmonicIdempotentConcentration.BonamiReveszProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/BonamiReveszProof.lean) · 2 public theorems · 2 definitions · 1,029 lines

This module completes the proof of `AddCircle.bonamiRevesz_peaking_idempotent` across all four exponent–center regimes by combining the triadic amplification engine (`PaperLib.Analysis.HarmonicIdempotentConcentration.TriadicPeaking`) with explicit low-degree building blocks and the Dirichlet-kernel construction for non-even exponents $p > 2$ (`PaperLib.Analysis.HarmonicIdempotentConcentration.DirichletPeaking`):

- **Cases I and III** ($\alpha = 1/2$, $0 < p < 2$; and $\alpha = 0$, $p > 2$): the three-term block $S_3 = \{(0, 0, 0), (0, 1, 0), (1, 2, 0)\}$ satisfies $\mathrm{avgRpow3}(S_3, p, x) = \Phi_3(p, |\cos(\pi x)|)$, which is strictly increasing in $|\cos(\pi x)|$ for $p > 2$ (by strict convexity of $t \mapsto t^{p/2}$) and strictly decreasing for $0 < p < 2$ (by strict concavity of $t \mapsto t^{p/2}$).
- **Case II** ($\alpha = 0$, $0 < p < 2$): bootstrapped directly from Case I by multiplying a large-gap Case I idempotent $T_{H_0}(y)$ peaking at $y = 1/2$ by $1 + e^{2\pi i (x + 2 y)}$, whose `avgRpow3` uniformly approximates $|\cos(\pi x)|^p$.
- **Case IV** ($\alpha = 1/2$, $p > 2$, $p \notin 2\mathbb{N}_{>0}$): imported directly from `AddCircle.bonamiRevesz_peaking_half_of_two_lt`.

**Main declarations**

- `AddCircle.bonamiRevesz_peaking_zero`: gap-idempotent $L^p$ peaking at $\alpha = 0$ for every $p > 0$ with $p \neq 2$.
- `AddCircle.bonamiRevesz_peaking_half`: gap-idempotent $L^p$ peaking at $\alpha = 1/2$ for every $p > 0$ with $p \neq 2 m$ ($m \ge 1$).

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.BonamiReveszProof (Complete Proof of the Bonami-Révész Peaking Gap-Idempotent Theorem). (2 declarations; Bonami & Révész 2009; McGehee, Pigno & Smith 1981; Green & Konyagin 2009)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Bonami & Révész 2009](https://doi.org/10.1353/ajm.0.0065), *Integral concentration of idempotent trigonometric polynomials with gaps*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*


### Convolution-Idempotent Characterizations and Green–Konyagin / Littlewood Corollaries

`PaperLib.Analysis.HarmonicIdempotentConcentration.CyclicCorollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/CyclicCorollaries.lean) · 32 public theorems · 0 definitions · 807 lines

Characterizations of convolution idempotents on `ZMod q` and `AddCircle T`, together with corollaries of `ZMod.greenKonyagin_polylog_bound` and `AddCircle.mcGeheePignoSmith_l1_lower_bound`.

**Main declarations**

- `ZMod.cyclicIdempotent_injective`, `ZMod.cyclicIdempotent_conv_eq_inter`, `ZMod.conv_self_eq_iff_exists_cyclicIdempotent`, `ZMod.im_dft_eq_zero_of_conj_neg`: cyclic convolution-idempotent characterizations and $\ell^1$ identities.
- `AddCircle.trigIdempotent_injective`, `AddCircle.taylorIdempotent_injective`, `AddCircle.trigIdempotent_conv_eq_inter`, `AddCircle.isIdempotentTrigPoly_iff_continuous_fourierCoeff`: torus convolution-idempotent characterizations.
- `ZMod.greenKonyagin_polylog_bound_of_lower_bound`, `ZMod.polylog_le_sum_norm_of_one_le_norm_dft`, `ZMod.exists_dft_lt_of_conj_neg`, `ZMod.cyclicIdempotent_l1_lower_bound`, `ZMod.cyclic_lp_conc_le_log_rpow_of_le_one`: corollaries of `ZMod.greenKonyagin_polylog_bound`.
- `AddCircle.mcGeheePignoSmith_l1_lower_bound_addCircle`, `AddCircle.littlewood_l1_norm_of_lower_bound`, `AddCircle.littlewood_l1_norm_of_isIdempotentTrigPoly`, `AddCircle.littlewood_lp_norm_trigIdempotent`: corollaries of `AddCircle.mcGeheePignoSmith_l1_lower_bound`.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicCorollaries (Convolution-Idempotent Characterizations and Green-Konyagin / Littlewood Corollaries). (15 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicCorollaries (Convolution-Idempotent Characterizations and Green-Konyagin / Littlewood Corollaries). (15 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicCorollaries (Convolution-Idempotent Characterizations and Green-Konyagin / Littlewood Corollaries). (2 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*


### Cyclic Idempotents and the Green–Konyagin Test Pair on `ZMod q`

`PaperLib.Analysis.HarmonicIdempotentConcentration.CyclicIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/CyclicIdempotent.lean) · 33 public theorems · 3 definitions · 450 lines

Flags: 1 formalization caveat

This module develops the discrete harmonic-analytic foundations on $\mathbb{Z}/q\mathbb{Z}$ ($q \neq 0$) underlying the Green–Konyagin cyclic Littlewood theorem:

1. Cyclic exponential sums and convolution idempotents (`ZMod.cyclicIdempotent`) associated to a frequency subset $H \subseteq \mathbb{Z}/q\mathbb{Z}$, character orthogonality and discrete Fourier evaluation (`ZMod.dft_cyclicIdempotent`), complement duality away from the origin (`ZMod.cyclicIdempotent_compl_of_ne_zero`), unit-rescaling $\ell^p$ invariance, and the half-cardinality $\ell^1$ concentration reduction (`ZMod.exists_card_le_half_cyclicIdempotent_conc`).
2. The Green–Konyagin normalized zero-at-origin test function (`ZMod.gkTestFun`) and its real-valued mean-zero spectrum (`ZMod.gkSpectrum`), establishing the exact $\ell^1$ norm formula (`ZMod.sum_norm_gkTestFun`), discrete Fourier duality (`ZMod.dft_gkTestFun_eq_gkSpectrum`, `ZMod.invDFT_gkSpectrum_eq_gkTestFun`), mean-zero law (`ZMod.sum_gkSpectrum`), and uniform frequency lower bound $|\psi_H(\xi)| \ge 1$ whenever $1 \le |H| \le q / 2$ (`ZMod.one_le_abs_gkSpectrum`).

**Main declarations**

- `ZMod.cyclicIdempotent`, `ZMod.dft_cyclicIdempotent`, `ZMod.cyclicIdempotent_compl_of_ne_zero`, `ZMod.exists_card_le_half_cyclicIdempotent_conc`: cyclic idempotent exponential sums on `ZMod q`, discrete Fourier transform, complement symmetry, and half-cardinality reduction.
- `ZMod.gkTestFun`, `ZMod.gkSpectrum`, `ZMod.sum_norm_gkTestFun`, `ZMod.dft_gkTestFun_eq_gkSpectrum`, `ZMod.invDFT_gkSpectrum_eq_gkTestFun`, `ZMod.sum_gkSpectrum`, `ZMod.one_le_abs_gkSpectrum`: the Green–Konyagin test pair $(g_H, \psi_H)$ on `ZMod q`.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicIdempotent (Cyclic Idempotents and the Green-Konyagin Test Pair on ZMod q). (15 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicIdempotent (Cyclic Idempotents and the Green-Konyagin Test Pair on ZMod q). (15 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.CyclicIdempotent (Cyclic Idempotents and the Green-Konyagin Test Pair on ZMod q). (3 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*


### Symmetric Dirichlet Kernel Bounds and Elementary Taylor Estimates

`PaperLib.Analysis.HarmonicIdempotentConcentration.DirichletKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/DirichletKernel.lean) · 16 public theorems · 1 definitions · 1,173 lines

This module collects self-contained analytic estimates for the symmetric Dirichlet kernel and elementary real and complex remainder bounds:

- `AddCircle.symDirichlet`: the symmetric Dirichlet kernel $D_L(w) = 1 + 2 \sum_{k=1}^L \cos(2\pi k w)$, together with its Fourier-character factorization, exact sine identity, and pointwise bounds.
- `AddCircle.rpow_norm_add_unit_taylor`: first-order complex Taylor expansion of $\|u + v\|^p$ around $u$ for $\|v\| = 1$ and $p > 2$.
- `AddCircle.integral_abs_symDirichlet_rpow_le`, `AddCircle.integral_abs_symDirichlet_rpow_ge`, `AddCircle.signed_dirichlet_integral_ge`, and `AddCircle.dirichlet_error_integral_le`: sharp order-of-magnitude $L^q$ and signed $L^{p-1}$ integral bounds for $D_L$ on $[-1/2, 1/2]$.
- `AddCircle.abs_log_one_add_sub_le` and `AddCircle.abs_exp_sub_exp_le`: elementary logarithm and exponential approximation bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`symDirichlet`

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.DirichletKernel (Symmetric Dirichlet Kernel Bounds and Elementary Taylor Estimates). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.DirichletKernel (Symmetric Dirichlet Kernel Bounds and Elementary Taylor Estimates). (1 declaration; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


### Dirichlet-Kernel Peaking Profiles for Non-Even Exponents $p > 2$

`PaperLib.Analysis.HarmonicIdempotentConcentration.DirichletPeaking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/DirichletPeaking.lean) · 1 public theorems · 1 definitions · 958 lines

This module constructs peaking profiles at $\alpha = 1 / 2$ for every non-even exponent $p > 2$ (that is, $p \neq 2 m$ for all $m \ge 1$), establishing `AddCircle.bonamiRevesz_peaking_half_of_two_lt`.

**Main declarations**

- `AddCircle.bonamiRevesz_peaking_half_of_two_lt`: gap-idempotent $L^p$ peaking at $\alpha = 1 / 2$ for every $p > 2$ not equal to a positive even integer.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.DirichletPeaking (Dirichlet-Kernel Peaking Profiles for Non-Even Exponents p > 2). (1 declaration; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


### Unconditional Peaking of Taylor Dirichlet Kernels and Fejér Polynomials

`PaperLib.Analysis.HarmonicIdempotentConcentration.FejerDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/FejerDirichlet.lean) · 23 public theorems · 2 definitions · 1,108 lines

This module establishes self-contained unconditional local $L^p$ and $L^1$ concentration on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$) for Taylor Dirichlet kernels and positive definite Fejér trigonometric polynomials, together with sharp two-sided logarithmic $L^1$ growth bounds for Taylor Dirichlet kernels:

1. **Taylor Dirichlet kernels** (`AddCircle.taylorDirichlet`, `AddCircle.norm_taylorDirichlet_le`, `AddCircle.exists_atTop_taylorDirichlet_peaking_zero`): one-sided Dirichlet idempotents $D_n = T_{\{0, \dots, n - 1\}}$, the circle-norm Jordan bound $\|D_n(u)\| \le (2\|u\|)^{-1}$ for $u \neq 0$, and uniform-tail $(1 - \varepsilon)$ $L^p([0, 1])$ concentration ($p > 1$) on arbitrary high-density measurable subsets of $[-\delta, \delta]$.
2. **Fejér trigonometric polynomials** (`AddCircle.torusFejerPoly`, `AddCircle.natCast_mul_torusFejerPoly_eq_norm_taylorDirichlet_sq`, `AddCircle.isFourierMajorant_self_torusFejerPoly`, `AddCircle.intervalIntegral_norm_torusFejerPoly_eq_one`, `AddCircle.exists_torusFejerPoly_peaking_zero_and_half`): the algebraic identity $N \Phi_N(u) = \|D_N(u)\|^2$, Fourier self-majorancy, unit $L^1([0, 1])$ normalization, and simultaneous $(1 - \varepsilon)$ $L^1([0, 1])$ peaking around $0$ and (after half-period translation) around $1 / 2$.
3. **Dirichlet-kernel $L^1$ bounds and sharpness** (`AddCircle.two_div_pi_sq_mul_harmonic_le_integral_norm_taylorDirichlet`, `AddCircle.two_div_pi_sq_mul_log_le_integral_norm_taylorDirichlet`, `AddCircle.integral_norm_taylorDirichlet_le_one_add_log`, `AddCircle.not_exists_rpow_lower_bound_taylorDirichlet`, `AddCircle.integral_norm_taylorDirichlet_le_sqrt`): harmonic and logarithmic $L^1$ lower bounds, the matching $1 + \log n$ upper bound, refutation of any positive power-law $L^1$ lower bound, and the Parseval/Cauchy–Schwarz $\sqrt{n}$ upper bound.

**Main declarations**

- `AddCircle.taylorDirichlet`, `AddCircle.norm_taylorDirichlet_le`, `AddCircle.norm_taylorDirichlet_coe_le`, `AddCircle.exists_atTop_taylorDirichlet_peaking_zero`, `AddCircle.exists_taylorDirichlet_peaking_zero`: Taylor Dirichlet kernels, circle-norm Jordan bound, and unconditional $L^p$ ($p > 1$) peaking at $0$.
- `AddCircle.torusFejerPoly`, `AddCircle.natCast_mul_torusFejerPoly_eq_norm_taylorDirichlet_sq`, `AddCircle.isFourierMajorant_self_torusFejerPoly`, `AddCircle.intervalIntegral_norm_torusFejerPoly_eq_one`, `AddCircle.exists_torusFejerPoly_peaking_zero_and_half`, `AddCircle.exists_torusFejerPoly_peaking_zero`, `AddCircle.exists_modulatedFejerPoly_peaking_half`: Fejér trigonometric polynomials on `UnitAddCircle`, Dirichlet-square identity, and unconditional $L^1$ peaking at $0$ and $1 / 2$.
- `AddCircle.two_div_pi_sq_mul_harmonic_le_integral_norm_taylorDirichlet`, `AddCircle.two_div_pi_sq_mul_log_le_integral_norm_taylorDirichlet`, `AddCircle.integral_norm_taylorDirichlet_le_one_add_log`, `AddCircle.not_exists_rpow_lower_bound_taylorDirichlet`, `AddCircle.integral_norm_taylorDirichlet_le_sqrt`: harmonic and logarithmic $L^1$ lower bounds, matching $1 + \log n$ upper bound, power-law sharpness refutation, and $\sqrt{n}$ Parseval upper bound for `AddCircle.taylorDirichlet`.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.FejerDirichlet (Unconditional Peaking of Taylor Dirichlet Kernels and Fejér Polynomials). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.FejerDirichlet (Unconditional Peaking of Taylor Dirichlet Kernels and Fejér Polynomials). (8 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


### Equidistribution Realization for Large-Gap Taylor Idempotents

`PaperLib.Analysis.HarmonicIdempotentConcentration.GapPeakingAmplify` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/GapPeakingAmplify.lean) · 13 public theorems · 2 definitions · 1,018 lines

This module provides the deterministic equidistribution and telescoping frequency-gap realization engine on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$):

1. **Generalized Fejér equidistribution** (`AddCircle.tendsto_setIntegral_mul_periodic`): for any $w \in L^1([a, b])$ and continuous $g : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ that is $1$-periodic in the second coordinate, $\int_{[a, b]} w(x)\, g(x, M x)\,dx \to \int_{[a, b]} w(x) \int_0^1 g(x, y)\,dy\,dx$ as $M \to \infty$.
2. **Telescoping frequency-gap realization** (`AddCircle.trigPoly3`, `AddCircle.avgRpow3`, `AddCircle.exists_taylorIdempotent_approx_prod_avgRpow3`): for any nonempty finite set $S \subset \mathbb{N}^3$ whose second-and-third frequency pairs are distinct, any scale list $s : \mathrm{Fin}\,R \to \mathbb{N}$, and any gap threshold $N \in \mathbb{N}$, rapidly growing fast frequencies realize the dilated product $\prod_t \mathrm{avgRpow3}(S, p, s_t x)$ within arbitrary tolerance $\tau > 0$ on both $E \cap [\alpha - \delta, \alpha + \delta]$ and $[0, 1]$ by a single Taylor idempotent $T_H$ with `AddCircle.HasFreqGapsGt N H`.

**Main declarations**

- `AddCircle.tendsto_setIntegral_mul_periodic`: generalized Fejér equidistribution with an $L^1$ weight.
- `AddCircle.trigPoly3`, `AddCircle.avgRpow3`: three-frequency-coordinate idempotent trigonometric polynomials and their two-variable $L^p$ averages.
- `AddCircle.exists_taylorIdempotent_approx_prod_avgRpow3`: telescoping Fejér realization of finite products of dilated `AddCircle.avgRpow3` profiles by large-gap Taylor idempotents.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.GapPeakingAmplify (Equidistribution Realization for Large-Gap Taylor Idempotents). (13 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


### The Green–Konyagin Cyclic Littlewood Megatheorem and McGehee–Pigno–Smith $L^1$ Theorem

`PaperLib.Analysis.HarmonicIdempotentConcentration.GreenKonyagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/GreenKonyagin.lean) · 29 public theorems · 0 definitions · 1,060 lines

This module connects one-sided Taylor idempotent trigonometric polynomials on `UnitAddCircle` with cyclic convolution idempotents on `ZMod q`, proves unconditional discrete Fourier, Parseval, and sharpness results, declares the canonical Green–Konyagin cyclic Littlewood polylogarithmic megatheorem, proves the McGehee–Pigno–Smith / Konyagin solution of Littlewood's $L^1$ norm conjecture under standard Lean axioms, and deduces their quantitative and qualitative corollaries:

1. **Unconditional discrete bounds, Parseval identity, and hypothesis sharpness**: evaluating `AddCircle.taylorIdempotent` on the rational $q$-torsion grid recovers `ZMod.cyclicIdempotent` (`ZMod.taylorIdempotent_coe_grid_eq_cyclicIdempotent`); discrete Fourier inversion yields $\ell^1 \to \ell^\infty$ estimates (`ZMod.abs_le_sum_norm_invDFT`, `ZMod.one_le_sum_norm_invDFT_of_one_le_abs`), small-modulus identities on `ZMod 3` and `ZMod 2`, the sharp $2/3$ ceiling (`ZMod.two_mul_norm_rpow_le_two_thirds_sum`, `ZMod.two_mul_norm_rpow_eq_two_thirds_sum_zmod_three`), the Bonami–Révész exponent upgrade (`ZMod.cyclic_conc_rpow_upgrade`, `ZMod.cyclic_conc_one_of_le_one`), discrete Parseval (`ZMod.sum_norm_sq_cyclicIdempotent`), and sharpness counterexamples showing that both the mean-zero and primality hypotheses are indispensable in Green–Konyagin (`ZMod.sum_norm_invDFT_const_one`, `ZMod.not_greenKonyagin_polylog_without_mean_zero`, `ZMod.not_greenKonyagin_polylog_without_prime`).
2. **Green–Konyagin cyclic Littlewood megatheorem and failure of uniform $\ell^p$ concentration**: the canonical megatheorem `ZMod.greenKonyagin_polylog_bound` (for every $\alpha < 1/3$) implies the qualitative cyclic Littlewood theorem (`ZMod.greenKonyagin_cyclic_littlewood`), its `ZMod.dft` dual (`ZMod.exists_dft_lt_of_l1_le`), prime-threshold decay and impossibility of prime-uniform $\ell^p$ concentration for $0 < p \le 1$ (`ZMod.exists_prime_threshold_l1_conc`, `ZMod.not_uniform_l1_conc`, `ZMod.exists_prime_threshold_lp_conc_of_le_one`, `ZMod.not_uniform_lp_conc_of_le_one`), and polylogarithmic $\ell^1$ concentration decay (`ZMod.cyclic_l1_conc_le_log_rpow`).
3. **McGehee–Pigno–Smith / Konyagin solution of Littlewood's $L^1$ norm conjecture**: proved under standard Lean axioms, singleton evaluation, Cauchy–Schwarz $\sqrt{|S|}$ upper bound, and failure without strict monotonicity (`AddCircle.integral_norm_trigIdempotent_singleton`, `AddCircle.integral_norm_trigIdempotent_le_sqrt`, `AddCircle.not_mcGeheePignoSmith_without_strictMono`), followed by the theorem in Lean with standard axioms `AddCircle.mcGeheePignoSmith_l1_lower_bound` and logarithmic $L^1$ lower bounds for unit-lower- bounded exponential sums, idempotent trigonometric polynomials, Taylor idempotents, and general-period `AddCircle T` (`AddCircle.littlewood_l1_norm_of_one_le_norm`, `AddCircle.littlewood_l1_norm_trigIdempotent`, `AddCircle.littlewood_l1_norm_taylorIdempotent`, `AddCircle.littlewood_l1_norm_trigIdempotent_addCircle`).

**Main declarations**

- `ZMod.taylorIdempotent_coe_grid_eq_cyclicIdempotent`, `ZMod.abs_le_sum_norm_invDFT`, `ZMod.exists_norm_invDFT_le_zmod_three`, `ZMod.exists_norm_invDFT_le_zmod_two`, `ZMod.two_mul_norm_rpow_le_two_thirds_sum`, `ZMod.two_mul_norm_rpow_eq_two_thirds_sum_zmod_three`, `ZMod.cyclic_conc_rpow_upgrade`, `ZMod.cyclic_conc_one_of_le_one`: unconditional rational-grid, inverse-Fourier, $2/3$-ceiling, and exponent-upgrade bounds on `ZMod q`.
- `ZMod.one_le_sum_norm_invDFT_of_one_le_abs`, `ZMod.sum_norm_sq_cyclicIdempotent`, `ZMod.sum_norm_invDFT_const_one`, `ZMod.not_greenKonyagin_polylog_without_mean_zero`, `ZMod.not_greenKonyagin_polylog_without_prime`: proved under standard Lean axioms, base-case bounds, discrete Parseval, and hypothesis-sharpness counterexamples for Green–Konyagin.
- `ZMod.greenKonyagin_polylog_bound`, `ZMod.greenKonyagin_cyclic_littlewood`, `ZMod.exists_dft_lt_of_l1_le`, `ZMod.exists_prime_threshold_l1_conc`, `ZMod.not_uniform_l1_conc`, `ZMod.exists_prime_threshold_lp_conc_of_le_one`, `ZMod.not_uniform_lp_conc_of_le_one`, `ZMod.cyclic_l1_conc_le_log_rpow`: the Green–Konyagin polylogarithmic megatheorem, Fourier duality, and failure of prime-uniform $\ell^p$ concentration for $0 < p \le 1$.
- `AddCircle.integral_norm_trigIdempotent_singleton`, `AddCircle.integral_norm_trigIdempotent_le_sqrt`, `AddCircle.not_mcGeheePignoSmith_without_strictMono`, `AddCircle.mcGeheePignoSmith_l1_lower_bound`, `AddCircle.littlewood_l1_norm_of_one_le_norm`, `AddCircle.littlewood_l1_norm_trigIdempotent`, `AddCircle.littlewood_l1_norm_taylorIdempotent`, `AddCircle.littlewood_l1_norm_trigIdempotent_addCircle`: base cases under standard Lean axioms and sharpness witness, the McGehee–Pigno–Smith $L^1$ theorem, and Littlewood $L^1$ norm corollaries.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.GreenKonyagin (The Green-Konyagin Cyclic Littlewood Megatheorem and McGehee-Pigno-Smith L^1 Theorem). (15 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.GreenKonyagin (The Green-Konyagin Cyclic Littlewood Megatheorem and McGehee-Pigno-Smith L^1 Theorem). (14 declarations; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*


### McGehee–Pigno–Smith Solution of Littlewood's $L^1$ Norm Conjecture

`PaperLib.Analysis.HarmonicIdempotentConcentration.LittlewoodL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/LittlewoodL1.lean) · 1 public theorems · 3 definitions · 1,103 lines

This module proves the quantitative McGehee–Pigno–Smith (1981) $L^1$ lower bound for exponential sums on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$) with strictly increasing integer frequencies, using only finite trigonometric polynomials: $$\frac{1}{80} \sum_{j = 0}^{N - 1} \frac{\|c_j\|}{j + 1} \le \int_{\mathrm{UnitAddCircle}} \left\|\sum_{j = 0}^{N - 1} c_j e_{n_j}(u)\right\|\,du.$$

**Main declarations**

- `AddCircle.mcGeheePignoSmith_l1_lower_bound_const`: the McGehee–Pigno–Smith $L^1$ lower bound with explicit absolute constant $1/80$.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.LittlewoodL1 (McGehee-Pigno-Smith Solution of Littlewood's L^1 Norm Conjecture). (1 declaration; Green & Konyagin 2009; McGehee, Pigno & Smith 1981; Bourgain 1999)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*


### Symmetries, Dichotomy Characterizations, and Corollaries of Gap-Idempotent Peaking

`PaperLib.Analysis.HarmonicIdempotentConcentration.PeakingCorollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/PeakingCorollaries.lean) · 24 public theorems · 0 definitions · 518 lines

This module extends `PaperLib.Analysis.HarmonicIdempotentConcentration.BonamiRevesz` with (under standard Lean axioms) symmetry and localization consequences of `AddCircle.HasGapPeakingAt` together with the complete peaking dichotomy at integer and half-integer centers on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$):

1. **Under standard Lean axioms, symmetries and localization**: integer-shift invariance (`AddCircle.HasGapPeakingAt.add_int`, `AddCircle.hasGapPeakingAt_add_int_iff`), reflection invariance (`AddCircle.HasGapPeakingAt.neg`, `AddCircle.hasGapPeakingAt_neg_iff`), shifted even-exponent impossibility (`AddCircle.not_hasGapPeakingAt_int_add_half_two_mul`), full-interval specialization (`AddCircle.HasGapPeakingAt.exists_Icc_peaking`), and torus-arc / torus-set lifting around $0 \in \mathrm{UnitAddCircle}$ (`AddCircle.HasGapPeakingAt.exists_torus_arc_peaking_zero`, `AddCircle.HasGapPeakingAt.exists_torus_peaking_zero`).
2. **Complete peaking dichotomies and $L^p$ / $L^1$ specializations**: exact `iff` characterizations at $0$, $1/2$, $k$, and $k + 1/2$ (`AddCircle.hasGapPeakingAt_zero_iff`, `AddCircle.hasGapPeakingAt_half_iff`, `AddCircle.hasGapPeakingAt_half_iff_not_exists_even`, `AddCircle.hasGapPeakingAt_int_iff`, `AddCircle.hasGapPeakingAt_int_add_half_iff`), sub-quadratic and odd-integer specializations at $1/2$, unconditional interval and torus peaking around $0$ and $1/2$, and dedicated $L^1$ torus and product-dilation corollaries.

**Main declarations**

- `AddCircle.HasGapPeakingAt.add_int`, `AddCircle.hasGapPeakingAt_add_int_iff`, `AddCircle.HasGapPeakingAt.neg`, `AddCircle.hasGapPeakingAt_neg_iff`, `AddCircle.not_hasGapPeakingAt_int_add_half_two_mul`: proved under standard Lean axioms, translation and reflection symmetries of `AddCircle.HasGapPeakingAt` and shifted even-exponent obstruction.
- `AddCircle.HasGapPeakingAt.exists_Icc_peaking`, `AddCircle.HasGapPeakingAt.exists_torus_arc_peaking_zero`, `AddCircle.HasGapPeakingAt.exists_torus_peaking_zero`: proved under standard Lean axioms, interval specialization and torus lifting around $0$.
- `AddCircle.hasGapPeakingAt_zero_iff`, `AddCircle.hasGapPeakingAt_half_iff`, `AddCircle.hasGapPeakingAt_half_iff_not_exists_even`, `AddCircle.hasGapPeakingAt_int_iff`, `AddCircle.hasGapPeakingAt_int_add_half_iff`: complete (under standard Lean axioms) exponent dichotomies at integer and half-integer centers.
- `AddCircle.hasGapPeakingAt_half_of_lt_two`, `AddCircle.hasGapPeakingAt_half_two_mul_add_one`, `AddCircle.exists_Icc_peaking_zero`, `AddCircle.exists_Icc_peaking_half`, `AddCircle.exists_torus_arc_peaking_zero`, `AddCircle.exists_torus_peaking_zero`, `AddCircle.exists_torus_arc_peaking_one_zero`, `AddCircle.exists_torus_arc_peaking_one_half`, `AddCircle.exists_torus_peaking_one_half`, `AddCircle.exists_product_taylorIdempotent_one_zero`, `AddCircle.exists_product_taylorIdempotent_one_half`: unconditional $L^p$ and $L^1$ peaking specializations.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.PeakingCorollaries (Symmetries, Dichotomy Characterizations, and Corollaries of Gap-Idempotent Peaking). (15 declarations; Bonami & Révész 2009; McGehee, Pigno & Smith 1981; Green & Konyagin 2009)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.PeakingCorollaries (Symmetries, Dichotomy Characterizations, and Corollaries of Gap-Idempotent Peaking). (9 declarations; Bonami & Révész 2009; McGehee, Pigno & Smith 1981; Green & Konyagin 2009)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Bonami & Révész 2009](https://doi.org/10.1353/ajm.0.0065), *Integral concentration of idempotent trigonometric polynomials with gaps*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*


### Inverse DFT Setup and Relative Chang Decomposition on `ZMod q`

`PaperLib.Analysis.HarmonicIdempotentConcentration.RelativeChang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/RelativeChang.lean) · 11 public theorems · 4 definitions · 622 lines

Flags: 1 formalization caveat

This module provides the discrete Fourier representation of Bohr averages on `ZMod q` and proves a relative Chang decomposition theorem via Riesz products and exponential Jensen's inequality:

1. Normalized real-spectrum inverse DFT `ZMod.invDFTReal`, Fourier inversion, pointwise `ℓ¹ → ℓ∞` bounds, and Bohr-average Fourier identities.
2. Relative dissociation `ZMod.IsRelDissociated`, Riesz-product expectation bound `ZMod.riesz_prod_avg_le`, and relative Chang decomposition `ZMod.relative_chang`.

**Main declarations**

- `ZMod.invDFTReal`, `ZMod.ofReal_eq_sum_invDFTReal`, `ZMod.ofReal_bohrAvg_eq_sum`
- `ZMod.IsRelDissociated`, `ZMod.riesz_prod_avg_le`, `ZMod.relative_chang`

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.RelativeChang (Inverse DFT Setup and Relative Chang Decomposition on ZMod q). (11 declarations; Green & Konyagin 2009; Bourgain 1999; Chang 2002; Sanders 2012)

**Sources**: [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Bourgain 1999](https://doi.org/10.1007/s000390050105), *On Triples in Arithmetic Progression*; [Chang 2002](https://doi.org/10.1215/s0012-7094-02-11331-3), *A polynomial bound in Freiman's theorem*; [Sanders 2012](https://doi.org/10.2140/apde.2012.5.627), *On the Bogolyubov–Ruzsa lemma*


### Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra

`PaperLib.Analysis.HarmonicIdempotentConcentration.TaylorIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/TaylorIdempotent.lean) · 67 public theorems · 6 definitions · 811 lines

This module develops the continuous harmonic-analytic foundations on the additive circle `AddCircle T` and the unit circle `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$) underlying concentration and peaking properties of idempotent trigonometric polynomials:

1. **Hardy–Littlewood Fourier majorants** (`AddCircle.IsFourierMajorant`): integrable functions $f, g : \mathrm{AddCircle}\,T \to \mathbb{C}$ whose Fourier coefficients $\widehat{g}(n)$ are real and satisfy $\|\widehat{f}(n)\| \le \mathrm{Re}\,\widehat{g}(n)$, together with closure under pointwise conjugation (`AddCircle.IsFourierMajorant.conj`), $L^2$ and continuous products (`AddCircle.IsFourierMajorant.mul_of_memLp_two`, `AddCircle.IsFourierMajorant.mul_of_continuous`), and positive powers (`AddCircle.IsFourierMajorant.pow_of_continuous`).
2. **Idempotent trigonometric polynomials** (`AddCircle.trigIdempotent`, `AddCircle.IsIdempotentTrigPoly`) on `AddCircle T`: finite sums $\sum_{n \in S} e_n(x)$ with $0$–$1$ Fourier coefficients, self-majorization, reflection norm symmetry, and Parseval $L^2$ cardinality identity (`AddCircle.integral_norm_sq_trigIdempotent`).
3. **Frequency-gap predicates and Taylor idempotents** (`AddCircle.HasFreqGapsGt`, `AddCircle.taylorIdempotent`, `AddCircle.taylorProdSupport`): one-sided idempotent exponential sums $T_H(x) = \sum_{h \in H} e_h(x)$ for $H \subset \mathbb{N}$ on `UnitAddCircle`, frequency dilation (`AddCircle.taylorIdempotent_map_mul`), strict $L^p$ positivity, and the product-dilation algebra $T_{H_1}(x) T_{H_2}(q \cdot x) = T_{H_{12}}(x)$ with gap preservation (`AddCircle.taylorIdempotent_mul_comp_nsmul`, `AddCircle.hasFreqGapsGt_taylorProdSupport`).

**Main declarations**

- `AddCircle.IsFourierMajorant`, `AddCircle.isFourierMajorant_self_iff`, `AddCircle.IsFourierMajorant.conj`, `AddCircle.IsFourierMajorant.mul_of_memLp_two`, `AddCircle.IsFourierMajorant.mul_of_continuous`, `AddCircle.IsFourierMajorant.pow_of_continuous`: Hardy–Littlewood Fourier majorants on `AddCircle T` and algebraic closure laws.
- `AddCircle.trigIdempotent`, `AddCircle.fourierCoeff_trigIdempotent`, `AddCircle.integral_norm_sq_trigIdempotent`, `AddCircle.IsIdempotentTrigPoly`: idempotent trigonometric polynomials on `AddCircle T` and Parseval $L^2$ norm identity.
- `AddCircle.HasFreqGapsGt`, `AddCircle.hasFreqGapsGt_iff_natAbs`, `AddCircle.hasFreqGapsGt_map_mul`, `AddCircle.taylorIdempotent`, `AddCircle.fourierCoeff_taylorIdempotent`, `AddCircle.integral_norm_sq_taylorIdempotent`: frequency-gap sets and Taylor idempotents on `UnitAddCircle`.
- `AddCircle.taylorProdSupport`, `AddCircle.card_taylorProdSupport`, `AddCircle.taylorIdempotent_mul_comp_nsmul`, `AddCircle.hasFreqGapsGt_taylorProdSupport`: product-dilation support, exact cardinality, polynomial factorization, and gap preservation.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TaylorIdempotent (Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TaylorIdempotent (Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TaylorIdempotent (Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TaylorIdempotent (Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra). (15 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)
- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TaylorIdempotent (Fourier Majorants, Idempotent Trigonometric Polynomials, and Taylor Gap Algebra). (7 declarations; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


### Triadic Peaking Amplification for Gap Taylor Idempotents

`PaperLib.Analysis.HarmonicIdempotentConcentration.TriadicPeaking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/HarmonicIdempotentConcentration/TriadicPeaking.lean) · 1 public theorems · 3 definitions · 1,012 lines

This module implements the deterministic triadic-product amplification engine on `UnitAddCircle` ($\mathbb{T} = \mathbb{R}/\mathbb{Z}$), building on the telescoping Fejér realization in `PaperLib.Analysis.HarmonicIdempotentConcentration.GapPeakingAmplify`.

**Main declarations**

- `AddCircle.gapPeaking_of_uniform_approx_profile`: deterministic triadic amplification criterion for gap-idempotent $L^p$ peaking at half-integer centers $2\alpha \in \mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Proved harmonic-analytic and inequality results in HarmonicIdempotentConcentration.TriadicPeaking (Triadic Peaking Amplification for Gap Taylor Idempotents). (1 declaration; McGehee, Pigno & Smith 1981; Green & Konyagin 2009; Carleson 1966)

**Sources**: [Zygmund 2003](https://doi.org/10.1017/cbo9781316036587), *Trigonometric Series*; [Graham & McGehee 1979](https://doi.org/10.1007/978-1-4612-9976-9), *Essays in Commutative Harmonic Analysis*; [McGehee, Pigno & Smith 1981](https://doi.org/10.2307/2007000), *Hardy's Inequality and the L1 Norm of Exponential Sums*; [Green & Konyagin 2009](https://doi.org/10.4153/cjm-2009-007-4), *On the Littlewood Problem Modulo a Prime*; [Carleson 1966](https://doi.org/10.1007/bf02392815), *On convergence and growth of partial sums of Fourier series*


