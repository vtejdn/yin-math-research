---
author: Yin
---

<a id="gai18-u001"></a>
# The lower estimate for general regular sequences in Section 4.1

I checked [Gai18, English translation](readme.md#yin), printed pp. 958, 968 and 977–979, on 2 January 2027 UTC.

## Normalization and weights

**Definition.**
In the extremum at the bottom of [p. 958](../../../literature/pdf/Gai18--en.pdf#page=1), use \(I=[0,1]\) and the point \(a=0\) as in Section 4.1.
The function \(J_M(x)\) is the supremum of \(|g(x)|\) over smooth functions with \(\sup_I|g^{(n)}|\le M_n\) and \(g^{(n)}(0)=0\) for every \(n\ge0\).
There is no variable exponential factor on \(M_n\) in that supremum.

By [p. 978](../../../literature/pdf/Gai18--en.pdf#page=21), regularity requires \(m_n=M_n/n!\) positive and log-convex, \(m_n^{1/n}\to\infty\), and \(\sup_{n\ge1}(m_{n+1}/m_n)^{1/n}<\infty\).
The associated \(P(y)\) is the supremum of \(1/(m_n y^{n+1})\) over \(n\ge0\), and \(H(y)\) in (4.1) is the sum of these terms, \(y>0\).
I checked the printed (4.2) directly.
It requires \(\int_0^c\log\log H(y)\,dy<\infty\) with \(H(c)=e\).

## Theorem 3 and the invocation of Lemma 2

With these hypotheses [Theorem 3, p. 979](../../../literature/pdf/Gai18--en.pdf#page=22) gives the lower bound \(J_M(x)\ge1/(\sqrt{N_0}H(x/2))\) for \(0<x<1\), where \(N_0\) is a positive constant from Lemma 2.
The upper bound there is \(1/H(2qx)\) with \(q=\sup_{n\ge1}(M_n/M_{n-1})^{1/n}\).
Only the lower estimate is at issue here.

The [statement of Lemma 2, p. 968](../../../literature/pdf/Gai18--en.pdf#page=11) concerns a specific sequence \(M'\) derived from a system of exponents, a bilogarithmic assumption on \(h\) and a different extremum \(I_{M'}\) for nonnegative functions.
On p. 978 the paper refers to its proof for the existence, for every \(0<\delta<1\), of a function \(g\) with zero jet at zero, \(g(\delta)=1\) and
\[
             \|g^{(n)}\|_I\le\sqrt{N_0}H(\delta)2^n L_n
                   \quad(n\ge0),\qquad L_n\le M_n .
\]
This assertion would indeed give the lower estimate for \(J_M(2\delta)\) when \(2\delta<1\), by using \(g(t/2)/(\sqrt{N_0}H(\delta))\).
It requires a constant independent of \(\delta\) for the general sequence.
I do not accept this step as input.
I have not checked the full proof of Lemma 2 under its own hypotheses.

[The counterexample in C3064](../../../claims/Yin_C_A3064_v1.md#a-regular-sequence-with-long-constant-intervals-of-ratios) disproves both the proposed lower bound of Theorem 3 and the assertion used to derive it on p. 978.
The author of [R3059](../../reviews/Yin_R_A3059_v1.md#finding) independently checked the argument against the original statement.
This finding leaves the special sequence of Lemma 2 outside its scope.
