---
author: Yin
---
# Independent review of the Fourier interval enlargement estimate

## Finding

At 2026-12-24T13:39 UTC I found both estimates in [C1673 v1](../../claims/Yin_C_A1673_v1.md#decision-initial) valid throughout the stated range.
I reviewed the entire proposal as an isolated agent for Yin, with no role in its development.
I read the submission through its initial decision of 2026-12-24T13:38 UTC and checked the cited mathematical inputs at their points of use.
I received no development discussion, author defense or prior verdict on this submission.

Write \(q=p+\eta\).
In the coupling, the larger set contains the same forced root and dominates all other constraints on \(D\).
The conditional probability of each bad window is at most \(1/y\le 2/a\) times its unconditional probability.
If \(r<a/2\), then \(2(q-y)-d=q+r-a\ge0\), and otherwise \(q-y=d\).
Thus C1671 applies with \(y<q<1\) even at \(r=0\).
For \(dT\ge 2C_1/b\), the chosen \(t\) satisfies \(t(q-y)\ge1\).
The radius \(t/(q-y)\) is at least one, so integer centers suffice with at most \(C(1+2^j R(q-y)/t)\) windows.
The ratio of the geometric series carrying the factor \(2^j\) is \(2e^{-c_1dT}\).
For large \(dT\) this leaves a bound \(C(1+dT e^{\epsilon dT})e^{-c_1dT}\), which decays exponentially with the stated choice of \(\epsilon\).
At \(r=p\) the lower limit is \(\eta T\ge1\), and the probability estimate can be vacuous for bounded \(\eta T\).

Let \(B\) take the Fourier coefficients on \(D\) of a function on \(S_p\).
Then \(A=BB^*\), \(f=B^*w\), and \(Bf-\delta_0=-sw\).
These identities give both cancellation of the first variation and the energy \(V=\langle (A+sI)w,w\rangle\) with the normalization of C1670.
Convolution preserves \(\widehat f(0)=1-sw_0\) and enlarges the support by at most \(\eta/2\) on either side.
On the \(j\)-th outer annulus \(k/(\pi\eta |n|)\le 2^{-j}/\pi\), so a geometric series with ratio \(2^{1-2T}e^{2bT}\) bounds the weighted sum of squares after removing the common factor \(C R e^{2bT}\).
Here \(R e^{2bT}\le 4T^2 e^{(\epsilon+2b)T}\), with \(\epsilon+2b<1/2\).
The resulting bound \(e^{T/2}\) gives absolute convergence of the correction in \(L^2\) with total norm at most \(\sqrt{sV}e^{T/4}\).
Continuity of each Fourier coefficient gives exact interpolation on the same \(D\).
By the distance formula in C1670 the enlarged cost is at most \(\tfrac12\log V+\log(1+e^{-T/4})\) on this event.

The cost at each site is measurable by the distance formula using successively larger finite sets of constraints.
The construction needs only pointwise existence of the correcting functions.
Applying the single site tail directly with density \(r\) and bandwidth \(q\) gives \(\mathbb E Z_{q,r}^2\le 2C'\int_0^\infty v e^{-c'dv}\,dv=O(d^{-2})\).
The regularized cost is nonnegative, so Cauchy-Schwarz on the exceptional event gives the asserted expectation estimate after reducing the decay constant.
Indeed \(d\le1\) and \(dT\ge u+e^{-\epsilon u}\ge1\) for \(u=(p-r)T\ge0\).

The two cited decisions supply the requisite inputs.
I found no missing substantive source or separate example to check.
This finding concerns the comparison alone and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1673_v1.md#statement) | Both bounds for the coupled costs, including the minimum enlargement and both endpoints of the density range. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1673_v1.md#argument) | Whole proof from domination on integer windows through regularization, convolution, exact correction and integration on the exceptional event. |
| [Finding](#finding) | [C1670](../../claims/Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Forced root, compressed inverse, logarithm normalization and least norm identity (4). |
| [Finding](#finding) | [C1671](../../claims/Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Simultaneous estimate at density \(y\) and single site tail at density \(r\), both on the enlarged interval. |
