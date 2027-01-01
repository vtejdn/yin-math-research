---
author: Yin
---

# Approximating many copies of an ordinary power by one column times one row

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I applied the finite coefficient comparison in [C2870 v2](Yin_C_A2870_v2.md#statement) to the integral powers of [C2923](Yin_C_A2923_v1.md#statement).
The smaller-rank approximation question in [C2869](Yin_C_A2869_v1.md#statement) came from the height inequality for tensor powers.
Here only the successive powers of a single matrix occur, and we ask how much of the squared coefficient norm one group-ring column can retain.
The error detects the exact exterior Brown radius.
At its threshold, the decrease of a regularized logarithm pays for the second-order term in the moment estimate.

## Statement

### A coefficient problem at one fixed integer

Take \(0\ne B\in M_k(\mathbb Z G)\) for any discrete group \(G\), with total absolute coefficient sum at most \(b\), and fix integers \(k,b\ge1,\ m\ge b^4+b^2\).
Use either matrix \(T=T_m\) of size \(l=k^2+1\) in [C2923](Yin_C_A2923_v1.md#two-choices-of-sites) and denote its wreath product by \(J\).
For \(G\) trivial first include it in \(\mathbb Z\), using unchanged coefficients.
Let \(\mathrm t\) be the regular trace summed on matrix diagonals, \(\|V\|_2^2=\mathrm t(V^*V)\), the sum of the squares of all absolute coefficients.
Write
\[
  H=B^*B,\qquad E=\exp(\mathrm t\log(I+H)-2\mathcal P_G(B)),\qquad
    A_j=m^{-j}T^j .
\]
The task logarithm omits zeros.
Let \(\rho\) be the outer radius of the Brown support of \(T\).

For every \(n\ge1\) take either
\[
               Z_n=A_n\qquad\text{or}\qquad
               Z_n=\bigoplus_{j=0}^n A_j .
\]
For \(d\) direct copies put \(Z=Z_n^{\oplus d}\) of size \(N=d\dim Z_n\ge5\).
Set
\[
  D_{n,d}=\inf_{X,Y} d^{-1/2}\|Z-XY\|_2,                               \tag{1}
\]
where \(X\) is a single column and \(Y\) a single row over \(\mathbb Z[1/2]J\).
Equivalently one can use rational coefficients, or require \(X=Zv,\ Y=v^*\) with \(v=2^{-h}V\) for a nonnegative integer \(h\) and an integral column \(V\) satisfying \(V^*V=4^h\) in the group ring.
In this last convention \(X\) is rational because the normalization in \(Z_n\) is allowed.
More explicitly, with \(s_n(t)\) the decreasing rearrangement of the singular values of \(Z_n\), in summed trace units,
\[
 \boxed{
 D_{n,d}^2
 =\int_{1/d}^{\dim Z_n}s_n(t)^2\,dt
 =\inf_{h,V}\bigg(\|Z_n\|_2^2-\frac{\|Z V\|_2^2}{d\,4^h}\bigg).
 }                                                                     \tag{2}
\]
The second infimum is unchanged if \(v\) must be the first column of a dyadic orthogonal word from C2870 v2.

### Radius and error bounds

Take any integers \(d_n\to\infty\) with \(\log d_n=o(n)\).
Use \(\log^+ x=\log\max(1,x)\) also at zero.
For either choice of \(Z_n\),
\[
 \boxed{\quad
       \lim_{n\to\infty}\frac{\log^+ D_{n,d_n}}n
                         =\log^+(\rho/m).
 \quad}                                                               \tag{3}
\]
The limit is zero exactly when \(E\le m\), including equality.
The following bounds hold for every \(n,d\) with \(N\ge5\).
Put \(s=\min(n,\log(d(n+2)))\).
There are computable constants depending only on the indicated parameters such that
\[
 \begin{split}
 E\le m&\quad\Longrightarrow\quad
      \log^+D_{n,d}\le C(k,b,m)\sqrt{ns},\\
 E\le m^{1-\varepsilon}&\quad\Longrightarrow\quad
      \log^+D_{n,d}\le C(k,b,m,\varepsilon)s\log(en/s)
                     \qquad(0<\varepsilon<1).
 \end{split}                                                          \tag{4}
\]
Finite columns realizing these bounds with the constants increased by one exist.
There is no bound asserted on their support or denominator.

In particular take \(d_n=n+2\).
The first line gives \(O(\sqrt{n\log(n+2)})\), the second \(O(\log^2(n+2))\).
For either line, existence of a suitable \(m\) with the corresponding error bound is equivalent to individual finiteness.
A common \(m\) at fixed \(k,b\) gives the uniform version, also for a single fixed original group, with explicit transfer both ways.
One may take \(\varepsilon=1/2\) by increasing \(m\) when testing existence.
The zero input requires no test.
All groups used for torsion-free inputs remain torsion-free.
No assertion here gives these approximations on all such inputs without the hypothesis on \(E\).

### A bound for all small moment orders

For either version of \(T\), write \(g_i\) for the positive factors and \(\Lambda_q(w)=\prod_i\|g_i(w)\|_q\) as in C2923, with \(\|U\|_q=(\mathrm t |U|^q)^{1/q}\).
Then
\[
          0<p\le1,\quad w\ge k^2(1+b^2)p
                     \quad\Longrightarrow\quad \Lambda_{kp}(w)\le E . \tag{5}
\]
Consequently at \(E\le m\) there is a computable \(C=C(k,b,m)\) with
\[
   \mathrm t |Z_n|^p\le (n+2)^C\exp(Cnp^2)
                                  \qquad(0<p\le1,\ n\ge1).            \tag{6}
\]
In particular a polynomial bound at \(p=1/\sqrt n\) is necessary and sufficient for \(E\le m\) at the same \(m\).

## Argument

### Passing to a single column

Including a group in a larger one preserves the trace laws of the original matrices by decomposition into right cosets.
For \(G\) originally trivial the formulas for the two constructions also preserve all traces after enlarging the base, by the induced inclusion of the wreath products.
The base group used for \(J\) is now nontrivial.
Every nonidentity element of the direct sum of its sites has infinitely many conjugates by shifting its finite support.
For an element with nonzero shift \(q\), conjugating by a fixed nonidentity lamp placed arbitrarily far away creates a pair of nontrivial entries at sites \(i,i+q\) outside the original support.
These give infinitely many conjugates as well.
The shift has infinite order.
Thus the internal group hypothesis of C2870 v2 holds.

The projection \(P\) onto the closure of the range of \(Y^*\) has trace at most one by polar decomposition.
Multiplying on the right by \(I-P\) shows
\[
       \|Z-XY\|_2^2\ge\|Z(I-P)\|_2^2
                    =\|Z\|_2^2-\mathrm t(P Z^*Z P).
\]
The last trace subtracted is at most \(d\int_0^{1/d}s_n(t)^2\,dt\) by the positive spectral cut of C2870 v2.
Indeed it is at most \(u+\mathrm t(Z^*Z-u I)_+\) for every \(u\ge0\), and we use the cutoff for the first trace unit.
For \(v^*v=1\) and \(X=Zv,Y=v^*\), the squared error is exactly \(\|Z\|_2^2-\|Zv\|_2^2\).
The first-column assertion in C2870 v2 (1) approaches this spectral upper bound for \(\|Zv\|_2^2\), applying it first to the integral \(m^n Z_n\) and rescaling.
The resulting \(v\) is dyadic and can be cleared as stated.
To approximate a rational column \(Zv\) by a dyadic one, approximate its finitely many coefficients and use \(\|(X-Zv)v^*\|_2=\|X-Zv\|_2\).
This proves (2) in all the stated conventions.

For \(0<p\le2\) this gives
\[
                  D_{n,d}\le d^{1/p-1/2}\|Z_n\|_p.                   \tag{7}
\]
In fact above the trace parameter \(1/d\) the decreasing function \(s_n\) is at most \(d^{1/p}\|Z_n\|_p\), so use that bound on the power \(2-p\) in the integral.

### Recovering the radius

For every \(r>\max(m,\rho)\), the argument for C2923 (3) gives a fixed \(p\in(0,1]\) with \(\limsup_j\|T^j\|_p^{1/j}\le r\).
Indeed the logarithm of \(\Lambda_{kp}(r-m)\) tends to the value \(\Phi(r-m)<\log r\) in [C2922 (2)](Yin_C_A2922_v1.md#statement).
For any \(r'>r\), summing the \(p\)-moments for blocks \(0\le j\le n\) gives \(\|Z_n\|_p\le C_{r',p}(r'/m)^n\), since \(r'>m\).
Use (7) and \(\log d_n=o(n)\), then let \(r',r\) decrease to \(\max(m,\rho)\) for the upper bound in (3).

If \(\rho>m\), take \(m<a<\rho\).
By the singular root convergence of [C1505](Yin_C_A1505_v1.md#statement) as in C2923 (3), a fixed positive mass of \(|T^n|^{1/n}\) lies above \(a\) for all sufficiently large \(n\).
The block \(A_n\) is always present.
Removing \(1/d_n\) in (2) leaves at least half that mass eventually, at singular values greater than \((a/m)^n\).
This gives the lower bound as \(a\) increases to \(\rho\).
It also makes \(\mathrm t|Z_n|^{1/\sqrt n}\) grow at least as a positive constant times \((a/m)^{\sqrt n}\).
If \(\rho\le m\) the lower bound in (3) is immediate.
The cutoff \(\rho\le m\) is equivalent to \(E\le m\) by [C2922 (4)](Yin_C_A2922_v1.md#statement) and C2923.

### The second-order cost and the logarithmic decrease

Use
\[
  h_w(x)=\log(1+x/(w+x^2))\quad (x>0,\ w\ge0),\qquad h_w(0)=0 .
\]
Then \(\Phi(w)=\mathrm t h_w(H)=\sum_i\mathrm t\log g_i(w)\) for positive \(w\) by C2922 and C2923, and \(\mathrm t h_0(H)=\log E\).
For \(0<x\le b^2,\ w>0\),
\[
 \begin{split}
 h_0(x)-h_w(x)
    &=\log\left(1+\frac{w}{x(x^2+x+w)}\right)
       \ge\frac{w}{(1+x)(w+x^2)},\\
 h_w(x)^2&\le\frac{x^2}{(w+x^2)^2}\le\frac1{w+x^2}.
 \end{split}
\]
The lower bound uses \(\log(1+v)\ge v/(1+v)\).
Thus on the entire spectrum, including zero,
\[
                  w h_w^2\le(1+b^2)(h_0-h_w).                          \tag{8}
\]

Let \(F=I+B(w+H^2)^{-1}B^*\).
Each scalar \(g_i\) lies between one and the \(i\)-th diagonal of \(F\), before moving to independent copies.
By the tail comparison for compressions in C2923 and polar decomposition, \(\log g_i\) is bounded above by \(1/(2\sqrt w)\) since \(x/(w+x^2)\le1/(2\sqrt w)\), and
\[
                    \mathrm t(\log g_i)^2\le \mathrm t h_w(H)^2 .
\]
Indeed \(F\) has logarithm with the same trace law as \(h_w(H)\), and the function \((\log x)^2\) is increasing on \([1,\infty)\).

Suppose \(w\ge k^2(1+b^2)p,\ 0<p\le1\).
Then \(0\le kp\log g_i\le1\).
On this interval \(e^u\le1+u+u^2\), by the power series and \(e-2<1\).
Using \(\log v\le v-1\) on the scalar trace of \(g_i^{kp}\), we get
\[
       \log\Lambda_{kp}(w)
           \le\Phi(w)+kp\sum_i\mathrm t(\log g_i)^2
           \le\Phi(w)+k^2p\,\mathrm t h_w(H)^2
           \le\log E
\]
by (8).
This proves (5), with the inequality automatic when \(E\) is infinite.

### Finite powers on a moving circle

We give details on the uniformity of the constants.
For \(1/n\le w\le 1+k^2(1+b^2)\) put \(r=m+w,\ r'=m+w/2\).
Suppose \(0<p\le1\) and \(\Lambda_{kp}(w)\le r\).
By C2923 (8), using scalar probability trace to compare the orders \(p,kp\), this supplies the circle bound for either version.
Then for a computable constant \(C_0=C_0(k,b,m)\),
\[
       \mathrm t|Z_n|^p\le(n+2)^{C_0}\exp(npw/m).                     \tag{9}
\]
In fact apply C2923 (13)–(15) through each power \(j\le n\), using \((n+2)^3\) samples even for \(j<n\).
The error estimate there for degree at most \(j\) is bounded by
\[
       \left(A(1+2n)^h\right)^{n+1}
                            \frac{\exp(-u)}{1-\exp(-u)},\qquad
                   u=\frac{(n+2)^3}{2n(m+1)},
\]
since \(w/(2(m+w))\ge1/(2n(m+1))\).
Here \(A,h\) are the computable constants of C2923 (12).
This is at most one beyond a computable starting point, using for instance \(\log(1+2n)\le2\sqrt{1+2n}\).
The remaining factors in (15) there are bounded by a fixed polynomial in \(n+2\), except for the normalization factor \((r/m)^{jp}\le\exp(npw/m)\).
This uses the fixed upper bound on \(r\), the bound \(A(1+n)^h\) at \(r\), and \(p\le1\).
Summing over \(j\) costs at most \(n+1\), also allowing the identity block.
Earlier powers have a uniform computable bound from the coefficient sum of the defining matrix.
This proves (9).

If \(E\le m\), take \(w=k^2(1+b^2)p+1/n\), and apply (5) and (9).
This proves (6) and the missing polynomial implication at \(p=1/\sqrt n\).

### The two estimates

If \(\log(d(n+2))\ge n\), use \(X=0\) in (1).
The norm bound for \(T\) and \(\dim Z_n\le(n+1)l\) give both lines of (4), since \(s=n\).
Otherwise take \(p=\sqrt{s/n}\).
By (6) and (7) at \(E\le m\),
\[
            \log^+D_{n,d}\le C_1\big(s/p+np\big)
                                   =2C_1\sqrt{ns}.
\]

For the second line take \(w=s/n,\ p=c/\log(en/s)\) with \(0<c\le1\) depending on \(k,b,\varepsilon\).
Since \(1\le g_i(w)\le1+b^2/w\), one has
\[
     kp\log g_i(w)\le kc(1+\log(1+b^2))\le-\log(1-\varepsilon)
\]
by taking \(c\) small enough.
Thus \(e^u\le1+u/(1-\varepsilon)\) throughout this range.
The same trace estimate as for (5) gives
\[
          \log\Lambda_{kp}(w)\le\Phi(w)/(1-\varepsilon)
                                \le\log E/(1-\varepsilon)\le\log m.
\]
Use (9) and (7) to conclude
\(\log^+D_{n,d}\le C_2(s/p+nw)\le C_3 s\log(en/s)\).
This proves (4).
Since all bounds have a strictly positive scale, increasing the constants by one accommodates the infimum in the finite-column description.

Finally, \(\mathcal P_G(B)\ge-F\) gives \(\log E\le k\log(1+b^2)+2F\).
Hence one common \(m\) making either hypothesis of (4) true can be chosen from \(k,b,F\) and the desired \(\varepsilon\).
Conversely either estimate at \(d=n+2\), even only along an unbounded subsequence for each input with a common \(m\), gives \(E\le m\) by (3), whence \(\mathcal P_G(B)\ge-\tfrac12\log m\).
This proves the individual and uniform transfers.

## Current assessment

[Selected decision](#decision-reviewed-single-column)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite coefficient approximation, subexponential multiplicities, uniform bounds at the original threshold and with slack, and the moment test at inverse square root order. |
| argument | [Argument](#argument) | Spectral cutting and realization of the first column, root limit, logarithmic decrease, moving circle and explicit transfer for individual and uniform lower bounds. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The two integral constructions, comparison of radii, estimates (6)–(15) and the argument for the decreasing order limit. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Determinant cutoff, torsion-free extensions and mean logarithms of the positive factors. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Internal group condition, upper spectral interval and simultaneous finite dyadic approximation in (1). |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak convergence to the radial Brown law for singular roots of powers. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Approximation of tensor powers from the arithmetic height question and spectral cutting in its proof of (2). |

### Decision reviewed-single-column

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:23 |
| status | proved |
| reason | I accept (1)–(9) after R2915. The coefficient infimum captures the exact radius even at the boundary, and the moment correction uses the full decrease of the logarithm. The uniform error bounds do not control the support or denominator of the column. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite coefficient approximation, subexponential multiplicities, uniform bounds at the original threshold and with slack, and the moment test at inverse square root order. |
| argument | [Argument](#argument) | Spectral cutting and realization of the first column, root limit, logarithmic decrease, moving circle and explicit transfer for individual and uniform lower bounds. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The two integral constructions, comparison of radii, estimates (6)–(15) and the argument for the decreasing order limit. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Determinant cutoff, torsion-free extensions and mean logarithms of the positive factors. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Internal group condition, upper spectral interval and simultaneous finite dyadic approximation in (1). |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak convergence to the radial Brown law for singular roots of powers. |
| support | [C2869](Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) | Approximation of tensor powers from the arithmetic height question and spectral cutting in its proof of (2). |
| review | [R2915](../audits/reviews/Yin_R_A2915_v1.md#finding) | Independent review of both choices of sites and powers, the dyadic column, the regularization, uniform estimates and transfer of all lower-bound quantifiers. |
