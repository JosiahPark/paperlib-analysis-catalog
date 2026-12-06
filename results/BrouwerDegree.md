# Brouwer Degree

Area `PaperLib.Analysis.BrouwerDegree` of DeepMind's PaperLib: 9 modules, 154 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcuteAngle` | 6 | Acute-Angle Brouwer Degree One and Zero-Existence Criterion |
| `Basic` | 39 | Euclidean Brouwer Degree on Open Domains of Finite-Dimensional Real Normed Spaces |
| `Borsuk` | 2 | Borsuk's Odd-Degree Theorem |
| `BorsukExt` | 22 | Borsuk's Odd-Mapping Theorem for the Euclidean Brouwer Degree |
| `CriticalGroup` | 55 | Singular-Homology Critical Groups and Isolated Local Minima |
| `GradientIndex` | 20 | Amann's Isolated-Local-Minimum Gradient Degree Theorem and Riesz-Pairing Generalization |
| `Prod` | 1 | Product-with-Identity Stabilization for Brouwer Degree |
| `Product` | 5 | Product Formula, Smooth Approximation, and Leray--Schauder Continuation for Brouwer Degree |
| `Sphere` | 4 | Sphere Mapping Degree and Radial Extension Formula for Brouwer Degree |

### Acute-Angle Brouwer Degree One and Zero-Existence Criterion

`PaperLib.Analysis.BrouwerDegree.AcuteAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/AcuteAngle.lean) · 6 public theorems · 1 definitions · 225 lines

Let $E$ be a finite-dimensional real inner product space and let $\Omega \subseteq E$ be an open bounded subset containing $0$. If $f : E \to E$ is continuous on $\overline{\Omega}$ and satisfies the strict outward acute-angle boundary condition $$ 0 &lt; \langle x, f(x) \rangle_{\mathbb{R}} \qquad \text{for all } x \in \partial\Omega, $$ then the affine homotopy $H(t, x) = (1 - t) x + t f(x)$ has strictly positive inner product with $x$ on $[0, 1] \times \partial\Omega$, hence avoids $0$ on $\partial\Omega$. By Poincaré--Bohl segment homotopy invariance and normalization of the Brouwer degree (`TauCeti.brouwerDegree`), $\mathrm{deg}(f, \Omega, 0) = \mathrm{deg}(\mathrm{id}, \Omega, 0) = 1$, and Kronecker existence yields at least one zero $x \in \Omega$ with $f(x) = 0$ without requiring convexity of $\Omega$.

**Main declarations**

- `InnerProductSpace.brouwerDegree_eq_one_of_inner_pos_on_frontier`: if $\Omega \subseteq E$ is open and bounded with $0 \in \Omega$, $f$ is continuous on $\overline{\Omega}$, and $0 < \langle x, f(x) \rangle_{\mathbb{R}}$ on $\partial\Omega$, then `TauCeti.brouwerDegree f Ω 0 = 1`.
- `InnerProductSpace.exists_zero_of_inner_pos_on_frontier_continuousOn`: under the same hypotheses, there exists $x \in \Omega$ such that $f(x) = 0$.
- `InnerProductSpace.exists_zero_of_inner_pos_on_frontier`: convenience specialization for globally continuous $f : E \to E$.
- `InnerProductSpace.brouwerDegree_and_exists_zero_open_diamond_fin_two`: positive witness on the open $\ell^1$ diamond $\{x \in \mathbb{R}^2 : |x_0| + |x_1| < 1\}$.
- `InnerProductSpace.not_exists_zero_ball_of_inner_nonneg_fin_two`, `InnerProductSpace.not_exists_zero_shifted_ball_id_fin_two`: sharpness counterexamples showing that weak boundary nonnegativity $0 \le \langle x, f(x) \rangle_{\mathbb{R}}$ and omitting $0 \in \Omega$ both fail to guarantee a zero in $\Omega$.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.AcuteAngle: Poincare-Bohl outward acute-angle boundary homotopy to the identity, degree-one evaluation, and interior zero-existence criteria. (6 declarations; Leray & Schauder 1934; Nagumo 1951; Heinz 1959)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*; [Heinz 1959](https://doi.org/10.1512/iumj.1959.8.58017), *An Elementary Analytic Theory of the Degree of Mapping in n-Dimensional Space*


### Euclidean Brouwer Degree on Open Domains of Finite-Dimensional Real Normed Spaces

`PaperLib.Analysis.BrouwerDegree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/Basic.lean) · 39 public theorems · 8 definitions · 1,182 lines

