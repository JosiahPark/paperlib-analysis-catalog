# Box Integral

Area `PaperLib.Analysis.BoxIntegral` of DeepMind's PaperLib: 6 modules, 222 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ByParts` | 34 | Indefinite Henstock Primitives, Integration by Parts, and the Multiplier Theorem |
| `Convergence` | 31 | Monotone, Beppo Levi, and Pratt–Gordon Sandwich Convergence for Box Integrals |
| `Functoriality` | 47 | Continuous Linear Functoriality, Cartesian Products, and Uniform Convergence for Box Integrals |
| `Hierarchy` | 44 | Positivity Equivalence, McShane–Lebesgue Characterization, and the Box Integration Hierarchy |
| `LebesgueCriterion` | 9 | Lebesgue's Criterion for Multidimensional Riemann Integrability |
| `Variation` | 57 | Box Variation of Additive Set Functions and the Saks–Henstock Inequality |

### Indefinite Henstock Primitives, Integration by Parts, and the Multiplier Theorem

`PaperLib.Analysis.BoxIntegral.ByParts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/ByParts.lean) · 34 public theorems · 1 definitions · 946 lines

Flags: 1 formalization caveat

This module develops the one-dimensional calculus of oriented Henstock–Kurzweil interval integrals: the totalized indefinite primitive `henstockPrimitive f a t`, Chasles increment laws, Hake–Saks– Henstock continuity without absolute integrability, continuity-point differentiability (Fundamental Theorem of Calculus Part I), symmetric bilinear integration by parts with countable exceptional sets, and the Sargent–Gordon–Henstock multiplier theorem without primitive differentiability.

**Main declarations**

- `TauCeti.BoxIntegral.henstockPrimitive`: indefinite oriented Henstock–Kurzweil primitive `∫_a^t f` (returning `0` when `f` is not Henstock–Kurzweil integrable from `a` to `t`).
- `HenstockIntervalIntegrable.hasHenstockIntervalIntegral_sub_henstockPrimitive`, `TauCeti.BoxIntegral.HenstockIntervalIntegrable.henstockPrimitive_sub_henstockPrimitive`: Chasles increment formulas across arbitrary `s, t ∈ uIcc a b`.
- `TauCeti.BoxIntegral.HenstockIntervalIntegrable.continuousOn_henstockPrimitive`: Hake–Saks–Henstock continuity of `henstockPrimitive f a` on `uIcc a b`.
- `TauCeti.BoxIntegral.HenstockIntervalIntegrable.hasDerivWithinAt_henstockPrimitive`, `TauCeti.BoxIntegral.HenstockIntervalIntegrable.hasDerivAt_henstockPrimitive`: Fundamental Theorem of Calculus Part I at continuity points of `f`.
- `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_bilinear_add_deriv`, `TauCeti.BoxIntegral.henstockIntervalIntegrable_bilinear_iff`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_bilinear_by_parts_left`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_bilinear_by_parts_right`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_bilinear_of_intervalIntegrable_left`: bilinear integration by parts with countable exceptional sets.
- `TauCeti.BoxIntegral.intervalIntegrable_bilinear_henstockPrimitive`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_bilinear_multiplier`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_smul_multiplier`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_mul_multiplier`: Sargent–Gordon–Henstock multiplier theorem for Lipschitz multipliers with Bochner-integrable derivatives.
- `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_one_add_mul_deriv_oscillatoryPrimitive`, `TauCeti.BoxIntegral.not_intervalIntegrable_one_add_mul_deriv_oscillatoryPrimitive`: explicit non-Lebesgue Henstock–Kurzweil integrable product `(1 + t) w'(t)` on `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.ByParts: indefinite oriented Henstock-Kurzweil primitives, Hake-Saks-Henstock continuity, Fundamental Theorem of Calculus, integration by parts, and bounded-variation multipliers. (34 declarations; Gordon & Lasher 1967; Lee 2005; Kurzweil 1957)

