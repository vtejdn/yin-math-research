---
author: Yin
---

# Four phases give strictly decreasing traces at every positive frequency

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC whether the rational traces in C2207 decrease between consecutive powers.
The answer follows from a derivative bound at real frequencies.
The number of phases there is minimal for this conclusion within its recursion, already for integer powers and a single input over the trivial group.

## Statement

Let \(z_i\) be independent Haar circle variables, \(b_i=|1-z_i|/2\) and for \(h\ge1\) set
\[
  K^{(h)}_y(s)=\mathbb E\cos\left(2y\arcsin\left(s\prod_{i=1}^h b_i\right)\right)
               \qquad(0\le s\le1,\ y\ge0).
\]
Write \(K_y=K^{(4)}_y\).
For \(s>0\) the following estimates hold with absolute effective constants.
\[
 \begin{split}
        -\partial_y K_y(s)&\asymp
          \frac{y s^2}{(1+ys)^3}\big(1+\log^2(1+ys)\big) \quad (y>0),\\
         K_{n-1}(s)-K_n(s)&\asymp
          \frac{n s^2}{(1+ns)^3}\big(1+\log^2(1+ns)\big)
                                      \quad(n=1,2,\ldots).             \tag{1}
 \end{split}
\]
In particular \(K_y(s)>0\) and it strictly decreases on \([0,\infty)\) to zero.
For \(s=0\) it is identically one.

For an integral square \(A\) of size \(k\) on a discrete group with at most three signed terms per row and per column counting multiplicities, use \(U,X\) of C2207.
Use the regular trace summed over the matrix diagonals as \(\mathrm t\).
Let \(\omega\) be the probability law of \(|X|\) in trace divided by \(8k\), so
\[
                 \omega=\frac{1}{4k}\mu_{|A/4|}+\frac34\delta_1
\]
where \(\mu_{|A/4|}\) uses summed trace.
With \(\arg\) in \((-\pi,\pi]\) one has
\[
      T(y)=\frac{1}{128k}\mathrm t\cos(y\arg U)=\int K_y(s)\,d\omega(s).
                                                                         \tag{2}
\]
It strictly decreases to \(\omega(\{0\})=\nu(A)/(4k)\), where \(\nu\) is summed nullity.
At integers it equals \(\mathrm t(U^n)/(128k)\).
Thus the order under divisibility of C2207 improves to order at every pair of integer powers.
The same strict decrease holds with any larger number of phases continuing the same recursion and using the corresponding normalized trace.

If that recursion ends at \(h=1,2,3\) phases instead, even the normalized real power traces can increase between consecutive integers.
For the input \(A=[1]\) on the trivial group they increase respectively at \(8\) to \(9\), \(10\) to \(11\), and \(225\) to \(226\).
These are comparisons for this specific construction.
They give no impossibility assertion for other unitary realizations of the determinant tests.

## Argument

### An integral for two uniforms

Use the calculation in C2207 from (8) to (9).
Each pair of phase factors has the distribution of \(C V\), where \(V\) is uniform on \((0,1)\) independent of \(C\).
The law of \(C\) has an atom at one and on \((0,1)\) a density bounded above and below by positive absolute constants.
For two independent pairs, condition on \(r=s C_1 C_2>0\).
The product of the two remaining uniforms has density \(-\log v\) on \((0,1)\).
Putting \(a=\arcsin r\), the conditional transform and its derivative are
\[
 \begin{split}
   H_y(r)&=\frac1r\int_0^a \cos x\log\frac r{\sin x}\cos(2yx)\,dx,\\
    -\partial_y H_y(r)&=\frac2r I(2y),\qquad
    I(\lambda)=\int_0^a x\cos x\log\frac r{\sin x}\sin(\lambda x)\,dx .
 \end{split}                                                           \tag{3}
\]
Differentiation here and before conditioning is justified by the bounded angle.

We will prove
\[
              I(\lambda)\asymp
             \begin{cases}
                \lambda a^3,&0<\lambda a\le\pi,\\
                \lambda^{-2},&\lambda a\ge\pi .
             \end{cases}                                                \tag{4}
\]
In the first case the integrand is nonnegative.
Use \(a/4\le x\le a/2\) for the lower bound.
There \(\cos x\ge1/\sqrt2\), \(r/\sin x\ge 2\cos(a/2)\ge\sqrt2\) and \(\sin(\lambda x)\ge2\lambda x/\pi\).
For the upper bound use \(\sin(\lambda x)\le\lambda x\) and \(\log(r/\sin x)\le\log(\pi a/(2x))\).

