---
author: Yin
---

# Polynomial actions and Taylor ranks of group extensions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer complex integer ranks from the quotient to extensions with an abelian or unipotently represented kernel. |
| [Yin_T_A0002_v1](../tasks/Yin_T_A0002_v1.md#contract) | Exclude zero products via the first nonzero homogeneous components, retaining the action even for nonsplit extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish complete deletion for the finitely generated groups where the extension argument yields a division ring. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine whether the ranks in the twisted polynomial models are integral for an arbitrary five-dimensional irreducible action and test the missing central extension step. |

## Current allocation

The [Taylor rank formula](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) and [R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks) give a rank limit on \(\mathbb Q^d\rtimes Q\) for any rational action of a sofic group \(Q\).
The finite matrix on the quotient uses all degrees below a cutoff.
An integer numerator on every truncation alone does not settle integrality of this limit.
The [twisted polynomial theorem](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials), checked in [R368](../audits/reviews/Yin_R_A0368_v1.md#twisted-polynomials), supplies the domain property for the coefficient ring in the associated grading under the representation condition (F) of [C428](../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces).
With (F) the homogeneous image count in [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) and [R370](../audits/reviews/Yin_R_A0370_v1.md#unipotent-extensions) proves the normalized limit is an integer.
This argument also gives integer ranks for all extensions with free kernel of rank two through four over a torsion-free sofic group with complex strong Atiyah.

The [leading term rule](../claims/Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel) and [R367](../audits/reviews/Yin_R_A0367_v1.md#first-order-tests) do not require a section homomorphism.
They give a domain result in C428 even for the central subgroup left undetected by conjugation.
This passage uses no claim that the rank limit for a split action still works for a nonsplit extension.

## Two outstanding steps

For larger representations first try to prove the domain property of the extension with coefficients in the division ring.
Conjugation on each fixed degree still supplies a matrix over the division ring in (7)–(9) of C426.
It also gives control of fixed degrees of maps built from subspaces obtained in earlier tests.
The obstruction is to pass from this information to the generic ranks of polynomial matrices whose sizes increase with the finite models.
One can also try to prove the injectivity of multiplication directly over the division ring.
The [examples in C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests), independently checked in [R372](../audits/reviews/Yin_R_A0372_v1.md#graded-rank-tests), rule out integrality based on all the fixed graded Betti limits alone already for five variables.
The twisted models also have integral normalized limits for the spans of polynomial multiples of fixed-degree kernels.
The first family fails this test, while the second family in seven variables fails it at the next kernel.
For five and six variables try to control the degrees of new kernel generators, or exclude the square summable relative gaps required in five variables by (3) there.

For a nonsplit extension, retain the factor from multiplying representatives beyond the least degree.
Test first a central infinite cyclic kernel whose generator cannot be detected by the filtered rational representations in C428.
A formal elimination at the augmentation of that generator needs a reason why its pivots measure the actual regular rank.
The purpose of this test is to separate the effect of the extension class from a constraint on the linear action.

## Decision conditions and contribution

Use the quotient approximation tests of [S_A0003](Yin_S_A0003.md#current-allocation) for convergence with fixed word lifts, and the [zero-product route](Yin_S_A0010.md#current-allocation) for first-order obstructions.
A new affirmative answer must cover the original complex matrix ranks or the indicated algebraic products at the hypotheses actually achieved.
The extension results by themselves give no transfer to a torsion-free group without an appropriate quotient and no assertion about residual unipotent representations of such a group.
