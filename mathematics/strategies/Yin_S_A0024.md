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
| priority | Keep the coefficient estimate on one group even as the degree of the field grows, then compare transcendental ranks with algebraic ranks within each irreducible component. |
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

The method of [C471](../claims/Yin_C_A0471_v1.md#statement) tests large powers after restriction of scalars.
The proposed [sum over the full orbit](../claims/Yin_C_A0472_v1.md#statement) pays for the denominator ideal and all archimedean sizes once.
An estimate with an extra factor of the field degree may lose this comparison.
Neither the [negative examples](../claims/Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) nor their powers rule out the displayed lower bound.

## Next step and decision conditions

Choose denominator lattices with archimedean weights adjusted to the individual conjugates.
Use finite cyclic shifts of growing period and retain all but a vanishing fraction of the rank in the powers, so that no lower bound on an auxiliary infinite group is needed.
If that estimate works, test specialization and restriction of scalars separately.
The original determinant lower bound also gives [number-field symmetry](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings).
Keep the use of this extra conclusion separate from the rank-lattice argument.
Then test the size dependence on examples furnished by the other A0006 mechanisms.
The remit for A0001, A0004 and A0005 here concerns this coefficient implication and its direct consequences.
