# Star Shaped Sobolev

Area `PaperLib.Analysis.StarShapedSobolev` of DeepMind's PaperLib: 1 modules, 4 public theorems, 0 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StarShapedSobolev` | 4 | Star-Shaped and Orthogonal Slice-Convex Sobolev Interpolation |

### Star-Shaped and Orthogonal Slice-Convex Sobolev Interpolation

`PaperLib.Analysis.StarShapedSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/StarShapedSobolev.lean) · 4 public theorems · 0 definitions · 228 lines

Combined two-dimensional $L^3$ Sobolev--trace interpolation theorem coupling `IsStarShapedSupport` (from `PaperLib.Analysis.Sobolev.StarShapedSobolev.Trace`) and `IsOrthogonalSliceConvex` (from `PaperLib.Analysis.Sobolev.StarShapedSobolev.SliceConvex`).

**Main declarations**

- `TauCeti.PDE.integral_abs_pow_three_le_intermediate`: intermediate planar trace--gradient $L^3(\Omega)$ bound combining Rellich--Payne boundary trace control with Payne--Schaefer $L^4$ slice interpolation.
- `TauCeti.PDE.integral_abs_pow_three_le_interpolation`: Young-parameterized $L^3(\Omega)$ interpolation for `|V|^3` (valid for all $c_1 > 0$) on any planar Gauss--Green domain satisfying `IsStarShapedSupport` and `IsOrthogonalSliceConvex`.
- `TauCeti.PDE.integral_pow_three_le_interpolation`: signed variant of `integral_abs_pow_three_le_interpolation` for `V^3`.
- `TauCeti.PDE.starShapedSliceConvex_unitBall_witness`: positive non-vacuity witness on `unitBallNeumannDomain 2`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems in StarShapedSobolev. (4 declarations; Adams & Fournier 1977)

**Sources**: [Leoni 2009](https://doi.org/10.1090/gsm/105), *A First Course in Sobolev Spaces*; [Adams & Fournier 1977](https://doi.org/10.1016/0022-247x(77)90173-1), *Cone conditions and properties of Sobolev spaces*


