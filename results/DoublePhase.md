# Double Phase

Area `PaperLib.Analysis.DoublePhase` of DeepMind's PaperLib: 13 modules, 586 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Approximation` | 11 | Smooth Approximation and Absence of Lavrentiev's Phenomenon for Double-Phase Functionals |
| `LebesgueEmbeddings` | 20 | Embeddings, Completeness, Reflexivity, Separability, and Duality of Double-Phase $L^{\mathcal{H}}$ |
| `LebesgueSpace` | 86 | Double-Phase Musielak–Orlicz Lebesgue Spaces and Modular–Norm Relations |
| `MusielakSobolev` | 62 | Double-Phase Musielak–Orlicz–Sobolev Spaces, Vitali Convergence, and Lavrentiev's Phenomenon |
| `NemytskiiPotential` | 46 | Carathéodory Superposition Operators and Subcritical $C^1$ Nemytskii Potentials |
| `PowerFunctional` | 24 | Pointwise $p$-Laplace Monotonicity, $C^1$ $L^r$ Power Functionals, and $(S_+)$ Convergence |
| `ShrinkingMollifier` | 53 | Shrinking Mollifiers on Star-Shaped and Lipschitz Domains |
| `SobolevEmbeddings` | 75 | Double-Phase Sobolev Modular Relations and Compact Embeddings |
| `SobolevOperators` | 83 | Double-Phase Variational Operators, $(S_+)$ Property, and Stampacchia Lattice Calculus |
| `SobolevSpace` | 35 | Double-Phase Musielak–Orlicz Sobolev Spaces $W^{1,\mathcal{H}}(\Omega)$ |
| `StarShapedApproximation` | 19 | Shrinking-Mollifier Smooth Approximation on Bounded Star-Shaped Domains |
| `WeakDirectMethod` | 25 | Weak Lower Semicontinuity, Uniform-Convexity Kadec--Klee Convergence, and the Direct Method |
| `ZClass` | 47 | The $Z^\kappa$ and $Z^\omega$ Weight Classes for Double-Phase Analysis |

### Smooth Approximation and Absence of Lavrentiev's Phenomenon for Double-Phase Functionals

`PaperLib.Analysis.DoublePhase.Approximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/Approximation.lean) · 11 public theorems · 0 definitions · 1,047 lines

Sequential density of smooth compactly supported test functions $C_c^\infty(\Omega)$ in the homogeneous double-phase Musielak–Orlicz–Sobolev space $W(\Omega)$ and its Hölder subspace $W(\Omega) \cap C^{0,\gamma}(\Omega)$ on bounded Lipschitz domains $\Omega$ for weights $a \in Z^\kappa(\Omega)$, together with absence of Lavrentiev's phenomenon for general Carathéodory functionals, the model double-phase Dirichlet energy, and the Morrey-enhanced supercritical exponent range $q \le p + \kappa \max(p/n, 1)$.

**Main declarations**

- `DoublePhase.exists_holderWith_ae_eq_of_w1p0_integrableOn_rpow_gradient`
- `DoublePhase.exists_testFunction_tendstoInDoublePhaseW_of_bdd`, `DoublePhase.exists_testFunction_tendstoInDoublePhaseW`, `DoublePhase.exists_testFunction_tendstoInDoublePhaseW_of_holderOn`, `DoublePhase.exists_testFunction_tendstoInDoublePhaseW_morrey`
- `DoublePhase.lavrentiev_general_of_zClass`, `DoublePhase.lavrentiev_general_holder_of_zClass`, `DoublePhase.lavrentiev_model_of_zClass`, `DoublePhase.lavrentiev_model_holder_of_zClass`, `DoublePhase.lavrentiev_morrey_general_of_zClass`, `DoublePhase.lavrentiev_morrey_of_zClass`

**Sources**: [Colombo & Mingione 2014](https://doi.org/10.1007/s00205-014-0785-2), *Regularity for Double Phase Variational Problems*; [Bulíček, Gwiazda & Skrzeczkowski 2022](https://doi.org/10.1007/s00205-022-01816-x), *On a Range of Exponents for Absence of Lavrentiev Phenomenon for Double Phase Functionals*; [Zhikov 2005](https://doi.org/10.1007/s10958-005-0497-0), *Density of Smooth Functions in Sobolev-Orlicz Spaces*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*


### Embeddings, Completeness, Reflexivity, Separability, and Duality of Double-Phase $L^{\mathcal{H}}$

`PaperLib.Analysis.DoublePhase.LebesgueEmbeddings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/LebesgueEmbeddings.lean) · 20 public theorems · 12 definitions · 667 lines

Continuous linear embeddings for the vector-valued Musielak–Orlicz double-phase Lebesgue space `DoublePhase.DoublePhaseLp E μ p q a` into $L^p(\mu; E)$, $L^r(\mu; E)$ ($1 \le r \le p$), and weighted $L^q(a\,\mathrm{d}\mu; E)$, the continuous inclusion from $L^q(\mu; E)$ for bounded $a$, the product embedding proving completeness, reflexivity (for finite-dimensional `E`), and separability, and the bounded nonlinear $(p, q)$-Laplace dual pairing functional.

**Main declarations**

