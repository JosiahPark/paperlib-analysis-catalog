# Octonion

Area `PaperLib.Analysis.Octonion` of DeepMind's PaperLib: 9 modules, 508 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Automorphism` | 110 | Automorphisms of the Real Octonions and $G_2$-Transitivity |
| `Constructions` | 32 | Canonical Constructions and Equivalences of Octonionic Hilbert Spaces |
| `Exponential` | 71 | The Exponential Map on the Real Octonions |
| `HilbertSpace` | 60 | Octonionic Pre-Hilbert and Hilbert Spaces |
| `SliceRegular/Basic` | 86 | Slice Regular Functions on the Real Octonions: Stem Functions and Cullen Regularity |
| `SliceRegular/PowerSeries` | 28 | Slice Regular Functions on the Real Octonions: Power Series and Bohr Bounds |
| `SliceRegular/Representation` | 28 | Slice Regular Functions on the Real Octonions: Representation Formula |
| `SphericalGeometry` | 65 | Spherical Geometry of Imaginary Octonions |
| `TwistAngle` | 28 | Twist Angle, $G_2$-Completeness, and Jacobian Rank $4$ on Imaginary Octonions |

### Automorphisms of the Real Octonions and $G_2$-Transitivity

`PaperLib.Analysis.Octonion.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/Automorphism.lean) · 110 public theorems · 13 definitions · 1,464 lines

Flags: 6 formalization caveats

This module develops the seven-dimensional imaginary geometry of the real octonions $\mathbb{O} = \mathrm{CayleyDickson}\,\mathbb{H}$ (`TauCeti.DivisionOctonionReal`), constructs its real algebra automorphism group $G_2 = \mathrm{Aut}_{\mathbb{R}}(\mathbb{O})$ (`TauCeti.DivisionOctonionReal.AlgAut`), and proves $G_2$-transitivity on Cayley triples, isometric pairs of imaginary octonions, and spheres in $\mathrm{Im}\,\mathbb{O}$ via explicit Cayley--Dickson doubling automorphisms.

**Main declarations**

- `TauCeti.CayleyDickson.imaginaryCross`, `TauCeti.CayleyDickson.associator_mem_imaginary`, `TauCeti.CayleyDickson.associatorImag`, `TauCeti.CayleyDickson.quatSubalgebraImag`, `TauCeti.CayleyDickson.inner_imaginary_eq_imaginaryForm`, `TauCeti.CayleyDickson.inner_eq_imaginaryForm`
- `TauCeti.CayleyDickson.mul_mul_eq_neg_mul_mul_of_orthogonal`, `TauCeti.CayleyDickson.associator_eq_two_smul_of_orthogonal`, `TauCeti.CayleyDickson.cayley_doubling_mul`
- `TauCeti.DivisionOctonionReal.AlgAut`, `TauCeti.DivisionOctonionReal.AlgAut.ofRingEquiv`, `TauCeti.DivisionOctonionReal.AlgAut.toLinearIsometryEquiv`, `TauCeti.DivisionOctonionReal.AlgAut.restrictImag`
- `TauCeti.DivisionOctonionReal.cayleyDoublingAut`, `TauCeti.DivisionOctonionReal.AlgAut.exists_map_cayleyTriple`, `TauCeti.DivisionOctonionReal.AlgAut.exists_map_pair_eq`, `TauCeti.DivisionOctonionReal.AlgAut.exists_map_eq_of_norm_eq`, `TauCeti.DivisionOctonionReal.exists_algAut_ne_one`

**Literature-linked results**

- *theorem, close match* — Cayley-Dickson doubling automorphisms and G2-transitivity on Cayley triples, orthonormal frames, and spheres in Im(O). (110 declarations; Baez 2001; Grigorian 2016)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Grigorian 2016](https://doi.org/10.1016/j.aim.2016.12.003), *G2-structures and octonion bundles*


### Canonical Constructions and Equivalences of Octonionic Hilbert Spaces

`PaperLib.Analysis.Octonion.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/Constructions.lean) · 32 public theorems · 7 definitions · 659 lines

Flags: 5 formalization caveats

Canonical models, conjugate duality, tensor products, `L²` orthogonal direct sums, and bundled isometric equivalences of octonionic pre-Hilbert and Hilbert spaces over `TauCeti.DivisionOctonionReal` (`TauCeti.CayleyDickson ℍ[ℝ]`), formalized under standard Lean axioms:

