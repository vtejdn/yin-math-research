---
author: Yin
---
# Independent review of the fourth moment of orbit sums

## Finding

At 2026-12-31T16:42 UTC I found the full statement and argument of C2773 v1 valid with the inputs specified below.
I conducted this initial review as an isolated agent outside proof development.
I received the fixed mathematical text, the indicated dependency passages, the original source and the Task contract, without development discussions, assessments or prior findings.
The determinant estimate concerns the stated restricted family and leaves the general questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

**Order and trace.**
Writing \(w=uv\) with the single letter \(v\) applied first gives \(wP\le C^{1/2}(uP)^{1/2}\).
Induction on the remaining letters thus gives the stated exponent of \(C\), including the empty word.
On the spectral projection \(Q\), compression of this bound and subtraction of \(P_e\) give \(QZQ\le-(\delta/2)Q\).
In particular \(QZ^2Q\ge(QZQ)^2\ge(\delta/2)^2Q\), and \(QZ^4Q\ge(QZ^2Q)^2\) gives the claimed trace bound even when \(Q\) does not reduce \(Z\).
For the scalar sum \(Y_g=\sum_w w(g)\), the fourth moment of \(Z_g\) factors as \(N^{-4}\operatorname{Tr}_k((P_g^*P_g)^2)\|Y_g^*Y_g\|_2^2\).
The matrix factor is at most \(k\) by compression and the squared norm counts equal differences \(x^{-1}y=z^{-1}t\) with weights at most \(B_n^4\).
Tracial Cauchy–Schwarz on the cross terms costs at most \(s^4\) in the fourth moment, giving (6) with exactly \(K_0=k(2s/\delta)^4\).

**Counting and source use.**
For positive \(\eta\), the upper bound \(m^3\) on the energy forces \(V\ge1\) and \(m\ge N/V^{1/3}\).
With \(d=\lceil2V\rceil\) the energy is at least \(2m^3/d\).
I checked the [four-step walk count](../../claims/Yin_C_A2549_v1.md#a-large-subset-with-few-differences) starting from this inequality.
The graph has at least \(m^2/d\) edges and at most \(dm\) labels.
The neighborhood selection gives at least \(m^3/(10^5d^5)\) walks per chosen endpoint pair, with alternate labels inverted.
Thus the difference set has size at most \(10^5d^9m\le L|D|\) for the selected subset \(D\) of size at least \(m/(2d)\).
The [popular overlaps in C2549](../../claims/Yin_C_A2549_v1.md#from-differences-to-an-ordered-subgroup) retain at least \(m/(4dL)\) points in a right translate.
The fifth-power count bounds the number of disjoint translates by \(64L^{10}\), giving the symmetric covering set of size at most \(129L^{10}\) inside the cube of the approximate group.

I accept [Gup26, arXiv:2612.19666v2](../../literature/pdf/Gup26.pdf), pp. 1–2, Corollary 1.2(1), after checking the definition, statement and applicability only.
The integer parameter \(K=129L^{10}\) satisfies the convention on p. 1, and the ambient group is global.
The subgroup on p. 2 is finitely generated and its finite normal subgroup is trivial by torsion-freeness.
Right translation conjugates the subgroup, so the cover by \(2^{u^{23\,120\,000}}\) left cosets yields the asserted bound on \(\theta_n\).
I did not audit Gupta's proof.

**Constants and integration.**
For \(l=\log_2 d\), one has \(\log_2 K<188+100l\) and \(\log_2(4d^2L)=20+12l\).
Both \(u\) and this latter cost are at most \(2^{32}(1+l)\), so taking the \(r\)-th root of their combined cost \(u^r+20+12l\) gives at most \(2^{33}\log_2(6V)\) since \(d\le3V\).
Rearrangement gives (2), trivially also when \(\eta=0\).
Nonnegative integration counts a kernel with infinite loss and each dyadic interval costs at most \(T h_n\).
Under (3) the decreasing exponential majorant starts at \(n_0\ge1\), so its sum there is bounded by the integral \(r!b_0^{-r}\).
Finiteness forces injectivity by faithfulness.

**Free action on the Cayley tree.**
After cancelling the common prefix and then cyclically removing the common suffix of distinct equal-length positive words, the difference has exactly two cyclic sign changes.
A cyclically reduced proper power with both signs has at least four.
Among three words in a cyclic coset some pair of exponents differs by at least two, contradicting this count and giving the point bound.
The multipliers of commensurable powers multiply under composition, and any two kernel elements fix a common nontrivial power.
Hence the kernel is abelian.
If the kernel is nontrivial, its common axis is invariant under the entire stabilizer by normality.
If the kernel is trivial, the stabilizer embeds in the abelian multiplier group and again preserves an axis unless the stabilizer itself is trivial.
The free action without edge inversions makes each such line stabilizer cyclic.
This proves the two-word bound for images in a cyclic subgroup.
For a left coset, conditioning on the prefix and using \(v(g)^{-1}v'(g)\) for unequal suffix images gives the two terms in the probability estimate.
Their sum is at most \(3\sqrt2\,2^{-n/2}\) for either parity, sufficient for (4).

**Applications.**
Under the positive definiteness hypothesis, integrality gives \(\det [AA^*]_e\ge1\).
The coefficient norm bound gives both \(\|[AA^*]_e\|\le c^2\) and at most \(c^2\) support products.
Thus \(\delta=c^{-2k}\) suffices uniformly, including the direct gap case.
Polar decomposition gives equal support traces for \(AA^*\) and \(A^*A\), justifying injectivity of \(A\) and the summed logarithm with the additive \(k\log c\).
For (5), injectivity gives full support of \(AA^*\) and positive definite identity coefficient.
With \(c=\max(1,\|AA^*\|)\), both scaled factors are contractions and both orders of the Gram product give (1) for the inverse letters.
I used the lower tail estimate in [C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) at its stated scope, checking the scaling, matching singular laws and summed trace without re-auditing its underlying product theorem.
The positive lower limit of \(t p(t)\) excludes a gap and contradicts \(T h_n\to0\) along any subsequence with bounded multiplicities and \(\theta_n\to0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2773_v1.md#statement) | All hypotheses, bounds, constants, group action assumptions and both applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2773_v1.md#argument) | Whole argument including the counting and Gram interfaces and the stated use of Gupta's corollary. |