Flags: 1 formalization caveat

This module defines the universe-polymorphic integer Brouwer degree `TauCeti.brouwerDegree f Ω p` for maps `f : E → E` on open subsets `Ω ⊆ E` of an arbitrary finite-dimensional real normed space `E` via `TauCeti.HomologicalOrientation.localDegree` on `EuclideanSpace ℝ (Fin (Module.finrank ℝ E))` and establishes fundamental-class pushforward along open embeddings, nonlinear homeomorphism and continuous-linear-equivalence conjugation invariance, fiber compactness, Kronecker existence, normalization, translation invariance, domain excision, ball stabilization, homotopy and Rouché invariance, the regular-value Jacobian determinant sign formula, and planar benchmarks on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `TauCeti.isCompact_preimage_of_isOpenEmbedding_subset_range`, `TauCeti.localHomologyMap_fundamentalClassOn_comap`, `TauCeti.localDegree_comap_homeomorph`, `TauCeti.openDegreeWith`, `TauCeti.openDegreeWith_def`, `TauCeti.openDegreeWith_eq`, `TauCeti.openDegreeWith_conj_homeomorph`.
- `TauCeti.brouwerDegree`, `TauCeti.brouwerDegree_def`, `TauCeti.brouwerDegree_euclideanSpace_eq_localDegree`, `TauCeti.brouwerDegree_empty`, `TauCeti.brouwerDegree_of_not_isOpen`, `TauCeti.brouwerDegree_of_not_continuousOn`, `TauCeti.brouwerDegree_of_not_isCompact_preimage`, `TauCeti.brouwerDegree_congr_on`, `TauCeti.brouwerDegree_conj_homeomorph`, `TauCeti.brouwerDegree_conj_continuousLinearEquiv`.
- `TauCeti.zeros_eq_closure_zeros_of_notMem_image_frontier`, `TauCeti.isCompact_zeros_of_notMem_image_frontier`, `TauCeti.isCompact_subtype_zeros_of_notMem_image_frontier`, `TauCeti.brouwerDegree_eq_zero_of_forall_ne`, `TauCeti.exists_mem_and_eq_of_brouwerDegree_ne_zero`, `TauCeti.isOpen_and_continuousOn_and_exists_of_brouwerDegree_ne_zero`.
- `TauCeti.brouwerDegree_id_of_mem`, `TauCeti.brouwerDegree_id_of_notMem`, `TauCeti.brouwerDegree_id_of_notMem_closure`, `TauCeti.brouwerDegree_sub_const`, `TauCeti.brouwerDegree_id_sub_const`.
- `TauCeti.brouwerDegree_subset_of_zeros_subset`, `TauCeti.brouwerDegree_ball_eq_of_le`, `TauCeti.tendsto_brouwerDegree_ball_atTop`, `TauCeti.limUnder_brouwerDegree_ball_eq`.
- `TauCeti.brouwerDegree_eq_of_homotopyOn`, `TauCeti.brouwerDegree_eq_of_segment_ne`, `TauCeti.brouwerDegree_eq_of_norm_sub_lt`, `TauCeti.brouwerDegree_sub_eq_one_of_norm_lt`.
- `TauCeti.finite_zeros_of_hasFDerivAt`, `TauCeti.brouwerDegree_eq_sum_sign_det`, `TauCeti.brouwerDegree_eq_sign_det_of_unique`, `TauCeti.brouwerDegree_neg_ball_fin_two`, `TauCeti.brouwerDegree_planarReflection_ball`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.Basic: Euclidean Brouwer degree on open subsets of finite-dimensional real normed spaces, excision, additivity, homotopy invariance, and Kronecker existence. (39 declarations; Nagumo 1951; Heinz 1959; Leray & Schauder 1934)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*; [Heinz 1959](https://doi.org/10.1512/iumj.1959.8.58017), *An Elementary Analytic Theory of the Degree of Mapping in n-Dimensional Space*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*


### Borsuk's Odd-Degree Theorem

`PaperLib.Analysis.BrouwerDegree.Borsuk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/Borsuk.lean) · 2 public theorems · 0 definitions · 781 lines

This module proves **Borsuk's odd-degree theorem** (`BrouwerDegree.brouwerDegree_odd_of_odd_on`) and its nonvanishing corollary (`BrouwerDegree.brouwerDegree_ne_zero_of_odd_on`) for continuous maps on the closure of a bounded symmetric open neighborhood of `0` in any finite-dimensional real normed space that are odd on the boundary and avoid `0` there.

**Main declarations**

- `BrouwerDegree.brouwerDegree_odd_of_odd_on`: the Brouwer degree at `0` of a boundary-odd map on a bounded symmetric open neighborhood of `0` is odd.
- `BrouwerDegree.brouwerDegree_ne_zero_of_odd_on`: every such map has nonzero Brouwer degree at `0`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.Borsuk: Borsuk's odd-degree theorem and nonvanishing degree corollary for boundary-odd maps on symmetric bounded open domains. (2 declarations; Borsuk 1933; Nagumo 1951)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*


### Borsuk's Odd-Mapping Theorem for the Euclidean Brouwer Degree

`PaperLib.Analysis.BrouwerDegree.BorsukExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/BorsukExt.lean) · 22 public theorems · 0 definitions · 917 lines

