---
author: Yin
---

# Determinant bounds over a bi-ordered quotient with an abelian kernel

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the omitted-zero logarithm with zero and with the losses of rank in prime characteristics when a bi-order exists only on the quotient. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused (with no subroutes) after C633 v3 settled the auxiliary central-extension equivalence and sufficient determinant criterion; reopen only for an explicit negative-determinant counterexample candidate over a bi-ordered quotient or a jump-free global mechanism escaping the C568 and L109 period obstructions. |

## Mechanism

This route tests whether the [bi-order theorem](../claims/Yin_C_A0551_v1.md#statement) of [S26](Yin_S_A0026.md#mechanism) extends to an extension of a bi-orderable group by a torsion-free abelian kernel.
An invariant order on the kernel is not assumed.
In particular, conjugation can invert or permute its elements.
The [locally indicable case](../claims/Yin_C_A0513_v1.md#statement) of [S23](Yin_S_A0023.md#locally-indicable-groups) already gives finite logarithms here.

Use ordered series on the quotient with coefficients in the fraction field of the kernel.
For the first coefficients of the Gaussian pivots of an integral matrix, separate the divisors of positive logarithmic measure over the integers.
Stabilization of these divisors under extraction of roots would allow the [index argument](../claims/Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) at their stabilizers.
This part uses the coefficients of the actual extension, including any twisting by group elements of the kernel.

Above the kernel the [integer counts](../claims/Yin_C_A0549_v1.md#the-leading-scalar-bound) use a conjugation-invariant leading complex coefficient.
First test whether replacing this coefficient by its class modulo a fixed finite group of roots of unity still bounds the multiplicities in all cyclic towers.
Determine which actions admit this replacement, and track the role of possible unbounded periods on the kernel.
A positive result should cover singular integral matrices and finite extensions.
A failure of this scalar argument alone would leave the determinant inequality undecided.

## First coefficients

The [prime classes in C566](../claims/Yin_C_A0566_v1.md#decision-reviewed-abelian-primes) give an automorphism-equivariant decomposition of logarithmic Mahler measure even on a divisible kernel.
For each class the [index at its stabilizer in C567](../claims/Yin_C_A0567_v1.md#decision-reviewed-quotient-divisibility) gives a nonnegative sum of the orders at the conjugate primes.
The kernel logarithm of the first determinant coefficient therefore bounds the entire weighted rank loss in prime characteristics.
It remains to compare this kernel logarithm with the regular logarithm of the original matrix.

## Sufficient action conditions

The [comparison of C568](../claims/Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) proves both estimates if at each jump the degrees are separated by integer characters or the relevant action has a common multiple of its finite periods.
The latter condition holds for every action on an abelian kernel of finite rational rank.
It also suffices to approximate the kernel by equivariant torsion-free quotients satisfying the indicated hypotheses.
Gaussian pivots specialize after only finitely many denominator tests and the Mahler measures of their first coefficients converge.

In the last example of C568, rational translations on the basis labelled by the rational numbers modulo one make all the character twists isomorphic.
The multiplicity through the cyclic tower is then unbounded.
Test whether a real additive weight on the relevant modules can replace the integer counts when this happens, keeping explicit track of the maps that actually arise in the comparison.

## A cyclic action on the right

The [nonclosed injections of C569](../claims/Yin_C_A0569_v1.md#decision-reviewed-nonclosed-injections) obstruct a length invariant under arbitrary isomorphisms of subquotients and finite and positive on the specified quotient.
For a cyclic outer group the [filtered comparison of C571](../claims/Yin_C_A0571_v1.md#decision-reviewed-filtered-systems) needs a size inequality only along maps with bounded degree loss.
In the Schur comparison the inverse on the image has a formula on the ambient vector spaces and therefore has this bound.
Using the normalized restriction of composition multiplicities to the initial cyclic subgroup gives the [third alternative of C572](../claims/Yin_C_A0572_v1.md#decision-reviewed-cyclic-normalizer).
It suffices at the jump that the part of the normalizer acting trivially on the quotient be cyclic modulo the upper subgroup.
The next test is a larger ordered group on the right, where a bounded shift can cover infinitely many degrees.

## Finite matrices over the right group

The [comparison of C620](../claims/Yin_C_A0620_v1.md#decision-reviewed-finite-differences) reduces the Schur inequality to finite matrices, including when a single denominator is needed for all powers of a finite-rank difference added to the identity.
The [boundary minors in C621 v2](../claims/Yin_C_A0621_v2.md#decision-reviewed-cyclic-minors) preserve the leading determinant inequality at a cyclic step.
A change of order extends this to real degrees with supports finite below.
The [separate unit condition](../claims/Yin_C_A0621_v2.md#the-need-for-a-condition-on-units) still applies when one descends a negative value through an inner series ring.

The [path supports in C622](../claims/Yin_C_A0622_v1.md#decision-reviewed-ordered-orbit-paths) meet this finiteness condition at each convex jump.
Their intersections with decreasing chains of convex cosets stabilize.
The [descent of C623 v2](../claims/Yin_C_A0623_v2.md#decision-reviewed-local-convex-chains) gives the comparison when each finitely generated subgroup of the right group has its convex subgroups well ordered by inclusion.
This can hold even when every bi-order on the entire right group has an infinite decreasing chain.
For a general right group, determine when the coefficients actually used in the comparison can all be taken at one cyclic stage of the rational direction.

The [choice of direction in C624](../claims/Yin_C_A0624_v1.md#decision-reviewed-cyclic-stages) can be made anew for each power after fixing both comparison costs.
For this it suffices that every finitely generated subgroup of the convex hull of the jump stabilizer meet the upper group of the jump in degrees separated by integer characters.
This criterion imposes no order condition on the right group.
Test whether one can first descend through a quotient of the right group and then choose a direction for the remaining coefficients.

The [limiting weight in C625](../claims/Yin_C_A0625_v1.md#decision-reviewed-ordered-quotients) works simultaneously for the inner tests arising at every power.
It gives the inequality when the criterion of C624 holds on a convex subgroup and the remaining tower satisfies the local order hypothesis at its successive quotients.
This includes the [central extension with a shift](../claims/Yin_C_A0625_v1.md#a-central-extension-and-a-shift).
A separate question is how much of the action of the normalizer is needed in the period hypothesis of C568.

The [orbit count of C626](../claims/Yin_C_A0626_v1.md#decision-reviewed-period-divisors) reduces the period test to the upper subgroup of the jump.
Only the common divisors of its finite periods and the denominators of the rational direction need a bound.
The [example with two different primes](../claims/Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators) satisfies this condition even though the earlier period and tower conditions fail in the indicated order.
It remains to treat common divisors of unbounded size when the orbit count of stable factors vanishes.

The [ordered subquotient argument of C627](../claims/Yin_C_A0627_v1.md#decision-reviewed-ordered-subquotients) covers one such case by keeping the positive words before projecting to the right group.
It allows convex extensions and directed unions to alternate, with finite index allowed as well.
The class includes all bi-orders on metabelian groups and the specified groups with a nilpotent normal subgroup.
For stabilizers containing a free group, test whether the common divisors can be bounded separately on the finitely generated subgroups used at each power.

The [local condition of C628](../claims/Yin_C_A0628_v1.md#decision-reviewed-local-period-divisors) permits these separate bounds in the starting subgroup of the tower.
A restriction count from a later cyclic subgroup keeps the original costs fixed.
It has a discrete limit on the degrees needed for the inner comparison.
This covers the [example with a free group and a dilation](../claims/Yin_C_A0628_v1.md#a-free-group-and-a-dilation).
For a fixed power, determine whether a change of order inside the hull can preserve the full first coefficients of all pivots.

The [local change of order in C629](../claims/Yin_C_A0629_v1.md#decision-reviewed-reordering-degrees) preserves every term on the leading coset.
The map to an ordered group only has to send a finite list of positive elements to nonnegative elements.
The [free factor example](../claims/Yin_C_A0629_v1.md#changing-the-position-of-a-free-subgroup) uses a different truncation for each list.
Test whether keeping only a finite multiplication table can replace the homomorphism in this criterion.

The [finite tables of C630](../claims/Yin_C_A0630_v1.md#decision-reviewed-finite-tables-of-extensions) preserve the first coefficient bound when the entire extension can be approximated.
A single finitely generated subgroup of the example dies under every homomorphism to a group without free pairs.
Its intersection with the central jump contains the entire dyadic group, obstructing C629.
The finite tables nevertheless suffice for the permutation action.
Determine when one can obtain approximations for every extension over the same base.

The [central covers of C631](../claims/Yin_C_A0631_v1.md#decision-reviewed-central-covers) preserve the finite table by pullback for every extension over the group in C630.
They use a lift of the central cocycle to an abelian group separated by integer characters.
Examine the obstruction to this lift even when the higher jump quotients are cyclic.

The [decomposition in C632](../claims/Yin_C_A0632_v1.md#decision-reviewed-central-cocycle-parts) allows a contribution from an ordered image and lifts only the remaining part of the central cocycle.
The [invariant pairing in the example](../claims/Yin_C_A0632_v1.md#a-cocycle-that-does-not-admit-the-lift-of-c631) precludes lifting the whole cocycle.

On 15 December 2026 the [criterion of C633 v3](../claims/Yin_C_A0633_v3.md#decision-reviewed-central-relations) settled the remaining question about these auxiliary central extensions.
For a fixed kernel \(N\) it suffices to test the images of relations that are commutators over a finitely generated subgroup of \(N\) and are killed by all integer characters.
The [commutator equality](../claims/Yin_C_A0633_v2.md#a-cover-retaining-each-finite-table) shows why the finite table changes this test only by finitely generated quotients.
The [fixed-kernel comparison in R588](../audits/reviews/Yin_R_A0588_v1.md#the-quantifier-in-the-last-sentence) leaves open necessity when the ordered image may vary.
As [C513](../claims/Yin_C_A0513_v1.md#statement) already gives individual finiteness in the locally indicable case, suspend further variations of the lifting hypothesis.
Reopen this part for an actual extension with a negative integral logarithm or a method controlling all jumps without these hypotheses, as in the [period question of L109](../ledger/Yin_L_A0109_v1.md#glued-lattice-slope-gates-versus-dyadic-torsion-periods-in-extensions).
