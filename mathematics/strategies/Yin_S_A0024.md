---
author: Yin
---
# From logarithmic lower bounds to complex coefficients in the strong Atiyah conjecture

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test the lower bound with a constant depending on the group, linear dependence on matrix size and logarithmic dependence on the sum of absolute coefficients. Identify any forced violation from loss of rank. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Compare ranks on a torsion-free group at complex and algebraic coefficients under the lower bound and identify what would still have to be proved for integer ranks. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Make the comparison on the universal finitely presented torsion-free group, preserving the fixed group in each integral determinant test. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Test the same implication for the rank lattice with denominator given by the least common multiple of the finite subgroup orders, interfacing with structural Artinian and \(K_0\)-induction tests in Yin_S_A0036. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine which real scalars can occur in rational division closures, and test the restrictions from the complexity of their realizations. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0020](Yin_S_A0020.md#route) | The coefficient method for the original determinant bound suggests testing how much negative logarithm it tolerates when only a complexity bound is available. |

## Current question

Suppose \(G\) has a constant \(C_G\ge0\) such that every size \(k\) matrix over \(\mathbb ZG\) satisfies
\[
           \mathcal P_G(A)\ge-C_G k\log(2+\|A\|_{\ell^1}).
\]
Here the coefficient norm sums the absolute values over all entries and group labels.
Does this imply that each complex rank on \(G\) is a limit of algebraic ranks on \(G\)?
This would transfer any prescribed closed rank lattice, including the integer lattice for torsion-free groups.
It would still require both a lower bound and the algebraic rank assertion to settle the corresponding Atiyah question.

## Inputs and obstruction

The [weighted estimate in C475](../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) works on a single group by taking a finite box before varying the field.
Combining it with [the simultaneous approximation in C472](../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) proves the implication in [C476](../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks).
No field invariance over number fields is required for the transfer of a closed rank lattice.
Arbitrary field invariance uses the additional input of [C352](../claims/Yin_C_A0352_v1.md#decision-regular-ranks-across-number-field-embeddings) for the original determinant bound.

The proposed inequality fails already for a [scalar over a group with torsion](../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss).
The [torsion-free construction](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) disproves the same bound in growing dimensions on the universal group of A0004.
The coefficient transfer in C476 therefore cannot be applied there with this hypothesis.
The coefficient transfer needs only particular sequences of matrices built from fixed word polynomials, with the length of a power tending to infinity before the number field varies.

## Next step and decision conditions

The [companion pencil argument of C488](../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) gives maximal rank at each transcendental parameter under individual determinant class for all groups.
Computing the same integer linear form in many copies by the seven-product recursion in that proof costs less than the logarithmic loss from a rank drop.
The [circuit criterion](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) used to detect this loss needs groups with torsion.
The [induction on the number of parameters](../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) uses only one-parameter maximality on the specified direct powers.
It compares the sum of squares of all generalized kernel increments to its value above a generic base point.
Under determinant class on all groups this gives maximal rank on the variety determined by the algebraic relations of a complex coefficient tuple.
It also gives marked convergence with an extra integral bound supplied by C482.

For the torsion-free class a [projection of trace one half](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) supplies a replacement construction.
Under individual determinant class for torsion-free groups alone, each of A0001 and A0004 is equivalent to its own version over the algebraic numbers.
The proof handles the case of complex integrality directly.
The separate conclusion of field invariance in C491 still assumes the half projection.
The [field comparison in C496](../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) identifies the field of definition when ranks are integral on the powers.
Without any such hypothesis the [recovery result of C497](../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) identifies the smallest common field of definition over all groups and separately over all torsion-free groups.
It is the union of the scalar intersections of the rational division closures in the chosen class.
In particular a transcendental scalar in one such closure would give divergence for the unrestricted group class.
The transfer of that divergence to the torsion-free class still uses failure of strong Atiyah there.
The [corner construction in S27](Yin_S_A0027.md#mechanism) now treats this transfer for certain actions and group extensions.
It uses one fixed rational half projection and a separate support condition for the group unitaries.

The [uniform comparison in C498](../claims/Yin_C_A0498_v1.md#decision-reviewed-uniform-complex-radii) applies simultaneously to every assignment of complex coefficients on a fixed list of words.
It gives a test for divergence by finding infinitely many distinct parameters with a fixed positive rank drop, as well as an effective height and degree restriction under the indicated determinant hypothesis.
The [compression test in C499](../claims/Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) tries to produce such parameters from traces of rational expressions.
For the binary lamp example it gives a sharp limit on the trace of the compressing projection if it annihilates each unwanted term.
With cancellation it gives a separate finite grid for bounded integral compressions.
Test whether a projection defined by an actual inverse or a kernel can do more.
The [Clifford compression of C504](../claims/Yin_C_A0504_v1.md#decision-reviewed-sparse-resampling) gives the desired infinitely many distinct parameters with an absolutely summable projection.
Even its exponentially close dyadic approximants miss the required rank distance.
A rank distance strictly below the trace of the projection would suffice, but equality holds throughout the specified class of overgroups.
The [change of action in C522](../claims/Yin_C_A0522_v1.md#decision-reviewed-clifford-actions) proves equality also for split actions differing from a single permutation action by finite rank at each group element.
It includes an example where the earlier cocycle test does not apply.
A positive construction in this model would have to move outside that class.
The [integral span calculation in C502](../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list) also supplies a numerical list independent of the complex input.
The [application to A0003](../claims/Yin_C_A0503_v1.md#decision-reviewed-word-problem-recovery) belongs to S13.
The [two graph comparisons in C516](../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) pass individual integral determinant class on one group to all coefficients algebraic over the scalar intersection of its rational regular closure, whereas [C634](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) and [C635](../claims/Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) show that transcendental parameters break complex determinant class at size two on \((C_2^3)\wr\mathbb Z\) precisely along an explicit exponential Diophantine locus, and [C636](../claims/Yin_C_A0636_v1.md#decision-reviewed-microstate-anticoncentration-and-cm-bounds) in [Yin_S_A0034](Yin_S_A0034.md#route) supplies explicit logarithmic complexity lower bounds on groups admitting bounded-denominator CM-field or cyclotomic unitary microstates.
For distinct factors in a free product the exact criterion there uses the common field.
The [reduction at a valuation in C517](../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) gives algebraic-integral eigenvalues on virtually bi-orderable groups independently of the original determinant bound.
Test restrictions on this common field and the cost of generating its elements by actual rational expressions.
Both the determinant and the algebraic rank questions are open here.
The remit for A0001, A0004 and A0005 here concerns this coefficient implication and its direct consequences.

For the [Fourier test in C570 v2](../claims/Yin_C_A0570_v2.md#scalar-tests-in-the-torsion-free-class), a scalar implementation carrying two distinct labels on nonzero projections in a torsion-free group already forces a nonintegral nullity.
The [distance estimates of C573](../claims/Yin_C_A0573_v1.md#consequences-for-determinant-class) separate this use of two addresses from the further spectral evidence needed to infer an individual divergence.

## A distance estimate for a fixed scalar field

Let \(K\subseteq\mathbb C\) be conjugation-stable.
For a family of coefficient transports of a finite system over a subgroup \(H\), the largest distance of their coordinate images from any fixed measurable projection bounds its distance from the subspaces over \(R_K(H)\), as long as all transports fixing \(K\) are included.
This estimate [C725 (7)](../claims/Yin_C_A0725_v1.md#an-estimate-for-a-finite-system) needs no hypothesis on group-ring ranks.
It uses the translates of one transcendence basis by rational tuples, then approximates three nullities simultaneously at rational parameters.
The two specializations do not have to take the same individual ranks.

If all complex group-ring ranks on \(G\) are preserved by the automorphisms fixing \(K\), then the fixed subring of the complex rank closure is \(E_K(G)\).
By [the symmetric projection criterion](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field), equality of filtrations for \(H\le G\) over the complex numbers passes to \(K\) as well.
The [review](../audits/reviews/Yin_R_A0676_v1.md#finding) covers the order of the two lattice comparisons.
The fixed-field premise uses [C497](../claims/Yin_C_A0497_v1.md#statement) for the universal field or [C476](../claims/Yin_C_A0476_v1.md#statement) under the determinant sign.
A limit of rational specializations alone need not put an element into the actual regular closure.

## Limits with varying coefficient algebras

On 16 December 2026 [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) showed that a uniform bound \(-C k\) for integral linear matrices of size \(k\) in a tuple and its adjoint suffices for convergence of all fixed complex polynomial ranks at any limit of its joint moments.
The trace can be arbitrary and the coefficient group of the models can vary.
The [independent check](../audits/reviews/Yin_R_A0677_v1.md#finding) also covers coordinate images, intersections and the joint moments of their projections.
In particular vanishing tracial norm of a fixed commutator yields convergence to zero in rank under the specified hypotheses on the tuple.
Arbitrary coefficient automorphisms need not preserve ranks in such a trace.

The [path estimate of C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) supplies the bound uniformly on the prescribed finite lists of paths and their models, allowing the scalar coefficients to grow.
This gives a way to use the limit comparison on groups for which the determinant sign itself has not been established.
A limit of arbitrary hyperlinear models still needs the required test or another argument.
