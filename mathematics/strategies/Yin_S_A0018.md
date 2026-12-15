---
author: Yin
---
# Determinant-bound tests on un-enlarged modular-defect base groups and IRS derandomization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Test whether un-enlarged modular-defect non-sofic base groups or deterministic word-problem embeddings of non-co-hyperlinear invariant random subgroups satisfy Lück's determinant bound \(D(G)\) in all matrix sizes, or already admit intrinsic negative-determinant witnesses without external group enlargement. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume the tests below if a separate objective calls for an explicit base group or a torsion-free example. |

## Current question and mechanism

A nonsofic group with a positive-characteristic failure of stable finiteness is a candidate for A0007 only if every integral matrix still has nonnegative omitted-zero logarithm.
A witness over a larger group has to be pulled back or replaced by an intrinsic one.
We first test the two concrete groups before the extra generators used in [C462](../claims/Yin_C_A0462_v1.md#statement) and [C463](../claims/Yin_C_A0463_v1.md#statement).

## Verified inputs and current obstructions

The [incidence calculation](../claims/Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) already violates the determinant bound on the group \(N\) in the characteristic-two construction of [Ope26a](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001).
Its overgroups \(L\) and \(L\times F\) inherit the violation by the subgroup trace identity.
This rules out all three candidates.
The earlier concern about support in a particular central character is bypassed before that character is introduced.
The [unused character calculation](../ledger/Yin_L_A0099_v1.md#an-unused-character-in-the-group-with-torsion) is a separate exploratory argument on the later group.
The [enlargement in Ope26b](../audits/literature/Ope26b/Yin_U001.md#binary-defect-and-rational-projection) uses a group of order three in a wreath product.

For [MD26](../audits/literature/MD26/Yin_U001.md#md26-u001), distinguish the original hyperbolic group from the group with a central infinite cyclic factor and the stable letters in [C463](../claims/Yin_C_A0463_v1.md#statement).
On the original group [L99](../ledger/Yin_L_A0099_v1.md#commuting-translates-on-the-hyperbolic-base-group) finds a support obstruction to extracting a cyclic polynomial by a specified family of commuting translations of the given annihilator.
The argument is exploratory.
It does not exclude other elements of the two-sided ideal.

## Next discriminating steps and decision conditions

Use [Yin_S_A0037](Yin_S_A0037.md#route) (absorbing the Schur realization block formula of [S17](Yin_S_A0017.md#current-question-and-mechanism)) to test arbitrary products and coset restrictions of the divided defect on the original hyperbolic group.
The first target is a nonzero element supported on an infinite cyclic subgroup or an integral matrix with an eigenvalue forbidden by C469.
A negative test on a restricted family will leave the full determinant question open.
Defer the alternative of turning the invariant random subgroup of [Man25](../audits/literature/Man25/Yin_U001.md#man25-u001) into a normal subgroup until a proposed construction controls both word collisions and the new kernels in all determinant tests.

## Evidence and changes

Central-extension cocycle permanence over residually finite or sofic quotients belongs to [S22](Yin_S_A0022.md#route).
The subsequent comparison on \(N\) removes the proposed character-sector test on \(L\times F\) from the current allocation.

## Scope after the determinant converse

The [decision on A0007](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) completes the original objective by [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
The compactness argument selects a quotient with an involution.
It does not decide the bound on the particular base groups considered here.
