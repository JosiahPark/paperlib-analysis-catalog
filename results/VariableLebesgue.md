# Variable Lebesgue

Area `PaperLib.Analysis.VariableLebesgue` of DeepMind's PaperLib: 13 modules, 483 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 86 | Variable Exponent Calculus, Maximal Rescaling, Base Cases, and Endpoint Sharpness |
| `Defs` | 68 | Variable Exponent Lebesgue Spaces and Maximal Boundedness: Core Definitions |
| `DieningDuality` | 10 | Diening's Maximal Duality and Left-Openness Theorem and Corollaries |
| `DomainClarkson` | 4 | Pointwise Clarkson Power Inequalities for Variable Exponents |
| `DomainModular` | 82 | Domain Variable Modulars, Luxemburg Norms, and `VarLp` Banach Spaces |
| `DomainSpace` | 19 | Hölder's Inequality, Uniform Convexity, and Reflexivity of `VarLp` |
| `DomainVarLp` | 25 | Variable Exponent Lebesgue Banach Spaces `VarLp` |
| `MaximalLogHolder` | 8 | Maximal Operator Boundedness on Globally Log-Hölder Variable Lebesgue Spaces |
| `RubioReverseHolder` | 41 | Rubio de Francia $A_1$ Majorants, Reverse Hölder Inequality, and Left-Openness of $\mathscr{B}$ |
| `Sobolev` | 54 | Variable Exponent Sobolev Spaces, Hilbert Embeddings, and Modular Energy Calculus |
| `Space` | 56 | Vector-Valued Variable Exponent Lebesgue Spaces, Embeddings, and Duality |
| `SparseCorona` | 21 | Luxemburg $p_+$-Concavity, Lacunary Contraction, and Sparse Corona Bounds |
| `SparseDuality` | 9 | Sparse Linearization Duality, Shifted Dyadic Cubes, and Conjugate Class-$\mathscr{B}$ Invariance |

### Variable Exponent Calculus, Maximal Rescaling, Base Cases, and Endpoint Sharpness

`PaperLib.Analysis.VariableLebesgue.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/Basic.lean) · 86 public theorems · 0 definitions · 1,325 lines

Standard Lean axioms structural foundations, nontrivial base cases, and endpoint sharpness counterexamples for variable exponent Lebesgue spaces $L^{q(\cdot)}(\mathbb{R}^n)$ and the maximal-boundedness class $\mathscr{B}(\mathbb{R}^n)$:

- **Conjugate and rescaling exponent calculus**: pointwise and global involution $(q')' = q$, closure of $\mathscr{P}(\mathbb{R}^n)$ under Hölder conjugation and division by $p_0 \in (0, p_-)$, and exact global extremum formulas $q'_- = q_+ / (q_+ - 1)$ and $q'_+ = q_- / (q_- - 1)$.
- **Luxemburg norm calculus**: monotonicity, almost-everywhere congruence, positive homogeneity, power homogeneity $\|g^s\|_{L^{q(\cdot)}(\Omega)} = \|g\|_{L^{s q(\cdot)}(\Omega)}^s$ ($s > 0$), explicit constant-exponent identification $\|g\|_{L^c(\Omega)} = (\int_\Omega g^c)^{1/c}$, and equivalence of $\mathscr{B}(\mathbb{R}^n)$ between extended nonnegative functions and real-valued elements of $L^{q(\cdot)}(\mathbb{R}^n)$.
- **Measurable lower-envelope reduction, cube Jensen inequality, and power-rescaling closure**: existence of a Borel measurable minorant $h \le g$ satisfying $M h = M g$ everywhere, Jensen's power inequality $(\mathrm{Avg}_Q g)^{p_0} \le \mathrm{Avg}_Q(g^{p_0})$ for $p_0 \ge 1$, and the unconditional rescaling implication $p / p_0 \in \mathscr{B}(\mathbb{R}^n) \implies p \in \mathscr{B}(\mathbb{R}^n)$ ($p_0 > 1$).
- **Nontrivial base cases (under standard Lean axioms)**:
1. Dimension $n = 0$: `memClassB_zero_dim` and the complete four-way equivalence `memClassB_zero_dim_tfae`.
2. Constant exponents $c > 1$ in arbitrary dimension $n$: weak-$(1, 1)$ Vitali inequality, strong-$L^c$ Marcinkiewicz interpolation, `memClassB_const`, `memClassB_conjExponent_const`, and `exists_div_memClassB_const`.
- **Endpoint sharpness counterexamples (under standard Lean axioms)**:
1. Lower endpoint $p_- = 1$ ($n \ge 1$): divergence of $\|M \mathds{1}_{Q_0}\|_{L^1(\mathbb{R}^n)}$ (`lintegral_hardyLittlewoodMaximalENNReal_unit_indicator_eq_top`), refutation of any strong $(1, 1)$ Luxemburg norm bound (`not_exists_hardyLittlewoodMaximal_bound_const_one`), and `not_memClassB_const_one`.
2. Upper endpoint $p_+ = \infty$ ($n \ge 1$): for $p(x) = 2 + \|x\|$, `expInfUniv p = 2 > 1` while `¬ BddAbove (Set.range p)`, `¬ MemP p`, and the conjugate exponent degenerates to `expInfUniv (conjExponent p) = 1` (`not_memP_conjExponent_two_add_norm`, `not_memClassB_conjExponent_two_add_norm`).

**Main declarations**

- `MeasureTheory.VariableLebesgue.conjExponent_conjExponent`, `MeasureTheory.VariableLebesgue.MemP.conjExponent`, `MeasureTheory.VariableLebesgue.expInfUniv_conjExponent`, `MeasureTheory.VariableLebesgue.expSupUniv_conjExponent`, `MeasureTheory.VariableLebesgue.MemP.div_const`, `MeasureTheory.VariableLebesgue.varLpNormENNReal_rpow`, `MeasureTheory.VariableLebesgue.varLpNormENNReal_const`.
- `MeasureTheory.VariableLebesgue.exists_measurable_le_maximal_eq`, `MeasureTheory.VariableLebesgue.cubeAverageENNReal_rpow_le`, `MeasureTheory.VariableLebesgue.memClassB_of_div_memClassB`, `MeasureTheory.VariableLebesgue.memClassB_div_of_le`, `MeasureTheory.VariableLebesgue.memClassB_iff_memVarLp`.
- `MeasureTheory.VariableLebesgue.memClassB_zero_dim`, `MeasureTheory.VariableLebesgue.memClassB_zero_dim_tfae`, `MeasureTheory.VariableLebesgue.weak_type_one_hardyLittlewoodMaximalENNReal`, `MeasureTheory.VariableLebesgue.lintegral_hardyLittlewoodMaximalENNReal_rpow_le`, `MeasureTheory.VariableLebesgue.memClassB_const`, `MeasureTheory.VariableLebesgue.memClassB_conjExponent_const`, `MeasureTheory.VariableLebesgue.exists_div_memClassB_const`.
- `MeasureTheory.VariableLebesgue.not_memClassB_const_one`, `MeasureTheory.VariableLebesgue.lintegral_hardyLittlewoodMaximalENNReal_unit_indicator_eq_top`, `MeasureTheory.VariableLebesgue.not_exists_hardyLittlewoodMaximal_bound_const_one`, `MeasureTheory.VariableLebesgue.not_bddAbove_range_two_add_norm`, `MeasureTheory.VariableLebesgue.not_memP_two_add_norm`, `MeasureTheory.VariableLebesgue.expInfUniv_conjExponent_two_add_norm`, `MeasureTheory.VariableLebesgue.not_memP_conjExponent_two_add_norm`, `MeasureTheory.VariableLebesgue.not_memClassB_conjExponent_two_add_norm`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (6 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*


### Variable Exponent Lebesgue Spaces and Maximal Boundedness: Core Definitions

`PaperLib.Analysis.VariableLebesgue.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/Defs.lean) · 68 public theorems · 22 definitions · 537 lines