This module proves Borsuk's odd-mapping theorem for `TauCeti.brouwerDegree` on bounded symmetric open domains containing the origin in an arbitrary finite-dimensional real normed space `E`, deduces nonvanishing degree, boundary-odd zero existence, and the classical Borsuk–Ulam theorem on spheres of finite-dimensional real normed spaces, computes the Brouwer degree `(-1)^d` of the antipodal map in every dimension `d = Module.finrank ℝ E`, and establishes sharpness witnesses showing that neither oddness on `frontier Ω` nor membership `0 ∈ Ω` can be omitted.

**Main declarations**

- `BrouwerDegree.mapsTo_neg_closure_and_frontier`, `BrouwerDegree.exists_continuous_odd_eq_brouwerDegree`, `BrouwerDegree.exists_contDiff_odd_norm_sub_lt`: symmetry of `closure Ω` and `frontier Ω`, global continuous odd extension preserving Brouwer degree at `0`, and uniform `C^∞` odd regularization on compact symmetric sets.
- `BrouwerDegree.odd_brouwerDegree_of_symmetric_of_odd`, `BrouwerDegree.odd_brouwerDegree_of_odd_on_closure`, `BrouwerDegree.odd_brouwerDegree_of_odd`, `BrouwerDegree.odd_brouwerDegree_ball_of_odd`: Borsuk's theorem establishing `Odd (brouwerDegree f Ω 0)` when `Ω` is open, bounded, symmetric about `0`, contains `0`, and `f` is continuous on `closure Ω` and odd and nonvanishing on `frontier Ω`, together with closure, global, and ball specializations.
- `BrouwerDegree.brouwerDegree_ne_zero_of_symmetric_of_odd`, `BrouwerDegree.brouwerDegree_ne_zero_of_odd`, `BrouwerDegree.brouwerDegree_ball_ne_zero_of_odd`, `BrouwerDegree.exists_mem_open_eq_zero_of_symmetric_of_odd`, `BrouwerDegree.exists_zero_or_frontier_zero_of_symmetric_of_odd`, `BrouwerDegree.exists_mem_and_eq_zero_of_symmetric_of_odd`, `BrouwerDegree.exists_zero_closedBall_of_odd_sphere`, `BrouwerDegree.exists_mem_sphere_map_neg_eq`: nonvanishing degree, interior/closure zero-existence corollaries, and the Borsuk–Ulam theorem for continuous maps `sphere (0 : E) R → F` when `Module.finrank ℝ F < Module.finrank ℝ E`.
- `BrouwerDegree.brouwerDegree_neg_of_zero_mem`, `BrouwerDegree.brouwerDegree_neg_ball`, `BrouwerDegree.brouwerDegree_neg_ball_odd_even`: exact evaluation `brouwerDegree (fun x : E ↦ -x) Ω 0 = (-1 : ℤ) ^ Module.finrank ℝ E` on any bounded open set containing `0` and parity split on balls.
- `BrouwerDegree.brouwerDegree_sq_sub_half_ball`, `BrouwerDegree.not_odd_brouwerDegree_sq_sub_half_ball`, `BrouwerDegree.brouwerDegree_sq_add_one_ball`, `BrouwerDegree.brouwerDegree_id_symm_balls_notMem_zero`: sharpness witnesses demonstrating necessity of boundary oddness and of `0 ∈ Ω`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.BorsukExt: odd-extension reductions, Borsuk's odd-mapping theorem, antipodal sphere zero-existence, Borsuk-Ulam corollaries, and antipodal degree parity. (22 declarations; Borsuk 1933; Nagumo 1951; Heinz 1959)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Benyamini & Lindenstrauss 1999](https://doi.org/10.1090/coll/048), *Geometric Nonlinear Functional Analysis*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*; [Heinz 1959](https://doi.org/10.1512/iumj.1959.8.58017), *An Elementary Analytic Theory of the Degree of Mapping in n-Dimensional Space*


