---
author: Yin
---

# Extensions preserving stable finiteness of every direct power

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Find a failure of the determinant bound without changing stable finiteness on any power, and determine evaluation faithfulness separately. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the sign and exact growth of the omitted-zero logarithm on the original matrix and on the extension. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0040](Yin_S_A0040.md#route) |
| disposition | active |
| priority | Test modular factorizations over a smaller number of columns before and after extending the group, with particular attention to the diffuse triangle groups. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S40](Yin_S_A0040.md#stable-finiteness-on-permutation-modules) | The stable finiteness equivalence on 15 December 2026 allows changing the group in a proposed converse. The parent retains the direct investigation of ranks and projectives on the original ring. |
| feedback | [S37](Yin_S_A0037.md#a-single-family-on-coset-spaces) | The coset inequalities for all subgroup pairs impose a joint condition on a single family of modular ranks. |
| feedback | [S33](Yin_S_A0033.md#quotients-and-the-scalar-pair) | In trying to keep the strict weight deficit of the incidence group one must exclude an existing one-sided inverse failure on a power. |

## Question and criterion

Let \(G\) satisfy stable finiteness over every prime field on every finite direct power.
Which modular compressions of integral matrices are still possible?
A family of action extensions with the same stable finiteness problem is given by [C701](../claims/Yin_C_A0701_v1.md#decision-reviewed-finite-sets-of-sites).
If the determinant bound follows from this hypothesis, one may therefore use [C704](../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) for arbitrary subgroup pairs.
The leading coefficient test in that calculation can be applied separately at many different cyclic quotients while keeping the same rank.

For a second extension, test a quotient map with kernel a free group or a free product of free abelian groups.
An idempotent defect maps to zero if the quotient ring is stably finite.
The remaining issue is separation of the powers of the kernel of the ring map, also on direct powers.
A retraction gives the other implication.

## Decision conditions

First compare the width in [C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) with the actual regular logarithm on the group before the shear.
Test the fold of a graph with two copies of that group and edges identifying just the off-diagonal letters.
Check whether the new diagonal differences give a sharper logarithm and which geometry survives.
In the opposite direction, a proof of stable finiteness failing on any power of the original group also excludes all these retractive extensions from the proposed separation.

For a successful counterexample in A0008 also prove or disprove evaluation faithfulness on all powers of the actual group chosen.
An integral logarithm which is negative but finite does not establish an individual failure of determinant class.
