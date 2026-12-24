---
author: Yin
---
# A change of variable for negative and logarithmic moments at critical sampling

The shift for the sum of two factors can be compared with the shift for a single factor by multiplying the latter by the sum of the two regularized dimensions.
This gives a criterion for the entire logarithmic moment scale when the individual tests are stable under slightly more erasure.
When the smaller truncated exponent is left continuous in the retention probability, the critical exponent changes from \(\alpha\) to \(\alpha/(1+\alpha)\) for that exponent \(\alpha\).

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use the hypotheses and notation of [C1677](Yin_C_A1677_v1.md#statement).
For \(0<y\le q\) and \(s>0\) define
\[
        t_y(s)m(y,t_y(s))=s,\qquad J_y(s)=m(y,t_y(s)).
\]
There are positive constants such that for every fixed \(0<y<q\),
\[
                  c J_q(s)\le M(s)\le C_y J_y(s)
                              \qquad(0<s\le1).                      \tag{1}
\]
If \(q=1\) the upper estimate holds also at \(y=q\).

Take all spectral integrals in the indicated corners, counting any kernel as infinite cost for negative powers and powers of \(-\log\).
For a positive contraction \(V\) in a nonzero finite corner define
\[
       a(V)=\sup\big(\{0\}\cup\{r>0:\mathrm t(V^{-r})<\infty\}\big),
       \qquad \alpha(y)=\min(1,a(T_1(y)),a(T_2(y))).
\]
Then
\[
 \frac{\alpha(q-)}{1+\alpha(q-)}
              \le a(A)\le\frac{\alpha(q)}{1+\alpha(q)},            \tag{2}
\]
where the left limit exists.
In particular there is equality if \(\alpha\) is left continuous at \(q\), and at \(q=1\) there is always equality with the right side.

More precisely, for \(0<r<1\), a necessary condition for \(\mathrm t_Y(A^{-r})<\infty\) is
\[
                 \int_0^1 m(y,t)^{1-r}t^{-r}\,\frac{dt}{t}<\infty
                              \quad\text{at } y=q.                 \tag{3}
\]
It suffices that (3) hold for some \(0<y<q\).
For every \(\gamma>0\) a necessary condition for \(\mathrm t_Y(({-\log A})^\gamma)<\infty\) is
\[
         \sum_i\mathrm t_{R_i}\big((-\log T_i(y))^\gamma\big)<\infty
                             \quad\text{at } y=q.                  \tag{4}
\]
It suffices that (4) hold for some \(0<y<q\).
When \(q=1\) each necessary condition is also sufficient at \(y=q\).

## Argument

### Replacing the median by a scalar inverse

For \(t>0\), \(m=m(y,t)\) is positive and nondecreasing, with \(0\le t\partial_t m\le m\) by the scalar resolvent formula.
It satisfies \(qt/(1+t)\le m\le q\) since the total support dimension is \(q\) and the two operators are contractions on their indicated domains.
Thus \(t\mapsto tm\) increases continuously from zero to infinity with logarithmic derivative in \([1,2]\).
The inverse used in (1) exists.

By [C1677 (1) and (2)](Yin_C_A1677_v1.md#statement), and the bound on the logarithmic derivative of \(m\),
\[
           M(s)\asymp s/b(s),\qquad
           c m(q,b(s))\le M(s)\le C_y m(y,b(s)).
\]
For the lower bound in (1), if \(b(s)\ge t_q(s)\), use monotonicity on the left.
If \(b(s)<t_q(s)\), use \(s/b(s)\ge s/t_q(s)=J_q(s)\).
The upper bound follows by the same alternatives with \(t_y(s)\), using the upper comparison for \(b(s)\le t_y(s)\) and \(s/b(s)\) otherwise.
The endpoint clause follows from C1677.

### Integrated tests

For a positive contraction \(V\) on a corner of mass \(d>0\) put \(m_V(t)=\mathrm t(t(V+tI)^{-1})\).
For \(0<r<1\), finiteness of \(\mathrm t(V^{-r})\) is equivalent to
\[
                 \int_0^1 m_V(t)t^{-r}\,\frac{dt}{t}<\infty .
\]
Indeed on an eigenvalue parameter \(0<u\le1\) substitute \(t=uv\).
The resulting integral is \(u^{-r}\) times \(\int_0^{1/u}v^{-r}/(1+v)\,dv\), bounded above and below by positive multiples of \(u^{-r}\) after including the prefactor.
At \(u=0\) both costs are infinite, and integration uses nonnegative functions.

Similarly for any \(\gamma>0\), finiteness of \(\mathrm t((-\log V)^\gamma)\) is equivalent to
\[
              \int_0^{e^{-1}} m_V(t)\log(1/t)^{\gamma-1}
                                           \,\frac{dt}{t}<\infty .
\]
Indeed for \(u=e^{-L}\) and \(t=e^{-v}\) the multiplier is \(1/(1+e^{v-L})\).
It is between \(1/2\) and one on \(1\le v\le L\), and at most \(e^{L-v}\) past \(L\).
Thus the scalar integral is comparable to \(L^\gamma\) for \(L\ge2\) and is bounded on \(0\le L\le2\).
A zero eigenvalue again gives infinity.

Apply the tests to \(A\) and use (1).
In the integral for \(J_y(s)\) make the substitution \(s=t m(y,t)\).
The differentials \(ds/s\) and \(dt/t\) are comparable, and for small \(t\), \(\log(1/s)\) and \(\log(1/t)\) are comparable by the two elementary bounds on \(m\).
Changing the fixed positive upper cutoff of the integral near zero is immaterial.
This proves (3) and (4), using the sum of the two single-factor tests in the logarithmic case.

### Exponents

For a contraction in a nonzero finite corner,
\[
                 \liminf_{t\downarrow0}\frac{\log m_V(t)}{\log t}
                                  =\min(1,a(V)).
\]
Indeed \(m_V(t)\ge dt/(1+t)\) gives the upper limit on the possible exponent.
If \(0<r<\min(1,a(V))\), then \(m_V(t)\le t^r\mathrm t(V^{-r})\).
Conversely an exponent strictly below the liminf and in \((0,1)\) gives a finite integral by using an intermediate larger exponent as a power bound.
The exponent of the sum \(m(y,t)\) is the smaller of the two liminfs, namely \(\alpha(y)\).
As \(y\) increases, the operators increase in the common coupling, so their resolvent traces decrease and \(\alpha(y)\) is nondecreasing.

Under the substitution used above,
\[
             \frac{\log J_y(s)}{\log s}
                  =\frac{\log m(y,t)/\log t}{1+\log m(y,t)/\log t}
\]
near zero.
Its liminf is \(\alpha(y)/(1+\alpha(y))\).
Taking the two bounds in (1) and then the left limit proves (2), since the upper bound is at most \(1/2\) and so the truncation at one on \(a(A)\) has no effect.

## Current assessment

[Selected decision](#decision-reviewed-critical-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:54 |
| status | open |
| reason | The scalar inverse comparisons, the endpoints of the moment tests and the exponent transformation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two scalar bounds on the regularized dimension, negative and logarithmic moment tests, and the transformed interval of possible inverse moment exponents. |
| argument | [Argument](#argument) | Remove the median by monotonicity and integrate along the inverse of the shift times the sum of the two regularized dimensions. |
| dependency | [C1677](Yin_C_A1677_v1.md#decision-initial) | Median scale and both resolvent comparisons. |

### Decision reviewed-critical-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:56 |
| status | proved |
| reason | I accept the proof after independent inspection of the inverse substitution, kernel conventions, the moment tests and the threshold at full retention. C1677 establishes the conditional input of R1638. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two scalar bounds on the regularized dimension, negative and logarithmic moment tests, and the transformed interval of possible inverse moment exponents. |
| argument | [Argument](#argument) | Remove the median by monotonicity and integrate along the inverse of the shift times the sum of the two regularized dimensions. |
| dependency | [C1677](Yin_C_A1677_v1.md#decision-reviewed-critical-resolvent) | Median scale and both resolvent comparisons. |
| review | [R1638](../audits/reviews/Yin_R_A1638_v1.md#finding) | Change of variable, integration tests, exponent inequalities and the case of full retention. |
