---
author: Yin
---
# Small singular values of free equations at every threshold

## Finding

At 2026-12-24T08:41 UTC I independently checked the whole statement and argument of [C1613 v1](../../claims/Yin_C_A1613_v1.md#decision-initial) as submitted at 08:39 UTC.
I was a separate agent outside proof development and received the fixed proposal, its mathematical prerequisites at the invoked scope and the applicable rules.
I saw no development dialogue, defenses or earlier findings on this submission.
The proof establishes (1)–(3), including the examples and uniform conclusions.
The general base conclusion identifies the nullity by a limit, with attainment at zero proved under the finite spectrum hypothesis.

### Common inverse expectation and source use

Replacing \(X_i\) by \(A_i^{1/2}\) preserves both \(T\) and every compressed Gram \(W A_i W\).
This also permits the projection comparisons on a single input algebra with the stated summed trace in the rectangular case.
Inside \(W\), the join of the strict upper singular projections costs at most the sum of their traces.
On its complement in \(W\), the squared stack norm is bounded by \(m q^2\), so the strict upper spectral space of the stack at \(\sqrt m\,q\) meets that complement trivially, including at \(q=0\).

I checked the two-summand formula in C1287 against the fixed-\(s\) argument of C515 and the recorded source inspection for Belinschi, Bercovici and Liu, arXiv:1903.09002v2, p. 8, (3.7).
The latter is an accepted interior subordination identity for the normalized trace and a general base.
I used the source unit at that scope without reauditing the analytic foundations.
Grouping the other free factors as in C1282 gives a bounded positive free pair.
At \(-sI\) the norm limit of the conditional resolvent onto the algebra of the base and \(A_i\) is negative with modulus bounded below by \((\|T\|+s)^{-1}I\).
Thus the inversion in C515 works for every \(s>0\), including beyond the range \(0<s<1\) used in C1287.
Order gives \(H_i\ge sI\) and the pair identity gives \(H_i\le C\).
Writing \(G=(T+sI)^{-1}\), the product order in \(E(A_iG)=I-H_i C^{-1}\) gives (4) on summing and multiplying on the right by \(C\).
No boundary kernel assumption or finite-dimensionality enters this step.
The cited limiting metric in C1282 and the eventual flag ranks in C1274 are accurate comparisons.
I found no missing source input for this argument.

### The two projections and the error in (5)

The discarded output of \(XW\) lies in the closure of the range of \(XU\), of dimension at most \(\mathrm t(U)\) by polar decomposition.
Restricting the strict upper space of \(XW\) to the kernel of this discarded part leaves the same strict bound for \(JXW\).
The new upper projection \(R\) satisfies \(q^2 R\le W X^*JXW\).
Conjugating by \(D_0\) and tracing gives the first norm bound, and \(JXU=0\) leaves only the full term and the \(V\) term.
Here \(D_0 X^*X D_0\le I\) and \(E(D_0^2)=C^{-1}\), giving the stated factor \(\sqrt n(1+M/\sqrt\beta)\).

The input projection \(P\) has trace \(\mathrm t(W-R)\) since \(D_0\) is invertible.
By construction \((I-P)D_0(W-R)=0\).
As \(C^{1/2}W\) has range in \(W\), the remaining error has norm of order two at most \(\sqrt\alpha\,\|D_0R\|_2=\eta\).
The identity \(E(K^*K)=I\) identifies its squared norm with \(\mathrm t(W(I-F))\).
Since \(L\) is in the base and \(KLK^*=D_0 H D_0\le I\), one has \(\mathrm t(FL)\le\mathrm t(P)\).
The two terms after inserting \(F+(I-F)\) into \(W L^{1/2}\) have squared norms at most \(\mathrm t(FL)\) and \(\mathrm t(W(I-F)^2)\le\eta^2\), respectively.
These bounds use \(FWF\le F\) and \(L\le I\) and require no commutation of \(F,L,W\).
Thus \(\sqrt{\mathrm t(WL)}-\sqrt{\mathrm t(FL)}\le\eta\), and the sum of these square roots is at most \(2\sqrt n\), as needed for (5).

### Thresholds, kernel and tails

The open intervals are disjoint even for spectral atoms at shared endpoints.
Their smallest mass is at most \(n/(k+1)\), and \(d+1\) intervals force an empty one for a spectrum of size at most \(d\).
The sum of the \(L_i\) is \((m-1)I+sC^{-1}\), so (5) leaves the term \(s\,\mathrm t(WC^{-1})\).
The projection estimate costs \(m\,\mathrm t(U)+2mn(1+M)q\) since \(\sqrt{\alpha/\beta}=q^2\) and \(\beta\le1\).
Discarding \(U,V\) in the inverse trace costs at most \(\mathrm t(U)+n q^2\), since \(s/\beta=q^{4(k-j)+2}\).
On \(0\le t\le q^{4k+4}\) the integrand \(s/(t+s)\) is at least \(1/(1+q^2)\), costing at most another \(n q^2\).
This gives the claimed \(B\) even at \(k=0\).
Taking the limit first at fixed \(k\) and then sending \(k\) to infinity recovers \(\nu\).

The bound on orthogonal nonzero projections terminates splitting the unit, and minimality makes each corner at most one-dimensional.
In a direct sum of matrix algebras the sum of block sizes bounds the spectral count, giving \(N\) for \(M_N(\mathbb C)\).
For a norm-convergent subsequence of near maximizers, each fixed strict upper space at \(\epsilon>0\) for the limiting compression still has lower bound \(\epsilon/2>q\) eventually.
Taking \(\epsilon\) down to zero proves the rank lower limits, and continuity of the trace on the projections gives the maximum in (2).

The layer formula excludes the zero atom and holds also for infinite moments by nonnegative integration.
The substitutions \(v/2\) and \(Dv\) give the factors \(2^a\) and \(D^a\), with initial cost \(n(2c)^a\) and exponential integral \(B\Gamma(a+1)\) before scaling.
For fixed \(a>0\), the corresponding lower endpoints on tails starting at \(u\) are \(u/2\) and \(u/D\), both tending uniformly to infinity for bounded \(d\).
Monotonicity gives the stated bound on the spectral endpoint term by integrating over \([u/2,u]\).
Finally, a uniform exponent \(b>0\) for the deficit passes to the stack with exponent \(\min(b,1)/\sup D\), and the converse uses only bounded \(m\) in the first inequality of (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1613 statement](../../claims/Yin_C_A1613_v1.md#statement) | All hypotheses, (1)–(3), matrix examples, exact kernel, uniform tails and power bounds. |
| [Finding](#finding) | [C1613 argument](../../claims/Yin_C_A1613_v1.md#argument) | Entire proof, including (4), both projections in (5), constants, limits and uniformity. |
| [Finding](#finding) | [C1287 decision](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | The inverse expectations and order bounds in (3) for a free pair over a general base. |
| [Finding](#finding) | [C1282 decision](../../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Grouping and summation in (4) and the comparison with the limiting cuts in (5). |
| [Finding](#finding) | [C1274 statement](../../claims/Yin_C_A1274_v1.md#statement) | Comparison only with the rank hypothesis (1) for the sequence estimate (3). |
| [Finding](#finding) | [C515 regularization](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Norm limit at fixed positive \(s\) and conditional expectation identities. |
| [Finding](#finding) | [BBL21 U001](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Recorded statement and applicability of the interior identity (3.7). |