**Sources**: [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Bartle 2001](https://doi.org/10.1090/gsm/032), *A Modern Theory of Integration*; [Henstock 1991](https://doi.org/10.1093/oso/9780198535669.001.0001), *The General Theory of Integration*; [Kurzweil 1957](https://doi.org/10.21136/cmj.1957.100258), *Generalized ordinary differential equations and continuous dependence on a parameter*; [Lee 2003](https://doi.org/10.1112/s0024611503014163), *A Full Descriptive Definition of the Henstock–Kurzweil Integral in the Euclidean Space*; [Gordon & Lasher 1967](https://doi.org/10.1090/s0002-9939-1967-0210841-2), *An Elementary Proof of Integration by Parts for the Perron Integral*; [Lee 2005](https://doi.org/10.1017/s030500410500839x), *A characterisation of multipliers for the Henstock–Kurzweil integral*


### Monotone, Beppo Levi, and Pratt–Gordon Sandwich Convergence for Box Integrals

`PaperLib.Analysis.BoxIntegral.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/Convergence.lean) · 31 public theorems · 1 definitions · 910 lines

This module develops the monotone, series, and dominated convergence theorems for multidimensional non-Riemann gauge integrals (`l.bRiemann = false`, encompassing McShane, Henstock–Kurzweil, and generalized Perron `GP` integration) and their oriented one-dimensional Henstock–Kurzweil counterparts:

1. **Measurability-free monotone, antitone, and Beppo Levi series convergence**: over any global nonnegative scalar box-additive volume `v : ι →ᵇᵃ ℝ` (`∀ J, 0 ≤ v J`), if a pointwise nondecreasing sequence `f n : (ι → ℝ) → ℝ` on `Box.Icc I` converges pointwise on `Box.Icc I` to `g` and each `f n` has `l`-box integral `y n`, then `y` is nondecreasing and `g` is `l`-integrable on `I` if and only if `Set.range y` is bounded above; when bounded above, `y n → sSup (Set.range y)` and `g` has `l`-box integral `sSup (Set.range y)`. Neither measurability nor absolute integrability of `f n` is assumed, and the proof combines a diagonal convergence gauge with fiberwise Saks–Henstock subbox estimates. Dualizing yields antitone convergence to `sInf (Set.range y)`, and summing partial sums yields Beppo Levi term-by-term series integration.
2. **Pratt–Gordon sandwich dominated convergence around conditional baselines**: for any locally finite measure `μ` on `ι → ℝ` and any non-Riemann regime `l`, if `α, ω : (ι → ℝ) → ℝ` are `l`-box integrable on `I` (not necessarily Lebesgue integrable individually) with `ω - α` `μ|_I`-almost everywhere measurable, and a sequence `f n` satisfies `α x ≤ f n x ≤ ω x` on `Box.Icc I`, `f n - α` `μ|_I`-almost everywhere measurable, and `f n x → g x` `μ|_I`-almost everywhere, then `ω - α` is Lebesgue integrable on `I`, every `f n` and `g` are `l`-box integrable on `I`, and `integral I l (f n) → integral I l g`.
3. **Oriented interval specializations and non-Lebesgue sandwich witness**: one-dimensional oriented Henstock–Kurzweil monotone and sandwich convergence theorems on arbitrary endpoint pairs, together with an explicit conditional witness on `intervalBox 0 1 zero_lt_one` built from `oscillatoryDerivBoxFun` ($w'(x_0)$ for $w(t) = t^2 \sin(t^{-2})$) and $x_0^n$, where none of the minorant, majorant, approximants, or limit belongs to $L^1((0, 1])$, yet the Henstock integrals equal $\sin 1 + (n + 1)^{-1}$ and converge to $\sin 1$.

**Main declarations**

- `BoxIntegral.HasIntegral.nonneg_of_forall_nonneg`, `BoxIntegral.HasIntegral.le_of_forall_le`, `BoxIntegral.integral_le_integral_of_forall_le`: order monotonicity of box integrals over arbitrary nonnegative scalar box-additive volumes.
- `BoxIntegral.monotone_of_hasIntegral_monotone`, `BoxIntegral.bddAbove_range_of_hasIntegral_monotone`, `BoxIntegral.tendsto_sSup_of_hasIntegral_monotone`, `BoxIntegral.hasIntegral_sSup_of_monotone`, `BoxIntegral.integrable_of_monotone_tendsto_iff_bddAbove`, `BoxIntegral.hasIntegral_of_monotone_tendsto`: measurability-free monotone convergence theorem and boundedness `iff` criterion for non-Riemann box integrals.
- `BoxIntegral.antitone_of_hasIntegral_antitone`, `BoxIntegral.bddBelow_range_of_hasIntegral_antitone`, `BoxIntegral.tendsto_sInf_of_hasIntegral_antitone`, `BoxIntegral.hasIntegral_sInf_of_antitone`, `BoxIntegral.integrable_of_antitone_tendsto_iff_bddBelow`, `BoxIntegral.hasIntegral_of_antitone_tendsto`: measurability-free antitone convergence theorem.
- `BoxIntegral.hasIntegral_of_hasSum_nonneg`, `BoxIntegral.integrable_tsum_of_nonneg`, `BoxIntegral.integral_tsum_of_nonneg`: Beppo Levi nonnegative series integration over nonnegative scalar box-additive volumes.
- `BoxIntegral.integrableOn_sub_of_sandwich`, `BoxIntegral.integrable_seq_of_sandwich`, `BoxIntegral.integrable_limit_of_sandwich`, `BoxIntegral.tendsto_integral_of_sandwich`, `BoxIntegral.hasIntegral_tendsto_of_sandwich`: Pratt–Gordon sandwich dominated convergence theorem around conditionally gauge-integrable minorants and majorants.
- `BoxIntegral.hasHenstockIntervalIntegral_of_monotone_tendsto`, `BoxIntegral.hasHenstockIntervalIntegral_tendsto_of_sandwich`: oriented one-dimensional Henstock–Kurzweil monotone and sandwich convergence theorems.
- `BoxIntegral.oscillatoryPowBoxSeq`, `BoxIntegral.not_integrableOn_oscillatoryDerivBoxFun_add_one`, `BoxIntegral.not_integrableOn_oscillatoryPowBoxSeq`, `BoxIntegral.hasIntegral_henstock_oscillatoryPowBoxSeq`, `BoxIntegral.tendsto_integral_henstock_oscillatoryPowBoxSeq`: explicit non-Lebesgue sandwich convergence witness on `(0, 1]`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.Convergence: measurability-free monotone, Beppo Levi series, and Pratt-Gordon sandwich convergence theorems for multidimensional gauge integrals. (31 declarations; Pratt 1960; Kurzweil 1957; Fremlin 1994; Ang, Schmitt & Vy 1997)

**Sources**: [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Bartle 2001](https://doi.org/10.1090/gsm/032), *A Modern Theory of Integration*; [Henstock 1988](https://doi.org/10.1142/0510), *Lectures on the Theory of Integration*; [Kurzweil 1957](https://doi.org/10.21136/cmj.1957.100258), *Generalized ordinary differential equations and continuous dependence on a parameter*; [Pratt 1960](https://doi.org/10.1214/aoms/1177705988), *On Interchanging Limits and Integrals*; [Fremlin 1994](https://doi.org/10.1215/ijm/1255986726), *The Henstock and McShane integrals of vector-valued functions*; [Ang, Schmitt & Vy 1997](https://doi.org/10.36045/bbms/1105733252), *A multidimensional analogue of the Denjoy-Perron-Henstock-Kurzweil integral*


### Continuous Linear Functoriality, Cartesian Products, and Uniform Convergence for Box Integrals

`PaperLib.Analysis.BoxIntegral.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/Functoriality.lean) · 47 public theorems · 1 definitions · 764 lines

