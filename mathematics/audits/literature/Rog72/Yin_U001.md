---
author: Yin
---
# Which beta parameters occur in the two-sided exit probability

<a id="rog72-u001"></a>
## Checking the simplification in Lemma 3

For the reflection calculation in A0006 I checked the Russian [1972 journal original](readme.md#unaudited-discovery-overview) on 22 December 2026 UTC.
The discrepancy between (13) and (14) is a known misprint.
I first saw the mismatch in [Kyp06](../Kyp06/Yin_U001.md#kyp06-u001), checked the Russian original and then found the explicit correction by [Kyprianou and Watson, arXiv v1, p. 8](../../../literature/pdf/KW14--arxiv-v1.pdf#page=8).
The verification below concerns the displays themselves and does not rely on an attribution from memory.

Write \(v=\alpha q,\ u=\alpha(1-q)\) with \(q\) the positivity parameter of [p. 342](../../../literature/pdf/Rog72.pdf#page=1).
Take \(0<u,v<1,\ 0<x<1\).
In [formula (13) and Lemma 3, p. 346](../../../literature/pdf/Rog72.pdf#page=5), the upper-exit expression at infinity is
\[
  f_1(x,\infty)
    =\frac{\sin\pi v}{\pi}(1-x)^v x^u
          \int_0^\infty \frac{t^{-v}(1+t)^{-u}}{1+t-x}\,dt
    = I_x(u,v),
\]
where \(I_x(u,v)=B(u,v)^{-1}\int_0^x z^{u-1}(1-z)^{v-1}\,dz\).
The right side of (14) prints \(I_x(v,u)\).
For unequal parameters even the order at zero differs, since the integral multiplying \(x^u(1-x)^v\) has a finite strictly positive limit there.

For a direct verification, substitution \(s=(1+t)^{-1}\) turns the last integral into
\[
        A(x)=\sum_{k\ge0} A_k x^k,\qquad A_k=B(u+v+k,1-v).
\]
Indeed the integrand in \(s\) is \(s^{u+v-1}(1-s)^{-v}/(1-xs)\).
Integration by parts gives \((u+k)A_k=(u+v+k-1)A_{k-1}\) for \(k\ge1\).
Consequently
\[
          \frac{d}{dx}\big(x^u(1-x)^v A(x)\big)
                   =u A_0\,x^{u-1}(1-x)^{v-1}.
\]
The original \(f_1\) vanishes at zero and tends to one at one.
For the latter substitute \(t=(1-x)y\) and use dominated convergence and
\(\int_0^\infty y^{-v}/(1+y)\,dy=\pi/\sin\pi v\), for example by the [slit annulus calculation in F0261 v2](../../../claims/Yin_C_F0261_v2.md#a-positive-scale-average-of-the-signed-resolvent-test).
This normalizes the derivative and proves the identity.
By reflection [formula (16) on p. 347](../../../literature/pdf/Rog72.pdf#page=6) likewise needs \(I_{1-x}(v,u)\).
The corrected values sum to one.
The statement in Theorem 1(1) using the integrals (13) can keep those integrals.

### The spectral endpoint

For \(\alpha>1,\ v=1\), Theorem 1(4) on p. 347 gives the upper atom \(r(x,\infty)=x^{\alpha-1}\).
The definition of \(r(x,y)\) on [p. 343](../../../literature/pdf/Rog72.pdf#page=2) includes the upper endpoint and \(\Phi_1(y)=1\) for \(y\ge0\) on p. 342.
In the [proof on p. 348](../../../literature/pdf/Rog72.pdf#page=7), the display following the limit \(x^{\alpha-1}\) then prints \(y^{\alpha-1}\Phi_1(y)\) for \(r(x,y)\).
Its first factor must be \(x^{\alpha-1}\) as in the statement.
The printed expression would exceed one for \(y>1\).
I did not recheck the full integral-equation argument or the English translation.
