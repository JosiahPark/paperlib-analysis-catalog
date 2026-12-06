# Prestarlike

Area `PaperLib.Analysis.Prestarlike` of DeepMind's PaperLib: 9 modules, 235 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 90 | Foundations of Prestarlike and Universally Prestarlike Functions |
| `Convolution` | 6 | Hadamard Closure of Universally Prestarlike Functions |
| `DiscMultiplier` | 14 | Ruscheweyh's Convolution Multiplier Theorem on the Unit Disc |
| `HadamardFunctional` | 13 | Hadamard Difference-Quotient Functional on the Unit Disc |
| `HalfStarlikeConvolution` | 34 | Stieltjes Hadamard Continuation, Jack's Lemma, and Ruscheweyh Duality |
| `SlitHadamard` | 23 | Slit-Plane Hadamard Continuation and Shifted Chart Formula |
| `StieltjesClass` | 36 | The Ruscheweyh–Salinas–Sugawa Stieltjes Class on the Slit Half-Plane |
| `TwoPoleMerging` | 2 | Ruscheweyh's Two-Pole Merging Lemma |
| `UniversalCharacterization` | 17 | Universal Characterization of Universally Prestarlike Functions |

### Foundations of Prestarlike and Universally Prestarlike Functions

`PaperLib.Analysis.Prestarlike.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/Basic.lean) · 90 public theorems · 11 definitions · 988 lines

Flags: 2 formalization caveats

Foundational geometric function theory on `Metric.ball (0 : ℂ) 1` and $\mathbb{\Lambda} = \mathbb{C} \setminus [1, \infty)$: `Complex.slitPlaneOne`, `Complex.IsNormalizedHolomorphicOn`, `Complex.taylorCoeffZero`, `Complex.hadamardProd`, `Complex.ruscheweyhKernel`, `Complex.ruscheweyhOp`, `Complex.logDerivNormalized`, `Complex.IsStarlikeOfOrder`, `Complex.IsPrestarlikeOfOrder`, `Complex.universalMoebius`, and `Complex.IsUniversallyPrestarlikeOfOrder`.

**Main declarations**

- `Complex.slitPlaneOne`, `Complex.IsNormalizedHolomorphicOn`, `Complex.taylorCoeffZero`, `Complex.hadamardProd`, `Complex.ruscheweyhKernel`, `Complex.ruscheweyhOp`.
- `Complex.ruscheweyhOp_add_one_eq`, `Complex.ruscheweyhOp_add_one_div_eq`, `Complex.ruscheweyhOp_integral_geometric`.
- `Complex.logDerivNormalized`, `Complex.IsStarlikeOfOrder`, `Complex.IsPrestarlikeOfOrder`, `Complex.universalMoebius`, `Complex.IsUniversallyPrestarlikeOfOrder`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.Basic: Normalized holomorphic functions on the slit plane and unit disc, Hadamard products, Ruscheweyh operators, starlike and prestarlike classes, and universal Mobius pullbacks. (90 declarations; Ruscheweyh 1977; Ruscheweyh & Sheil-Small 1973; Carlson & Shaffer 1984)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Jenkins 1958](https://doi.org/10.1007/978-3-642-88563-1), *Univalent Functions and Conformal Mapping*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Ruscheweyh & Sheil-Small 1973](https://doi.org/10.1007/bf02566116), *Hadamard products of Schlicht functions and the Pólya-Schoenberg conjecture*; [Carlson & Shaffer 1984](https://doi.org/10.1137/0515057), *Starlike and Prestarlike Hypergeometric Functions*


### Hadamard Closure of Universally Prestarlike Functions

`PaperLib.Analysis.Prestarlike.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/Convolution.lean) · 6 public theorems · 0 definitions · 607 lines

Proves Part (ii) of the universal Hadamard convolution closure theorem: the slit-plane Hadamard continuation `Complex.hadamardProdSlit` preserves `Complex.IsUniversallyPrestarlikeOfOrder α` for every `α : ℝ`, yielding the unique slit-plane analytic continuation of `Complex.hadamardProd f g` inside $\mathcal{R}_\alpha^{(\mathrm{u})}$, as well as the mixed disc action $\mathcal{R}_\alpha^{(\mathrm{u})} \odot \mathcal{R}_\alpha \subseteq \mathcal{R}_\alpha$.

