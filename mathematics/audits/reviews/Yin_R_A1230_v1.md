---
author: Yin
---
# Partial sums of affiliated operators and the diagonal with a shared quotient

## Finding

At 2026-12-22T16:08 UTC an isolated agent acting for Yin independently checked the full statement and argument of [C1279 v1](../../claims/Yin_C_A1279_v1.md#statement) as registered on 22 December 2026 at 16:05 UTC.
The reviewer had no part in proof development and received the fixed claim, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
No proposer discussion, defense or earlier review was supplied or used.
Both (1) and (2) follow under the stated hypotheses.

### Uniform cuts and phase averaging

For each \(s\) and \(R\ge1\), the number of positive integers \(l\) with \(R2^{l/2}<s\) tends to zero as \(R\) increases and is bounded by \(2\log(1+s)/\log 2\).
Integration gives the asserted vanishing trace cost, uniformly in the size and coefficients, including binary expansions using all ones.
On the common projection \(e\) the sum of the level norm bounds is finite.
For each fixed size the additional intersections of \(e\) with all \(n\) modulus cuts increase to \(e\) in trace.
On each such intersection the binary sums converge to the indicated linear combination by boundedness.
Thus the norm limit on \(e\) agrees with the affiliated sum there, since their difference vanishes on projections exhausting \(e\).
A strict upper spectral projection above the norm bound has zero meet with \(e\), giving the required tail estimate.

Cutting at \(L\) loses at most \(nF(L)\) in the common comparison and only \(F(L)\) in each singleton tail at \(d\).
This gives (3) and the mass \(>3\rho\) with \(K,d,\rho\) independent of \(n\), even though \(L\) can vary.
For the bounded pencil, differentiating the trace logarithm as in the claim gives
\[
  \tau\big((1+T^*T)^{-1}b_i^*(1+TT^*)^{-1}b_i\big)
\]
for the mixed derivative.
The left and right cuts commute with their respective inverse square roots in (4), each bounded below there by \((1+K^2)^{-1/2}\).
The right support of \((1-q)b_i\) has trace at most \(\tau(1-q)\) by polar decomposition.
Its kernel and \(p\) together remove at most \(2\rho\) from the strict upper subspace of \(|b_i|\) at \(d\).
On what remains \(qb_ip\) agrees with \(b_i\), giving \(\|qb_ip\|_2^2\ge\rho d^2\).
This verifies the uniform constant in (4).
Since \(\partial_{\bar z}\partial_z|z|^2=1\), the mean inequality gives the full increment \(c\) at each step, conditional on the phases already chosen.

For the upper bound, \(1+T^*T\le n^2(1+n^{-1}\sum_i b_i^*b_i)\) and the trace state gives the term \(2\log n\).
Inverse order in the derivative comparison gives the sum of the individual trace logarithms without commutativity.
Each cutoff replaces discarded singular values by zero, so the common integral in the claim bounds each summand.
After division by \(n\), domination by \(2\log(1+s)\) gives a limit of zero, contradicting the lower bound \(c\) along the arbitrarily large sizes if the law is nonzero away from zero.

### Placement of the quotient coordinates

The group maps involving \(\pi_j\) retain the moving coordinates and are injective even when \(\pi_j\) has a kernel.
Word traces give the marked inclusion \(\iota:N\to M\), and disjoint coordinate traces factor on the generating algebras.
The cyclic subspace argument therefore yields faithful normal product inclusions.
They preserve the traces of spectral cuts, so the identities extend by convergence in measure to the affiliated operators and preserve their singular laws.

Write \(Q\) for the ultraproduct for \(H_j\times G\).
The two extensions in (5) agree on the image of \(\eta\) by equality of the coordinate homomorphisms on \(H_j\).
For \(A\) in the stated product, the left side belongs to \(L^0(Q\bar\otimes N)\) and the right side already belongs to \(L^0(M\bar\otimes N\bar\otimes N)\) inside it.
Both can thus be compared in the former algebra by its faithful inclusion into the ultraproduct for \(H_j\times G\times G\).

Under \((h,k)\mapsto(h,k,\pi_j h)\), the image of \(\Delta a\) equals \((\Delta\otimes{\rm id})A\) by composition on the group coordinates.
For \(A_{1,2}\), place \(Q\) on positions one and three and the remaining \(N\) via \(\iota\) on position two.
This product inclusion carries the left side of (5) to the required image.
The right side places the two copies of the group diagonal at positions three and two, interchangeable since \(\delta\) is invariant under the flip.
For \(A_{2,1}\), the identity \(\eta\iota=(\iota\otimes{\rm id})\delta\) on marked words gives the other term with moving position two.
All three terms consequently lie in \(L^0(M_2\bar\otimes N)\).
This step needs neither a section of \(\pi_j\) nor a product range for \(\eta\) on all of \(M\).

Repeating the moving positions on disjoint nonempty \(S,T\) repeats the embedded standard copies there by the same word diagonal.
The extra position keeps the complementary placement trace preserving even when \(S\cup T\) is the full set.
The three terms become \(a_{S\cup T},a_S,a_T\) with precisely the indicated complements.
Induction gives (1) for every size with the law of \(|a|\), whose logarithmic integral is finite by assumption.
The resulting zero law forces \(a=0\) by faithfulness.

### Scope and sources

The reference to C1241 describes the method's origin and supplies no premise required in this argument.
The local calculations use ordinary spectral calculus, tracial projection comparisons and elementary analysis.
The reviewer found no missing substantive theorem input and made no separate attribution or novelty assessment.
This review establishes neither the hypotheses on a proposed leading coefficient nor any determinant bound or completion of A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1279_v1.md#statement) | Both implications, including arbitrarily large sizes in (1), the common logarithmic assumption and the product hypothesis on the shared quotient term in (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1279_v1.md#argument) | All four sections, including the affiliated cuts, uniform phase and logarithm estimates, normal inclusions, identity (5) and repeated placements giving (1) from the hypothesis of (2). |
