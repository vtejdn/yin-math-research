---
author: Yin
---

# Polynomial actions and Taylor ranks of group extensions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer complex integer ranks from the quotient to extensions with an abelian or unipotently represented kernel. |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Exclude zero products on torsion-free amenable extensions via first nonzero homogeneous components, retaining the action even for nonsplit extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish complete deletion for the finitely generated groups where the extension argument yields a division ring. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Extend the domain result to five-dimensional actions and test whether the graded localization can be used without the first Tor condition. |

## Current allocation

The [Taylor rank formula](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) and [R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks) give a rank limit on \(\mathbb Q^d\rtimes Q\) for any rational action of a sofic group \(Q\).
The finite matrix on the quotient uses all degrees below a cutoff.
An integer numerator on every truncation alone does not settle integrality of this limit.
The [twisted polynomial theorem](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials), checked in [R368](../audits/reviews/Yin_R_A0368_v1.md#twisted-polynomials), supplies the domain property for the coefficient ring in the associated grading under the representation condition (F) of [C428](../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces).
With (F) the homogeneous image count in [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) and [R370](../audits/reviews/Yin_R_A0370_v1.md#unipotent-extensions) proves the normalized limit is an integer.
This argument also gives integer ranks for all extensions with free kernel of rank two through four over a torsion-free sofic group with complex strong Atiyah.

For an elementary amenable image on the rational abelianization use the [truncation theorem](../claims/Yin_C_A0456_v1.md#statement) and [R398](../audits/reviews/Yin_R_A0398_v1.md#elementary-actions).
When powers of the augmentation ideal separate the kernel \(H\) and \(d(Q)=1\), this excludes scalar zero products in every extension, without a bound on the dimension of that representation.
For sofic \(Q\) it gives integer ranks on \(G/Z(H)\) and on \(G\) when the extension splits or \(Z(H)=1\).
The [center-valued result](../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) also gives the equality of the two closures on sofic groups of finite denominator.
For nonsplit extensions a remaining issue is the central subgroup of the kernel invisible to conjugation, even when the rank statement holds after dividing it out.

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

For nonsplit extensions the [central cyclic formula](../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) and [R373](../audits/reviews/Yin_R_A0373_v1.md#finding) recover ranks using the quotients by increasing powers of one prime on the kernel.
The [multivariable formula](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers), independently checked in [R374](../audits/reviews/Yin_R_A0374_v1.md#abelian-towers), allows a noncentral abelian kernel between the integral and prime-local lattices.
The comparisons at fixed truncation order use soficity of the indicated tower.
The formula in the localized ring also requires integral ranks and the idempotent-ideal condition (3) there on the torsion-free quotient.
Under (F) this proves integrality on the extension.
Test whether further terms of a quotient relation can be controlled if that ideal has a nonzero first quotient.

A different [denominator comparison](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients) and [R375](../audits/reviews/Yin_R_A0375_v1.md#virtual-tree-quotients) work for every torsion-free abelian kernel with finite action image over a group virtually acting on a tree with free vertex stabilizers.
Here the denominator divides that of the quotient without the tower or a splitting.
Use [the finite-extension strategy](Yin_S_A0001.md#current-allocation) for the remaining parity question in the quotient itself.

## Decision conditions and contribution

Use the quotient approximation tests of [S_A0003](Yin_S_A0003.md#current-allocation) for convergence with fixed word lifts, and the [zero-product route](Yin_S_A0010.md#current-allocation) for first-order obstructions.
A new affirmative answer must cover the original complex matrix ranks or the indicated algebraic products at the hypotheses actually achieved.
The extension results by themselves give no transfer to a torsion-free group without an appropriate quotient and no assertion about residual unipotent representations of such a group.
