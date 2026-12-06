# Locally Compact Quantum Groups

Area `PaperLib.Analysis.LocallyCompactQuantumGroups` of DeepMind's PaperLib: 19 modules, 1,090 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactHaar/Basic` | 49 | Two-Sided Invariant Integrals, Woronowicz Haar States, and Uniqueness |
| `CompactHaar/Examples` | 15 | Discrete Group Haar States and Non-Unimodular Separation Witnesses |
| `CompactHaar/KacTraciality` | 5 | Kac-Type Antipode Involutivity and Traciality of Woronowicz Haar States |
| `CompactHaar/Representation` | 12 | Right-Cancellation GNS Isometry, Automatic Boundedness, and Haar Representations |
| `FiniteQuantumGroup/Basic` | 119 | Finite-Dimensional $C^*$-Hopf Algebras, Markov Slices, Van Daele Haar States, and Kac Traciality |
| `FiniteQuantumGroup/GroupFunction` | 74 | The Commutative Finite-Group $C^*$-Hopf Algebra $C(G)$ |
| `FiniteQuantumGroup/GroupRealizations` | 66 | Group $C^*$-Hopf Algebras $\mathbb{C}[G]$, Finite Quantum Group Duals, and Pontryagin Duality |
| `FiniteQuantumGroup/HaarDensity` | 140 | Riesz Densities, Van Daele Density Convolution, and Total-Variation Contraction |
| `FiniteQuantumGroup/IdempotentState` | 89 | Group-Like Projections, Idempotent States, Subgroup Corners, and Cesàro Limits |
| `FiniteQuantumGroup/Plancherel` | 78 | Peter--Weyl Theory, Schur Orthogonality, Characters, and Plancherel Formula |
| `FubiniTensor/Basic` | 27 | Fubini Hilbert Tensor Unitary and Product-Measure Functoriality |
| `FubiniTensor/Threefold` | 14 | Threefold Fubini Hilbert Tensor Unitary and Sweedler Leg Conjugation |
| `HaarUnitary` | 38 | Haar Multiplicative Unitaries, Spatial Coproduct Intertwining, and Reduced $C^*$-Algebras |
| `HilbertTensor/Basic` | 86 | Completed Hilbert Tensor Products, Functoriality, and Symmetric Monoidal Coherence |
| `HilbertTensor/Leg` | 76 | Sweedler Leg Placements and Threefold Swap Isometries |
| `HilbertTensor/Slice` | 47 | Normal Vector-Functional Slices, Fubini Leg-Slice Calculus, and Non-Degeneracy Witnesses |
| `MultiplicativeUnitary/Basic` | 38 | Pentagon Equation, Multiplicative Unitaries, and Flipped Dual Operators |
| `MultiplicativeUnitary/Comultiplication` | 55 | Spatial Comultiplications, Coassociativity, and Canonical Separation Witnesses |
| `MultiplicativeUnitary/LegAlgebra` | 62 | Dual Banach Leg-Slice Algebras of a Multiplicative Unitary |

### Two-Sided Invariant Integrals, Woronowicz Haar States, and Uniqueness

`PaperLib.Analysis.LocallyCompactQuantumGroups.CompactHaar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/CompactHaar/Basic.lean) · 49 public theorems · 5 definitions · 508 lines

Following Dijkhuizen--Koornwinder, Van Daele, and Woronowicz, this module introduces the core algebraic definitions and uniqueness theory for Haar states on complex Hopf $*$-algebras:

- Two-sided invariant integrals (`LinearMap.IsTwoSidedInvariantIntegral`), Woronowicz Haar states (`TauCeti.StarPositiveFunctional.IsHaarState`), algebraic compact quantum groups (`HopfAlgebra.HasHaarState`), and Kac-type antipodes (`HopfAlgebra.IsKacAntipode`).
- Hermitian adjoint functionals (`LinearMap.starDual`), antipode pullbacks of invariant integrals, convolution rigidity $(h_R \star h_L)(a) = h_L(a) h_R(1) = h_R(a) h_L(1)$, and automatic antipode invariance, two-sided invariance, and uniqueness of normalized one-sided invariant functionals and Haar states on Hopf $*$-algebras.

**Main declarations**

- `LinearMap.IsTwoSidedInvariantIntegral`, `TauCeti.StarPositiveFunctional.IsHaarState`, `HopfAlgebra.HasHaarState`, `HopfAlgebra.IsKacAntipode`, `LinearMap.starDual`.
- `LinearMap.IsRightInvariantIntegral.apply_one_mul_eq_of_isLeftInvariantIntegral`, `LinearMap.IsRightInvariantIntegral.comp_antipode_eq_self`, `LinearMap.IsRightInvariantIntegral.isTwoSidedInvariantIntegral_of_map_one`, `LinearMap.IsLeftInvariantIntegral.comp_antipode_eq_self`, `LinearMap.IsLeftInvariantIntegral.isTwoSidedInvariantIntegral_of_map_one`.
- `TauCeti.StarPositiveFunctional.IsHaarState.eq`, `TauCeti.StarPositiveFunctional.isHaarState_of_isRightInvariantIntegral`, `TauCeti.StarPositiveFunctional.isHaarState_of_isLeftInvariantIntegral`, `TauCeti.StarPositiveFunctional.IsHaarState.map_antipode`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing compact quantum Haar states, Kac traciality, and regular GNS representations. (49 declarations; Woronowicz 1987; Van Daele 1995; Dijkhuizen & Koornwinder 1994; Van Daele 1998)

**Sources**: [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Van Daele 1995](https://doi.org/10.1090/s0002-9939-1995-1277138-0), *The Haar measure on a compact quantum group*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Van Daele 1998](https://doi.org/10.1006/aima.1998.1775), *An Algebraic Framework for Group Duality*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Discrete Group Haar States and Non-Unimodular Separation Witnesses

`PaperLib.Analysis.LocallyCompactQuantumGroups.CompactHaar.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/CompactHaar/Examples.lean) · 15 public theorems · 1 definitions · 180 lines

This module constructs positive witnesses for algebraic compact quantum groups and Kac-type Haar states on discrete group Hopf $*$-algebras $\mathbb{C}[G]$ (including the non-abelian witness $G = S_3$), together with negative separation witnesses on Sweedler's four-dimensional Hopf algebra $H_4(\mathbb{C})$ demonstrating failure of $S^2 = \mathrm{id}$ and nonexistence of normalized invariant integrals.

**Main declarations**

- `MonoidAlgebra.instGroupStarCoalgebra`, `MonoidAlgebra.haarState`, `MonoidAlgebra.isHaarState_haarState`, `MonoidAlgebra.hasHaarState`, `MonoidAlgebra.isKacAntipode`, `MonoidAlgebra.haarState_mul_comm`.
- `MonoidAlgebra.hasHaarState_permFin3`, `MonoidAlgebra.isKacAntipode_permFin3`, `MonoidAlgebra.exists_isHaarState_permFin3`, `MonoidAlgebra.exists_not_isHaarState_permFin3`.
- `HopfAlgebra.SweedlerFour.not_isKacAntipode`, `HopfAlgebra.SweedlerFour.apply_one_eq_zero_of_isRightInvariantIntegral`, `HopfAlgebra.SweedlerFour.apply_one_eq_zero_of_isLeftInvariantIntegral`, `HopfAlgebra.SweedlerFour.not_exists_isTwoSidedInvariantIntegral_map_one_eq_one`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing compact quantum Haar states, Kac traciality, and regular GNS representations. (15 declarations; Woronowicz 1987; Van Daele 1995; Dijkhuizen & Koornwinder 1994; Van Daele 1998)

**Sources**: [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Van Daele 1995](https://doi.org/10.1090/s0002-9939-1995-1277138-0), *The Haar measure on a compact quantum group*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Van Daele 1998](https://doi.org/10.1006/aima.1998.1775), *An Algebraic Framework for Group Duality*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Kac-Type Antipode Involutivity and Traciality of Woronowicz Haar States

`PaperLib.Analysis.LocallyCompactQuantumGroups.CompactHaar.KacTraciality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/CompactHaar/KacTraciality.lean) · 5 public theorems · 0 definitions · 447 lines

Following Dijkhuizen--Koornwinder, Van Daele, and Woronowicz, this module establishes the exact three-way equivalence (`List.TFAE` and pairwise `↔`) between traciality $\varphi(ab) = \varphi(ba)$ of a Haar state $\varphi$ on a complex Hopf $*$-algebra $A$, Kac-type antipode involutivity $S^2 = \mathrm{id}_A$, and $*$-commutation $S(a^*) = S(a)^*$.

**Main declarations**

- `HopfAlgebra.isKacAntipode_iff_antipode_star`.
- `TauCeti.StarPositiveFunctional.IsHaarState.isKacAntipode_of_forall_map_mul_comm`, `TauCeti.StarPositiveFunctional.IsHaarState.map_mul_comm_of_isKacAntipode`, `TauCeti.StarPositiveFunctional.IsHaarState.forall_map_mul_comm_iff_isKacAntipode`, `TauCeti.StarPositiveFunctional.IsHaarState.tracial_tfae`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing compact quantum Haar states, Kac traciality, and regular GNS representations. (5 declarations; Woronowicz 1987; Van Daele 1995; Dijkhuizen & Koornwinder 1994; Van Daele 1998)

**Sources**: [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Van Daele 1995](https://doi.org/10.1090/s0002-9939-1995-1277138-0), *The Haar measure on a compact quantum group*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Van Daele 1998](https://doi.org/10.1006/aima.1998.1775), *An Algebraic Framework for Group Duality*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Right-Cancellation GNS Isometry, Automatic Boundedness, and Haar Representations

`PaperLib.Analysis.LocallyCompactQuantumGroups.CompactHaar.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/CompactHaar/Representation.lean) · 12 public theorems · 1 definitions · 264 lines

