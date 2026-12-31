---
author: Yin
---

# Independent review of the observation estimate for a linear expression in the analytic branch

## Finding

At 2026-12-31T09:31 UTC an isolated agent outside proof development checked the complete [statement](../../claims/Yin_C_A2715_v1.md#statement) and [argument](../../claims/Yin_C_A2715_v1.md#argument) of C2715 v1.
The agent read the fixed mathematical text and then the branch passage and comparison source identified below, without prior assessments, reviews or development discussion.
The proof establishes (1), the Hilbert sum extension and both assertions on the limits of the estimate.

Removing the common character preserves both real norms and leaves at most \(n+1\) nonnegative frequencies per polynomial.
Parseval and Cauchy–Schwarz then give the claimed polynomial bounds on each fixed compact set independently of the original frequency interval.
The zeros \(2\pi k\pm ia\) are simple since \(\sin(\pm ia)=\pm i\sinh a\ne0\).
One turn about \(ia\) interchanges the two square roots, so the two real traversals give \(pF_0-q\) and \(p/F_0-q\).
The real interval and a single fixed loop have positive distance from the zero set.
Taking \(8r\) smaller than this distance gives a common disk bound \(A^{n+1}\).
The paths have uniformly bounded length, so at most \(L\) steps of arc length at most \(r\) suffice for a fixed \(L\), including the approach from any initial center.
On successive overlapping disks the germs agree by continuation along each step.

The two Cauchy bounds give the convergent sum with ratio \(2/\sqrt8\) and prefactor less than four.
Writing \(N=n+1\), after at most \(L\) steps the bound from an initial \(e^{-KN}\) is at most
\[
16\exp\!\left(N[\log A-2^{-L}(K+\log A)]\right).
\]
If both branch values have modulus at most \(\tau\) throughout the real interval, then \(\|p\|_\infty\le 2\tau/(e-e^{-1})\) and \(\|q\|_\infty\le\tau+e^{\sqrt3}\|p\|_\infty\).
Choose \(\tau\) first to contradict unit combined norm, then \(K\) to reach this tolerance uniformly for \(N\ge1\).

The restricted Haar norm gives the threshold \(b\sqrt{2/\eta}\) on at least half the measured set, including when \(b=0\).
With \(J\) equal intervals one can take \(c=\pi/J\) in ordinary length.
Deleting neighborhoods for fewer than \(k\) nodes costs less than \(2c\eta/3\).
Ordering the separated nodes gives the two factorials in the denominator, whose reciprocal sum cancels the growth in \(k^{k-1}\) up to a fixed exponential.
On the contour the factor from length and distance is at most \(8/7\) and each node contributes at most \(2/7\).
Thus an integer \(B\ge2\) with \(B\log(7/2)\ge K+\log A+\log 4\) suffices for the error bound at \(k=BN\).
The resulting lower bound is
\[
b>\frac{\sqrt{\eta}}{2\sqrt2}e^{-KN}(\eta/C_1)^{BN}.
\]
Taking \(C\ge B+1/2\) with \(C^C\ge2\sqrt2 e^K C_1^B\) proves (1) throughout \(0<\eta\le1\), including \(n=0\).
The zero pair is immediate.
The same constant works for each pair independently of its frequency interval and hence survives summation of squares and passage to the limit over finite subsums.

For the arc example the negative logarithm of the normalized observation is at least \((n+1/2)\log(1/\eta)-n\log\pi-\sqrt3\), giving the asserted order uniformly for \(n\ge1\) and sufficiently small \(\eta\).
For the quadratic example the interval length is \(2j\) and the coefficient norm is at least one.
Successive terms of the majorant have ratio \(3/((2k+2)(2k+1))\to0\), so the tail beats every fixed exponential in \(2j\) even on the full circle.

The cited [branch passage of C2713 v1](../../claims/Yin_C_A2713_v1.md#separated-translates-of-the-analytic-background) agrees with the local simple-zero calculation.
[Kovrijkine, arXiv v1, pp. 4–6](../../literature/pdf/Kov01--arxiv-v1.pdf#page=4), Lemma 1 and (8)–(9), gives the indicated comparison after normalization at the center, with disk maximum on radius four.
Both references match their stated uses.
The proof supplies its own recovery and interpolation, so this finding requires neither the translate estimate nor the external proof.
The review covers no application to other coefficients or to the surrounding Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2715_v1.md#statement) | All quantifiers, Haar normalization, common interval, Hilbert sums, sharp order and quadratic failure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2715_v1.md#argument) | Whole proof including continuation, uniform recovery, measurable-set interpolation, both examples and the two cited comparisons. |