**Main declarations**

- `Complex.isUniversallyPrestarlikeOfOrder_hadamardProdSlit`: Hadamard convolution closure of `Complex.IsUniversallyPrestarlikeOfOrder α` under `Complex.hadamardProdSlit`.
- `Complex.existsUnique_continuation_hadamardProd_of_isUniversallyPrestarlikeOfOrder`: existence and uniqueness of the slit-plane analytic continuation of `Complex.hadamardProd f g` in `Complex.IsUniversallyPrestarlikeOfOrder α`.
- `Complex.exists_isUniversallyPrestarlikeOfOrder_hadamardProd_eqOn`: existential continuation form for `f, g ∈ Complex.IsUniversallyPrestarlikeOfOrder α`.
- `Complex.IsUniversallyPrestarlikeOfOrder.hadamardProd_isPrestarlikeOfOrder`: mixed disc convolution action `IsUniversallyPrestarlikeOfOrder α f → IsPrestarlikeOfOrder α g → IsPrestarlikeOfOrder α (hadamardProd f g)`.
- `Complex.isUniversallyPrestarlikeOfOrder_hadamardProdSlit_ruscheweyhKernel_one`, `Complex.not_isUniversallyPrestarlikeOfOrder_hadamardProd_add_two_mul_sq`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.Convolution: Hadamard product closure and global slit-plane analytic continuation for universally prestarlike functions of arbitrary real order. (6 declarations; Ruscheweyh & Sheil-Small 1973; Ruscheweyh 1977; Ruscheweyh, Salinas & Sugawa 2009)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Ruscheweyh & Sheil-Small 1973](https://doi.org/10.1007/bf02566116), *Hadamard products of Schlicht functions and the Pólya-Schoenberg conjecture*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Ruscheweyh, Salinas & Sugawa 2009](https://doi.org/10.1007/s11856-009-0050-9), *Completely monotone sequences and universally prestarlike functions*


### Ruscheweyh's Convolution Multiplier Theorem on the Unit Disc

`PaperLib.Analysis.Prestarlike.DiscMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/DiscMultiplier.lean) · 14 public theorems · 0 definitions · 1,221 lines

Proves the Herglotz exponential–logarithmic representation of `Complex.IsStarlikeOfOrder α`, Hurwitz approximation via finitely supported measures on `Circle`, and Ruscheweyh's disc convolution multiplier and closure theorems:

- Nonvanishing `dslope (hadamardProd f g) 0 z ≠ 0` (`Complex.dslope_hadamardProd_ne_zero`).
- Ruscheweyh's half-plane convolution multiplier theorem (`Complex.re_dslope_hadamardProd_mul_div_gt`, `Complex.re_mul_sub_dslope_hadamardProd_mul_div_gt`, `Complex.re_dslope_hadamardProd_mul_div_gt_of_gt`).
- Hadamard action `IsPrestarlikeOfOrder α f → IsStarlikeOfOrder α g → IsStarlikeOfOrder α (hadamardProd f g)` (`Complex.IsPrestarlikeOfOrder.hadamardProd_isStarlikeOfOrder`) and Hadamard closure `IsPrestarlikeOfOrder.hadamardProd`.
- Order monotonicity `IsStarlikeOfOrder.mono`, `IsPrestarlikeOfOrder.mono`, and `IsUniversallyPrestarlikeOfOrder.mono` for `α ≤ α' < 1`, together with strict separation and closure witnesses.

**Main declarations**

- `Complex.IsStarlikeOfOrder.exists_measure_circle_dslope_eq_exp`: Herglotz exponential–logarithmic representation of `dslope g 0` for `g ∈ Complex.IsStarlikeOfOrder α`.
- `Complex.IsPrestarlikeOfOrder.hadamardEval_one_sub_mul_dslope_ne_zero`: nonvanishing of `hadamardEval f z (fun w ↦ dslope g 0 w * (1 - w₀ * w) * (1 - x₀ * w)⁻¹)` for `w₀, x₀ ∈ Metric.closedBall 0 1`.
- `Complex.dslope_hadamardProd_ne_zero`: nonvanishing of `dslope (hadamardProd f g) 0` on `Metric.ball 0 1` for `f ∈ IsPrestarlikeOfOrder α` and `g ∈ IsStarlikeOfOrder α`.
- `Complex.re_dslope_hadamardProd_mul_div_gt`, `Complex.re_mul_sub_dslope_hadamardProd_mul_div_gt`, `Complex.re_dslope_hadamardProd_mul_div_gt_of_gt`: Ruscheweyh's disc multiplier theorem for holomorphic half-plane multipliers `h` on `Metric.ball 0 1`.
- `Complex.IsPrestarlikeOfOrder.hadamardProd_isStarlikeOfOrder`: Hadamard action `IsPrestarlikeOfOrder α f → IsStarlikeOfOrder α g → IsStarlikeOfOrder α (hadamardProd f g)`.
- `Complex.IsPrestarlikeOfOrder.hadamardProd`: Hadamard convolution closure of `Complex.IsPrestarlikeOfOrder α`.
- `Complex.IsStarlikeOfOrder.mono`, `Complex.IsPrestarlikeOfOrder.mono`, `Complex.IsUniversallyPrestarlikeOfOrder.mono`: monotonicity in the order parameter `α`.
- `Complex.exists_isPrestarlikeOfOrder_zero_hadamardProd_witness`, `Complex.not_isStarlikeOfOrder_hadamardProd_add_two_mul_sq`, `Complex.exists_isPrestarlikeOfOrder_mono_strict_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.DiscMultiplier: Herglotz measure representation of starlike functions of order alpha, Ruscheweyh convolution multiplier theorem on the unit disc, and order monotonicity. (14 declarations; Ruscheweyh 1977; Ruscheweyh & Sheil-Small 1973; Jack 1971)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Jenkins 1958](https://doi.org/10.1007/978-3-642-88563-1), *Univalent Functions and Conformal Mapping*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Ruscheweyh & Sheil-Small 1973](https://doi.org/10.1007/bf02566116), *Hadamard products of Schlicht functions and the Pólya-Schoenberg conjecture*; [Jack 1971](https://doi.org/10.1112/jlms/s2-3.3.469), *Functions Starlike and Convex of Order α*


### Hadamard Difference-Quotient Functional on the Unit Disc

`PaperLib.Analysis.Prestarlike.HadamardFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/HadamardFunctional.lean) · 13 public theorems · 2 definitions · 699 lines

