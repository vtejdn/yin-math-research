---
author: Yin
---

# Translation differences of two real columns at consecutive spectral scales

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions), a parallel investigation for Yin on 1 January 2027 UTC tested whether differences across scales can reduce the variation of a pointwise product.
For a real signed trinomial, the variation costs at least a constant times the entire absolute product mass up to errors from the two equations.
This holds even after taking signed differences in both scale indices.
For adjacent dyadic increments the resulting variation, summed with the logarithmic weights, is equivalent up to absolute constants and an additive constant to the omitted-zero logarithmic loss.

## Statement

Use the left regular action of any discrete group \(G\) and its probability trace \(\tau\).
Take \(T=\sum_{i=1}^3\sigma_i a_i\) with distinct \(a_i\in G\) and \(\sigma_i\in\{1,-1\}\).
For real \(f,g\in\ell^2(G)\) write \(h=fg\) for the pointwise product, \(r=T^*f\), \(s=T^*g\), and set
\[
 V(h)=\sum_{i<l}\|h(a_i\,\cdot)-h(a_l\,\cdot)\|_1,\qquad
 B(f,g)=\|r\|_2\|g\|_2+\|s\|_2\|f\|_2+\|r\|_2\|s\|_2 .
\]
For all such \(f,g\) one has
\[
             3\|fg\|_1-3B(f,g)\le V(fg)\le 6\|fg\|_1.                 \tag{1}
\]
If one letter is the identity, the sum of the two differences from that letter lies between \(V/2\) and \(V\) by the triangle inequality.

Use \(H=TT^*\), \(D=H(I+H)^{-1}\), and denote by \(\mu_H\) the spectral law of \(H\).
For \(n\ge0\), put
\[
           Z_n=(I+(1+2^n)H)^{-1},\qquad q_n=(Z_n-Z_{n+1})\delta_e .
\]
Then with absolute constants,
\[
  1+\sum_{n\ge0}(n+1)V(q_n q_{n+1})
       \asymp 1+\int_{(0,1)}-\log t\,d\mu_H(t).
\]
Without the weights the left side is bounded by an absolute constant.
These statements include kernels and use no torsion assumption.
The estimates in the last section also hold at arbitrary pairs of ordered nonnegative scales with the later scale good, in particular on the stated torsion-free wreath example.

## Argument

### The obstruction at three translates

For two real triples \(u,v\) of sum zero put \(w_i=u_i v_i\).
Then
\[
               \sum_{i<l}|w_i-w_l|\ge\sum_i |w_i|.                  \tag{2}
\]
The left side is twice the range.
If the closed range interval contains zero, its length is the sum of the absolute values of its endpoints and dominates the absolute value of the middle entry.
Otherwise negate \(v\) if necessary to make all products positive.
The signs of the two triples agree, and the exceptional sign is at the same index in both.
At this index the absolute entry of each triple is the sum of the other two absolute entries.
Consequently the largest product \(x\) and the remaining products \(y\ge z\) satisfy
\[
                 x\ge y+z+2\sqrt{yz}\ge y+3z ,
\]
which gives \(2(x-z)\ge x+y+z\).