Flags: 7 formalization caveats

Core geometric and measure-theoretic carriers for variable exponent Lebesgue spaces $L^{q(\cdot)}(\Omega)$ on `EuclideanSpace ℝ (Fin n)` equipped with canonical Lebesgue measure `MeasureTheory.volume`, following Diening–Harjulehto–Hästö–Růžička (2011):

- Axis-parallel closed cubes (`AxisCube`), concentric dilations, Euclidean volume, Lebesgue measure evaluation, and unsigned integral averages (`cubeAverageENNReal`).
- Pointwise Hölder conjugate exponents (`conjExponent`), local and global exponent extrema (`expInf`, `expSup`, `expInfUniv`, `expSupUniv`), and standard exponent classes $\mathscr{P}_0(\mathbb{R}^n)$, $\mathscr{P}_1(\mathbb{R}^n)$, and $\mathscr{P}(\mathbb{R}^n)$ (`MemP0`, `MemP1`, `MemP`).
- Extended nonnegative and real-valued variable exponent modulars and Luxemburg (quasi-)norms (`varModularENNReal`, `varLpNormENNReal`, `varModular`, `varLpNorm`) together with variable Lebesgue space membership (`MemVarLp`).
- The uncentered Hardy–Littlewood maximal operator over axis-parallel cubes (`hardyLittlewoodMaximalENNReal`, `hardyLittlewoodMaximal`) and the maximal-boundedness exponent class $\mathscr{B}(\mathbb{R}^n)$ (`MemClassB`).

**Main declarations**

- `MeasureTheory.VariableLebesgue.AxisCube`, `MeasureTheory.VariableLebesgue.AxisCube.toSet`, `MeasureTheory.VariableLebesgue.AxisCube.unit`, `MeasureTheory.VariableLebesgue.AxisCube.dilate`, `MeasureTheory.VariableLebesgue.AxisCube.volume`, `MeasureTheory.VariableLebesgue.AxisCube.measure_toSet`, `MeasureTheory.VariableLebesgue.AxisCube.measureReal_toSet`, `MeasureTheory.VariableLebesgue.AxisCube.norm_sub_center_le`, `MeasureTheory.VariableLebesgue.cubeAverageENNReal`.
- `MeasureTheory.VariableLebesgue.conjExponent`, `MeasureTheory.VariableLebesgue.expInf`, `MeasureTheory.VariableLebesgue.expSup`, `MeasureTheory.VariableLebesgue.expInfUniv`, `MeasureTheory.VariableLebesgue.expSupUniv`, `MeasureTheory.VariableLebesgue.MemP0`, `MeasureTheory.VariableLebesgue.MemP1`, `MeasureTheory.VariableLebesgue.MemP`.
- `MeasureTheory.VariableLebesgue.varModularENNReal`, `MeasureTheory.VariableLebesgue.varLpNormENNReal`, `MeasureTheory.VariableLebesgue.varModular`, `MeasureTheory.VariableLebesgue.varLpNorm`, `MeasureTheory.VariableLebesgue.MemVarLp`.
- `MeasureTheory.VariableLebesgue.hardyLittlewoodMaximalENNReal`, `MeasureTheory.VariableLebesgue.hardyLittlewoodMaximal`, `MeasureTheory.VariableLebesgue.MemClassB`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (20 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)
- *theorem, exact match* — Proves theorems and lemmas for cube geometry, variable-exponent Lebesgue modulars, Luxemburg norms, maximal class B, and scaling/endpoint calculus. (8 declarations; Kováčik & Rákosník 1991; Diening 2005; Diening 2004)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*


