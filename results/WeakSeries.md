# Weak Series

Area `PaperLib.Analysis.WeakSeries` of DeepMind's PaperLib: 1 modules, 49 public theorems, 4 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OrliczPettis` | 49 | Weakly Sequentially Complete Spaces and the Orlicz--Pettis Theorem |

### Weakly Sequentially Complete Spaces and the Orlicz--Pettis Theorem

`PaperLib.Analysis.WeakSeries.OrliczPettis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/WeakSeries/OrliczPettis.lean) · 49 public theorems · 4 definitions · 944 lines

Theory of weakly Cauchy sequences, weakly sequentially complete spaces, weakly unconditionally Cauchy (WUC) series, and subseries weakly convergent series over real or complex seminormed spaces, culminating in the Orlicz--Pettis theorem (with no completeness hypothesis on `E`) and Orlicz's 1929 theorem.

**Main declarations**

- `NormedSpace.IsWeaklyCauchySeq`: weakly Cauchy sequences (`∀ f : StrongDual 𝕜 E, ∃ l, ...`).
- `NormedSpace.IsWeaklySeqComplete`: weakly sequentially complete spaces, equivalence transfer (`ContinuousLinearEquiv.isWeaklySeqComplete_iff`), closed subspaces (`closedSubmodule`), reflexivity (`isWeaklySeqComplete_of_surjective_inclusionInDoubleDual`), finite-dimensional spaces (`isWeaklySeqComplete_of_finiteDimensional`), `ℓᵖ` for `1 < p < ∞` (`isWeaklySeqComplete_lp`), and `C₀(ℕ, 𝕜)` (`not_isWeaklySeqComplete_zeroAtInftyContinuousMap`).
- `NormedSpace.IsWeaklyUnconditionallyCauchy`: WUC series with the Banach--Steinhaus uniform bound (`exists_tsum_norm_apply_le`) and bridge to weak subseries convergence (`isSubseriesWeaklyConvergent`).
- `NormedSpace.IsSubseriesWeaklyConvergent`: subseries weakly convergent series.
- `NormedSpace.tendsto_zero_lp_one_of_forall_indicator_tsum`: indicator-density + Schur criterion.
- `NormedSpace.IsSubseriesWeaklyConvergent.hasSum` / `.summable`: **Orlicz--Pettis theorem**.
- `NormedSpace.IsWeaklyUnconditionallyCauchy.hasSum_of_isWeaklySeqComplete` / `.summable_of_isWeaklySeqComplete`: **Orlicz's theorem (1929)**.
- Non-degenerate `[Nontrivial]` positive and negative witnesses on `ℓ²(ℕ, 𝕜)`, `C₀(ℕ, 𝕜)`, and `ℝ`.

**Sources**: [Diestel 1984](https://doi.org/10.1007/978-1-4612-5200-9), *Sequences and Series in Banach Spaces*; [Megginson 1998](https://doi.org/10.1007/978-1-4612-0603-3), *An Introduction to Banach Space Theory*; [Kadets & Kadets 1996](https://doi.org/10.1007/978-3-0348-9196-7), *Series in Banach Spaces*; [Pettis 1938](https://doi.org/10.1090/s0002-9947-1938-1501970-8), *On Integration in Vector Spaces*; [Bessaga & Pełczyński 1958](https://doi.org/10.4064/sm-17-2-151-164), *On bases and unconditional convergence of series in Banach spaces*; [Pérez-Fernández, Benitez-Trujillo & Aizpuru 2000](https://doi.org/10.1023/a:1022481016009), *Characterizations of completeness of normed spaces through weakly unconditionally Cauchy series*


