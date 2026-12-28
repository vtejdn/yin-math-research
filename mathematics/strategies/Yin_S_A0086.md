---
author: Yin
---

# Which corners can support relative free independence?

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Determine the attainable support in alternating centered words, and characterize simultaneous realization of free ranks subject to subalgebra restrictions. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | A compressed linear constraint determines the support. Its dual uses a positive spectral part in the prescribed corner. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [S81](Yin_S_A0081.md#route) | [C1003](../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) gives the universal upper bound with fixed coefficient algebra. Realizing it inside specified subalgebras is an additional problem. |
| feedback | [S80](Yin_S_A0080.md#route) | [C975](../claims/Yin_C_A0975_v1.md#a-finite-family-of-small-perturbation-directions) turns a pointwise supremum into a simultaneous maximum by using directions of arbitrarily small rank. |

## Breakthrough Target and Mechanism

Use [Popa's incremental method](../audits/literature/Pop14/Yin_U001.md#pop14-u001), with expectations of compressed coefficients in every new corner.
The word with one interior coefficient \(x\) and letters \(v^*,v\) already tests the support projection against \(x\).
Seek a matching construction under precisely that constraint.
For several prescribed subalgebras use a block diagonal copy in one matrix algebra to retain the mixed conditions.

## Central Obstruction and Key Open Points

[The arbitrary-corner statements](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) cannot be used with centering only over the original commutant.
The commutant of each prescribed algebra also imposes restrictions on the other copies.
A comparison of ranks at individual letters need not survive on matrices mixing several letters.

## Next Discriminating Step and Decision Conditions

[L150](../ledger/Yin_L_A0150_v1.md#the-support-is-constrained-by-a-two-letter-word) supplies the exact support criterion, example separating effects from projections and ultraproduct result.
The [source record](../audits/literature/Pop14/Yin_U001.md#an-arbitrary-corner) distinguishes the two arbitrary-corner statements from Theorem 4.3.
[S87](Yin_S_A0087.md#route) uses the full support result on the diagonal algebra for simultaneous conjugations.

## Evidence Pointers

[Pop14, §§1.4–1.5](../audits/literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) supply local quantization and the nonembedding criterion.