### The primitive at high frequencies

Put
\[
        F(z)=\int_0^z \frac{\sin t}{t}\,dt-\sin z .
\]
We use the elementary bounds
\[
         0\le F(z)\le 33/10\quad(z\ge0),\qquad
                  F(z)\ge 1/3\quad(z\ge\pi/2).                        \tag{5}
\]
On \([0,\pi]\) the function increases by \(\sin z-z\cos z\ge0\), and
\(F(\pi/2)\ge\pi/2-\pi^3/144-1>1/3\).
For the sine integral the absolute integrals on consecutive half periods decrease by translation through \(\pi\).
Thus its maximum is at \(\pi\), at most \(\pi/2+\log2\) by splitting there at \(\pi/2\).
On \([\pi,\infty)\) its minimum is at \(2\pi\), where it is bounded below by
\[
                \pi-\frac{\pi^3}{18}+\frac{\pi^5}{600}
                          -\frac{\pi^7}{35280}-\frac{3}{2\pi}>\frac43.
\]
Use the alternating series through the seventh power on the first half period.
On the second use the linear chord upper bound for \(1/t\) from \(\pi\) to \(2\pi\) against \(|\sin t|\), symmetric around the midpoint.
This proves (5).

Write \(L(x)=\log(r/\sin x)\) and
\[
            B(x)=-x(\cos x\,L(x))'
                    =x\cos x\cot x+x\sin x\,L(x).
\]
It extends continuously by \(B(0)=1\) and is nonnegative through \(a\).
We need the bound
\[
                     \int_0^a (B'(x))_+\,dx<1/20.                      \tag{6}
\]
On \(0<x<a\),
\[
 B'(x)=\cos x\left((x+\tan x)L(x)-2x-x\csc^2 x+\cot x\right).
\]
Since \(\sin t\ge(t/x)\sin x\) for \(0\le t\le x\),
\[
         x\csc^2 x-\cot x
             =\frac{2\int_0^x\sin^2 t\,dt}{\sin^2 x}\ge 2x/3.
\]
Also \(L(x)\le\tfrac12\log(1+\cot^2x)\le\tfrac12\cot x\), using \(2t/(1+t^2)\le1\) for \(t\ge0\).
Thus \((x+\tan x)L(x)\le1\), so \(B'\le0\) for \(x\ge2/5\).
For \(x\le2/5\), \(\tan x\le 11x/10\) and \(\log(x/\sin x)\le1/30\) by \(\cos x\ge1-x^2/2\) and \(\sin x\ge x-x^3/6\).
Hence
\[
           (B'(x))_+\le \tfrac{21}{10}x(\log(1/x)-6/5)_+ .
\]
The right side integrates on the positive axis to \((21/40)e^{-12/5}<1/20\).
This gives (6) and \(B\) has bounded variation, also directly from its integrable derivative near zero.

Now \(\cos x\,L(x)=\int_x^a B(t)\,dt/t\).
Interchange the integrals in (3), using boundedness of \(B\) and \(\int_0^t x\,dx=t^2/2\).
Since \(\int_0^t x\sin(\lambda x)\,dx=(\sin(\lambda t)-\lambda t\cos(\lambda t))/\lambda^2\), integration by parts gives
\[
         \lambda^2 I(\lambda)=B(a)F(\lambda a)-\int_0^a B'(t)F(\lambda t)\,dt.
\]
The signed measure on the right, with atom \(B(a)\) at \(a\) and density \(-B'\), has total mass one and negative mass less than \(1/20\).
Its mass on \([a/2,a]\) is \(B(a/2)\ge\cos^2(a/2)\ge1/2\).
For \(\lambda a\ge\pi\), the integral is therefore at least
\[
                   \frac16-\frac{33}{10}\frac1{20}=\frac1{600}.
\]
It is bounded above by \((33/10)(1+1/20)\).
This proves (4), including the possible endpoint \(a=\pi/2\).

### Averaging the derivative

As \(r\le a\le\pi r/2\), (3) and (4) give
\[
            -y\partial_y H_y(r)\asymp h(yr),\qquad h(t)=t^2/(1+t)^3 .
\]
Put \(z=ys\).
The average of \(h(z C_1 C_2)\) is comparable to the average for two independent uniforms.
For the lower bound use the lower density bounds of C2207.
For the upper bound also use \(h(v)\le4h(uv)\) for \(1/2\le u\le1\), absorbing either endpoint atom into the integral over that half interval.
For \(z\le2\) the uniform average is comparable to \(z^2\).
For \(z\ge2\) it equals
\[
                  \frac1z\int_0^z h(t)\log(z/t)\,dt .
\]
The part below one is bounded by a constant times \((1+\log z)/z\).
Above one compare \(h(t)\) with \(1/t\), giving order \(\log^2(z)/z\).
This proves the first line of (1).
Integrate over the unit interval ending at \(n\), using comparability on that interval for \(n\ge2\) and order \(ys^2\) for \(n=1\).
The limit is zero by C2207 (9) at integer frequencies and the strict decrease just established.
This proves the kernel statements.

### The unitary and the smaller phase counts

The squaring identity C2207 (7) gives
\[
                  |\arg U|=2\arcsin\left(\prod_i b_i\, |X|\right)
\]
in distribution, since \(\arccos(1-2v^2)=2\arcsin v\) for \(0\le v\le1\).
This uses the trace on the indicated repeated blocks.
The law of \(|X|\) is C2207 (6), and conjugation by the last involution sends \(U\) to \(U^*\), giving (2) and the real trace assertion.
The same squaring calculation holds after any positive number of steps of the recursion.
The off-diagonal block squared at the next stage is two copies of the previous square times \(b_i^2\), and the last product gives the same real-part identity.
For \(h>4\) condition on the extra factors.
They are strictly positive almost surely.
The limit and strict decrease in (2) follow by bounded convergence and the positive mass at \(s=1\).

For \(h<4\) take the stated \(A=[1]\), which is admissible and has \(s=1/4\) on the first component of \(\omega\).
Write \(T_h\) for the corresponding normalized trace function and \(P_n(t)=\cos(2n\arcsin\sqrt t)\).
The angle addition law gives
\[
          P_0=1,\quad P_1=1-2t,\quad P_{n+1}=2(1-2t)P_n-P_{n-1}.
\]
The Haar mean of \(b_i^{2j}\) is \(\binom{2j}{j}/4^j\), by the constant term of \((1-z_i)^j(1-z_i^{-1})^j/4^j\).
Consequently
\[
 T_h(n)-T_h(n+1)=
    \sum_{j=0}^{n+1} [t^j](P_n-P_{n+1})
       \left(\frac{\binom{2j}{j}}{4^j}\right)^h
       \left(\frac34+\frac1{4\cdot16^j}\right).                       \tag{7}
\]
The exact rational calculation [J25](../computations/programs/Yin_J_A0025/readme.md#results-and-limits) gives the following strict bounds on \(10^{10}\) times (7).

| \(h\) | \(n\) | Lower | Upper |
| --- | --- | --- | --- |
| 1 | 8 | \(-208142794\) | \(-208142793\) |
| 2 | 10 | \(-65003049\) | \(-65003048\) |
| 3 | 225 | \(-17278\) | \(-17277\) |

All upper bounds are negative, proving the claimed increases.

## Current assessment

[Selected decision](#decision-reviewed-consecutive-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict decrease at every real frequency, two-sided derivative and difference bounds, normalized power traces, and minimality within the phase recursion. |
| argument | [Argument](#argument) | Sine primitive, signed measure of small negative mass, derivative averaging, trace law and exact lower-phase witnesses. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Phase recursion, law (6), real part (7), the pair of uniforms from (8)–(9) and the upper and lower density bounds. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Input slots and involution starting the recursion. |
| dependency | [J25](../computations/programs/Yin_J_A0025/readme.md#results-and-limits) | Three exact inequalities in (7) at the scalar input one. |

### Decision reviewed-consecutive-powers

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:17 |
| status | proved |
| reason | The primitive stays positive beyond the half interval and the signed measure has too little negative mass to cancel it. The exact lower-phase witnesses show minimality within the recursion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict decrease at every real frequency, two-sided derivative and difference bounds, normalized power traces, and minimality within the phase recursion. |
| argument | [Argument](#argument) | Sine primitive, signed measure of small negative mass, derivative averaging, trace law and exact lower-phase witnesses. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Phase recursion, law (6), real part (7), the pair of uniforms from (8)–(9) and the upper and lower density bounds. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Input slots and involution starting the recursion. |
| dependency | [J25](../computations/programs/Yin_J_A0025/readme.md#results-and-limits) | Three exact inequalities in (7) at the scalar input one. |
| review | [R3072](../audits/reviews/Yin_R_A3072_v1.md#finding) | Independent check of the real-frequency estimates, the normalized trace, J25 and all three witnesses by a second exact expansion. |
