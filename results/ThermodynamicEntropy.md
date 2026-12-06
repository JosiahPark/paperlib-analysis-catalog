# Thermodynamic Entropy

Area `PaperLib.Analysis.ThermodynamicEntropy` of DeepMind's PaperLib: 1 modules, 67 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ThermodynamicEntropy` | 67 | Thermodynamic Entropy Convexity, Metric Matrix, and Harten–Guermond–Popov Theory |

### Thermodynamic Entropy Convexity, Metric Matrix, and Harten–Guermond–Popov Theory

`PaperLib.Analysis.ThermodynamicEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/ThermodynamicEntropy.lean) · 67 public theorems · 25 definitions · 1,407 lines

Flags: 7 formalization caveats

General equation-of-state thermodynamic convexity, specific-volume Hessian characterization, thermodynamic metric dissipation, constant-pressure specific heat, and Harten / Guermond–Popov 2×2 parabolic regularization matrix theory for physical specific entropy $s(\rho, e)$:

1. **Partial derivatives & multivariable chain rule**: `sRho`, `sE`, `sRhoRho`, `sRhoE`, `sERho`, `sEE`, `hasFDerivAt_uncurry`, `sRhoE_eq_sERho_of_contDiffAt`, `hasFDerivAt_sRho`, `hasFDerivAt_sE`, `hasFDerivAt_comp_space`, `hasFDerivAt_sRho_comp_space`, `hasFDerivAt_sE_comp_space`, and `hasDerivAt_comp_time`.
2. **State variables & specific-volume convexity**: `tempOfEntropy`, `pressureOfEntropy`, `negEntropyInvVol`, `entropyConvexA`–`entropyConvexDet`, `IsConvexThermoState`, `fderiv_fderiv_negEntropyInvVol`, `posDef_hessian_negEntropyInvVol_iff`, and `strictConvexOn_negEntropyInvVol_of_open_convex`.
3. **Thermodynamic metric, $c_p$, $(p, T)$ Jacobian & Harten–Guermond–Popov block**: `matrix_finTwo_posDef_iff`, `matrix_finTwo_posSemidef_iff`, `thermoMetricMat`, `j1CoeffMat` (with inner-product and finite-sum dissipation), `specificHeatCp`, `pressureTempJacobianDet`, `temp_mul_fderiv_constPressure_eq_specificHeatCp`, `hartenBlockMat` (with `hartenBlockMat_posDef_iff`), `gpErrorMatrix`, `gpErrorMatrix_mulVec_null`, `not_posDef_neg_gpErrorMatrix`, and `posSemidef_neg_gpErrorMatrix`.
4. **Concrete EOS instances & witnesses**: `physicalIdealGasEntropy`, `idealGasEntropyPT`, `idealGas_gpErrorMatrix_null_witness`, and `covolumeGasEntropy`.

**Main declarations**

- `Thermodynamics.sRho`, `Thermodynamics.sE`, `Thermodynamics.sRhoRho`, `Thermodynamics.sRhoE`, `Thermodynamics.sERho`, `Thermodynamics.sEE`, `Thermodynamics.hasFDerivAt_uncurry`, `Thermodynamics.sRhoE_eq_sERho_of_contDiffAt`, `Thermodynamics.hasFDerivAt_sRho`, `Thermodynamics.hasFDerivAt_sE`, `Thermodynamics.hasFDerivAt_comp_space`, `Thermodynamics.hasFDerivAt_sRho_comp_space`, `Thermodynamics.hasFDerivAt_sE_comp_space`, `Thermodynamics.hasDerivAt_comp_time`
- `Thermodynamics.tempOfEntropy`, `Thermodynamics.pressureOfEntropy`, `Thermodynamics.pressure_mul_sE_add_sq_mul_sRho`, `Thermodynamics.negEntropyInvVol`, `Thermodynamics.entropyConvexA`, `Thermodynamics.entropyConvexA_eq_deriv`, `Thermodynamics.entropyConvexB`, `Thermodynamics.entropyConvexC`, `Thermodynamics.entropyConvexDet`, `Thermodynamics.IsConvexThermoState`, `Thermodynamics.fderiv_fderiv_negEntropyInvVol`, `Thermodynamics.posDef_hessian_negEntropyInvVol_iff`, `Thermodynamics.strictConvexOn_negEntropyInvVol_of_open_convex`
- `Thermodynamics.matrix_finTwo_posDef_iff`, `Thermodynamics.matrix_finTwo_posSemidef_iff`, `Thermodynamics.thermoMetricMat`, `Thermodynamics.thermoMetricMat_posDef`, `Thermodynamics.j1CoeffMat`, `Thermodynamics.neg_j1CoeffMat_posDef`, `Thermodynamics.specificHeatCp`, `Thermodynamics.specificHeatCp_pos`, `Thermodynamics.specificHeatCp_eq_rho_mul_inv_dot`, `Thermodynamics.pressureTempJacobianDet`, `Thermodynamics.temp_mul_fderiv_constPressure_eq_specificHeatCp`, `Thermodynamics.hartenBlockMat`, `Thermodynamics.hartenBlockMat_posDef_iff`, `Thermodynamics.gpErrorMatrix`, `Thermodynamics.gpErrorMatrix_apply`, `Thermodynamics.gpErrorMatrix_mulVec_null`, `Thermodynamics.not_posDef_neg_gpErrorMatrix`, `Thermodynamics.posSemidef_neg_gpErrorMatrix`
- `Thermodynamics.physicalIdealGasEntropy`, `Thermodynamics.isConvexThermoState_physicalIdealGasEntropy`, `Thermodynamics.idealGas_gpErrorMatrix_null_witness`, `Thermodynamics.covolumeGasEntropy`, `Thermodynamics.isConvexThermoState_covolumeGasEntropy`

**Literature-linked results**

- *theorem, close match* — Formalized theorems in ThermodynamicEntropy. (25 declarations; Harten 1983; Boillat & Ruggeri 1997)
- *theorem, close match* — Formalized theorems in ThermodynamicEntropy. (25 declarations; Harten 1983; Boillat & Ruggeri 1997)
- *theorem, close match* — Formalized theorems in ThermodynamicEntropy. (17 declarations; Harten 1983; Boillat & Ruggeri 1997)

**Sources**: [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90118-3), *On the symmetric form of systems of conservation laws with entropy*; [Boillat & Ruggeri 1997](https://doi.org/10.1007/s002050050030), *Hyperbolic Principal Subsystems: Entropy Convexity and Subcharacteristic Conditions*


