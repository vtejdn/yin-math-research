---
author: Yin
---
# From logarithmic lower bounds to complex coefficients in the strong Atiyah conjecture

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test the lower bound with a constant depending on the group, linear dependence on matrix size and logarithmic dependence on the sum of absolute coefficients. Identify any forced violation from loss of rank. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Compare ranks on a torsion-free group at complex and algebraic coefficients under the lower bound and identify what would still have to be proved for integer ranks. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Make the comparison on the universal finitely presented torsion-free group, preserving the fixed group in each integral determinant test. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Test the same implication for the rank lattice with denominator given by the least common multiple of the finite subgroup orders, including groups with torsion. |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | In the case of the original determinant bound, combine the height estimate with invariance over number fields to test arbitrary field embeddings. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test lower bounds restricted to the fixed word families used in the coefficient proof after failure of the unrestricted logarithmic estimate. |
| parent | [Yin_S_A0013](Yin_S_A0013.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0020](Yin_S_A0020.md#route) | The coefficient method for the original determinant bound suggests testing how much negative logarithm it tolerates when only a complexity bound is available. |

## Current question

Suppose \(G\) has a constant \(C_G\ge0\) such that every size \(k\) matrix over \(\mathbb ZG\) satisfies
\[
           \mathcal P_G(A)\ge-C_G k\log(2+\|A\|_{\ell^1}).
\]
Here the coefficient norm sums the absolute values over all entries and group labels.
Does this imply that each complex rank on \(G\) is a limit of algebraic ranks on \(G\)?
This would transfer any prescribed closed rank lattice, including the integer lattice for torsion-free groups.
It would still require both a lower bound and the algebraic rank assertion to settle the corresponding Atiyah question.

## Inputs and obstruction

The [weighted estimate in C475](../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) works on a single group by taking a finite box before varying the field.
Combining it with [the simultaneous approximation in C472](../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) proves the implication in [C476](../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks).
No field invariance over number fields is required for the transfer of a closed rank lattice.
Arbitrary field invariance uses the additional input of [C352](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) for the original determinant bound.

The proposed inequality fails already for a [scalar over a group with torsion](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss).
The [torsion-free construction](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) disproves the same bound in growing dimensions on the universal group of A0004.
The coefficient transfer in C476 therefore cannot be applied there with this hypothesis.
The coefficient transfer needs only particular sequences of matrices built from fixed word polynomials, with the length of a power tending to infinity before the number field varies.

## Next step and decision conditions

Restrict the defect estimate to the actual families in the proof of C475.
Test whether one can control the loss after evaluating a fixed word polynomial at varying algebraic tuples, even when there is no bound uniform in word support.
The first test is a sequence of rational polynomials of one operator with increasing degree and height.
A positive result must still address all parameter fields and the remaining algebraic rank question.
The remit for A0001, A0004 and A0005 here concerns this coefficient implication and its direct consequences.