Following Dijkhuizen--Koornwinder, Van Daele, and Woronowicz, this module establishes the pre-Hilbert and Hilbert-space GNS representation theory for positive invariant integrals on complex Hopf $*$-algebras:

- Preservation of the algebraic GNS tensor inner product along Hopf right cancellation $a \otimes b \mapsto \Delta(a)(1 \otimes b)$.
- Unconditional continuity of every GNS left-multiplication operator `φ.leftMul a` (`φ.boundedSubalgebra = ⊤`) for algebraically positive right-invariant or left-invariant integrals.
- The canonical global bounded GNS $*$-representation `φ.haarRepresentation` on `φ.HilbertGNS` together with its evaluation, cyclic-vector, positive-functional recovery, and faithfulness API.

**Main declarations**

- `TauCeti.StarPositiveFunctional.inner_map_classMap_comulMulRightEquiv`.
- `TauCeti.StarPositiveFunctional.continuous_leftMul_of_isRightInvariantIntegral`, `TauCeti.StarPositiveFunctional.boundedSubalgebra_eq_top_of_isRightInvariantIntegral`, `TauCeti.StarPositiveFunctional.continuous_leftMul_of_isLeftInvariantIntegral`, `TauCeti.StarPositiveFunctional.boundedSubalgebra_eq_top_of_isLeftInvariantIntegral`.
- `TauCeti.StarPositiveFunctional.haarRepresentation`, `TauCeti.StarPositiveFunctional.haarRepresentation_injective_of_ne_zero`, `TauCeti.StarPositiveFunctional.IsHaarState.haarRepresentation_injective`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing compact quantum Haar states, Kac traciality, and regular GNS representations. (12 declarations; Woronowicz 1987; Van Daele 1995; Dijkhuizen & Koornwinder 1994; Van Daele 1998)

**Sources**: [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Van Daele 1995](https://doi.org/10.1090/s0002-9939-1995-1277138-0), *The Haar measure on a compact quantum group*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Van Daele 1998](https://doi.org/10.1006/aima.1998.1775), *An Algebraic Framework for Group Duality*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Finite-Dimensional $C^*$-Hopf Algebras, Markov Slices, Van Daele Haar States, and Kac Traciality

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/Basic.lean) · 119 public theorems · 13 definitions · 1,472 lines

Following Van Daele and Woronowicz, this module introduces complex unital $C^*$-Hopf algebras (`CStarHopfAlgebra`) and establishes the unconditional structure theory of finite quantum groups (finite-dimensional unital complex $C^*$-Hopf algebras):

1. **Diamond-free $C^*$-Hopf algebra carrier and counit state**: `CStarHopfAlgebra` combines `CStarAlgebra A`, `HopfAlgebra ℂ A`, and `TauCeti.StarCoalgebra ℂ A` without algebraic diamonds, is automatically nontrivial (`CStarHopfAlgebra.instNontrivial`), and upgrades the counit to a unital $*$-algebra homomorphism (`CStarHopfAlgebra.counitStarAlgHom`) and state (`CStarHopfAlgebra.counitState`).
2. **Markov slice operators, convolution, and antipode pullbacks**: for any state $\nu \in S(A)$, $T_\nu = (\nu \otimes \mathrm{id}_A) \circ \Delta$ (`CStarHopfAlgebra.markovSlice`) is unital, completely positive (`CStarHopfAlgebra.markovSliceCP`), Haar-state preserving, and of norm $1$ (`CStarHopfAlgebra.norm_toContinuousLinearMap_markovSlice`). On finite-dimensional $A$, `WeakDual.conv` makes $S(A)$ a topological convolution monoid with unit `counitState A` and $T_{\mu \star \nu} = T_\nu \circ T_\mu$, while `WeakDual.antipodePullback` maps $\nu$ to $\nu \circ S$.
3. **Van Daele Haar state, Haar projection, and Kac traciality**: every finite-dimensional complex $C^*$-Hopf algebra admits a unique, faithful, antipode-invariant Haar state `CStarHopfAlgebra.haarState` (via $\ker(T_\omega - \mathrm{id}_A) = \mathbb{C} 1_A$ and Cesàro compactness), a unique central two-sided integral $*$-projection `CStarHopfAlgebra.haarProjection` with $\varepsilon(\eta) = 1$, and automatic Kac type (`CStarHopfAlgebra.isKacAntipode`: $S^2 = \mathrm{id}_A$, $S(a^*) = S(a)^*$) with tracial Haar state (`CStarHopfAlgebra.haarState_mul_comm`).

**Main declarations**

- `CStarHopfAlgebra`, `CStarHopfAlgebra.instNontrivial`, `CStarHopfAlgebra.instComplex`, `CStarHopfAlgebra.counitStarAlgHom`, `CStarHopfAlgebra.counitState`.
- `CStarHopfAlgebra.markovSlice`, `CStarHopfAlgebra.markovSliceCP`, `CStarHopfAlgebra.norm_toContinuousLinearMap_markovSlice`, `WeakDual.conv`, `WeakDual.convPow`, `WeakDual.antipodePullback`, `CStarHopfAlgebra.markovSlice_conv`.
- `CStarHopfAlgebra.ker_markovSlice_sub_id_of_isFaithful`, `CStarHopfAlgebra.haarState`, `CStarHopfAlgebra.haarPositiveFunctional`, `CStarHopfAlgebra.existsUnique_haarState`, `CStarHopfAlgebra.isFaithful_haarState`, `CStarHopfAlgebra.haarProjection`, `CStarHopfAlgebra.existsUnique_haarProjection`, `CStarHopfAlgebra.isKacAntipode`, `CStarHopfAlgebra.antipode_antipode`, `CStarHopfAlgebra.antipode_star`, `CStarHopfAlgebra.haarState_mul_comm`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing finite-dimensional C*-Hopf algebras, Haar integrals, Peter-Weyl orthogonality, and Plancherel duality. (119 declarations; Van Daele 1994; Van Daele 1996; Dijkhuizen & Koornwinder 1994; Woronowicz 1988)

**Sources**: [Van Daele 1994](https://doi.org/10.1090/s0002-9947-1994-1220906-5), *Multiplier Hopf algebras*; [Van Daele 1996](https://doi.org/10.1006/jabr.1996.0075), *Discrete Quantum Groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### The Commutative Finite-Group $C^*$-Hopf Algebra $C(G)$

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.GroupFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/GroupFunction.lean) · 74 public theorems · 10 definitions · 839 lines

