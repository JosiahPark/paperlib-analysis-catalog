# Lattice Sobolev

Area `PaperLib.Analysis.LatticeSobolev` of DeepMind's PaperLib: 11 modules, 542 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 121 | Integer Lattice Graphs, Sequence Embeddings, and Discrete $H^1$ Spaces |
| `Density2D` | 5 | Density of Finitely Supported Functions Modulo Constants in $D^{1,2}(\mathbb{Z}^2)$ |
| `GagliardoNirenberg` | 60 | Whole-Lattice Discrete Sobolev, Gagliardo–Nirenberg, and Test-Profile Scaling on `ℤ^N` |
| `Green` | 68 | Discrete Green's Identities, Vertex Boundaries, and Dirichlet Energy on $\mathbb{Z}^d$ |
| `Inequalities` | 24 | Vertex Isoperimetry, Discrete $\ell^p$/$D^{1,p}$ Norms, and Discrete GNS on $\mathbb{Z}^d$ |
| `LineRearrangement` | 72 | One-Dimensional Discrete Schwarz Rearrangement on `ℤ` |
| `Logarithmic` | 30 | Translated Cube Poincaré, 2D Logarithmic Discrete Sobolev Inequality, and Sharpness Witnesses |
| `LoomisWhitney` | 35 | Discrete Loomis–Whitney, Gagliardo, Sobolev, and Nirenberg Inequalities on `ℤ^N` |
| `MaxPrinciple` | 26 | Discrete Maximum Principles and Screened Poisson Solvers on $\mathbb{Z}^d$ |
| `Rearrangement` | 89 | Iterated Discrete Schwarz Rearrangement on `ℤ^N` |
| `ShiftedCritical` | 12 | Shifted Critical Discrete Sobolev Inequality and $D^{1,p}$ Density for $1 < p < d$ |

### Integer Lattice Graphs, Sequence Embeddings, and Discrete $H^1$ Spaces

`PaperLib.Analysis.LatticeSobolev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Basic.lean) · 121 public theorems · 14 definitions · 1,402 lines

This module develops the foundational sequence-space and graph-analytic calculus on the $N$-dimensional integer lattice $\mathbb{Z}^N$ (`Fin N → ℤ`):

1. **Contractive $\ell^p \hookrightarrow \ell^q$ inclusions** (`lp.norm_linearMapOfLE_le`, `lp.norm_linearMapOfLE_real_le`, `lp.continuousLinearMapOfLE`) on arbitrary index types and normed abelian group families for $0 < p \le q \le \infty$.
2. **Nearest-neighbor integer lattice graph** (`SimpleGraph.integerLatticeGraph N`), signed coordinate-unit characterization of adjacency, explicit finite neighbor sets `LatticeSobolev.latticeNeighbors N x` of cardinality $2N$, and graph connectedness `SimpleGraph.connected_integerLatticeGraph N`.
3. **Discrete gradient, Dirichlet energy, and discrete Laplacian** (`LatticeSobolev.gradForm`, `LatticeSobolev.gradNormSq`, `LatticeSobolev.gradNorm`, `LatticeSobolev.dirichletEnergy`, `LatticeSobolev.gridLaplacian`, `LatticeSobolev.negGridLaplacian`), including $\ell^2$ summability, the coordinate-difference identity `LatticeSobolev.dirichletEnergy_eq_sum_coord_diff`, modulus contraction, translation invariance, Dirac single-site energy, disjoint-$2$-neighborhood additivity, discrete integration by parts `LatticeSobolev.tsum_gradForm_eq_tsum_negGridLaplacian_mul`, and the discrete strong maximum principle `LatticeSobolev.pos_of_nonneg_of_negGridLaplacian_nonneg`.
4. **Discrete Sobolev Hilbert space** `LatticeSobolev.LatticeH1 N` equipped with its genuine $H^1$ inner product $\langle u, v\rangle_{H^1} = \sum_x \Gamma(u, v)(x) + \sum_x u(x)v(x)$ and norm $\|u\|_{H^1} = (\mathcal{E}(u) + \|u\|_{\ell^2}^2)^{1/2}$, its continuous linear equivalence `LatticeSobolev.latticeH1EquivLp2 N : LatticeH1 N ≃L[ℝ] lp (fun _ : Fin N → ℤ ↦ ℝ) 2`, completeness, and density of finitely supported functions `LatticeSobolev.denseRange_finsuppToLatticeH1 N`.

**Main declarations**

- `lp.norm_linearMapOfLE_le`, `lp.norm_linearMapOfLE_real_le`, `lp.continuousLinearMapOfLE`: norm monotonicity $\|u\|_{\ell^q} \le \|u\|_{\ell^p}$ for $0 < p \le q \le \infty$.
- `SimpleGraph.integerLatticeGraph`, `SimpleGraph.integerLatticeGraph_adj_iff_exists_single`, `SimpleGraph.connected_integerLatticeGraph`: nearest-neighbor graph structure and connectedness of $\mathbb{Z}^N$.
- `LatticeSobolev.latticeNeighbors`, `LatticeSobolev.mem_latticeNeighbors_iff`, `LatticeSobolev.card_latticeNeighbors`: explicit $2N$-element neighbor `Finset` of each vertex $x \in \mathbb{Z}^N$.
- `LatticeSobolev.gradForm`, `LatticeSobolev.gradNormSq`, `LatticeSobolev.gradNorm`, `LatticeSobolev.dirichletEnergy`: discrete gradient form, pointwise gradient norm, and Dirichlet energy on $\mathbb{Z}^N$.
- `LatticeSobolev.dirichletEnergy_eq_sum_coord_diff`, `LatticeSobolev.dirichletEnergy_le_four_mul_tsum_sq`, `LatticeSobolev.dirichletEnergy_abs_le`, `LatticeSobolev.dirichletEnergy_translate`, `LatticeSobolev.dirichletEnergy_single`, `LatticeSobolev.dirichletEnergy_add_of_disjoint_adj`: calculus of the discrete Dirichlet energy.
- `LatticeSobolev.gridLaplacian`, `LatticeSobolev.negGridLaplacian`, `LatticeSobolev.tsum_gradForm_eq_tsum_negGridLaplacian_mul`, `LatticeSobolev.pos_of_nonneg_of_negGridLaplacian_nonneg`, `LatticeSobolev.pos_of_nonneg_of_gridLaplacian_le_zero`: discrete Laplacian, Green's identity, and strong maximum principle.
- `LatticeSobolev.LatticeH1`, `LatticeSobolev.latticeH1EquivLp2`, `LatticeSobolev.finsuppToLatticeH1`, `LatticeSobolev.denseRange_finsuppToLatticeH1`: the real Hilbert space $H^1(\mathbb{Z}^N)$, its continuous linear equivalence with $\ell^2(\mathbb{Z}^N)$, and density of finitely supported functions.

**Literature-linked results**

- *theorem, close match* — Sequence norm monotonicity, discrete Laplacian symmetry/positivity, Hilbert space inner-product axioms, and LatticeH1 &lt;-> ell^2 equivalence. (121 declarations; Soardi 1994; Hua & Li 2021; Jorgensen & Pearse 2013)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Jorgensen & Pearse 2013](https://doi.org/10.1007/s11856-012-0165-2), *A discrete Gauss-Green identity for unbounded Laplace operators, and the transience of random walks*


### Density of Finitely Supported Functions Modulo Constants in $D^{1,2}(\mathbb{Z}^2)$

`PaperLib.Analysis.LatticeSobolev.Density2D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Density2D.lean) · 5 public theorems · 6 definitions · 1,051 lines