- `DoublePhase.DoublePhaseLp.toLpCLM`, `DoublePhase.DoublePhaseLp.toSubLpCLM`, `DoublePhase.DoublePhaseLp.toWeightedLpCLM`, `DoublePhase.DoublePhaseLp.ofLpQCLM`, `DoublePhase.DoublePhaseLp.lpModular_eq_add`, `DoublePhase.DoublePhaseLp.norm_le_norm_toLp_add_weighted`.
- `DoublePhase.DoublePhaseLp.productEmbedCLM`, `DoublePhase.DoublePhaseLp.instCompleteSpace`, `DoublePhase.DoublePhaseLp.surjective_inclusionInDoubleDual`, `DoublePhase.DoublePhaseLp.secondCountableTopology_of_isSeparable`, `DoublePhase.DoublePhaseLp.separableSpace_of_isSeparable`, `DoublePhase.DoublePhaseLp.instSecondCountableTopology`, `DoublePhase.DoublePhaseLp.instSeparableSpace`, `DoublePhase.DoublePhaseLp.dualPairingCLM`, `DoublePhase.DoublePhaseLp.norm_dualPairingCLM_le`, `DoublePhase.one_lt_norm_witnessOneIcc`.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Double-Phase Musielak–Orlicz Lebesgue Spaces and Modular–Norm Relations

`PaperLib.Analysis.DoublePhase.LebesgueSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/LebesgueSpace.lean) · 86 public theorems · 13 definitions · 1,058 lines

Flags: 1 formalization caveat

Vector-valued Musielak–Orlicz double-phase Lebesgue spaces `DoublePhase.DoublePhaseLp E μ p q a` ($L^{\mathcal{H}}(\mu; E)$ for $\mathcal{H}(x, t) = |t|^p + \max(a(x), 0)|t|^q$ with $1 < p \le q$ and $0 \le a$ $\mu$-a.e.), normed abelian group and vector space structure under the Luxemburg norm, exact modular-norm characterizations, two-sided power bounds on and outside the unit ball, equivalence of norm and modular convergence/divergence, and a concrete realization on $[0, 1]$.

**Main declarations**

- `DoublePhase.IsDoublePhase`, `DoublePhase.weightedMeasure`, `DoublePhase.doublePhaseDensity`, `DoublePhase.eModular`, `DoublePhase.modular`, `DoublePhase.MemDoublePhaseLp`, `DoublePhase.memDoublePhaseLp_iff_memLp_and_weighted`, `DoublePhase.integrable_parts_of_mem`, `DoublePhase.eLuxemburgNorm`, `DoublePhase.luxemburgNorm`, `DoublePhase.luxemburgNorm_eq_sInf`, `DoublePhase.DoublePhaseLp`.
- `DoublePhase.DoublePhaseLp.lpModular`, `DoublePhase.DoublePhaseLp.lpModular_eq_add_parts`, `DoublePhase.DoublePhaseLp.norm_le_iff_parts_le_one`, `DoublePhase.DoublePhaseLp.parts_div_norm_eq_one`, `DoublePhase.DoublePhaseLp.norm_eq_iff_modular_smul_eq_one`, `DoublePhase.DoublePhaseLp.norm_lt_one_iff_modular_lt_one`, `DoublePhase.DoublePhaseLp.rpow_q_le_modular_of_norm_le_one`, `DoublePhase.DoublePhaseLp.modular_le_rpow_p_of_norm_le_one`, `DoublePhase.DoublePhaseLp.rpow_p_le_modular_of_one_le_norm`, `DoublePhase.DoublePhaseLp.modular_le_rpow_q_of_one_le_norm`, `DoublePhase.DoublePhaseLp.tendsto_norm_zero_iff_tendsto_modular_zero`, `DoublePhase.DoublePhaseLp.tendsto_norm_atTop_iff_tendsto_modular_atTop`.
- `DoublePhase.instIsDoublePhaseIccSq`, `DoublePhase.witnessOneIcc`, `DoublePhase.lpModular_witnessOneIcc`.

**Sources**: [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Colombo & Mingione 2014](https://doi.org/10.1007/s00205-014-0785-2), *Regularity for Double Phase Variational Problems*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*


### Double-Phase Musielak–Orlicz–Sobolev Spaces, Vitali Convergence, and Lavrentiev's Phenomenon

`PaperLib.Analysis.DoublePhase.MusielakSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/MusielakSobolev.lean) · 62 public theorems · 12 definitions · 1,485 lines

Flags: 1 formalization caveat

Functional-analytic and measure-theoretic foundation for double-phase variational problems over open subsets $\Omega$ of a finite-dimensional real inner product space:

1. **Integrand, modular, and Luxemburg seminorm**: $M(x, t) = t^p + a(x) t^q$, its extended-real modular, real Dirichlet energy on $W^{1,1}(\Omega)$, Luxemburg seminorm, and norm-modular convergence equivalence.
2. **Energy space $W(\Omega)$**: `DoublePhase.MemDoublePhaseW` on `TauCeti.W1p0 volume Ω 1`, submodule closure, test-function inclusion, $W(\Omega)$-norm vs $L^1(\Omega)$ + modular gradient convergence, and nontrivial positive/negative witnesses.
3. **Generalized Vitali and Carathéodory convergence**: Carathéodory superposition measurability, $\Delta_2$-modular Vitali sufficiency, the full Vitali equivalence for $M(x, t)$, and Vitali integral convergence for Carathéodory functionals.
4. **Two-sided Stampacchia truncation and Lavrentiev principle**: two-sided truncation $T_k u$ on $W^{1,1}(\Omega)$ and $W^{1,1}_0(\Omega)$, modular/$W(\Omega)$ convergence, and absence of Lavrentiev's gap from smooth density.

**Main declarations**

