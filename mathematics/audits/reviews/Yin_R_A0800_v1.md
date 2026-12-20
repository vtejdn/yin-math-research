---
author: Yin
---

# Independent review of exact rank limits and oscillating logarithms

## Finding

At 2026-12-20T02:36 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [Yin_C_A0845_v1](../../claims/Yin_C_A0845_v1.md#statement) as registered in its [initial decision](../../claims/Yin_C_A0845_v1.md#decision-initial) of 2026-12-20T02:29 UTC.
The reviewer had no part in development and received no prior finding on this claim, development discussion or author defense.
After reading the claim, the reviewer checked the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope and inspected C832, its review at the invoked derivative and the two cited presentation sources.
The scope lookup also displayed the [working milestones](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) linked in the opening sentence, including M5 on residue exactness, beyond the assigned contract.
They supplied no argument or prior conclusion on this claim.

The argument establishes both limit tests and all parts of the example with the same endomorphism, marking and phase.
In particular the ranks converge uniformly in the stated sense while the omitted logarithms of one fixed pencil have the two different subsequential limits in (1).
This finding concerns the behavior of the two terms in A4.
It gives no completion verdict for A0009.

### The two tests

With \(\nu_i=\mu_i(\{0\})\) and \(\nu=\mu(\{0\})\), the common input width is the total mass.
The full radial integral converges at fixed \(c>0\), and its limit decreases to \(\nu\) as \(c\downarrow0\).
Hence the first iterated limit equals \(\nu-\liminf_i\nu_i\).
The bound \(\limsup_i\nu_i\le\nu\) gives the equivalence with rank convergence to \(r(L)\).

For \(0<c<1\), positivity of the integrated correction and the same atom bound give
\[
 \limsup_i P(L_i)\le F_c(L)-\nu\log c.
\]
The right side decreases to \(P(L)\) by monotone convergence after subtracting the integrand on positive singular values from a common upper bound.
This includes \(P(L)=-\infty\) without any rank hypothesis.
When \(\nu_i\to\nu\) and \(P(L)\) is finite, integrating the nonnegative radial integrand first in \(u\) gives the second iterated limit as \(P(L)-\liminf_i P(L_i)\), possibly \(+\infty\).
Together these bounds prove the second test even when some \(P(L_i)=-\infty\).
Even if the ranks merely converge to a different value, the limiting nullity of the sequence is smaller than \(\nu\).
Using that smaller value in the displayed bound forces \(P(L_i)\to-\infty\), and at every fixed \(c>0\) the integrated corrections tend to \(+\infty\).

### The groups and the simultaneous rank estimate

Each of the five weights is primitive, and the doubling relation in its diagonal basis gives consistent dyadic parameters upon passage to any common denominator.
Every nonopposite pair of distinct weights in the list is linearly independent, so a single integral diagonal exponent vector gives positive weight values large enough to clear both denominators.
For the two noncommuting such pairs the output commutes with both inputs, which verifies the integer power calculation before conjugating back.
In the comparison of the two orderings of \(XYZ'\), \(Q\) commutes with \(P,Z'\), so cancellation gives exactly \([X,Q]=[P,Z']\) with the indicated parameters.
Taking \(z=1\) and \(y=1\) identifies both expressions with \([P(xyz),Z'(1)]\).
The two expressions show commutation with \(X,Q,P,Z'\), and conjugating \(X\) by \(Y\) introduces a factor in \(P\) that commutes with \(X,Q\).
Opposite weights preserve the product.
These central commutators add and map to \(e_{14}(xyz)\).
Modulo this family the second superdiagonal commutes with all unipotent entries, so collection terminates and the successive superdiagonals detect all parameters.

For \(d>0\), the cross terms in the \(12,24\) coordinates give \(2^d-2^{-d}\) for the \(14\) entry of the commutator.
The numerator \(2^{2d}-1\) is odd, giving order \(2^{(d-i)_+}\) in the central quotient for the shifts by \(d\) and \(-d\).
At \(d=0\) the commutator is trivial.
Row scaling is invertible over the dyadics and its \(i\)-th power takes \(Z(2^{-i}\mathbb Z)\) onto \(Z(\mathbb Z)\) with exactly that preimage.
This verifies surjectivity, strict kernel growth, the finite-stage isomorphisms and the quotient by the union.
A finite presentation of the limit on the marks would put all its relators together at one stage, contradicting strict growth.

In \(B\), after conjugation by \(s\) all cross pairs in the distance induction already commute except possibly \(b_0,b_{j+1}\), including when \(j=1\).
The translation model satisfies every relator, and distinct Laurent monomials remain independent after localization.
Thus the shifts give finite subgroups of unbounded order at every stage and at the limit.
The ascending union in the proof is abelian and invariant under both acting generators and their inverses.
Together with the triangular filtration of \(A\), this verifies solvability of the finitely presented product.

The extension argument for Følner sets uses only finitely many kernel translations after choosing the quotient set, so a single kernel set works for all of them.
For input width \(n\), finite kernel and image inclusion give \(|F_0|n-R\le |F_0|(n-r)\) and \(R\le |D_0F_0|r\) by compression of the global projections.
Polar decomposition identifies the closed image trace with \(r\).
All equalities among the finitely many marked products stabilize together, and inequalities in the limit hold already at every stage.
Choosing all word labels up to the length bound gives identical finite sections at the limit and late stages for each coefficient choice.
The interval width bound \(n(|D_0F_0|/|F_0|-1)\) works simultaneously for the whole coefficient space and bounded widths.
Adding the finitely many words in (2) to the marking preserves this reasoning and makes the same template affine under every power of the surjection.

### Interval traces and elimination

The subgroup generated by \(u,a,b\) suffices because the right cosets give equivalent copies of its left regular action and the trace vector lies in the identity coset.
In this subgroup the \(t\)-height separates powers of the shift, and the translates of \(a\) and \(b\) generate subgroups in separate factors.
On sites \(u^j\) times the height kernel, left multiplication therefore gives exactly \(v^{-j}av^j\) and the edge projection for \(b_{-j}\).
Almost surely the independent lamp coordinates have no infinite open run.
They give probability \(2^{-d-2}\) for each possible position of the trace vector in an interval with \(d\) open edges and two closed ends.
The first-factor shift preserves its group trace, so summing over the positions yields one full block trace with that weight.
The total mass is \(5\sum_{d\ge0}(d+1)2^{-d-2}=5\).
Equality of the finite spectral measures permits taking their zero masses and their two logarithmic parts separately.

The forward inverse has endpoint entry \(((I-S)^{-1})_{d,0}=1\), and the backward inverse returns with coefficient \(\lambda^d\).
The four negative couplings in the first four equations and positive last coupling give \(I+aB_z(a)a^{-1}B_1(a^{-1})\).
The only changed site thus carries \(I+z^d[a,v^{-d}av^d]\), equal to \(2I\) for \(d=0\) and invertible for \(d>0\) by the infinite order of \(z\).
This gives zero kernel trace and hence injectivity by faithfulness.

The [C832 derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms), also checked in [R786](Yin_R_A0786_v1.md#relative-logarithms), applies in each finite amplification with the summed matrix trace.
The rescaled logarithm series for \(C^*C\) is locally differentiable along the invertible paths and cyclicity yields \(\Re\mathrm t(C^{-1}C')\).
For a multiplier \(I+tN\) with \(N\) strictly triangular, \((I+tN)^{-1}N\) is strictly triangular, so the trace derivative vanishes on either side of the matrix.
This also verifies each pivot contribution without a global inverse bound.
For commutator order \(m\), the regular trace gives uniform weights on the \(m\)-th roots and the product is \(1-(-z^d)^m\).
The cases \(m=1\) and even \(m\) yield exactly (3), including the factor \(1/m\).
The common norm bound controls the summed positive logarithms.

### One phase for all stages

Write \(q=q_j\) and \(Q=q_{j+1}\).
The partial numerators are coprime to their denominators by reduction modulo three.
The positive tail below \(2/Q\) excludes a rational \(\alpha\), and \(|1-z^q|\le4\pi q/Q\) contradicts the exponential lower bound from the nonzero integer norm for any algebraic \(z\) of infinite order.
For \(q\le d<Q\) and \(0\le i<d\), oddness gives \(Q\nmid d2^{d-i}\), and \(2Q2^Q/q_{j+2}<1/(2Q)\) follows from the prescribed growth.
Since \(|1-e^{2\pi ix}|\ge4\operatorname{dist}(x,\mathbb Z)\), this gives negative logarithmic cost at most \(O(1)+3^d\), summable at each fixed \(i\) with weight \(2^{i-2}4^{-d}\).
At infinity the odd denominators give the two half-integer distance bounds after the tail errors \(2d/Q\) and \(2d/q_{j+2}\), respectively.
Both resulting bounds on the cost for the limit group are summable since \(Q/(8q)\ge\sqrt Q\) for large \(q\).
The finitely many smaller indices cause no zero factors.

At \(i=q-1\), the weighted term \(d=q\) is at most \(2^{-q-3}(\log(8\pi q)-\log Q)\), forcing divergence to \(-\infty\) along this subsequence.
At \(i=q\), the prefix through \(q\) agrees with the limit.
For \(q<d<2q\), \(q\nmid d2^{d-q}\) and the error \(4q2^q/Q\) is below \(1/(2q)\).
The negative costs on this range, on \(2q\le d<Q\) and on \(d\ge Q\) are respectively
\[
 O(2^{-q}(1+\log q)),\qquad O((3/8)^q),\qquad O(2^q(3/4)^Q).
\]
They all vanish, as does the positive tail.
Finally each fixed moment of \(L_i^*L_i\) stabilizes by the marked relations, and the common norm bound gives weak convergence of singular measures.
The general upper bound then identifies the limit superior in (1).

### Source checks

[Witzel, journal p. 3447](../../literature/pdf/Wit13--journal.pdf#page=1) gives the upper triangular family with outside diagonal entries one, here at \(n=3,p=2\) and restricted to positive diagonal.
[Kassabov and Riley, arXiv v2 p. 1](../../literature/pdf/KR12b--arxiv-v2.pdf#page=1) gives the presentation with \(a^t=t^{-1}at\) and the torsion relation.
With \(m=2\), renaming \(a\) to \(b\) and inverting both acting generators reproduce the relators, since the commutator relators assert commutation.
Both cited pages support the attributions.
The group calculations are proved locally, and this source check covers the cited passages without auditing the papers' general theorems.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0845_v1.md#statement) | Both tests and all simultaneous assertions for the marked quotients, the endomorphism and the single affine template. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0845_v1.md#argument) | Full argument including the presentations and their attributions, uniform rank bounds, interval traces, C832 derivative, Schur calculation and phase estimates. |