1. **Metric and inner-product inheritance**: `NormedAddCommGroup`, `valLinearIsometryEquiv`, `NormedSpace`, `InnerProductSpace`, and `CompleteSpace` on `NonAssocModule.ConjModule ℝ A H`, together with `IsNonAssocModule` and `IsLeftAltModule` inheritance on `WithLp p V`.
2. **Regular and conjugate octonionic Hilbert spaces**: `DivisionOctonionReal` (`⟪x, y⟫ₒ = x * star y`) and `NonAssocModule.ConjModule ℝ DivisionOctonionReal H` (`⟪x, y⟫ₒ = ⟪y.val, x.val⟫ₒ`), with second-associator duality formulas `octAssoc_conjModule` and `octAssoc_conjModule_eq_add`.
3. **Tensor products, completeness, and sharpness**: `H₁ ⊗[ℝ] H₂` as an octonionic pre-Hilbert space, completeness when one factor is finite-dimensional (`completeSpace_tensorProduct_of_finiteDimensional_left`, `completeSpace_tensorProduct_of_finiteDimensional_right`, `completeSpace_divisionOctonionReal_tensor_l2`), and infinite-dimensional incompleteness sharpness `not_completeSpace_octHilbert_tensorProduct`.
4. **Orthogonal direct sums and bundled equivalences**: `WithLp 2 (H₁ × H₂)` with split complete non-vacuity witness `exists_split_octHilbert_witness`, and `OctHilbertEquiv` with `OctHilbertEquiv.conjModuleConjModuleEquiv`.

**Main declarations**

- `NonAssocModule.ConjModule.instNormedAddCommGroup`, `NonAssocModule.ConjModule.valLinearIsometryEquiv`, `NonAssocModule.ConjModule.instNormedSpace`, `NonAssocModule.ConjModule.instInnerProductSpace`, `NonAssocModule.ConjModule.instCompleteSpace`, `WithLp.instIsNonAssocModule`, `WithLp.instIsLeftAltModule`.
- `OctonionHilbert.instOctInnerDivisionOctonionReal`, `OctonionHilbert.instIsOctPreHilbertDivisionOctonionReal`, `OctonionHilbert.instIsOctHilbertDivisionOctonionReal`, `OctonionHilbert.instOctInnerConjModule`, `OctonionHilbert.instIsOctPreHilbertConjModule`, `OctonionHilbert.instIsOctHilbertConjModule`, `OctonionHilbert.octAssoc_conjModule`, `OctonionHilbert.octAssoc_conjModule_eq_add`.
- `OctonionHilbert.octInnerTensorMap`, `OctonionHilbert.instOctInnerTensorProduct`, `OctonionHilbert.instIsOctPreHilbertTensorProduct`, `OctonionHilbert.completeSpace_tensorProduct_of_finiteDimensional_left`, `OctonionHilbert.completeSpace_tensorProduct_of_finiteDimensional_right`, `OctonionHilbert.completeSpace_divisionOctonionReal_tensor_l2`, `OctonionHilbert.not_completeSpace_octHilbert_tensorProduct`.
- `OctonionHilbert.instOctInnerWithLpProd`, `OctonionHilbert.instIsOctPreHilbertWithLpProd`, `OctonionHilbert.instIsOctHilbertWithLpProd`, `OctonionHilbert.exists_split_octHilbert_witness`, `OctonionHilbert.OctHilbertEquiv`, `OctonionHilbert.OctHilbertEquiv.conjModuleConjModuleEquiv`.

**Literature-linked results**

- *theorem, close match* — Completeness inheritance, conjugate duality, tensor inner products, and direct-sum decompositions of octonionic Hilbert spaces. (32 declarations; Goldstine & Horwitz 1964; Goldstine & Horwitz 1966; Rembielinski 1978; Huo & Ren 2022)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Goldstine & Horwitz 1964](https://doi.org/10.1007/bf01360723), *Hilbert space with non-associative scalars I*; [Goldstine & Horwitz 1966](https://doi.org/10.1007/bf01350041), *Hilbert space with non-associative scalars II*; [Rembielinski 1978](https://doi.org/10.1088/0305-4470/11/11/014), *Tensor product of the octonionic Hilbert spaces and colour confinement*; [Huo & Ren 2022](https://doi.org/10.1063/5.0085132), *Structure of octonionic Hilbert spaces with applications in the Parseval equality and Cayley–Dickson algebras*


### The Exponential Map on the Real Octonions

`PaperLib.Analysis.Octonion.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/Exponential.lean) · 71 public theorems · 6 definitions · 708 lines

This module develops left-iterated natural powers, the imaginary unit $6$-sphere, complex slice embeddings, and the exponential series on the real division octonions $\mathbb{O} = \mathrm{CayleyDickson}(\mathbb{H})$.

**Main declarations**

- `TauCeti.DivisionOctonionReal.pow`: left-iterated natural powers on `DivisionOctonionReal`.
- `TauCeti.DivisionOctonionReal.imaginaryUnitSphere`: the unit $6$-sphere of imaginary octonions.
- `TauCeti.DivisionOctonionReal.sliceEmbed`, `TauCeti.DivisionOctonionReal.sliceEmbedCLM`, `TauCeti.DivisionOctonionReal.sliceLinearIsometry`: complex slice embeddings into `DivisionOctonionReal`.
- `TauCeti.DivisionOctonionReal.exp`: the octonionic exponential series $\sum_{n=0}^{\infty} (n!)^{-1} x^n$.
- `TauCeti.DivisionOctonionReal.exp_sliceEmbed`: slice equivariance of `exp`.
- `TauCeti.DivisionOctonionReal.exp_eq`: closed-form formula for `exp` on `DivisionOctonionReal`.
- `TauCeti.DivisionOctonionReal.norm_exp`: norm identity `‖exp x‖ = Real.exp x.fst.re`.
- `TauCeti.DivisionOctonionReal.exp_fixedPt_iff`: fixed-point characterization of `exp`.

**Literature-linked results**

- *theorem, close match* — Artin power-associativity, octonionic Euler identity, norm preservation, and complex slice compatibility of exp. (71 declarations; Baez 2001; Ghiloni & Perotti 2010)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Ghiloni & Perotti 2010](https://doi.org/10.1016/j.aim.2010.08.015), *Slice regular functions on real alternative algebras*


### Octonionic Pre-Hilbert and Hilbert Spaces

`PaperLib.Analysis.Octonion.HilbertSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/HilbertSpace.lean) · 60 public theorems · 12 definitions · 775 lines

