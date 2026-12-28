---
author: Yin
---
# Growth of rank denominators on powers of one group

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) | Test the effect of scalar extension against the trace of finite central projections in tensor powers. |
| [A0005](../tasks/Yin_T_A0005_v1.md#contract) | Compare integral and complex ranks on powers of the same group without adjoining a subgroup of prescribed order. |
| [A0003](../tasks/Yin_T_A0003_v3.md#contract) | Relate the integral growth test to the equality of actual closures. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Integral and complex rank denominators have the same exponential growth on powers of every fixed discrete group. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0066](Yin_S_A0066.md#route) | Derived directly from completed parent step Yin_S_A0066 under umbrella root Yin_S_A0050. |
| feedback | [S24](Yin_S_A0024.md#route) | Alternation can determine a scalar on a nonzero projection even when it cannot invert the full determinant. Reuse a single auxiliary projection for all the copies of one rank. |
| feedback | [S13](Yin_S_A0013.md#route) | The integral growth test of C799 detects nontrivial central projections in the torsion-free case. The new scalar transfer suggests extending that test across finite normal subgroups. Under Yin's authority the scope is this comparison and the direct implications for the associated tasks. |

## Breakthrough Target and Mechanism

Measure the group of ranks of finite matrices on each direct power by its least denominator.
A product of matrices multiplies ranks when the matrices act on different tensor factors.
Use this to pay for a field of coefficients only once for many copies of one rank.
Start with constants realizable on a nonzero projection over the smaller ring.
For algebraic extensions, compare one field representation on all the powers with the traces of its different conjugates.
Then apply the central criterion of C900 to the extension to the complex numbers.

## Central Obstruction and Key Open Points

An involution need not respect arbitrary field embeddings.
A central summand of the larger field may make a different contribution to the trace from a conjugate summand.
With torsion, elements with finite conjugacy class can fail to commute, and a nontrivial central projection can have finite Fourier support.
When extra tensor factors are introduced, their number must be accounted for in the rate.

## Next Discriminating Step and Decision Conditions

[C905](../claims/Yin_C_A0905_v1.md#decision-reviewed-power-growth) proves equality of the rates and gives the divisibility with fixed extra factors for every number of copies under finite growth.
[L122](../ledger/Yin_L_A0122_v1.md) records the central support, choice of projection and degree, and why the same group suffices.
The individual lattice assertions and the determination of the matrix size on any one central block remain separate problems.

## Evidence Pointers

[C799](../claims/Yin_C_A0799_v1.md#statement) bounds the number of patterns at all nonempty subset sums.
[C789](../claims/Yin_C_A0789_v1.md#passing-to-the-smaller-center) detects central zero sets on powers.
[C900](../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension) gives the finite stages and the central criterion.
