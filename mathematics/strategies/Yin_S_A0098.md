---
author: Yin
---

# Coefficient differentials of finite-rank commutator cycles

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test ordinary Kähler differentials on the group representation by giving the two scalar actions different first-order values. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Compare algebraic and complex coefficients on the same finite-rank commutator equations that detect failure of the rank lattice. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Distinguish finite sums of relator cycles from limits of such sums on the original presentation. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The trace of the lifting obstruction gives the full differential span. Approximation of finite lists of vectors detects the algebraic closure of the coefficient field. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0096](Yin_S_A0096.md#route) | Derived directly from completed parent step Yin_S_A0096 under umbrella root Yin_S_A0050. |
| feedback | [S69](Yin_S_A0069.md#route) | Coarse derivations respect both kernel projections. |
| feedback | [S72](Yin_S_A0072.md#route) | Use the same ordinary finite-rank variables as in the inhomogeneous rank-one problem. |

## Breakthrough Target and Mechanism

Measure how an exact finite commutator relation changes under separation of the two scalar actions on a tensor product over the rationals.
Compare the image of the resulting first-order map with the differential span in [C1048](../claims/Yin_C_A1048_v1.md#recovering-the-differentials).
A relation from the abstract group should lift without changing the scalar field.
For a cycle made from two kernels, the change should record exactly the derivative of the coefficients between them.

## Central Obstruction and Key Open Points

The vector space tensor product of two copies of the trace Hilbert space is smaller than its Hilbert space completion.
First-order scalar changes need not be continuous.
A Hilbert space approximation by relator cycles could therefore lose all the information in the lifting problem.
Passing to measurable operators also requires control of denominators before drawing conclusions about ordinary finite rank.

## Next Discriminating Step and Decision Conditions

[L162](../ledger/Yin_L_A0162_v1.md) gives the two exact field tests and the distinction between finite sums and Hilbert–Schmidt closure.
Its [boundary calculation](../ledger/Yin_L_A0162_v1.md#exact-boundary-equations) preserves every ordinary input rank when the output has rank one.
It remains to decide whether the approximating vectors can always be chosen with common coefficients over the algebraic numbers.
General rank-one exclusion and integrality over that smaller field are open.

## Evidence Pointers

[C131](../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) passes from balanced products to ordinary finite-rank operators.
[C157](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) addresses an inhomogeneous equation.
[L160](../ledger/Yin_L_A0160_v1.md#what-the-two-kernels-see) gives the coefficient field test on pairs of kernels.