- `DoublePhase.doublePhaseIntegrand`, `DoublePhase.doublePhaseModular`, `DoublePhase.doublePhaseEnergy`, `DoublePhase.doublePhaseLuxemburgNorm`, `DoublePhase.tendsto_doublePhaseLuxemburgNorm_zero_iff_tendsto_modular`
- `DoublePhase.MemDoublePhaseW`, `DoublePhase.DoublePhaseW`, `DoublePhase.doublePhaseWSubmodule`, `DoublePhase.doublePhaseWNorm`, `DoublePhase.tendstoInDoublePhaseW_iff_L1_and_modular`
- `DoublePhase.tendsto_modular_of_unifIntegrable_and_tendstoInMeasure`, `DoublePhase.tendsto_doublePhaseModular_iff_unifIntegrable_and_tendstoInMeasure`, `DoublePhase.tendsto_integral_caratheodory_of_tendstoInMeasure_and_unifIntegrable`
- `DoublePhase.truncW1p`, `DoublePhase.truncW1p0`, `DoublePhase.tendsto_truncW1p0_doublePhaseW`, `DoublePhase.lavrentiev_eq_of_dense_testFunction_general`

**Sources**: [Colombo & Mingione 2014](https://doi.org/10.1007/s00205-014-0785-2), *Regularity for Double Phase Variational Problems*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Baroni, Colombo & Mingione 2018](https://doi.org/10.1007/s00526-018-1332-z), *Regularity for general functionals with double phase*; [Zhikov 2005](https://doi.org/10.1007/s10958-005-0497-0), *Density of Smooth Functions in Sobolev-Orlicz Spaces*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*


### Carathéodory Superposition Operators and Subcritical $C^1$ Nemytskii Potentials

`PaperLib.Analysis.DoublePhase.NemytskiiPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/NemytskiiPotential.lean) · 46 public theorems · 5 definitions · 913 lines

Under standard Lean axioms, this module develops the $\mu$-Carathéodory superposition and Stampacchia/piecewise truncation calculus on arbitrary measure spaces, Riemann-sum Carathéodory preservation and $L^r$ growth bounds for primitives $F(x, t) = \int_0^t f(x, s)\,ds$, and the $C^1$ Fréchet smoothness, sequential weak continuity, and Palais--Smale / $(S_+)$-testing decay of subcritical Nemytskii potentials on $L^r(\mu)$ ($1 < r < \infty$) and along compact embeddings.

**Main declarations**

- `DoublePhase.IsCaratheodory`, `DoublePhase.IsCaratheodory.aestronglyMeasurable_comp`, `DoublePhase.IsCaratheodory.comp_min_threshold`, `DoublePhase.IsCaratheodory.comp_max_threshold`, `DoublePhase.IsCaratheodory.piecewise_le`, `DoublePhase.isCaratheodory_rpow_signed`
- `DoublePhase.caratheodoryPrimitive`, `DoublePhase.IsCaratheodory.caratheodoryPrimitive`, `DoublePhase.abs_caratheodoryPrimitive_le`, `DoublePhase.integrable_caratheodoryPrimitive_lp`, `DoublePhase.integrable_caratheodory_mul_lp`, `DoublePhase.abs_integral_caratheodory_mul_lp_le`
- `DoublePhase.nemytskiiPotential`, `DoublePhase.nemytskiiDeriv`, `DoublePhase.hasFDerivAt_nemytskiiPotential`, `DoublePhase.contDiff_nemytskiiPotential`, `DoublePhase.contDiff_nemytskiiPotential_comp`, `DoublePhase.fderiv_nemytskiiPotential_comp_apply`, `DoublePhase.tendsto_nemytskiiPotential_comp_of_tendsto_toWeakSpace`, `DoublePhase.tendsto_integral_caratheodory_sub_of_tendsto_toWeakSpace`, `DoublePhase.modelSignedPower`, `DoublePhase.nemytskiiPotential_modelSignedPower_const_one`

**Sources**: [Appell & Zabrejko 1990](https://doi.org/10.1017/cbo9780511897450), *Nonlinear Superposition Operators*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Giusti 2003](https://doi.org/10.1142/5002), *Direct Methods in the Calculus of Variations*


### Pointwise $p$-Laplace Monotonicity, $C^1$ $L^r$ Power Functionals, and $(S_+)$ Convergence

`PaperLib.Analysis.DoublePhase.PowerFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/PowerFunctional.lean) · 24 public theorems · 3 definitions · 903 lines

Flags: 2 formalization caveats

Under standard Lean axioms, this module develops the vector-power and $L^r$ norm-power variational calculus underlying $p$-Laplace, $(p, q)$-Laplace, and double-phase energy functionals:

1. **Riesz--Fischer $L^r$ dominated subsequence extraction**: every sequence $v_n \to v_0$ in $L^r(\mu; F)$ ($1 \le r < \infty$) admits a strictly increasing subsequence converging $\mu$-a.e. to $v_0$ with a uniform $L^1(\mu)$ majorant on $\|v_{\varphi(j)}(x) - v_0(x)\|^r$.
2. **Signed vector power map $\xi \mapsto \|\xi\|^{r-2}\xi$**: norm identity, continuity on real normed spaces for $1 < r$, Fréchet derivative of $\xi \mapsto \frac{1}{r}\|\xi\|^r$ on real inner product spaces, and strict monotonicity $\langle \|\xi\|^{r-2}\xi - \|\eta\|^{r-2}\eta, \xi - \eta \rangle > 0$ for $\xi \ne \eta$.
3. **Lifted $C^1$ convex $L^r(\mu; E)$ norm-power functional and $(S_+)$ convergence**: convexity, Fréchet differentiability, $C^1$ smoothness, strict derivative monotonicity, and $(S_+)$ weak-to-strong convergence for $u \mapsto \frac{1}{r} \int \|u(x)\|^r\,d\mu$ on $L^r(\mu; E)$ ($1 < r < \infty$), together with a non-constant $L^2([0, 1])$ realization.

