# Discrete Hardy Space

Area `PaperLib.Analysis.DiscreteHardySpace` of DeepMind's PaperLib: 4 modules, 185 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicDecomposition` | 13 | Atomic Decomposition of Discrete Hardy Spaces on `ℤ^n` |
| `Atoms` | 48 | Discrete `(p, ∞, d_p)`-Atoms on `ℤ^n` |
| `Basic` | 75 | Discrete Poisson Kernel and Discrete Hardy Spaces on $\mathbb{Z}^n$ |
| `RieszPotential` | 49 | Discrete Riesz Potentials and Fractional Maximal Operators on `ℤ^n` |

### Atomic Decomposition of Discrete Hardy Spaces on `ℤ^n`

`PaperLib.Analysis.DiscreteHardySpace.AtomicDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHardySpace/AtomicDecomposition.lean) · 13 public theorems · 1 definitions · 841 lines

Formalization of the Boza–Carro atomic decomposition of real-variable discrete Hardy spaces `H^p(ℤ^n)` (`0 < p ≤ 1`) on the integer lattice `ℤ^n` (`Fin n → ℤ`), together with `ℓ^r`, `ℓ^∞`, `ℓ^1`, and pointwise convergence corollaries, and base-case and sharpness theorems, all proved unconditionally under standard Lean foundational axioms:

1. **Boza–Carro atomic decomposition theorem** (`MeasureTheory.boza_carro_discrete_hardy_atomic_decomposition`): for `n ≥ 1` and `0 < p ≤ 1`, every `b ∈ H^p(ℤ^n)` decomposes as `b = ∑_{k = 0}^∞ λ_k a_k` in `H^p(ℤ^n)` with discrete `(p, ∞, d_p)`-atoms `a_k` and scalars `λ_k` obeying `∑' k, ‖λ_k‖ₑ ^ p ≤ C * ‖b‖_{H^p(ℤ^n)} ^ p`.
2. **Convergence corollaries**: `ℓ^r`, `ℓ^∞`, `ℓ^1`, and pointwise `HasSum` series convergence (`MeasureTheory.exists_atomic_decomp_tendsto_eLpNorm`, `MeasureTheory.exists_atomic_decomp_tendsto_eLpNorm_top`, `MeasureTheory.exists_atomic_decomp_hasSum_apply`).
3. **Uniform `H^1(ℤ^n)` atom inclusion**: every `(1, ∞, 0)`-atom on `ℤ^n` (`n ≥ 1`) satisfies `‖a‖_{H^1(ℤ^n)} ≤ A_n`, yielding `δ₀ - δ_{e₀} ∈ H^1(ℤ^n)` (`MeasureTheory.exists_discreteHardyEQuasinorm_one_le_of_isDiscreteAtom`, `MeasureTheory.memDiscreteHardy_one_of_isDiscreteAtom`, `MeasureTheory.memDiscreteHardy_one_dipole`, `MeasureTheory.exists_nonzero_memDiscreteHardy_one`).
4. **Dimension `n = 0` sharpness**: every atom on `ℤ^0` vanishes identically whereas `δ₀ ∈ H^p(ℤ^0)` is nonzero (`MeasureTheory.isDiscreteAtom_zero_dim_eq_zero`, `MeasureTheory.not_exists_atomic_pointwise_zero_dim`, `MeasureTheory.not_exists_atomic_decomp_zero_dim`).

**Main declarations**

- `MeasureTheory.boza_carro_discrete_hardy_atomic_decomposition`.
- `MeasureTheory.exists_atomic_decomp_tendsto_eLpNorm`, `MeasureTheory.exists_atomic_decomp_tendsto_eLpNorm_top`, `MeasureTheory.IsDiscreteAtom.eLpNorm_one_le_one`, `MeasureTheory.exists_atomic_decomp_hasSum_apply`.
- `MeasureTheory.isDiscreteAtom_zero_radius_eq_zero`, `MeasureTheory.exists_discreteHardyEQuasinorm_one_le_of_isDiscreteAtom`, `MeasureTheory.memDiscreteHardy_one_of_isDiscreteAtom`, `MeasureTheory.memDiscreteHardy_one_dipole`, `MeasureTheory.exists_nonzero_memDiscreteHardy_one`.
- `MeasureTheory.isDiscreteAtom_zero_dim_eq_zero`, `MeasureTheory.not_exists_atomic_pointwise_zero_dim`, `MeasureTheory.not_exists_atomic_decomp_zero_dim`.