### Diening's Maximal Duality and Left-Openness Theorem and Corollaries

`PaperLib.Analysis.VariableLebesgue.DieningDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/DieningDuality.lean) · 10 public theorems · 0 definitions · 162 lines

Establishes Diening's maximal-duality and left-openness theorem on variable exponent Lebesgue spaces $L^{p(\cdot)}(\mathbb{R}^n)$ under standard Lean axioms (Diening, *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*, Bull. Sci. Math. **129** (2005), 657–700, Theorem 8.1; Diening–Harjulehto–Hästö–Růžička, *Lebesgue and Sobolev Spaces with Variable Exponents*, Lecture Notes in Mathematics **2017**, Springer, 2011, Theorem 5.7.2) and derives its suite of duality and rescaling equivalences:

- **Diening's maximal-duality and left-openness theorem (`thm:vl-diening-duality-left-open`)**:
- `MeasureTheory.VariableLebesgue.diening_memClassB_conjExponent_and_leftOpen`: for every $p \in \mathscr{B}(\mathbb{R}^n)$, the pointwise Hölder conjugate $p'$ belongs to $\mathscr{B}(\mathbb{R}^n)$ and there exists $p_0 \in (1, p_-)$ such that $p / p_0 \in \mathscr{B}(\mathbb{R}^n)$.
- **Duality and rescaling equivalences (`cor:vl-diening-tfae`)**:
- Conjugate invariance and involution equivalence: `MemClassB.conjExponent`, `memClassB_conjExponent_iff`.
- Left-openness witnesses and simultaneous primal-dual rescaling on $(1, p_0]$: `MemClassB.exists_div_memClassB`, `MemClassB.exists_conjExponent_div_memClassB`, `MemClassB.exists_div_and_conjExponent_memClassB`, `MemClassB.exists_Ioc_div_memClassB`.
- Bidirectional characterizations and four-way `List.TFAE` for $p \in \mathscr{P}(\mathbb{R}^n)$: `memClassB_iff_exists_div_memClassB`, `memClassB_iff_exists_conjExponent_div_memClassB`, `memClassB_tfae`.

**Main declarations**

- `MeasureTheory.VariableLebesgue.diening_memClassB_conjExponent_and_leftOpen`
- `MeasureTheory.VariableLebesgue.MemClassB.conjExponent`
- `MeasureTheory.VariableLebesgue.memClassB_conjExponent_iff`
- `MeasureTheory.VariableLebesgue.MemClassB.exists_div_memClassB`
- `MeasureTheory.VariableLebesgue.MemClassB.exists_conjExponent_div_memClassB`
- `MeasureTheory.VariableLebesgue.MemClassB.exists_div_and_conjExponent_memClassB`
- `MeasureTheory.VariableLebesgue.MemClassB.exists_Ioc_div_memClassB`
- `MeasureTheory.VariableLebesgue.memClassB_iff_exists_div_memClassB`
- `MeasureTheory.VariableLebesgue.memClassB_iff_exists_conjExponent_div_memClassB`
- `MeasureTheory.VariableLebesgue.memClassB_tfae`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (10 declarations; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Rubio de Francia 1984](https://doi.org/10.2307/2374284), *Factorization Theory and A P Weights*; [Cruz-Uribe, Diening & Hästö 2011](https://doi.org/10.2478/s13540-011-0023-7), *The maximal operator on weighted variable Lebesgue spaces*; [Cruz-Uribe, Fiorenza & Neugebauer 2012](https://doi.org/10.1016/j.jmaa.2012.04.044), *Weighted norm inequalities for the maximal operator on variable Lebesgue spaces*


### Pointwise Clarkson Power Inequalities for Variable Exponents

`PaperLib.Analysis.VariableLebesgue.DomainClarkson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/DomainClarkson.lean) · 4 public theorems · 0 definitions · 415 lines

Elementary pointwise $r$-power and integrated modular midpoint inequalities used to establish uniform convexity of variable exponent Lebesgue spaces $L^{p(\cdot)}(E)$ in Lean with standard Lean axioms.

**Main declarations**

- `MeasureTheory.VariableLebesgue.rpow_midpoint_le_arith_mean`: convexity bound $|(a + b) / 2|^q \le (|a|^q + |b|^q) / 2$ for $q \ge 1$.
- `MeasureTheory.VariableLebesgue.rpow_midpoint_add_mul_le`: quantitative Clarkson midpoint bound $|(a + b) / 2|^q + \kappa |(a - b) / 2|^q \le (|a|^q + |b|^q) / 2$ whenever $|a - b| \ge \gamma \max(|a|, |b|)$ and $q \ge p_{\min} > 1$.
- `MeasureTheory.VariableLebesgue.ennreal_ofReal_midpoint`: extended non-negative real midpoint identity for non-negative real numbers.
- `MeasureTheory.VariableLebesgue.lintegral_midpoint_add_mul_le`: integrated Clarkson midpoint inequality on $E \cap B$ for variable exponents $p$.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (4 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)