**Main declarations**

- `DoublePhase.exists_subseq_ae_tendsto_and_rpow_bound`
- `DoublePhase.rpowVec`, `DoublePhase.norm_rpowVec`, `DoublePhase.continuous_rpowVec`, `DoublePhase.inner_rpowVec_self`, `DoublePhase.hasFDerivAt_norm_rpow_div`, `DoublePhase.inner_rpowVec_sub_pos`, `DoublePhase.inner_rpowVec_sub_nonneg`
- `DoublePhase.lpNormRpowFunctional`, `DoublePhase.lpNormRpowDeriv`, `DoublePhase.lpNormRpowFunctional_eq_norm_rpow`, `DoublePhase.convexOn_lpNormRpowFunctional`, `DoublePhase.hasFDerivAt_lpNormRpowFunctional`, `DoublePhase.contDiff_lpNormRpowFunctional`, `DoublePhase.lpNormRpowDeriv_sub_apply_self_nonneg`, `DoublePhase.lpNormRpowDeriv_sub_apply_self_pos`, `DoublePhase.tendsto_lp_of_tendsto_toWeakSpace_of_limsup_lpNormRpowDeriv_sub_nonpos`, `DoublePhase.tendsto_lp_of_tendsto_toWeakSpace_of_tendsto_lpNormRpowDeriv_sub_zero`
- `DoublePhase.lpNormRpowFunctional_id_unitInterval`

**Sources**: [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Colasuonno & Squassina 2015](https://doi.org/10.1007/s10231-015-0542-7), *Eigenvalues for double phase variational integrals*; [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Giusti 2003](https://doi.org/10.1142/5002), *Direct Methods in the Calculus of Variations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Shrinking Mollifiers on Star-Shaped and Lipschitz Domains

`PaperLib.Analysis.DoublePhase.ShrinkingMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/ShrinkingMollifier.lean) · 53 public theorems · 8 definitions · 1,486 lines

Flags: 2 formalization caveats

Star-shaped sets with respect to an open ball, finite star-shaped smooth partitions of unity for bounded Lipschitz domains, and the shrinking-convolution regularization operator $S_\delta$ preserving compact support inside a star-shaped domain.

**Main declarations**

- `DoublePhase.IsStarShapedBall`: star-shapedness of a set $U$ with respect to an open ball $B(x_0, R)$, with `DoublePhase.IsStarShapedBall.shrink_add_closedBall_subset`.
- `DoublePhase.isStarShapedBall_inter_normalCylinder_of_isLipschitzChartWith` and `DoublePhase.exists_starShaped_partitionOfUnity_of_isLipschitzDomainWith`: star-shaped chart intersections and finite star-shaped smooth partitions of unity on bounded Lipschitz domains.
- `DoublePhase.stdMollifier` and `DoublePhase.mollifierScale`: standard smooth radial probability kernel $\rho$ supported in $\overline{B}(0, 3/4)$ and its $L^1$-normalized rescaling $\rho_\delta(x) = \delta^{-n}\rho(x/\delta)$.
- `DoublePhase.shrinkParam`, `DoublePhase.shrinkMap`, `DoublePhase.shrinkingMollify`, and `DoublePhase.shrinkingMollifyTestFunc`: shrinking mollifier $S_\delta$ and test-function lift.
- `DoublePhase.norm_shrinkingMollify_le_of_ae_le`: $L^\infty$ contraction property of $S_\delta$.
- `DoublePhase.gradient_shrinkingMollify_w1p0`: gradient commutation $\nabla(S_\delta u) = \kappa_\delta^{-1} S_\delta(\nabla u)$ for $u \in W_0^{1,p}(U)$.
- `DoublePhase.tendsto_shrinkingMollify_L1` and `DoublePhase.tendstoInMeasure_shrinkingMollify`: $L^1(U)$ and in-measure convergence $S_\delta v \to v$ as $\delta \to 0^+$.
- `DoublePhase.norm_gradient_shrinkingMollify_le_of_bdd` and `DoublePhase.norm_gradient_shrinkingMollify_le_of_holder`: $L^\infty$ gradient bounds.
- `DoublePhase.holder_indicator_of_frontier_eq_zero` and `DoublePhase.continuousOn_closure_eq_zero_frontier_of_mem_w1p0`: Hölder zero extension and frontier vanishing of continuous $W_0^{1,p}$ representatives on bounded Lipschitz domains.
- `DoublePhase.convex_comp_norm_shrinkingMollify_le` and `DoublePhase.norm_shrinkMap_sub_le`: pointwise Jensen inequality and spatial proximity estimate for $S_\delta$.

**Sources**: [Bulíček, Gwiazda & Skrzeczkowski 2022](https://doi.org/10.1007/s00205-022-01816-x), *On a Range of Exponents for Absence of Lavrentiev Phenomenon for Double Phase Functionals*; [Ahmida, Chlebicka, Gwiazda & Youssfi 2018](https://doi.org/10.1016/j.jfa.2018.05.015), *Gossez's approximation theorems in Musielak–Orlicz–Sobolev spaces*; [Zhikov 2005](https://doi.org/10.1007/s10958-005-0497-0), *Density of Smooth Functions in Sobolev-Orlicz Spaces*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Evans & Gariepy 2015](https://doi.org/10.1201/b18333), *Measure Theory and Fine Properties of Functions, Revised Edition*


### Double-Phase Sobolev Modular Relations and Compact Embeddings

`PaperLib.Analysis.DoublePhase.SobolevEmbeddings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/SobolevEmbeddings.lean) · 75 public theorems · 14 definitions · 971 lines

