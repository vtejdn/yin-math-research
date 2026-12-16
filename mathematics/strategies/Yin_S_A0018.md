---
author: Yin
---

# Determinant-bound tests on un-enlarged modular-defect base groups and IRS derandomization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Test whether un-enlarged modular-defect nonsofic base groups or deterministic word-problem embeddings of non-co-hyperlinear invariant random subgroups satisfy Lück's determinant bound $D(G)$ in all matrix sizes, or already admit intrinsic negative-determinant witnesses without external group enlargement. |

## Route

| Field | Value |
| --- | --- |
| disposition | superseded |
| priority | none (superseded by Yin_S_A0033, Yin_S_A0037, and Yin_S_A0048) |

## Current question and mechanism

This strategy tested whether a nonsofic base group carrying a positive-characteristic modular defect or a non-co-hyperlinear invariant random subgroup could satisfy Lück's integral determinant bound \(D(G)\) before the external stable-letter and wreath enlargements used in [C462](../claims/Yin_C_A0462_v1.md#statement) and [C463](../claims/Yin_C_A0463_v1.md#statement).
Any candidate for [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) along this path had to evade intrinsic negative-determinant witnesses on the un-enlarged base group itself.

## Verified inputs and current obstructions

On the characteristic-two incidence construction of [Ope26a](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001), the modular projection comparison [C464](../claims/Yin_C_A0464_v1.md#decision-reviewed-modular-comparison) already produces a negative integral logarithmic determinant on the un-enlarged base group \(N\), and its overgroups \(L\) and \(L\times F\) inherit that violation by subgroup trace preservation, bypassing the exploratory character calculation in [L99](../ledger/Yin_L_A0099_v1.md#an-unused-character-in-the-group-with-torsion) (while the separate enlargement in [Ope26b](../audits/literature/Ope26b/Yin_U001.md#binary-defect-and-rational-projection) introduces order-three wreath torsion).
On the hyperbolic base group of [MD26](../audits/literature/MD26/Yin_U001.md#md26-u001) prior to the central cyclic factor and stable letters of [C463](../claims/Yin_C_A0463_v1.md#statement), [L99](../ledger/Yin_L_A0099_v1.md#commuting-translates-on-the-hyperbolic-base-group) identified an exploratory support obstruction to extracting a cyclic polynomial via commuting translates of the given annihilator without excluding general two-sided defect-ideal witnesses, and derandomizing the invariant random subgroup of [Man25](../audits/literature/Man25/Yin_U001.md#man25-u001) lacked simultaneous control of word collisions and kernel jumps.

## Supersession and successor routes

Central-extension cocycle permanence over residually finite or sofic quotients was first split into [Yin_S_A0022](Yin_S_A0022.md#route), and the [completed decision on A0007 v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) settled the original determinant-to-soficity converse negatively via [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
All remaining finite-field incidence, triangle-building, and modular-defect mechanisms from this route have been absorbed and superseded under `A0007 v4` and `A0008 v2` by three active routes: [Yin_S_A0033](Yin_S_A0033.md#route) for hyperlinear quotient line-detection tests on incidence groups, [Yin_S_A0037](Yin_S_A0037.md#route) for same-group modular defect ideals and \(p\)-adic rational evaluations, and [Yin_S_A0048](Yin_S_A0048.md#route) through [C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample), [C754](../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), and [C765](../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels), which construct finitely presented property-(T) diffuse hyperbolic triangle-complex groups satisfying all-power stable finiteness across all fields while violating \(D(G)\).