Flags: 1 formalization caveat

Foundations of left octonionic inner-product and Hilbert spaces over `TauCeti.DivisionOctonionReal` (`TauCeti.CayleyDickson ℍ[ℝ]`), formalized under standard Lean axioms:

1. **Euclidean and orthonormal Fano bridges**: `fanoBasis_orthonormal`, `fanoOrthonormalBasis`, `norm_star_divisionOctonionReal`, `eq_sum_re_mul_star_fanoBasis`, `eq_sum_re_star_mul_fanoBasis`.
2. **Core interfaces and Goldstine–Horwitz equivalence**: `OctInner` (`⟪u, v⟫ₒ`), `IsOctPreHilbert`, `IsOctHilbert`, `IsGoldstineHorwitzInner`, `IsOctonionInnerProduct`, `IsOctonionInnerProduct.toInnerProductSpaceCore`, `isGoldstineHorwitzInner_iff_isOctonionInnerProduct`, and `isOctPreHilbert_iff_isOctonionInnerProduct`.
3. **Para-linearity, second associator, Cauchy–Schwarz, and continuity**: `IsOctParaLinear`, `octAssoc`, `inner_modAssociator_left`, `octAssoc_swap`, `octAssoc_mul_left`, `mem_assocSubmodule_iff_octAssoc`, `octInner_smul_right`, `octInner_smul_smul`, `octInner_self`, `norm_oct_smul`, `norm_octInner_le`, `octInnerCLM`, `continuous_octInner`, `octSmulCLM`, and `continuous_oct_smul`.

**Main declarations**

- `OctonionHilbert.fanoBasis_orthonormal`, `OctonionHilbert.fanoOrthonormalBasis`, `OctonionHilbert.norm_star_divisionOctonionReal`, `OctonionHilbert.eq_sum_re_mul_star_fanoBasis`, `OctonionHilbert.eq_sum_re_star_mul_fanoBasis`.
- `OctonionHilbert.OctInner`, `OctonionHilbert.IsOctPreHilbert`, `OctonionHilbert.IsOctHilbert`, `OctonionHilbert.IsGoldstineHorwitzInner`, `OctonionHilbert.IsOctonionInnerProduct`, `OctonionHilbert.IsOctonionInnerProduct.toInnerProductSpaceCore`, `OctonionHilbert.isGoldstineHorwitzInner_iff_isOctonionInnerProduct`, `OctonionHilbert.isOctPreHilbert_iff_isOctonionInnerProduct`.
- `OctonionHilbert.IsOctParaLinear`, `OctonionHilbert.octAssoc`, `OctonionHilbert.inner_modAssociator_left`, `OctonionHilbert.octAssoc_swap`, `OctonionHilbert.octAssoc_mul_left`, `OctonionHilbert.mem_assocSubmodule_iff_octAssoc`, `OctonionHilbert.octInner_smul_right`, `OctonionHilbert.octInner_smul_smul`, `OctonionHilbert.octInner_self`, `OctonionHilbert.norm_oct_smul`, `OctonionHilbert.norm_octInner_le`, `OctonionHilbert.octInnerCLM`, `OctonionHilbert.continuous_octInner`, `OctonionHilbert.octSmulCLM`, `OctonionHilbert.continuous_oct_smul`.

**Literature-linked results**

- *theorem, close match* — Goldstine-Horwitz Cauchy-Schwarz, triangle, parallelogram, and Riesz-Frechet inner-product equivalences for octonionic Hilbert spaces. (60 declarations; Goldstine & Horwitz 1964; Goldstine & Horwitz 1966; Rembielinski 1978; Ludkovsky & Sprössig 2011)