Modular-norm power bounds (`fullModular_le_rpow_p_of_norm_le_one`, `fullModular_le_rpow_q_of_one_le_norm`, `two_neg_q_mul_rpow_q_le_fullModular_of_norm_le_one`, `two_neg_q_mul_rpow_p_le_fullModular_of_one_le_norm`), equivalence between norm and modular convergence/divergence on `DoublePhase.DoublePhaseW1H Ω p q a`, normalized gradient modular `gradPhi`, and continuous and compact Sobolev and trace embeddings (`toValLpCLM`, `toValSubLpCLM`, `toValWeightedLpCLM`, `toGradLpCLM`, `toGradWeightedLpCLM`, `toSubW1rCLM`, `toSubcriticalInteriorLpCLM`, `boundaryTraceCLM`, `toSubcriticalBoundaryTraceCLM`, `isCompactOperator_valCLM`).

**Main declarations**

- `DoublePhase.DoublePhaseW1H.valModular`, `DoublePhase.DoublePhaseW1H.gradModular`, `DoublePhase.DoublePhaseW1H.fullModular`, `DoublePhase.DoublePhaseW1H.gradPhi`, `DoublePhase.DoublePhaseW1H.fullModular_le_rpow_p_of_norm_le_one`, `DoublePhase.DoublePhaseW1H.fullModular_le_rpow_q_of_one_le_norm`, `DoublePhase.DoublePhaseW1H.two_neg_q_mul_rpow_q_le_fullModular_of_norm_le_one`, `DoublePhase.DoublePhaseW1H.two_neg_q_mul_rpow_p_le_fullModular_of_one_le_norm`, `DoublePhase.DoublePhaseW1H.tendsto_norm_zero_iff_tendsto_fullModular_zero`, `DoublePhase.DoublePhaseW1H.tendsto_norm_atTop_iff_tendsto_fullModular_atTop`, `DoublePhase.DoublePhaseW1H.tendsto_grad_norm_zero_iff_tendsto_gradModular_zero`, `DoublePhase.DoublePhaseW1H.tendsto_grad_norm_zero_iff_tendsto_gradPhi_zero`.
- `DoublePhase.DoublePhaseW1H.toValLpCLM`, `DoublePhase.DoublePhaseW1H.toValSubLpCLM`, `DoublePhase.DoublePhaseW1H.toValWeightedLpCLM`, `DoublePhase.DoublePhaseW1H.toGradLpCLM`, `DoublePhase.DoublePhaseW1H.toGradWeightedLpCLM`, `DoublePhase.DoublePhaseW1H.toSubW1rCLM`, `DoublePhase.DoublePhaseW1H.toSubcriticalInteriorLpCLM`, `DoublePhase.DoublePhaseW1H.isCompactOperator_toSubcriticalInteriorLpCLM`, `DoublePhase.DoublePhaseW1H.boundaryTraceCLM`, `DoublePhase.DoublePhaseW1H.toSubcriticalBoundaryTraceCLM`, `DoublePhase.DoublePhaseW1H.isCompactOperator_toSubcriticalBoundaryTraceCLM`, `DoublePhase.DoublePhaseW1H.isCompactOperator_valCLM`, `DoublePhase.DoublePhaseW1H.isCompactOperator_toValLpCLM`, `DoublePhase.DoublePhaseW1H.isCompactOperator_toValWeightedLpCLM`.