### Singular-Homology Critical Groups and Isolated Local Minima

`PaperLib.Analysis.BrouwerDegree.CriticalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/CriticalGroup.lean) · 55 public theorems · 22 definitions · 905 lines

This module formalizes Chang's singular-homology critical groups for functionals $J : E \to \mathbb{R}$, their excision invariance with respect to isolating neighborhoods, strictness of isolated local minima on normed spaces, and the exact computation of critical groups at strict and isolated local minima:

1. Sublevel sets $J^a = \{u \in E \mid J(u) \le a\}$, global critical pairs $(J^a, J^a \setminus \{u_0\})$ at $a = J(u_0)$, local critical pairs $(J^a \cap U, (J^a \setminus \{u_0\}) \cap U)$, and the resulting $q$-th critical groups $C_q(J, u_0; R)$ (`TauCeti.sublevelSet`, `TauCeti.criticalPair`, `TauCeti.criticalLocalPair`, `TauCeti.criticalGroup`, `TauCeti.criticalLocalGroup`);
2. Excision independence of the neighborhood $U \in \mathcal{N}(u_0)$ in any $T_1$ topological space and compatibility with monotone restriction to $U_1 \cap U_2$ (`TauCeti.criticalLocalPairMapOfSubset`, `TauCeti.isIso_criticalLocalGroup_excision`, `TauCeti.criticalLocalGroupIso`, `TauCeti.criticalLocalGroupCongrIso`, `TauCeti.criticalLocalPairMap_comp_criticalLocalGroupCongrIso_hom`);
3. Strictness of isolated local minima on real normed spaces via Fermat's theorem (`TauCeti.exists_isOpen_strict_min_of_isLocalMin_of_isolated`, `TauCeti.eventually_lt_of_isLocalMin_of_isolated`) and canonical evaluation of critical groups $C_0(J, u_0; R) \cong R$ and $C_{q+1}(J, u_0; R) = 0$ at strict and isolated local minima (`TauCeti.criticalGroupZeroIsoOfEventuallyLt`, `TauCeti.criticalGroupZeroIsoOfIsLocalMin`, `TauCeti.isZero_criticalGroup_succ_of_eventually_lt`, `TauCeti.isZero_criticalGroup_succ_of_isLocalMin`), together with concrete `ModuleCat ℤ` specializations;
4. Domain-authentic positive and sharpness witnesses on $\mathbb{R}$: $J(x) = x^2$ at $0$ has $C_0 \simeq_{\mathbb{Z}} \mathbb{Z}$ and trivial positive-degree critical groups, whereas the non-isolated local minimum $J(x) = 0$ at $0$ has $C_0 = 0$ and $C_1 \simeq_{\mathbb{Z}} \mathbb{Z} \neq 0$.

**Main declarations**

- `TauCeti.sublevelSet`, `TauCeti.criticalPair`, `TauCeti.criticalLocalPair`, `TauCeti.criticalPairExcisionMap`, `TauCeti.criticalLocalPairMapOfSubset`, `TauCeti.criticalGroup`, `TauCeti.criticalLocalGroup`: sublevel sets, global/local critical topological pairs, excision and monotone restriction maps, and singular-homology critical groups.
- `TauCeti.isIso_criticalLocalGroup_excision`, `TauCeti.criticalLocalGroupIso`, `TauCeti.criticalLocalGroupCongrIso`, `TauCeti.criticalLocalGroupCongrIso_hom_eq_of_subset`, `TauCeti.criticalLocalPairMap_comp_criticalLocalGroupCongrIso_hom`: excision independence of neighborhoods $U \in \mathcal{N}(u_0)$ and compatibility with restriction to $U_1 \cap U_2$.
- `TauCeti.exists_isOpen_strict_min_of_isLocalMin_of_isolated`, `TauCeti.eventually_lt_of_isLocalMin_of_isolated`: strictness of isolated local minima on real normed spaces.
- `TauCeti.criticalGroupZeroSection`, `TauCeti.criticalLocalGroupZeroSection`, `TauCeti.criticalGroupZeroIsoOfEventuallyLt`, `TauCeti.criticalLocalGroupZeroIsoOfEventuallyLt`, `TauCeti.criticalGroupZeroIsoOfIsLocalMin`, `TauCeti.criticalLocalGroupZeroIsoOfIsLocalMin`, `TauCeti.isZero_criticalGroup_succ_of_eventually_lt`, `TauCeti.isZero_criticalLocalGroup_succ_of_eventually_lt`, `TauCeti.isZero_criticalGroup_succ_of_isLocalMin`, `TauCeti.isZero_criticalLocalGroup_succ_of_isLocalMin`: exact critical groups at strict and isolated local minima.
- `TauCeti.criticalGroupZeroLinearEquivOfEventuallyLt`, `TauCeti.criticalLocalGroupZeroLinearEquivOfEventuallyLt`, `TauCeti.criticalGroupZeroLinearEquivOfIsLocalMin`, `TauCeti.criticalLocalGroupZeroLinearEquivOfIsLocalMin`, `TauCeti.subsingleton_criticalGroup_succ_of_eventually_lt`, `TauCeti.subsingleton_criticalLocalGroup_succ_of_eventually_lt`, `TauCeti.subsingleton_criticalGroup_succ_of_isLocalMin`, `TauCeti.subsingleton_criticalLocalGroup_succ_of_isLocalMin`: concrete $\mathbb{Z}$-module specializations.
- `TauCeti.sqCriticalGroupZeroLinearEquiv`, `TauCeti.subsingleton_sq_criticalGroup_succ`, `TauCeti.isZero_criticalGroup_const_zero`, `TauCeti.isZero_criticalGroup_zero_fun`, `TauCeti.isLocalMin_and_isZero_criticalGroup_zero_fun`, `TauCeti.criticalGroupOneZeroFunIso`, `TauCeti.criticalGroupOneZeroFunLinearEquiv`, `TauCeti.not_isZero_criticalGroup_one_zero_fun`, `TauCeti.zero_fun_sharpness_criticalGroups`: positive and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.CriticalGroup: sublevel topological pairs, singular-homology critical groups, excision invariance on isolating neighborhoods, and critical-group computation at isolated local minima. (55 declarations; Hofer 1984; Amann 1982)

**Sources**: [Mawhin & Willem 1989](https://doi.org/10.1007/978-1-4757-2061-7), *Critical Point Theory and Hamiltonian Systems*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Hofer 1984](https://doi.org/10.1090/s0002-9939-1984-0727256-0), *A Note on the Topological Degree at a Critical Point of Mountainpass-Type*; [Amann 1982](https://doi.org/10.1090/s0002-9939-1982-0660610-2), *A Note on Degree Theory for Gradient Mappings*


### Amann's Isolated-Local-Minimum Gradient Degree Theorem and Riesz-Pairing Generalization

`PaperLib.Analysis.BrouwerDegree.GradientIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/GradientIndex.lean) · 20 public theorems · 5 definitions · 908 lines

