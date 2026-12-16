---
author: Yin
---

# Polynomial actions and Taylor ranks of group extensions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer complex integer ranks from the quotient to extensions with an abelian or unipotently represented kernel. |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Exclude zero products on torsion-free amenable extensions via first nonzero homogeneous components, retaining the action even for nonsplit extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish complete deletion for the finitely generated groups where the extension argument yields a division ring or finite-denominator closure equality. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Extend the graded domain and generic polynomial-rank transfer to five-dimensional actions beyond the C430 graded-Betti counterexamples, and test localized tower integrality without the first Tor idempotent-ideal hypothesis. |

## Current allocation

The [Taylor rank formula](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) and [R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks) give a rank limit on \(\mathbb Q^d\rtimes Q\) for any rational action of a sofic group \(Q\).
The finite matrix on the quotient uses all degrees below a cutoff, and an integer numerator on every truncation alone does not settle integrality of the normalized limit.
The [twisted polynomial theorem](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) ([R368](../audits/reviews/Yin_R_A0368_v1.md#twisted-polynomials)) supplies the domain property for the coefficient ring in the associated grading under representation condition (F) of [C428](../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces).
With condition (F), the homogeneous image count in [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) ([R370](../audits/reviews/Yin_R_A0370_v1.md#unipotent-extensions)) proves that the normalized limit is an integer, covering all extensions with free kernel of rank two through four over a torsion-free sofic group satisfying complex strong Atiyah.
Condition (F) of [C428](../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) is also reused in [C588](../claims/Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) and [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks) to establish mixed-product integral complex ranks on finitely presented torsion-free nonsofic and hyperlinear coloring groups.

For an elementary amenable image on the rational abelianization, [C456](../claims/Yin_C_A0456_v1.md#statement) ([R398](../audits/reviews/Yin_R_A0398_v1.md#elementary-actions)) excludes scalar zero products in every extension whenever powers of the augmentation ideal separate the kernel \(H\) and \(d(Q)=1\), without a dimension bound on the representation.
For sofic \(Q\), it yields integer ranks on \(G/Z(H)\) and on \(G\) when the extension splits or \(Z(H)=1\).
Inside the affiliated algebra \(U_G=L^0(\mathcal N(G))\), the earlier sofic center-valued theorem [C451](../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) gave equality of the division and \(*\)-regular closures on finite-denominator sofic groups, and the single-group polynomial-weight estimate [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) now upgrades this conclusion to rational \(D_{\mathbb Q}(G)=R_{\mathbb Q}(G)\) and complex \(D_G=R_G\) on any discrete group \(G\) satisfying Lück's integral determinant bound \(D(G)\) on \(G\) alone with \(d(G)<\infty\).
This single-group upgrade removes soficity, direct-power, and amalgam assumptions from closure equality once \(D(G)\) and \(d(G)<\infty\) are known, while leaving open both \(D(G)\) and the rank denominator on extensions not covered by condition (F).
For nonsplit extensions, the [leading-term rule](../claims/Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel) ([R367](../audits/reviews/Yin_R_A0367_v1.md#first-order-tests)) requires no section homomorphism and supplies the domain result in [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) even when \(Z(H)\) is invisible to conjugation, without claiming that split Taylor-rank limits transfer unchanged to nonsplit rank lattices.

## Two outstanding steps

For representations of dimension at least five, conjugation on each fixed degree still yields matrices over the quotient division ring in (7)–(9) of [C426](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials), leaving the passage from fixed-degree control to generic ranks of polynomial matrices whose sizes grow with the finite models.
The [graded-rank countermodels in C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) ([R372](../audits/reviews/Yin_R_A0372_v1.md#graded-rank-tests)) rule out proving integrality from fixed graded Betti limits alone already in five variables, and rule out the next polynomial-multiple kernel-span test in seven variables.
The discriminating question in five and six variables is whether one can bound the degrees of new kernel generators over the division ring or exclude the square-summable relative gaps required by (3) of [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests).

For nonsplit extensions, the [central cyclic tower formula](../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) ([R373](../audits/reviews/Yin_R_A0373_v1.md#finding)) and the [multivariable abelian tower formula](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers) ([R374](../audits/reviews/Yin_R_A0374_v1.md#abelian-towers)) recover ranks across prime-power kernel quotients when the tower is sofic and the torsion-free quotient has integral ranks and satisfies the idempotent-ideal Tor condition (3) of [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers).
Under condition (F) this proves integrality on the extension, leaving the test of controlling higher quotient-relation terms when that first Tor quotient is nonzero.
Separately, [C433](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients) ([R375](../audits/reviews/Yin_R_A0375_v1.md#virtual-tree-quotients)) proves without towers or splittings that for any torsion-free abelian kernel with finite action image over a group virtually acting on a tree with free vertex stabilizers, the extension rank denominator divides the quotient denominator; parity and bounded-torsion Artinian regular-closure questions on finite quotients interface with [Yin_S_A0001](Yin_S_A0001.md#current-allocation) and [Yin_S_A0036](Yin_S_A0036.md#route).

## Decision conditions and contribution

Quotient approximation with fixed word lifts remains coordinated with [Yin_S_A0003](Yin_S_A0003.md#current-allocation), first-order amenable zero-product obstructions remain in [Yin_S_A0010](Yin_S_A0010.md#current-allocation), and microstate-free operator-analytic determinant and rank bounds when the quotient is nonsofic proceed in [Yin_S_A0035](Yin_S_A0035.md#route).
Continue this route if division-ring degree bounds exclude the square-summable relative gaps of [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) in dimension five or relax the Tor condition of [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers); pause or narrow it if five-variable twisted actions over actual group division rings realize the nonintegral gap pattern of [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests).
The extension theorems here transfer properties only across an explicit normal abelian or unipotent subgroup and make no assertion about residual unipotent representations of arbitrary torsion-free groups.