Flags: 1 formalization caveat

This module establishes density of finitely supported functions modulo constants in $D^{1,2}(\mathbb{Z}^2)$ using a logarithmic radial cutoff and dyadic shell Poincaré chaining.

**Main declarations**

- **Logarithmic radial cutoff on $\mathbb{Z}^2$**: `DiscreteBox.logCutoff`, `DiscreteBox.logCutoff_nonneg`, `DiscreteBox.logCutoff_le_one`, `DiscreteBox.logCutoff_eq_one_of_le`, `DiscreteBox.logCutoff_eq_zero_of_ge`.
- **Density in $D^{1,2}(\mathbb{Z}^2)$**: `DiscreteBox.exists_finSupport_tendsto_latticeGradNorm_two`.

**Literature-linked results**

- *theorem, close match* — Logarithmic cutoff bounds and approximation of D^{1,2}(Z^2) states by finitely supported functions modulo additive constants. (5 declarations; Brezis 2010; Hua & Li 2021)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*


### Whole-Lattice Discrete Sobolev, Gagliardo–Nirenberg, and Test-Profile Scaling on `ℤ^N`

`PaperLib.Analysis.LatticeSobolev.GagliardoNirenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/GagliardoNirenberg.lean) · 60 public theorems · 9 definitions · 1,335 lines

Flags: 4 formalization caveats

This module extends the finite-support discrete Sobolev (`N ≥ 3`) and `L²`-critical Gagliardo–Nirenberg (`N ≥ 1`) inequalities from `LoomisWhitney.lean` to the full spaces `Memℓp u 2` and `LatticeH1 N`, constructs mass-normalized flat cube and discrete pyramid test sequences in `LatticeH1 N`, and establishes hypothesis-sharpness counterexamples.

**Main declarations**

- `LatticeSobolev.continuous_dirichletEnergy_latticeH1`, `LatticeSobolev.continuous_dirichletEnergy_lp2`: continuity of `dirichletEnergy` on `LatticeH1 N` and `lp (fun _ : Fin N → ℤ ↦ ℝ) 2`.
- `LatticeSobolev.summable_rpow_sobolev`, `LatticeSobolev.tsum_rpow_sobolev_le_dirichletEnergy`, `LatticeSobolev.rpow_tsum_rpow_sobolev_le_dirichletEnergy`, `LatticeSobolev.memℓp_sobolev_of_memℓp_two`, `LatticeSobolev.norm_lp_sobolev_sq_le_dirichletEnergy`, `LatticeSobolev.LatticeH1.summable_rpow_sobolev`, `LatticeSobolev.LatticeH1.tsum_rpow_sobolev_le`, `LatticeSobolev.LatticeH1.norm_lp_sobolev_sq_le`: whole-lattice spatial (`3 ≤ N`) discrete Sobolev `H¹(ℤ^N) → ℓ^{2N/(N-2)}(ℤ^N)` inequality in both power-sum and squared-norm forms with explicit constant `sobolevSqConst N`.
- `LatticeSobolev.summable_rpow_critical`, `LatticeSobolev.tsum_rpow_critical_le_dirichletEnergy`, `LatticeSobolev.tsum_rpow_six_le_dirichletEnergy`, `LatticeSobolev.two_le_ofReal_critical`, `LatticeSobolev.LatticeH1.summable_rpow_critical`, `LatticeSobolev.LatticeH1.tsum_rpow_critical_le`, `LatticeSobolev.LatticeH1.norm_lp_critical_rpow_le`: whole-lattice `L²`-critical discrete Gagliardo–Nirenberg inequality across all dimensions `1 ≤ N` on `Memℓp u 2` and `LatticeH1 N` in series and `lp`-norm forms.
- `LatticeSobolev.normalizedCube`, `LatticeSobolev.LatticeH1.normalizedCube`, `LatticeSobolev.LatticeH1.finite_support_normalizedCube`, `LatticeSobolev.LatticeH1.norm_lp2_normalizedCube_sq`, `LatticeSobolev.LatticeH1.abs_normalizedCube_le`, `LatticeSobolev.LatticeH1.dirichletEnergy_normalizedCube`: mass-normalized flat cube test profiles on `{0, ..., k - 1}^N` with exact `ℓ²` mass `m` and exact Dirichlet energy `2 * N * m / k`.
- `LatticeSobolev.pyramidRaw`, `LatticeSobolev.normalizedPyramid`, `LatticeSobolev.LatticeH1.normalizedPyramid`, `LatticeSobolev.exists_normalizedPyramid_bounds`: mass-normalized discrete pyramid (tent) test profiles witnessing the `L²`-critical `k⁻²` scaling of both `dirichletEnergy` and the `ℓ^{2 + 4/N}` power sum while `‖u_k‖_{ℓ^∞} → 0`.
- `LatticeSobolev.not_summable_rpow_critical_const_one`, `LatticeSobolev.not_exists_tsum_sq_le_mul_dirichletEnergy`: sharpness of the `Memℓp u 2` hypothesis on the constant function `1` and nonexistence of a homogeneous `ℓ²` Poincaré inequality on `ℤ^N`.

**Literature-linked results**

- *theorem, close match* — Extensions of discrete Sobolev and Gagliardo-Nirenberg bounds to ell^2 and H1(Z^N) plus non-existence of homogeneous l2 Poincare bounds. (60 declarations; Coulhon & Saloff-Coste 1993; Hua & Li 2021; Coudière, Gallouët & Herbin 2001)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Coudière, Gallouët & Herbin 2001](https://doi.org/10.1051/m2an:2001135), *Discrete Sobolev inequalities and Lp error estimates for finite volume solutions of convection diffusion equations*


### Discrete Green's Identities, Vertex Boundaries, and Dirichlet Energy on $\mathbb{Z}^d$

`PaperLib.Analysis.LatticeSobolev.Green` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Green.lean) · 68 public theorems · 7 definitions · 974 lines

This module develops the finite-domain and global discrete Green's identities, vertex boundary geometry, null extension, bilinear Dirichlet form, Dirichlet energy, and outer normal derivative on the $d$-dimensional integer lattice $\mathbb{Z}^d$ (`Fin d → ℤ`), building directly on the lattice difference operators in `PaperLib.DiscreteBox` (`PaperLib.Analysis.Sobolev.BoxBoundaryPoincare.Defs`) and the nearest-neighbor lattice graph `SimpleGraph.intLatticeGraph` (`PaperLib.Combinatorics.Grid.IntLattice`).

**Main declarations**

- Bridge lemmas between `DiscreteBox.IsLatticeEdge`, `DiscreteBox.discreteLaplacian`, `Combinatorics.Grid.intL1Dist`, and `SimpleGraph.intLatticeGraph` / `SimpleGraph.intLatticeNeighbors`: `DiscreteBox.isLatticeEdge_iff_intLatticeGraph_adj`, `DiscreteBox.isLatticeEdge_iff_intL1Dist_eq_one`, `DiscreteBox.discreteLaplacian_eq_sum_intLatticeNeighbors`, `DiscreteBox.discreteLaplacian_eq_sum_neighbors_sub`.
- Vertex boundary, closure, inner boundary, and null extension for finite lattice domains `Ω : Finset (Fin d → ℤ)`: `DiscreteBox.latticeVertexBoundary`, `DiscreteBox.latticeClosure`, `DiscreteBox.latticeInnerBoundary`, `DiscreteBox.latticeNullExt`, and `DiscreteBox.latticeInnerBoundary_nonempty_of_nonempty`.
- Discrete Dirichlet bilinear form, Dirichlet energy, and outer normal derivative: `DiscreteBox.latticeDirichletForm`, `DiscreteBox.latticeDirichletEnergy`, `DiscreteBox.latticeNormalDeriv`, `DiscreteBox.abs_latticeDirichletForm_le`, `DiscreteBox.latticeDirichletEnergy_sub_dirichletForm_ge`, `DiscreteBox.latticeDirichletEnergy_le_four_mul_dim_mul_sum_sq`, `DiscreteBox.sum_abs_latticeInnerBoundary_le_sum_normalDeriv`.
- Finite-domain and global discrete Green's identities and divergence theorem: `DiscreteBox.latticeDirichletForm_eq_neg_sum_laplacian_add_boundary`, `DiscreteBox.latticeDirichletForm_eq_neg_sum_laplacian_of_zero_boundary`, `DiscreteBox.sum_discreteLaplacian_eq_sum_normalDeriv`, `DiscreteBox.tsum_edgeDiff_mul_eq_neg_tsum_laplacian_of_finite_support`.
- Concrete witnesses on $\mathbb{Z}^2$ at $\Omega = \{0\}$: `DiscreteBox.witness_latticeVertexBoundary_singleton_zero`, `DiscreteBox.witness_latticeDirichletEnergy_singleton_zero`, `DiscreteBox.witness_latticeGreen_singleton_zero`.

**Literature-linked results**

- *theorem, close match* — Finite-domain and global discrete Green's identities, integration by parts, and Dirichlet energy conservation. (68 declarations; Woess 2000; Jorgensen & Pearse 2013; Nica 2018)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Jorgensen & Pearse 2013](https://doi.org/10.1007/s11856-012-0165-2), *A discrete Gauss-Green identity for unbounded Laplace operators, and the transience of random walks*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*


### Vertex Isoperimetry, Discrete $\ell^p$/$D^{1,p}$ Norms, and Discrete GNS on $\mathbb{Z}^d$

`PaperLib.Analysis.LatticeSobolev.Inequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Inequalities.lean) · 24 public theorems · 3 definitions · 1,253 lines

