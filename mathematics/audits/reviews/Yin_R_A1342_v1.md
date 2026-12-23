---
author: Yin
---

# Annular coefficients, rank bounds and radicals on the circle

## Finding

At 2026-12-23T09:34 UTC I completed an independent mathematical review for Yin of [C1386 v1](../../claims/Yin_C_A1386_v1.md#decision-initial) through the initial decision dated 2026-12-23T09:32 UTC.
I worked in a separate agent context outside proof development, with the fixed proposal, its required mathematical inputs and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.
I find the full argument valid, including the example and the application to the original cyclic fields.

### Changes to the coefficient rings

The right action on the Cayley graph with edges given by left multiplication is free on vertices.
The upper bound \(d(1,v)\le c|v|_P\) transfers the common exponent to \(\eta/c\) even for a distorted subgroup.
For the product estimate the weighted absolute first factor still has exponent \(\eta/2\) in the intrinsic length, so its convolution acts boundedly on the weighted second vector.
This proves closure under products, and inversion preserves the weight.
The reduced projection in C1162 has the same summed trace as the rank, so C1366 gives the lattice before regular closure.
At the identity projection C399 v4 (8) expresses every projection trace after closure as a difference of two nullities in that lattice.
The finite kernel averages have ranks \(1/|F|\), forcing the least common denominator \(L\).
In the absence of such vertices the upper bound is already one.

For infinite-order \(v\), a Laurent coefficient bound \(O(e^{-\delta |k|})\) permits any \(0<\eta<\delta/|v|_P\) on the distinct powers.
Clearing poles on a smaller annulus leaves a denominator with null zero set for the Haar law of \(v\), so relative inversion suffices at stage zero.
Extension by zero into each enlarged group preserves the exponential condition after rescaling, and the original group algebra is included from the start.

I checked both inductions of C1367 with this replacement.
All the old allowed elements remain allowed in the leaf and finite group constructions, and the added ordinary leaf supplies the unrotated function at the preceding stage.
After the copy equations isolate the selected columns, the concave rank comparison permits arbitrary affiliated entries in the other columns.
The restrictions by \(q_0\) and \(q_0+ep_c\) therefore still remove one specified generator with the denominators \(Ln\) and \(Ln|D|\).
The consecutive dimensions still give \(L\beta\in\mathbb Z\), and the two prime choices force \(Lr(1)\in\mathbb Z\).
Discreteness, division at an ordinary vertex and the primitive cyclic intersection follow as in C1367.

The rational line union contains both the old union and the enlarged field on its first cyclic group.
Twists trivial on a nontrivial cyclic subgroup still act by roots of unity at each stage.
Their character projections give C1368 (6), and naturality and inclusion give the power substitutions.
At each stage of the hyperbolic enlargement the primitive intersection gives exactly the corresponding field in the union, proving C1368 (7) for the new rings.
The Fourier support argument and twist invariance then put the largest optimizer over the prescribed cyclic field.
This uses finitely many prescribed incidences as in the finite subgraph argument of C1368.
The family meets all cyclic hypotheses in C1369, including descent for subgroups.
The finite extensions retain the direct sum over cosets, the conjugation argument for optimizers and the trace multiplier for every finite-index torsion-free abelian subgroup.
Intersecting the trace lattices gives the stated gcd bound, with the sharp virtually cyclic calculation of C1368 unchanged.

### Radical descent and examples

When the orders on the circle are divisible by \(n\), removing those factors and taking the logarithm on the strip leaves only the winding factor \(z^k\) modulo meromorphic \(n\)-th powers.
For \(u^n=z^k\), factorization in the field forces \(u(z^n)/z^k\) to be one constant root of unity.
Rotating by a primitive \(n\)-th root now gives \(n\mid k\) even without rotation stability of the field.
For \(x^2=g\), reflection gives \(\operatorname{ord}_\xi(gg^*)=2\operatorname{ord}_\xi g\).
The first argument makes \(xx^*\) meromorphic, and positivity on both sides forces its order, equal to that of \(g\), to be even at zeros and poles alike.
Iterating removes exactly the required powers of two.

For odd \(m\), \(g/g^*\) has order zero on the circle, so the phase quotient \(f/f^*\) is meromorphic.
The factor \(vv^*\) of \(gg^*\) has a holomorphic \(m\)-th root near the circle which is positive on the circle.
The displayed reconstruction of \(f\) consequently gives (3) with \(r_\xi=(m+1)d_\xi/2\), including negative orders.
The simultaneous eigenbasis exists since each finite-order operator has split square-free minimal polynomial and the operators commute.
Each eigenvector has an odd power fixed by the group, so the faithful diagonal action has odd order and the basis supplies the asserted generators.
In C1382 (3), \(s(1)=1\) gives limits \(\pm\sqrt5\) for \(Q\), impossible for a meromorphic representative, while \(Q^2\) is holomorphic near the circle.
Inclusion in the enlargement suffices for the exclusion from the original field.

In the example, clearing the finite principal part makes the identity theorem applicable in the same real odd-root coordinate on both sides.
Thus local vanishing propagates around the circle, and a nonzero member has a Laurent reciprocal in each chart.
Signed linear changes of angular coordinate preserve these expansions in both directions, giving power descent as well as pullback.
Near a singular point the absolute power in (3) contributes an even integral power of the real \(m\)-th root times an analytic unit.
The cube of \(|z-1|^{2/3}\) has order two at \(1\), excluding a meromorphic representative of the root.
The example establishes possibility under the abstract hypotheses only.

### Sources and limits

I found no missing substantive source at the reviewed scope.
The recorded inspection of Bunina, Miasnikov and Muliarchyk, arXiv:2612.29630v1, Theorem B, pp. 2–3, matches the untwisted projection assertion since inversion preserves ambient length and the finite matrix admits a common exponent.
I used that inspection for the attribution and the established project results at their cited interfaces, checking the changed uses in the proofs above.
I did not re-audit the original article or the unchanged proofs of the prerequisite theorems.
This finding covers C1386 v1 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1386_v1.md#statement) | All enlargement, rank, incidence, radical, Galois and example assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1386_v1.md#argument) | Whole proof including both inductions, substitutions, annular orders, odd roots and the two examples. |
| [Finding](#finding) | [C1366](../../claims/Yin_C_A1366_v1.md#decision-reviewed-edge-boundary) | Tree hypotheses, embedding, reduced trace lattice and finite kernels. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Exponential row condition, boundedness and reduced projection for the trivial multiplier. |
| [Finding](#finding) | [BMM26](../literature/BMM26/Yin_U001.md#bmm26-exponential-coefficients) | Recorded Theorem B, ambient length, adjoint rows and summed trace. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual subgroup inclusion and passage to the regular closure by (8). |
| [Finding](#finding) | [C1367](../../claims/Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Recursion, induction with the new initial rings, endpoint and field identification. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Rational line, cyclic decomposition, hyperbolic comparison and virtually cyclic vertices. |
| [Finding](#finding) | [C1369](../../claims/Yin_C_A1369_v1.md#decision-reviewed-abelian-directions) | Cyclic hypotheses for both families, directional construction, finite extensions and index bounds. |
| [Finding](#finding) | [C1382](../../claims/Yin_C_A1382_v1.md#the-two-square-roots) | Formula (3) for the sign change and square of \(Q\). |