This module develops continuous `ℝ`-linear functoriality, continuous linear equivalence invariance, binary Cartesian product characterizations, sharpness of integrability guards on totalized integral values, and uniform convergence theorems across all eight `BoxIntegral.IntegrationParams` regimes as well as oriented one-dimensional Henstock--Kurzweil interval integrals (`TauCeti.BoxIntegral`).

**Main declarations**

- `BoxIntegral.BoxAdditiveMap.postcomp`: continuous `ℝ`-linear postcomposition of an operator-valued box-additive volume.
- `BoxIntegral.integralSum_postcomp`, `BoxIntegral.HasIntegral.postcomp`, `BoxIntegral.Integrable.postcomp`, `ContinuousLinearMap.integral_postcomp`, `ContinuousLinearEquiv.hasIntegral_postcomp_iff`, `BoxIntegral.integrable_postcomp_iff`, `BoxIntegral.integral_postcomp_equiv`: functoriality and equivalence invariance under volume postcomposition.
- `BoxIntegral.integralSum_comp_continuousLinearMap`, `BoxIntegral.HasIntegral.map_continuousLinearMap`, `BoxIntegral.HasIntegral.map_continuousLinearMap_volume`, `BoxIntegral.Integrable.map_continuousLinearMap`, `ContinuousLinearMap.integral_comp`, `ContinuousLinearEquiv.hasIntegral_comp_iff`, `BoxIntegral.integrable_comp_iff`, `BoxIntegral.integral_comp_equiv`: integrand postcomposition for scalar box-additive volumes.
- `TauCeti.BoxIntegral.HasHenstockIntervalIntegral.map_continuousLinearMap`, `TauCeti.BoxIntegral.HenstockIntervalIntegrable.map_continuousLinearMap`, `ContinuousLinearEquiv.hasHenstockIntervalIntegral_comp_iff`, `TauCeti.BoxIntegral.henstockIntervalIntegrable_comp_iff`: functoriality for oriented Henstock--Kurzweil interval integrals.
- `BoxIntegral.hasIntegral_prod_iff`, `BoxIntegral.integrable_prod_iff`, `BoxIntegral.integral_prod`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_prod_iff`, `TauCeti.BoxIntegral.henstockIntervalIntegrable_prod_iff`: Cartesian product characterizations.
- `BoxIntegral.integral_comp_snd_ne_of_not_integrable`, `BoxIntegral.exists_continuousLinearMap_integral_comp_ne`: sharpness of the `Integrable` guard on totalized `BoxIntegral.integral`.
- `BoxIntegral.norm_integralSum_le_of_le_const`, `BoxIntegral.HasIntegral.norm_le_of_le_const`, `BoxIntegral.HasIntegral.of_tendstoUniformlyOn`, `BoxIntegral.hasIntegral_of_tendstoUniformlyOn`, `BoxIntegral.integrable_of_tendstoUniformlyOn`, `BoxIntegral.tendsto_integral_of_tendstoUniformlyOn`, `TauCeti.BoxIntegral.HasHenstockIntervalIntegral.of_tendstoUniformlyOn`, `TauCeti.BoxIntegral.hasHenstockIntervalIntegral_of_tendstoUniformlyOn`, `TauCeti.BoxIntegral.henstockIntervalIntegrable_of_tendstoUniformlyOn`: norm bounds and uniform convergence theorems.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.Functoriality: continuous R-linear postcomposition functoriality, Cartesian product characterizations, and uniform convergence theorems for Banach-valued box integrals. (47 declarations; Gordon 1990; Fremlin 1994; Fremlin 1995)

**Sources**: [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Henstock 1991](https://doi.org/10.1093/oso/9780198535669.001.0001), *The General Theory of Integration*; [Gordon 1990](https://doi.org/10.1215/ijm/1255988170), *The McShane integral of Banach-valued functions*; [Fremlin 1994](https://doi.org/10.1215/ijm/1255986726), *The Henstock and McShane integrals of vector-valued functions*; [Fremlin 1995](https://doi.org/10.1215/ijm/1255986628), *The generalized McShane integral*


### Positivity Equivalence, McShane–Lebesgue Characterization, and the Box Integration Hierarchy

`PaperLib.Analysis.BoxIntegral.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/Hierarchy.lean) · 44 public theorems · 2 definitions · 886 lines