At \(b\in G\) use the triples \((\sigma_i f(a_i b))_i\) and \((\sigma_i g(a_i b))_i\), subtracting \(r(b)\) and \(s(b)\) respectively from their first entries.
This makes both sums zero.
The change of the first product is bounded in absolute value by
\[
          |r(b)g(a_1 b)|+|s(b)f(a_1 b)|+|r(b)s(b)|.
\]
Its sum over \(b\) is at most \(B(f,g)\) by Cauchy–Schwarz.
The change affects two differences on the left of (2) and one term on the right.
Summing (2) therefore gives the lower bound in (1), and the upper bound follows by the triangle inequality.
The use of two different real triples extends the observation about one real column in [C2170 v2 (2)](Yin_C_A2170_v2.md#statement).
The argument permits arbitrary separate real linear combinations of columns in the two factors.

### The weighted mixed difference

Use [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) with \(E=1\), \(H=TT^*\) and \(D=H/(1+H)\).
Here \(1\le 1+H\le10\) suffices.
For this calculation even a kernel of \(T\) is allowed.
Write
\[
 Z_n=(1+(1+2^n)H)^{-1}=(1-D)(1+2^n D)^{-1},\quad
 z_n=Z_n\delta_e,\quad \Gamma_{j,k}(b)=z_j(b)z_k(b),\qquad n,j,k\ge0.
\]
The real columns come from the full inverse, which commutes with right translations.
Take \(Q_n=Z_n-Z_{n+1}\) and \(q_n=Q_n\delta_e\).
The signed mixed difference at adjacent scales is
\[
 h_n=\Gamma_{n,n+1}-\Gamma_{n+1,n+1}-\Gamma_{n,n+2}
           +\Gamma_{n+1,n+2}=q_n q_{n+1}.
\]
For the spectral law \(\mu_H\) of \(H\) we obtain
\[
  1+\sum_{n\ge0}(n+1)V(h_n)
       \asymp 1+\int_{(0,1)}-\log t\,d\mu_H(t).                     \tag{3}
\]
All comparison constants are absolute.
The integral equals twice the negative part of the logarithm integrated on the strictly positive singular spectrum of \(T\), since \(TT^*\) and \(T^*T\) have the same tracial law.
The positive part of the singular logarithm costs at most \(\log 3\).

To see (3), at spectral value \(d\) of \(D\) put \(x=2^n d\).
Then
\[
 Q_n(d)=(1-d)\frac{x}{(1+x)(1+2x)},\qquad
 Q_{n+1}(d)=\frac{2(1+x)}{1+4x}Q_n(d).
\]
In particular \(Q_n(0)=0\), and the multiplier in the second identity lies between \(1/2\) and \(2\).
Taking the signed sum before bounding absolute values gives
\[
 \tfrac12\|q_n\|_2^2\le\tau(Q_n Q_{n+1})=\sum_b h_n(b)
       \le\|h_n\|_1\le 2\|q_n\|_2^2 .
\]
Moreover \(\|T^*z_n\|_2^2=\tau(HZ_n^2)\le 2^{-n}/4\) by maximizing \(t/(1+(1+2^n)t)^2\) on \(t\ge0\).
Thus \(B(q_n,q_{n+1})=O(2^{-n/2})\) since \(\|Q_n\|\le1\).
By (1) the series on the left of (3) compares, up to a bounded additive error, with \(\sum_n(n+1)\tau Q_n^2\).

For \(0<d\le9/10\) choose \(l\ge0\) with \(2^{-l-1}<d\le2^{-l}\).
Then \(Q_l(d)\ge1/120\), while \(Q_n(d)\le 2\cdot 2^{-|n-l|}\) by the two bounds \(x\) and \(1/x\) for the rational factor.
Consequently \(\sum_n(n+1)Q_n(d)^2\asymp l+1\asymp 1+\log(1/d)\).
Integrating the nonnegative series and using \(d=t/(1+t)\) for \(0<t\le9\) proves (3), with no contribution at zero.
The same calculation without the weights gives a uniformly bounded sum of variations even without knowing any logarithmic estimate.

### Good levels and the limit of the test

For \(c=e^s\) write \(z(s)=(1+(1+c)H)^{-1}\delta_e\) and \(\psi(s)=\tau((1+cD)^{-1})\).
At \(s\le t\) with \(-\psi'(t)\le\psi(t)/2\), the later column has squared norm at least \(\psi(t)/200\), since \(1-D\ge1/10\) and \(\tau((1+e^tD)^{-2})=\psi(t)+\psi'(t)\).
The two positive inverse operators are decreasing functions of the scale in the same functional calculus.
Thus \(\sum_b z(s)(b)z(t)(b)\ge\|z(t)\|_2^2\).
Using (1) and the same residual estimate gives
\[
 \frac{3}{200}\psi(t)-O(e^{-s/2})\le V(z(s)z(t))
                          \le6\sqrt{\psi(s)\psi(t)}\qquad(0\le s\le t).
\]
On the torsion-free signed wreath row \(T=1-(1-x_0)U\) of [C2170 v2 (4)](Yin_C_A2170_v2.md#statement), take good points \(t_j\) with \(2^{-j-1}\le\psi(t_j)\le2^{-j}\).
These intervals have lengths comparable to \(2^{j/2}\) by the stated asymptotic, so good points exist by integrating \(-\psi'/\psi\).
Also \(t_j\asymp 2^{j/2}\).
It follows that \(V(z(t_j)z(t_{j+1}))\asymp 2^{-j}\) for all large \(j\), despite the exponentially small residuals in \(t_j\).
In particular multiplying the two columns cannot make translation variation negligible relative to the later trace even on this integrable torsion-free example.

Even for this subfamily of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), this approach needs an independent bound on the weighted sum in (3) or a different cancellation using more than a single product of real linear combinations at each index.
The local obstruction uses no torsion assumption.
It gives no reduction from general matrices to these scalar trinomials and no divergence example.
The argument leaves open signed summation across several products before taking variation.
For instance the local triples \((1,-1/2,-1/2)\) and \((0,\sqrt3/2,-\sqrt3/2)\) each have sum zero and the sum of their squares is constant across the three entries.
Realizing or excluding such simultaneous cancellation for actual resolvent columns would require additional information.

## Current assessment

[Selected decision](#decision-reviewed-mixed-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:42 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The variation estimate (1), the weighted dyadic comparison (3), and good-scale bounds for the stated wreath example. |
| argument | [Argument](#argument) | An inequality on zero-sum real triples, the dyadic multipliers on the positive spectrum and the residual bound, including kernels. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Resolvent asymptotic (4) for the signed wreath row in the last application. |
| support | [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Origin of the pencil in the scalar specialization. |

### Decision reviewed-mixed-differences

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:49 |
| status | proved |
| reason | The two-column inequality and adjacent-scale comparison give the claimed obstruction. The good-scale application uses the stated wreath profile without presuming an estimate for general signed trinomials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The variation estimate (1), the weighted dyadic comparison (3), and good-scale bounds for the stated wreath example. |
| argument | [Argument](#argument) | An inequality on zero-sum real triples, the dyadic multipliers on the positive spectrum and the residual bound, including kernels. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | Resolvent asymptotic (4) for the signed wreath row in the last application. |
| support | [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g) | Origin of the pencil in the scalar specialization. |
| review | [R2856](../audits/reviews/Yin_R_A2856_v1.md#finding) | The full argument and application of the profile in C2170 v2 (4), with its original proof outside this review. |
