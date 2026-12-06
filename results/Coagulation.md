# Coagulation

Area `PaperLib.Analysis.Coagulation` of DeepMind's PaperLib: 17 modules, 487 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelCayley` | 17 | Abel's Binomial Identity, Cayley Tree Convolution, and Recursive Coagulation Bounds |
| `Basic` | 90 | Continuous Smoluchowski Coagulation Kernels, Operators, and Tail-Flux Identities |
| `BorelTanner` | 4 | Global Borel--Tanner Solution for Spatially Constant Initial Depletion Rate |
| `MaximalExistence` | 1 | Maximal Classical Solution and Blow-Up at Gelation for Spatial Coagulation |
| `MercerExamples` | 66 | Concrete Mercer Spatial Kernels, Spectral Gelation Formulas, and Asymmetric Normalization |
| `MercerKernel` | 62 | Mercer Spatial Kernels, Reproducing Kernel Hilbert Realizations, and Barycenters |
| `Replicator` | 55 | Replicator Dynamics, Variance Dissipation, Gelation Bounds, and Stationary Profiles |
| `Riccati` | 37 | Triangular Uniqueness, Riccati Equation, and Gelation-Time Bounds |
| `SecondMoment` | 12 | Uniform Moment-Series Control and Second-Moment ODEs |
| `Spatial` | 66 | Spatial Multiplicative Smoluchowski Coagulation Equations |
| `SpatialGlobal` | 9 | Pre-Gelation Barriers, Diagonal Extraction, Fatou Moment Bounds, and Local $m_2$ Control |
| `SpatialLocal` | 6 | Unconditional Local Existence and Uniqueness for Spatial Coagulation |
| `SpatialMaximal` | 4 | Fourth-Moment Gr\"onwall Propagation for Spatial Multiplicative Coagulation |
| `SpatialSubseq` | 1 | Diagonal Subsequence Local Existence for Spatial Coagulation |
| `ThirdMoment` | 14 | Third-Moment Propagation for Spatial Multiplicative Coagulation |
| `TruncatedODE` | 41 | Banach-Space ODE for the Finite-Mass-Cutoff Truncated Smoluchowski System |
| `TruncatedSystem` | 2 | Moment Estimates and Full System Properties for the Truncated Smoluchowski ODE |

### Abel's Binomial Identity, Cayley Tree Convolution, and Recursive Coagulation Bounds

`PaperLib.Analysis.Coagulation.AbelCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/AbelCayley.lean) · 17 public theorems · 3 definitions · 1,050 lines

This module proves Abel's binomial identity, the Cayley tree convolution identity, and the recursive integral representation $\lambda_t(k, x)$ for the discrete spatial multiplicative Smoluchowski equation with monodisperse initial data, establishing nonnegativity, $C^1$ regularity, and the Cayley tree mass bound $$\sum_{x \in S} \lambda_t(k, x) \le \frac{k^{k - 2}}{k!} (B t)^{k - 1}.$$

**Main declarations**

- `Coagulation.abel_binomial_identity`: Abel's binomial identity.
- `Coagulation.cayley_tree_conv`, `Coagulation.cayley_tree_conv_eq_mul`, `Coagulation.cayley_tree_conv_symm`: Cayley tree convolution identities.
- `Coagulation.spatialRecDepletion`: initial sitewise depletion rate $p(x)$.
- `Coagulation.spatialRecSeq`: recursive integral sequence $\lambda_t(k, x)$ for $k \in \mathbb{N}_+$.
- `Coagulation.spatialRecSeq_cayley_bound`: nonnegativity, global summability, and the Cayley tree mass bound for monodisperse unit-mass initial data.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Abel binomial identities, Cayley tree convolution, and recursive coagulation bounds. (17 declarations; Sprugnoli 1995; Haight & Breuer 1960)

**Sources**: [Sprugnoli 1995](https://doi.org/10.1016/0012-365x(93)e0220-x), *Riordan arrays and the Abel-Gould identity*; [Haight & Breuer 1960](https://doi.org/10.1093/biomet/47.1-2.143), *The Borel-Tanner distribution*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*


### Continuous Smoluchowski Coagulation Kernels, Operators, and Tail-Flux Identities

`PaperLib.Analysis.Coagulation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/Basic.lean) · 90 public theorems · 18 definitions · 1,329 lines

This module develops the one-dimensional continuous Smoluchowski coagulation equation on cluster volumes $v \in (0, \infty)$: admissible symmetric coagulation kernels with power-growth and half-interval submonotonicity bounds, concrete physical kernels (constant, additive, gravitational sedimentation, and the hydrodynamic rain kernel) together with a diagonal Gaussian counterexample to half-interval submonotonicity, the gain, folded-gain, and loss collision operators, the Filbet–Laurençot–Norris truncated first-moment tail-flux identity on $(0, M)$, and quantitative vanishing of the tail mass flux under algebraic decay $(1 + v)^{-q}$ for $q > \max(2, 1 + \gamma)$.

**Main declarations**