This module develops the order, absolute-integrability, and strict-separation structure of the multidimensional gauge integration lattice `BoxIntegral.IntegrationParams` (containing Riemann, McShane, Henstock–Kurzweil, and generalized Perron `GP` integration):

1. **Positivity equivalence and Banach-valued absolute integrability**: for any locally finite measure `μ` on `ι → ℝ`, any box `I`, and any non-Riemann regime `l` (`l.bRiemann = false`), a `μ|_I`-almost everywhere measurable function `f : (ι → ℝ) → ℝ` that is nonnegative on `Box.Icc I` has `l`-box integral `Y` if and only if `IntegrableOn f I μ` and `∫ x in I, f x ∂μ = Y`. Consequently, Lebesgue, McShane, Henstock–Kurzweil, and `GP` integrability coincide for nonnegative measurable integrands, and any `μ|_I`-almost everywhere strongly measurable Banach-valued integrand whose norm is box-integrable is Bochner integrable and McShane integrable with the Bochner norm bound.
2. **Lipschitz postcomposition on McShane integrals and McShane–Lebesgue equivalence**: for any global nonnegative scalar box-additive volume `v` (`∀ J, 0 ≤ v J`) and any Banach space `F`, postcomposing a McShane-integrable real function with a `K`-Lipschitz map `Φ : ℝ → F` preserves McShane integrability without any measurability hypothesis, via a two-tag switching argument on common prepartition refinements. Specializing `Φ` yields McShane closure under `|·|`, `max`, and `min`, and implies that a `μ|_I`-almost everywhere measurable real function is McShane integrable if and only if it is Lebesgue integrable.
3. **Darboux–Riemann boundedness and strict separation of integration regimes**: every function into a normed space that is Riemann integrable with respect to Lebesgue volume on `I` is norm bounded on `Box.Icc I` (without requiring completeness of the target space). On the unit interval box `TauCeti.BoxIntegral.intervalBox 0 1 zero_lt_one`, Dirichlet's rational indicator `dirichletBoxFun` separates McShane from Riemann integrability, while the conditional derivative `oscillatoryDerivBoxFun` of $t \mapsto t^2 \sin(t^{-2})$ separates Henstock–Kurzweil (and `GP`) from both McShane and Riemann integrability.

