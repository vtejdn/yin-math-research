---
author: Yin
---

# An exact series of local squared norms for the omitted-zero determinant

The logarithmic determinant is a finite polynomial trace minus a series of squared norms of single polynomial matrices.
Every summand is local and vanishes on the kernel.
The weights after grouping have a simple dependence on the odd part of the index.
For an integral word matrix each norm is obtained by group-ring arithmetic on a finite ball.
The same series tests divergence and uniform lower bounds without requiring any rank information.

I derived the identity on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses the [Fejér polynomial in C56](Yin_C_A0056_v1.md#argument).
For decreasing moment tests with a geometric rather than trigonometric expansion see [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).

## Statement

Take a rectangular bounded matrix \(A\) in a finite tracial von Neumann algebra, with trace \(\mathrm t\) summed on matrix diagonals.
Use any \(M\ge\max(1,\|A\|)\), write \(B=A/M,\ X=B^*B\), and set
\[
  K_m(\sin^2 u)=\frac{\sin^2(mu)}{m^2\sin^2 u},
       \quad K_m(0)=1,\qquad
  D_m=m B K_m(X),\qquad e_m=\|D_m\|_2^2=\mathrm t(D_m^*D_m)
\]
for integers \(m\ge1\).
Here \(0\le u\le\pi/2\) and \(K_m\) is a rational polynomial of degree \(m-1\).
For \(m\ge2\) let
\[
          c_m=\frac{m}{m^2-1},\qquad
          \lambda=\log M+\frac34-\log2 .
\]
Choose the smallest \(d\ge2\) with \(\sum_{m=2}^d c_m\ge\lambda\).
Set \(a_m=c_m\) for \(2\le m<d\), put \(a_d=\lambda-\sum_{m=2}^{d-1} c_m\), and take \(a_m=0\) for \(m>d\).
Thus \(0\le a_m\le c_m\), and \(d=O(M)\).
Set
\[
              w_n=\sum_{\substack{m\ge2,\ j\ge0\\2^j m=n}}(c_m-a_m).
\]

With \(r\) the trace rank, the exact formulas are
\[
 \begin{split}
        r(A)&=\sum_{j\ge0}e_{2^j},\\
        \mathcal P(A)&=\sum_{m=2}^d a_m\,\mathrm t(I-K_m(X))
                                      -\sum_{n\ge d} w_n e_n .             \tag{1}
 \end{split}
\]
The logarithm omits zero and the second sum in the last line may diverge to \(+\infty\).
For \(n\ge 2d\), if \(o(n)\) denotes the largest odd divisor of \(n\), then
\[
          \frac1{2\max(d,o(n))}\le w_n\le \frac3{\max(d,o(n))}.            \tag{2}
\]
In particular finiteness of the logarithm is equivalent to
\[
                          \sum_{n\ge1}\frac{e_n}{o(n)}<\infty .           \tag{3}
\]
For any family with bounded input trace and common \(M\), a uniform lower bound on \(\mathcal P\) is equivalent to a common upper bound on the finite partial sums in (3).

Truncating the last sum in (1) at \(n=N\ge d\) gives decreasing upper bounds.
If \(b_B(t)=\mu_{|B|}((0,t])\le H t^\alpha\) on \(0<t\le1\), \(0<\alpha<2\), their error is at most
\[
                        C_\alpha H N^{-\alpha}(1+\log N).                \tag{4}
\]
Conversely \(e_n=O(n^{-\alpha})\) just on the indices \(n=2^j\) suffices for \(b_B(t)=O(t^\alpha)\) for any \(\alpha>0\).

For an integral word matrix \(A\) of word length at most \(s\) and an integral common bound \(M\), every \(e_n\) is a rational sum of squares of coefficients.
Truncation at \(N\ge d\) needs only relation answers on words of length at most \((4N-2)s\).
For \(0<\alpha<2\) the moment order of (4) is optimal for general singular laws with this power bound and unknown kernel.

## Argument

### A scalar identity

As in [C56](Yin_C_A0056_v1.md#argument), \(K_m\) is the square modulus of the average of \(e^{2ilu}\) for \(0\le l<m\).
The cosine recurrence in \(\cos(2u)=1-2\sin^2 u\) proves the polynomial assertion.
It also gives \(0\le K_m(x)\le\min(1,(m^2 x)^{-1})\) for \(x>0\).
For \(0<u\le\pi/2\) we claim
\[
      -\log\sin u+\frac34-\log2
                  =\sum_{m=2}^\infty c_m K_m(\sin^2 u).                 \tag{5}
\]
Indeed
\[
             -\log(2\sin u)=\sum_{l\ge1}\frac{\cos(2lu)}{l}.
\]
For a direct proof insert a factor \(r^l,\ 0<r<1\), and take real parts of the logarithm series.
The partial sums of \(e^{2ilu}\) are bounded for fixed \(u\) here.
Summation by parts therefore bounds the tails uniformly as \(r\uparrow1\) since \(r^l/l\) decreases to zero.

Multiply this series plus \(3/4\) by \(\sin^2 u=(1-\cos(2u))/2\).
The constant is \(3/8-1/4=1/8\), the first cosine coefficient is \(1/2-1/8-3/8=0\), and those at \(m\ge2\) are
\[
             \frac1{2m}-\frac1{4(m-1)}-\frac1{4(m+1)}
                                    =-\frac1{2m(m^2-1)} .
\]
This computation can be made on partial sums, whose last two coefficients contribute \(O(1/l)\) at truncation \(l\).
Since \(\sum_{m\ge2}1/(m(m^2-1))=1/4\) by telescoping, the result is
\(\sum_{m\ge2}\sin^2(mu)/(m(m^2-1))\).
Division proves (5).

### Telescoping into squares

Doubling the angle gives
\[
           K_m(x)-K_{2m}(x)=m^2 x K_m(x)^2 .
\]
It follows from bounded convergence that
\[
           \mathrm t(K_m(X)-\pi_{\ker B})=\sum_{j\ge0}e_{2^j m}.
\]
Taking \(m=1\) gives the rank formula.
Integrating (5) over the positive singular values of \(B\) by nonnegativity yields
\[
      \mathcal P(A)=\lambda r(A)
                     -\sum_{m\ge2} c_m\,\mathrm t(K_m(X)-\pi_{\ker B}).
\]
Here \(3/4>\log2\), for instance by the strict trapezoid bound on the integral of \(1/t\) from one to two.
Since \(c_m\ge1/m\), the sum through \(d\) is at least \(\log((d+1)/2)\), giving the asserted size bound on the least \(d\).
Write \(\lambda=\sum a_m\).
Pair the term \(a_m r(A)\) with the matching part of its summand, obtaining \(a_m\mathrm t(I-K_m(X))\).
All remaining terms have the same sign.
Substitute the telescoping identity and regroup by \(n\), proving (1).

The indices \(m\) contributing to \(w_n\) are the successive doublings of \(o(n)\) up to \(n\) that are at least \(d\).
Summing \(c_m\le4/(3m)\) over them gives the upper bound in (2) even for \(n\ge1\).
If \(n\ge2d\), the first of these indices strictly above \(d\) is at most \(2\max(d,o(n))\).
Its full weight contributes, proving the lower bound.
Each \(e_n\) is bounded by the input trace and the initial sum in (1) lies between zero and \(\lambda\) times that trace.
These observations prove (3) and its uniform form.

### Rates and locality

By [C1755 (1)](Yin_C_A1755_v1.md#statement) with \(k=1\), or the same dyadic integral estimate,
\[
              e_n\le \mathrm t(K_n(X)-\pi_{\ker B})
                                       \le C_\alpha H n^{-\alpha}
\]
when \(0<\alpha<2\), including \(n=1\) directly.
To sum the tail in (1), group the indices \(n>N\) by odd part \(l\).
For \(l\le N\) the sum of \(n^{-\alpha}\) within this group is at most \(N^{-\alpha}/(1-2^{-\alpha})\).
For \(l>N\) use \(l^{-\alpha}/(1-2^{-\alpha})\).
Multiplication by \(3/l\) and summation prove (4).

Conversely if \(e_{2^j}=O(2^{-j\alpha})\), telescoping shows \(\mathrm t(K_n(X)-\pi_{\ker B})=O(n^{-\alpha})\) for powers of two.
On \(0<v\le1/(2n)\) one has \(n\arcsin v\le\pi/4\) and hence \(K_n(v^2)\ge 4/\pi^2\).
Testing at these thresholds gives the asserted converse by monotonicity.

Finally \(D_n\) uses words of length at most \((2n-1)s\), with rational coefficients for integral data.
Collecting equal words by the indicated relation answers gives \(e_n\) by summing their squared coefficients over all entries.
The initial terms in (1) need only length \(2(d-1)s\).
The truncation uses Gram moments of order at most \(2N-1\).
At \(M=1\) the unknown-kernel example of [C1755](Yin_C_A1755_v1.md#the-two-pairs) with matching moments through that order forces an error of the order in (4) on at least one of the two measures.

## Current assessment

[Selected decision](#decision-reviewed-local-squares)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:44 |
| status | open |
| reason | The exact series and both directions of the rate comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Series (1), odd divisor comparison, uniform finiteness, rates, converse and locality. |
| argument | [Argument](#argument) | Fourier identity (5), telescoping of positive squares, weight estimates, relations and the sharp truncation test. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial bound for the kernel error and sharpness when the zero atom is unknown. |
| support | [C56](Yin_C_A0056_v1.md#argument) | Form of the normalized Fejér polynomial, with the estimates rederived here. |
| support | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Earlier decreasing polynomial determinant tests. |

### Decision reviewed-local-squares

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:47 |
| status | proved |
| reason | I accept the proof after R1717 verified the weights and local identities, with the regular group trace for the group-ring calculations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Series (1), odd divisor comparison, uniform finiteness, rates, converse and locality. |
| argument | [Argument](#argument) | Fourier identity (5), telescoping of positive squares, weight estimates, relations and the sharp truncation test. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial bound for the kernel error and sharpness when the zero atom is unknown. |
| support | [C56](Yin_C_A0056_v1.md#argument) | Form of the normalized Fejér polynomial, with the estimates rederived here. |
| support | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Earlier decreasing polynomial determinant tests. |
| review | [R1717](../audits/reviews/Yin_R_A1717_v1.md#finding) | Independent inspection of the exact series, both comparisons, rates and locality for the regular group trace. |
