---
author: Yin
---

# Independent review of the logarithmic bounds for the invariant matrices in C2670

## Finding

At 2026-12-31T04:33 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2670_v1.md#statement) and [argument](../../claims/Yin_C_A2670_v1.md#argument) of C2670 v1, including the applications to both classes.
The reviewer had no part in the proof development and received the fixed mathematics, the relevant contract and rules, with no development discussion, author defense or prior findings.
The argument establishes the stated inequalities and reductions.

The block sum in (1) is invariant under reindexing by left translation, even though the row numbers used in the auxiliary polynomial need no compatibility with the group law.
Each of the \(L^2\) blocks has coefficient norm at most \(L\|Y\|_{\ell^1}\), and congruence preserves positivity.
Subgroup restriction preserves the scalar trace on each copy, so the diagonal sum multiplies the rank and omitted logarithm by \(L\).
In the abelian factor the collision sets have Haar measure zero.
For independent coordinates each \(\log|z_j-z_i|\) with \(i<j\) has the law of \(\log|1-z|\) for Haar \(z\).
Its integral \(I\) exists by local logarithmic integrability and satisfies \(2I=I\) by multiplying \(1-z\) by \(1+z\) and using invariance of Haar law under squaring.
The Vandermonde determinant occurs to power \(k\), and the singular values are bounded above by \(L\).
Thus the sum of their negative logarithmic parts is integrable as well, and both square changes of coordinates have full support and logarithm zero.

For (3), write \(p\) for the final support of \(X\) and \(B=|Wp|\,|X^*|\) on \(p\).
Injectivity of \(W\) gives \(\ker WX=\ker X\) and makes \(p\) the initial support of \(v\) in \(Wp=v|Wp|\).
Since \(WX=vBu\) with \(uu^*=v^*v=p\), the nonzero singular measure is that of \(B\) on \(p\), by trace invariance under the partial isometries on their supports.
Both factors of \(B\) are injective on \(p\).
Extending them by the identity off \(p\) makes the full logarithms agree with the respective omitted logarithms, including for the product.
The bounded extensions meet the positive-logarithm hypothesis in C513, and scaling to the summed trace preserves multiplicativity in logarithmic form.
There is no subtraction of infinite logarithms.
Applying (3) to \(D\) and then to \((WD)^*\) gives the two range projections \(s(DD^*)\) and \(s(D^*D)\), since \(\ker WD=\ker D\) and \(W(WD)^*=Z^*\).
Adjoints preserve the nonzero singular measure, so the rank remains \(Lr\).

For either projection \(p\ne0\), the spectral measure of \(pW^*Wp\) on \(p\) normalized by \(\mathrm t(p)\) has mean \(L\) by block diagonality.
Jensen's inequality on this probability measure gives the factor \(\tfrac12\log L\) per unit trace.
For the lower bound the boundary exponent is \(j^2-2ij+i^2\).
The torus rotations fix \(p\), and the column phases commute with \(p\), giving the same singular measure for \(F(t)p\) and \(Wp\) on the circle.
At zero only the diagonal unitaries remain.
For \(U=\epsilon^{-1/2}F(t)p\) the input and output regularized trace logarithms agree, including the kernel masses by equality of the two support traces.
The differentiation in C468 applies for each fixed \(\epsilon>0\), since \(U\) is a polynomial with bounded operator coefficients and \(I+UU^*\ge I\).
The displayed mixed derivative is nonnegative by cyclically tracing the square of the absolute value of \((I+UU^*)^{-1/2}U'(I+U^*U)^{-1/2}\).
The term \(\tfrac12\mathrm t(1-p)\log\epsilon\) cancels before the limit.
On \(p\) the boundary logarithms decrease from a bounded upper envelope for \(0<\epsilon\le1\), and \(Wp\) has no kernel there.
The center bound tends to zero, proving finiteness and nonnegativity.
Summing (4) twice costs at most \(Lr\log L\).
The zero projection gives zero directly, \(L=1\) gives the identity change, and injectivity of \(Y\) makes both projections full, so equality also holds at \(-\infty\).

The projection off the torsion-free abelian factor embeds each finite subgroup of \(G\) in the free product, where it is conjugate into a factor.
This preserves each divisibility hypothesis, using cyclic subgroups for element orders.
The action and matrix positions agree with C2669.
Subgroup divisibility gives \(d_m(J)\mid L\) and hence \(e_m=1\) for every \(m\), while element divisibility suffices for the Taylor coefficients.
The variable assertion uses independent coefficients on label orbits and matrix positions with the coefficient ring fixed by \(A\), as required there.

For fixed \(A\), a bound for the class applies to each constructed \(G\) and thus to all its invariant matrices.
In reverse, (2) transfers finiteness from just the images and transfers uniform bounds using the finite maximum over integer norms, division by \(L\) and \(r\le k\).
These operations preserve explicitness.
For the assertion quantified over all fixed groups with group-dependent bounds, one uses the bound at the single \(G\) attached to \(J,A\) for every input over that \(J\).
For a fixed template the \(L\) copied markings and the \(L\) central generators define one new template, and every original evaluation yields a corresponding evaluation of it.
Thus even the bound restricted to those image evaluations suffices in reverse.
These are reductions for the indicated classes, with no decision on the lower bounds required by A0006 v2.

The direct mathematical inputs are identified and applicable at the scopes below.
The two-copy construction in C2655 serves only for comparison.
This review uses the full determinant theorem as identified in C513 and the site tests in C2669 at their stated scopes.
It does not independently audit external sources, earlier proof chains or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2670 v1 statement](../../claims/Yin_C_A2670_v1.md#statement) | All hypotheses, estimates, equality cases, class and template quantifiers and site tests. |
| [Finding](#finding) | [C2670 v1 argument](../../claims/Yin_C_A2670_v1.md#argument) | Entire proof, both supports, limiting argument and transfers in both directions. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary multiplicativity on bounded injective extensions with the summed trace. |
| [Finding](#finding) | [C468 v1 local comparison](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Regularized trace logarithm and mixed derivative. |
| [Finding](#finding) | [C2669 v1 statement](../../claims/Yin_C_A2669_v1.md#statement) | Sufficiency of the two divisibilities including coefficient variables. |
| [Finding](#finding) | [C2669 v1 finite subgroups](../../claims/Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action) | Preservation of both classes under the construction. |
| [Finding](#finding) | [C2655 v1 fixed ring](../../claims/Yin_C_A2655_v1.md#keeping-the-two-operators-in-the-fixed-ring) | Comparison only with the two-copy congruence. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and scope of the lower-bound questions only. |