**Sources**: [Fan, Shen & Zhao 2001](https://doi.org/10.1006/jmaa.2001.7618), *Sobolev Embedding Theorems for Spaces Wk,p(x)(Ω)*; [Colasuonno & Squassina 2015](https://doi.org/10.1007/s10231-015-0542-7), *Eigenvalues for double phase variational integrals*; [Crespo-Blanco, Gasiński, Harjulehto & Winkert 2022](https://doi.org/10.1016/j.jde.2022.03.029), *A new class of double phase variable exponent problems: Existence and uniqueness*; [Liu & Dai 2018](https://doi.org/10.1016/j.jde.2018.06.006), *Existence and multiplicity results for double phase problem*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*


### Double-Phase Variational Operators, $(S_+)$ Property, and Stampacchia Lattice Calculus

`PaperLib.Analysis.DoublePhase.SobolevOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/SobolevOperators.lean) · 83 public theorems · 7 definitions · 1,444 lines

Under standard Lean axioms, this module develops the $C^1$ variational operators, $(S_+)$ convergence property, and Stampacchia truncation calculus on the Musielak--Orlicz double-phase Sobolev space `DoublePhase.DoublePhaseW1H Ω p q a`:

1. **$L^r$ dual operator bound and oddness** (`DoublePhase.norm_lpNormRpowDeriv_le`, `DoublePhase.lpNormRpowDeriv_neg`).
2. **Value functional and dual operator** (`valPhi`, `valDualOperator`): convexity, decomposition into $L^p(\Omega)$ and weighted $L^q(a\,\mathrm{d}x)$ norm-power functionals, $C^1$ Fréchet differentiability, and modular--norm coercivity relations.
3. **Gradient $(p, q)$-Laplace operator and $(S_+)$ property** (`doublePhaseOperator`): $C^1$ Fréchet derivative of `gradPhi`, monotonicity, unconditional gradient strong convergence under weak convergence and nonpositive $(S_+)$ `limsup`, and full `DoublePhaseW1H` $(S_+)$ convergence on bounded Lipschitz domains.
4. **Stampacchia lattice operations and boundary trace commutation** (`posPartAbove`, `posPart`, `negPart`, `abs`): a.e. value and weak-gradient formulas, zero/sign characterizations, Euclidean frontier trace compatibility, variational pairing identities against `-u⁻` and `(u - k)^+`, and a concrete realization on $B(0, 1) \subset \mathbb{R}^3$.

**Main declarations**

- `DoublePhase.norm_lpNormRpowDeriv_le`, `DoublePhase.lpNormRpowDeriv_neg`
- `DoublePhase.DoublePhaseW1H.valPhi`, `DoublePhase.DoublePhaseW1H.valDualOperator`, `DoublePhase.DoublePhaseW1H.hasFDerivAt_valPhi`, `DoublePhase.DoublePhaseW1H.contDiff_valPhi`
- In `DoublePhase.DoublePhaseW1H`: `doublePhaseOperator`, `hasFDerivAt_gradPhi`, `contDiff_gradPhi`, `tendsto_grad_of_tendsto_toWeakSpace_of_limsup_doublePhaseOperator_sub_nonpos`, `tendsto_of_tendsto_toWeakSpace_of_limsup_doublePhaseOperator_sub_nonpos`
- `DoublePhase.DoublePhaseW1H.posPartAbove`, `DoublePhase.DoublePhaseW1H.posPart`, `DoublePhase.DoublePhaseW1H.negPart`, `DoublePhase.DoublePhaseW1H.abs`, `DoublePhase.DoublePhaseW1H.boundaryTraceCLM_posPartAbove_ae`, `DoublePhase.DoublePhaseW1H.doublePhaseOperator_neg_negPart`, `DoublePhase.DoublePhaseW1H.doublePhaseOperator_posPartAbove`, `DoublePhase.DoublePhaseW1H.norm_rpow_le_lpNormRpowDeriv_val_posPartAbove`, `DoublePhase.DoublePhaseW1H.doublePhaseOperators_unitBall_three`

**Sources**: [Liu & Dai 2018](https://doi.org/10.1016/j.jde.2018.06.006), *Existence and multiplicity results for double phase problem*; [Crespo-Blanco, Gasiński, Harjulehto & Winkert 2022](https://doi.org/10.1016/j.jde.2022.03.029), *A new class of double phase variable exponent problems: Existence and uniqueness*; [Fan 2011](https://doi.org/10.1016/j.jmaa.2011.08.022), *Differential equations of divergence form in Musielak–Sobolev spaces and a sub-supersolution method*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*


### Double-Phase Musielak–Orlicz Sobolev Spaces $W^{1,\mathcal{H}}(\Omega)$

`PaperLib.Analysis.DoublePhase.SobolevSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/SobolevSpace.lean) · 35 public theorems · 8 definitions · 813 lines

Banach, reflexive, separable, and infinite-dimensional double-phase Sobolev space `DoublePhase.DoublePhaseW1H Ω p q a` ($W^{1,\mathcal{H}}(\Omega)$ for $1 < p \le q$ and $a \ge 0$ a.e.), endowed with the additive Luxemburg norm `‖u‖ = ‖u.val‖ + ‖u.grad‖`, continuous linear projections `valCLM` and `gradCLM`, product embedding `toProdCLM`, Sobolev embeddings `toW1pCLM` and `ofW1p`, and lifting of constants and $C^1(\mathbb{R}^N)$ functions.

**Main declarations**

- `DoublePhase.DoublePhaseW1H`, `DoublePhase.DoublePhaseW1H.ext`, `DoublePhase.DoublePhaseW1H.ext_val`, `DoublePhase.DoublePhaseW1H.ext_val_ae`, `DoublePhase.DoublePhaseW1H.norm_def`, `DoublePhase.DoublePhaseW1H.valCLM`, `DoublePhase.DoublePhaseW1H.gradCLM`, `DoublePhase.DoublePhaseW1H.toProdCLM`, `DoublePhase.DoublePhaseW1H.lipschitzWith_toProdCLM`, `DoublePhase.DoublePhaseW1H.antilipschitzWith_toProdCLM`, `DoublePhase.DoublePhaseW1H.toW1pCLM`, `DoublePhase.DoublePhaseW1H.ofW1p`, `DoublePhase.DoublePhaseW1H.isClosed_range_toProdCLM`, `DoublePhase.DoublePhaseW1H.instCompleteSpace`, `DoublePhase.DoublePhaseW1H.surjective_inclusionInDoubleDual`, `DoublePhase.DoublePhaseW1H.instSecondCountableTopology`, `DoublePhase.DoublePhaseW1H.instSeparableSpace`, `DoublePhase.DoublePhaseW1H.const`, `DoublePhase.DoublePhaseW1H.exists_of_contDiff`, `DoublePhase.DoublePhaseW1H.not_finiteDimensional`.