This module proves Amann's topological degree theorem (1982) for the gradient of a $C^2$ functional at an isolated, possibly degenerate local minimum on a finite-dimensional real Hilbert space, transports it to Riesz-gradient operators induced by symmetric positive-definite bilinear pairings on arbitrary finite-dimensional real normed spaces, and establishes the planar degenerate quartic benchmark on `EuclideanSpace ℝ (Fin 2)` under standard Lean axioms.

**Main declarations**

- `TauCeti.brouwerDegree_gradient_eq_one_of_contDiffOn_of_isLocalMin`, `TauCeti.brouwerDegree_gradient_eq_one_of_isLocalMin`, `TauCeti.brouwerDegree_gradient_ball_eq_one_of_unique_zero_isLocalMin`, `TauCeti.limUnder_brouwerDegree_gradient_ball_eq_one_of_unique_zero_isLocalMin`: Amann's theorem showing `brouwerDegree (gradient J) Ω 0 = 1` at an isolated local minimum `u₀` of a $C^2$ functional `J : H → ℝ` on a finite-dimensional real Hilbert space `H`, together with open ball and asymptotic limit specializations.
- `TauCeti.brouwerDegree_of_fderiv_eq_bilin_of_contDiffOn_of_isLocalMin`, `TauCeti.brouwerDegree_of_fderiv_eq_bilin_of_isLocalMin`, `TauCeti.brouwerDegree_ball_eq_one_of_unique_zero_isLocalMin`, `TauCeti.tendsto_brouwerDegree_ball_eq_one_of_unique_zero_isLocalMin`, `TauCeti.limUnder_brouwerDegree_ball_eq_one_of_unique_zero_isLocalMin`: Riesz-gradient degree theorem `brouwerDegree G Ω 0 = 1` when `fderiv ℝ J u v = B (G u) v` for a symmetric positive-definite bilinear form `B` on a finite-dimensional real normed space `E`.
- `TauCeti.planarQuartic`, `TauCeti.planarQuartic_def`, `TauCeti.planarQuartic_apply`, `TauCeti.contDiff_planarQuartic`, `TauCeti.hasGradientAt_planarQuartic`, `TauCeti.gradient_planarQuartic`, `TauCeti.gradient_planarQuartic_eq_zero_iff`, `TauCeti.isLocalMin_planarQuartic_zero`, `TauCeti.hasFDerivAt_gradient_planarQuartic_zero`, `TauCeti.fderiv_gradient_planarQuartic_zero`, `TauCeti.det_fderiv_gradient_planarQuartic_zero`, `TauCeti.brouwerDegree_gradient_planarQuartic_ball`: degenerate planar quartic benchmark `J(x₀, x₁) = (x₀⁴ + x₁⁴) / 4` whose Hessian at `0` vanishes identically while `brouwerDegree (gradient planarQuartic) (Metric.ball 0 1) 0 = 1`.