**Sources**: [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Goldstine & Horwitz 1964](https://doi.org/10.1007/bf01360723), *Hilbert space with non-associative scalars I*; [Goldstine & Horwitz 1966](https://doi.org/10.1007/bf01350041), *Hilbert space with non-associative scalars II*; [Rembielinski 1978](https://doi.org/10.1088/0305-4470/11/11/014), *Tensor product of the octonionic Hilbert spaces and colour confinement*; [Ludkovsky & Sprössig 2011](https://doi.org/10.1080/17476933.2010.538845), *Spectral representations of operators in Hilbert spaces over quaternions and octonions*; [Huo & Ren 2022](https://doi.org/10.1063/5.0085132), *Structure of octonionic Hilbert spaces with applications in the Parseval equality and Cayley–Dickson algebras*


### Slice Regular Functions on the Real Octonions: Stem Functions and Cullen Regularity

`PaperLib.Analysis.Octonion.SliceRegular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/SliceRegular/Basic.lean) · 86 public theorems · 21 definitions · 1,343 lines

Flags: 1 formalization caveat

Foundational definitions and local properties of slice regular functions on the real division octonions $\mathbb{O} = \mathrm{CayleyDickson}(\mathbb{H})$:

1. **Axial $6$-spheres, circularization, and stem functions**:
- `TauCeti.DivisionOctonionReal.axialSphere`: the axial $6$-sphere $[p] = \{q \in \mathbb{O} \mid \mathrm{Re}(q) = \mathrm{Re}(p),\; \|q\| = \|p\|\}$.
- `TauCeti.DivisionOctonionReal.IsAxiallySymmetric`: axial symmetry ($p \in U \implies [p] \subseteq U$).
- `Complex.IsConjInvariant`: conjugation invariance of planar sets $D \subseteq \mathbb{C}$.
- `TauCeti.DivisionOctonionReal.circularization`: circularization $\Omega_D = \{\iota_I(z) \mid I \in \mathbb{S}_{\mathbb{O}},\; z \in D\}$.
- `TauCeti.DivisionOctonionReal.sliceCoord`, `TauCeti.DivisionOctonionReal.sliceImUnit`: polar-slice coordinates $(z_x, I_x)$ of $x \in \mathbb{O}$.
- `TauCeti.DivisionOctonionReal.IsStemPair`, `TauCeti.DivisionOctonionReal.inducedSliceFun`, `TauCeti.DivisionOctonionReal.IsHolomorphicStemPair`, `TauCeti.DivisionOctonionReal.IsSliceRegularOn`: stem-function formulation of slice regularity ($\mathcal{SR}(U)$).
2. **Cullen slice differentiability, difference quotients, and power-series closure**:
- `TauCeti.DivisionOctonionReal.leftSliceDerivMap`, `TauCeti.DivisionOctonionReal.HasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.leftSliceDeriv`, `TauCeti.DivisionOctonionReal.slicePreimage`, `TauCeti.DivisionOctonionReal.IsLeftSliceRegularOn`, `TauCeti.DivisionOctonionReal.IsSliceDomain`: Cullen left slice derivative, slice preimage $U_I = \iota_I^{-1}(U)$, left slice regularity, and slice domains.
- `TauCeti.DivisionOctonionReal.inducedSliceFun_sliceEmbed`: evaluation $\mathcal{I}(F_1, F_2)(\iota_I(z)) = F_1(z) + I F_2(z)$ on slices.
- `TauCeti.DivisionOctonionReal.cullenCR_iff_hasLeftSliceDerivAt`: equivalence of left slice differentiability with the Cullen--Cauchy--Riemann equation $\partial_\alpha(f \circ \iota_I) + I\,\partial_\beta(f \circ \iota_I) = 0$.
- `TauCeti.DivisionOctonionReal.tendsto_inv_sliceEmbed_mul_sub_iff_hasLeftSliceDerivAt`: non-associative difference-quotient characterization $\lim_{h \to 0} \iota_I(h)^{-1}(f(\iota_I(z + h)) - f(\iota_I(z))) = b$.
- `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_tsum_pow_mul`, `TauCeti.DivisionOctonionReal.hasLeftSliceDerivAt_tsum_pow_mul`: termwise slice differentiability of convergent right-coefficient power series $\sum_{n=0}^\infty x^n a_n$.
- `TauCeti.DivisionOctonionReal.IsSliceRegularOn.isLeftSliceRegularOn`, `TauCeti.DivisionOctonionReal.not_isLeftSliceRegularOn_star`: stem-regular functions are left slice regular, whereas octonionic conjugation $x \mapsto \bar{x}$ is nowhere left slice regular.

**Main declarations**

- `TauCeti.DivisionOctonionReal.axialSphere`, `TauCeti.DivisionOctonionReal.IsAxiallySymmetric`, `Complex.IsConjInvariant`, `TauCeti.DivisionOctonionReal.circularization`.
- `TauCeti.DivisionOctonionReal.IsStemPair`, `TauCeti.DivisionOctonionReal.inducedSliceFun`, `TauCeti.DivisionOctonionReal.IsHolomorphicStemPair`, `TauCeti.DivisionOctonionReal.IsSliceRegularOn`.
- `TauCeti.DivisionOctonionReal.leftSliceDerivMap`, `TauCeti.DivisionOctonionReal.HasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.leftSliceDeriv`, `TauCeti.DivisionOctonionReal.IsLeftSliceRegularOn`, `TauCeti.DivisionOctonionReal.IsSliceDomain`.
- `TauCeti.DivisionOctonionReal.inducedSliceFun_sliceEmbed`, `TauCeti.DivisionOctonionReal.cullenCR_iff_hasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.tendsto_inv_sliceEmbed_mul_sub_iff_hasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_tsum_pow_mul`, `TauCeti.DivisionOctonionReal.IsSliceRegularOn.isLeftSliceRegularOn`, `TauCeti.DivisionOctonionReal.not_isLeftSliceRegularOn_star`.

**Literature-linked results**

- *theorem, close match* — Equivalence between holomorphic stem-function induction and left Cullen slice differentiability on axially symmetric slice domains. (86 declarations; Ghiloni & Perotti 2010; Ghiloni & Perotti 2010; Baez 2001)

**Sources**: [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Ghiloni & Perotti 2010](https://doi.org/10.1016/j.aim.2010.08.015), *Slice regular functions on real alternative algebras*; [Ghiloni & Perotti 2010](https://doi.org/10.1007/s10231-010-0162-1), *Zeros of regular functions of quaternionic and octonionic variable: a division lemma and the camshaft effect*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Slice Regular Functions on the Real Octonions: Power Series and Bohr Bounds

`PaperLib.Analysis.Octonion.SliceRegular.PowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/SliceRegular/PowerSeries.lean) · 28 public theorems · 3 definitions · 946 lines

