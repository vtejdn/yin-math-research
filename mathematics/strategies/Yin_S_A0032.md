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
| disposition | active |
| priority | Determine whether the original determinant bound on one group suffices for the comparison proved on finite direct powers, or find a pair that fails the product test. |

## Mechanism

The [diagonal presentation in C559](../claims/Yin_C_A0559_v1.md#statement) of [S29](Yin_S_A0029.md#mechanism) has a word surviving in a torsion-free quotient with both bounds and killed by every sofic quotient.
It does not specify a recursive presentation of the surviving quotient.
The main agent for Yin proposed on 14 December 2026 UTC to intersect the marked kernels of all solutions to the effectively closed tests, including solutions agreeing on a given finite pattern.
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

The [power obstruction of C591 v2](../claims/Yin_C_A0591_v2.md#statement) now gives a separate way to test closure under direct products.
A group satisfying the original determinant bound but admitting a modular one-sided inverse with a nonzero reverse defect would disprove closure under direct powers.
If the defect occurs over a group with no element of order \(p\), the estimate uses only the maximum support size of an entry of that defect in characteristic \(p\).
Existence of such a group remains open.

For the kernel of rational evaluation at one prime, [C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action) compares a matrix over the completed ring with an annihilating row over a finite subgroup.
The [two cases of C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices) give injectivity with some locally finite normal torsion in the sofic radical.
These arguments still need direct powers to separate the other group labels.
It remains to determine when the tests on those powers can be obtained from the bound on the original group.

In the [finite tests of C600](../claims/Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test), separate coordinates of a finite cyclic group put the different embeddings into one coefficient bound.
The [twisted trace of C601](../claims/Yin_C_A0601_v1.md#word-maps-in-the-simultaneous-bounds) then tests arbitrary words in each element of a finite subgroup.
Even a number of occurrences that grows with the length of the product is allowed.
This explains where the assumption on unboundedly many direct powers enters that proof.

The [comparison of C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) gives a necessary test for closure under direct powers on arbitrary groups.
If the rational expression with invertible reduction vanishes in the affiliated algebra but survives at some finite precision, a finite direct power must violate the determinant bound.
The proof gives no common exponent for the powers needed over all expressions.
It uses arbitrarily many coordinates to bound products of arbitrary length in the finite subgroup step.

For a [prescribed support envelope in C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap) it suffices to check a single computable finite power.
The resulting rank gap is uniform even in the prime and in the sizes and heights of the normalized rational systems.
For large primes the first support alone gives a quantitative result under the original bound on one group.
Determine whether such a uniform conclusion can hold for every prime without using information about higher precision.

The [equivalence of C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests) identifies the exact condition on eventual support counts for the finite tests of C603 to detect every nonzero completed family.
For the opposite growth range an integer family on two Prüfer groups has no strict test.
It has vanishing sums on every character fibre and lies outside the rational expressions in C602.
A proof using only the first reduction for the rational problem must therefore use more than the existence of those tests for arbitrary completed families.

The [single-copy estimate of C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices) gives the comparison from the bound on the original group if the sofic radical is locally finite and the maps specified there separate points.
In a finite image the character stabilizer reduces the derived length inside the normal subgroup.
The cost for selecting that stabilizer is uniform at each step, but the iteration still uses a bound on the derived length in each target.
Test which steps can be discarded when very few coefficients are visible at low precision.

In [C615](../claims/Yin_C_A0615_v1.md#decision-reviewed-commutator-images) large commutator images on an abelian section permit a single character to exclude all visible labels outside a chosen subgroup while keeping a nonzero Fourier sum.
A middle cut works for the full upper unitriangular groups over the prime field with no bound on size.
In general a smallest subgroup on which the one-copy tests persist must meet the uniform restrictions in (4) there.
For a locally finite \(p\)-group this puts every element of that subgroup inside a nilpotent normal subgroup.
The latter condition alone also holds in the perfect example on the rationals, where every elementary generator has its normal closure inside an abelian rectangular block.

The [character tests of C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces) need no bound on the number of terms when the locally finite radical is separated by finitary permutations or finitary linear actions over finite fields away from the given prime.
For finitary complex linear actions the [permutation quotients of C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients) leave only commuting images to test, and the growth condition for the Fourier step holds for rational expressions.
A finitary linear action in the same characteristic as the prime still requires a different argument.
In this case normalizing the permutation trace on the vectors of a finite dimensional space need not preserve integrality at the prime.