**Main declarations**

- `BoxIntegral.hasIntegral_iff_integrableOn_of_nonneg`, `BoxIntegral.integrable_iff_integrableOn_of_nonneg`, `BoxIntegral.integral_eq_setIntegral_of_nonneg`, `BoxIntegral.integrable_nonneg_tfae`: equivalence between non-Riemann gauge integrability and Lebesgue integrability for nonnegative `μ|_I`-almost everywhere measurable functions.
- `BoxIntegral.integrableOn_of_integrable_norm`, `BoxIntegral.hasIntegral_mcShane_of_integrable_norm`, `BoxIntegral.hasIntegral_of_integrable_norm`, `BoxIntegral.norm_integral_le_integral_norm_of_integrable_norm`: Banach-valued Bochner and McShane integrability from box integrability of the pointwise norm.
- `LipschitzWith.integrable_mcShane_comp`, `BoxIntegral.Integrable.abs_mcShane`, `BoxIntegral.Integrable.max_mcShane`, `BoxIntegral.Integrable.min_mcShane`: measurability-free Lipschitz and lattice closure of McShane integrability over nonnegative box-additive volumes.
- `BoxIntegral.integrable_mcShane_iff_integrableOn`, `BoxIntegral.hasIntegral_mcShane_iff_integrableOn`, `BoxIntegral.integral_mcShane_eq_setIntegral`: the McShane–Lebesgue equivalence theorem.
- `BoxIntegral.Integrable.bddAbove_norm_Icc_of_riemann`, `BoxIntegral.Integrable.isBounded_image_Icc_of_riemann`: Darboux–Riemann norm boundedness on closed boxes.
- `BoxIntegral.dirichletBoxFun`, `BoxIntegral.hasIntegral_mcShane_dirichletBoxFun`, `BoxIntegral.not_integrable_riemann_dirichletBoxFun`: McShane-integrable, non-Riemann-integrable rational indicator witness on `(0, 1]`.
- `BoxIntegral.oscillatoryDerivBoxFun`, `BoxIntegral.hasIntegral_henstock_oscillatoryDerivBoxFun`, `BoxIntegral.not_integrable_mcShane_oscillatoryDerivBoxFun`, `BoxIntegral.not_bddAbove_norm_oscillatoryDerivBoxFun`, `BoxIntegral.not_integrable_riemann_oscillatoryDerivBoxFun`: unbounded Henstock–Kurzweil integrable, non-McShane-integrable, non-Riemann-integrable derivative witness on `(0, 1]`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.Hierarchy: nonnegative integrability equivalence, McShane-Bochner-Lebesgue characterization, and strict separation witnesses across Riemann, McShane, Henstock-Kurzweil, and GP box integrals. (44 declarations; McShane 1973; Gordon 1990; Fremlin 1994; Davies & Schuss 1970)

