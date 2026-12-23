---
author: Yin
---
# Independent review of finite linear equations on bounded ordered series

## Finding

At 2026-12-23T19:22 UTC I found the full statement of [C1463](../../claims/Yin_C_A1463_v1.md#statement) proved under its stated hypotheses.
I reviewed the version through [the initial decision](../../claims/Yin_C_A1463_v1.md#decision-initial) in a separate agent context without participating in its development.
I received the fixed proposal and checked its mathematical inputs at the uses below, without proposer discussions, defenses or earlier findings on this proposal.
This finding covers the finite replacements and their stated applications, with no conclusion on Task completion.

### Action and support induction

For \(p\ne0\) the largest contribution from \(x\) uses the unique letter maximizing \(xs\), and every smaller input gives strictly smaller outputs.
The inverse label is \(\min_s ys^{-1}\) at \(y\), with the minimum over the support of \(p\).
In the scalar division argument of C1421, the terms chosen after any fixed step have strictly smaller input labels, so their series still has image below the label canceled at that step, including at a limit ordinal.
This gives the required inverse action on \(E\) and its reciprocal leading coefficient.
The action factors through the presented algebra, and evaluation at the identity monomial detects every nonzero group polynomial.
Consequently each right fraction ring here embeds in that algebra by common right multiples, since its nonzero numerators and denominators become units.
The restricted expression rules follow by composing these actions, with zero output coefficient after either strict relaxation of labels.

For a subset of a defining piece, an omitted point bounds any proper initial part inside a proper initial part of that piece.
This gives heredity through disjointification, and nesting gives a single earlier stage for any finite list of small series even at a limit stage.
Every support enters the induction because proper initial parts have strictly smaller reverse order type and form a set.
A nonsmall defining piece has no least element, since deleting such an element would leave a small initial part.
Its lower bounds therefore form a nonempty proper segment \(L\), and below every point outside \(L\) there is still a member of the piece.
Removing the portion at or above that point preserves the segment and removes only a small set.
For distinct translated segments, a point in the second smallest outside the smallest separates the small upper portions of the first group from the region below it, where that group gives the entire sum.
Thus smallness of the sum implies smallness at each segment by successive subtraction, even when individual terms cancel.

### Equations and leading coefficients

In (4), \(Lt_i g=L u_D\) gives \(t_i g u_D^{-1}\in H_L\) in the required order.
The right column basis gives the coefficient matrix \(C=B A_{I,*}\) by restriction to \(I\).
For column \(r\), choose \(q_r\ne0\) in \(kH_L\) with \(C_{*,r}q_r\) polynomial.
The equation \(U_r q_r=U_J(C_{*,r}q_r)\) holds in \(E\) and implies the desired relation after replacement by cancellation on the right in \(\mathcal R\).
This works also for zero rank, when \(U=0\), and an orbit with no columns imposes no conditions.
Trimming changes \(U\) only by small series and preserves \(A\).
The final small variables satisfy both the cleared relations and (7), so a single application of induction gives compatible replacements.
Indeed \(\widetilde X A=\widetilde U_J B A_{I,*}=\widetilde U\), and multiplying each column back by \(u_D\) recovers exactly the terms needed in (7).
The identities thus hold in the presentation and pass to every indicated evaluation.

Both leading bijections for the numerator and denominator of a nonzero entry of \(B\) preserve each side of the cut.
Consequently the inverse images of the translated parent maxima in (6) lie outside \(L\), where there is no least element.
One can choose \(b\) strictly below all of them and trim at the finitely many thresholds \(bh^{-1}\), also outside \(L\).
The resulting expressions for the corrections end strictly below the parent maximum, so only the retained small part contributes its coefficient there.
Zero and polynomial parents have no nonsmall pieces.
All denominators introduced in this construction belong to the indicated stabilizer algebras.

Projection onto the complement of \(L\) commutes with the subgroup translations and hence with the inverse polynomial actions on \(E\).
By induction the replaced \(U\) is supported on that side, so every label of a reconstructed tail after translation lies above some original tail label and at most at the parent maximum.
These two bounds give membership in the actual convex hull even at a cut without an endpoint.
Splitting at finitely many requested labels makes the singleton parts fixed polynomials and keeps the remaining parts in disjoint intervals, including when a requested coefficient is zero.
The subdivision, translation and addition equations are finite instances of (2) with the pieces included.

### Source scope

I found no missing source input at the scope used.
The order restricts to each stabilizer, giving the domain hypothesis for [Linnell, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) in the amenable case.
I checked the finite dimension argument in C1421 and the [right fraction convention](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions).
For the identification of Dubrovin's scalar theorem in Bergman I used the [source check in R1377](Yin_R_A1377_v1.md#source-scope).
I did not recheck the original external proofs.
C1451 supplies the syntax only, and the proof here uses neither its converse for arbitrary division ring elements nor the simultaneous projections of C1459.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1463_v1.md#statement) | All right orders and commutative fields under (1), bounded supports, finite systems, leading expressions, convex hulls, prescribed coefficients and the stated applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1463_v1.md#argument) | Whole support induction, separation at cuts, (4) through (7), simultaneous reconstruction in the presented algebra and finite subdivision. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division at a moving largest label, right fractions over subgroups and amenability as a sufficient condition. |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Rules at two labels restricted to polynomial inversion, with their action checked here. |
| [Finding](#finding) | [C1459](../../claims/Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Comparison with projections on series supported on finitely many cosets only. |
