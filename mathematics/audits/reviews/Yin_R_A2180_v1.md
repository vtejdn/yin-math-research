---
author: Yin
---

# Both signs of the one-sided test and the sharp cycle bound

## Finding

At 2026-12-29T01:08 UTC an isolated agent for Yin independently checked the whole statement and argument of [C2215 v1 as submitted](../../claims/Yin_C_A2215_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its necessary inputs without development discussion, author defenses or prior verdicts on the proposal.
The argument establishes the stated conclusions at the declared interfaces.

### The columns and the characters

Equality of laws and faithfulness give \(T\ne0\) and injectivity of \(1-T\), as required in C2173.
Its tail bound applies at \(x=e^{-t}\).
The first test bounds the unweighted mass by \(e^{-2t}R\), and the second permits dropping the factor \(F(t)\le1\).
In particular (1) has the claimed direction in both cases.

The trace loss in the meet is at most \(F(3t/2)\) for either sign.
On the retained spectral complement of \(T\), the bound \((1-sT)^2\le 2e^{3t/2}A\) survives compression by \(r\).
Only \(p(t)\) must lie over \(H\) for the left coset pieces to be orthogonal after right multiplication by \(p(t)\).
Passing from \(p(t)\) to its subprojection \(r\) decreases each squared norm, and \(A^2\le A\) bounds their sum for each subgroup.
Thus finitely many subgroups preserve the estimate, with no commutation assumption on \(r\).
The squared singular-value threshold costs \(e^{t/4}\), leaving the exponentially small error in (5) for both signs.
Injectivity gives \(F(\infty)=0\), so an eventual bound \(\delta/t\) for the common difference in (5) would give \(F(t)\le3\delta/t\).
Taking \(3\delta<c\) yields arbitrarily large common scales.
On disjoint half-intervals ending at those scales the minimum tail has divergent integral.
Both columns have finitely many bounded blocks and an injective first block, so both logarithmic integrals equal \(-\infty\).
The Grams double the logarithmic integrals, and positive denominator clearing and the change to summed trace preserve divergence at width \(k\).

The HS07 ring property puts \(DV_s\) in the logarithmic ring, whereas the positive logarithm of \(|B_s|^{-1}\) has infinite trace.
This rules out a left inverse row even with the appended blocks.
Propriety makes the scalar residue unique and nonzero on units.
The product and inverse formulas use only left multiplication of ideal elements, also when applied to adjoints in reverse order.
They give both characters on the indicated inverse-closed algebra with the stated kernel inclusions.
For a locally indicable subgroup, C513 with complex coefficients gives a division ring contained in the logarithmic ring, hence membership there also for inverses of nonzero elements.
The regular action on right cosets preserves these laws and inverses in the ambient group.
Consequently no nonzero translate of such an element belongs to the ideal, and subtracting the character value leaves zero on the intersection.
For a finite sum on a left translate, \(Z^*Z\) lies in the subgroup ring, giving equal squared character moduli.
Conjugation handles right translates, and the difference of the squared moduli for \(T-aU\) is \(-4\operatorname{Re}a\).

### Cycles and sharpness

The logarithmic losses after division by \(2^{i+1}\) sum to at most \((d+6)(\log(1+t)+\log 2)\), giving the asserted uniform growth bounds.
The complement of \(Q_{i+1}\) costs at most \(e^{t_{i+1}}\) in squared norm in (6), leaving \(C(1+t_i)^{-6}\).
Nesting at each residue and orthogonality at residue zero annihilate every later negative cut on \(r\).
Splitting \(r\) with \(P_i^+\) and its complement therefore gives the stated triangle inequality.
Since \(\|P_i^+r\|_2^2\le F(t_i)\to0\), summing the norm errors gives \(\tau(r)=O(t^{-6})\).
The meet charges each other residue once, so (7) telescopes for \(m=2\) and contradicts the shared lower bound even with distinct forward and reverse losses.

For \(m\ge3\) the sum of powers increases from below one at \(\theta=1/2\) to above one at \(\theta=1\).
The weights give exactly
\[
 D_{i+1}-\theta D_i
 =\theta\left(\sum_{j=1}^{m-1}F(t_{i+j})-F(t_i)\right).
\]
The normalized error sum is \(O(t^{-6})\) since \(2^{-6}/\theta<1\), less than \(D_0/2\) for large \(t\).
For \(t_n\le x\le t_{n+1}\), \(F(x)\ge c'\theta^{n+1}\) and \(x\ge2^{n-1}t\), which gives the lower bound throughout the tail.
The quadratic for \(m=3\) gives the displayed exponent, and a trace-preserving periodic automorphism transports the hypotheses to every edge.

In the example, the last depth density cancels the sum of the others on its support because \(\sum_{i=0}^{m-2}2^{i\beta}=2^{(m-1)\beta}\).
The remaining measure is positive of mass \(m-2\).
The negative marginal is \((\mu_{m-1}+\lambda)/(2m-2)\), exactly the positive marginal.
The depths are finite almost surely and have an unbounded positive tail of the asserted order, so there is no endpoint atom and the norm is one.
The successor depth \(2v+\log 2\) after each positive entry gives the pointwise inequality, automatic after a negative entry.
It bounds the weighted integral by one and the interval test by \(x^2F(x)\) in C2173 notation.

### Sources and limits

The cited fixed Claims and the HS07 source record cover the substantive inputs used here.
I found no missing source at these interfaces.
This check accepts those inputs at their recorded scope and does not re-audit their full proofs or the original literature.
It establishes neither a group-ring realization of the probability example nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2215_v1.md#statement) | Both signs, finite coset additions, characters, scalar restrictions, reversal and sharp cycle bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2215_v1.md#argument) | Whole proof including the noncommuting projection estimates, ideals, recurrence and probability construction. |
| [Finding](#finding) | [C2173](../../claims/Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | Both endpoint tests, the lower tail and the test conditions for sharpness. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring, finite matrix closure and inverse logarithms. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Scalar complex division closure and logarithmic units on locally indicable subgroups. |