Flags: 2 formalization caveats

This module develops vertex isoperimetry, discrete $\ell^p$ and $D^{1,p}$ norms, Porretta's discrete Gagliardo–Nirenberg–Sobolev inequality, its $p = \gamma = 2$ and finite-domain $\ell^4$ Dirichlet-energy consequences, the critical discrete Sobolev inequality, and exponential-decay $\ell^p$ membership on the $d$-dimensional integer lattice $\mathbb{Z}^d$ (`Fin d → ℤ`).

**Main declarations**

- **Discrete vertex isoperimetry** (`d ≥ 2`, with `d = 1` sharpness): `DiscreteBox.card_latticeVertexBoundary_ge_rpow`, `DiscreteBox.exists_isoperimetric_const`, `DiscreteBox.witness_isoperimetric_dim_one`.
- **Discrete $\ell^p$ norms, $\ell^p$ monotonicity, and $D^{1,p}$ seminorm**: `DiscreteBox.latticeLpNorm`, `DiscreteBox.latticeLpNorm_eq_lp_norm`, `DiscreteBox.latticeLpNorm_latticeNullExt`, `DiscreteBox.memℓp_of_le_of_memℓp`, `DiscreteBox.latticeLpNorm_le_of_le`, `DiscreteBox.latticeGradNorm`, `DiscreteBox.summable_grad_rpow_of_memℓp`, `DiscreteBox.latticeGradNorm_le_mul_latticeLpNorm`, `DiscreteBox.latticeGradNorm_two_latticeNullExt_sq`.
- **Porretta's discrete Gagliardo–Nirenberg–Sobolev inequality and consequences**: `DiscreteBox.lattice_gagliardoNirenbergSobolev`, `DiscreteBox.lattice_gagliardoNirenbergSobolev_two`, `DiscreteBox.sum_pow_four_le_dirichletEnergy_mul_sum_sq`, `DiscreteBox.lattice_sobolev_critical`.
- **Exponential decay implies $\ell^p$ membership**: `DiscreteBox.summable_exp_neg_mul_intL1Norm`, `DiscreteBox.memℓp_of_exp_decay`.

