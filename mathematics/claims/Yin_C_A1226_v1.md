---
author: Yin
---
# The logarithmic power in a geometric mixture of wreath depths

Sample the depth of the iterated wreath product in [C1223](Yin_C_A1223_v1.md#geometric-depth) geometrically.
At a suitable parameter the singular mass below \(e^{-t}\) has order
\[
                        t^{-1-a}(\log t)^{\kappa(a)},\qquad 0<a<1 .
\]
We determine the exponent \(\kappa(a)\) and give matching upper and lower bounds.
The same exponent determines the polynomial factor in the moment of order \(1+a\) at a fixed large depth.

This is a project deduction for Yin in [A0006](../tasks/Yin_T_A0006_v2.md#contract), developed by a delegated researcher on 22 December 2026 UTC.
The proof uses the position of a reflected walk and the tests at nearby powers in [C1223](Yin_C_A1223_v1.md#the-error-when-the-limiting-slope-gives-equality).
Here upper and lower comparisons are propagated together on an interval of slopes.
Choosing the distance between the test powers to shrink with depth makes the accumulated curvature errors summable.

## Statement

Take \(Y_0:=1-v_0\) in the group ring of \(\langle v_0\rangle\cong\mathbb Z\).
At step \(n+1\) use the preceding group as the lamp at zero in its restricted wreath product with \(\mathbb Z\), write \(v_{n+1}\) for the new shift and set
\[
                       Y_{n+1}:=1-Y_n v_{n+1}.
\]
Use the group trace and let \(W_n\) have the law of \((-\log|Y_n|)_+\).
As in [C1223](Yin_C_A1223_v1.md#a-single-group-and-varying-depth), put
\[
     F_n(t):=\Pr(W_n>t),\qquad R_n(t):=\mathbb E(W_n-t)_+,\qquad
     D_p(Y_n):=\mathbb E W_n^p .
\]
For \(0<a<1\) define
\[
\begin{split}
   G_a&:=\pi a/\sin(\pi a),\qquad \Lambda(a):=\log G_a,\qquad
   g(x):=\log\Gamma(x)\quad(x>0),\\
   \kappa(a)&:=\frac{g''(1+a)}{\Lambda''(a)},\qquad
   \beta(a):=\frac12-\kappa(a).
\end{split}
\]
Both \(\kappa(a)\) and \(\beta(a)\) lie in \((0,1/2)\).
For \(v>0\) write
\[
    a_*(v):=(\Lambda')^{-1}(v),\qquad
    I(v):=v a_*(v)-\Lambda(a_*(v)).
\]
Write \(\asymp\) for inequalities in both directions up to positive constant factors independent of the growing variables.

For \(n\rightarrow\infty\), \(v\) in any compact subinterval of \((0,\infty)\), uniformly,
\[
        R_n(e^{nv})\asymp e^{nv} F_n(e^{nv})
           \asymp n^{-\beta(a_*(v))}\exp(-nI(v)).                        \tag{1}
\]
For \(a\) in any compact subinterval of \((0,1)\), uniformly,
\[
                        D_{1+a}(Y_n)\asymp n^{\kappa(a)}G_a^n .         \tag{2}
\]

Fix \(0<a<1\) and a real \(\theta\).
Sample the law of \(W_n\) at a random depth whose probabilities are proportional to \((n+1)^\theta G_a^{-n}\), \(n\ge0\), and denote the resulting variable by \(W\).
Then
\[
           \mathbb E(W-t)_+\asymp t\Pr(W>t)
                 \asymp t^{-a}(\log t)^{\theta+\kappa(a)}
                           \qquad(t\rightarrow\infty).                 \tag{3}
\]
The bounds hold also for weights comparable with these at all large depths, allowing arbitrary remaining probabilities at finitely many depths.
For \(p>0\), \(\mathbb E W^p\) is finite exactly when
\[
      p<1+a\qquad\text{or}\qquad
      p=1+a\quad\text{and}\quad\theta<-1-\kappa(a).
\]
In particular geometric sampling has \(\theta=0\).
These estimates concern laws and do not require a realization of the mixture by a group-ring operator.

## Argument

### Preliminary estimates

We use \(B(x,y):=\int_0^1 z^{x-1}(1-z)^{y-1}\,dz\) for \(x,y>0\).
The beta identities in [C1223](Yin_C_A1223_v1.md#upper-estimates-by-powers) and its [calculation with gamma functions](Yin_C_A1223_v1.md#the-error-when-the-limiting-slope-gives-equality) give
\[
       G_a=aB(1-a,a)=\Gamma(1+a)\Gamma(1-a).
\]
For \(x>0\), \(g''(x)=\sum_{k\ge0}(x+k)^{-2}\).
Indeed
\[
       n^xB(x,n)=\int_0^n y^{x-1}(1-y/n)^{n-1}\,dy
             =\frac{n^x(n-1)!}{x(x+1)\cdots(x+n-1)} .
\]
The integral and its first two derivatives converge to those of \(\Gamma(x)\) by domination on compact \(x\)-intervals, using \((1-y/n)^{n-1}\le e^{-y/2}\) for \(n\ge2\).
Taking the second logarithmic derivative proves the sum formula.
Thus \(g''\) is positive and strictly decreasing, so \(\Lambda''(a)=g''(1+a)+g''(1-a)\) gives the asserted bounds on \(\kappa,\beta\).
All functions used here are smooth in the interiors of their domains.
The derivative \(\Lambda'\) goes from zero to infinity, \(I'(v)=a_*(v)\), \(I''(v)=1/\Lambda''(a_*(v))\), and \(0<I(v)<v\).

Two consequences of C1223 will be used before the precise comparison.
On each compact subinterval of \(0<b<1\), [its estimate (12)](Yin_C_A1223_v1.md#upper-estimates-by-powers) gives
\[
            R_n(y)\le C y^{-b} e^{n\Lambda(b)}
                                  \quad(y>0,\ n\ge0).                  \tag{4}
\]
On each compact subinterval of \(v>0\), uniformly for large \(n\),
\[
        c n^{-1/2} e^{-nI(v)}\le R_n(e^{nv})\le C e^{-nI(v)}.           \tag{5}
\]
For the lower bound use [C1223 (18)](Yin_C_A1223_v1.md#lower-comparison-across-successive-depths) with the [second choice of comparison function](Yin_C_A1223_v1.md#choosing-the-comparison-functions).
Choose the interval where that function agrees with \(\Lambda\) to contain all \(a_*(v)\) under consideration in its interior.
The depth in the maximum there is \(n-j_0\) with \(j_0\) fixed.
The maximizing slope \(a_*(nv/(n-j_0))\) still lies in the interval for large \(n\).
The exponent is \((n-j_0)I(nv/(n-j_0))=nI(v)+O(1)\), and the power of \(1+n-j_0\) in the lower bound exceeds \(-1/2\).
The upper bound follows from (4) at \(b=a_*(v)\).

### The walk at a fixed depth

Let \(Z_n\) have law \(\log|Y_n|\), which has mean zero.
Use [C1223 (9)–(10)](Yin_C_A1223_v1.md#upper-estimates-by-powers) at depth \(n\).
Write \(q\) for the stationary position in \([0,t]\) before adding \(Z_n\) and clipping to \([0,t]\), and \(k_{n,t}\) for the expected amount removed at the upper end.
The increment is independent of \(q\).
Then
\[
 \begin{split}
 k_{n,t}&=\mathbb E R_n(q),\\
 k_{n,t}-C\log(n+3)/t&\le R_{n+1}(t)\le k_{n,t-d}+e^{-d}
                                      \qquad(0<d<t).                    \tag{6}
 \end{split}
\]
Put \(Q:=q/t\), \(B_n:=\log(n+2)\).
For \(0<b<1\) set
\[
            J_b:=b Q^b\int_0^1(1-z)^{b-1}R_n(tQz)\,dz ,
\]
with value zero when \(Q=0\).
The power tests give
\[
              (1+B_n/t)^{-b}\mathbb E J_b\le k_{n,t}
                      \le\mathbb E J_b+B_n^{1+b}t^{-b}.                \tag{7}
\]
Here the extra term on the right bounds the contribution from positive increments since \(Z_n\le B_n\) and \((q+y)^b-q^b\le y^b\).

Until the summation step let \(s:=\log t=nv\), \(v\) in a fixed compact interval \(V\) inside \((0,\infty)\), and \(u:=a_*(v)\).
Unless otherwise indicated the estimates are uniform on this interval.
Equations (4) and (7) at \(b=u\) give \(k_{n,t}\le C e^{-nI(v)}\).
Indeed the integral of \(u(1-z)^{u-1}z^{-u}\) is \(G_u\), and \(u v-I(v)=\Lambda(u)\) is bounded away from zero.

Put \(X:=-\log Q\), assigning \(+\infty\) at zero.
Choose a small fixed \(\epsilon>0\) with \(\min V>2\epsilon\).
For \(0\le x\le\epsilon n\),
\[
 \Pr(X\ge x)\le\frac{k_{n,t}}{R_n(t e^{-x})}
                \le C\sqrt n\, e^{-c x}.                             \tag{8}
\]
This follows from (6), the lower estimate of (5) at \(v-x/n\), and a positive lower bound for \(I'\) on the enlarged interval.
The bound at \(\epsilon n\) also covers a possible atom at \(Q=0\).

### Truncating the tests

We use powers \(b\) with \(|b-u|\le2 n^{-1/4}\).
Set \(L:=C_0\log n\) with \(C_0\) fixed sufficiently large.
Let \(J_b^\circ\) be \(J_b\) restricted to \(X\le L\) and \(e^{-L}\le z\le1\), taking zero outside the position restriction.
We claim that
\[
 \Pr(X>L)\le C n^{-12},\qquad
 0\le\mathbb E(J_b-J_b^\circ)\le C n^{-12} e^{-nI(v)}.                 \tag{9}
\]
For \(L<X\le\epsilon n\) use (4) at \(u\) to bound \(J_b\) by \(C e^{-nI(v)} e^{2n^{-1/4}X}\).
Summing over unit intervals in \(X\) using (8) gives the desired bound by increasing \(C_0\).
For \(X>\epsilon n\) use (4) at \(b\) to bound \(J_b\) by \(C\exp(n(\Lambda(b)-bv))\).
This is at most \(C e^{-nI(v)+C\sqrt n}\) by Taylor expansion and is multiplied by an exponentially small probability.
Finally for \(X\le L\) the omitted integral over \(0<z<e^{-L}\) is bounded using (4) at \(u\) by
\[
        C e^{-nI(v)} e^{2n^{-1/4} L} e^{-(1-u)L}.
\]
This proves (9).
The term \(B_n^{1+b}t^{-b}\) in (7) is exponentially small relative to \(e^{-nI(v)}\), since \(bv-I(v)\) stays bounded below by a positive constant.

### Comparing on an interval of slopes

Choose \(V\) to contain the desired compact interval of \(v\)'s in its interior.
Choose a smooth nonnegative function \(f\) on \(V\), zero on the desired interval and equal to two near both endpoints of \(V\).
For \(\sigma\in\{+1,-1\}\) put
\[
 \begin{split}
    P_\sigma(v)&:=\beta(a_*(v))-\sigma f(v),\qquad
    A_n:=\sum_{j=1}^{n-1} j^{-5/4},\\
    r_n^\sigma(e^s)&:=C_\sigma
            \exp(-nI(v)-P_\sigma(v)\log n+\sigma A_n),
            \qquad v=s/n\in V .
 \end{split}
\]
We will show that positive constants \(C_+\ge1,\ C_-\le1\) can be chosen so that
\[
                     r_n^-\le R_n\le r_n^+                             \tag{10}
\]
on this region for all sufficiently large \(n\).
The factor containing \(A_n\) is bounded above and below by positive constants.
Its successive differences in the logarithm will dominate the remaining errors.
Near the endpoints of \(V\), (10) holds directly for large \(n\) by (5), uniformly in the allowed constants.

Fix the sign and abbreviate \(r_n:=r_n^\sigma\), \(P:=P_\sigma\).
Define
\[
                  D:=\Lambda''(u),\qquad a:=u+P'(v)(\log n)/n .
\]
For \(v\) in any fixed compact subinterval of the interior of \(V\), uniformly for \(0\le w\le2L\), Taylor expansion gives
\[
   \frac{r_n(t e^{-w})}{r_n(t)}
       =e^{aw}\left(1-\frac{w^2}{2nD}
                         +O((\log n)^4/n^2)\right).                   \tag{11}
\]
The term from \(P''\) in the logarithm is \(O(w^2\log n/n^2)\), and the third-order error from \(I\) is \(O(w^3/n^2)\).
At fixed \(t\), the depth comparison is
\[
 \frac{r_{n+1}(t)}{G_a r_n(t)}
      =1-\frac{P(v)+v^2/(2D)}{n}+\sigma n^{-5/4}
              +O((\log n)^2/n^2).                                    \tag{12}
\]
Indeed the change in \(-nI(s/n)\) is \(\Lambda(u)-v^2/(2nD)+O(n^{-2})\).
The change in \(-P(s/n)\log n\) is \((v P'(v)\log n-P(v))/n+O(\log n/n^2)\).
The term in \(P'\) is absorbed into \(\Lambda(a)\) because \(\Lambda'(u)=v\).
This cancellation is why a varying power of \(n\) can be used.

### Consequences of a failed comparison

Assume (10) holds at depth \(n\), and at depth \(n+1\) suppose it fails at \(t_0\) on the side with sign \(\sigma\), that is, \(\sigma(R_{n+1}(t_0)-r_{n+1}(t_0))>0\).
The number \((\log t_0)/(n+1)\) stays a fixed distance from the endpoints of \(V\) by the boundary estimates.
For the upper comparison take \(t=t_0-2\log t_0\), and for the lower take \(t=t_0\).
Thus \(v=(\log t)/n\) remains in a fixed compact subinterval of the interior of \(V\), so all the shifted arguments in (11) lie in the region of (10) at depth \(n\).

Uniformly at a failure,
\[
                     r_n(t)\ge c n^{-1/2} e^{-nI(v)} .                 \tag{13}
\]
For the upper comparison this follows directly from \(C_+\ge1\) and \(P_+(v)\le1/2\).
For the lower comparison use failure at \(t_0=t\), (5) at depth \(n+1\), and the bounded ratio in (12).
The constants here and below are independent of \(C_+,C_-\).
The errors in (6) divided by \(r_n(t)\) are now exponentially small since \(v-I(v)>0\) uniformly.
For the upper comparison the ratio \(r_{n+1}(t_0)/r_{n+1}(t)\) differs from one by an exponentially small term by the bounded logarithmic slopes.
Thus with \(k:=k_{n,t}\), (6) and (12) imply
\[
  \sigma\left(\frac{k}{G_a r_n(t)}
              -1+\frac{P(v)+v^2/(2D)}{n}\right)
              \ge n^{-5/4}-O((\log n)^2/n^2).                        \tag{14}
\]

Let \(Z\), independent of \(X\), have density \(z^{-a}(1-z)^{a-1}/B(1-a,a)\) on \((0,1)\), and let \(Y:=-\log Z\).
Put \(E:=\{X\le L,\ Y\le L\}\).
By (9) and the beta density, \(\Pr(E^c)=O(n^{-12})\) upon increasing \(C_0\).
All integrals with a restriction to \(E\) or \(X\le L\) use the integrand only on the indicated event.
For \(b=a\), testing (7) with (9)–(11) gives
\[
 \sigma\left(\frac{k}{G_a r_n(t)}-1+
             \frac{\mathbb E[(X+Y)^2\mathbf1_E]}{2nD}\right)
                 \le O((\log n)^4/n^2).                              \tag{15}
\]
Indeed, on the truncated region, (10) bounds \(R_n(tQz)\) by \(r_n(tQz)\) from above for the positive sign and from below for the negative sign.
In (11) take \(w=X-\log z\).
The factor \(Q^a\) cancels \(e^{aX}\), and the remaining weight divided by \(G_a\) is the displayed density.
The errors from (7) and (9) are negligible by (13).

### Controlling the second moment in the test

For \(h=\pm n^{-1/4}\) now apply the same comparison with \(b=a-h\).
On \(X\le L\), the position factor is \(e^{hX}\), bounded uniformly.
The integral of \(b(1-z)^{b-1}z^{-a}\) over the truncated range equals \(bB(1-a,b)+O(n^{-12})\).
The relative error from (11) is \(O((\log n)^2/n)\).
We obtain
\[
 \sigma\left(\frac{k}{r_n(t)}
           -b B(1-a,b)\mathbb E[e^{hX}\mathbf1_{\{X\le L\}}]\right)
                \le O((\log n)^2/n).
\]
Since (14) gives \(\sigma(k/r_n(t)-G_a)\ge-O(1/n)\), this implies
\[
 \sigma\left(\mathbb E[e^{h(X+Y)}\mathbf1_E]
                   -\frac{G_{a+h}}{G_a}
                    \frac{\Gamma(1+a)^2}
                         {\Gamma(1+a+h)\Gamma(1+a-h)}\right)
          \ge -O((\log n)^2/n).                                       \tag{16}
\]
Here we used independence and
\[
             \mathbb E[e^{hY}\mathbf1_{\{Y\le L\}}]
                   =B(1-a-h,a)/B(1-a,a)+O(n^{-12}),
\]
again increasing \(C_0\) if necessary.
Multiplying this beta ratio by \(G_a/(b B(1-a,b))\) gives the gamma expression in (16).

Add the inequalities for the two signs of \(h\) with \(\sigma\) fixed.
The sum of the exponentials on \(E\) is \(2+h^2(X+Y)^2+O(h^4 L^4)\).
The sum of the gamma expressions is
\[
        2+h^2\big(\Lambda'(a)^2+\Lambda''(a)-2g''(1+a)\big)+O(h^4)
\]
by Taylor expansion on a compact interval.
Subtract two and divide by \(h^2=n^{-1/2}\).
Using \(\Pr(E^c)=O(n^{-12})\) and replacing \(a\) by \(u\) at cost \(O(\log n/n)\), we get
\[
    \sigma\big(\mathbb E[(X+Y)^2\mathbf1_E]
                          -v^2-D+2g''(1+u)\big)
              \ge-O(n^{-1/2}(\log n)^4).
\]
Consequently (15) becomes
\[
       \sigma\left(\frac{k}{G_a r_n(t)}-1
                      +\frac{\beta(u)+v^2/(2D)}{n}\right)
                      \le O(n^{-3/2}(\log n)^4).
\]
Since \(\sigma(P(v)-\beta(u))=-f(v)\le0\), this contradicts (14) for all sufficiently large \(n\).
The choices of \(C_+,C_-\) have not affected the threshold on \(n\).
At a fixed depth beyond it choose these two constants so (10) holds throughout \(V\), possible by (5).
Induction proves (10) and the estimate for \(R_n\) in (1).

### Recovering the mass

Apply this estimate on a slightly larger compact interval of \(v\)'s.
For any fixed \(M>1\) and \(t=e^{nv}\) the ratio \(R_n(Mt)/R_n(t)\) is bounded above by \(C M^{-u_*}\exp(O(\log M\log n/n))\), where \(u_*>0\) is the minimum of \(I'\) on the larger interval.
This uses the mean value theorem for \(I\) and \(\beta\circ a_*\), with \(C\) independent of \(M\).
Choose \(M\) large so this ratio is at most \(1/2\) for all large \(n\).
Also \(R_n(t/2)/R_n(t)\) is bounded uniformly.
The elementary inequalities
\[
       \frac{R_n(t)-R_n(Mt)}{t(M-1)}\le F_n(t)\le 2 R_n(t/2)/t
\]
finish (1).

### Integrating in the threshold

Let \(a\) vary over a fixed compact subinterval of \((0,1)\).
Put \(v_a:=\Lambda'(a)\), and let \(V=[v_-,v_+]\) be a compact interval inside \((0,\infty)\) containing all these \(v_a\) in its interior.
Define
\[
                        K_a(v):=I(v)-av+\Lambda(a).
\]
Since its value and derivative at \(v_a\) vanish and \(I''\) is strictly positive,
\[
                 c(v-v_a)^2\le K_a(v)\le C(v-v_a)^2
                                                    \quad(v\in V).
\]
For \(s=nv\), \(v\in V\), (1) gives
\[
   e^{as-n\Lambda(a)}R_n(e^s)
       \asymp n^{-\beta(a)}
         \exp\big(-nK_a(v)+(\beta(a)-\beta(a_*(v)))\log n\big).          \tag{17}
\]
The term linear in \(\log n\) is bounded in absolute value by \(C|v-v_a|\log n\).
Thus the exponential is at most \(C\exp(-c' n(v-v_a)^2)\) by completing the square, and is bounded below by a positive constant on \(|s-nv_a|\le\sqrt n\).

Outside \(s\in nV\) use (4) at \(a+\delta\) to the right and \(a-\delta\) to the left, with \(\delta>0\) sufficiently small and fixed.
Taylor expansion at \(a\) bounds the left side of (17) by
\[
               C\exp(-\delta|s-nv_a|+C_1 n\delta^2)
                    \le C\exp(-\delta|s-nv_a|/2).
\]
The last inequality uses the uniform positive distance of \(v_a\) from the endpoints of \(V\).
The integral over this exterior region is exponentially small in \(n\).
The integral over \(nV\) has order \(n^{1/2-\beta(a)}=n^{\kappa(a)}\).
Now
\[
          D_{1+a}(Y_n)=(1+a)a\int_{\mathbb R} e^{as} R_n(e^s)\,ds
\]
by integrating the positive part first.
This proves (2).

### Summing in the depth

Fix \(a,\theta\) as in (3) and take \(s:=\log t\) large.
For depths with \(s/n\in V\), one has \(n\asymp s\), and
\[
                     n(s/n-v_a)^2\asymp (n-s/v_a)^2/s
\]
in the sense of two-sided inequalities also when both sides vanish.
By (17), after multiplication by \(t^a\) the terms of the mixed expectation in this range are bounded by
\[
             C s^{\theta-\beta(a)}
                   \exp(-c(n-s/v_a)^2/s).
\]
On \(|n-s/v_a|\le c_1\sqrt s\) for a sufficiently small fixed \(c_1>0\), the lower bound is \(c s^{\theta-\beta(a)}\).
The number of such terms is comparable to \(\sqrt s\), and the sum of the Gaussian factors is \(O(\sqrt s)\) by comparison with the integral.
Outside the range, \(|s-nv_a|\ge c(s+n)\) and the exterior estimate above still applies, also at \(n=0\) by (4).
These contributions are exponentially small even after the polynomial weight, including any finite changes in the probabilities.
This proves the assertion about the mixed expectation.
The same forward and backward averages as in the proof of (1) give the tail bound in (3), since \((\log(Mt))/\log t\rightarrow1\) for each fixed \(M>1\).
Integrating the tail against \(p t^{p-1}\,dt\) gives the stated criterion, with the critical integral comparable to \(\int_1^\infty s^{\theta+\kappa(a)}\,ds\).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-power)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:36 |
| status | open |
| reason | The two-sided comparison awaits review of the truncation near zero, both signs of the curvature estimate and the uniform errors in the moment and mixture calculations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bounds at positive slopes, moments, geometric mixtures with polynomial weights and the endpoint criterion, (1)–(3). |
| argument | [Argument](#argument) | Coarse bounds, truncation, comparison in both directions, recovery of the mass, integration and summation. |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | The construction and centering, (9)–(10), (12), (18) with the second choice of comparison function, and the beta and gamma calculations. |

### Decision reviewed-logarithmic-power

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:42 |
| status | proved |
| reason | The two comparison inequalities control the same second moment with opposite signs. The moving exponent cancels its own derivative in the depth comparison. The error is summable, so both sides give the stated power uniformly on compact ranges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bounds at positive slopes, moments, geometric mixtures with polynomial weights and the endpoint criterion, (1)–(3). |
| argument | [Argument](#argument) | Coarse bounds, truncation, comparison in both directions, recovery of the mass, integration and summation. |
| dependency | [C1223](Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) | The construction and centering, (9)–(10), (12), (18) with the second choice of comparison function, and the beta and gamma calculations. |
| review | [R1176](../audits/reviews/Yin_R_A1176_v1.md#finding) | The fixed-depth estimates (1)–(2), the geometric mixture (3), the full criterion at equality and the precise use of C1223. |
