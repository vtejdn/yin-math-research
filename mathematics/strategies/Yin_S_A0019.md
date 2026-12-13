---
author: Yin
---
# Effective Pi-0-1 compactness, determinant versus sofic radicals, and Turing-complexity separation

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Compare the recursion-theoretic complexity of the determinant marked-group locus \(\mathcal G_{\mathrm{det}}(F_d)\) against the sofic marked-group locus \(\mathcal G_{\mathrm{sof}}(F_d)\) via effective \(\Pi^0_1\) compactness and the enumerability of quotient radicals on finitely presented groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Look for a finite presentation whose sofic quotients detect a word exactly when a given finite quotient problem has a positive answer. |

## Current question and mechanism

For a finite set \(R\) of relations in a free group consider the intersection of kernels of maps killing \(R\) into groups satisfying the determinant bound.
Compare it with the corresponding intersection for maps into sofic groups.
The [finite tests and radical comparison](../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) establish that the former relation on pairs of relator lists and words is computably enumerable.
Equality of the two intersections on every finite presentation is equivalent to the implication in A0007.

## Verified inputs and current obstructions

The [layered models of L101](../ledger/Yin_L_A0101_v1.md#why-this-leaves-soundness-open) realize the direction from a finite witness to permutation approximations detecting the word.
The action on the set of whole orbits is still uncontrolled for arbitrary approximations.
The converse needed for the radical comparison remains unproved.

The [second equivalence in C466](../claims/Yin_C_A0466_v1.md#statement) asks for a computable bound on the sizes of approximate permutation models for all marked groups satisfying the determinant bound.
It would suffice to disprove such a bound even just for marked finite groups.
Large exact quotients do not give this obstruction without control of approximate models.
If the converse fails there is already a counterexample of low word problem degree.
This last restriction does not produce one.

## Next discriminating steps and decision conditions

Test a reduction from existence of a finite quotient separating a marked word.
A proposed reduction needs both a uniform construction of approximations from a finite witness and a proof that any approximations separating the word imply the existence of an exact finite witness.
Inspect the actions on expanding orbits when an extra generator maps a Kazhdan subgroup into itself.
Check that moving between different orbit sizes does not defeat the second implication.
The [subgroup tests in BCLV24](../literature/pdf/BCLV24.pdf#page=17) concern distributions of stabilizers.
Use that source for comparison only until an argument enforces normality or regular traces.
Return to the uniform bound formulation if the proposed relation on orbits recovers only approximate quotients.
