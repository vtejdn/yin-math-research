---
author: Yin
---

# Direct products and recursive presentations for the determinant and rank conditions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test the lower bound of zero on mixed direct products of groups satisfying it on all their own finite powers. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Check whether the integral ranks on the same powers can also be retained under these products. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Distinguish recursively presentable witnesses, which embed into the fixed finitely presented torsion-free group, from quotients of a finite presentation. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | Completed finitely presented versus recursively presentable torsion-free nonsofic separation with simultaneous determinant bounds and integer ranks (C590); direct-power and mixed-product permanence obligations continue in Yin_S_A0037. |

## Mechanism

The [diagonal presentation in C559](../claims/Yin_C_A0559_v1.md#statement) of [S29](Yin_S_A0029.md#mechanism) has a word surviving in a torsion-free quotient with both bounds and killed by every sofic quotient.
It does not specify a recursive presentation of the surviving quotient.
Intersect the marked kernels of all solutions to the effectively closed tests, including solutions agreeing on a given finite pattern.
Compactness gives an enumeration of this intersection.
Determine whether the induced subgroup of a product retains the tests.

The possible obstruction is already present in two groups.
A failure detectable by a finite pattern involves only finitely many marked factors, and a first loss when adjoining one factor would give two groups satisfying the tests separately.
Check whether this loss would force a large set of distinct pairs and whether it concerns determinant bounds, integral ranks or both.
The comparison with [the fixed finitely presented group in C561](../claims/Yin_C_A0561_v1.md#the-two-universal-groups) should preserve the operators and ranks actually realized on a subgroup.
An embedding into the universal group gives no assurance that every matrix over that group satisfies the same bounds.

## A family with a common word algorithm

The [intersection argument in C575](../claims/Yin_C_A0575_v1.md#statement) gives a recursively presented solution for the fixed test under a binary product hypothesis.
In the absence of such a solution there is a Cantor set of markings on which all pairs of distinct points fail a fixed test after combining their markings.
This alternative concerns the particular finite presentation used there.

One can bypass the choice of a quotient by changing the presentation.
The [new groups of C576](../claims/Yin_C_A0576_v1.md#the-group-and-its-marking) impose inequalities on the orders in finite components in place of exact coloring equations in the group.
In the halting case the [finite actions of C577](../claims/Yin_C_A0577_v1.md#the-permutation-model) approximate the whole group.
The [subgroup calculation of C578](../claims/Yin_C_A0578_v1.md#filtrations-at-the-new-incidences) gives the mixed rank assertion in that case, and the [padded positions of C579](../claims/Yin_C_A0579_v1.md#the-sparse-marking) give a polynomial word algorithm even when the preparations take arbitrarily long.

The [simultaneous tests in C580](../claims/Yin_C_A0580_v1.md#testing-a-family-simultaneously) force both bounds on the selected family, including mixed products.
In the resulting two-generator group, membership in the intersection of kernels of all maps to sofic groups is complete at the second existential level of the arithmetical hierarchy.
The [embedding in a fixed finitely presented group](../claims/Yin_C_A0580_v1.md#complexity-of-detection-and-of-subgroup-soficity) preserves the test for soficity of subgroups.
The embedding argument gives no extension of homomorphisms to a sofic target.
Investigate whether the group itself can be made finitely presented while retaining the two bounds and the obstruction to soficity.
The direct product question for arbitrary pairs also remains open.

## A finitely presented replacement

The old groups in C576 are [not finitely presented](../claims/Yin_C_A0586_v1.md#the-original-groups-cannot-be-finitely-presented).
The [automorphisms in C585](../claims/Yin_C_A0585_v1.md#decision-reviewed-nielsen-action) allow a fixed finitely presented group to implement all the coloring tests.
Instead of making all the sites commute, use only the cliques in the [finite presentation of C586](../claims/Yin_C_A0586_v1.md#a-finite-presentation).
Its doubling letter moves the subgroups used in the test at the distinguished site.
The [model in C588](../claims/Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) treats finitely many of the translated letters at a time before adjoining the doubling letter.
This gives the two implications needed for a new diagonal selection.
The sparse positions of C579 suffice for two generators with a word algorithm, but a further finite presentation argument is needed to retain two generators here.

## Finite presentations and the remaining product question

The [repeated letters in C589](../claims/Yin_C_A0589_v1.md#decision-reviewed-two-generator-presentation) give a two-generator group by using finite cyclic coordinates, with surjective projections to pairs.
The [family in C590](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) has finite presentations and one polynomial word algorithm.
The soficity test there uses the same word throughout the family, and every finite quotient kills that word.
The selected mixed products retain both estimates.
The determinant assertion even passes the prescribed tests on iterated cyclic wreath products.
This solves the finite presentation objective of the preceding section, allowing a new group at the selection step.

The subsequent direct-power determinant permanence, single-prime \(p\)-adic completed rational evaluation kernel, and finitary sofic-radical character tests ([C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations), [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap), [C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests), [C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices), [C615](../claims/Yin_C_A0615_v1.md#decision-reviewed-commutator-images), [C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces), and [C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients)) are consolidated and continued in [Yin_S_A0037](Yin_S_A0037.md#route).

## Reuse with a hyperlinearity requirement

The [separate branch in S43](Yin_S_A0043.md#the-central-line) uses the selection argument of this completed route after changing the group so that a cover and its central quotient have suitable finite models.
The new family supplies simultaneous determinant tests on hyperlinear groups with a central involution.
The original selection and the asserted rank conclusions here are unchanged.