Develops the Fourier–Cauchy integral representation, norm estimate, locally uniform continuity, parametric differentiation under the integral sign, compact continuity, and single-pole nonvanishing for the Hadamard difference-quotient functional `h ↦ dslope (hadamardProd φ (fun w ↦ w * h w)) 0 z` on `Metric.ball (0 : ℂ) 1`.

**Main declarations**

- `Complex.hadamardEval`: the Hadamard difference-quotient functional `dslope (hadamardProd φ (fun w ↦ w * h w)) 0 z`.
- `Complex.hadamardEval_congr`, `Complex.hadamardEval_add`, `Complex.hadamardEval_const_mul`: congruence and linearity of `Complex.hadamardEval`.
- `Complex.tendstoLocallyUniformlyOn_hadamardEval`: locally uniform continuity in `h`.
- `Complex.hasDerivAt_hadamardEval_param`: differentiation under the integral sign in a complex parameter.
- `Complex.continuousOn_hadamardEval_compact`: joint continuity on compact parameter sets.
- `Complex.hadamardEval_integral_circle`: Fubini interchange between `Circle` Bochner integrals and `Complex.hadamardEval`.
- `Complex.hadamardEval_one_sub_cpow_neg`: evaluation on binomial pole kernels `(1 - x w) ^ (-a)`.
- `Complex.IsPrestarlikeOfOrder.hadamardEval_single_pole_ne_zero`: single-pole nonvanishing for `φ ∈ Complex.IsPrestarlikeOfOrder (1 - c / 2)` (`c > 0`).

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.HadamardFunctional: Fourier-Cauchy integral representation, locally uniform continuity, parametric differentiation, and single-pole nonvanishing of the Hadamard evaluation functional. (13 declarations; Ruscheweyh 1977; Ruscheweyh & Sheil-Small 1973; Carlson & Shaffer 1984)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Ruscheweyh & Sheil-Small 1973](https://doi.org/10.1007/bf02566116), *Hadamard products of Schlicht functions and the Pólya-Schoenberg conjecture*; [Carlson & Shaffer 1984](https://doi.org/10.1137/0515057), *Starlike and Prestarlike Hypergeometric Functions*


### Stieltjes Hadamard Continuation, Jack's Lemma, and Ruscheweyh Duality

`PaperLib.Analysis.Prestarlike.HalfStarlikeConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/HalfStarlikeConvolution.lean) · 34 public theorems · 2 definitions · 839 lines

Flags: 1 formalization caveat

Develops convolution and duality machinery on `Metric.ball (0 : ℂ) 1` and $\mathbb{\Lambda} = \mathbb{C} \setminus [1, \infty)$:

1. **Stieltjes–Hadamard continuation**: for `f` holomorphic on `Complex.slitPlaneOne` and finite Borel measure `η` on `unitInterval`, `Complex.stieltjesHadamard f η` analytically continues `hadamardProd f (fun w ↦ w * unitStieltjesTransform η w)` to `Complex.slitPlaneOne`, giving unique holomorphic continuation of `hadamardProd f g` when `InUnitStieltjesClass (dslope g 0)`.
2. **Jack's Lemma and the Marx–Strohhäcker half-plane bound**: boundary derivative positivity at maximum modulus (`Complex.jacks_lemma`) and `1 / 2 < (dslope f 0 z).re` for every `f ∈ IsStarlikeOfOrder (1 / 2)`.
3. **Ruscheweyh duality kernel**: `Complex.ruscheweyhDualKernel` and the exact circle-duality characterization of `Complex.IsPrestarlikeOfOrder α` for all `α < 1`.
4. **Order-scaling squaring equivalence**: `Complex.isStarlikeOfOrder_iff_mul_dslope_sq` and `IsStarlikeOfOrder (1 / 2) f ↔ IsStarlikeOfOrder 0 (fun z ↦ z * dslope f 0 z ^ 2)`.

**Main declarations**

- `Complex.stieltjesHadamard`, `Complex.hasDerivAt_stieltjesHadamard`, `Complex.differentiableOn_stieltjesHadamard`, `Complex.analyticOnNhd_stieltjesHadamard`, `Complex.isNormalizedHolomorphicOn_stieltjesHadamard`, `Complex.stieltjesHadamard_eqOn_hadamardProd`, `Complex.existsUnique_continuation_hadamardProd_of_inUnitStieltjesClass`.
- `Complex.jacks_lemma`, `Complex.IsStarlikeOfOrder.one_half_lt_re_dslope`, `Complex.IsStarlikeOfOrder.isNormalizedCaratheodory_two_mul_dslope_sub_one`.
- `Complex.ruscheweyhDualKernel`, `Complex.ruscheweyhDualKernel_hadamardProd_eqOn`, `Complex.isNormalizedHolomorphicOn_slitPlaneOne_ruscheweyhDualKernel`, `Complex.isPrestarlikeOfOrder_iff_forall_circle_dslope_ne_zero`, `Complex.isStarlikeOfOrder_half_iff_forall_circle_dslope_ne_zero`.
- `Complex.logDerivNormalized_mul_dslope_sq`, `Complex.isStarlikeOfOrder_iff_mul_dslope_sq`, `Complex.isStarlikeOfOrder_half_iff_sq_div_id_isStarlikeOfOrder_zero`, `Complex.not_isStarlikeOfOrder_half_ruscheweyhKernel_two`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.HalfStarlikeConvolution: Stieltjes-Hadamard integral continuation, Jack boundary derivative lemma, Ruscheweyh duality kernel, and convolution characterizations. (34 declarations; Jack 1971; Ruscheweyh 1977; Silverman, Silvia & Telage 1978)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Jenkins 1958](https://doi.org/10.1007/978-3-642-88563-1), *Univalent Functions and Conformal Mapping*; [Jack 1971](https://doi.org/10.1112/jlms/s2-3.3.469), *Functions Starlike and Convex of Order α*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Silverman, Silvia & Telage 1978](https://doi.org/10.1007/bf01215069), *Convolution conditions for convexity, starlikeness and spiral-likeness*


### Slit-Plane Hadamard Continuation and Shifted Chart Formula

`PaperLib.Analysis.Prestarlike.SlitHadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/SlitHadamard.lean) · 23 public theorems · 7 definitions · 1,007 lines

