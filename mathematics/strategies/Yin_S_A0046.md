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

## The size of the rank loss

A single inverse test on a suitable extension now gives the [coset comparisons in S37](Yin_S_A0037.md#a-test-using-integral-lifts).
For a group failing to admit the required rank, [C741](../claims/Yin_C_A0741_v1.md#decision-reviewed-strict-deficits) constructs a split extension with left-orderable kernel, finitely many extra generators and relations and the same stable finiteness tests on each power.
It has a deficient integral matrix congruent to the identity modulo the chosen prime.
Any strict width deficit for a factorization satisfying the [closed walk condition of C742](../claims/Yin_C_A0742_v1.md#decision-reviewed-walk-weights) suffices.
With weights one and width less than an eighth of the size, [C740](../claims/Yin_C_A0740_v1.md#decision-reviewed-explicit-pivot) gives a matrix of specified size and rank by two conjugations and a rank-one matrix over the lifted triangle group.
The reviews verify the [explicit rank estimate](../audits/reviews/Yin_R_A0691_v1.md#finding), the [passage to finite presentations](../audits/reviews/Yin_R_A0692_v1.md#finding) and the [support and subgroup tests](../audits/reviews/Yin_R_A0693_v1.md#finding).

For each prime \(p\), [C743](../claims/Yin_C_A0743_v1.md#decision-reviewed-diffuse-lifts) applies to the actual incidence matrix over the diffuse base \(G_p\).
The resulting finitely presented diffuse group \(W_p\) has such an integral matrix of rank at most seven tenths of its size.
Therefore a positive answer to the proposed implication from stable finiteness would force some prime field algebra of a finite power of \(G_p\) to fail stable finiteness **despite being a domain with only trivial units**.
The field of that failure need not have characteristic \(p\).
[R694](../audits/reviews/Yin_R_A0694_v1.md#finding) includes the smaller subgroups supplied by the two factors.
Test their stable finiteness independently of that of the whole base.

## Simultaneous moduli

The [graph product in S40](Yin_S_A0040.md#comparing-tests-on-one-ring-with-tests-on-powers) supplies an infinite family of commuting copies within one finite presentation for each finitely presented input.
[C745](../claims/Yin_C_A0745_v1.md#decision-reviewed-all-moduli) gives a single two-generated diffuse group covering every modulus, with rank fraction arbitrarily near zero and stable finiteness on all powers equivalent to the tests on all finite mixed products of the \(G_p\).
Every prescribed finite set of primes admits a finitely presented version.
The [review](../audits/reviews/Yin_R_A0696_v1.md#finding) checks exactly when the embedding also preserves the determinant and the integral rank assertions on powers.
No one-sided inverse failure on a mixed product is known here.

The [two kernels in S47](Yin_S_A0047.md#the-two-kernels-and-the-common-presentation) give a finite presentation for **one** group at all moduli.
[C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) retains exactly the same decision on stable finiteness, now already on that group itself over each field of positive characteristic.
After inverting the characteristic, every subgroup of every finite power has vanishing negative \(K\)-groups, just the class of the unit freely generating degree zero, and only the scalar and group classes needed in degree one.
None of this proves that a nonzero idempotent defect cannot have zero projective class.
The [independent review](../audits/reviews/Yin_R_A0701_v1.md#finding) verifies the distinction between that open question and the properties actually obtained.

## Decision conditions

First compare the width in [C479](../claims/Yin_C_A0479_v1.md#factorization-over-the-group-algebra) with the actual regular logarithm on the group before the shear.
Test the fold of a graph with two copies of that group and edges identifying just the off-diagonal letters.
Check whether the new diagonal differences give a sharper logarithm and which geometry survives.
In the opposite direction, a proof of stable finiteness failing on any power of the original group also excludes all these retractive extensions from the proposed separation.

For a successful counterexample in A0008 also prove or disprove evaluation faithfulness on all powers of the actual group chosen.
An integral logarithm which is negative but finite does not establish an individual failure of determinant class.