Maclaurin power-series expansions, sharp coefficient bounds, and classical Bohr inequalities for slice regular functions on the open unit ball $\mathbb{B} = B_{\mathbb{O}}(0, 1)$ of the real division octonions $\mathbb{O} = \mathrm{CayleyDickson}(\mathbb{H})$:

1. **Slice Maclaurin coefficients and unit-ball expansion**:
- `TauCeti.DivisionOctonionReal.sliceMaclaurinCoeff`: the $k$-th slice Maclaurin coefficient $a_k = \sum_{m=0}^3 \iota_{\mathbf{i}}\!\left(\frac{1}{k!}\frac{d^k}{dz^k}\big|_{z=0} \pi_{\mathbf{i}, e_m}(f(\iota_{\mathbf{i}}(z)))\right) e_m$.
- `TauCeti.DivisionOctonionReal.summable_norm_sliceMaclaurinCoeff_mul_pow`, `TauCeti.DivisionOctonionReal.summable_norm_pow_mul_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.summable_norm_pow_mul_sq_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.summable_nat_mul_norm_pow_mul_sq_sliceMaclaurinCoeff`: absolute, $L^2$, and area-weighted radial convergence of $\sum_{k=0}^\infty x^k a_k$ on $\mathbb{B}$.
- `TauCeti.DivisionOctonionReal.hasSum_pow_mul_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.tsum_pow_mul_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.sliceMaclaurinCoeff_eq_of_hasSum`: convergent right-coefficient Maclaurin series representation $f(x) = \sum_{k=0}^\infty x^k a_k$ on $\mathbb{B}$ and coefficient uniqueness.
2. **Sharp coefficient bounds and Bohr inequalities**:
- `TauCeti.DivisionOctonionReal.norm_sliceMaclaurinCoeff_le`: Xu's sharp coefficient bound $\|a_k\| \le 1 - \|a_0\|^2$ ($k \ge 1$) for bounded slice regular maps $f : \mathbb{B} \to \overline{\mathbb{B}}$.
- `TauCeti.DivisionOctonionReal.norm_sliceMaclaurinCoeff_le_of_re_le`: Ren--Wang's sharp Carath\'eodory coefficient bound $\|a_k\| \le 2(1 - \mathrm{Re}(a_0))$ ($k \ge 1$) when $\mathrm{Re}(f(x)) \le 1$ on $\mathbb{B}$.
- `TauCeti.DivisionOctonionReal.bohr_tsum_norm_pow_mul_le_one`, `TauCeti.DivisionOctonionReal.exists_strict_bohr_of_one_third_lt`, `TauCeti.DivisionOctonionReal.halfSpace_tsum_norm_pow_mul_le`: Xu's classical Bohr inequality on $\mathbb{B}$ with sharp radius $1 / 3$ and half-space Bohr inequality.
3. **Extremal slice M\"obius and Carath\'eodory families**:
- `TauCeti.DivisionOctonionReal.sliceBallMobius`, `TauCeti.DivisionOctonionReal.sliceHalfSpaceExtremal`: explicit slice regular extremal families witnessing sharpness of the Bohr radii on the unit ball and real half-space.

**Main declarations**

- `TauCeti.DivisionOctonionReal.sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.hasSum_pow_mul_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.tsum_pow_mul_sliceMaclaurinCoeff`, `TauCeti.DivisionOctonionReal.sliceMaclaurinCoeff_eq_of_hasSum`.
- `TauCeti.DivisionOctonionReal.norm_sliceMaclaurinCoeff_le`, `TauCeti.DivisionOctonionReal.norm_sliceMaclaurinCoeff_le_of_re_le`.
- `TauCeti.DivisionOctonionReal.bohr_tsum_norm_pow_mul_le_one`, `TauCeti.DivisionOctonionReal.exists_strict_bohr_of_one_third_lt`, `TauCeti.DivisionOctonionReal.halfSpace_tsum_norm_pow_mul_le`.
- `TauCeti.DivisionOctonionReal.sliceBallMobius`, `TauCeti.DivisionOctonionReal.sliceHalfSpaceExtremal`.