- `Coagulation.IsSymmetricKernel`, `Coagulation.HasPowerGrowthBound`, `Coagulation.IsSubmonotoneOnHalf`, `Coagulation.IsCoagulationKernel`: Borel-measurable nonnegative symmetric kernels on $(0, \infty)^2$, power-growth bounds, half-interval submonotonicity on $0 < w \le v / 2$, and the bundled kernel typeclass.
- `Coagulation.constKernel`, `Coagulation.sumKernel`, `Coagulation.sedimentationKernel`, `Coagulation.rainKernel`, `Coagulation.diagGaussianKernel`: constant, additive, gravitational sedimentation, hydrodynamic rain ($\beta = 2/3$, $\gamma = 4/3$), and diagonal Gaussian kernels.
- `Coagulation.gainOp`, `Coagulation.foldedGainOp`, `Coagulation.lossRate`, `Coagulation.lossOp`, `Coagulation.smoluchowskiOp`, `Coagulation.gainOp_eq_foldedGainOp`: continuous Smoluchowski operators and the folded-gain reflection identity on $(0, v / 2)$.
- `Coagulation.setIntegral_mul_smoluchowskiOp_Ioo`: exact truncated first-moment tail-flux identity $\int_0^M v Q(K, f)(v) \, dv = -\int_0^M \int_{M-w}^\infty w K(w, u) f(w) f(u) \, du \, dw$.
- `Coagulation.tailEnvelopeIntegral`, `Coagulation.tailEnvelopeIntegral_le`, `Coagulation.tendsto_tailEnvelopeIntegral_zero`, `Coagulation.abs_setIntegral_mul_smoluchowskiOp_Ioo_le`, `Coagulation.tendsto_tailFlux_zero_of_rpow_bound`, `Coagulation.tendsto_setIntegral_mul_smoluchowskiOp_zero_of_rpow_bound`: quantitative algebraic tail-flux envelope decay and asymptotic mass conservation under $(1 + v)^{-q}$ bounds.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for continuous Smoluchowski coagulation kernels, folding operators, and tail-flux identities. (90 declarations; Leyvraz 2003; Norris 1999; Ball & Carr 1990)

**Sources**: [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Norris 1999](https://doi.org/10.1214/aoap/1029962598), *Smoluchowski's coagulation equation: uniqueness, nonuniqueness and a hydrodynamic limit for the stochastic coalescent*; [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Global Borel--Tanner Solution for Spatially Constant Initial Depletion Rate

`PaperLib.Analysis.Coagulation.BorelTanner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/BorelTanner.lean) · 4 public theorems · 5 definitions · 897 lines

Flags: 1 formalization caveat

This module proves the explicit Borel--Tanner closed-form solution for the spatial multiplicative Smoluchowski equation when the initial sitewise depletion rate $p(x) \equiv \bar{p} \ge 0$ is spatially constant, together with the explicit second-moment law $M_2(t) = M_1(0) / (1 - \bar{p} t)$ on $[0, t_{\mathrm{gel}})$ and blow-up at $t_{\mathrm{gel}} = 1 / \bar{p}$ when $\bar{p} > 0$.

**Main declarations**

- `Coagulation.borelTannerSol`: explicit Borel--Tanner cluster density formula.
- `Coagulation.spatialRecSeq_eq_borelTannerSol`: agreement of `Coagulation.spatialRecSeq` with `Coagulation.borelTannerSol` for spatially constant initial depletion rate.
- `Coagulation.borelTannerSol_isSpatialCoagSol`: classical solution status on $[0, t_{\mathrm{gel}})$, uniform moment convergence, uniform first- and second-moment control on compact subintervals, exact $M_2(t) = M_1(0) / (1 - \bar{p} t)$, and blow-up as $t \uparrow 1 / \bar{p}$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for explicit Borel-Tanner closed-form solution for spatially constant initial depletion rate. (4 declarations; Haight & Breuer 1960; Haight 1961)

**Sources**: [Haight & Breuer 1960](https://doi.org/10.1093/biomet/47.1-2.143), *The Borel-Tanner distribution*; [Haight 1961](https://doi.org/10.1093/biomet/48.1-2.167), *A distribution analogous to the Borel-Tanner*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*


### Maximal Classical Solution and Blow-Up at Gelation for Spatial Coagulation

`PaperLib.Analysis.Coagulation.MaximalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/MaximalExistence.lean) · 1 public theorems · 1 definitions · 1,396 lines

This module proves `thm:coag-maximal-sol-blowup` (`Coagulation.spatialCoag_maximal_existence`): for any countable nonempty site space $S$, bounded nonnegative interaction kernel $0 \le G(x, y) \le B$, and nonnegative initial datum $\lambda_0$ with $0 < M_2(0)$ and $M_4(0) < \infty$, there exists a maximal classical solution $\lambda : \mathbb{R} \times \mathbb{N}_+ \times S \to \mathbb{R}$ on $[0, t_{\mathrm{gel}})$ satisfying:

1. $\lambda_0$ preservation and lower bound $t_{\mathrm{gel}} \ge (B M_2(0))^{-1}$ ($t_{\mathrm{gel}} = \infty$ if $B = 0$);
2. classical solution regularity together with `HasUniformFirstMomentControl`, `HasUniformSecondMomentControl`, `HasSizeSeriesUniformControl`, and $M_4(t) < \infty$ on every $[0, T)$ with $T < t_{\mathrm{gel}}$;
3. uniqueness on $[0, t_{\mathrm{gel}})$ among all solutions satisfying `HasUniformFirstMomentControl`, and maximality (non-extendability past $t_{\mathrm{gel}}$) among all solutions satisfying `HasUniformFirstMomentControl` and `HasUniformSecondMomentControl`;
4. blow-up of the global second moment $\lim_{t \to t_{\mathrm{gel}}^-} M_2(t) = +\infty$ whenever $t_{\mathrm{gel}} < \infty$.

