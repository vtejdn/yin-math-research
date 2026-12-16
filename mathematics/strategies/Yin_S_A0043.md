---
author: Yin
---

# Simultaneous tests for hyperlinear groups with an undetected central involution

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Construct nonsofic hyperlinear groups with the bound and test whether the same proof reaches specified central extensions or groups without a finite unitary model. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Retain the determinant and evaluation tests on all mixed products in one family and compare with the intersection of kernels of maps to sofic groups. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | For a torsion-free lift test whether one can control the rank at the new edge and obtain integrality at the same time as the determinant bounds. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Test denominators on the finite overgroups of the lift, where only the orders of the finite subgroups of that overgroup are allowed. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0022](Yin_S_A0022.md#route) |
| disposition | paused |
| priority | Paused under S22 (with no subroutes) after C700 and C702 delivered two-generator finitely presented torsion-free hyperlinear nonsofic examples with D^infinity and integral complex ranks on all mixed products and C719 excluded coloring and tree-normalizer detection of the C467 involution; direct sign tests on C467 proceed via projection-graph heights in S22 and S41. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S32](Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question) | Reuse the simultaneous tests and effective presentations in C590 for a different family. The completed assertion there does not require hyperlinearity. |
| feedback | [S38](Yin_S_A0038.md#exact-tests-with-joint-finite-image) | The abelian kernel from finite unitary models can fail for a hyperlinear group if its common kernel contains a nonabelian free group. |
| feedback | [S42](Yin_S_A0042.md#tests-for-the-next-step) | An edge in the common kernel is outside the present matching argument. A wreath product or direct product known by construction may retain it. |

## The central line

On 15 December 2026 the [construction of C696](../claims/Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family) replaced the even subgroup test of the earlier coloring examples by an actual central involution.
Every edge contains the entire dyadic line.
Odd finite images before taking the central quotient and a separate model deleting that line give hyperlinearity.
If a sofic image detects the involution, order comparisons force the coloring test to succeed.
Conversely an exact coloring supplies finite permutation models, retaining the full row coordinate at the central site even after dropping its last coordinate from the odd image.

The machine also searches for a negative omitted-zero determinant in its own family, including mixed products and cyclic wreath products.
Any successful search would force all machines to halt, putting every tested group in the sofic class and contradicting the negative test.
Thus every group passes the determinant tests even though soficity is equivalent to halting.
[R647](../audits/reviews/Yin_R_A0647_v1.md#finding) checks the global quantifier in this selection and the distinction between the regular trace and the particular unitary models.

[C697](../claims/Yin_C_A0697_v1.md#decision-reviewed-finite-presentations) and [R648](../audits/reviews/Yin_R_A0648_v1.md#finding) give a new family with finite presentations of both the initial groups and their covers.
For a nonhalting index the intersection of the kernels of maps to sofic groups is the central Prüfer group.
The quotient by that group is residually finite.
Although the original dyadic examples have the same kind of undetected involution, the [map required by C659](../claims/Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) would have to respect their other relations too.

## Next step and decision conditions

The proposed lift uses the central product of the cover with a group having property (T), identifying the square of the lift with the new central generator.
A letter centralizing the added group can still give a nontrivial commutator with the lift.
The test required the order comparisons to survive passage to a torsion-free subgroup and the word algorithm to work on that subgroup.
For integer ranks, check the edge after identifying the centers, especially whether the two filtrations agree on the added group even where its image fails to be separable in the entire vertex group.
Use finite subgroups at the end of the calculation on each overgroup in [S36](Yin_S_A0036.md#the-index-of-a-stabilizer-of-classes).
If the finite groups become unbounded, the original central quotient is outside A0005.

In parallel test which relations from the dyadic groups can be imposed uniformly on this family.
A fixed homomorphism preserving an involution killed by every sofic quotient would be impossible at a halting index.
Explain how a proposed map would avoid imposing that same detection on a halting group, or seek a proof for the dyadic group directly by [heights](Yin_S_A0041.md#next-step-and-decision-conditions).

## A torsion-free family

The [commutator test in C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) on 15 December 2026 gives the proposed lift with a countably generated free group as the common kernel in the nonhalting case.
At each level of the dyadic line the smaller group centralized by the new letter contains the square of the test element.
If the commutator survives, at least half the vertices up to an error tending to zero give an even order, which suffices to obtain the coloring.
[R651](../audits/reviews/Yin_R_A0651_v1.md#finding) also verifies the central quotient description, finite residual and simultaneous tests.
After passage to two generators, a fixed word has infinite order and dies in every finite quotient.
Its survival in a sofic quotient is equivalent to halting.
At a nonhalting index the common kernel is a finite direct product of free groups of countably infinite rank.
It precludes the finite unitary models of [S38](Yin_S_A0038.md#exact-tests-with-joint-finite-image) while the group is hyperlinear.
The determinant assertion holds on every finite power.

For the next rank test, keep the same selected indices.
Check the intersection rings on the nonseparable edge by first omitting the scaling and using the increasing family of integral lattices in the dyadic coordinates.
For the transfer problem on the two original dyadic groups, test maps of their property (T) subgroups into the vertex groups at the central line.

## Integral ranks and a limit on transfer

On 15 December 2026 UTC [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks) and [R653](../audits/reviews/Yin_R_A0653_v1.md#finding) verified integral complex ranks for all mixed products of the selected torsion-free groups, even with an additional factor as specified there.
No new test had to be built into the choice of the machines.
For the individual congruence kernel the argument even works before that choice.
The [increasing lattices in S2](Yin_S_A0002.md#separation-before-restoring-the-scaling) avoid the failure of separability in the entire vertex.

For both original dyadic examples, [C707](../claims/Yin_C_A0707_v1.md#decision-reviewed-finite-obstruction) and [R658](../audits/reviews/Yin_R_A0658_v1.md#finding) exclude detecting the involution by even the specified finite lists of relations in the coloring groups.
For the block group this follows from a fixed vertex and soficity of the vertex group at every index.
For the free extension the fixed vertex only handles the normal subgroup.
The two additive copies of the traceless matrices in that subgroup cannot retain their commutators under the projection to the star.
This works at every finite index.

The [approximation test in C708](../claims/Yin_C_A0708_v1.md#decision-reviewed-vertex-stabilizers) with [R659](../audits/reviews/Yin_R_A0659_v1.md#finding) excludes even vanishing column errors for the block group.
The proof forces labels into vertex stabilizers without a bound on tree displacement.
For the other dyadic group the free generators may still send the vertex to another vertex.
Compare the labels at the two ends of the resulting path by the common edge groups on that path.
Only the conjugation relations with the normal subgroup have to survive for the free generators.
If this comparison also excludes detection, investigate the height on that subgroup directly in [S41](Yin_S_A0041.md#route).

## Which group in the original comparison survives

The [obstruction of C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions) applies to the free extension in C467.
One uses property (T) on the normal subgroup alone and freeness to choose the remaining labels independently on double cosets.
Even allowing a vanishing fraction of errors in columns, the central involution cannot be detected by the two coloring families or the larger coefficient class of C719.
The conclusion includes the mixed positive examples in C700 and C702.
It leaves open the sign on C467.

For a separate use of the examples, the [comparison of S45](Yin_S_A0045.md#arbitrary-torsion-under-one-determinant-bound) gives a rank lattice on graphs of these groups with virtually abelian edges even if those edges die in all sofic quotients.
This has a different hypothesis from the detection needed to transfer a determinant bound across an edge.

## Pause reason and reconsideration conditions

This subroute has no subroutes and is paused after achieving both its positive construction deliverable ([C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family) and [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks)) and the full normalizer exclusion ([C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions)) showing that neither coloring family nor the wider tree-normalizer coefficient class can detect the central involution of [C467](../claims/Yin_C_A0467_v1.md#statement) even up to vanishing column errors.
Constructing further Turing-machine coloring variants or enlarging the excluded approximation class enters diminishing returns without deciding the sign of \(D(P)\) on C467, which now proceeds directly through the single-projection-graph and single-shear height criteria of [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) in [S22](Yin_S_A0022.md#a-test-on-a-single-graph-over-the-dyadic-kernel) and [S41](Yin_S_A0041.md#positive-height-outside-the-finite-precision-terms).
The unreviewed [finite-conjugacy-class torsion obstruction for cyclic-wreath local embeddings](../drafts/Yin_D_A0115.md#finite-conjugacy-classes-and-the-dyadic-extension) likewise excludes reaching C467 from torsion-free wreath towers.
Reopen this subroute only for a concrete non-tree target mechanism capable of mapping C467 non-trivially on its central involution into a \(D\)-positive group without forcing halting-index detection, or to test finite-overgroup rank denominators on a specific new central extension in [S36](Yin_S_A0036.md#route).