**Sources**: [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Bartle 2001](https://doi.org/10.1090/gsm/032), *A Modern Theory of Integration*; [McShane 1973](https://doi.org/10.1080/00029890.1973.11993291), *A Unified Theory of Integration*; [Gordon 1990](https://doi.org/10.1215/ijm/1255988170), *The McShane integral of Banach-valued functions*; [Fremlin 1994](https://doi.org/10.1215/ijm/1255986726), *The Henstock and McShane integrals of vector-valued functions*; [Davies & Schuss 1970](https://doi.org/10.1112/jlms/2.part_3.561), *A Proof That Henstock's Integral Includes Lebesgue's*


### Lebesgue's Criterion for Multidimensional Riemann Integrability

`PaperLib.Analysis.BoxIntegral.LebesgueCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/LebesgueCriterion.lean) · 9 public theorems · 0 definitions · 441 lines

This module establishes Lebesgue's criterion characterizing multidimensional Riemann integrability for real-valued functions on compact rectangular boxes `Box.Icc I` in `ι → ℝ` with respect to Lebesgue measure `volume`, together with vector sublattice closure of Riemann integrable functions:

1. **Box boundary measure zero and Lebesgue's necessity criterion**: for any rectangular box `I : Box ι`, the boundary `Box.Icc I \ Box.Ioo I` has Lebesgue measure zero. Every real-valued function `f : (ι → ℝ) → ℝ` that is Riemann integrable on `I` with respect to Lebesgue volume is almost everywhere continuous within `Box.Icc I`, proved via a quantitative oscillation decomposition and two-tag switching on sufficiently fine Henstock partitions.
2. **Full Lebesgue criterion (`iff`)**: combining Darboux–Riemann boundedness (`BoxIntegral.Integrable.bddAbove_norm_Icc_of_riemann`), necessity, and Mathlib's sufficiency theorem (`BoxIntegral.integrable_of_bounded_and_ae_continuousWithinAt`), a real-valued function `f : (ι → ℝ) → ℝ` is Riemann integrable on `I` with respect to Lebesgue volume if and only if `f` is bounded on `Box.Icc I` and `volume.restrict (Box.Icc I)`-almost everywhere continuous within `Box.Icc I`.
3. **Vector sublattice closure and concrete witnesses**: as immediate consequences of Lebesgue's criterion, the space of real-valued Riemann integrable functions on `I` is closed under pointwise `sup` (`max`), `inf` (`min`), and absolute value `|·|`, and contains all functions continuous on `Box.Icc I`. Conversely, `dirichletBoxFun` is bounded on `[0, 1]` yet fails almost everywhere continuity within `Box.Icc (intervalBox 0 1 zero_lt_one)`.

**Main declarations**

- `BoxIntegral.volume_Icc_diff_Ioo_eq_zero`: the boundary `Box.Icc I \ Box.Ioo I` of any rectangular box has Lebesgue measure zero.
- `BoxIntegral.Integrable.ae_continuousWithinAt_of_riemann`: Lebesgue's necessity criterion — every real-valued Riemann integrable function on `I` is almost everywhere continuous within `Box.Icc I`.
- `BoxIntegral.integrable_riemann_iff_bounded_and_ae_continuousWithinAt`: full Lebesgue characterization of real-valued Riemann integrability on `I` with respect to Lebesgue volume.
- `BoxIntegral.Integrable.sup_riemann`, `BoxIntegral.Integrable.inf_riemann`, `BoxIntegral.Integrable.abs_riemann`, `BoxIntegral.integrable_riemann_const`, `BoxIntegral.integrable_riemann_of_continuousOn`: vector sublattice closure, constant, and continuous-function membership for Riemann integrability.
- `BoxIntegral.not_ae_continuousWithinAt_dirichletBoxFun`: concrete bounded non-a.e.-continuous witness on `[0, 1]` via `dirichletBoxFun`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.LebesgueCriterion: Lebesgue's almost-everywhere continuity criterion for multidimensional Riemann integrability on compact boxes and vector-lattice closure properties. (9 declarations; Brown 1936; McShane 1973)

**Sources**: [Bartle 2001](https://doi.org/10.1090/gsm/032), *A Modern Theory of Integration*; [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Brown 1936](https://doi.org/10.1080/00029890.1936.11987865), *A Proof of the Lebesgue Condition for Riemann Integrability*; [McShane 1973](https://doi.org/10.1080/00029890.1973.11993291), *A Unified Theory of Integration*


### Box Variation of Additive Set Functions and the Saks–Henstock Inequality

`PaperLib.Analysis.BoxIntegral.Variation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BoxIntegral/Variation.lean) · 57 public theorems · 6 definitions · 725 lines