**Sources**: [Colasuonno & Squassina 2015](https://doi.org/10.1007/s10231-015-0542-7), *Eigenvalues for double phase variational integrals*; [Crespo-Blanco, Gasiński, Harjulehto & Winkert 2022](https://doi.org/10.1016/j.jde.2022.03.029), *A new class of double phase variable exponent problems: Existence and uniqueness*; [Fan 2011](https://doi.org/10.1016/j.na.2011.09.045), *An imbedding theorem for Musielak–Sobolev spaces*; [Fan 2011](https://doi.org/10.1016/j.jmaa.2011.08.022), *Differential equations of divergence form in Musielak–Sobolev spaces and a sub-supersolution method*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Musielak 1983](https://doi.org/10.1007/bfb0072210), *Orlicz Spaces and Modular Spaces*


### Shrinking-Mollifier Smooth Approximation on Bounded Star-Shaped Domains

`PaperLib.Analysis.DoublePhase.StarShapedApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/StarShapedApproximation.lean) · 19 public theorems · 2 definitions · 861 lines

Algebraic closure, zero-extension stability, the Hölder energy subspace $W(\Omega) \cap C^{0,\gamma}(\Omega)$, and shrinking-mollifier smooth approximation in the homogeneous double-phase Musielak–Orlicz–Sobolev space $W(U)$ on bounded star-shaped domains $U \subset F$ for weights $a \in Z^\kappa(U)$.

**Main declarations**

- `DoublePhase.TendstoInDoublePhaseW.add`, `DoublePhase.TendstoInDoublePhaseW.finset_sum`, `DoublePhase.MemDoublePhaseW.extendByZeroL`, `DoublePhase.TendstoInDoublePhaseW.extendByZeroL`, `DoublePhase.integrableOn_rpow_norm_gradient_of_memDoublePhaseW`, `DoublePhase.integral_doublePhaseIntegrand_add_le`, `DoublePhase.extendByZeroL_ofTestFunction`
- `DoublePhase.MemDoublePhaseWHolder`, `DoublePhase.DoublePhaseWHolder`, `DoublePhase.memDoublePhaseWHolder_def`, `DoublePhase.memDoublePhaseWHolder_iff`, `DoublePhase.memDoublePhaseWHolder_iff_exists_abs_sub_le`, `DoublePhase.exists_holderOnWith_testFunction`, `DoublePhase.memDoublePhaseWHolder_ofTestFunction_of_locallyIntegrableOn`, `DoublePhase.exists_ne_zero_memDoublePhaseWHolder`, `DoublePhase.exists_not_memDoublePhaseWHolder_unitBall`
- `DoublePhase.shrinkingMollify_congr_ae`, `DoublePhase.shrinkingMollify_nonneg`, `DoublePhase.tendstoInDoublePhaseW_shrinkingMollifyTestFunc_core`, `DoublePhase.tendstoInDoublePhaseW_shrinkingMollifyTestFunc_of_bdd`, `DoublePhase.tendstoInDoublePhaseW_shrinkingMollifyTestFunc_of_holder`

**Sources**: [Bulíček, Gwiazda & Skrzeczkowski 2022](https://doi.org/10.1007/s00205-022-01816-x), *On a Range of Exponents for Absence of Lavrentiev Phenomenon for Double Phase Functionals*; [Ahmida, Chlebicka, Gwiazda & Youssfi 2018](https://doi.org/10.1016/j.jfa.2018.05.015), *Gossez's approximation theorems in Musielak–Orlicz–Sobolev spaces*; [Ragusa & Tachikawa 2019](https://doi.org/10.1515/anona-2020-0022), *Regularity for minimizers for functionals of double phase with variable exponents*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*


### Weak Lower Semicontinuity, Uniform-Convexity Kadec--Klee Convergence, and the Direct Method

`PaperLib.Analysis.DoublePhase.WeakDirectMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/WeakDirectMethod.lean) · 25 public theorems · 1 definitions · 744 lines

Under standard Lean axioms, this module develops abstract functional-analytic tools for the direct method and $(S_+)$-compactness arguments in nonlinear variational analysis:

1. **Banach--Steinhaus boundedness and compact linear operators under weak convergence**: every weakly convergent sequence in a real seminormed space is norm-bounded, and every compact continuous linear operator $T : X \to Y$ maps weakly convergent sequences to norm-convergent sequences.
2. **Mazur--Hahn--Banach weak closedness and sequential weak lower semicontinuity**: weak closedness of norm-closed convex sets, sequential weak lower semicontinuity of continuous convex functionals (in eventual-bound, limit, eventual-strict-lower-bound, and `liminf` forms), and quasiconvex sequential weak lower semicontinuity of monotone compositions $\Psi \circ \Phi$.
3. **Coercivity and the Direct Method of the Calculus of Variations**: equivalence between cobounded-filter coercivity and norm coercivity, and global minimum attainment for coercive sequentially weakly lower semicontinuous functionals on reflexive real normed spaces.
4. **Gâteaux-to-Fréchet calculus, convex subgradients, Kadec--Klee, and $(S_+)$ convergence**: a mean-value Gâteaux-to-Fréchet differentiability criterion, the first-order convex subgradient inequality, midpoint and Kadec--Klee norm convergence in uniformly convex spaces, $(S_+)$ strong convergence for Fréchet-differentiable norm-power functionals, and a concrete coercive quadratic realization on $\mathbb{R}$.

**Main declarations**

- `DoublePhase.isBounded_range_of_tendsto_toWeakSpace`, `DoublePhase.tendsto_compactOperator_of_tendsto_toWeakSpace`, `DoublePhase.tendsto_compactOperator_of_tendsto_toWeakSpace'`
- `DoublePhase.isClosed_weak_of_convex_isClosed`, `DoublePhase.mem_of_convex_isClosed_tendsto_toWeakSpace`, `DoublePhase.le_of_convex_continuous_eventually_le`, `DoublePhase.le_of_convex_continuous_tendsto_toWeakSpace`, `DoublePhase.eventually_gt_sub_of_convex_continuous_tendsto_toWeakSpace`, `DoublePhase.le_liminf_of_convex_continuous_tendsto_toWeakSpace`, `DoublePhase.le_of_eventually_le_monotone_comp_convex`, `DoublePhase.le_of_tendsto_monotone_comp_convex`, `DoublePhase.le_sub_of_monotone_comp_convex_and_tendsto`
- `DoublePhase.tendsto_cobounded_atTop_iff`, `DoublePhase.exists_isMinOn_univ_of_coercive_weakSeqLSC`
- `DoublePhase.hasFDerivAt_of_line_deriv_of_continuous`, `DoublePhase.sub_ge_fderiv_of_convexOn`, `DoublePhase.fderiv_sub_apply_self_nonneg_of_convexOn`, `DoublePhase.tendsto_of_tendsto_norm_of_tendsto_norm_add`, `DoublePhase.tendsto_of_tendsto_toWeakSpace_of_tendsto_norm`, `DoublePhase.tendsto_of_tendsto_toWeakSpace_of_fderiv_sub_nonpos`
- `DoublePhase.modelQuadratic`, `DoublePhase.isMinOn_modelQuadratic_one`