**Sources**: [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*


### Domain Variable Modulars, Luxemburg Norms, and `VarLp` Banach Spaces

`PaperLib.Analysis.VariableLebesgue.DomainModular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/DomainModular.lean) · 82 public theorems · 11 definitions · 1,080 lines

Flags: 4 formalization caveats

Extended conjugate exponents, essential extrema on subsets $E \subseteq \mathbb{R}^n$, domain variable modulars and Luxemburg norms, and the Banach space structure of $L^{p(\cdot)}(E)$ (`VarLp p E`), including completeness, separability, uniform convexity, and reflexivity in Lean with standard Lean axioms.

**Main declarations**

- `MeasureTheory.VariableLebesgue.ennConj`, `MeasureTheory.VariableLebesgue.domInfSet`, `MeasureTheory.VariableLebesgue.domFinSet`, `MeasureTheory.VariableLebesgue.domEssInf`, `MeasureTheory.VariableLebesgue.domEssSup`, `MeasureTheory.VariableLebesgue.IsDomExponent`, `MeasureTheory.VariableLebesgue.domEssInf_ennConj`, `MeasureTheory.VariableLebesgue.domEssSup_ennConj`.
- `MeasureTheory.VariableLebesgue.domModularENNReal`, `MeasureTheory.VariableLebesgue.domModular`, `MeasureTheory.VariableLebesgue.domLpNormENNReal`, `MeasureTheory.VariableLebesgue.domLpNorm`, `MeasureTheory.VariableLebesgue.MemDomVarLp`, `MeasureTheory.VariableLebesgue.varLpSubmodule`, `MeasureTheory.VariableLebesgue.VarLp`.
- `MeasureTheory.VariableLebesgue.separableSpace_varLp`, `MeasureTheory.VariableLebesgue.uniformConvexSpace_varLp`, `MeasureTheory.VariableLebesgue.surjective_inclusionInDoubleDual_varLp`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (20 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)
- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (20 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)
- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (20 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)
- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (20 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)
- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (2 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)

**Sources**: [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*


### Hölder's Inequality, Uniform Convexity, and Reflexivity of `VarLp`

`PaperLib.Analysis.VariableLebesgue.DomainSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/DomainSpace.lean) · 19 public theorems · 1 definitions · 1,478 lines

Hölder's inequality, modular–norm comparison estimates, conjugate power bounds for $|f|^{p(\cdot)-1}$ in $L^{p'(\cdot)}(E)$, dominated convergence, Clarkson uniform convexity, reflexivity, and continuous dual pairings for variable exponent Lebesgue spaces $L^{p(\cdot)}(E)$ on subsets $E \subseteq \mathbb{R}^n$.

**Main declarations**

- `MeasureTheory.VariableLebesgue.lintegral_mul_le_domLpNorm`, `MeasureTheory.VariableLebesgue.integrable_mul_of_memDomVarLp`, `MeasureTheory.VariableLebesgue.abs_integral_mul_le_domLpNorm`: variable exponent Hölder inequality on $E$.
- `MeasureTheory.VariableLebesgue.domModular_div_norm_eq_one`, `MeasureTheory.VariableLebesgue.domModular_le_domLpNorm_rpow_of_le_one`, `MeasureTheory.VariableLebesgue.domLpNorm_rpow_le_domModular_of_one_le`, `MeasureTheory.VariableLebesgue.domModular_le_domLpNorm_rpow_of_one_le`, `MeasureTheory.VariableLebesgue.domLpNorm_rpow_le_domModular_of_le_one`, `MeasureTheory.VariableLebesgue.domModular_rpow_sub_one_eq`, `MeasureTheory.VariableLebesgue.memDomVarLp_rpow_sub_one_iff`, `MeasureTheory.VariableLebesgue.domLpNorm_rpow_sub_one_le`, `MeasureTheory.VariableLebesgue.le_domLpNorm_rpow_sub_one`: normalized modular, modular–norm power comparison, and conjugate power equivalence.
- `MeasureTheory.VariableLebesgue.tendsto_domModular_of_dominated_convergence`, `MeasureTheory.VariableLebesgue.tendsto_domLpNorm_of_dominated_convergence`: Lebesgue dominated convergence in `VarLp p E`.
- `MeasureTheory.VariableLebesgue.uniformConvexSpace_varLp`, `MeasureTheory.VariableLebesgue.surjective_inclusionInDoubleDual_varLp`, `MeasureTheory.VariableLebesgue.varLpDualPairing`, `MeasureTheory.VariableLebesgue.norm_varLpDualPairing_le`: uniform convexity, reflexivity, and continuous dual pairing of `VarLp p E`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (19 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)

**Sources**: [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*


### Variable Exponent Lebesgue Banach Spaces `VarLp`

`PaperLib.Analysis.VariableLebesgue.DomainVarLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/DomainVarLp.lean) · 25 public theorems · 4 definitions · 1,011 lines

Banach space structure, completeness, separability, and almost-everywhere convergent subsequences for extended variable exponent Lebesgue spaces $L^{p(\cdot)}(E)$ on subsets $E \subseteq \mathbb{R}^n$ in Lean with standard Lean axioms.

**Main declarations**

- `MeasureTheory.VariableLebesgue.varLpSubmodule`, `MeasureTheory.VariableLebesgue.VarLp`, `MeasureTheory.VariableLebesgue.ae_summable_of_domLpNorm_lt`, `MeasureTheory.VariableLebesgue.completeSpace_varLp`, `MeasureTheory.VariableLebesgue.domModular_div_lt_top_of_domEssSup_lt_top`, `MeasureTheory.VariableLebesgue.separableSpace_varLp`, `MeasureTheory.VariableLebesgue.tendsto_ae_subseq_of_tendsto_varLp`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (20 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)
- *theorem, exact match* — Proves theorems and lemmas for extended-exponent domain variable Lebesgue Banach spaces VarLp, pointwise Clarkson inequalities, uniform convexity, and reflexivity. (5 declarations; Kováčik & Rákosník 1991; Fan & Guan 2010; Ball, Carlen & Lieb 1994)

**Sources**: [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Harjulehto & Hästö 2019](https://doi.org/10.1007/978-3-030-15100-3), *Orlicz Spaces and Generalized Orlicz Spaces*; [Kováčik & Rákosník 1991](https://doi.org/10.21136/cmj.1991.102493), *On spaces L^(p(x)) and W^(k, p(x))*; [Ball, Carlen & Lieb 1994](https://doi.org/10.1007/bf01231769), *Sharp uniform convexity and smoothness inequalities for trace norms*; [Fan & Guan 2010](https://doi.org/10.1016/j.na.2010.03.010), *Uniform convexity of Musielak–Orlicz–Sobolev spaces and applications*


### Maximal Operator Boundedness on Globally Log-Hölder Variable Lebesgue Spaces

`PaperLib.Analysis.VariableLebesgue.MaximalLogHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/MaximalLogHolder.lean) · 8 public theorems · 0 definitions · 779 lines