This module develops the total variation theory of box-additive maps valued in seminormed additive commutative groups, constructs the extended and real box-additive variation majorants, upgrades the vector-valued Saks–Henstock lemma to absolute sum bounds for dual-paired and scalar box integrals, and establishes the bounded-variation dichotomy between Bochner-integrable and conditionally Henstock–Kurzweil-integrable primitives.

**Main declarations**

- `BoxIntegral.BoxAdditiveMap.partitionVariation`: finite sum `∑ K ∈ π.boxes, ‖Φ K‖₊` of subbox seminorms of a box-additive map `Φ : ι →ᵇᵃ[I₀] E` over a prepartition `π`.
- `BoxIntegral.BoxAdditiveMap.eBoxVariation`: extended box variation `⨆ (π : Prepartition J) (_ : π.IsPartition), ↑(Φ.partitionVariation π)` in `ℝ≥0∞`.
- `BoxIntegral.BoxAdditiveMap.HasBoundedBoxVariation`: finiteness of `Φ.eBoxVariation J` for all subboxes `↑J ≤ I₀`.
- `BoxIntegral.BoxAdditiveMap.partitionVariation_le_of_le`: refinement monotonicity of partition variation across partitions below `I₀`.
- `BoxIntegral.BoxAdditiveMap.sum_eBoxVariation_boxes`, `BoxIntegral.BoxAdditiveMap.eBoxVariationMap`: exact finite-partition additivity of extended box variation and its bundled `ℝ≥0∞`-valued box-additive map.
- `BoxIntegral.BoxAdditiveMap.realBoxVariation`: the nonnegative `ℝ`-valued box-additive variation majorant under `HasBoundedBoxVariation`.
- `BoxIntegral.BoxAdditiveMap.eBoxVariation_toBoxAdditive`, `BoxIntegral.BoxAdditiveMap.hasBoundedBoxVariation_toBoxAdditive`, `BoxIntegral.BoxAdditiveMap.realBoxVariation_toBoxAdditive`: exact variation formulas for box-additive maps induced by locally finite measures.
- `BoxIntegral.Integrable.sum_abs_apply_sub_integral_le_of_memBaseSet`, `BoxIntegral.Integrable.sum_abs_sub_integral_le_of_memBaseSet`: dual and scalar absolute Saks–Henstock inequalities with constant `2`.
- `BoxIntegral.eBoxVariation_toBoxAdditive_le_setLIntegral`, `BoxIntegral.hasBoundedBoxVariation_toBoxAdditive_of_integrableOn`: `L¹` majoration and bounded box variation for indefinite non-Riemann box integrals of Bochner-integrable functions.
- `BoxIntegral.eBoxVariation_deriv_oscillatoryPrimitive_eq_top`, `BoxIntegral.not_hasBoundedBoxVariation_deriv_oscillatoryPrimitive`: infinite box variation of the conditional Henstock–Kurzweil primitive `t ↦ t² sin(t⁻²)` on `(0, 1]`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BoxIntegral.Variation: partition and extended box variations of vector-valued box-additive maps, Saks-Henstock inequalities, and bounded-variation characterizations of absolute integrability. (58 declarations; Di Piazza & Marraffa 2002; Fremlin 1994; Gordon 1990)

**Sources**: [Gordon 1994](https://doi.org/10.1090/gsm/004), *The Integrals of Lebesgue, Denjoy, Perron, and Henstock*; [Henstock 1991](https://doi.org/10.1093/oso/9780198535669.001.0001), *The General Theory of Integration*; [Henstock 1988](https://doi.org/10.1142/0510), *Lectures on the Theory of Integration*; [Di Piazza & Marraffa 2002](https://doi.org/10.1023/a:1021736031567), *The McShane, PU and Henstock integrals of Banach valued functions*; [Fremlin 1994](https://doi.org/10.1215/ijm/1255986726), *The Henstock and McShane integrals of vector-valued functions*; [Lee 2003](https://doi.org/10.1112/s0024611503014163), *A Full Descriptive Definition of the Henstock–Kurzweil Integral in the Euclidean Space*; [Gordon 1990](https://doi.org/10.1215/ijm/1255988170), *The McShane integral of Banach-valued functions*


