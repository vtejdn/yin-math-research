---
author: Yin
---

# Finite expressions in the dyadic recursion and the cost of truncation

## Finding

At 2026-12-29T09:14 UTC I completed an initial independent review for Yin of the [initial decision of C2296 v1](../../claims/Yin_C_A2296_v1.md#decision-initial), dated 2026-12-29T09:12 UTC.
I worked as a separate reviewing agent with no role in developing the proof.
I received the fixed proposal and scope, then inspected the relevant contracts and the cited mathematical inputs without development discussion, author defenses or prior review findings.
I find the whole statement supported by the argument, with the following checks and limits.

### The two rank tests

After subtraction of \(I/2\), the two nullities in (1) are \(2\nu(X-1/2)\) and \(d\), since \(1/2-X^2\ge 1/4\).
Restricting each first-row entry to \(\ker(X-1/2)\) gives rank at most \(\epsilon\), leaving kernel dimension at least \((d-3\epsilon)/2\).
One entry is nonzero and its original rank persists in the extension.
For A0004 and A0001 the projected-image rank difference in C837 preserves integrality, and for A0002 the division ring in the scalar case of C2189 contains the regular closure.
C2090 identifies the unrestricted row with universal deletion, allowing the group to change.
These checks give (2) and exclude the proposed exact rational equality whenever the corresponding assertion holds.

For an arbitrary affiliated unit in (5), conjugation preserves nullities and the kernel inclusion under squaring holds on affiliated columns, including for nonnormal \(T\).
The initial loss is at most \(\epsilon/2\) and each later loss is at most half the preceding loss plus \(\epsilon/2\).
The uniformity and cost arguments use only the last bound of (7), also supplied directly by rank distance.
I use coordinate images on affiliated columns, equivalently closed images on Hilbert space, as in C837.
The input map of the graph is invertible on affiliated columns onto the input summand, so a projected integral kernel gives a rational regular expression.
The two applications of C676 (1) discard nonnegative heights, with a nonpositive logarithm for the coordinate contraction.
Each signed group term in one entry has trace norm one.
Thus the rational graph bound of C2294 gives (6) since \(h(\lambda_j)=2^j\log 2\) and the first \(n\) error weights sum to \(2^n-1\).

### Varying groups and coefficients

The graph system of C837 and the last pencil construction of C2294 leave exactly the common lift kernel after a generic evaluation in \(z\).
C2294 (2) allows a single \(z_*\) outside all the exceptional sets in a sequence.
Subgroup restriction preserves \(D\), so part 3 of C476 applies with constant zero to the marked subsequence.
The finite list of word operators is uniformly bounded and its star moments converge.
Together with fixed ranks this gives the hypotheses of C972 for all square affine tests.
The uniform rectangular resolvent estimate there bounds nullity differences by the same error upon dilation to infinity at each index, even for moving coefficients.
This proves (8) on one group satisfying \(D\).

An inclusion-minimal closed set containing infinitely many indexed terms is irreducible, since otherwise one proper component would still contain infinitely many.
By C1022, proper rational rank sublevels meet the retained sequence only finitely often.
The field in the proof is countable since each closed set needs finitely many equations.
The embedding of the coordinate domain avoids every listed proper sublevel, hence realizes all rank suprema simultaneously, including the comparison at \(z_*\).
The specialized pencil need only be affine in \(z\).
Its generic nullity is at most its nullity at \(z_*\), so each of the infinitely many height contributions in C2294 (2) is at least \(d_*\log 2/2\).
This excludes sequences of errors tending to zero for both tests.

### Exact realization and size

C1093 supplies the recursively presented choice and the final embedding, C1402 supplies the amenable choice by taking the support of a scalar square of rank \(1/2\), and C2189 supplies the unrestricted choice used in C2196.
The cyclic group of order two supplies the unconditional example.
The separate position coordinate in C2202 permits both new permutations to act on finitely many stream indices.
The two successive locally finite extensions preserve amenability and allow word comparison by finite permutation data and the original coset test.
The edge-count lift of C2202 allows the enlarged finite generating list.
The lamp extension preserves torsion-freeness or amenability under the respective hypotheses, and the computable site action suffices for the stated enumeration of relations.

The old first-disagreement calculation uses unchanged permutations.
On the spare-site corner of trace \(1/4\) the independent bits give \(d=1/8\) and the specified masses.
The lift of the flip exchanges \(p,c\) by conjugation, and \(A\gamma\) fixes the marker and lowers all levels from two onward by one.
The row cross products vanish by \(cp=0\), and after inserting \(X\) by \(cXp=0\).
The lower row uses only \(E_0\), while summing the two upper contributions deletes the first intervening bit and sends the remaining event to \(E_{j-1}\), including \(j=1\).
This verifies the unitary equality and its corner law.

In the stopped returns the two directions of recurrence give the marker unitary on \(e\), and the independent central letter leaves exactly \(v^j\) after removing one factor of \(v\).
Distinct powers have injective difference, so one varying group label isolates each \(E_j\).
The period \(2^{j+2}\) in C2202 gives first positive return \(2^{j-1}\) for \(t^8\) when \(j\ge1\).
The squared weight is \(2^{-2^j}\), including \(1/4\) at \(j=1\).
Fixed rational graph systems with one shared input and a sum equation therefore cost \(O(n)\).
The tail starts at \(\lambda_n\) and has mass \(d2^{-n}\), giving (4) also at \(n=1\).
For errors \(O(2^{-n})\) and fixed positive \(d\), (6) subtracts only a bounded term from a linear lower bound under \(D\).

I checked the cited results at their uses in C2296, including the amenable determinant sign in C2294.
C2292 supplies the motivating equation on the corner.
Separate proof audits of the inputs, external source checks and Task completion lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2296_v1.md#statement) | All three equivalences, exact and approximate realizations, both uniform gaps and the cost bound with their group and trace hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2296_v1.md#argument) | Whole proof, including the dependence on all declared inputs at the interfaces selected in the initial decision. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2296_v1.md#decision-initial) | Fixed statement, argument, dependency and support selections inspected together. |