This file establishes the Cruz-Uribe–Fiorenza–Neugebauer (2003) / Diening (2004) boundedness theorem for the uncentered Hardy–Littlewood maximal operator on variable exponent Lebesgue spaces $L^{p(\cdot)}(\mathbb{R}^d)$ with globally log-Hölder continuous exponents $p \in \mathscr{P}(\mathbb{R}^d) \cap LH(\mathbb{R}^d)$, together with closure of $LH(\mathbb{R}^d)$ under Hölder conjugation and corollaries for the Dalmasso–Scotto Gaussian exponent class $\mathcal{P}_{\gamma_d}^\infty(\mathbb{R}^d)$:

- **Log-Hölder conjugate closure**: `IsLocalLogHolder.conjExponent`, `IsLogHolderAtInf.conjExponent`, and `IsLogHolder.conjExponent`.
- **Cruz-Uribe–Fiorenza–Neugebauer / Diening maximal theorem**: `IsLogHolder.memClassB` and `IsLogHolder.memClassB_conjExponent`.
- **Gaussian decay maximal corollaries**: `MemPGammaInf.isLogHolder`, `MemPGammaInf.memClassB_of_isLocalLogHolder`, and `MemPGammaInf.memClassB_conjExponent_of_isLocalLogHolder`.

**Main declarations**

- `MeasureTheory.VariableLebesgue.IsLocalLogHolder.conjExponent`
- `MeasureTheory.VariableLebesgue.IsLogHolderAtInf.conjExponent`
- `MeasureTheory.VariableLebesgue.IsLogHolder.conjExponent`
- `MeasureTheory.VariableLebesgue.IsLogHolder.memClassB`
- `MeasureTheory.VariableLebesgue.IsLogHolder.memClassB_conjExponent`
- `MeasureTheory.VariableLebesgue.MemPGammaInf.isLogHolder`
- `MeasureTheory.VariableLebesgue.MemPGammaInf.memClassB_of_isLocalLogHolder`
- `MeasureTheory.VariableLebesgue.MemPGammaInf.memClassB_conjExponent_of_isLocalLogHolder`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for log-Holder variable exponents, tail modular comparisons, and maximal operator boundedness on L^p(.)(R^n). (8 declarations; Diening 2004; Nekvinda 2004; Lerner 2005)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Cruz-Uribe & Fiorenza 2013](https://doi.org/10.1007/978-3-0348-0548-3), *Variable Lebesgue Spaces: Foundations and Harmonic Analysis*; [Diening 2004](https://doi.org/10.7153/mia-07-27), *Maximal function on generalized Lebesgue spaces L^p(.)*; [Nekvinda 2004](https://doi.org/10.7153/mia-07-28), *Hardy-Littlewood maximal operator on L^p(x) (R)*; [Lerner 2005](https://doi.org/10.1007/s00209-005-0818-5), *Some remarks on the Hardy-Littlewood maximal function on variable Lp spaces*


### Rubio de Francia $A_1$ Majorants, Reverse Hölder Inequality, and Left-Openness of $\mathscr{B}$

`PaperLib.Analysis.VariableLebesgue.RubioReverseHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/RubioReverseHolder.lean) · 41 public theorems · 6 definitions · 1,461 lines

Establishes Diening's left-openness theorem for the maximal-boundedness class $\mathscr{B}(\mathbb{R}^n)$ under standard Lean axioms via the Rubio de Francia iteration and Coifman–Fefferman dyadic reverse Hölder self-improvement:

1. **Half-open cube partitions and dyadic subcubes**: half-open coordinate cells `AxisCube.toIco`, exact volume agreement with closed cubes, and dyadic subcube partitions `AxisCube.dyadicSubcube` with tree dichotomy and Lebesgue differentiation along shrinking dyadic cells.
2. **Variable Luxemburg norm subadditivity and monotone convergence**: triangle inequality, finite-sum and countable-sum bounds for $\mathscr{P}_1(\mathbb{R}^n)$, monotone convergence of `varLpNormENNReal`, and local integrability on cubes.
3. **Rubio de Francia $A_1$ majorants and dyadic reverse Hölder**: construction of `rubioMajorant`, uniform $A_1$ cube-average bounds, bounded truncation closure, dyadic Calderón–Zygmund reverse Hölder self-improvement, and `exists_div_memClassB_of_memClassB`.

**Main declarations**

- `MeasureTheory.VariableLebesgue.AxisCube.toIco`
- `MeasureTheory.VariableLebesgue.AxisCube.dyadicSubcube`
- `MeasureTheory.VariableLebesgue.varLpNormENNReal_add_le`
- `MeasureTheory.VariableLebesgue.varLpNormENNReal_iSup_le`
- `MeasureTheory.VariableLebesgue.varLpNormENNReal_tsum_le`
- `MeasureTheory.VariableLebesgue.rubioMajorant`
- `MeasureTheory.VariableLebesgue.exists_div_memClassB_of_memClassB`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (20 declarations; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)
- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (20 declarations; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)
- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (1 declaration; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Rubio de Francia 1984](https://doi.org/10.2307/2374284), *Factorization Theory and A P Weights*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Cruz-Uribe, Diening & Hästö 2011](https://doi.org/10.2478/s13540-011-0023-7), *The maximal operator on weighted variable Lebesgue spaces*; [Cruz-Uribe, Fiorenza & Neugebauer 2012](https://doi.org/10.1016/j.jmaa.2012.04.044), *Weighted norm inequalities for the maximal operator on variable Lebesgue spaces*


### Variable Exponent Sobolev Spaces, Hilbert Embeddings, and Modular Energy Calculus

`PaperLib.Analysis.VariableLebesgue.Sobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/Sobolev.lean) · 54 public theorems · 21 definitions · 1,099 lines