**Literature-linked results**

- *theorem, close match* — Unit-ball Maclaurin power-series expansions, sharp coefficient bounds, and classical Bohr radius theorems for octonionic slice regular functions. (28 declarations; Rocchetta, Gentili & Sarfatti 2012; Ghiloni & Perotti 2010)

**Sources**: [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili, Stoppato & Struppa 2022](https://doi.org/10.1007/978-3-031-07531-5), *Regular Functions of a Quaternionic Variable*; [Rocchetta, Gentili & Sarfatti 2012](https://doi.org/10.1002/mana.201100232), *The Bohr Theorem for slice regular functions*; [Ghiloni & Perotti 2010](https://doi.org/10.1016/j.aim.2010.08.015), *Slice regular functions on real alternative algebras*


### Slice Regular Functions on the Real Octonions: Representation Formula

`PaperLib.Analysis.Octonion.SliceRegular.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/SliceRegular/Representation.lean) · 28 public theorems · 3 definitions · 711 lines

Global function theory for slice regular functions on the real division octonions $\mathbb{O} = \mathrm{CayleyDickson}(\mathbb{H})$:

1. **Orthogonal slice projections and standard $\mathbf{i}$-splitting frame**:
- `TauCeti.DivisionOctonionReal.sliceProj`, `TauCeti.DivisionOctonionReal.sliceProjCLM`: orthogonal projection $\pi_{I, e}(y) = \langle y, e \rangle_{\mathbb{R}} + i \langle y, I e \rangle_{\mathbb{R}} \in \mathbb{C}$, left-multiplication equivariance $\pi_{I, e}(\iota_I(w) y) = w\,\pi_{I, e}(y)$, and Bessel bound $|\pi_{I, e}(y)| \le \|y\| \|e\|$.
- `TauCeti.DivisionOctonionReal.splittingFrame`, `TauCeti.DivisionOctonionReal.sum_sliceEmbed_imI_sliceProj_splittingFrame`: standard $\mathbf{i}$-splitting $4$-frame $(e_0, e_1, e_2, e_3)$ and orthogonal reconstruction $y = \sum_{m=0}^3 \iota_{\mathbf{i}}(\pi_{\mathbf{i}, e_m}(y)) e_m$.
2. **Splitting Lemma, Slice Liouville Theorem, Identity Principle, and Representation Formula**:
- `TauCeti.DivisionOctonionReal.hasDerivAt_sliceProj_of_hasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_imI_iff_holomorphic_splittingFrame`: octonionic Splitting Lemma.
- `TauCeti.DivisionOctonionReal.eq_const_of_isLeftSliceRegularOn_univ_of_bounded`: octonionic Slice Liouville Theorem.
- `TauCeti.DivisionOctonionReal.isPreconnected_slicePreimage_of_isSliceDomain`, `TauCeti.DivisionOctonionReal.eqOn_of_isLeftSliceRegularOn_of_accPt_real`, `TauCeti.DivisionOctonionReal.eqOn_of_isLeftSliceRegularOn_of_eqOn_real`: connectedness of slice preimages and Identity Principle on axially symmetric slice domains.
- `TauCeti.DivisionOctonionReal.leftSliceRegular_representation_formula`, `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_iff_isSliceRegularOn`: octonionic Representation Formula across slices $\mathbb{C}_I$ and $\mathbb{C}_J$, and full equivalence of Cullen slice regularity and stem-function slice regularity on axially symmetric slice domains.

**Main declarations**

- `TauCeti.DivisionOctonionReal.sliceProj`, `TauCeti.DivisionOctonionReal.sliceProjCLM`, `TauCeti.DivisionOctonionReal.splittingFrame`, `TauCeti.DivisionOctonionReal.sum_sliceEmbed_imI_sliceProj_splittingFrame`, `TauCeti.DivisionOctonionReal.exists_mem_imaginaryUnitSphere_sliceEmbed_eq`.
- `TauCeti.DivisionOctonionReal.hasDerivAt_sliceProj_of_hasLeftSliceDerivAt`, `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_imI_iff_holomorphic_splittingFrame`, `TauCeti.DivisionOctonionReal.eq_const_of_isLeftSliceRegularOn_univ_of_bounded`, `TauCeti.DivisionOctonionReal.eqOn_of_isLeftSliceRegularOn_of_accPt_real`, `TauCeti.DivisionOctonionReal.eqOn_of_isLeftSliceRegularOn_of_eqOn_real`, `TauCeti.DivisionOctonionReal.leftSliceRegular_representation_formula`, `TauCeti.DivisionOctonionReal.isLeftSliceRegularOn_iff_isSliceRegularOn`, `TauCeti.DivisionOctonionReal.isSliceRegularOn_tsum_pow_mul`.

**Literature-linked results**

- *theorem, close match* — Octonionic Splitting Lemma, Slice Liouville theorem, Identity Principle, and global axial Representation Formula. (28 declarations; Ghiloni & Perotti 2010; Ghiloni & Perotti 2010)

**Sources**: [Gentili, Stoppato & Struppa 2013](https://doi.org/10.1007/978-3-642-33871-7), *Regular Functions of a Quaternionic Variable*; [Gentili, Stoppato & Struppa 2022](https://doi.org/10.1007/978-3-031-07531-5), *Regular Functions of a Quaternionic Variable*; [Ghiloni & Perotti 2010](https://doi.org/10.1016/j.aim.2010.08.015), *Slice regular functions on real alternative algebras*; [Ghiloni & Perotti 2010](https://doi.org/10.1007/s10231-010-0162-1), *Zeros of regular functions of quaternionic and octonionic variable: a division lemma and the camshaft effect*


### Spherical Geometry of Imaginary Octonions

`PaperLib.Analysis.Octonion.SphericalGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/SphericalGeometry.lean) · 65 public theorems · 11 definitions · 953 lines

