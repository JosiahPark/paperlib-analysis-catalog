# Operator Amenability

Area `PaperLib.Analysis.OperatorAmenability` of DeepMind's PaperLib: 1 modules, 3 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CommutativeVonNeumann` | 3 | Amenability of Commutative Concrete von Neumann Algebras |

### Amenability of Commutative Concrete von Neumann Algebras

`PaperLib.Analysis.OperatorAmenability.CommutativeVonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/OperatorAmenability/CommutativeVonNeumann.lean) · 3 public theorems · 5 definitions · 633 lines

This module proves that every commutative concrete von Neumann algebra `M : VonNeumannAlgebra H` over `ℂ` admits an approximate diagonal in `M ⊗̂π M` bounded in norm by `1` (`VonNeumannAlgebra.exists_isApproximateDiagonal_of_mul_comm`) and is therefore amenable (`VonNeumannAlgebra.isAmenable_of_mul_comm`), using real-rank-zero projection density (`VonNeumannAlgebra.mem_closure_realSpan_isStarProjection`), Boolean atoms `q_S`, and unitary sign averaging `m_q = ∑_S q_S ⊗ q_S` under standard Lean axioms.

**Main declarations**

- `VonNeumannAlgebra.exists_isApproximateDiagonal_of_mul_comm`: existence of a bounded approximate diagonal of norm at most `1` for any commutative concrete von Neumann algebra.
- `VonNeumannAlgebra.isAmenable_of_mul_comm`: amenability of any commutative concrete von Neumann algebra over `ℂ`.
- `VonNeumannAlgebra.isAmenable_diagVonNeumannAlgebra`: positive witness on `diagVonNeumannAlgebra`.

**Literature-linked results**

- *theorem, exact match* — Constructs bounded approximate diagonals from unitary symmetries to prove Johnson amenability of commutative and diagonal von Neumann algebras. (3 declarations; Haagerup 1983; Johnson 1972; Takesaki 2003)

**Sources**: [Runde 2002](https://doi.org/10.1007/b82937), *Lectures on Amenability*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10453-8), *Theory of Operator Algebras III*; [Haagerup 1983](https://doi.org/10.1007/bf01394319), *All nuclear C*-algebras are amenable*; [Johnson 1972](https://doi.org/10.1090/memo/0127), *Cohomology in Banach algebras*; [Takesaki 2003](https://doi.org/10.1007/978-3-662-10451-4), *Theory of Operator Algebras II*