**Literature-linked results**

- *theorem, close match* — Vertex isoperimetric lower bounds, discrete Gagliardo-Nirenberg-Sobolev inequalities, critical Sobolev bounds, and decay corollaries. (24 declarations; Coulhon & Saloff-Coste 1993; Wang & Wang 1977; Bobkov & Götze 1999)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*; [Wang & Wang 1977](https://doi.org/10.1137/0132073), *Discrete Isoperimetric Problems*; [Bobkov & Götze 1999](https://doi.org/10.1007/s004400050225), *Discrete isoperimetric and Poincaré-type inequalities*


### One-Dimensional Discrete Schwarz Rearrangement on `ℤ`

`PaperLib.Analysis.LatticeSobolev.LineRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/LineRearrangement.lean) · 72 public theorems · 12 definitions · 1,439 lines

Flags: 1 formalization caveat

Complete one-dimensional discrete Schwarz rearrangement theory on the integer lattice `ℤ`, organized around the canonical spiral bijection `0, 1, -1, 2, -2, ...` (`LatticeSobolev.spiralEquiv`). Initial segments of the spiral order are contiguous intervals `Finset.Icc`, which maximize pairwise intersections and nearest-neighbor incidences among nested finite subsets of `ℤ`. Passing through the superlevel layer-cake representation yields discrete equimeasurability, positive-support value-preserving bijections, Cavalieri summation and `ℓ^p` norm preservation, the one-dimensional discrete Hardy–Littlewood rearrangement inequality, `ℓ²` nonexpansiveness, and the one-dimensional discrete Pólya–Szegő Dirichlet-energy inequality.

**Main declarations**

- `LatticeSobolev.spiralOfNat`, `LatticeSobolev.spiralRank`, `LatticeSobolev.spiralEquiv`, `LatticeSobolev.two_mul_add_one_le_spiralEquiv_symm`: canonical spiral bijection `ℕ ≃ ℤ` enumerating `0, 1, -1, 2, -2, ...` and radial rank lower bound.
- `LatticeSobolev.spiralInitialFinset`, `LatticeSobolev.spiralInitialFinset_eq_Icc`: initial segments of the spiral order and contiguous-interval identity.
- `LatticeSobolev.card_inter_le_spiralInitialFinset`, `LatticeSobolev.adjPairCount`, `LatticeSobolev.adjPairCount_comm`, `LatticeSobolev.adjPairCount_le_spiralInitialFinset`: finite-set intersection and nested nearest-neighbor edge rearrangement inequalities on `ℤ`.
- `LatticeSobolev.IsLineVanishingAtInfty`, `LatticeSobolev.IsLineAdmissible`, `LatticeSobolev.IsLineAdmissible.exists_upper_bound`, `LatticeSobolev.IsLineAdmissible.bddAbove_range`, `Memℓp.isLineVanishingAtInfty`: admissibility and vanishing-at-infinity predicates on `ℤ → ℝ`.
- `LatticeSobolev.lineSchwarzRearr`, `LatticeSobolev.lt_lineSchwarzRearr_iff`, `LatticeSobolev.encard_lt_lineSchwarzRearr`, `LatticeSobolev.IsLineAdmissible.lineSchwarzRearr`, `LatticeSobolev.lineSchwarzRearr_antitone_spiral`, `LatticeSobolev.lineSchwarzRearr_mono`, `LatticeSobolev.IsLineSchwarzSymmetric`, `LatticeSobolev.isLineSchwarzSymmetric_iff`, `LatticeSobolev.isLineSchwarzSymmetric_lineSchwarzRearr`, `LatticeSobolev.lineSchwarzRearr_idem`: one-dimensional discrete Schwarz rearrangement, superlevel equimeasurability, monotonicity, characterization of Schwarz-symmetric profiles, and idempotence.
- `LatticeSobolev.encard_eq_lineSchwarzRearr`, `LatticeSobolev.exists_posSupport_equiv_lineSchwarzRearr`, `LatticeSobolev.tsum_ennreal_comp_lineSchwarzRearr`, `LatticeSobolev.summable_comp_lineSchwarzRearr_iff`, `LatticeSobolev.tsum_comp_lineSchwarzRearr`, `LatticeSobolev.memℓp_lineSchwarzRearr_iff`, `LatticeSobolev.norm_lp_lineSchwarzRearr_eq`: positive-level equimeasurability, value-preserving positive-support bijection, Cavalieri identities, and `ℓ^p` norm preservation.
- `LatticeSobolev.tsum_ofReal_mul_le_tsum_lineSchwarzRearr_mul`, `LatticeSobolev.tsum_ofReal_mul_ofReal_le_tsum_lineSchwarzRearr_mul`, `LatticeSobolev.tsum_mul_le_tsum_lineSchwarzRearr_mul`, `LatticeSobolev.tsum_sq_sub_lineSchwarzRearr_le`, `LatticeSobolev.tsum_sq_diff_lineSchwarzRearr_le`, `LatticeSobolev.tsum_sq_diff_lineSchwarzRearr_pairIndicator_lt`: extended-nonnegative and `ℓ²` one-dimensional discrete Hardy–Littlewood inequalities, `ℓ²` contraction, discrete Pólya–Szegő Dirichlet-energy inequality, and strict inequality benchmark (`2 < 4`) on the indicator of `{0, 2}`.

**Literature-linked results**

- *theorem, close match* — Equimeasurability, rearrangement non-expansivity, Hardy-Littlewood product, and discrete Polya-Szego Dirichlet contraction on Z. (72 declarations; Wang & Wang 1977; Burchard 1996; Van Schaftingen 2009)

**Sources**: [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Wang & Wang 1977](https://doi.org/10.1137/0132073), *Discrete Isoperimetric Problems*; [Burchard 1996](https://doi.org/10.2307/2118534), *Cases of Equality in the Riesz Rearrangement Inequality*; [Van Schaftingen 2009](https://doi.org/10.1007/s00013-009-0018-3), *Explicit approximation of the symmetric rearrangement by polarizations*


### Translated Cube Poincaré, 2D Logarithmic Discrete Sobolev Inequality, and Sharpness Witnesses

`PaperLib.Analysis.LatticeSobolev.Logarithmic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Logarithmic.lean) · 30 public theorems · 5 definitions · 1,033 lines

