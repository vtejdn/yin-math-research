---
author: Yin
---
# Sharp logarithmic bounds on a whole row section

The top logarithmic integral on a section has an upper bound with no additive error.
At the predicted rank its lower bound loses at most half the excess rank.
This gives an exact formula using just ranks and singular values of finite sections over a subgroup.

I found this comparison on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the two compressions of C1474](Yin_C_A1474_v1.md#bounded-sections) with [the first estimate of C1476](Yin_C_A1476_v1.md#a-finite-comparison).

## Statement

### Two finite bounds

Use [the whole row section of C1474](Yin_C_A1474_v1.md#a-whole-row-section).
Thus \(K\le G\) is a subgroup of a discrete group, \(X\) is an \(m\)-by-\(n\) group polynomial with scalar coefficients, and one may use affiliated coefficients over \(K\) when \(K\) is normal.
Let \(S\) consist of all group displacements together with \(1\), let \(\varnothing\ne P\subset K\backslash G\) be finite, and put \(p=|P|\), \(q=|PS|\).
Let \(Y\) have rows at \(P\) and columns at \(PS\), with blocks given by C1474 (1).
Assume just \(L_+(X)<\infty\), writing \(L_\pm\) for the integrals of the positive and negative parts of the logarithm on the positive singular spectrum.
Use regular traces summed on matrix diagonals.
For \(Z=X,Y\) write \(r_Z\) for rank and \(P_b(Z)\) for the integral of the logarithm on the largest mass \(b\) of the positive singular spectrum, splitting a threshold atom.
Thus \(P_0(Z)=0\), \(P_{r_Z}(Z)=\mathcal P(Z)\) with zero omitted.

Put \(r=r_X\), \(s=r_Y\).
Then \(L_+(Y)<\infty\), \(pr\le s\le qr\), and
\[
 \begin{array}{ll}
    pP_{b/p}(X)-\dfrac b2\log(s/b)\ \le\ P_b(Y)
                                           & (0<b\le pr),\\[4pt]
    P_b(Y)\ \le\ qP_{b/q}(X)               & (0\le b\le s).
 \end{array}                                                       \tag{1}
\]
At \(b=pr>0\) the subtracted term is at most \((s-pr)/2\).
Both bounds are sharp.

For instance, take any sequence of sections, even with varying subgroups, of a fixed \(X\) in the stated class with \(s/q\to r\).
Then
\[
                 \mathcal P_G(X)\ \ge\
                    \limsup\frac{\mathcal P_K(Y)}q .                 \tag{2}
\]
This test for lower bounds requires no control of \(q/p\).

### The limit at the predicted rank

Suppose \(K,X,S\) are fixed and there are sections with \(q/p\to1\).
Along any such net,
\[
  \lim\frac{P_{pr}(Y)}p
   =\mathcal P_G(X)
   =\inf_{\varnothing\ne P\ {\rm finite}}
      \left(\frac{P_{pr}(Y)}p+\frac r2\log\frac{s}{pr}\right).       \tag{3}
\]
Use zero correction at \(r=0\).
The correction in (3) lies between zero and \(r(q/p-1)/2\).

If \(\mathcal P_G(X)=-\infty\), then \(\mathcal P_K(Y)/p\to-\infty\).
Otherwise \(\mathcal P_K(Y)/p\to\mathcal P_G(X)\) holds exactly when the negative logarithmic integral on the **smallest** positive mass \(s-pr\) of \(Y\), divided by \(p\), tends to zero.
This criterion allows an infinite integral on that part.
In particular the uncut limit holds when \(r=m\).

## Argument

### Bounded coefficients

Use \(E,F\) for the selected row and column projections as in C1474.
Then \(EX=EXF\) and in these coordinates \(YY^*\) represents the compression of \(XX^*\).
The compression is a unital positive trace preserving map when the output trace is divided by \(p\).
Apply [C1476 (1)](Yin_C_A1476_v1.md#a-finite-comparison) to \(XX^*\) at mass \(b/p\).
The original logarithmic integral there is \(2P_{b/p}(X)\), while the output gives \(2P_b(Y)/p\), by polar decomposition.
The output rank for that trace is \(s/p\).
Multiplication by \(p/2\) gives the first line of (1).
The error estimate follows from \(\log u\le u-1\).

On the column space use the operator inequality
\[
        \log(X^*EX+\varepsilon I)\le\log(X^*X+\varepsilon I)
                    \qquad(\varepsilon>0)
\]
from the resolvent calculation in [C1474](Yin_C_A1474_v1.md#bounded-sections).
Compress to \(F\), where the left side becomes \(\log(Y^*Y+\varepsilon I)\).
Choose \(B\) to be the spectral weight of the top mass \(b\) for \(Y^*Y\) on this space, vanishing on the kernel.
Take the trace after multiplying by \(B\).
On the right the result is the integral of \(\log(\lambda+\varepsilon)\) against the measure
\[
         A\longmapsto
          \mathrm t_K\big(B^{1/2} F 1_A(X^*X) F B^{1/2}\big)
\]
in the selected coordinates.
This measure has mass \(b\) and is dominated by \(q\) times the trace distribution of \(X^*X\) since \(0\le B\le I\) and all site diagonals agree.
As \(b\le s\le qr\) by [C1474](Yin_C_A1474_v1.md#a-whole-row-section), the integral is at most \(q\) times the integral on the top positive mass \(b/q\) of that distribution.
This uses only that the shifted logarithm is increasing.
Decrease \(\varepsilon\) to zero and divide by two to prove the second bound, also at the endpoint.

### Passing to affiliated coefficients

By C1474 (2) for \(t=1\), \(L_+(Y)\) is finite.
The rank bounds follow also for these coefficients by dividing (2) there by \(\log t\) and sending \(t\) to infinity, using finite positive logarithms and dominated convergence.
For \(K\) normal make the coefficients bounded by the row cutoffs of [C1474](Yin_C_A1474_v1.md#affiliated-coefficients-and-the-negative-logarithm).
For each of \(X,Y\), write \(Z_j\) for the corresponding cutoffs of \(Z\).
They are left projection multiples with trace defects \(d_j\to0\).
At every positive threshold the upper spectral tail of \(Z_j\) is between the corresponding tail of \(Z\) and that tail minus \(d_j\).
Hence \(r_{Z_j}\to r_Z\).
Writing \(\mu_u(Z)\) for the decreasing singular values, inversion of the tail inequalities gives
\[
           \mu_{u+d_j}(Z)\le\mu_u(Z_j)\le\mu_u(Z)
\]
at continuity points of the quantiles.
For fixed \(b<r_Z\), the logarithms on \(0<u<b\) converge almost everywhere, their positive parts are dominated by an integrable function and the singular values are eventually bounded below by a fixed positive number there.
This proves \(P_b(Z_j)\to P_b(Z)\).
Use the bounded proof first for strict inequalities on the mass endpoints.
Then approach each endpoint from below on the original matrices, using left continuity of the integral with values in \([-\infty,\infty)\) by integrability of its positive part.
This proves (1).

### Sharpness and limits

For the lower bound take the averaging projection on a finite cyclic group of order \(l\) with \(K=1\).
For \(p\) row sites one has \(q=l,\ r=1/l,\ s=1\), and the section has one positive singular value \(\sqrt{p/l}\).
Equality holds at \(b=p/l\).
Taking \(p=l-1\) and \(l\to\infty\) also makes the ratio of the error to the excess rank tend to \(1/2\).
For the upper bound take \(X=1\).

Taking \(b=s\) in the upper bound proves (2) by left continuity at \(r\).
Taking \(b=pr\) in both bounds, the upper bound divided by \(p\) is \((q/p)P_{pr/q}(X)\), which converges to \(\mathcal P_G(X)\) when \(q/p\to1\).
The lower bound supplies the correction in (3) for every finite \(P\), and the correction tends to zero along the net.
This proves both equalities, including the case of infinite negative logarithm.

If \(r>0\), the positive logarithm on the bottom mass \(s-pr\) is at most
\[
        \frac{s-pr}{s} L_+(Y)
             \ \le\ \frac{s-pr}{2s}\,q\Phi_G(X;1)
\]
by monotonicity of the singular values and C1474 (2), where \(\Phi_G(X;1)=\mathrm t_G\log(I+X^*X)\).
After division by \(p\) this tends to zero since \(pr\le s\le qr\).
Adding the bottom part to (3) proves the stated criterion and the divergence assertion.
For \(r=0\) every section has rank zero, and for \(r=m\) one has \(s=pr\) by row count.

## Current assessment

[Selected decision](#decision-reviewed-sharp-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:47 |
| status | open |
| reason | The two inequalities and their limiting conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp bounds on upper logarithmic integrals for a whole row section, rank coverage and the exact bottom mass criterion for convergence. |
| argument | [Argument](#argument) | Apply the weighted logarithm inequality to the row Gram matrix, compare shifted column logarithms against a spectral weight and pass to affiliated coefficients by rank cutoffs. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Row and column representations, operator logarithm comparison, rank and positive logarithm bounds and row cutoffs. |
| dependency | [C1476](Yin_C_A1476_v1.md#decision-reviewed-positive-mass) | Weighted logarithmic inequality (1) at a prescribed mass under a trace preserving positive map. |

### Decision reviewed-sharp-sections

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:49 |
| status | proved |
| reason | I accept both bounds. The row estimate controls the predicted mass and the column estimate transfers a section lower bound at its full covered rank. No denominator is required. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp bounds on upper logarithmic integrals for a whole row section, rank coverage and the exact bottom mass criterion for convergence. |
| argument | [Argument](#argument) | Apply the weighted logarithm inequality to the row Gram matrix, compare shifted column logarithms against a spectral weight and pass to affiliated coefficients by rank cutoffs. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Row and column representations, operator logarithm comparison, rank and positive logarithm bounds and row cutoffs. |
| dependency | [C1476](Yin_C_A1476_v1.md#decision-reviewed-positive-mass) | Weighted logarithmic inequality (1) at a prescribed mass under a trace preserving positive map. |
| review | [R1434](../audits/reviews/Yin_R_A1434_v1.md#finding) | Independent inspection of both inequalities, the affiliated limit, the sharp constants, the rank coverage test and the convergence criterion. |