**Literature-linked results**

- *theorem, exact match* — Boza-Carro atomic decomposition theorem for discrete Hardy spaces H^p(ℤ^n) (n ≥ 1, 0 &lt; p ≤ 1) into discrete (p, ∞, d_p)-atoms with quasinorm convergence, proved under standard Lean axioms. (1 declaration; Boza & Carro 2002; Boza & Carro 1998)
- *theorem, close match* — ℓ^r partial-sum convergence corollary of the Boza-Carro atomic decomposition. (1 declaration; Boza & Carro 2002; Boza & Carro 1998; Coifman 1974; Latter 1978)
- *theorem, close match* — Uniform ℓ^∞ partial-sum convergence corollary of the Boza-Carro atomic decomposition. (1 declaration; Boza & Carro 2002; Boza & Carro 1998; Coifman 1974; Latter 1978)
- *theorem, close match* — Pointwise HasSum and ℓ^1 scalar-summability corollary of the Boza-Carro atomic decomposition. (1 declaration; Boza & Carro 2002; Boza & Carro 1998; Coifman 1974; Latter 1978)
- *theorem, exact match* — Corollaries of the Boza-Carro atomic decomposition giving ℓ^r, ℓ^∞, ℓ^1, and pointwise convergence of atomic series, together with unconditional base-case and sharpness results. (9 declarations; Boza & Carro 2002; Boza & Carro 1998; Coifman 1974; Latter 1978)