**Literature-linked results**

- *theorem, exact match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.GradientIndex: Amann's topological degree-one theorem for C2 gradients at isolated local minima, Riesz-pairing generalizations, and degenerate planar quartic benchmarks. (20 declarations; Amann 1982; Hofer 1984)

**Sources**: [Mawhin & Willem 1989](https://doi.org/10.1007/978-1-4757-2061-7), *Critical Point Theory and Hamiltonian Systems*; [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Amann 1982](https://doi.org/10.1090/s0002-9939-1982-0660610-2), *A Note on Degree Theory for Gradient Mappings*; [Hofer 1984](https://doi.org/10.1090/s0002-9939-1984-0727256-0), *A Note on the Topological Degree at a Critical Point of Mountainpass-Type*


### Product-with-Identity Stabilization for Brouwer Degree

`PaperLib.Analysis.BrouwerDegree.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/Prod.lean) · 1 public theorems · 0 definitions · 333 lines

This module proves the finite-dimensional product-with-identity stabilization formula `BrouwerDegree.Prod.brouwerDegree_prodMap_id`: for a bounded open set `U` in a finite-dimensional real normed space `E₀`, a positive radius `r > 0`, a finite-dimensional real normed space `W`, and a map `f : E₀ → E₀` continuous on `closure U` with `0 ∉ f '' frontier U`, `brouwerDegree (Prod.map f id) (U ×ˢ Metric.ball (0 : W) r) 0 = brouwerDegree f U 0`.

**Main declarations**

- `BrouwerDegree.Prod.brouwerDegree_prodMap_id`: product-with-identity stabilization of Brouwer degree at `0`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.Prod: product-with-identity stabilization of the Brouwer degree on Cartesian products with open balls. (1 declaration; Leray & Schauder 1934; Nagumo 1951)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*


### Product Formula, Smooth Approximation, and Leray--Schauder Continuation for Brouwer Degree

`PaperLib.Analysis.BrouwerDegree.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/Product.lean) · 5 public theorems · 0 definitions · 696 lines

This module establishes uniform smooth approximation on compact sets, regular-value perturbation via Sard's lemma, the Cartesian product stabilization identity for `TauCeti.brouwerDegree`, and Leray--Schauder compact-homotopy continuation on products `U₁ × U₂` with finite-dimensional `E₁` and arbitrary real normed `E₂`.

**Main declarations**

