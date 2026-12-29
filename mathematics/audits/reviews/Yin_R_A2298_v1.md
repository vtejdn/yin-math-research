---
author: Yin
---

# Critical integrability and removal of a leading pole on a torus

## Finding

At 2026-12-29T12:46 UTC I independently reviewed the whole statement and argument selected by [C2330 v1, initial decision](../../claims/Yin_C_A2330_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development and received the fixed proposal without development discussion or prior findings.
The argument establishes the stated conclusions.

The leading normal polynomial of a scalar factor multiplies the first nonzero vector term without annihilating it, since their nonvanishing sets on a connected translate are dense and open.
This gives presentation independence by cross multiplication.
Enlarging a translate to its component of the common zero set preserves the denominator count and can only decrease the numerator order.
A positive maximizer must therefore be a whole component, and integer diagonalization gives finitely many such components with torsion representatives.
The hypersurface test accounts for multiplicities because a primitive coordinate difference is prime and its divisibility order equals its normal order.
The zero vector and rank zero both give \(M=0\).

On each ordered region, a form newly spanned at step \(j\) was eligible when \(x_j\) was chosen, so its absolute value is at least \(|x_j|\).
The prefix conditions on each Taylor monomial give nonnegative exponents of all the ratios \(|x_j|/|x_{j+1}|\) after division by the proposed bound.
The finite exponential expansion gives summable bounds for the Taylor coefficients, leaving independent integrals of \(|x_j|^{-pM}\).
For the converse, a nonzero leading term stays bounded away from zero on smaller boxes avoiding the leading denominator zeros.
In disjoint dyadic annuli these give lower bounds proportional to \(\epsilon^{s(1-pM)}\) for the integral, including divergence at \(pM=1\).

In (5) Taylor convergence after scaling is uniform on compact subsets of the stated regular domain, and torsion coefficients in the tangential denominators can be cleared by a finite geometric sum.
For \(Z\) of codimension \(h>0\), taking normal degree \(a\) leaves order at least \(b-a\) along \(Z\).
Thus the order of every recovered coefficient is at most \(j_{\{\omega\}\times Z}(F)-m<Mh\), with strictness from the maximal choice of \(s\).
Finiteness of positive maxima upgrades the pointwise inequalities to \(M(g_l)<M\).

For a connected translate \(X\subset\widehat A\), specializing the numerator at \(u_l\) preserves all its vanishing along \(X\times\widehat W\) in the \(A\) directions, and retaining only \(D_1\) cannot increase the denominator count.
Interpolation preserves the leading term at \(\omega\) and lowers the order at every other maximizing point of \(\widehat A\).
The sum of projected codimensions is bounded by the original codimension, with equality only for the product of the projections.
The strict tangential bound then allows equality at codimension \(s\) for a lifted product only at \(Y\).
Cancellation of the entire leading term lowers the order there.
If \(M(F_0)=M\), the sum inequality excludes new maximizers of that codimension or higher.

Evaluations on a full-measure subset of even one allowed box separate the rational functions in the finite span.
They recover each \(g_l\) by finite linear combinations, so adjoining \(A\) to its lower rank representation still leaves rank below \(r\).
For \(W=0\) the hypothesis would force the leading term to vanish.
The bounded denominators of \(M\) and the two integer coordinates give the asserted termination.

The decision uses no other Claim as a proof input.
I found no missing substantive theorem input and performed no external source or priority search.
This review covers neither the motivating residual test nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2330_v1.md#statement) | All finite ranks and vector coefficients, the exact integrability threshold, leading terms, lifting and conditional strict descent. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2330_v1.md#argument) | Whole proof including orders, both integrability implications, coefficient extraction, projected translates, cancellation and termination. |