Flags: 1 formalization caveat

This module develops shifted discrete cube Poincaré inequalities, arithmetic cube-mean comparisons, the two-dimensional logarithmic discrete Sobolev inequality on $\mathbb{Z}^2$, and dimension-optimality and unboundedness witnesses in dimensions $d = 1$ and $d = 2$.

**Main declarations**

- **Translated cubes and arithmetic means**: `DiscreteBox.translatedBox`, `DiscreteBox.translatedBoxEdges`, `DiscreteBox.boxMean`, `DiscreteBox.translatedBox_poincare_mean`, `DiscreteBox.abs_boxMean_sub_le_of_subset`.
- **Two-dimensional logarithmic Sobolev inequality**: `DiscreteBox.lattice_logarithmic_ineq_two`, `DiscreteBox.lattice_logarithmic_ineq_two_origin`, `DiscreteBox.lattice_logarithmic_ineq_two_euclidean`, `DiscreteBox.lattice_logarithmic_ineq_two_fin`.
- **Sharpness and unboundedness witnesses (`d = 1, 2`)**: `DiscreteBox.rampWitness1D`, `DiscreteBox.witness_logarithmic_dim_one`, `DiscreteBox.not_exists_logarithmic_ineq_dim_one`, `DiscreteBox.logBump2D`, `DiscreteBox.witness_logarithmic_dim_two_unbounded`, `DiscreteBox.not_exists_uniform_sobolev_dim_two`.

**Literature-linked results**

