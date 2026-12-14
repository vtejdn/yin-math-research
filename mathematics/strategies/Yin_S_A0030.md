---
author: Yin
---

# Regular determinants with prescribed behavior in finite-dimensional representations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the two lower-bound problems with tests in which the matrices become identity in all finite-dimensional representations. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Retain the nullity of an arbitrary complex matrix under the comparison on torsion-free groups. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Determine whether equality of the division and regular closures survives the embedding used for the finite-dimensional tests. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Seek a single two-generator finitely presented torsion-free test group with no nontrivial finite-dimensional linear representations. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Preserve the least common multiple of the finite subgroup orders when making an augmentation constraint. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Recheck the reductions if an objection affects the relator matrix, edge subgroup, diagonal choice or interpretation of the traces. |

## Mechanism

The [augmentation obstruction in C506](../claims/Yin_C_A0506_v1.md#statement) concerns stable integral equivalences of the original matrices.
The main agent for Yin proposed on 14 December 2026 UTC to use the lifted triangle group with parameters \(2,3,7\) in place of the virtually abelian group in [C465](../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity).
Its relator matrix has unimodular augmentation.
Tensoring with its kernel can keep the original small spectrum on a reducing subspace, even for an individual divergent matrix.
Check also the complementary logarithm and the coefficient cost.

The [diagonal machine in C559](../claims/Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine) permits extra conditions whenever the halting models realize them.
Try conjugating all nonidentity elements in a countable overgroup by successive cyclic HNN extensions.
Use a shift over this group to obtain a two-generator example in which every proper quotient is metabelian.
Compare the same shift construction starting from groups with the [large negative logarithms of C480](../claims/Yin_C_A0480_v1.md#statement).
Check which data from finite representations survive when the regular traces differ.

## Results of the comparison

The [correction in C560](../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) doubles size, preserves nullity and preserves determinant class in both directions.
The spectral parameter on the other summand is controlled by a square vanishing at zero and one.
The [two-generator amalgam of C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) retains the additive group of nullities, torsion orders and word problem degree, while every finite-dimensional linear representation is trivial.
A single finitely presented torsion-free group of this type suffices for A0004 and for the uniform determinant question of A0006 on torsion-free markings without requiring injectivity.
There is no implication that an unbounded negative sequence on this group produces a single divergent matrix on it.

The [conjugacy constructions in C562](../claims/Yin_C_A0562_v1.md#decision-reviewed-proper-quotients) yield a countable torsion-free simple nonsofic group satisfying the determinant bound for every normalized trace on every positive finite power.
The separate two-generator examples have the same marked proper quotients and finite-dimensional representations.
One has polynomial losses per coordinate on matrices equal to the identity on the other two.
The three independent findings [R505](../audits/reviews/Yin_R_A0505_v1.md#finding), [R506](../audits/reviews/Yin_R_A0506_v1.md#finding) and [R507](../audits/reviews/Yin_R_A0507_v1.md#finding) give the proof and source limits.
The comparison leaves the individual question open.
The cost of obtaining a large loss in fixed size remains under [S25](Yin_S_A0025.md#next-step-and-decision-conditions).