First-order variable exponent Sobolev spaces $W^{1,p(\cdot)}(\Omega)$ and $W_0^{1,p(\cdot)}(\Omega)$ on finite-measure open domains $\Omega \subset \mathbb{R}^n$, continuous Hilbert-space embeddings for $p_- \ge 2$, and variable-exponent modular energy / $p(\cdot)$-Laplace flux calculus, proved under standard Lean axioms:

- **Spaces `W1px` and `W1px0`**: `w1pxSubmodule` as a real submodule of `TauCeti.W1p volume Ω 1`, `W1px` with Luxemburg Sobolev norm $\|u\|_{W^{1,p(\cdot)}} = \|u\|_{L^{p(\cdot)}} + \|\nabla u\|_{L^{p(\cdot)}}$, diamond-free `Dist`/`EDist`, projections `W1px.valueL`, `W1px.gradientL`, `W1px.toW1p1L`, test-function embeddings `W1px.ofTestFunctionₗ` and `W1px0.ofTestFunctionₗ`, closure `w1px0Submodule` / `W1px0`, and dense range `W1px0.denseRange_ofTestFunctionₗ`.
- **Hilbert embeddings**: `W1px.toH1L` into $H^1(\Omega)$ and `W1px0.toH10L` into $H_0^1(\Omega)$ when $2 \le p_-$ and $\mathrm{vol}(\Omega) < \infty$, preserving value and weak gradient a.e.
- **Modular energy & $p(\cdot)$-Laplace flux**: integrability of $\|f\|^{p(\cdot)}$ and $\|f\|^{p(\cdot)}/p(\cdot)$, conjugate membership of $J_{p(\cdot)}(f)$, Young pairing integrability, convexity `varEnergy_convex_ineq`, and Gateaux first variation `hasDerivAt_varEnergy_line` of $\mathcal{E}_{p(\cdot),\Omega}(\nu) = \int_\Omega \frac{\|\nu(x)\|^{p(x)}}{p(x)}\,dx$.
- **Non-vacuity witness**: smooth bump test function on the unit ball in $\mathbb{R}^2$ with `witnessExp` yielding strictly positive $W_0^{1,p(\cdot)}$ and $H_0^1$ norms.

**Main declarations**