- *theorem, close match* — Cube-mean Poincare inequalities, 2D logarithmic discrete Sobolev inequality, and failure of Sobolev embeddings in d = 1, 2. (30 declarations; Coulhon & Saloff-Coste 1993; Bobkov & Götze 1999; Nagai, Kametaka, Yamagishi et al. 2008)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Bobkov & Götze 1999](https://doi.org/10.1007/s004400050225), *Discrete isoperimetric and Poincaré-type inequalities*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*; [Nagai, Kametaka, Yamagishi et al. 2008](https://doi.org/10.1619/fesi.51.307), *Discrete Bernoulli Polynomials and the Best Constant of the Discrete Sobolev Inequality*


### Discrete Loomis–Whitney, Gagliardo, Sobolev, and Nirenberg Inequalities on `ℤ^N`

`PaperLib.Analysis.LatticeSobolev.LoomisWhitney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/LoomisWhitney.lean) · 35 public theorems · 5 definitions · 1,400 lines

Flags: 2 formalization caveats

This module develops the discrete Loomis–Whitney inequality (both on finite boxes and on the whole lattice `Fin (d + 2) → ℤ`), the whole-lattice discrete `ℓ¹`-Sobolev (Gagliardo) inequality with sharp constants `1 / 2` and `1 / (2 * N)`, and the finite-support discrete Sobolev and Gagliardo–Nirenberg inequalities across dimensions `N ≥ 1` on `Fin N → ℤ`.

**Main declarations**

- `LatticeSobolev.sum_prod_removeNth_rpow_le`, `LatticeSobolev.summable_prod_removeNth_rpow`, `LatticeSobolev.tsum_prod_removeNth_rpow_le`, `LatticeSobolev.summable_prod_removeNth`, `LatticeSobolev.tsum_prod_removeNth_le`: finite-box and whole-lattice discrete Loomis–Whitney inequalities in `ℓ¹` and `ℓ^{d+1}` forms.
- `LatticeSobolev.two_mul_abs_le_tsum_abs_sub_update`, `LatticeSobolev.abs_le_tsum_abs_sub_update`: sharp two-sided (`2 * |w x| ≤ ...`) and one-sided one-dimensional discrete telescoping bounds along coordinate fibers.
- `LatticeSobolev.summable_abs_sub_coord_of_memℓp_one`, `LatticeSobolev.summable_rpow_gagliardo`, `LatticeSobolev.memℓp_gagliardo_of_memℓp_one`, `LatticeSobolev.tsum_rpow_gagliardo_le_prod`, `LatticeSobolev.tsum_rpow_gagliardo_le_sum`, `LatticeSobolev.norm_lp_gagliardo_le`, `LatticeSobolev.tsum_rpow_le_prod_tsum_abs_sub`, `LatticeSobolev.tsum_rpow_le_sum_tsum_abs_sub`: whole-lattice and finite-support discrete `ℓ¹`-Sobolev inequalities (`2 ≤ N`) with sharp constants `1 / 2` and `1 / (2 * N)`.
- `LatticeSobolev.tsum_rpow_six_le_of_finiteSupport`, `LatticeSobolev.tsum_rpow_four_le_of_finiteSupport`: one-dimensional (`N = 1`, constant `1`) and planar (`N = 2`, constant `1 / 2`) discrete Gagliardo–Nirenberg inequalities on finitely supported functions.
- `LatticeSobolev.sobolevSqConst`, `LatticeSobolev.discreteSobolevConst`, `LatticeSobolev.rpow_tsum_rpow_sobolev_le_of_finiteSupport`, `LatticeSobolev.tsum_rpow_sobolev_le_of_finiteSupport`: spatial (`3 ≤ N`) discrete Sobolev inequalities in squared-norm and power-sum forms with explicit constants.
- `LatticeSobolev.discreteGNConst`, `LatticeSobolev.discreteGNConst_one`, `LatticeSobolev.discreteGNConst_two`, `LatticeSobolev.discreteGNConst_of_three_le`, `LatticeSobolev.discreteGNConst_three`, `LatticeSobolev.discreteGNConst_pos`, `LatticeSobolev.tsum_rpow_critical_le_of_finiteSupport`: unified `L²`-critical discrete Gagliardo–Nirenberg inequality across all `1 ≤ N`.
- `LatticeSobolev.tsum_rpow_single_zero`, `LatticeSobolev.tsum_sq_sub_single_zero`, `LatticeSobolev.one_le_two_mul_nat_mul_discreteGNConst`: exact evaluations and benchmark specialization on the unit lattice impulse `Pi.single 0 1` (`1 ≤ N`).

**Literature-linked results**

- *theorem, close match* — Finite-box and whole-lattice Loomis-Whitney bounds, sharp l1 Sobolev (1/2N), N >= 3 Sobolev, and critical Gagliardo-Nirenberg bounds. (35 declarations; Loomis & Whitney 1949; Bennett, Carbery & Wright 2005; Coulhon & Saloff-Coste 1993)

**Sources**: [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Loomis & Whitney 1949](https://doi.org/10.1090/s0002-9904-1949-09320-5), *An inequality related to the isoperimetric inequality*; [Bennett, Carbery & Wright 2005](https://doi.org/10.4310/mrl.2005.v12.n4.a1), *A non-linear generalisation of the Loomis-Whitney inequality and applications*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*


### Discrete Maximum Principles and Screened Poisson Solvers on $\mathbb{Z}^d$

`PaperLib.Analysis.LatticeSobolev.MaxPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/MaxPrinciple.lean) · 26 public theorems · 7 definitions · 715 lines

This module develops discrete maximum principles and unique screened Poisson solvers for the elliptic operators $\Delta - f$ ($f > 0$) and $\Delta - K$ ($K > 0$) on the $d$-dimensional integer lattice $\mathbb{Z}^d$ (`Fin d → ℤ`), building on the vertex boundary geometry and discrete Laplacian API in `PaperLib.Analysis.LatticeSobolev.Green`.

**Main declarations**

- **Finite-domain maximum principle**: `DiscreteBox.lattice_maxPrinciple_fin`, `DiscreteBox.lattice_maxPrinciple_fin_eq_zero`.
- **General subset, exterior, and whole-space maximum principles**: `DiscreteBox.lattice_maxPrinciple_subset`, `DiscreteBox.lattice_maxPrinciple_univ`, `DiscreteBox.tendsto_cofinite_zero_of_memℓp`, `DiscreteBox.tendsto_zero_of_memℓp`, `DiscreteBox.lattice_maxPrinciple_memℓp_two`, `DiscreteBox.lattice_maxPrinciple_exterior`.
- **Finite-domain screened Poisson solver**: `DiscreteBox.existsUnique_screenedPoisson_fin`, `DiscreteBox.screenedPoissonFin`, `DiscreteBox.screenedPoissonFin_eq_on`, `DiscreteBox.screenedPoissonFin_eq_zero_of_notMem`, `DiscreteBox.screenedPoissonFin_eq_zero_on_boundary`, `DiscreteBox.screenedPoissonFin_unique`, `DiscreteBox.screenedPoissonFin_le_zero_of_nonneg`, `DiscreteBox.screenedPoissonFin_nonneg_of_nonpos`.
- **Whole-space $\ell^2(\mathbb{Z}^d)$ screened Poisson solver**: `DiscreteBox.existsUnique_screenedPoisson_l2`, `DiscreteBox.screenedPoissonL2_unique_of_tendsto_zero`, `DiscreteBox.screenedPoissonL2`, `DiscreteBox.screenedPoissonL2_memℓp`, `DiscreteBox.screenedPoissonL2_eq`, `DiscreteBox.screenedPoissonL2_tendsto_zero`, `DiscreteBox.screenedPoissonL2_unique`, `DiscreteBox.screenedPoissonL2_le_zero_of_nonneg`, `DiscreteBox.screenedPoissonL2_nonneg_of_nonpos`.
- **Concrete witness**: `DiscreteBox.witness_screenedPoissonFin_singleton_zero`.