Following Van Daele, Woronowicz, Kawada--Itô, and Franz--Skalski, this module constructs the commutative function $C^*$-Hopf algebra $C(G)$ (`GroupFunctionAlgebra G`) of a finite group $G$ as a dedicated type wrapper around $G \to \mathbb{C}$ (avoiding Mathlib's product coalgebra `Pi.instCoalgebra`), and establishes its complete finite-quantum-group calculus:

1. **Commutative $C^*$-algebra carrier, Dirac basis, and $*$-projection classification**: `GroupFunctionAlgebra G` carries pointwise `CommCStarAlgebra`, `PartialOrder`, `StarOrderedRing`, and `FiniteDimensional` instances, the Dirac delta basis `deltaBasis G` (`delta`), and subset indicator projections `indicatorProj`, classifying all $*$-projections as subset indicators (`isStarProjection_iff_exists_indicatorProj`).
2. **Group $C^*$-Hopf algebra structure and finite-quantum-group evaluations**: equips `GroupFunctionAlgebra G` with $\Delta(f)(x, y) = f(xy)$, $\varepsilon(f) = f(1)$, and $(S f)(g) = f(g^{-1})$ (`GroupFunctionAlgebra.instCStarHopfAlgebra`), evaluates the Van Daele Haar state ($\pi_{C(G)}(f) = |G|^{-1}\sum_{g \in G} f(g)$), Haar projection ($\delta_1$), Markov slice operators, Dirac convolution, state probability weights, and support projections (`supportProjection_eq_indicatorProj`), and proves Kawada--Itô's subgroup characterization of group-like projections (`isGroupLikeProj_iff_exists_subgroup`).

**Main declarations**

- `GroupFunctionAlgebra`, `GroupFunctionAlgebra.ofFn`, `GroupFunctionAlgebra.ofFnStarAlgEquiv`, `GroupFunctionAlgebra.ofFnLinearEquiv`, `GroupFunctionAlgebra.delta`, `GroupFunctionAlgebra.deltaBasis`, `GroupFunctionAlgebra.indicatorProj`, `GroupFunctionAlgebra.isStarProjection_indicatorProj`, `GroupFunctionAlgebra.isStarProjection_iff_exists_indicatorProj`.
- `GroupFunctionAlgebra.instCStarHopfAlgebra`, `GroupFunctionAlgebra.comul_delta`, `CStarHopfAlgebra.haarState_groupFunctionAlgebra_apply`, `CStarHopfAlgebra.haarProjection_groupFunctionAlgebra`, `CStarHopfAlgebra.markovSlice_groupFunctionAlgebra_apply`, `WeakDual.conv_groupFunctionAlgebra_delta`, `GroupFunctionAlgebra.supportProjection_eq_indicatorProj`, `GroupFunctionAlgebra.isGroupLikeProj_indicatorProj_subgroup`, `GroupFunctionAlgebra.isGroupLikeProj_iff_exists_subgroup`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing finite-dimensional C*-Hopf algebras, Haar integrals, Peter-Weyl orthogonality, and Plancherel duality. (74 declarations; Van Daele 1994; Van Daele 1996; Dijkhuizen & Koornwinder 1994; Woronowicz 1988)

**Sources**: [Van Daele 1994](https://doi.org/10.1090/s0002-9947-1994-1220906-5), *Multiplier Hopf algebras*; [Van Daele 1996](https://doi.org/10.1006/jabr.1996.0075), *Discrete Quantum Groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Group $C^*$-Hopf Algebras $\mathbb{C}[G]$, Finite Quantum Group Duals, and Pontryagin Duality

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.GroupRealizations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/GroupRealizations.lean) · 66 public theorems · 13 definitions · 1,477 lines

Flags: 1 formalization caveat

Following Van Daele, Woronowicz, Kawada--Itô, and Franz--Skalski, this module constructs the cocommutative group $C^*$-Hopf algebra $\mathbb{C}[G]$ (`MonoidAlgebra ℂ G`), the finite-dual $C^*$-Hopf algebra $\widehat{A}$ (`CStarHopfAlgebra.Dual A`) of any finite-dimensional complex $C^*$-Hopf algebra $A$, and the Pontryagin--Fourier duality isomorphism $\widehat{C(G)} \cong \mathbb{C}[G]$:

1. **Cocommutative group $C^*$-Hopf algebra $\mathbb{C}[G]$ (`MonoidAlgebra ℂ G`)**: induces the reduced $C^*$-norm on `MonoidAlgebra ℂ G` along the faithful Haar GNS left regular representation `MonoidAlgebra.groupLeftRegularRep`, upgrades finite-group algebras to `CStarHopfAlgebra (MonoidAlgebra ℂ G)`, evaluates the Van Daele Haar state and Haar projection, constructs normalized subgroup projections `MonoidAlgebra.subgroupProj` (central iff normal), bridges weak-$*$ states `MonoidAlgebra.posDefFunctional` to `Group.IsPositiveType`, and proves Kawada--Itô's dual subgroup theorem that every group-like projection in $\mathbb{C}[G]$ equals `subgroupProj H` for a unique subgroup $H \le G$ (`MonoidAlgebra.isGroupLikeProj_monoidAlgebra_iff`).
2. **Finite-dual $C^*$-Hopf algebra (`CStarHopfAlgebra.Dual A`) and Pontryagin duality**: wraps `TauCeti.ConvolutionDual ℂ A` as a one-field structure avoiding Mathlib's antipode-free `LinearMap.intrinsicStar`, equips $\widehat{A}$ with the Hopf-dual involution $\varphi^*(a) = \overline{\varphi(S(a^*))}$, $*$-coalgebra compatibility, faithful dual Haar state $\widehat{\pi}(\varphi) = \varphi(\eta_A)$ (`dualHaarFunctional`), and GNS-induced `CStarHopfAlgebra (CStarHopfAlgebra.Dual A)`, evaluates $\pi_{\widehat{A}}$ and $\eta_{\widehat{A}}$, and establishes the canonical $*$-algebra and coalgebra isomorphism `CStarHopfAlgebra.dualGroupFunctionAlgebraStarAlgEquiv : Dual (GroupFunctionAlgebra G) ≃⋆ₐ[ℂ] MonoidAlgebra ℂ G`.

**Main declarations**

- `MonoidAlgebra.groupLeftRegularRep`, `MonoidAlgebra.instCStarHopfAlgebraMonoidAlgebra`, `MonoidAlgebra.groupLeftRegularRep_le_iff`, `CStarHopfAlgebra.haarState_monoidAlgebra_apply`, `CStarHopfAlgebra.haarProjection_monoidAlgebra`.
- `MonoidAlgebra.subgroupProj`, `MonoidAlgebra.isGroupLikeProj_subgroupProj`, `MonoidAlgebra.subgroupProj_bot`, `MonoidAlgebra.subgroupProj_top`, `MonoidAlgebra.subgroupProj_eq_one_iff`, `MonoidAlgebra.subgroupProj_mem_center_iff_normal`.
- `MonoidAlgebra.posDefFunctional`, `MonoidAlgebra.posDefFunctionalEquiv`, `MonoidAlgebra.isPositive_posDefFunctional_iff`, `MonoidAlgebra.posDefFunctional_mem_stateSpace_iff`, `MonoidAlgebra.markovSlice_posDefFunctional_single`, `MonoidAlgebra.posDefFunctional_conv`, `MonoidAlgebra.posDefFunctional_convPow`, `MonoidAlgebra.rieszDensity_posDefFunctional`, `MonoidAlgebra.isGroupLikeProj_monoidAlgebra_iff`.
- `CStarHopfAlgebra.Dual`, `CStarHopfAlgebra.Dual.dualHaarFunctional`, `CStarHopfAlgebra.Dual.isHaarState_dualHaarFunctional`, `CStarHopfAlgebra.Dual.instCStarHopfAlgebra`, `CStarHopfAlgebra.haarState_dual_apply`, `CStarHopfAlgebra.haarProjection_dual_apply`, `CStarHopfAlgebra.dualGroupFunctionAlgebraStarAlgEquiv`, `CStarHopfAlgebra.counit_dualGroupFunctionAlgebraStarAlgEquiv`, `CStarHopfAlgebra.comul_dualGroupFunctionAlgebraStarAlgEquiv`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing finite-dimensional C*-Hopf algebras, Haar integrals, Peter-Weyl orthogonality, and Plancherel duality. (66 declarations; Van Daele 1994; Van Daele 1996; Dijkhuizen & Koornwinder 1994; Woronowicz 1988)

**Sources**: [Van Daele 1994](https://doi.org/10.1090/s0002-9947-1994-1220906-5), *Multiplier Hopf algebras*; [Franz & Skalski 2009](https://doi.org/10.1016/j.jalgebra.2009.05.037), *On idempotent states on quantum groups*; [Van Daele 1996](https://doi.org/10.1006/jabr.1996.0075), *Discrete Quantum Groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Riesz Densities, Van Daele Density Convolution, and Total-Variation Contraction

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.HaarDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/HaarDensity.lean) · 140 public theorems · 8 definitions · 1,350 lines

Following Van Daele, Woronowicz, Simeng Wang, and Freslon, this module develops the noncommutative Riesz density calculus, Hilbert-space adjointness of Markov slice operators, Van Daele's modified density convolution, and $L^1(\pi)$--total-variation contraction on finite-dimensional unital complex $C^*$-Hopf algebras:

1. **Antipode $C^*$-order isometry and Schwarz property of Markov slices**: for any state $\nu \in S(A)$, `CStarHopfAlgebra.markovSlice` is a unital Schwarz map (`CStarHopfAlgebra.isSchwarzMap_markovSlice`), while on finite-dimensional $A$ the involutive $*$-anti-automorphism $S$ preserves the positive cone (`CStarHopfAlgebra.antipode_nonneg_iff`) and the $C^*$-norm (`CStarHopfAlgebra.norm_antipode`).
2. **Riesz densities relative to the Haar state**: `CStarHopfAlgebra.rieszDensityEquiv` and `WeakDual.rieszDensity` identify $\mathrm{WeakDual}\ \mathbb{C}\ A \simeq_{\mathbb{C}} A$ via $\varphi(a) = \pi(a f_\varphi) = \pi(f_\varphi a)$, matching Hermitian functionals with self-adjoint densities, positive functionals with $A_+$, states with unit-integral positive densities, and antipode pullbacks with $S(f_\varphi)$.
3. **$L^2(\pi)$-adjointness of Markov slices and Van Daele density convolution**: strong invariance and traciality yield $\pi(T_\mu(a) b) = \pi(a T_{\mu \circ S}(b))$ (`CStarHopfAlgebra.haarState_markovSlice_mul`) and $(T_\nu)^\dagger = T_{\nu \circ S}$ on $L^2(A, \pi)$ (`CStarHopfAlgebra.haarState_star_markovSlice_mul`, `CStarHopfAlgebra.adjoint_markovSlice_faithfulStateL2`). Van Daele's density convolution `CStarHopfAlgebra.densityConv` satisfies $f_\nu \mathbin{\tilde{\star}} g = T_{\nu \circ S}(g)$ and $f_{\mu \star \nu} = f_\mu \mathbin{\tilde{\star}} f_\nu$ (`WeakDual.rieszDensity_conv`).
4. **Noncommutative $L^1(\pi)$-norm and total-variation contraction**: `CStarHopfAlgebra.absElem`, `CStarHopfAlgebra.l1Norm`, `WeakDual.tvNorm`, and `WeakDual.projDist` satisfy $\|\varphi\|_{\mathrm{TV}} = \frac{1}{2}\|f_\varphi\|_1$ for Hermitian $\varphi$ and $d_{\mathrm{proj}}(\mu, \nu) = \|\mu - \nu\|_{\mathrm{TV}} = \frac{1}{2}\|f_\mu - f_\nu\|_1$ for states $\mu, \nu \in S(A)$, together with Markov convolution contraction in total variation and $L^1(\pi)$ (`WeakDual.tvNorm_conv_sub_le`, `CStarHopfAlgebra.l1Norm_densityConv_le_of_isSelfAdjoint`).

**Main declarations**

- `CStarHopfAlgebra.isSchwarzMap_markovSlice`, `CStarHopfAlgebra.antipode_nonneg`, `CStarHopfAlgebra.antipode_nonneg_iff`, `CStarHopfAlgebra.norm_antipode`.
- `CStarHopfAlgebra.densityFunctional`, `CStarHopfAlgebra.rieszDensityEquiv`, `WeakDual.rieszDensity`, `CStarHopfAlgebra.haarState_mul_rieszDensity`, `CStarHopfAlgebra.haarState_rieszDensity_mul`, `WeakDual.existsUnique_rieszDensity`, `WeakDual.rieszDensity_haarState`, `WeakDual.rieszDensity_counitState`, `WeakDual.forall_map_star_iff_isSelfAdjoint_rieszDensity`, `WeakDual.isPositive_iff_rieszDensity_nonneg`, `WeakDual.mem_stateSpace_iff_rieszDensity`, `WeakDual.rieszDensity_antipodePullback`.
- `CStarHopfAlgebra.haarState_markovSlice_mul`, `CStarHopfAlgebra.haarState_star_markovSlice_mul`, `CStarHopfAlgebra.adjoint_markovSlice_faithfulStateL2`, `CStarHopfAlgebra.densityConv`, `CStarHopfAlgebra.densityConv_rieszDensity_eq_markovSlice_antipodePullback`, `CStarHopfAlgebra.markovSlice_eq_densityConv_antipode_rieszDensity`, `WeakDual.rieszDensity_conv`, `CStarHopfAlgebra.densityConv_assoc`.
- `CStarHopfAlgebra.absElem`, `CStarHopfAlgebra.l1Norm`, `WeakDual.nonempty_image_norm_closedBall`, `WeakDual.bddAbove_image_norm_closedBall`, `WeakDual.tvNorm`, `WeakDual.tvNorm_eq_half_norm_toStrongDual`, `WeakDual.tvNorm_nonneg`, `WeakDual.tvNorm_sub_comm`, `WeakDual.tvNorm_smul`, `WeakDual.tvNorm_add_le`, `WeakDual.norm_apply_le_two_mul_tvNorm_of_norm_le_one`, `WeakDual.nonempty_image_sub_isStarProjection`, `WeakDual.bddAbove_image_sub_isStarProjection`, `WeakDual.projDist`, `WeakDual.projDist_nonneg`, `WeakDual.projDist_comm`, `WeakDual.norm_sub_apply_le_projDist`, `WeakDual.projDist_triangle`, `WeakDual.projDist_le_tvNorm_sub_of_apply_one_eq`, `WeakDual.tvNorm_eq_half_l1Norm_rieszDensity`, `WeakDual.projDist_eq_tvNorm_sub_of_mem_stateSpace`, `WeakDual.projDist_eq_half_l1Norm_rieszDensity_sub_of_mem_stateSpace`, `WeakDual.tvNorm_conv_sub_le`, `CStarHopfAlgebra.l1Norm_densityConv_le_of_isSelfAdjoint`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing finite-dimensional C*-Hopf algebras, Haar integrals, Peter-Weyl orthogonality, and Plancherel duality. (140 declarations; Van Daele 1994; Van Daele 1996; Dijkhuizen & Koornwinder 1994; Woronowicz 1988)

**Sources**: [Van Daele 1994](https://doi.org/10.1090/s0002-9947-1994-1220906-5), *Multiplier Hopf algebras*; [Van Daele 1996](https://doi.org/10.1006/jabr.1996.0075), *Discrete Quantum Groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Group-Like Projections, Idempotent States, Subgroup Corners, and Cesàro Limits

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.IdempotentState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/IdempotentState.lean) · 89 public theorems · 13 definitions · 1,420 lines

Following Franz--Skalski, Landstad--Van Daele, Woronowicz, and Franz--Gohm, this module classifies idempotent states on finite-dimensional unital complex $C^*$-Hopf algebras via group-like $*$-projections, characterizes central group-like projections and quantum subgroup corners, and establishes Cesàro convergence of convolution powers to an idempotent state:

1. **Group-like projections and Franz--Skalski bijection**: `CStarHopfAlgebra.IsGroupLikeProj` and `WeakDual.IsIdempotentState` correspond bijectively via `idempotentStateEquivGroupLikeProj`.
2. **Central group-like projections and subgroup corners**: `IsGroupLikeProj.mem_center_tfae`, quotient `CStarHopfAlgebra` structure on `SubgroupCorner` via `subgroupCornerProj`, and converse `existsUnique_central_isGroupLikeProj_of_surjective`.
3. **Franz--Gohm Cesàro limit of convolution powers**: Cesàro averages of convolution powers converge weak-$*$ to the idempotent state `WeakDual.cesaroLimitState`.

**Main declarations**

- `CStarHopfAlgebra.IsGroupLikeProj`, `CStarHopfAlgebra.isGroupLikeProj_one`, `CStarHopfAlgebra.isGroupLikeProj_haarProjection`, `CStarHopfAlgebra.isGroupLikeProj_tfae`, `CStarHopfAlgebra.IsGroupLikeProj.counit_eq_one`, `CStarHopfAlgebra.IsGroupLikeProj.antipode_eq_self`.
- `WeakDual.IsIdempotentState`, `WeakDual.isIdempotentState_haarState`, `WeakDual.isIdempotentState_counitState`, `CStarHopfAlgebra.IsGroupLikeProj.idempotentState`, `CStarHopfAlgebra.IsGroupLikeProj.supportProjection_idempotentState`, `CStarHopfAlgebra.IsGroupLikeProj.isIdempotentState_idempotentState`, `WeakDual.isIdempotentState_iff_markovSlice_comp_self`, `WeakDual.IsIdempotentState.antipodePullback_eq_self`, `WeakDual.IsIdempotentState.rieszDensity_eq`, `WeakDual.IsIdempotentState.isGroupLikeProj_supportProjection`, `WeakDual.IsIdempotentState.eq_idempotentState`, `CStarHopfAlgebra.idempotentStateEquivGroupLikeProj`.
- `CStarHopfAlgebra.IsGroupLikeProj.mem_center_tfae`, `CStarHopfAlgebra.SubgroupCorner`, `CStarHopfAlgebra.subgroupCornerProj`, `CStarHopfAlgebra.existsUnique_central_isGroupLikeProj_of_surjective`.
- `WeakDual.cesaroLimitState`, `WeakDual.tendsto_cesaro_convPow_Icc`, `WeakDual.conv_cesaroLimitState`, `WeakDual.isIdempotentState_cesaroLimitState`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing group-like projections and idempotent states in finite C*-Hopf algebras. (89 declarations; Franz & Skalski 2009; Salmi & Skalski 2011; Daws, Kasprzak, Skalski & Sołtan 2012; Kalantar, Kasprzak & Skalski 2016)

**Sources**: [Franz & Skalski 2009](https://doi.org/10.1016/j.jalgebra.2009.05.037), *On idempotent states on quantum groups*; [Salmi & Skalski 2011](https://doi.org/10.1093/qmath/har023), *Idempotent States on Locally Compact Quantum Groups*; [Daws, Kasprzak, Skalski & Sołtan 2012](https://doi.org/10.1016/j.aim.2012.09.002), *Closed quantum subgroups of locally compact quantum groups*; [Kalantar, Kasprzak & Skalski 2016](https://doi.org/10.1016/j.aim.2016.08.010), *Open quantum subgroups of locally compact quantum groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Peter--Weyl Theory, Schur Orthogonality, Characters, and Plancherel Formula

`PaperLib.Analysis.LocallyCompactQuantumGroups.FiniteQuantumGroup.Plancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FiniteQuantumGroup/Plancherel.lean) · 78 public theorems · 15 definitions · 1,332 lines

Following Woronowicz, Van Daele, and Diaconis--Shahshahani, this module develops the finite quantum group Peter--Weyl and Fourier--Plancherel theory on finite-dimensional unital complex $C^*$-Hopf algebras:

1. **Linear reductivity and canonical irreducible index**: every finite-dimensional complex $C^*$-Hopf algebra $A$ is linearly reductive (`CStarHopfAlgebra.isLinearlyReductive`) via Haar unitarization (`TauCeti.Comodule.exists_basis_coefficientMatrix_mem_unitary`). The subtype `CStarHopfAlgebra.Irreducible A` of simple matrix-coefficient submodules of $A$ is finite, and each $\alpha \in \mathrm{Irr}(A)$ has positive dimension `CStarHopfAlgebra.irrepDim` ($d_\alpha \ge 1$, $\sum_\alpha d_\alpha^2 = \dim_{\mathbb{C}} A$) and a unitary coefficient matrix `CStarHopfAlgebra.irrepMatrix` spanning $\alpha$.
2. **Trivial irreducible representation**: `CStarHopfAlgebra.trivialIrreducible A` realizes the unit line $\mathbb{C} 1_A$ inside `Irreducible A` with `irrepDim = 1` and `irrepMatrix = 1`.
3. **Schur orthogonality and Peter--Weyl orthonormal basis**: Haar invariance and Schur's lemma over $\mathbb{C}$ yield $\pi((u^\alpha_{i,j})^* u^\beta_{r,s}) = \delta_{\alpha,\beta} \delta_{i,r}\delta_{j,s} d_\alpha^{-1}$ (`CStarHopfAlgebra.haarState_star_irrepMatrix_mul`), making $\{\sqrt{d_\alpha}\,u^\alpha_{i,j}\}$ an `OrthonormalBasis` of $L^2(A, \pi)$ (`CStarHopfAlgebra.peterWeylOrthonormalBasis`).
4. **Characters, central character subspace, quantum Fourier transform, and Plancherel**: `CStarHopfAlgebra.irrepChar` forms an orthonormal basis of `CStarHopfAlgebra.centralAlgebra A`, while `WeakDual.fourierTransform` turns functional convolution into matrix multiplication (`WeakDual.fourierTransform_conv`), satisfies the Plancherel identity (`WeakDual.plancherel_rieszDensity`) and the Diaconis--Shahshahani random-walk $L^2$-identity (`WeakDual.re_haarState_star_rieszDensity_convPow_sub_one`), and diagonalizes central character densities (`WeakDual.fourierTransform_of_rieszDensity_eq_sum_irrepChar`).

**Main declarations**

- `CStarHopfAlgebra.isCompletelyReducible_comodule`, `CStarHopfAlgebra.isLinearlyReductive`, `CStarHopfAlgebra.Irreducible`, `CStarHopfAlgebra.isInternal_irreducible`, `CStarHopfAlgebra.instFiniteIrreducible`, `CStarHopfAlgebra.instFintypeIrreducible`, `CStarHopfAlgebra.irrepDim`, `CStarHopfAlgebra.irrepDim_pos`, `CStarHopfAlgebra.one_le_irrepDim`, `CStarHopfAlgebra.irrepDim_sq`, `CStarHopfAlgebra.sum_irrepDim_sq`, `CStarHopfAlgebra.irrepMatrix`, `CStarHopfAlgebra.irrepMatrix_mem_unitary`, `CStarHopfAlgebra.comul_irrepMatrix`, `CStarHopfAlgebra.counit_irrepMatrix`, `CStarHopfAlgebra.antipode_irrepMatrix`, `CStarHopfAlgebra.span_range_irrepMatrix`.
- `CStarHopfAlgebra.trivialIrreducible`, `CStarHopfAlgebra.irrepDim_trivialIrreducible`, `CStarHopfAlgebra.irrepMatrix_trivialIrreducible`.
- `CStarHopfAlgebra.haarState_star_irrepMatrix_mul_of_ne`, `CStarHopfAlgebra.haarState_star_irrepMatrix_mul_self`, `CStarHopfAlgebra.haarState_star_irrepMatrix_mul`, `CStarHopfAlgebra.haarState_irrepMatrix`, `CStarHopfAlgebra.peterWeylOrthonormalBasis`, `CStarHopfAlgebra.peterWeylBasis`, `CStarHopfAlgebra.eq_sum_irrepMatrix`.
- `CStarHopfAlgebra.irrepChar`, `CStarHopfAlgebra.irrepChar_trivialIrreducible`, `CStarHopfAlgebra.counit_irrepChar`, `CStarHopfAlgebra.haarState_star_irrepChar_mul_irrepChar`, `CStarHopfAlgebra.haarState_irrepChar`, `CStarHopfAlgebra.linearIndependent_irrepChar`, `CStarHopfAlgebra.centralAlgebra`, `CStarHopfAlgebra.irrepCharBasis`.
- `WeakDual.fourierTransform`, `WeakDual.fourierTransform_counitState`, `WeakDual.fourierTransform_haarState`, `WeakDual.fourierTransform_trivialIrreducible`, `WeakDual.fourierTransform_conv`, `WeakDual.fourierTransform_convPow`, `WeakDual.rieszDensity_eq_sum_fourierTransform`, `WeakDual.haarState_star_rieszDensity_mul_rieszDensity`, `WeakDual.plancherel_rieszDensity`, `WeakDual.re_haarState_star_rieszDensity_convPow_sub_one`, `WeakDual.fourierTransform_of_rieszDensity_eq_sum_irrepChar`, `WeakDual.re_haarState_star_rieszDensity_convPow_sub_one_of_central`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing finite-dimensional C*-Hopf algebras, Haar integrals, Peter-Weyl orthogonality, and Plancherel duality. (78 declarations; Van Daele 1994; Van Daele 1996; Dijkhuizen & Koornwinder 1994; Woronowicz 1988)

**Sources**: [Van Daele 1994](https://doi.org/10.1090/s0002-9947-1994-1220906-5), *Multiplier Hopf algebras*; [Van Daele 1996](https://doi.org/10.1006/jabr.1996.0075), *Discrete Quantum Groups*; [Dijkhuizen & Koornwinder 1994](https://doi.org/10.1007/bf00761142), *CQG algebras: A direct algebraic approach to compact quantum groups*; [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. TwistedSU(N) groups*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Fubini Hilbert Tensor Unitary and Product-Measure Functoriality

`PaperLib.Analysis.LocallyCompactQuantumGroups.FubiniTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FubiniTensor/Basic.lean) · 27 public theorems · 3 definitions · 600 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module constructs the canonical Fubini Hilbert tensor unitary identifying the completed Hilbert tensor product `HilbertTensor 𝕜 (Lp 𝕜 2 μ) (Lp 𝕜 2 ν)` with `Lp 𝕜 2 (μ.prod ν)` on `SigmaFinite` measures, establishes density of elementary pointwise products, proves measure-preserving pullback functoriality, swap coherence, and monoidal associator coherence, and provides a `[Nontrivial]` entangled witness on `Fin 2`.

**Main declarations**

- `MeasureTheory.L2.prodMul_indicatorConstLp_one`, `MeasureTheory.L2.eq_zero_of_forall_inner_prodMul_eq_zero`, `MeasureTheory.L2.topologicalClosure_span_range_prodMul`, `MeasureTheory.L2.dense_span_range_prodMul`, `HilbertTensor.denseRange_fubiniTensorAlgebraicIsometry`: indicator rectangle products, vanishing of the orthogonal complement of elementary tensors, and norm density of the pure-tensor span on `SigmaFinite` measures.
- `MeasureTheory.L2.compMeasurePreserving_prodMap_prodMul`, `MeasureTheory.L2.compMeasurePreserving_swap_prodMul`, `MeasureTheory.L2.compMeasurePreserving_prodAssoc_prodMul`, `MeasureTheory.Lp.compMeasurePreserving_congr_eq`: measure-preserving pullback identities for elementary pointwise products and congruence under equality of measure-preserving maps.
- `MeasureTheory.L2.exists_entangled_not_prodMul_fin_two`: `[Nontrivial]` entangled witness on `Fin 2` with counting measure demonstrating that `fubiniIsometry` requires span and completion beyond elementary pointwise products.
- `HilbertTensor.fubiniTensorAlgebraicIsometry`, `HilbertTensor.fubiniTensorEmbedding`: the algebraic tensor linear isometry `(Lp 𝕜 2 μ ⊗[𝕜] Lp 𝕜 2 ν) →ₗᵢ[𝕜] Lp 𝕜 2 (μ.prod ν)` and its completed linear isometric embedding on `SFinite` measures.
- `HilbertTensor.fubiniIsometry`, `HilbertTensor.fubiniIsometry_tmul`, `HilbertTensor.fubiniIsometry_symm_prodMul`, `HilbertTensor.coeFn_fubiniIsometry_tmul`, `HilbertTensor.eq_fubiniIsometry_of_tmul`, `HilbertTensor.eq_toContinuousLinearMap_fubiniIsometry_of_tmul`: the Fubini Hilbert tensor unitary `HilbertTensor 𝕜 (Lp 𝕜 2 μ) (Lp 𝕜 2 ν) ≃ₗᵢ[𝕜] Lp 𝕜 2 (μ.prod ν)` and its uniqueness.
- `HilbertTensor.fubiniIsometry_comp_mapL_compMeasurePreserving`, `HilbertTensor.fubiniIsometry_congrIsometry_compMeasurePreservingEquiv`, `HilbertTensor.commIsometry_trans_fubiniIsometry`, `HilbertTensor.assocIsometry_fubiniIsometry`: measure-preserving pullback functoriality, swap coherence, and associator coherence with `MeasurableEquiv.prodAssoc`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Fubini unitary isometries identification of L2 product measures with Hilbert tensor products. (27 declarations; Kustermans & Vaes 2000; Kustermans & Vaes 2003; Baaj & Skandalis 1993)

**Sources**: [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Kustermans & Vaes 2003](https://doi.org/10.7146/math.scand.a-14394), *Locally compact quantum groups in the von Neumann algebraic setting*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Threefold Fubini Hilbert Tensor Unitary and Sweedler Leg Conjugation

`PaperLib.Analysis.LocallyCompactQuantumGroups.FubiniTensor.Threefold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/FubiniTensor/Threefold.lean) · 14 public theorems · 1 definitions · 639 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module constructs the right-associated threefold Fubini Hilbert tensor unitary `HilbertTensor 𝕜 (Lp 𝕜 2 μ) (HilbertTensor 𝕜 (Lp 𝕜 2 ν) (Lp 𝕜 2 κ)) ≃ₗᵢ[𝕜]` `Lp 𝕜 2 (μ.prod (ν.prod κ))` on `SigmaFinite` measures, establishes its pure-tensor evaluations, `swap23` coherence, and measure-preserving leg-action maps, and proves conjugation formulas for `leg12`, `leg23`, and `leg13` (and their isometric equivalence counterparts `leg12Isometry`, `leg23Isometry`, and `leg13Isometry`) of transported measure-preserving pullbacks.

**Main declarations**

- `HilbertTensor.fubiniThreeIsometry`, `HilbertTensor.fubiniThreeIsometry_def`, `HilbertTensor.fubiniThreeIsometry_tmul`, `HilbertTensor.fubiniThreeIsometry_symm_prodMul`, `HilbertTensor.coeFn_fubiniThreeIsometry_tmul`: the right-associated threefold Fubini unitary, pure-tensor evaluations, inverse formula, and almost-everywhere representative.
- `HilbertTensor.measurePreserving_leg12Map`, `HilbertTensor.measurePreserving_leg23Map`, `HilbertTensor.measurePreserving_leg13Map`: measure-preserving threefold coordinate leg actions induced by binary measure-preserving maps on product spaces.
- `HilbertTensor.swap23_trans_fubiniThreeIsometry`: coherence of `HilbertTensor.swap23` with `fubiniThreeIsometry` and pullback along `Prod.map id Prod.swap`.
- `HilbertTensor.fubiniThreeIsometry_conj_leg12_compMeasurePreserving`, `HilbertTensor.fubiniThreeIsometry_conj_leg23_compMeasurePreserving`, `HilbertTensor.fubiniThreeIsometry_conj_leg13_compMeasurePreserving`: continuous linear operator conjugation formulas transporting `leg12`, `leg23`, and `leg13` of measure-preserving pullbacks into `Lp.compMeasurePreserving` along the corresponding threefold coordinate leg actions.
- `HilbertTensor.fubiniThreeIsometry_leg12Isometry_compMeasurePreservingEquiv`, `HilbertTensor.fubiniThreeIsometry_leg23Isometry_compMeasurePreservingEquiv`, `HilbertTensor.fubiniThreeIsometry_leg13Isometry_compMeasurePreservingEquiv`: linear isometric equivalence leg conjugation formulas for almost-everywhere invertible measure-preserving pullbacks.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Fubini unitary isometries identification of L2 product measures with Hilbert tensor products. (14 declarations; Kustermans & Vaes 2000; Kustermans & Vaes 2003; Baaj & Skandalis 1993)

**Sources**: [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Kustermans & Vaes 2003](https://doi.org/10.7146/math.scand.a-14394), *Locally compact quantum groups in the von Neumann algebraic setting*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*


### Haar Multiplicative Unitaries, Spatial Coproduct Intertwining, and Reduced $C^*$-Algebras

`PaperLib.Analysis.LocallyCompactQuantumGroups.HaarUnitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/HaarUnitary.lean) · 38 public theorems · 9 definitions · 911 lines

Following Dijkhuizen--Koornwinder, Van Daele, Woronowicz, and Baaj--Skandalis, this module constructs the Haar multiplicative unitary $W_\varphi$ of an algebraic compact quantum group on its completed GNS Hilbert space $\mathcal{H}_\varphi$, proves spatial coproduct intertwining and exact finite Fourier-slice inversion, and identifies the right-leg norm-closed slice algebra $A_R(W_\varphi)$ with the reduced $C^*$-algebra $\overline{\pi_\varphi(A)}^{\|\cdot\|}$:

- `TauCeti.StarPositiveFunctional.haarAlgebraicUnitary`, `TauCeti.StarPositiveFunctional.haarUnitaryIsometry`, and `TauCeti.StarPositiveFunctional.haarUnitary`: for any algebraically positive right-invariant integral $\varphi$ on a complex Hopf $*$-algebra $A$, Hopf's right-cancellation equivalence $a \otimes b \mapsto \Delta(a)(1 \otimes b)$ descends unconditionally to a surjective linear isometric equivalence on $\mathcal{H}_\varphi^0 \otimes_{\mathbb{C}} \mathcal{H}_\varphi^0$ whose completion $W_\varphi$ is a multiplicative unitary on $\mathcal{H}_\varphi$ fixing $\widehat{\Lambda}_\varphi(1_A) \mathbin{\widehat{\otimes}} \xi$ for all $\xi \in \mathcal{H}_\varphi$.
- `TauCeti.StarPositiveFunctional.haarTensorRepresentation` and `TauCeti.StarPositiveFunctional.leftSpatialComul_haarUnitary_haarRepresentation`: the unital $*$-representation $\pi_\varphi \mathbin{\widehat{\otimes}} \pi_\varphi$ and spatial coproduct intertwining $\widehat{\Delta}_{W_\varphi}(\pi_\varphi(a)) = (\pi_\varphi \mathbin{\widehat{\otimes}} \pi_\varphi)(\Delta(a))$.
- `TauCeti.StarPositiveFunctional.leftSlice_hilbertClassMap_haarUnitary`, `TauCeti.StarPositiveFunctional.IsHaarState.haarRepresentation_eq_sum_leftSlice_haarUnitary`, `TauCeti.StarPositiveFunctional.haarReducedCStarAlgebra`, and `TauCeti.StarPositiveFunctional.IsHaarState.closure_range_haarRepresentation_eq_rightLegClosure`: GNS right-leg slices lie in $\pi_\varphi(A)$, every $\pi_\varphi(a)$ is recovered by an exact finite sum of GNS right-leg slices of $W_\varphi$, and $\overline{\pi_\varphi(A)}^{\|\cdot\|} = A_R(W_\varphi)$ upgrades $A_R(W_\varphi)$ to `φ.haarReducedCStarAlgebra`.
- Non-abelian witnesses on `MonoidAlgebra ℂ (Equiv.Perm (Fin 3))` ($W_\varphi \neq 1$).

**Main declarations**

- `TauCeti.StarPositiveFunctional.hilbertTensorClassMap`, `TauCeti.StarPositiveFunctional.haarAlgebraicUnitary`, `TauCeti.StarPositiveFunctional.haarUnitaryIsometry`, `TauCeti.StarPositiveFunctional.haarUnitary`.
- `TauCeti.StarPositiveFunctional.haarUnitary_tmul_hilbertClassMap`, `TauCeti.StarPositiveFunctional.adjoint_haarUnitary_tmul_hilbertClassMap`, `TauCeti.StarPositiveFunctional.haarUnitary_tmul_hilbertCyclicVector`, `TauCeti.StarPositiveFunctional.isPentagon_haarUnitary`, `TauCeti.StarPositiveFunctional.isMultiplicativeUnitary_haarUnitary`, `TauCeti.StarPositiveFunctional.IsHaarState.isMultiplicativeUnitary_haarUnitary`.
- `TauCeti.StarPositiveFunctional.haarTensorRepresentation`, `TauCeti.StarPositiveFunctional.leftSpatialComul_haarUnitary_haarRepresentation`, `TauCeti.StarPositiveFunctional.leftSpatialComul_haarUnitary_haarRepresentation_eq_sum`.
- `TauCeti.StarPositiveFunctional.leftSlice_hilbertClassMap_haarUnitary`, `TauCeti.StarPositiveFunctional.leftSlice_hilbertClassMap_haarUnitary_eq_sum`, `TauCeti.StarPositiveFunctional.haarReducedCStarAlgebra`, `TauCeti.StarPositiveFunctional.instCStarAlgebraHaarReducedCStarAlgebra`, `TauCeti.StarPositiveFunctional.IsHaarState.haarRepresentation_eq_sum_leftSlice_haarUnitary`, `TauCeti.StarPositiveFunctional.IsHaarState.haarRepresentation_mem_rightLegSpan`, `TauCeti.StarPositiveFunctional.IsHaarState.range_haarRepresentation_le_rightLegSpan`, `TauCeti.StarPositiveFunctional.IsHaarState.rightLegClosure_eq_haarReducedCStarAlgebra`, `TauCeti.StarPositiveFunctional.IsHaarState.closure_range_haarRepresentation_eq_rightLegClosure`.
- `MonoidAlgebra.haarUnitary_ne_one`, `MonoidAlgebra.haarUnitary_permFin3_ne_one`, `MonoidAlgebra.isMultiplicativeUnitary_haarUnitary_permFin3`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing GNS Haar unitary construction and pentagon multiplicative unitary properties. (39 declarations; Woronowicz 1987; Baaj & Skandalis 1993; Kustermans & Vaes 2000; Van Daele 2014)

**Sources**: [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Van Daele 2014](https://doi.org/10.3842/sigma.2014.082), *Locally Compact Quantum Groups. A von Neumann Algebra Approach*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Completed Hilbert Tensor Products, Functoriality, and Symmetric Monoidal Coherence

`PaperLib.Analysis.LocallyCompactQuantumGroups.HilbertTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/HilbertTensor/Basic.lean) · 86 public theorems · 15 definitions · 732 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module constructs the completed Hilbert tensor product `HilbertTensor 𝕜 E F` of inner product spaces, establishes pure-tensor calculus, norm density, continuous-linear and inner-product extensionality, bounded and isometric tensor functoriality, Hilbert-space adjoint compatibility, unital `⋆`-algebra factor embeddings, symmetric braiding, scalar unitors, and Mac Lane's pentagon-coherent completed associator without finite-dimensionality or factor-completeness hypotheses.

**Main declarations**

- `HilbertTensor`, `HilbertTensor.tmul`, `HilbertTensor.tmulRight`, `HilbertTensor.tmulLeft`: the uniform metric completion of `E ⊗[𝕜] F`, completed pure tensors, and bounded pure-tensor insertion operators.
- `HilbertTensor.dense_span_tmul`, `HilbertTensor.hom_ext`, `HilbertTensor.ext_inner_tmul_left`, `HilbertTensor.ext_inner_tmul_right`: norm density of the pure-tensor span and continuous-linear / inner-product extensionality principles.
- `HilbertTensor.mapL`, `HilbertTensor.adjoint_mapL`, `HilbertTensor.includeLeftStarAlgHom`, `HilbertTensor.includeRightStarAlgHom`, `HilbertTensor.congrIsometry`: completed bounded and isometric tensor functoriality, Hilbert-space adjoint compatibility, and unital `⋆`-algebra factor embeddings.
- `HilbertTensor.commIsometry`, `HilbertTensor.lidCompletionIsometry`, `HilbertTensor.ridCompletionIsometry`, `HilbertTensor.lidIsometry`, `HilbertTensor.ridIsometry`, `HilbertTensor.nonempty_lidEquiv_iff_completeSpace`, `HilbertTensor.nonempty_ridEquiv_iff_completeSpace`, `HilbertTensor.denseRange_mapIsometry`, `HilbertTensor.assocIsometry`, `HilbertTensor.assocIsometry_pentagon`: symmetric monoidal isometries, completeness characterization of scalar unitors, dense-range tensor isometries, and Mac Lane's pentagon identity without finite-dimensionality hypotheses.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Hilbert tensor products, Sweedler leg placements, and slice functionals. (86 declarations; Murphy 1997; Frank 1999; Baaj & Skandalis 1993)

**Sources**: [Murphy 1997](https://doi.org/10.1017/s0013091500023804), *Positive definite kernels and Hilbert C*-modules*; [Frank 1999](https://doi.org/10.1023/a:1009729204027), *Geometrical Aspects of Hilbert C*-modules*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*


### Sweedler Leg Placements and Threefold Swap Isometries

`PaperLib.Analysis.LocallyCompactQuantumGroups.HilbertTensor.Leg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/HilbertTensor/Leg.lean) · 76 public theorems · 12 definitions · 671 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module defines the threefold swap isometric equivalences `swap12`, `swap23`, and `swap13`, the Sweedler leg placements `leg12`, `leg23`, and `leg13` (together with their isometric and unital `⋆`-algebra homomorphism versions) on right-associated threefold completed Hilbert tensor products `HilbertTensor 𝕜 E (HilbertTensor 𝕜 F G)`, and establishes contractivity, pure-tensor and factorizable evaluations, swap presentations, `swap13` leg conjugation, and disjoint-leg commutativity.

**Main declarations**

- `HilbertTensor.swap12`, `HilbertTensor.swap23`, `HilbertTensor.swap13`: threefold $(1, 2)$, $(2, 3)$, and $(1, 3)$-order-reversal isometric equivalences on right-associated threefold completed tensor products.
- `HilbertTensor.leg12`, `HilbertTensor.leg23`, `HilbertTensor.leg13`, `HilbertTensor.leg12_tmul`, `HilbertTensor.leg23_tmul`, `HilbertTensor.leg13_tmul`, `HilbertTensor.leg13_eq_swap12_conj`: Sweedler leg placements, pure-tensor evaluations, and the alternative $(1, 2)$-swap presentation of `leg13`.
- `HilbertTensor.leg12Isometry`, `HilbertTensor.leg23Isometry`, `HilbertTensor.leg13Isometry`, `HilbertTensor.leg12StarAlgHom`, `HilbertTensor.leg23StarAlgHom`, `HilbertTensor.leg13StarAlgHom`: isometric leg equivalences and bundled contractive unital `⋆`-algebra homomorphisms.
- `HilbertTensor.norm_leg12_le`, `HilbertTensor.norm_leg23_le`, `HilbertTensor.norm_leg13_le`, `HilbertTensor.leg12_mapL`, `HilbertTensor.leg23_mapL`, `HilbertTensor.leg13_mapL`, `HilbertTensor.swap13_conj_leg12`, `HilbertTensor.swap13_conj_leg23`, `HilbertTensor.swap13_conj_leg13`, `HilbertTensor.leg12_mapL_id_comm_leg23`, `HilbertTensor.leg23_id_mapL_comm_leg12`, `HilbertTensor.leg23_mapL_id_comm_leg13`: contractivity, factorizable leg evaluations, `swap13` leg conjugation, and disjoint-leg commutativity.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Hilbert tensor products, Sweedler leg placements, and slice functionals. (76 declarations; Murphy 1997; Frank 1999; Baaj & Skandalis 1993)

**Sources**: [Murphy 1997](https://doi.org/10.1017/s0013091500023804), *Positive definite kernels and Hilbert C*-modules*; [Frank 1999](https://doi.org/10.1023/a:1009729204027), *Geometrical Aspects of Hilbert C*-modules*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*


### Normal Vector-Functional Slices, Fubini Leg-Slice Calculus, and Non-Degeneracy Witnesses

`PaperLib.Analysis.LocallyCompactQuantumGroups.HilbertTensor.Slice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/HilbertTensor/Slice.lean) · 47 public theorems · 2 definitions · 505 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module develops left- and right-leg normal vector-functional slices `leftSlice` and `rightSlice` on completed Hilbert tensor products, proves their matrix-coefficient characterizations, norm bounds, adjoint compatibility, flip duality, bimodule equivariance, faithfulness, and fourfold Fubini leg-slice identities, and provides explicit sharpness and non-degeneracy witnesses on `lp (fun _ : ℕ ↦ 𝕜) 2` and `EuclideanSpace 𝕜 (Fin 2)`.

**Main declarations**

- `HilbertTensor.leftSlice`, `HilbertTensor.rightSlice`, `HilbertTensor.inner_leftSlice_apply`, `HilbertTensor.inner_rightSlice_apply`, `HilbertTensor.eq_leftSlice_iff`, `HilbertTensor.eq_rightSlice_iff`: normal vector-functional leg slices and their matrix-coefficient characterizations.
- `HilbertTensor.norm_leftSlice_le`, `HilbertTensor.norm_rightSlice_le`, `HilbertTensor.adjoint_leftSlice`, `HilbertTensor.adjoint_rightSlice`, `HilbertTensor.leftSlice_conj_commIsometry`, `HilbertTensor.leftSlice_mapL`, `HilbertTensor.rightSlice_mapL`, `HilbertTensor.eq_zero_iff_forall_leftSlice_eq_zero`, `HilbertTensor.eq_zero_iff_forall_rightSlice_eq_zero`, `HilbertTensor.leftSlice_mapL_comp_comp_mapL`, `HilbertTensor.rightSlice_mapL_comp_comp_mapL`: boundedness, adjoint compatibility, flip duality, factorized evaluations, faithfulness, and bimodule equivariance.
- `HilbertTensor.leftSlice_leg13_comp_leg23`, `HilbertTensor.leftSlice_leg23_comp_leg13`, `HilbertTensor.rightSlice_conj_assocIsometry_leg12_comp_leg13`, `HilbertTensor.rightSlice_conj_assocIsometry_leg13_comp_leg12`: Fubini leg-slice identities.
- `HilbertTensor.exists_not_nonempty_lidEquiv`, `HilbertTensor.commIsometry_ne_refl_euclideanSpace_fin_two`, `HilbertTensor.exists_leftSlice_witnesses_euclideanSpace_fin_two`, `HilbertTensor.leg12_commIsometry_comp_leg23_ne_euclideanSpace_fin_two`: completeness sharpness counterexample on `lp (fun _ : ℕ ↦ 𝕜) 2` and `[Nontrivial]` non-degeneracy witnesses on `EuclideanSpace 𝕜 (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing Hilbert tensor products, Sweedler leg placements, and slice functionals. (47 declarations; Murphy 1997; Frank 1999; Baaj & Skandalis 1993)

**Sources**: [Murphy 1997](https://doi.org/10.1017/s0013091500023804), *Positive definite kernels and Hilbert C*-modules*; [Frank 1999](https://doi.org/10.1023/a:1009729204027), *Geometrical Aspects of Hilbert C*-modules*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Lance 1995](https://doi.org/10.1017/cbo9780511526206), *Hilbert C*-Modules*; [Blackadar 2006](https://doi.org/10.1007/3-540-28517-2), *Operator Algebras*


### Pentagon Equation, Multiplicative Unitaries, and Flipped Dual Operators

`PaperLib.Analysis.LocallyCompactQuantumGroups.MultiplicativeUnitary.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/MultiplicativeUnitary/Basic.lean) · 38 public theorems · 4 definitions · 411 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module introduces the Baaj--Skandalis pentagon equation $W_{12}\,W_{13}\,W_{23} = W_{23}\,W_{12}$ and multiplicative unitaries on completed Hilbert tensor squares `HilbertTensor 𝕜 H H`, establishes unitary pentagon reformulations and isometric transport across `LinearIsometryEquiv`, and develops the involutive flipped dual operator $\widehat{W} = \Sigma_{H, H}\,W^*\,\Sigma_{H, H}$ together with its duality equivalence for multiplicative unitaries.

**Main declarations**

- `HilbertTensor.IsPentagon`, `HilbertTensor.isPentagon_iff`, `HilbertTensor.isPentagon_iff_mul`, `HilbertTensor.IsPentagon.congr`, `HilbertTensor.isPentagon_congr_iff`: the Baaj--Skandalis pentagon equation, basic evaluations on `id`/`1`/`0`, and transport across linear isometric equivalences.
- `HilbertTensor.IsMultiplicativeUnitary`, `HilbertTensor.isMultiplicativeUnitary_iff`, `HilbertTensor.IsMultiplicativeUnitary.norm_eq_one`, `HilbertTensor.isMultiplicativeUnitary_id`, `HilbertTensor.toContinuousLinearMap_mem_unitary`, `HilbertTensor.isMultiplicativeUnitary_toContinuousLinearMap_iff`, `HilbertTensor.IsMultiplicativeUnitary.congr`, `HilbertTensor.isMultiplicativeUnitary_congr_iff`: multiplicative unitaries, operator-norm unity on nontrivial spaces, isometric equivalence characterization, and transport.
- `HilbertTensor.isPentagon_iff_leg23_comp_leg12_comp_leg23_adjoint`, `HilbertTensor.isPentagon_iff_leg12_adjoint_comp_leg23_comp_leg12`, `HilbertTensor.IsMultiplicativeUnitary.leg23_comp_leg12_comp_leg23_adjoint`, `HilbertTensor.IsMultiplicativeUnitary.leg12_adjoint_comp_leg23_comp_leg12`: unitary reformulations of the pentagon equation.
- `HilbertTensor.dualFlip`, `HilbertTensor.dualFlipEquiv`, `HilbertTensor.dualFlip_dualFlip`, `HilbertTensor.dualFlipEquiv_dualFlipEquiv`, `HilbertTensor.dualFlip_mem_unitary_iff`, `HilbertTensor.isPentagon_dualFlip_iff_adjoint`, `HilbertTensor.isPentagon_dualFlip_iff`, `HilbertTensor.isMultiplicativeUnitary_dualFlip_iff`: involutive flipped duality $\widehat{W} = \Sigma W^* \Sigma$ and preservation of unitarity, the pentagon equation, and the multiplicative-unitary property.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing pentagon equation, multiplicative unitaries, spatial comultiplication, and leg Banach algebras. (38 declarations; Baaj & Skandalis 1993; Sołtan & Woronowicz 2007; Kustermans & Vaes 2000; Van Daele 2014)

**Sources**: [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Sołtan & Woronowicz 2007](https://doi.org/10.1016/j.jfa.2007.07.006), *From multiplicative unitaries to quantum groups II*; [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Van Daele 2014](https://doi.org/10.3842/sigma.2014.082), *Locally Compact Quantum Groups. A von Neumann Algebra Approach*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Spatial Comultiplications, Coassociativity, and Canonical Separation Witnesses

`PaperLib.Analysis.LocallyCompactQuantumGroups.MultiplicativeUnitary.Comultiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/MultiplicativeUnitary/Comultiplication.lean) · 55 public theorems · 12 definitions · 719 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), this module develops the right- and left-leg spatial comultiplications $\Delta_W(x) = W^*\,(\mathrm{id}_H \mathbin{\widehat{\otimes}} x)\,W$ and $\widehat{\Delta}_W(y) = W\,(y \mathbin{\widehat{\otimes}} \mathrm{id}_H)\,W^*$, their bundled unital `⋆`-algebra homomorphisms, operator-norm isometry, threefold spatial amplifications, generator coproduct formulas on normal vector-functional slices, and unconditional coassociativity for multiplicative unitaries. It also provides canonical examples (idempotent tensor solutions and the non-identity controlled-NOT multiplicative unitary on `EuclideanSpace 𝕜 (Fin 2)`) and the non-pentagon separation theorem for the tensor flip on spaces of dimension at least two.

**Main declarations**

- `HilbertTensor.rightSpatialComul`, `HilbertTensor.leftSpatialComul`, `HilbertTensor.rightSpatialComulStarAlgHom`, `HilbertTensor.leftSpatialComulStarAlgHom`, `HilbertTensor.norm_rightSpatialComul`, `HilbertTensor.norm_leftSpatialComul`: spatial comultiplications, dual-flip intertwining, isometricity, and bundled unital `⋆`-algebra homomorphisms.
- `HilbertTensor.ampIdRightSpatialComul`, `HilbertTensor.ampLeftRightSpatialComul`, `HilbertTensor.ampIdLeftSpatialComul`, `HilbertTensor.ampLeftLeftSpatialComul`, `HilbertTensor.ampIdRightSpatialComul_mapL`, `HilbertTensor.ampLeftRightSpatialComul_mapL`, `HilbertTensor.ampIdLeftSpatialComul_mapL`, `HilbertTensor.ampLeftLeftSpatialComul_mapL`: threefold spatial amplifications and their factorizable evaluations.
- `HilbertTensor.rightSpatialComul_rightSlice`, `HilbertTensor.leftSpatialComul_leftSlice`, `HilbertTensor.ampIdRightSpatialComul_rightSpatialComul`, `HilbertTensor.ampIdLeftSpatialComul_leftSpatialComul`: generator coproduct identities and unconditional coassociativity of $\Delta_W$ and $\widehat{\Delta}_W$.
- `IsIdempotentElem.isPentagon_mapL_id`, `IsIdempotentElem.isPentagon_id_mapL`, `HilbertTensor.cnotCLM`, `HilbertTensor.cnotIsometry`, `HilbertTensor.cnotCLM_ne_one`, `HilbertTensor.isMultiplicativeUnitary_cnotCLM`, `HilbertTensor.not_isPentagon_commIsometry_of_linearIndependent`, `HilbertTensor.not_isPentagon_commIsometry_euclideanSpace_fin_two`, `HilbertTensor.exists_multiplicativeUnitary_and_not_pentagon_euclideanSpace_fin_two`: canonical idempotent and controlled-NOT pentagon witnesses together with non-pentagon separation for the tensor flip.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing pentagon equation, multiplicative unitaries, spatial comultiplication, and leg Banach algebras. (55 declarations; Baaj & Skandalis 1993; Sołtan & Woronowicz 2007; Kustermans & Vaes 2000; Van Daele 2014)

**Sources**: [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Sołtan & Woronowicz 2007](https://doi.org/10.1016/j.jfa.2007.07.006), *From multiplicative unitaries to quantum groups II*; [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Van Daele 2014](https://doi.org/10.3842/sigma.2014.082), *Locally Compact Quantum Groups. A von Neumann Algebra Approach*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


### Dual Banach Leg-Slice Algebras of a Multiplicative Unitary

`PaperLib.Analysis.LocallyCompactQuantumGroups.MultiplicativeUnitary.LegAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/LocallyCompactQuantumGroups/MultiplicativeUnitary/LegAlgebra.lean) · 62 public theorems · 8 definitions · 611 lines

Over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`) and a Hilbert space `H`, this module develops the right- and left-leg normal slice spans $\mathcal{S}_R(W)$ and $\mathcal{S}_L(W)$, their operator-norm closures $A_R(W)$ and $A_L(W)$, dual-flip adjoint symmetries, coupled two-leg slices $\rho_{\Xi, \mathrm{H}}(T)$ and $\lambda_{\Xi, \mathrm{H}}(T)$, exact slice multiplication formulas for multiplicative unitaries, and the closed non-unital Banach leg subalgebras `rightLegBanachAlgebra` and `leftLegBanachAlgebra` with completeness instances.

**Main declarations**

- `HilbertTensor.rightLegSpan`, `HilbertTensor.leftLegSpan`, `HilbertTensor.rightLegClosure`, `HilbertTensor.leftLegClosure`: right- and left-leg slice subspaces and their operator-norm closures, together with finite-dimensional coincidence `rightLegClosure_eq_rightLegSpan` and `leftLegClosure_eq_leftLegSpan`.
- `HilbertTensor.leftSlice_dualFlip`, `HilbertTensor.rightSlice_dualFlip`, `HilbertTensor.mem_rightLegSpan_dualFlip_iff`, `HilbertTensor.mem_leftLegSpan_dualFlip_iff`, `HilbertTensor.mem_rightLegClosure_dualFlip_iff`, `HilbertTensor.mem_leftLegClosure_dualFlip_iff`: dual-flip adjoint symmetries intertwining the right- and left-leg slice spaces and closures.
- `HilbertTensor.coupledRightSlice`, `HilbertTensor.coupledLeftSlice`, `HilbertTensor.norm_coupledRightSlice_le`, `HilbertTensor.norm_coupledLeftSlice_le`, `HilbertTensor.coupledRightSlice_tmul`, `HilbertTensor.coupledLeftSlice_tmul`, `HilbertTensor.coupledRightSlice_mem_rightLegClosure`, `HilbertTensor.coupledLeftSlice_mem_leftLegClosure`: coupled two-leg slices, norm bounds, pure tensor reduction, and membership in the norm closures.
- `HilbertTensor.leftSlice_mul_leftSlice`, `HilbertTensor.rightSlice_mul_rightSlice`, `HilbertTensor.mul_mem_rightLegClosure`, `HilbertTensor.mul_mem_leftLegClosure`, `HilbertTensor.rightLegBanachAlgebra`, `HilbertTensor.leftLegBanachAlgebra`, `HilbertTensor.instCompleteSpaceRightLegBanachAlgebra`, `HilbertTensor.instCompleteSpaceLeftLegBanachAlgebra`: exact slice multiplication identities, multiplicative closure, and bundled complete non-unital Banach leg subalgebras.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas establishing pentagon equation, multiplicative unitaries, spatial comultiplication, and leg Banach algebras. (62 declarations; Baaj & Skandalis 1993; Sołtan & Woronowicz 2007; Kustermans & Vaes 2000; Van Daele 2014)

**Sources**: [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Sołtan & Woronowicz 2007](https://doi.org/10.1016/j.jfa.2007.07.006), *From multiplicative unitaries to quantum groups II*; [Kustermans & Vaes 2000](https://doi.org/10.1016/s0012-9593(00)01055-7), *Locally compact quantum groups*; [Van Daele 2014](https://doi.org/10.3842/sigma.2014.082), *Locally Compact Quantum Groups. A von Neumann Algebra Approach*; [Timmermann 2008](https://doi.org/10.4171/043), *An Invitation to Quantum Groups and Duality*; [Enock & Schwartz 1992](https://doi.org/10.1007/978-3-662-02813-1), *Kac Algebras and Duality of Locally Compact Groups*