**Sources**: [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Boza & Carro 2002](https://doi.org/10.1017/s0308210500001517), *Hardy spaces on ZN*; [Boza & Carro 1998](https://doi.org/10.4064/sm-129-1-31-50), *Discrete Hardy spaces*; [Coifman 1974](https://doi.org/10.4064/sm-51-3-269-274), *A real variable characterization of H^p*; [Latter 1978](https://doi.org/10.4064/sm-62-1-93-101), *A characterization of H^p(R^n) in terms of atoms*


### Discrete `(p, ∞, d_p)`-Atoms on `ℤ^n`

`PaperLib.Analysis.DiscreteHardySpace.Atoms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHardySpace/Atoms.lean) · 48 public theorems · 4 definitions · 938 lines

Formalization (under standard Lean axioms) of Boza–Carro discrete `(p, ∞, d_p)`-atoms on the integer lattice `ℤ^n` (`Fin n → ℤ`), polynomial-moment annihilation, and concrete atomic witnesses:

1. **Discrete atom predicate**: `MeasureTheory.discreteAtomOrder`, `MeasureTheory.latticeMultiPow`, and `MeasureTheory.IsDiscreteAtom` for `0 < p ≤ 1` centered at a discrete symmetric cube `Q = discreteSymmCube k₀ m`:
- support containment `supp a ⊆ Q`,
- `ℓ^∞` size bound `‖a j‖ ≤ (#Q)^(-1 / p)` for all `j : Fin n → ℤ`,
- vanishing moments `∑ j ∈ Q, j^β * a j = 0` for every multi-index `β : Fin n → ℕ` with `∑ l, β l ≤ ⌊n (p⁻¹ - 1)⌋`.
2. **Multivariate lattice polynomials and vanishing**: `MeasureTheory.IsLatticePolyOfDeg` inductively characterizes multivariate complex-valued polynomials of total degree at most `d` on `ℤ^n`, proved equivalent (`MeasureTheory.isLatticePolyOfDeg_iff`) to finite complex linear combinations of `latticeMultiPow · β` with `∑ l, β l ≤ d`, and closed under real-valued components, inner products (`MeasureTheory.isLatticePolyOfDeg_inner`), squared norms (`MeasureTheory.isLatticePolyOfDeg_normSq`, `MeasureTheory.isLatticePolyOfDeg_latticeNorm_sq`), and univariate polynomial evaluation. `MeasureTheory.IsDiscreteAtom.sum_of_isLatticePolyOfDeg_eq_zero`, `MeasureTheory.IsDiscreteAtom.sum_affine_pow_eq_zero`, and `MeasureTheory.IsDiscreteAtom.sum_poly_eval_affine_eq_zero` show that discrete `(p, ∞, d_p)`-atoms annihilate all such polynomials of degree `≤ d_p`.
3. **Bounds (under standard Lean axioms) and witnesses**: `MeasureTheory.IsDiscreteAtom.norm_le`, `MeasureTheory.IsDiscreteAtom.tsum_norm_rpow_le` (`∑ |a(j)|^r ≤ (#Q)^(1 - r/p)` for `r > 0`), `MeasureTheory.isDiscreteAtom_zero`, nonzero alternating-dipole / second-difference atoms (`MeasureTheory.exists_nonzero_isDiscreteAtom_one` for `n ≥ 1`, `MeasureTheory.exists_nonzero_isDiscreteAtom_two` for `n = 2`), and the negative polynomial witness `MeasureTheory.not_isLatticePolyOfDeg_single` (`δ₀` is not a lattice polynomial).

**Main declarations**

- `MeasureTheory.discreteAtomOrder`, `MeasureTheory.discreteAtomOrder_def`, `MeasureTheory.latticeMultiPow`, `MeasureTheory.latticeMultiPow_def`, `MeasureTheory.IsDiscreteAtom`, `MeasureTheory.isDiscreteAtom_def`, `MeasureTheory.isDiscreteAtom_iff`.
- `MeasureTheory.IsDiscreteAtom.support_subset`, `MeasureTheory.IsDiscreteAtom.norm_le`, `MeasureTheory.IsDiscreteAtom.moment_eq_zero`, `MeasureTheory.IsDiscreteAtom.sum_eq_zero`, `MeasureTheory.IsDiscreteAtom.sum_affine_pow_eq_zero`, `MeasureTheory.IsDiscreteAtom.sum_poly_eval_affine_eq_zero`, `MeasureTheory.IsDiscreteAtom.sum_real_poly_eval_affine_eq_zero`, `MeasureTheory.IsDiscreteAtom.tsum_norm_rpow_le`.
- `MeasureTheory.IsLatticePolyOfDeg`, `MeasureTheory.isLatticePolyOfDeg_def`, `MeasureTheory.isLatticePolyOfDeg_iff`, `MeasureTheory.IsLatticePolyOfDeg.exists_finset_coeff`, `MeasureTheory.isLatticePolyOfDeg_mono`, `MeasureTheory.isLatticePolyOfDeg_zero`, `MeasureTheory.isLatticePolyOfDeg_neg`, `MeasureTheory.isLatticePolyOfDeg_sub`, `MeasureTheory.isLatticePolyOfDeg_sum`, `MeasureTheory.isLatticePolyOfDeg_pow`, `MeasureTheory.isLatticePolyOfDeg_ofReal`, `MeasureTheory.isLatticePolyOfDeg_inner`, `MeasureTheory.isLatticePolyOfDeg_normSq`, `MeasureTheory.isLatticePolyOfDeg_latticeNorm_sq`, `MeasureTheory.IsDiscreteAtom.sum_of_isLatticePolyOfDeg_eq_zero`.
- `MeasureTheory.isDiscreteAtom_zero`, `MeasureTheory.exists_nonzero_isDiscreteAtom_one`, `MeasureTheory.exists_nonzero_isDiscreteAtom_two`, `MeasureTheory.not_isLatticePolyOfDeg_single`.

**Literature-linked results**

- *theorem, exact match* — Vanishing-moment polynomial annihilation properties, uniform discrete Hardy quasinorm bounds, and explicit dipole atom witnesses on ℤ^n. (48 declarations; Boza & Carro 2002; Boza & Carro 1998; Coifman 1974; Latter 1978)

**Sources**: [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Boza & Carro 2002](https://doi.org/10.1017/s0308210500001517), *Hardy spaces on ZN*; [Boza & Carro 1998](https://doi.org/10.4064/sm-129-1-31-50), *Discrete Hardy spaces*; [Latter 1978](https://doi.org/10.4064/sm-62-1-93-101), *A characterization of H^p(R^n) in terms of atoms*; [Coifman 1974](https://doi.org/10.4064/sm-51-3-269-274), *A real variable characterization of H^p*


### Discrete Poisson Kernel and Discrete Hardy Spaces on $\mathbb{Z}^n$

`PaperLib.Analysis.DiscreteHardySpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHardySpace/Basic.lean) · 75 public theorems · 15 definitions · 1,472 lines

Foundational infrastructure (under standard Lean axioms) for real-variable discrete Hardy spaces $H^p(\mathbb{Z}^n)$ ($0 < p \le 1$) on the integer lattice $\mathbb{Z}^n$ (`Fin n → ℤ`), following Boza and Carro:

1. **Euclidean lattice norm and inverse-power summability**: `MeasureTheory.latticeToEuclid` and `MeasureTheory.latticeNorm`, together with triangle, coordinate, and norm bounds and convergence of $\sum_{k \in \mathbb{Z}^n \setminus \{0\}} |k|^{-(n + \varepsilon)}$ for every $\varepsilon > 0$ (`MeasureTheory.tsum_inv_latticeNorm_rpow_lt_top`).
2. **Discrete Poisson kernel and maximal operator**: dimensional normalization constant `MeasureTheory.discretePoissonConst`, Poisson kernel `MeasureTheory.discretePoissonKernel` with the uniform $\ell^1(\mathbb{Z}^n)$ bound `MeasureTheory.exists_tsum_discretePoissonKernel_le`, convolution `MeasureTheory.discretePoissonConv`, and radial maximal function `MeasureTheory.discretePoissonMaximalENorm`.
3. **Discrete Hardy spaces $H^p(\mathbb{Z}^n)$**: extended quasinorm `MeasureTheory.discreteHardyEQuasinorm`, membership predicate `MeasureTheory.MemDiscreteHardy`, embeddings $H^p(\mathbb{Z}^n) \hookrightarrow \ell^p(\mathbb{Z}^n) \hookrightarrow \ell^r(\mathbb{Z}^n)$ ($0 < p \le r$), convergence transfer lemmas, and scaling equivalence under arbitrary positive normalization constants.
4. **Witnesses (under standard Lean axioms)**: failure of $\delta_0 \in H^p(\mathbb{Z}^n)$ for all $n \ge 1$ and $0 < p \le 1$ (`MeasureTheory.not_memDiscreteHardy_single`), and the $n = 0$ degenerate case (`MeasureTheory.memDiscreteHardy_zero_dim_single`).

**Main declarations**

- `MeasureTheory.latticeToEuclid`, `MeasureTheory.latticeNorm`, `MeasureTheory.latticeNorm_def`, `MeasureTheory.one_le_latticeNorm_of_ne_zero`, `MeasureTheory.latticeNorm_add_le`, `MeasureTheory.tsum_inv_latticeNorm_rpow_lt_top`, `MeasureTheory.summable_inv_latticeNorm_rpow`.
- `MeasureTheory.discretePoissonConst`, `MeasureTheory.discretePoissonConst_pos`, `MeasureTheory.discretePoissonKernel`, `MeasureTheory.discretePoissonKernel_def`, `MeasureTheory.exists_tsum_discretePoissonKernel_le`, `MeasureTheory.discretePoissonConv`, `MeasureTheory.discretePoissonConv_def`, `MeasureTheory.discretePoissonMaximalENorm`, `MeasureTheory.discretePoissonMaximal`.
- `MeasureTheory.discreteHardyEQuasinorm`, `MeasureTheory.discreteHardyEQuasinorm_def`, `MeasureTheory.MemDiscreteHardy`, `MeasureTheory.memDiscreteHardy_def`, `MeasureTheory.eLpNorm_ofReal_count_eq_tsum`, `MeasureTheory.eLpNorm_top_count_eq_iSup`, `MeasureTheory.eLpNorm_le_of_le_discreteHardyEQuasinorm`, `MeasureTheory.tendsto_eLpNorm_of_tendsto_discreteHardyEQuasinorm`, `MeasureTheory.tendsto_apply_of_tendsto_discreteHardyEQuasinorm`, `MeasureTheory.discreteHardyEQuasinorm_pos_const_equiv`.
- `MeasureTheory.not_memDiscreteHardy_single`, `MeasureTheory.memDiscreteHardy_zero_dim_single`.

**Literature-linked results**

- *theorem, close match* — Inverse-power lattice summability, Poisson kernel normalization and decay estimates, and basic quasinorm and membership properties of H^p(ℤ^n). (75 declarations; Fefferman & Stein 1972; Coifman 1974; Cerejeiras, Kähler, Ku & Sommen 2014)

**Sources**: [Stein 1993](https://doi.org/10.1515/9781400883929), *Harmonic Analysis (PMS-43)*; [Stein & Weiss 1972](https://doi.org/10.1515/9781400883899), *Introduction to Fourier Analysis on Euclidean Spaces (PMS-32)*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Fefferman & Stein 1972](https://doi.org/10.1007/bf02392215), *Hp spaces of several variables*; [Coifman 1974](https://doi.org/10.4064/sm-51-3-269-274), *A real variable characterization of H^p*; [Cerejeiras, Kähler, Ku & Sommen 2014](https://doi.org/10.1007/s00041-014-9331-8), *Discrete Hardy Spaces*


### Discrete Riesz Potentials and Fractional Maximal Operators on `ℤ^n`

`PaperLib.Analysis.DiscreteHardySpace.RieszPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/DiscreteHardySpace/RieszPotential.lean) · 49 public theorems · 10 definitions · 1,477 lines

Foundational infrastructure (under standard Lean axioms) for discrete fractional integration on the integer lattice `ℤ^n` (`Fin n → ℤ`):

1. **Discrete Riesz kernel and potential `I_α`**: kernel `MeasureTheory.discreteRieszKernel`, extended potential `MeasureTheory.discreteRieszPotentialENorm`, conditional `ℂ`-valued series `MeasureTheory.discreteRieszPotential`, algebraic API, Hölder summability on `ℓ^p(ℤ^n)` for `1 < p < n / α`, and termwise convergence from `ℓ^p(ℤ^n)` approximations (`MeasureTheory.discreteRieszPotential_tsum_of_tendsto_eLpNorm`).
2. **Discrete fractional maximal operator `M_α`**: extended and real-valued operators `MeasureTheory.discreteFractionalMaximalENorm` and `MeasureTheory.discreteFractionalMaximal`, order-`0` identification with `discreteCubeMaximalENorm`, Hedberg-type pointwise domination by the Hardy–Littlewood maximal operator (`MeasureTheory.discreteFractionalMaximalENorm_le_cubeMaximal`), and `ℓ^p(ℤ^n) → ℓ^q(ℤ^n)` boundedness (`MeasureTheory.discreteFractionalMaximal_lp_lq_bound`, `MeasureTheory.eLpNorm_discreteFractionalMaximal_le`).
3. **1D unit Riesz operator `J_γ` on `ℤ`**: kernel `MeasureTheory.discreteUnitRieszKernel`, operator `MeasureTheory.discreteUnitRieszOpENorm`, and `ℓ^p(ℤ) → ℓ^q(ℤ)` boundedness (`MeasureTheory.discreteUnitRieszOp_lp_lq_bound`) proved via step-function embedding into `ℝ` and the continuous Hardy–Littlewood–Sobolev inequality (`TauCeti.exists_eLpNorm_rieszPotential_le`).
4. **Main `ℓ^p(ℤ^n) → ℓ^q(ℤ^n)` discrete Riesz potential theorem**: pointwise coordinate-product domination (`MeasureTheory.discreteRieszKernel_le_prod_discreteUnitRieszKernel`), tensor-product iteration via Minkowski's integral inequality (`TauCeti.lintegral_Lp_lintegral_le`), and strong `(p, q)` boundedness (`MeasureTheory.discreteRieszPotential_lp_lq_bound`, `MeasureTheory.eLpNorm_discreteRieszPotential_le`), together with endpoint sharpness witnesses.

**Main declarations**

- `MeasureTheory.discreteRieszKernel`, `MeasureTheory.discreteRieszKernel_def`, `MeasureTheory.discreteRieszKernel_zero`, `MeasureTheory.discreteRieszKernel_neg`, `MeasureTheory.discreteRieszKernel_nonneg`.
- `MeasureTheory.discreteRieszPotentialENorm`, `MeasureTheory.discreteRieszPotentialENorm_def`, `MeasureTheory.discreteRieszPotentialENorm_single`, `MeasureTheory.discreteRieszPotential`, `MeasureTheory.discreteRieszPotential_def`, `MeasureTheory.enorm_discreteRieszPotential_le`, `MeasureTheory.discreteRieszPotential_add`, `MeasureTheory.discreteRieszPotential_single_apply`, `MeasureTheory.discreteRieszPotential_lp_abs_summable`, `MeasureTheory.discreteRieszPotential_summable`, `MeasureTheory.discreteRieszPotential_tsum_of_tendsto_eLpNorm`.
- `MeasureTheory.discreteFractionalMaximalENorm`, `MeasureTheory.discreteFractionalMaximal`, `MeasureTheory.discreteFractionalMaximal_nonneg`, `MeasureTheory.discreteFractionalMaximalENorm_zero_order`, `MeasureTheory.discreteFractionalMaximal_single`, `MeasureTheory.discreteFractionalMaximalENorm_le_cubeMaximal`, `MeasureTheory.discreteFractionalMaximal_lp_lq_bound`, `MeasureTheory.eLpNorm_discreteFractionalMaximal_le`.
- `MeasureTheory.discreteUnitRieszKernel`, `MeasureTheory.discreteUnitRieszOpENorm`, `MeasureTheory.discreteUnitRieszOp_lp_lq_bound`.
- `MeasureTheory.discreteRieszKernel_le_prod_discreteUnitRieszKernel`, `MeasureTheory.discreteRieszPotential_lp_lq_bound`, `MeasureTheory.eLpNorm_discreteRieszPotential_le`, `MeasureTheory.not_eLpNorm_discreteRieszPotentialENorm_single_one_lt_top`, `MeasureTheory.discreteFractionalMaximalENorm_gt_dim_single`.

**Literature-linked results**

- *theorem, close match* — Algebraic properties, Hölder summability on ℓ^p(ℤ^n), off-diagonal kernel smoothness, and atomic/maximal domination estimates for discrete Riesz potentials on ℤ^n. (49 declarations; Stein & Wainger 2000; Hedberg 1972; Boza & Carro 2002)

**Sources**: [Stein 1971](https://doi.org/10.1515/9781400883882), *Singular Integrals and Differentiability Properties of Functions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1230-8), *Modern Fourier Analysis*; [Stein & Wainger 2000](https://doi.org/10.1007/bf02791541), *Discrete analogues in harmonic analysis II: Fractional integration*; [Hedberg 1972](https://doi.org/10.1090/s0002-9939-1972-0312232-4), *On Certain Convolution Inequalities*; [Boza & Carro 2002](https://doi.org/10.1017/s0308210500001517), *Hardy spaces on ZN*


