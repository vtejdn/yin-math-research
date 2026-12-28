---
author: Yin
---
# Central coefficients and scalar extension of the rank

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | How can a singularity at a scalar point be detected by equations over the original coefficient ring? |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Compare algebraic and complex group rings and isolate potential failure of the rank lattice. |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Compare the actual division and regular closures after changing coefficients. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Apply the comparison without increasing the group or presuming any bound on complex rank denominators. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Include several simple blocks and their different trace weights. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The central test alone gives maximal specialization. Central zero sets and field extensions describe the finite stages of the larger ring. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0065](Yin_S_A0065.md#route) | Derived directly from completed parent step Yin_S_A0065 under umbrella root Yin_S_A0050. |
| feedback | [S13](Yin_S_A0013.md#route) | A bound on the nilpotence index over the smaller field does not by itself control the translates used in C783 over the larger field. |
| feedback | [S24](Yin_S_A0024.md#route) | On 20 December 2026 the search for an atom invisible over the original coefficient field gave a way to test it by stacking many copies of one solution space. Under Yin's authority to take over strategies on a possible substantial advance, the present work addresses this scalar extension step and its direct consequences. |

## Breakthrough Target and Mechanism

An eigenvalue of mass \(a>0\) for \(x\) restricts the matrix with entries \(y_j x^i\) to a map of rank at most one on \(m\) copies of the eigenspace.
Choose \(m>1/a\) and try to force full rank of that matrix over a division ring by using many different \(y_j\).
For a polynomial in a central indeterminate replace powers by their remainders in a simple cyclic module.
Compare the result with restriction of Sylvester ranks from a polynomial ring to its center.
Iterate at a transcendence basis and analyze finite algebraic extensions by ordinary matrix ranks over division rings.

## Central Obstruction and Key Open Points

A central relation in the affiliated algebra can hold on only one nonzero projection.
Even if every nonzero central combination is a unit, extending the central field can split a division ring.
One must distinguish the kernel of the formal scalar map, splitting after passing to its actual image and the possibility that a formally regular element becomes singular in the tracial representation.

## Next Discriminating Step and Decision Conditions

[L121](../ledger/Yin_L_A0121_v1.md) relates the finite atom test to the prior polynomial rank theorem and the [actual commuting field extension](../claims/Yin_C_A0899_v1.md#decision-reviewed-commuting-field).
[C900](../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) removes the larger nilpotence hypothesis of C783 and describes the remaining central and field obstructions.
[C901](../claims/Yin_C_A0901_v1.md#decision-reviewed-local-deletion) gives the deletion test without bounded nilpotence over the complex numbers.
[S67](Yin_S_A0067.md#route) addresses the behavior on direct powers.
A proof that the smaller denominator is always finite, or that its center passes the unit test, is still needed for unconditional integral conclusions by this approach.

## Evidence Pointers

[JL20, Propositions 4.2 and 5.9](../literature/pdf/JL20--arxiv-v1.pdf#page=17) give uniqueness for simple left Noetherian rings and a one-variable restriction theorem.
[C778](../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) treats comparison at a finite denominator over the larger field.
[C789](../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection) detects central projections using integral matrices on direct powers.