**Sources**: [Colombo & Mingione 2014](https://doi.org/10.1007/s00205-014-0785-2), *Regularity for Double Phase Variational Problems*; [Baroni, Colombo & Mingione 2018](https://doi.org/10.1007/s00526-018-1332-z), *Regularity for general functionals with double phase*; [Colombo & Mingione 2015](https://doi.org/10.1007/s00205-015-0859-9), *Bounded Minimisers of Double Phase Variational Integrals*; [Marcellini 1989](https://doi.org/10.1007/bf00251503), *Regularity of minimizers of integrals of the calculus of variations with non standard growth conditions*; [Giusti 2003](https://doi.org/10.1142/5002), *Direct Methods in the Calculus of Variations*; [Zeidler 1990](https://doi.org/10.1007/978-1-4612-0981-2), *Nonlinear Functional Analysis and its Applications*


### The $Z^\kappa$ and $Z^\omega$ Weight Classes for Double-Phase Analysis

`PaperLib.Analysis.DoublePhase.ZClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DoublePhase/ZClass.lean) · 47 public theorems · 3 definitions · 1,252 lines

This module develops the nonnegative weight classes $Z^\omega(\Omega)$ and $Z^\kappa(\Omega)$ on pseudometric and real normed spaces: one-sided comparability, subadditive and concave modulus characterizations, $\Delta_2$ inverse-modulus sufficiency, Hölder and Lipschitz-root characterizations, power scaling, exponent monotonicity on bounded sets or for bounded weights, Glaeser-type regularity for $C^{1,\alpha}$ weights with strictly positive boundary values, and sharpness counterexamples.

**Main declarations**

- `DoublePhase.IsComparableOn`: one-sided comparability $f \le g \le c f$ ($c > 0$) on a set, with reflexivity, transitivity, subset monotonicity, nonnegativity propagation, power preservation, and nontrivial witnesses (`DoublePhase.exists_isComparableOn`, `DoublePhase.exists_not_isComparableOn`).
- `DoublePhase.IsZModulusOn`, `DoublePhase.subadditive_of_concaveOn_Ici`, `DoublePhase.isZModulusOn_iff_exists_isComparableOn_modulus`, `DoublePhase.isZModulusOn_iff_exists_isComparableOn_of_concaveOn`, `DoublePhase.isZModulusOn_of_delta2_lipschitzOnWith`: general modulus class $Z^\omega(\Omega)$, equivalence with comparability to a weight of modulus $\omega$ for monotone subadditive/concave $\omega$, and $\Delta_2$ inverse-modulus sufficiency.
- `DoublePhase.IsZClassOn`, `DoublePhase.IsZClassOn.of_holderOnWith`, `DoublePhase.IsZClassOn.exists_bound_of_isBounded`, `DoublePhase.IsZClassOn.bddAbove_of_isBounded`, `DoublePhase.isZClassOn_norm_rpow`, `DoublePhase.exists_isZClassOn`, `DoublePhase.exists_not_isZClassOn`: power-modulus class $Z^\kappa(\Omega)$ and basic API.
- `DoublePhase.isZClassOn_iff_exists_isComparableOn_holder_real`, `DoublePhase.isZClassOn_iff_exists_isComparableOn_holderOnWith`, `DoublePhase.IsZClassOn.rpow`, `DoublePhase.isZClassOn_rpow_iff`, `DoublePhase.isZClassOn_iff_exists_isComparableOn_lipschitzOnWith`, `DoublePhase.IsZClassOn.mono_exponent_of_bddAbove`, `DoublePhase.IsZClassOn.mono_exponent_of_isBounded`, `DoublePhase.isZClassOn_norm_sq_two`, `DoublePhase.not_isZClassOn_norm_sq_one`: Hölder, power-scaling, Lipschitz-root, and sharp exponent-monotonicity properties.
- `DoublePhase.isZClassOn_of_contDiffOn_holderFDeriv`, `DoublePhase.exists_contDiff_isZClassOn_two_not_gt`, `DoublePhase.not_isZClassOn_exp_add_div_halfPlane`: Glaeser-type $C^{1,\alpha} \subset Z^{1+\alpha}$ regularity, smooth $Z^2 \setminus \bigcup_{\varepsilon > 0} Z^{2+\varepsilon}$ sharpness, and the unbounded half-plane counterexample.

**Sources**: [Bulíček, Gwiazda & Skrzeczkowski 2022](https://doi.org/10.1007/s00205-022-01816-x), *On a Range of Exponents for Absence of Lavrentiev Phenomenon for Double Phase Functionals*; [Baroni, Colombo & Mingione 2014](https://doi.org/10.1016/j.na.2014.11.001), *Harnack inequalities for double phase functionals*; [Colombo & Mingione 2014](https://doi.org/10.1007/s00205-014-0785-2), *Regularity for Double Phase Variational Problems*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*