Flags: 3 formalization caveats

Global analytic continuation $\varphi \odot_{\mathbb{\Lambda}} \psi$ of the Hadamard product $\varphi \odot \psi$ to the slit plane $\mathbb{\Lambda} = \mathbb{C} \setminus [1, \infty)$ for functions $\varphi, \psi$ complex differentiable on $\mathbb{\Lambda}$ with $\varphi(0) = \psi(0) = 0$, together with the shifted half-plane Hadamard chart formula.

**Main declarations**

- `Complex.slitShiftMap`, `Complex.slitShiftMap_def`, `Complex.slitShiftMap_apply`, `Complex.slitShiftMap_zero`, `Complex.slitShiftMap_zero_left`, `Complex.mapsTo_slitShiftMap_slitPlaneOne`, `Complex.differentiableOn_slitShiftMap`: the affine-Möbius shift kernel $\vartheta_u(z) = (z - u) / (1 - u)$.
- `Complex.hadamardProdSlitChart`, `Complex.hadamardProdSlitChart_def`, `Complex.differentiableOn_hadamardProdSlitChart`, `Complex.hadamardProdSlitChart_eq_dslope_hadamardProd_eventually`: the shifted half-plane chart functional $\Xi_\gamma(u)$ and its analyticity and local identification with $Q_0(\varphi \odot \psi) \circ \omega_{\gamma, 1}$.
- `Complex.hadamardProdSlit`, `Complex.hadamardProdSlit_def`, `Complex.hadamardProdSlit_zero`, `Complex.analyticOnNhd_hadamardProdSlit`, `Complex.differentiableOn_hadamardProdSlit`, `Complex.hadamardProdSlit_eqOn_ball`, `Complex.IsNormalizedHolomorphicOn.hadamardProdSlit`, `Complex.hadamardProdSlit_eqOn_of_eqOn_ball`, `Complex.dslope_hadamardProdSlit_comp_universalMoebius`: global continuation $\varphi \odot_{\mathbb{\Lambda}} \psi$ on `Complex.slitPlaneOne`, uniqueness, and the global shifted chart formula.
- `Complex.hadamardProdSlit_comm_eqOn`, `Complex.ruscheweyhOpSlit_hadamardProdSlit_eqOn`, `Complex.hadamardProdSlit_ruscheweyhKernel_eqOn`, `Complex.hadamardProdSlit_ruscheweyhKernel_one_eqOn`, `Complex.hadamardProdSlit_ruscheweyhKernel_two_eqOn`, `Complex.hadamardProdSlit_id_eqOn`: commutativity, compatibility with `Complex.ruscheweyhOpSlit`, and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.SlitHadamard: Affine-Mobius shifted chart functionals and global analytic continuation of the Hadamard product to the cut plane. (23 declarations; Ruscheweyh, Salinas & Sugawa 2009; Ruscheweyh 1977; Miller, Mocanu & Reade 1978)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Rosenblum & Rovnyak 1994](https://doi.org/10.1007/978-3-0348-8520-1), *Topics in Hardy Classes and Univalent Functions*; [Ruscheweyh, Salinas & Sugawa 2009](https://doi.org/10.1007/s11856-009-0050-9), *Completely monotone sequences and universally prestarlike functions*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Miller, Mocanu & Reade 1978](https://doi.org/10.2140/pjm.1978.79.157), *Starlike integral operators*


### The Ruscheweyh–Salinas–Sugawa Stieltjes Class on the Slit Half-Plane

`PaperLib.Analysis.Prestarlike.StieltjesClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/StieltjesClass.lean) · 36 public theorems · 3 definitions · 902 lines

This module develops the complex-analytic, Hausdorff-moment, and Pick / complete-Bernstein theory of the Ruscheweyh–Salinas–Sugawa Stieltjes class $\mathcal{T}$ on the cut plane $\mathbb{\Lambda} = \{z \in \mathbb{C} : \mathrm{Im}\, z \neq 0 \lor \mathrm{Re}\, z < 1\}$.

**Main declarations**

- `Complex.unitStieltjesTransform`: the unit-interval Stieltjes transform $z \mapsto \int_{[0, 1]} (1 - z x)^{-1}\, \rho(\mathrm{d}x)$ of a measure $\rho$ on `unitInterval`.
- `Complex.InUnitStieltjesClass`: membership in the Stieltjes class $\mathcal{T}$ on $\{z \in \mathbb{C} : \mathrm{Im}\, z \neq 0 \lor \mathrm{Re}\, z < 1\}$.
- `Complex.inUnitStieltjesClass_iff_exists_measure_Icc`: direct `Measure ℝ` characterization via probability measures supported on `Set.Icc (0 : ℝ) 1`.
- `Complex.differentiableOn_unitStieltjesTransform`, `Complex.analyticOnNhd_unitStieltjesTransform`, `Complex.deriv_unitStieltjesTransform`: holomorphy and differentiation under the integral sign on $\mathbb{\Lambda}$.
- `Complex.hasSum_unitStieltjesTransform_ball`, `Complex.iteratedDeriv_unitStieltjesTransform_zero_div_factorial`, `Complex.eq_of_eqOn_unitStieltjesTransform_ball`: Taylor moment expansion on `Metric.ball 0 1` and uniqueness of the representing measure.
- `Complex.inUnitStieltjesClass_iff_isCompletelyMonotoneSeq`, `Complex.inUnitStieltjesClass_unitStieltjesTransform_hausdorffMeasure`, `Complex.exists_inUnitStieltjesClass_taylor_mul`: Hausdorff completely-monotone-sequence characterization and Hadamard-coefficient product closure of $\mathcal{T}$.
- `Complex.inUnitStieltjesClass_iff_pick`: Pick / complete-Bernstein characterization of $\mathcal{T}$ on $\mathbb{\Lambda}$.
- `Complex.one_half_le_re_of_inUnitStieltjesClass`, `Complex.one_half_lt_re_of_inUnitStieltjesClass`, `Complex.inUnitStieltjesClass_const_one`, `Complex.inUnitStieltjesClass_inv_one_sub`, `Complex.not_inUnitStieltjesClass_one_add`, `Complex.not_inUnitStieltjesClass_cayley`: half-plane real-part bounds on the unit disk and concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.StieltjesClass: Ruscheweyh-Salinas-Sugawa unit Stieltjes transform class, Hausdorff complete monotonicity criterion, and Pick positive-real representation on the slit plane. (36 declarations; Ruscheweyh, Salinas & Sugawa 2009; Carlson & Shaffer 1984)

**Sources**: [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Schmüdgen 2017](https://doi.org/10.1007/978-3-319-64546-9), *The Moment Problem*; [Ruscheweyh, Salinas & Sugawa 2009](https://doi.org/10.1007/s11856-009-0050-9), *Completely monotone sequences and universally prestarlike functions*; [Carlson & Shaffer 1984](https://doi.org/10.1137/0515057), *Starlike and Prestarlike Hypergeometric Functions*


### Ruscheweyh's Two-Pole Merging Lemma

`PaperLib.Analysis.Prestarlike.TwoPoleMerging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/TwoPoleMerging.lean) · 2 public theorems · 0 definitions · 1,288 lines

