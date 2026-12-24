---
author: Yin
---
# Independent review of the dimension-free logarithm estimate

## Finding

At 2026-12-24T14:14 UTC I found the full [statement](../../claims/Yin_C_A1682_v1.md#statement) proved under its stated contraction hypothesis, including the choice of a single unitary for all allowed spacings.
I reviewed the proposal through its [initial decision](../../claims/Yin_C_A1682_v1.md#decision-initial) in an isolated agent context for Yin, without participating in its development.
I read the fixed proposal and checked its cited triangularization against the source, without access to proposer discussions, defenses or prior findings.
The proposal has no separate examples.
This finding covers the finite matrix estimate only.

The geometric mean \(g\) lies in the range of the norm on images of unit vectors at each induction step, since the remaining block of size \(r\) has absolute determinant \(g^r\).
Choosing the output vector as the normalized image fixes the pivot phase even at \(r=1\).
This constructs \(V\) before \(l\) is chosen.
For the two-coordinate compression \(T\), the determinant of \(I-T^*T\) is \((1-g^2)^2-|R_{ij}|^2\).
Its nonnegativity uses contractivity, which is essential to reading the introductory uniformity claim.
With \(q=e^{-l}\le e^{-6}\), the sum \(\sum_{h\ge1}(1+h)q^h=q(2-q)/(1-q)^2\le3q\) gives the claimed \(b\) in both directions.
The factorization \(XY=gUDWV^*\) gives exactly half the difference of the two logarithms after conjugation and removal of the scalar term.

For \(A=DW\), the regularized multiplier is \(A^*(AA^*+uI)^{-1}A\).
Factoring the inverse symmetrically leaves the perturbation \(P^{1/2}EP^{1/2}\) of norm at most \(d<1/2\).
The other series places \(P\) on the left of \(W^*(WW^*)^{-1}W\), so the subtracted entry indeed carries \(p_i\).
Integrating the difference with \(du/u\) gives the stated sign since the integrand with respect to \(du\) is \((D^2+uI)^{-1}-(A^*A+uI)^{-1}\).

For the absolute integral in (3), the ordered diagonal entries give \(2l|k-i|\) for each replacement, and \(p_i(1-p_i)=-u p_i'(u)\) integrates to one against \(du/u\).
Each path distance is bounded by the product of the edge weights, so summing from either end uses only the weighted row or column bounds of the factors.
At degree zero the distance forces the first factor to come from \(N^*\).
At positive degrees \(\sum_{m\ge1}(m+1)d^m=O(d)=O(b)\).
Thus absolute integrability after subtraction justifies the exchange and yields the operator norm bound by Cauchy–Schwarz with no dependence on \(n\).

The tolerance follows from \(C(1+l)e^{a-l}\le 2Ce^{a-l/2}\) by taking \(C_1\ge6\) with \(2Ce^{-C_1/2}\le1\), since \(\min(1,a)\le a\).
The expression decreases with \(l>0\).
When \(a=0\) or \(n=1\), the perturbation vanishes and the error is zero.

**Source check.**
I checked [Jiang, Hager and Li, Theorem 2](../../literature/pdf/JHL05.pdf#page=6), Section 3, p. 378, against the [cited overview](../literature/JHL05/readme.md#unaudited-discovery-overview).
For a square matrix of full rank its two isometries are unitaries and the common diagonal is \(g\).
The source even gives a real triangular factor.
The local induction only needs a complex one and establishes that step independently.
The attribution is adequate and no part of the source algorithm or its proof is assumed or audited here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1682_v1.md#statement) | All invertible complex contractions, a single unitary, the full spacing range, the dimension-free operator norm bound and its relative tolerance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1682_v1.md#argument) | Full induction, geometric scaling, cancellation, absolute integration in both row and column sums, endpoints and source attribution. |