- `BrouwerDegree.exists_contDiff_norm_sub_lt_of_continuousOn`: uniform $C^\infty$ approximation of a continuous map on a compact subset of a finite-dimensional real normed space.
- `BrouwerDegree.brouwerDegree_prod_id`: product stabilization `deg((f, id), U₁ × U₂, 0) = deg(f, U₁, 0)` whenever `0 ∈ U₂`.
- `BrouwerDegree.brouwerDegree_id_prod`: symmetric product stabilization `deg((id, g), U₁ × U₂, 0) = deg(g, U₂, 0)` whenever `0 ∈ U₁`.
- `BrouwerDegree.brouwerDegree_prod_id_eq_zero_of_notMem_closure`: vanishing when `0 ∉ closure U₂`.
- `BrouwerDegree.leraySchauder_compact_homotopy_prod`: Leray--Schauder compact-homotopy continuation on bounded open product domains `U₁ × U₂ ⊆ E₁ × E₂`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.Product: smooth compact approximation, Cartesian product stabilization, and Leray-Schauder compact-homotopy continuation on product domains. (5 declarations; Leray & Schauder 1934; Nagumo 1951; Heinz 1959)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*; [Nagumo 1951](https://doi.org/10.2307/2372304), *Degree of Mapping in Convex Linear Topological Spaces*; [Heinz 1959](https://doi.org/10.1512/iumj.1959.8.58017), *An Elementary Analytic Theory of the Degree of Mapping in n-Dimensional Space*


### Sphere Mapping Degree and Radial Extension Formula for Brouwer Degree

`PaperLib.Analysis.BrouwerDegree.Sphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/BrouwerDegree/Sphere.lean) · 4 public theorems · 9 definitions · 1,267 lines

This module connects the homological sphere mapping degree `ContinuousMap.sphereDegree` from `PaperLib.AlgebraicTopology.Sphere.Degree` to the Euclidean Brouwer degree `TauCeti.brouwerDegree` via the 1-homogeneous radial extension formula and the large-ball asymptotic degree theorem. It establishes universe-lift invariance of `TopCat.Hom.sphereDegree`, the radial extension identity `brouwerDegree (fun x ↦ ‖x‖ • φ (‖x‖⁻¹ • x)) (ball 0 R) 0 = (sphereMapOfMapsTo φ hcont hmap).sphereDegree` on any positive-finite-dimensional real normed space `E`, and its uniform asymptotic perturbation theorem on large balls.

**Main declarations**

- `BrouwerDegree.sphereMapOfMapsTo`: bundle a map `φ : E → E` that is continuous on and preserves `Metric.sphere (0 : E) 1` as `C(sphere (0 : E) 1, sphere (0 : E) 1)`.
- `BrouwerDegree.brouwerDegree_radial_eq_sphereDegree`: for `0 < R` and `0 < Module.finrank ℝ E`, the Brouwer degree of `fun x ↦ ‖x‖ • φ (‖x‖⁻¹ • x)` on `Metric.ball 0 R` at `0` equals `(sphereMapOfMapsTo φ hcont hmap).sphereDegree`.
- `BrouwerDegree.brouwerDegree_ball_eq_sphereDegree_of_norm_normalized_sub_lt` and `BrouwerDegree.brouwerDegree_largeBall_ne_zero_of_sphereDegree`: on large balls, a vector field whose radial normalization converges uniformly on `S^{d-1}` to `φ` inherits `brouwerDegree = (sphereMapOfMapsTo φ hcont hmap).sphereDegree ≠ 0`.

**Literature-linked results**

- *theorem, close match* — Analytic estimates, characterizations, and structural theorems proved in PaperLib.Analysis.BrouwerDegree.Sphere: compatibility between homological sphere mapping degree and Euclidean Brouwer degree via 1-homogeneous radial extensions and large-ball asymptotics. (4 declarations; Heinz 1959; Borsuk 1933; Leray & Schauder 1934)

**Sources**: [Fonseca & Gangbo 1995](https://doi.org/10.1093/oso/9780198511960.001.0001), *Degree Theory in Analysis and Applications*; [Nirenberg 2001](https://doi.org/10.1090/cln/006), *Topics in Nonlinear Functional Analysis*; [Heinz 1959](https://doi.org/10.1512/iumj.1959.8.58017), *An Elementary Analytic Theory of the Degree of Mapping in n-Dimensional Space*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Leray & Schauder 1934](https://doi.org/10.24033/asens.836), *Topologie et équations fonctionnelles*