Proves Ruscheweyh's two-pole merging lemma on `Metric.ball (0 : ℂ) 1` via the Euler–Poisson–Darboux PDE, maximum modulus, and Jack's boundary derivative lemma, together with its finite-product induction for `Complex.IsPrestarlikeOfOrder`.

**Main declarations**

- `Complex.hadamardEval_two_pole_ne_zero`: Ruscheweyh's two-pole merging lemma.
- `Complex.IsPrestarlikeOfOrder.hadamardEval_finprod_pole_ne_zero`: multi-pole nonvanishing for arbitrary finite pole products of total exponent `c + 1` (`c > 0`).

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.TwoPoleMerging: Ruscheweyh two-pole merging lemma via Euler-Poisson-Darboux maximum modulus and Jack lemma, and finite-product nonvanishing. (2 declarations; Ruscheweyh 1977; Jack 1971; Pinchuk 1968)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Jenkins 1958](https://doi.org/10.1007/978-3-642-88563-1), *Univalent Functions and Conformal Mapping*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Jack 1971](https://doi.org/10.1112/jlms/s2-3.3.469), *Functions Starlike and Convex of Order α*; [Pinchuk 1968](https://doi.org/10.1215/s0012-7094-68-03575-8), *On starlike and convex functions of order α*


### Universal Characterization of Universally Prestarlike Functions

`PaperLib.Analysis.Prestarlike.UniversalCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Prestarlike/UniversalCharacterization.lean) · 17 public theorems · 5 definitions · 1,006 lines

Flags: 1 formalization caveat

Global slit-plane continuation of the Ruscheweyh operator $\Delta^a$ via the Möbius pullback identity and the Ruscheweyh–Salinas–Sugawa theorem characterizing $\mathcal{R}_\alpha^{(\mathrm{u})}$ via the Stieltjes class $\mathcal{T}$.

**Main declarations**

- `Complex.ruscheweyhOpSlit`, `Complex.ruscheweyhOpSlit_def`, `Complex.ruscheweyhOpSlit_eqOn_ball`, `Complex.analyticOnNhd_ruscheweyhOpSlit`, `Complex.differentiableOn_ruscheweyhOpSlit`, `Complex.IsNormalizedHolomorphicOn.ruscheweyhOpSlit`, `Complex.ruscheweyhOp_comp_universalMoebius`, `Complex.dslope_ruscheweyhOp_comp_universalMoebius`, `Complex.ruscheweyhOpSlit_add_one_eq`, `Complex.dslope_ruscheweyhOpSlit_add_one_eq`, `Complex.ruscheweyhOpSlit_add_one_div_eq`, `Complex.ruscheweyhOpSlit_integral_geometric`.
- `Complex.dslope_ruscheweyhOpSlit_eq_exp_integral_log`, `Complex.isUniversallyPrestarlikeOfOrder_iff_dslope_div_inUnitStieltjesClass`, `Complex.isUniversallyPrestarlikeOfOrder_iff_exists_inUnitStieltjesClass`, `Complex.isUniversallyPrestarlikeOfOrder_one_sub_half_iff`.

**Literature-linked results**

- *theorem, close match* — Theorems proved in Prestarlike.UniversalCharacterization: Slit-plane continuation of the Ruscheweyh operator and complete characterization of universally prestarlike functions via the Stieltjes class. (17 declarations; Ruscheweyh, Salinas & Sugawa 2009; Ruscheweyh 1977; Carlson & Shaffer 1984)

**Sources**: [Schober 1975](https://doi.org/10.1007/bfb0077279), *Univalent Functions-Selected Topics*; [Akhiezer 2020](https://doi.org/10.1137/1.9781611976397), *The Classical Moment Problem and Some Related Questions in Analysis*; [Ruscheweyh, Salinas & Sugawa 2009](https://doi.org/10.1007/s11856-009-0050-9), *Completely monotone sequences and universally prestarlike functions*; [Ruscheweyh 1977](https://doi.org/10.1007/bf02567382), *Linear operators between classes of prestarlike functions*; [Carlson & Shaffer 1984](https://doi.org/10.1137/0515057), *Starlike and Prestarlike Hypergeometric Functions*


