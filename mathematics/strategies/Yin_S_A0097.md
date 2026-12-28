---
author: Yin
---

# Rank losses at points of a regular curve

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test the elementary divisor theorem on a regular curve with noncommutative coefficients. Bound the total order of the matrix rank losses. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Scalar ideal powers control all ranks on the curve. The local orders add on full matrices, and the curve calculation classifies field extensions in dimension at most one. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0094](Yin_S_A0094.md#route) | Derived directly from completed parent step Yin_S_A0094 under umbrella root Yin_S_A0050. |
| feedback | [S91](Yin_S_A0091.md#route) | A central variable over a complete simple regular ring is controlled by its values over the center. |
| feedback | [S96](Yin_S_A0096.md#route) | The terminal rank increments converge to the generic rank and give the losses of each order separately. |

## Breakthrough Target and Mechanism

Use a regular parameter at each closed point to define a rank on every truncated ring.
The residue field may enlarge the center and the tensor product itself can fail to be regular.
Use the lifting argument of [C1049](../claims/Yin_C_A1049_v1.md#uniqueness-at-a-nilpotent-block) to address this issue.
Take second differences of the unnormalized truncated ranks.
Test whether these losses of individual lengths can be summed against the central ideal ranks to recover the full rank.

## Central Obstruction and Key Open Points

Even on a single curve there may be no global parameter and no single generator for a given ideal.
The order comparison requires positivity at every length.
Without discreteness the support may be infinite and the total multiplicity at a point requires its own bound.
For a finite cover one must compare the ranks obtained from different choices of ground field and account for ramification.

## Next Discriminating Step and Decision Conditions

[L161](../ledger/Yin_L_A0161_v1.md) gives the rank reconstruction, the degree bound, the product formula and the extreme boundary for the two fields.
The degree can be negative even for a monic linear pencil.
A separate analytic question is which spectral measure accounts for the missing mass.
[C1058](../claims/Yin_C_A1058_v1.md#statement) compares products along a common sequence of scales when only one factor has a finite logarithm somewhere.
[R1017](../audits/reviews/Yin_R_A1017_v1.md#finding) checks the relative estimate for both orders of the product, including the case of a second logarithm that is nowhere finite.

## Evidence Pointers

[Jaikin-Zapirain and López-Álvarez, Theorem 3.5](../audits/literature/JL20/readme.md#dedekind-domains) give the ranks of the commutative Dedekind domain.
[L158](../ledger/Yin_L_A0158_v1.md) gives the primary decomposition and the obstruction at a singularity.
[L160](../ledger/Yin_L_A0160_v1.md) supplies the Laurent series and first-order tests.