**Literature-linked results**

- *theorem, close match* — Finite/infinite-lattice maximum principles, exterior decay, existence/uniqueness of screened Poisson solutions, and comparison. (26 declarations; Ciarlet 1970; Huang 2011; Grigor'yan 2018)

**Sources**: [Soardi 1994](https://doi.org/10.1007/bfb0073995), *Potential Theory on Infinite Networks*; [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Ciarlet 1970](https://doi.org/10.1007/bf01844166), *Discrete maximum principle for finite-difference operators*; [Huang 2011](https://doi.org/10.1016/j.jmaa.2011.02.009), *Stochastic incompleteness for graphs and weak Omori–Yau maximum principle*


### Iterated Discrete Schwarz Rearrangement on `ℤ^N`

`PaperLib.Analysis.LatticeSobolev.Rearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/Rearrangement.lean) · 89 public theorems · 11 definitions · 1,464 lines

This module develops the multi-dimensional iterated discrete Schwarz rearrangement theory on the integer lattice `Fin N → ℤ` by applying the one-dimensional spiral rearrangement `LatticeSobolev.lineSchwarzRearr` successively along the `N` coordinate axes (`LatticeSobolev.coordSchwarzRearr` and `LatticeSobolev.discreteSchwarzRearr`):

1. **Admissibility and vanishing at infinity on `Fin N → ℤ`** (`LatticeSobolev.IsLatticeVanishingAtInfty`, `LatticeSobolev.IsLatticeAdmissible`, `Memℓp.isLatticeVanishingAtInfty`), uniform upper bounds, and one-dimensional coordinate-slice inheritance.
2. **Coordinate Steiner rearrangement and iterated discrete Schwarz rearrangement** (`LatticeSobolev.coordSchwarzRearr`, `LatticeSobolev.discreteSchwarzRearr`), fiberwise and multi-dimensional value-preserving positive-support bijections, superlevel and positive-level equimeasurability, Cavalieri summation identities, and `ℓ^p` norm preservation for all `0 < p ≤ ∞`.
3. **Schwarz symmetry, coordinate spiral monotonicity, idempotence, and radial tail decay** (`LatticeSobolev.IsDiscreteSchwarzSymmetric`, `LatticeSobolev.isDiscreteSchwarzSymmetric_iff`, `LatticeSobolev.isDiscreteSchwarzSymmetric_discreteSchwarzRearr`, `LatticeSobolev.discreteSchwarzRearr_idem`, `LatticeSobolev.IsDiscreteSchwarzSymmetric.apply_le_zero`, `LatticeSobolev.latticeSupNorm`, and pointwise `ℓ^p` coordinate and sup-norm decay bounds).
4. **Closure under pointwise convergence and sharpness counterexample** (`LatticeSobolev.isDiscreteSchwarzSymmetric_of_tendsto`, `LatticeSobolev.isDiscreteSchwarzSymmetric_of_tendsto_of_memℓp`, Fatou `ℓ^p` norm lower semicontinuity, and `LatticeSobolev.cubeIndicator` witnessing sharpness of vanishing at infinity when `1 ≤ N`).
5. **Compact embedding `𝒮^p(ℤ^N) ↪ ℓ^q(ℤ^N)`** for `1 ≤ p < q < ∞` (and `0 < p < q < ∞` in norm form) via Tychonoff sequential compactness on countable products and uniform coordinate tail decay outside finite boxes `[-K, K]^N`.
6. **Multi-dimensional discrete Pólya–Szegő inequality** (`LatticeSobolev.dirichletEnergy_coordSchwarzRearr_le`, `LatticeSobolev.dirichletEnergy_discreteSchwarzRearr_le`, and the bundled `LatticeSobolev.LatticeH1` operator `LatticeSobolev.LatticeH1.discreteSchwarzRearr` contracting Dirichlet energy and `H¹` norm).

**Main declarations**

- `LatticeSobolev.IsLatticeVanishingAtInfty`, `LatticeSobolev.IsLatticeAdmissible`, `Memℓp.isLatticeVanishingAtInfty`, `Memℓp.isLatticeAdmissible_of_nonneg`, `Memℓp.isLatticeAdmissible_abs`: vanishing at infinity and rearrangement admissibility.
- `LatticeSobolev.coordSchwarzRearr`, `LatticeSobolev.discreteSchwarzRearr`, `LatticeSobolev.exists_posSupport_equiv_coordSchwarzRearr`, `LatticeSobolev.exists_posSupport_equiv_discreteSchwarzRearr`: coordinate Steiner symmetrization, iterated Schwarz rearrangement, and value-preserving positive-support bijections.
- `LatticeSobolev.encard_lt_discreteSchwarzRearr`, `LatticeSobolev.encard_eq_discreteSchwarzRearr`, `LatticeSobolev.tsum_ennreal_comp_discreteSchwarzRearr`, `LatticeSobolev.summable_comp_discreteSchwarzRearr_iff`, `LatticeSobolev.tsum_comp_discreteSchwarzRearr`, `LatticeSobolev.memℓp_discreteSchwarzRearr_iff`, `LatticeSobolev.norm_lp_discreteSchwarzRearr_eq`: multi-dimensional Cavalieri identities and `ℓ^p` norm preservation.
- `LatticeSobolev.IsDiscreteSchwarzSymmetric`, `LatticeSobolev.isDiscreteSchwarzSymmetric_iff`, `LatticeSobolev.isDiscreteSchwarzSymmetric_discreteSchwarzRearr`, `LatticeSobolev.discreteSchwarzRearr_idem`, `LatticeSobolev.IsDiscreteSchwarzSymmetric.apply_le_zero`, `LatticeSobolev.latticeSupNorm`, `LatticeSobolev.IsDiscreteSchwarzSymmetric.apply_le_of_lt_natAbs`, `LatticeSobolev.IsDiscreteSchwarzSymmetric.apply_le_of_ne_zero`: coordinate-monotonicity characterization, single-pass idempotence, and uniform radial decay bounds.
- `LatticeSobolev.isDiscreteSchwarzSymmetric_of_tendsto`, `LatticeSobolev.isDiscreteSchwarzSymmetric_of_tendsto_of_memℓp`, `LatticeSobolev.memℓp_and_norm_le_liminf_of_tendsto`, `LatticeSobolev.cubeIndicator`, `LatticeSobolev.isDiscreteSchwarzSymmetric_cubeIndicator`, `LatticeSobolev.tendsto_cubeIndicator`, `LatticeSobolev.not_isDiscreteSchwarzSymmetric_const_one`: pointwise closure and sharpness witness.
- `LatticeSobolev.exists_subseq_tendsto_lp_of_isDiscreteSchwarzSymmetric`, `LatticeSobolev.exists_subseq_norm_tendsto_zero_of_isDiscreteSchwarzSymmetric`: compact embedding `𝒮^p(ℤ^N) ↪ ℓ^q(ℤ^N)` for `p < q < ∞`.
- `LatticeSobolev.dirichletEnergy_coordSchwarzRearr_le`, `LatticeSobolev.dirichletEnergy_discreteSchwarzRearr_le`, `LatticeSobolev.LatticeH1.discreteSchwarzRearr`, `LatticeSobolev.LatticeH1.norm_lp2_discreteSchwarzRearr_eq`, `LatticeSobolev.LatticeH1.dirichletEnergy_discreteSchwarzRearr_le`, `LatticeSobolev.LatticeH1.norm_discreteSchwarzRearr_le`: multi-dimensional discrete Pólya–Szegő inequality and bundled `H¹(ℤ^N)` contraction.

**Literature-linked results**

- *theorem, close match* — Equimeasurability preservation, Lp conservation, Steiner/Polya-Szego Dirichlet energy decrease, and H1 contraction on Z^N. (89 declarations; Lieb & Loss 2001; Burchard 1997; Burchard 1996)

**Sources**: [Kawohl 1985](https://doi.org/10.1007/bfb0075060), *Rearrangements and Convexity of Level Sets in PDE*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Lieb & Loss 2001](https://doi.org/10.1090/gsm/014), *Analysis*; [Burchard 1997](https://doi.org/10.1007/s000390050027), *Steiner Symmetrization is Continuous in W 1, p*; [Burchard 1996](https://doi.org/10.2307/2118534), *Cases of Equality in the Riesz Rearrangement Inequality*


### Shifted Critical Discrete Sobolev Inequality and $D^{1,p}$ Density for $1 < p < d$

`PaperLib.Analysis.LatticeSobolev.ShiftedCritical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LatticeSobolev/ShiftedCritical.lean) · 12 public theorems · 1 definitions · 990 lines

Flags: 1 formalization caveat

This module develops the shifted critical discrete Sobolev inequality on $\mathbb{Z}^d$ for $1 < p < d$ (including the $d = 3, p = 2, p^* = 6$ specialization) and the density of finitely supported functions modulo constants in $D^{1,p}(\mathbb{Z}^d)$ ($1 < p < d$).

**Main declarations**

- **Radial cutoffs and shifted critical Sobolev inequality (`1 < p < d`)**: `DiscreteBox.boxCutoff`, `DiscreteBox.lattice_sobolev_critical_shift`, `DiscreteBox.lattice_sobolev_six_shift`, `DiscreteBox.lattice_sobolev_six_shift_fin`.
- **Density of finite-support functions modulo constants (`1 < p < d`)**: `DiscreteBox.tendsto_boxCutoff_latticeGradNorm_of_memℓp`, `DiscreteBox.tendsto_cutoff_latticeGradNorm`.

**Literature-linked results**

- *theorem, close match* — Cutoff gradient bounds, shifted critical exponent Sobolev inequalities, and density of compactly supported functions modulo constants. (12 declarations; Maz'ya 2011; Hua & Li 2021; Coudière, Gallouët & Herbin 2001)

**Sources**: [Leoni 2017](https://doi.org/10.1090/gsm/181), *A First Course in Sobolev Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Ziemer 1989](https://doi.org/10.1007/978-1-4612-1015-3), *Weakly Differentiable Functions*; [Hua & Li 2021](https://doi.org/10.1016/j.jde.2021.10.016), *The existence of extremal functions for discrete Sobolev inequalities on lattice graphs*; [Coudière, Gallouët & Herbin 2001](https://doi.org/10.1051/m2an:2001135), *Discrete Sobolev inequalities and Lp error estimates for finite volume solutions of convection diffusion equations*