This module develops the spherical geometry of triples of imaginary real octonions in `TauCeti.CayleyDickson.imaginary ℝ` ($\mathrm{Im}\,\mathbb{O} \cong \mathbb{R}^7$):

1. **Alternating associator and quaternion-subalgebra vanishing**: Multilinearity and cyclic symmetry of `associatorImag`, together with vanishing of the associator on the quaternion subalgebra spanned by $\{1, a, b, a \times b\}$ (`associator_eq_zero_of_mem_span_quat`) and on `quatSubalgebraImag a b` (`associatorImag_eq_zero_of_mem_quatSubalgebraImag`), and orthonormal Gram--Schmidt reduction of pairs with nonvanishing cross product (`exists_orthonormal_pair_of_imaginaryCross_ne_zero`).
2. **Order-gate identity**: The continuous linear operator `orderGateOp a b : imaginary ℝ →L[ℝ] imaginary ℝ` sending $x \mapsto [a, b, x]$, its skew-adjointness `inner_orderGateOp_skew`, the order-gate square identity `orderGateOp_comp_orderGateOp` proved via $G_2$-transitivity and the standard Cayley table, and the orthogonal norm identity `norm_associatorImag_of_mem_orthogonal`.
3. **Escaping volume formula**: For all $a, b, c \in \mathrm{Im}\,\mathbb{O}$, $\|[a, b, c]\| = 2 \|a \times b\| \, \mathrm{dist}(c, \mathrm{quatSubalgebraImag}(a, b))$ (`norm_associatorImag_eq_two_mul_norm_cross_mul_infDist`), and the vanishing criterion $[a, b, c] = 0 \iff c \in \mathrm{quatSubalgebraImag}(a, b)$ when $a \times b \ne 0$.
4. **Triple invariants and the octonionic Pythagorean identity**: The scalar triple invariant `scalarThreeForm` ($I_4 = \langle a \times b, c \rangle$), associator norm `assocNorm` ($I_5 = \|[a, b, c]\|$), and Gram determinant `gramDet₃`, their $G_2$-invariance (`map_scalarThreeForm`, `map_assocNorm`, `map_gramDet₃`), and the identity $I_4^2 + \frac{1}{4} I_5^2 = \mathrm{gramDet}_3(a, b, c)$ for all imaginary triples (`octPythagorean_general`) and on $(S^6)^3$ (`octPythagorean_unit`).

**Main declarations**

- `Octonion.SphericalGeometry.associator_eq_zero_of_mem_span_quat`, `Octonion.SphericalGeometry.associatorImag_eq_zero_of_mem_quatSubalgebraImag`, `Octonion.SphericalGeometry.exists_orthonormal_pair_of_imaginaryCross_ne_zero`
- `Octonion.SphericalGeometry.orderGateOp`, `Octonion.SphericalGeometry.orderGateOp_comp_orderGateOp`, `Octonion.SphericalGeometry.norm_associatorImag_of_mem_orthogonal`
- `Octonion.SphericalGeometry.norm_associatorImag_eq_two_mul_norm_cross_mul_infDist`, `Octonion.SphericalGeometry.associatorImag_eq_zero_iff_mem_quatSubalgebraImag`
- `Octonion.SphericalGeometry.scalarThreeForm`, `Octonion.SphericalGeometry.assocNorm`, `Octonion.SphericalGeometry.gramDet₃`, `Octonion.SphericalGeometry.octPythagorean_general`, `Octonion.SphericalGeometry.gramDet₃_eq_of_unit`, `Octonion.SphericalGeometry.octPythagorean_unit`, `Octonion.SphericalGeometry.gramDet₃_nonneg`

**Literature-linked results**