**Main declarations**

- `Coagulation.spatialCoag_maximal_existence`: existence, uniqueness, maximality, and gelation-time blow-up of the classical spatial coagulation solution (`thm:coag-maximal-sol-blowup`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for maximal classical solution and finite-time gelation blow-up for spatial coagulation. (1 declaration; Jeon 1998; Norris 1999; Leyvraz 2003)

**Sources**: [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [Norris 1999](https://doi.org/10.1214/aoap/1029962598), *Smoluchowski's coagulation equation: uniqueness, nonuniqueness and a hydrodynamic limit for the stochastic coalescent*; [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Concrete Mercer Spatial Kernels, Spectral Gelation Formulas, and Asymmetric Normalization

`PaperLib.Analysis.Coagulation.MercerExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/MercerExamples.lean) · 66 public theorems · 9 definitions · 1,203 lines

Instantiations of the Mercer replicator framework (`PaperLib.Analysis.Coagulation.MercerKernel`, `PaperLib.Analysis.Coagulation.Replicator`) for five canonical classes of spatial kernels and general identities for the asymmetric Markov normalization:

1. **Rank-one and constant spatial kernels**: $G(x, y) = w(x)\,w(y)$ (`Coagulation.rankOneKernel`) and $G(x, y) \equiv C$ (`Coagulation.constSpatialKernel`).
2. **Finite-dimensional feature maps**: $G(x, y) = \langle \psi(x), \psi(y) \rangle_E$ (`Coagulation.innerFeatureKernel`).
3. **Radial positive-semidefinite kernels on metric spaces**: $G(x, y) = \kappa(d(x, y))$ (`Coagulation.radialKernel`), including the Dirac characterization of $\alpha(q) = \kappa(0)$.
4. **Cyclic translation-invariant kernels on $\mathbb{Z}/L\mathbb{Z}$**: $G(x, y) = g(x - y)$ (`Coagulation.cyclicKernel`, `Coagulation.unitaryDftFun`), exact Plancherel formulas for $\alpha(t)$ and $\alpha_{\max}$, and spectral-peak bounds.
5. **Reversible Markov semigroup kernels**: $S_s(x, y) = \sqrt{\pi(x)/\pi(y)}\,P_s(x, y)$ (`Coagulation.symmMarkovKernel`), finite-state eigenbasis expansion (`Matrix.symmetrizedMarkov`), and the non-symmetric normalization $P_s(x, y)/\sqrt{\pi(x)\pi(y)}$ (`Coagulation.asymMarkovKernel`).

**Main declarations**

- `Coagulation.rankOneKernel`, `Coagulation.rankOneKernel_isMercerKernel`, `Coagulation.kernelQuadForm_rankOneKernel`, `Coagulation.rankOneKernel_gelationTime_bounds`, `Coagulation.constSpatialKernel`, `Coagulation.constSpatialKernel_gelationTime_eq`.
- `Coagulation.innerFeatureKernel`, `Coagulation.innerFeatureKernel_isMercerKernel`, `Coagulation.innerFeatureKernel_gelationTime_bounds`, `Coagulation.euclideanFeatureKernel_gelationTime_bounds`.
- `Coagulation.radialKernel`, `Coagulation.radialKernel_isMercerKernel`, `Coagulation.mercerAlphaMax_radialKernel`, `Coagulation.radialKernel_eq_diag_iff_single`, `Coagulation.radialKernel_gelationTime_bounds`.
- `Coagulation.cyclicKernel`, `Coagulation.unitaryDftFun`, `Coagulation.cyclicKernel_isMercerKernel`, `Coagulation.kernelQuadForm_cyclicKernel`, `Coagulation.mercerAlphaMax_cyclicKernel`, `Coagulation.cyclicKernel_gelationTime_bounds`.
- `Coagulation.symmMarkovKernel`, `Coagulation.symmMarkovKernel_isMercerKernel`, `Coagulation.mercerAlphaMax_symmMarkovKernel`, `Coagulation.kernelQuadForm_symmMarkovKernel_spectral`, `Coagulation.symmMarkovKernel_gelationTime_bounds`.
- `Coagulation.asymMarkovKernel`, `Coagulation.asymMarkovKernel_swap_eq`, `Coagulation.asymMarkovKernel_ne_swap`.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for concrete Mercer spatial kernels, spectral gelation formulas, and asymmetric kernel examples. (66 declarations; Carmeli, De Vito & Toigo 2006; Leyvraz 2003)

**Sources**: [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*; [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Mercer Spatial Kernels, Reproducing Kernel Hilbert Realizations, and Barycenters

`PaperLib.Analysis.Coagulation.MercerKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/MercerKernel.lean) · 62 public theorems · 8 definitions · 550 lines

Flags: 1 formalization caveat

Positive-semidefinite and Mercer spatial kernels on a discrete type $S$, their Kolmogorov--Aronszajn equivalence via `Matrix.PosSemidef.KolmogorovSpace`, probability profiles on $\Delta(S)$, quadratic payoffs, and Hilbert-space barycenter identities.

**Main declarations**

- `Coagulation.IsPosSemidefKernel`, `Coagulation.isPosSemidefKernel_iff_finite_sum`, `Coagulation.isPosSemidefKernel_iff_pos_finite_sum`: finite quadratic-form characterization of positive-semidefinite spatial kernels.
- `Coagulation.IsMercerKernel`, `Coagulation.IsMercerKernel.of_preInner`, `Coagulation.IsMercerKernel.of_hilbert`, `Coagulation.aronszajnFeature`, `Coagulation.isMercerKernel_iff_symm_bdd_posSemidef`: Kolmogorov--Aronszajn characterization and canonical reproducing-kernel Hilbert realization.
- `Coagulation.IsProbProfile`, `Coagulation.kernelMulVec`, `Coagulation.kernelQuadForm`, `Coagulation.mercerAlphaMax`, `Coagulation.abs_kernelMulVec_sub_le`, `Coagulation.abs_kernelQuadForm_sub_le`: probability simplex, matrix-vector action, quadratic payoffs, and $\ell^1$ Lipschitz bounds.
- `Coagulation.barycenter`, `Coagulation.barycenter_summable`, `Coagulation.kernelQuadForm_eq_norm_barycenter_sq`, `Coagulation.mercerAlphaMax_eq_iSup_norm_sq`, `Coagulation.mercerAlphaMax_eq_iSup_diag`: Hilbert barycenter identity and simplex maximum equality $\alpha_{\max} = \sup_{x \in S} G(x, x)$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Mercer spatial kernels, reproducing kernel Hilbert realizations, and barycenters. (62 declarations; Carmeli, De Vito & Toigo 2006; Conway 2007)

**Sources**: [Carmeli, De Vito & Toigo 2006](https://doi.org/10.1142/s0219530506000838), *Vector Valued Reproducing Kernel Hilbert Spaces of Integrable Functions and Mercer Theorem*; [Conway 2007](https://doi.org/10.1007/978-1-4757-4383-8), *A Course in Functional Analysis*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Replicator Dynamics, Variance Dissipation, Gelation Bounds, and Stationary Profiles

`PaperLib.Analysis.Coagulation.Replicator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/Replicator.lean) · 55 public theorems · 6 definitions · 1,403 lines

Flags: 1 formalization caveat

Time-rescaled evolutionary replicator dynamics for the normalized second-moment profile $p_t(x) = m_2(x, t) / M_2(t)$ of the discrete spatial multiplicative Smoluchowski equation (`PaperLib.Analysis.Coagulation.Spatial`, `PaperLib.Analysis.Coagulation.MercerKernel`):

1. **Time rescaling and replicator ODE**: `Coagulation.preGelInterval`, `Coagulation.tauRescale`, `Coagulation.invTauRescale`, `Coagulation.normProfile`, `Coagulation.alphaPayoff`, `Coagulation.hasDerivWithinAt_riccati_of_Ico_sum`, `Coagulation.hasDerivWithinAt_normProfile`, `Coagulation.hasDerivWithinAt_normProfile_rescaled`, `Coagulation.normProfile_rescaled_le_exp_mul`.
2. **Variance dissipation and sharp Mercer gelation bounds**: `Coagulation.hasDerivWithinAt_alphaPayoff_rescaled`, `Coagulation.alphaPayoff_rescaled_monotoneOn`, `Coagulation.alphaPayoff_monotoneOn`, `Coagulation.inv_M2_bounds`, `Coagulation.mercer_gelationTime_lower_bound`, `Coagulation.mercer_gelationTime_upper_bound`, `Coagulation.mercer_gelationTime_bounds_compare_kernelInf_kernelSup`.
3. **Stationary profiles and non-gelation**: `Coagulation.IsStationaryProfile`, `Coagulation.isStationaryProfile_iff_normProfile_eq`, `Coagulation.gelationTime_eq_of_isStationaryProfile`, `Coagulation.kernelMulVec_eq_zero_of_kernelQuadForm_eq_zero`, `Coagulation.nonGelation_of_alphaPayoff_zero`, `Coagulation.isStationaryProfile_uniform_iff_constant_row_sum`, `Coagulation.isStochasticMatrix_inv_mul_of_constant_row_sum`.

**Public declarations** (extracted from source; the module docstring lists none)

`preGelInterval`, `preGelInterval_def`, `tauRescale`, `tauRescale_def`, `invTauRescale`, `invTauRescale_def`, `normProfile`, `normProfile_def`, `normProfile_apply`, `alphaPayoff`, `alphaPayoff_def`, `hasDerivWithinAt_riccati_of_Ico_sum`, `hasDerivWithinAt_normProfile`, `hasDerivWithinAt_normProfile_rescaled`, `normProfile_rescaled_le_exp_mul`, `hasDerivWithinAt_alphaPayoff_rescaled`, `alphaPayoff_rescaled_monotoneOn`, `alphaPayoff_monotoneOn`, `inv_M2_bounds`, `mercer_gelationTime_lower_bound`, `mercer_gelationTime_upper_bound`, `mercer_gelationTime_bounds_compare_kernelInf_kernelSup`, `IsStationaryProfile`, `isStationaryProfile_def`, `isStationaryProfile_iff`, `isStationaryProfile_iff_normProfile_eq`, `gelationTime_eq_of_isStationaryProfile`, `kernelMulVec_eq_zero_of_kernelQuadForm_eq_zero`, `nonGelation_of_alphaPayoff_zero`, `isStationaryProfile_uniform_iff_constant_row_sum`

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for time-rescaled replicator dynamics, variance dissipation, gelation bounds, and stationary profiles. (55 declarations; Leyvraz 2003; Menon & Pego 2003)

**Sources**: [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Menon & Pego 2003](https://doi.org/10.1002/cpa.3048), *Approach to self-similarity in Smoluchowski's coagulation equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*


### Triangular Uniqueness, Riccati Equation, and Gelation-Time Bounds

`PaperLib.Analysis.Coagulation.Riccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/Riccati.lean) · 37 public theorems · 4 definitions · 1,150 lines

Flags: 1 formalization caveat

This module continues the analysis of the spatial multiplicative Smoluchowski coagulation equations from `PaperLib.Analysis.Coagulation.Spatial`, `PaperLib.Analysis.Coagulation.ThirdMoment`, and `PaperLib.Analysis.Coagulation.SecondMoment`. It establishes the triangular recursive linear ODE and explicit integral representation with solution uniqueness under condition (A1), the Riccati ODE for $M_2(t)$ characterizing the gelation time $t_{\mathrm{gel}}$, and general kernel bounds together with the constant-kernel equality criterion.

**Main declarations**

- `Coagulation.localDepletionRate`, `Coagulation.triangularSource`, `Coagulation.hasDerivWithinAt_add_mul_localDepletionRate`, `Coagulation.eq_exp_neg_mul_integral_triangularSource`, `Coagulation.eqOn_of_isSpatialCoagSol_eqOn_zero`: triangular linear ODE, explicit recursive integral formula, and solution uniqueness under (A1).
- `Coagulation.normSecondMoment`, `Coagulation.effectiveRate`, `Coagulation.hasDerivWithinAt_globalMoment_two_eq_effectiveRate`, `Coagulation.inv_globalMoment_two_eq`, `Coagulation.gelationTime_eq_sInf_integral_effectiveRate`: Riccati ODE for $M_2(t)$ and exact characterization of $t_{\mathrm{gel}}$.
- `Coagulation.kernelInf_le_effectiveRate`, `Coagulation.effectiveRate_le_kernelSup`, `Coagulation.inv_kernelSup_le_gelationTime`, `Coagulation.gelationTime_le_inv_kernelInf`, `Coagulation.inv_globalMoment_two_zero_le_gelationTime_of_kernelSup_le_one`, `Coagulation.inv_bound_mul_le_gelationTime`, `Coagulation.gelationTime_bounds_eq_iff`: general kernel bounds on $t_{\mathrm{gel}}$ and the constant-kernel equality criterion.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for triangular uniqueness, Riccati differential equations, and gelation-time bounds. (37 declarations; McLeod 1962; Leyvraz 2003)

**Sources**: [McLeod 1962](https://doi.org/10.1093/qmath/13.1.119), *On an infinite set of non-linear differential equations*; [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Uniform Moment-Series Control and Second-Moment ODEs

`PaperLib.Analysis.Coagulation.SecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/SecondMoment.lean) · 12 public theorems · 2 definitions · 1,088 lines

This module establishes the uniform moment-series criteria (`HasSizeSeriesUniformControl` and `Coagulation.HasUniformSpatialMomentMajorant`), their verification from fourth-moment bounds, and the local and global second-moment ODEs (`Coagulation.hasDerivWithinAt_localMoment_two` and `Coagulation.hasDerivWithinAt_globalMoment_two`) on $[0, T_1)$.

**Main declarations**

- `Coagulation.HasSizeSeriesUniformControl`, `Coagulation.HasUniformSpatialMomentMajorant`: uniform tail criteria on compact subintervals $[0, T] \subset [0, T_1)$.
- `Coagulation.hasUniformFirstMomentControl_of_momentFour`, `Coagulation.hasUniformSecondMomentControl_of_momentFour`, `Coagulation.hasSizeSeriesUniformControl_of_momentFour`: sufficiency from global fourth-moment bounds and uniform spatial majorants (with `[Finite S]` specializations).
- `Coagulation.hasDerivWithinAt_localMoment_two`, `Coagulation.continuousOn_localMoment_two`, `Coagulation.hasDerivWithinAt_globalMoment_two`, `Coagulation.continuousOn_globalMoment_two`, `Coagulation.monotoneOn_globalMoment_two`: local and global second-moment ODEs, continuity, and monotonicity.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for uniform moment-series control and second-moment ordinary differential equations. (12 declarations; Ball & Carr 1990; Jeon 1998)

**Sources**: [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Spatial Multiplicative Smoluchowski Coagulation Equations

`PaperLib.Analysis.Coagulation.Spatial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/Spatial.lean) · 66 public theorems · 18 definitions · 1,287 lines

Flags: 1 formalization caveat

This module develops the discrete spatial Smoluchowski coagulation equation with multiplicative cluster-size interaction $K((i, x), (j, y)) = i j G(x, y)$ on a spatial site set $S$ and positive integer cluster sizes $i \in \mathbb{N}_+$, including spatial kernels, monodisperse initial distributions, local and global moments, gelation time, uniform moment-control conditions (A1) and (A2), local mass conservation, third-moment propagation, and the second-moment ODEs.

**Main declarations**

- `Coagulation.IsBoundedNonnegKernel`, `Coagulation.IsBoundedPosKernel`, `Coagulation.kernelInf`, `Coagulation.kernelSup`: uniformly bounded spatial kernels on $S^2$ and their global infimum and supremum.
- `Coagulation.IsMonodisperseIC`: monodisperse initial cluster distributions supported on monomers with unit total mass $\sum_{x \in S} \lambda_0(1, x) = 1$.
- `Coagulation.localMomentENN`, `Coagulation.localMoment`, `Coagulation.globalMomentENN`, `Coagulation.globalMoment`, `Coagulation.gelationTime`: extended nonnegative and real-valued sitewise and global $k$-th cluster-size moments, together with the gelation time $t_{\mathrm{gel}}$.
- `Coagulation.spatialCoagGain`, `Coagulation.spatialCoagLoss`, `Coagulation.spatialCoagRHS`, `Coagulation.IsSpatialCoagSol`: the spatial multiplicative Smoluchowski gain/loss operators and solution predicate on $[0, T_1)$.
- `Coagulation.HasUniformFirstMomentControl`, `Coagulation.HasUniformSecondMomentControl`: uniform spatial moment-control conditions (A1) and (A2) on $[0, T_1)$.
- `Coagulation.localMoment_one_le_init`, `Coagulation.hasUniformFirstMomentControl_of_bdd`, `Coagulation.localMoment_one_eq_init`: first-moment monotonicity and local mass conservation $m_1(x, t) = m_1(x, 0)$ under condition (A1).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for spatial multiplicative Smoluchowski coagulation equations and moment hierarchy. (66 declarations; Norris 1999; Ball & Carr 1990; Leyvraz 2003)

**Sources**: [Norris 1999](https://doi.org/10.1214/aoap/1029962598), *Smoluchowski's coagulation equation: uniqueness, nonuniqueness and a hydrodynamic limit for the stochastic coalescent*; [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [Leyvraz 2003](https://doi.org/10.1016/s0370-1573(03)00241-2), *Scaling theory and exactly solved models in the kinetics of irreversible aggregation*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Pre-Gelation Barriers, Diagonal Extraction, Fatou Moment Bounds, and Local $m_2$ Control

`PaperLib.Analysis.Coagulation.SpatialGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/SpatialGlobal.lean) · 9 public theorems · 2 definitions · 1,135 lines

Flags: 1 formalization caveat

This module develops the compact-interval uniform equicontinuity, Cantor diagonal subsequence extraction, Fatou moment inequalities, and local second-moment Gr\"onwall propagation underlying pre-gelation existence for the discrete spatial multiplicative Smoluchowski coagulation system with bounded nonnegative kernel $0 \le G(x, y) \le B$:

1. `Coagulation.preGelThreshold` and `Coagulation.m2Barrier`: universal pre-gelation threshold $T_* = (B M_2(0))^{-1}$ (or $\infty$ when $B = 0$) and Riccati upper barrier $M_2(0) / (1 - B M_2(0) t)$.
2. `Coagulation.spatialCoag_diagonal_subseq`: Arzel\`a--Ascoli and Cantor diagonal subsequence extraction on `Coagulation.truncSolSeq` converging uniformly on compact subintervals of $[0, T_*)$ at every $(i, x) \in \mathbb{N}_+ \times S$.
3. `Coagulation.fatou_globalMoment_le` and `Coagulation.fatou_localMoment_le`: Fatou lower semicontinuity bounds transferring uniform truncated moment estimates to pointwise limits.
4. `Coagulation.spatialCoag_local_m2_gronwall`: local second-moment Gr\"onwall inequality $m_2(x, t) \le m_2(x, 0) \exp\bigl(B \int_0^t M_2(s)\,ds\bigr)$ for classical solutions.

**Main declarations**

- `Coagulation.preGelThreshold`, `Coagulation.m2Barrier`: pre-gelation threshold and Riccati second-moment barrier.
- `Coagulation.spatialCoag_diagonal_subseq`: diagonal subsequence uniform convergence on compact subintervals of $[0, T_*)$.
- `Coagulation.fatou_globalMoment_le`, `Coagulation.fatou_localMoment_le`: Fatou moment bounds for convergent cluster-density sequences.
- `Coagulation.spatialCoag_local_m2_gronwall`: local second-moment Gr\"onwall bound.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for pre-gelation barriers, diagonal extraction, Fatou moment bounds, and local second-moment control. (9 declarations; Jeon 1998; Norris 1999)

**Sources**: [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [Norris 1999](https://doi.org/10.1214/aoap/1029962598), *Smoluchowski's coagulation equation: uniqueness, nonuniqueness and a hydrodynamic limit for the stochastic coalescent*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


### Unconditional Local Existence and Uniqueness for Spatial Coagulation

`PaperLib.Analysis.Coagulation.SpatialLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/SpatialLocal.lean) · 6 public theorems · 0 definitions · 1,164 lines

This module proves uniform moment convergence, classical ODE satisfaction, and moment control for `Coagulation.spatialRecSeq` from summable cluster-mass majorants, yielding unconditional local existence of solutions on $[0, 1 / (e B))$ for monodisperse unit-mass initial data together with uniqueness under first-moment control.

**Main declarations**

- `Coagulation.spatialRecSeq_sol_of_majorant`: uniform moment convergence, classical solution, and first- and second-moment control from a summable mass majorant.
- `Coagulation.spatialRecSeq_isSpatialCoagSol_local`: unconditional local classical solution on $[0, 1 / (e B))$ for monodisperse unit-mass initial data.
- `Coagulation.eq_spatialRecSeq_of_isSpatialCoagSol`: uniqueness on $[0, T_1)$ among spatial solutions with monodisperse initial data and first-moment control.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for unconditional local existence and uniqueness for spatial multiplicative coagulation. (6 declarations; Ball & Carr 1990; McLeod 1962)

**Sources**: [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [McLeod 1962](https://doi.org/10.1093/qmath/13.1.119), *On an infinite set of non-linear differential equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Fourth-Moment Gr\"onwall Propagation for Spatial Multiplicative Coagulation

`PaperLib.Analysis.Coagulation.SpatialMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/SpatialMaximal.lean) · 4 public theorems · 2 definitions · 728 lines

This module proves global fourth-moment Gr\"onwall propagation for classical solutions of the discrete spatial multiplicative Smoluchowski coagulation system with bounded nonnegative kernel $0 \le G(x, y) \le B$: under local boundedness of $M_2$ and finite initial moments $M_1(0) < \infty$ and $M_4(0) < \infty$, the global fourth moment satisfies $M_4(t) \le M_4(0) \exp\bigl(7 B \int_0^t M_2(s)\,ds\bigr) < \infty$ on $[0, T_1)$, preventing fourth-moment blow-up prior to second-moment gelation.

**Main declarations**

- `Coagulation.preGelThreshold_pos`, `Coagulation.m2Barrier_le_of_le`: positivity and monotonicity bounds for `Coagulation.preGelThreshold` and `Coagulation.m2Barrier`.
- `Coagulation.globalMomentENN_four_le`, `Coagulation.globalMoment_four_le`: global fourth-moment Gr\"onwall propagation on $[0, T_1)$.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for fourth-moment Gronwall propagation for spatial multiplicative coagulation. (4 declarations; Jeon 1998; Menon & Pego 2003)

**Sources**: [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [Menon & Pego 2003](https://doi.org/10.1002/cpa.3048), *Approach to self-similarity in Smoluchowski's coagulation equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Diagonal Subsequence Local Existence for Spatial Coagulation

`PaperLib.Analysis.Coagulation.SpatialSubseq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/SpatialSubseq.lean) · 1 public theorems · 0 definitions · 1,408 lines

This module proves `thm:coag-spatial-subseq` (`Coagulation.spatialCoag_subseq_existence`): for any countable nonempty site space $S$, bounded nonnegative interaction kernel $0 \le G(x, y) \le B$, and nonnegative initial datum $\lambda_0$ with $0 < M_2(0) < \infty$, the diagonal subsequence extracted from `Coagulation.truncSolSeq` produces a classical solution $\lambda$ of the spatial multiplicative Smoluchowski equations on $[0, (B M_2(0))^{-1})$ (or $[0, \infty)$ when $B = 0$) satisfying:

1. $\lambda_0(i, x)$ initial data preservation and uniform convergence on compact subintervals;
2. local mass non-increase $m_1(x, t) \le m_1(x, 0)$, global Riccati barrier $M_2(t) \le m_2\text{-barrier}(t)$, and local second-moment Gr\"onwall bound $m_2(x, t) \le m_2(x, 0) \exp\bigl(B \int_0^t M_2(s)\,ds\bigr)$;
3. whenever $M_4(0) < \infty$, global third- and fourth-moment Gr\"onwall bounds together with conditions (A1), (A2), and `HasSizeSeriesUniformControl` on every $[0, T)$ with $T < (B M_2(0))^{-1}$ (or every $T > 0$ when $B = 0$).

**Main declarations**

- `Coagulation.spatialCoag_subseq_existence`: diagonal subsequence local existence on $[0, T_*)$ (`thm:coag-spatial-subseq`).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for diagonal subsequence local existence for spatial multiplicative coagulation. (1 declaration; Ball & Carr 1990; Norris 1999)

**Sources**: [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [Norris 1999](https://doi.org/10.1214/aoap/1029962598), *Smoluchowski's coagulation equation: uniqueness, nonuniqueness and a hydrodynamic limit for the stochastic coalescent*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*


### Third-Moment Propagation for Spatial Multiplicative Coagulation

`PaperLib.Analysis.Coagulation.ThirdMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/ThirdMoment.lean) · 14 public theorems · 2 definitions · 1,137 lines

This module proves third-moment Grönwall propagation (`Coagulation.globalMomentENN_three_le` and `Coagulation.globalMoment_three_le`) for spatial multiplicative Smoluchowski solutions on $[0, T_1)$ under condition (A1), together with reusable positive-integer uniform-summability, term-by-term differentiation, and spatial partial-sum moment identities.

**Main declarations**

- `Coagulation.summable_pnat_of_sum_Icc_le`, `Coagulation.tendsto_sum_Icc_pnat_tsum`, `Coagulation.tsum_sub_sum_Icc_eq_tsum_ite`: positive-integer partial-sum convergence and tail identities.
- `Coagulation.hasDerivWithinAt_Ico_of_hasSumUniformlyOn`, `Coagulation.hasSumUniformlyOn_of_nonneg_le`, `Coagulation.hasSumUniformlyOn_nonneg_of_tail_Icc_lt`, `Coagulation.hasSumUniformlyOn_sub`, `Coagulation.hasSumUniformlyOn_mul_const`, `Coagulation.exists_tail_Icc_lt_of_hasSumUniformlyOn`, `Coagulation.exists_finset_tail_lt_of_hasSumUniformlyOn`: uniform-convergence and term-by-term differentiation criteria on $[0, T_1)$.
- `Coagulation.sum_Icc_pow_mul_spatialCoagGain`, `Coagulation.sum_Icc_pow_mul_spatialCoagLoss`: finite-cutoff moment identities for the spatial coagulation gain and loss operators.
- `Coagulation.globalMomentENN_three_le`, `Coagulation.globalMoment_three_le`: finite third moment and Grönwall bound $M_3(t) \le M_3(0) \exp(3 B \int_0^t M_2(s)\,ds)$ under (A1).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for third-moment Gronwall propagation for spatial multiplicative coagulation. (14 declarations; Jeon 1998; van Dongen & Ernst 1988)

**Sources**: [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [van Dongen & Ernst 1988](https://doi.org/10.1007/bf01022996), *Scaling solutions of Smoluchowski's coagulation equation*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Taylor 2010](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I*


### Banach-Space ODE for the Finite-Mass-Cutoff Truncated Smoluchowski System

`PaperLib.Analysis.Coagulation.TruncatedODE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/TruncatedODE.lean) · 41 public theorems · 17 definitions · 1,352 lines

Flags: 1 formalization caveat

This module constructs the finite-mass-cutoff truncated Smoluchowski ODE system on the Banach space $X_N = \ell^1(\{1, \dots, N\} \times S)$, proves global existence via a globally Lipschitz clamped modification, and establishes nonnegativity, sitewise and global first-moment monotonicity, coordinatewise differentiability, and uniqueness among nonnegative $C^1$ solutions on $[0, \infty)$.

**Main declarations**

- `Coagulation.TruncSpace`: the $\ell^1(\mathrm{Fin}\, N \times S)$ Banach state space.
- `Coagulation.truncSol`: unique global nonnegative $C^1$ solution on $[0, \infty)$ to the truncated spatial Smoluchowski ODE.
- `Coagulation.truncSolSeq`: extension of `Coagulation.truncSol` to `ℝ → ℕ+ → S → ℝ` vanishing for $k > N$.
- `Coagulation.truncSol_nonneg`, `Coagulation.truncSol_m1_and_clamp`, `Coagulation.truncSol_ode_coord`, `Coagulation.truncSol_unique`: core ODE, positivity, monotonicity, and uniqueness properties.

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for Banach-space ODE system for finite-mass-cutoff truncated Smoluchowski coagulation. (41 declarations; Ball & Carr 1990; Jeon 1998)

**Sources**: [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [Jeon 1998](https://doi.org/10.1007/s002200050368), *Existence of Gelling Solutions for Coagulation-Fragmentation Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Conway 1985](https://doi.org/10.1007/978-1-4757-3828-5), *A Course in Functional Analysis*


### Moment Estimates and Full System Properties for the Truncated Smoluchowski ODE

`PaperLib.Analysis.Coagulation.TruncatedSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Coagulation/TruncatedSystem.lean) · 2 public theorems · 0 definitions · 885 lines

This module proves the higher-moment differential inequalities and Gr\"onwall bounds for the finite-mass-cutoff truncated Smoluchowski system constructed in `PaperLib.Analysis.Coagulation.TruncatedODE`: the Riccati second-moment barrier $M_2^{(N)}(t) \le M_2(0) / (1 - B M_2(0) t)$, local second-moment control $m_2^{(N)}(x, t)$, and global third- and fourth-moment Gr\"onwall bounds $M_3^{(N)}(t)$ and $M_4^{(N)}(t)$.

**Main declarations**

- `Coagulation.truncSol_m2_barrier`: Riccati upper bound on $M_2^{(N)}(t)$ prior to blow-up.
- `Coagulation.truncSol_props`: complete statement of `prop:coag-truncated-system` (i)--(iii).

**Literature-linked results**

- *theorem, close match* — Verified theorems and analytical estimates for higher-moment differential inequalities and Gronwall estimates for the truncated Smoluchowski ODE. (2 declarations; Ball & Carr 1990; van Dongen & Ernst 1988)

**Sources**: [Ball & Carr 1990](https://doi.org/10.1007/bf01013961), *The discrete coagulation-fragmentation equations: Existence, uniqueness, and density conservation*; [van Dongen & Ernst 1988](https://doi.org/10.1007/bf01022996), *Scaling solutions of Smoluchowski's coagulation equation*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*