- `MeasureTheory.VariableLebesgue.w1pxSubmodule`, `MeasureTheory.VariableLebesgue.W1px`, `MeasureTheory.VariableLebesgue.W1px.valueL`, `MeasureTheory.VariableLebesgue.W1px.gradientL`, `MeasureTheory.VariableLebesgue.W1px.toW1p1L`, `MeasureTheory.VariableLebesgue.W1px.ofTestFunctionₗ`.
- `MeasureTheory.VariableLebesgue.w1px0Submodule`, `MeasureTheory.VariableLebesgue.W1px0`, `MeasureTheory.VariableLebesgue.W1px0.coeL`, `MeasureTheory.VariableLebesgue.W1px0.ofTestFunctionₗ`, `MeasureTheory.VariableLebesgue.W1px0.denseRange_ofTestFunctionₗ`, `MeasureTheory.VariableLebesgue.W1px0.value`, `MeasureTheory.VariableLebesgue.W1px0.gradient`.
- `MeasureTheory.VariableLebesgue.W1px.toH1L`, `MeasureTheory.VariableLebesgue.W1px0.toH10L`, `MeasureTheory.VariableLebesgue.W1px0.value_toH10L_ae`, `MeasureTheory.VariableLebesgue.W1px0.gradient_toH10L_ae`.
- `MeasureTheory.VariableLebesgue.integrable_norm_rpow_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.integrable_norm_rpow_div_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.memVarLpVec_conjExponent_pLaplaceVec`, `MeasureTheory.VariableLebesgue.integrable_inner_pLaplaceVec_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.varEnergy`, `MeasureTheory.VariableLebesgue.varEnergy_convex_ineq`, `MeasureTheory.VariableLebesgue.hasDerivAt_varEnergy_line`, `MeasureTheory.VariableLebesgue.tendsto_varEnergy_sub_div_pos`, `MeasureTheory.VariableLebesgue.witness_w1px0_nonvacuous`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (14 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Fan & Zhao 2001](https://doi.org/10.1006/jmaa.2000.7617), *On the Spaces Lp(x)(Ω) and Wm,p(x)(Ω)*; [Edmunds & Rákosník 2000](https://doi.org/10.4064/sm-143-3-267-293), *Sobolev embeddings with variable exponent*; [Cruz-Uribe & Wang 2015](https://doi.org/10.1090/tran/6730), *Extrapolation and weighted norm inequalities in the variable Lebesgue spaces*


### Vector-Valued Variable Exponent Lebesgue Spaces, Embeddings, and Duality

`PaperLib.Analysis.VariableLebesgue.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/Space.lean) · 56 public theorems · 10 definitions · 1,068 lines

Flags: 1 formalization caveat

Vector-valued variable exponent Lebesgue spaces $L^{q(\cdot)}(\Omega; F)$ on `EuclideanSpace ℝ (Fin n)` with Lebesgue measure `MeasureTheory.volume` and normed target space `F`, proved under standard Lean axioms:

- **Vector modular and Luxemburg norm**: `varVecModular`, `varVecLpNorm`, `MemVarLpVec`, scalar reduction, scaling, zero/a.e.-zero equivalence, finiteness characterization, and Minkowski's inequality (`varVecLpNorm_add_le`) for $q \in \mathscr{P}_1(\mathbb{R}^n)$.
- **Normed quotient space `VarLpVec q Ω F`**: `AEEqFun` equivalence classes with `AddCommGroup`, `Module ℝ`, `NormedAddCommGroup`, and `NormedSpace ℝ` under `[Fact (MemP1 q)]`, plus `VarLpVec.ofMemLpTop` on finite-measure domains.
- **Embeddings, duality, Young pairing, and $L^2$ modular convergence**: `memLp_one_of_memVarLpVec`, `memLp_two_of_memVarLpVec`, `VarLpVec.toLpTwoL`, `memVarLpVec_conjExponent_of_memLp_two`, `VarLpVec.ofLpTwoConjL`, `integrable_inner_of_memVarLpVec`, and `tendsto_lintegral_sq_of_tendsto_varVecModular`.
- **Non-vacuity witness**: $q(x) = 2 + (1 + \|x\|^2)^{-1}$ on `Metric.ball 0 1` in $\mathbb{R}^2$ with target $F = \mathbb{R}^2$.

**Main declarations**

- `MeasureTheory.VariableLebesgue.varVecModular`, `MeasureTheory.VariableLebesgue.varVecLpNorm`, `MeasureTheory.VariableLebesgue.MemVarLpVec`, `MeasureTheory.VariableLebesgue.varVecLpNorm_add_le`, `MeasureTheory.VariableLebesgue.varVecLpNorm_smul`, `MeasureTheory.VariableLebesgue.varVecLpNorm_lt_top_iff`, `MeasureTheory.VariableLebesgue.varVecLpNorm_eq_zero_iff_ae_eq_zero`, `MeasureTheory.VariableLebesgue.VarLpVec`, `MeasureTheory.VariableLebesgue.VarLpVec.ext`, `MeasureTheory.VariableLebesgue.VarLpVec.ofMemLpTop`, `MeasureTheory.VariableLebesgue.memLp_one_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.memLp_two_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.VarLpVec.toLpTwoL`, `MeasureTheory.VariableLebesgue.memVarLpVec_conjExponent_of_memLp_two`, `MeasureTheory.VariableLebesgue.VarLpVec.ofLpTwoConjL`, `MeasureTheory.VariableLebesgue.integrable_inner_of_memVarLpVec`, `MeasureTheory.VariableLebesgue.tendsto_lintegral_sq_of_tendsto_varVecModular`.

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (20 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)
- *theorem, exact match* — Proves theorems and lemmas for variable-exponent Sobolev spaces W^(1,p(.)), vector-valued spaces L^q(.)(Omega; F), Hilbert embeddings, and modular energy calculus. (16 declarations; Fan & Zhao 2001; Edmunds & Rákosník 2000; Cruz-Uribe & Wang 2015)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Fan & Zhao 2001](https://doi.org/10.1006/jmaa.2000.7617), *On the Spaces Lp(x)(Ω) and Wm,p(x)(Ω)*; [Edmunds & Rákosník 2000](https://doi.org/10.4064/sm-143-3-267-293), *Sobolev embeddings with variable exponent*; [Cruz-Uribe & Wang 2015](https://doi.org/10.1090/tran/6730), *Extrapolation and weighted norm inequalities in the variable Lebesgue spaces*


### Luxemburg $p_+$-Concavity, Lacunary Contraction, and Sparse Corona Bounds

`PaperLib.Analysis.VariableLebesgue.SparseCorona` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/SparseCorona.lean) · 21 public theorems · 6 definitions · 1,471 lines

Establishes uniform $L^{p(\cdot)}(\mathbb{R}^n)$ boundedness of positive $\frac{1}{2}$-sparse dyadic operators whenever $p \in \mathscr{B}(\mathbb{R}^n)$, adapting Andrei K. Lerner's concave Banach function space method directly to variable Lebesgue spaces:

1. **Exact $p_+$-concavity and generalized Young–Hölder pairing**: pointwise superadditivity $a^s + b^s \le (a + b)^s$ for $s \ge 1$, unit-constant $p_+$-concavity $\|V\|_{L^{p(\cdot)}}^s + \|W\|_{L^{p(\cdot)}}^s \le \|V + W\|_{L^{p(\cdot)}}^s$ ($s = p_+$), generalized Hölder inequality, and explicit norming functions on finite-measure cells.
2. **Finite dyadic trees and Lerner's lacunary contraction lemma**: bounded-depth dyadic nodes `DyadicNode n K`, combinatorial ancestry `NodeLE` / `NodeLT`, and contraction $\|V\|_{L^{p(\cdot)}} \le \rho \|U\|_{L^{p(\cdot)}}$ ($\rho < 1$) for $2$-lacunary families of dyadic cells with small bad subsets $|B_\alpha| \le \frac{1}{2} |D_\alpha|$.
3. **Corona continuation generations and sparse operator boundedness on $L^{p(\cdot)}$**: principal-cube stopping decomposition `principalAnc`, corona depth bijection, continuation decay $\|U_{m+1}\|_{L^{p(\cdot)}} \le \rho \|U_m\|_{L^{p(\cdot)}}$, and uniform $L^{p(\cdot)}$ boundedness of positive $\frac{1}{2}$-sparse operators (`varLpNormENNReal_sparse_le`).

**Main declarations**

- `MeasureTheory.VariableLebesgue.varLpNormENNReal_rpow_expSupUniv_add_le`
- `MeasureTheory.VariableLebesgue.lintegral_mul_le_two_mul_varLpNormENNReal`
- `MeasureTheory.VariableLebesgue.exists_norming_varLpNormENNReal_conj`
- `MeasureTheory.VariableLebesgue.DyadicNode`
- `MeasureTheory.VariableLebesgue.principalAnc`
- `MeasureTheory.VariableLebesgue.varLpNormENNReal_sparse_le`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (20 declarations; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)
- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (1 declaration; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Rubio de Francia 1984](https://doi.org/10.2307/2374284), *Factorization Theory and A P Weights*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Cruz-Uribe, Diening & Hästö 2011](https://doi.org/10.2478/s13540-011-0023-7), *The maximal operator on weighted variable Lebesgue spaces*; [Cruz-Uribe, Fiorenza & Neugebauer 2012](https://doi.org/10.1016/j.jmaa.2012.04.044), *Weighted norm inequalities for the maximal operator on variable Lebesgue spaces*


### Sparse Linearization Duality, Shifted Dyadic Cubes, and Conjugate Class-$\mathscr{B}$ Invariance

`PaperLib.Analysis.VariableLebesgue.SparseDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/VariableLebesgue/SparseDuality.lean) · 9 public theorems · 7 definitions · 908 lines