- *theorem, close match* — Alternating trilinearity, vanishing on quaternion subalgebras, and the octonionic Pythagorean identity linking Gram determinants, three-forms, and associators. (65 declarations; Baez 2001; Harvey & Lawson 1982; Ohashi 2012)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Ohashi 2012](https://doi.org/10.1007/s10711-012-9733-1), *G 2-Congruence theorem for curves in purely imaginary octonions and its application*


### Twist Angle, $G_2$-Completeness, and Jacobian Rank $4$ on Imaginary Octonions

`PaperLib.Analysis.Octonion.TwistAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Octonion/TwistAngle.lean) · 28 public theorems · 11 definitions · 997 lines

Flags: 2 formalization caveats

This module develops the twist angle invariant $\psi(a, b, c) \in [0, \pi]$, $G_2$-completeness of the five spherical invariants on $(S^6)^3$, the rank-$4$ differential of the invariant map away from associative triples, and concrete Cayley and associative witnesses:

1. **Twist angle (`Octonion.TwistAngle.twistAngle`)**: Defined as $\arccos(I_4(a, b, c) / \sqrt{\mathrm{gramDet}_3(a, b, c)})$ when $\mathrm{gramDet}_3(a, b, c) > 0$ and $0$ otherwise, obeying $I_4 = \sqrt{\mathrm{gramDet}_3} \cos \psi$ and $I_5 = 2 \sqrt{\mathrm{gramDet}_3} \sin \psi$ for all triples, uniqueness in $[0, \pi]$, extreme characterizations at $\psi \in \{0, \pi\}$ and $\psi = \pi / 2$, and $G_2$-invariance (`Octonion.TwistAngle.map_twistAngle`).
2. **$G_2$-completeness** (`Octonion.TwistAngle.exists_map_triple_of_invariants_eq`): Any two unit imaginary triples $(a, b, c)$ and $(a', b', c')$ with equal pairwise inner products $\langle b, c \rangle$, $\langle a, c \rangle$, $\langle a, b \rangle$ and equal twist angles $\psi$ lie in the same $G_2$-orbit.
3. **Jacobian rank $4$**: The five-invariant map `octInvariantMap` is Fr\'echet differentiable away from associative triples (`hasFDerivAt_octInvariantMap`), and at every non-associative unit triple its differential `octInvariantFDeriv` restricted to the tangent space `tripleTangentSpace` has rank $4$ (`finrank_range_octInvariantFDerivOnTangent_eq_four`).
4. **Concrete witnesses**: The orthogonal Cayley triple $(\mathbf{i}, \mathbf{j}, \ell)$ achieves $(I_4, I_5, \mathrm{gramDet}_3, \psi) = (0, 2, 1, \pi / 2)$ with nonvanishing associator, while the associative triple $(\mathbf{i}, \mathbf{j}, \mathbf{i} \times \mathbf{j})$ achieves $(I_4, I_5, \mathrm{gramDet}_3, \psi) = (1, 0, 1, 0)$.

**Main declarations**

- `Octonion.TwistAngle.twistAngle`, `Octonion.TwistAngle.scalarThreeForm_eq_sqrt_gramDet₃_mul_cos_twistAngle`, `Octonion.TwistAngle.assocNorm_eq_two_mul_sqrt_gramDet₃_mul_sin_twistAngle`, `Octonion.TwistAngle.eq_twistAngle_of_mem_Icc_of_eq`, `Octonion.TwistAngle.assocNorm_eq_zero_iff_twistAngle_eq_zero_or_pi`, `Octonion.TwistAngle.twistAngle_eq_pi_div_two_iff`
- `Octonion.TwistAngle.map_twistAngle`, `Octonion.TwistAngle.exists_map_triple_of_gram_eq_of_twistAngle_eq`, `Octonion.TwistAngle.exists_map_triple_of_invariants_eq`
- `Octonion.TwistAngle.octInvariantMap`, `Octonion.TwistAngle.octInvariantFDeriv`, `Octonion.TwistAngle.tripleTangentSpace`, `Octonion.TwistAngle.hasFDerivAt_octInvariantMap`, `Octonion.TwistAngle.finrank_range_octInvariantFDerivOnTangent_eq_four`
- `Octonion.TwistAngle.stdImI`, `Octonion.TwistAngle.stdImJ`, `Octonion.TwistAngle.stdDoublingUnit`, `Octonion.TwistAngle.stdCayleyTriple_invariants`, `Octonion.TwistAngle.stdAssociativeTriple_invariants`

**Literature-linked results**

- *theorem, close match* — G2-completeness of the five spherical invariants on triples of unit imaginary octonions and rank-4 Jacobian regularity away from associative triples. (28 declarations; Lopatin & Zubkov 2024; Ohashi 2012; Harvey & Lawson 1982; Baez 2001)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Lopatin & Zubkov 2024](https://doi.org/10.2140/ant.2024.18.2157), *Separating G2-invariants of several octonions*; [Ohashi 2012](https://doi.org/10.1007/s10711-012-9733-1), *G 2-Congruence theorem for curves in purely imaginary octonions and its application*; [Harvey & Lawson 1982](https://doi.org/10.1007/bf02392726), *Calibrated geometries*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