Establishes Diening's conjugate maximal-boundedness theorem ($p \in \mathscr{B}(\mathbb{R}^n) \implies p' \in \mathscr{B}(\mathbb{R}^n)$) under standard Lean axioms by combining the uniform $L^{p(\cdot)}$ sparse corona bound from `PaperLib.Analysis.VariableLebesgue.SparseCorona` with Calderón–Zygmund dyadic sparse linearization, Young–Hölder norming duality, and $6^n$ ternary-shifted dyadic grids:

1. **Bounded-depth dyadic maximal operator and sparse domination**: defines `dyadicMaximalTrunc Q₀ K g`, constructs $\frac{1}{2}$-sparse principal stopping cubes dominating `dyadicMaximalTrunc Q₀ K g` up to factor $2$, and transfers the $L^{p(\cdot)}$ sparse operator bound by norming duality to a uniform $L^{p'(\cdot)}(\mathbb{R}^n)$ estimate.
2. **Ternary-shifted dyadic grids and global maximal boundedness**: introduces $6^n$ shifted root cubes `shiftedRootCube N α m` at scale $L_N = 4^{N+1}$, proves exact dyadic tree nesting across scales $N \mapsto N + 1$, covers arbitrary Euclidean cubes by comparable shifted dyadic cells, and passes to the limit by monotone convergence to obtain `memClassB_conjExponent_of_memClassB`.

**Main declarations**

- `MeasureTheory.VariableLebesgue.dyadicMaximalTrunc`
- `MeasureTheory.VariableLebesgue.varLpNormENNReal_dyadicMaximalTrunc_le_of_bdd`
- `MeasureTheory.VariableLebesgue.shiftedRootCube`
- `MeasureTheory.VariableLebesgue.memClassB_conjExponent_of_memClassB`

**Literature-linked results**

- *theorem, exact match* — Proves theorems and lemmas for Diening maximal duality and left-openness via Rubio de Francia A_1 majorants, reverse Holder self-improvement, and sparse corona bounds. (9 declarations; Diening 2005; Rubio de Francia 1984; Cruz-Uribe, Diening & Hästö 2011; Cruz-Uribe, Fiorenza & Neugebauer 2012)

**Sources**: [Diening, Harjulehto, Hästö & Ruzicka 2011](https://doi.org/10.1007/978-3-642-18363-8), *Lebesgue and Sobolev Spaces with Variable Exponents*; [García-Cuerva & Rubio de Francia 1985](https://doi.org/10.1016/s0304-0208(08)x7154-3), *Weighted Norm Inequalities and Related Topics*; [Diening 2005](https://doi.org/10.1016/j.bulsci.2003.10.003), *Maximal function on Musielak–Orlicz spaces and generalized Lebesgue spaces*; [Rubio de Francia 1984](https://doi.org/10.2307/2374284), *Factorization Theory and A P Weights*; [Coifman & Fefferman 1974](https://doi.org/10.4064/sm-51-3-241-250), *Weighted norm inequalities for maximal functions and singular integrals*; [Cruz-Uribe, Diening & Hästö 2011](https://doi.org/10.2478/s13540-011-0023-7), *The maximal operator on weighted variable Lebesgue spaces*; [Cruz-Uribe, Fiorenza & Neugebauer 2012](https://doi.org/10.1016/j.jmaa.2012.04.044), *Weighted norm inequalities for the maximal operator on variable Lebesgue spaces*


