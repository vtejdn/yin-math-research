---
author: Yin
---

# Reaching the determinant by one translation at a time with decreasing energy

At a matrix over a torsion-free group, choose two columns, possibly equal, and one translate.
Subtract a small multiple of the translated column from the other, proportional to their current inner product.
Also balance the energies of pairs of columns by reciprocal scalar factors.
We prove that sweeps of these operations reach the determinant infimum in the limit.
Each individual operation decreases the sum of squares unless it makes no change.
There are no auxiliary group letters.
The diagonal step within a single column is where infinite order is used.

I developed this result on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In [C1319](Yin_C_A1319_v1.md#statement) large intermediate norms are controlled by following a path with rotations and dilations in a free extension.
Here a different path permits monotone updates on the original group.
One issue with a local rule is that retaining a finite set of Fourier coefficients need not be bounded in operator norm uniformly in that set.
We compare the trajectories in trace \(L^2\), using a one-sided estimate that only needs an approximation to the **reference** trajectory.

## Statement

### Updates

Let \(G\) be torsion-free with a finite marking.
Use left convolution, the canonical group trace \(\tau\) and its **summed** extensions \(\mathrm t\).
Call a bounded matrix over \(\mathcal N(G)\) real when it preserves the real subspace in the group basis.
For a real matrix \(Z\) with \(n\ge1\) columns put
\[
        T_Z=Z^*Z,\qquad E(Z)=\|Z\|_2^2=\mathrm t T_Z,\qquad
        d(Z)=\exp\left(\tfrac1n\mathrm t\log T_Z\right).
\]
Here \(d(Z)\) counts the kernel and \(\exp(-\infty)=0\).
Use \(\|\cdot\|\) for the operator norm.
For group ring matrices \(E\) sums the squares of all coefficients.

Take \(h>0\) with \(h E(Z)\le1/8\) initially.
Write \(z_i\) for the current columns.
A sweep of radius \(l\) uses the following directions once each, in any order, with the data recalculated immediately before each operation.

* For each ordered \(i,j\) and each distinct group element \(g\) in the word ball of radius \(l\), omit only \(i=j,\ g=e\).
  Use
  \[
               b=\tau(z_j^*z_i g),\qquad z_j\gets z_j-h b\, z_i g . \tag{1}
  \]
* For each \(i<j\) use the old energies \(p=\|z_i\|_2^2,\ q=\|z_j\|_2^2\) and put
  \[
           a=(p-q)/n,\qquad
                  z_i\gets (1-ha)z_i,\quad z_j\gets z_j/(1-ha).     \tag{2}
  \]

Every step is right multiplication by a bounded invertible matrix with logarithmic determinant zero.
It preserves \(d\), never increases \(E\) and decreases \(E\) strictly for every nonzero update.
All operations preserve rational group ring entries when \(h\) is rational.

### Convergence and the determinant

Start at any bounded real \(X\) as above, with any finite output height.
Let \(N_l\) count the directions in one sweep.
For each \(l\) restart at \(X\), using one step size \(h_l\) throughout that run, subject to
\[
        h_l E(X)\le1/8,\qquad h_l(1+N_l)^2\to0 .
\]
Count a whole sweep as time \(h_l\).
For a given time \(t\ge0\), let \(Z_l(t)\) be the matrix after \(\lfloor t/h_l\rfloor\) sweeps.
Then \(Z_l\to Y\) in trace \(L^2\) uniformly on bounded time intervals, where
\[
      Y(0)=X,\qquad \dot Y=-Y\left(T_Y-\tfrac1n E(Y)I\right).          \tag{3}
\]
The bounded solution used here is explicit below.
In particular
\[
       \boxed{\quad \inf E(Z)/n
              =\lim_{t\to\infty}\lim_{l\to\infty} E(Z_l(t))/n
              =d(X).\quad}                                         \tag{4}
\]
The infimum uses all finite lists of allowed operations starting at \(X\), with rational positive steps obeying the bound at each step.
It is unchanged if one requires complete sweeps with \(h_l\) from any one such rational sequence.
These statements include singular \(X\) under the convention for \(d\).
For an integral \(X\) with trivial kernel one has \(d(X)=\exp(2\mathcal P_G(X)/n)\).
For rectangular inputs \(\mathcal P_G\) uses the summed trace on the input side, equivalently padding to square by zeros and omitting zero.

For integral \(X\) of fixed shape, bounded coefficient sum in absolute value and bounded word lengths at bounded marking size, the convergence on each bounded time interval is uniform over these data whenever the step conditions hold uniformly.
Given such bounds, a rational time horizon and a positive rational tolerance, a sufficient radius and a sufficient upper bound on \(h_l(1+N_l)^2\) for the trace \(L^2\) error are computable.
This concerns finite times and does not give a rate for the outer limit in (4).

## Argument

### Each individual step

Use [the bounded determinant product law](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), [triangular determinants](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) and [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables).
The coefficient \(b\) is real since the columns are real.
In (1) the multiplier is \(I-h b E_{ij}g\) in matrix units, and \(|h b|\le h E(Z)\).
For \(i\ne j\) this is a shear, with determinant one.
For \(i=j\), \(g\) has infinite order, so \(\tau(g^k)=0\) for every \(k\ge1\).
The norm convergent logarithm series for \(1-h b g\) gives \(\tau\log|1-h b g|=0\) by taking real parts in the spectral calculus of the unitary.
In (2) the scalars are positive reciprocals.
For each multiplier \(B\), passing from \(B^*(T_Z+\epsilon)B\) to \(B^* T_Z B\) gives \(d(ZB)=d(Z)\).
Indeed the logarithmic trace for the former is unchanged by multiplicativity.
It is squeezed between the regularized traces at \(T_{ZB}\) with \(\epsilon\) multiplied by the lower and upper scalar bounds of \(B^*B\), using the ordering of spectral quantiles under positive order.
The latter follows by intersecting the high and low spectral subspaces as in [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

In (1) the energy decrease is
\[
                        h b^2(2-h\|z_i\|_2^2).
\]
In (2) it is
\[
            h a(2-ha)\left(p-\frac{q}{(1-ha)^2}\right).
\]
Here \(|(1-ha)^{-2}-1|\le3h|a|\) by \(|ha|\le1/8\) and the difference of squares.
Thus the expression in parentheses has the sign of \(a\) for \(a\ne0\), differing from \(na\) by at most \(3h E(Z)|a|\).
This proves all individual assertions and preserves the step condition.

### The reference curve

Put \(T=T_X\), and for \(r\ge0\) use the positive scalar
\[
            C(r)=\exp\left(\tfrac1n\mathrm t\log(I+rT)\right).
\]
Choose \(r=r(t)\) by \(t=\int_0^r(2C(s))^{-1}\,ds\).
This defines all times since \(1\le C(r)\le1+r\|T\|\).
In particular \(2t\le r(t)\le (e^{2Kt}-1)/K\) for any \(K\ge\max\{1,\|T\|\}\).
Set
\[
                   Y(t)=X\sqrt{C(r)}(I+rT)^{-1/2}.
\]
It is real by real polynomial approximation.
Differentiating under the trace gives
\[
          E(Y)/n=C(r)\,\mathrm t(T(I+rT)^{-1})/n=C'(r).
\]
Since \(\dot r=2C(r)\), differentiation of \(Y\) proves (3).
All functions being differentiated are smooth on the compact spectral and time intervals in each calculation.
With \(H_Y=T_Y-E(Y)I/n\), we have
\[
             \frac{d}{dt} E(Y)=-2\|H_Y\|_2^2 .
\]
This follows from the trace product rule and \(\mathrm t H_Y=0\).
The multiplier from \(X\) to \(Y\) has determinant one by its formula.
Consequently by scalar Jensen in the normalized trace, for \(t>0\),
\[
  d(X)\le \frac{E(Y(t))}{n}
       \le\frac{C(r)}{r}
       =\exp\left(\tfrac1n\mathrm t\log(T+r^{-1})\right)
       \le\exp\left(\tfrac1n\mathrm t\log(T+(2t)^{-1})\right).      \tag{5}
\]
The right side tends to \(d(X)\) by monotone convergence after subtracting from a constant for \(t\ge1\).
Hence it suffices to approximate this curve at finite times.

### The first-order term of a sweep

Use the real Hilbert space of real size-\(n\) matrices in trace \(L^2\), with inner product \(\mathrm t(B^*C)\).
Let \(P_l\) be the orthogonal projection onto matrices supported on the word ball of radius \(l\) with zero summed trace.
This is entrywise Fourier restriction followed by removal of the scalar part.
It preserves selfadjoints since the ball is symmetric.

At fixed input \(Z\), the sum of the first-order terms divided by \(h\) is
\[
                            -Z P_l T_Z .                             \tag{6}
\]
Indeed \(b=\langle T_Z,E_{ij}g\rangle\) by selfadjointness of the Gram matrix.
All these matrix group elements form an orthonormal list.
In the remaining scalar diagonal the first-order directions are the differences \(E_{ii}-E_{jj}\).
The sum of these differences weighted by \((p_i-p_j)/n\), \(p_i=\|z_i\|_2^2\), is \(\operatorname{diag}(p_i)-E(Z)I/n\).
This also covers \(n=1\) with an empty sum.

Write \(N=N_l\) and take \(B\ge\max\{1,\|X\|_2\}\).
One sweep from a reachable \(Z\) gives
\[
             Z_{\rm new}=Z-h Z P_l T_Z+E_1,\qquad
                   \|E_1\|_2\le C_B h^2(1+N)^2 .                    \tag{7}
\]
We give details to separate the estimate from any operator norm bound on \(Z\).
On the trace \(L^2\)-ball of radius \(B\) the coefficients \(b,a\) have absolute value at most \(B^2\) and Lipschitz constant at most \(4B\) by Cauchy–Schwarz.
Each first-order vector field has norm at most \(B^3\) and Lipschitz constant at most \(5B^2\).
Indeed the corresponding fixed right matrices \(E_{ij}g\) and \(E_{ii}-E_{jj}\) have norm one.
The only nonlinear step remainder comes from the reciprocal in (2) and is at most \(2 h^2 B^5\) in trace \(L^2\).
Each operation moves by at most \(2h B^3\) using \(|ha|\le1/8\).
All intermediate matrices stay in the ball by energy descent.
Comparing the successive first-order terms with their values at \(Z\) proves (7), for example with \(C_B=12B^5\).

### Comparison in the trace Hilbert space

Fix a time horizon \(b_0>0\).
On it \(\|Y(t)\|\) and \(\|H_Y(t)\|\) have a common bound \(L\ge1\).
For \(0<\delta<1\), at all sufficiently large radii and at each such time there is a real selfadjoint \(Q\) with
\[
        P_l Q=Q,\qquad \|Q-H_Y\|_2\le\delta,\qquad \|Q\|\le4L .       \tag{8}
\]
To see this at a single time, approximate \(H_Y\) in trace \(L^2\) by a real selfadjoint group ring matrix \(A_0\) using finite Fourier sums.
Clipping \(A_0\) to \([-L,L]\) by spectral calculus costs at most \(\|A_0-H_Y\|_2\).
Indeed if \(A_1\) is the clipped matrix, then
\(\mathrm t((A_0-A_1)(H_Y-A_1))\le0\) by the two spectral tails and \(-L\le H_Y\le L\).
Expansion of the squared distance proves the cost bound.
Approximate the clipping function on the spectrum of \(A_0\) uniformly by a real polynomial, and subtract the normalized trace.
This last operation is an orthogonal projection in trace \(L^2\) and increases the operator norm by at most a factor two.
Using strict tolerances first, continuity and a finite covering of the time interval give (8).

At time \(t\), abbreviate \(P=P_l,\ \Delta=Z-Y(t)\) and \(W=P T_Z-Q\).
Then
\[
 \begin{split}
 \langle\Delta,Z P T_Z-Y H_Y\rangle
   &=\mathrm t(\Delta^*\Delta Q)
                  +\mathrm t(\Delta^*Z W)
                  +\mathrm t(\Delta^*Y(Q-H_Y)),\\
 \mathrm t(\Delta^*Z W)
   &=\|W\|_2^2-\mathrm t((P T_Y-Q)W)-\mathrm t(Y^*\Delta W).
 \end{split}
\]
For the second identity use \(\Delta^*Z=T_Z-T_Y-Y^*\Delta\), selfadjointness of the Gram matrices and \(P W=W\).
The leading square controls the two following terms even if the operator norm of \(P T_Z\) is large.
Indeed \(P T_Y=P H_Y\), so the second line is at least
\[
          \|W\|_2^2-(\delta+L\|\Delta\|_2)\|W\|_2
                    \ge -(\delta+L\|\Delta\|_2)^2/4 .
\]
The remaining terms on the first line are bounded below by
\(-4L\|\Delta\|_2^2-L\delta\|\Delta\|_2\).
Thus
\[
       \langle\Delta,Z P T_Z-Y H_Y\rangle
                     \ge -C_L(\|\Delta\|_2^2+\delta^2),              \tag{9}
\]
for example with \(C_L=6(L+1)^2\).
No bound on the number of directions occurs here.

### Time and radius limits

Let \(D_j=\|Z_l(jh)-Y(jh)\|_2^2\) with \(h=h_l\), and choose \(B\) as in (7).
Take bounds \(M_1,M_2\ge1\) for the trace \(L^2\)-norms of the first and second time derivatives of \(Y\) on this interval.
For \((j+1)h\le b_0\), (7) and the Taylor estimate in (3) give
\[
            D_{j+1}\le(1+2 C_L h)D_j
                           +2 C_L h\delta^2+C' h^2(1+N)^2 .        \tag{10}
\]
Indeed the linear term in the increment is controlled by (9) with sign reversed and factor \(2h\).
The remaining inner product costs at most \(4B(C_B+M_2)h^2(1+N)^2\) by \(\|\Delta\|_2\le2B\).
Use the actual displacement in the squared term, at most \((2B^3 N+M_1)^2 h^2\).
Thus one may take \(C'=4B(C_B+M_2)+(2B^3+M_1)^2\).
Since \(D_0=0\),
\[
        D_j\le b_0 e^{2C_L b_0}
                       \left(2 C_L\delta^2+C' h(1+N)^2\right).
\]
Between endpoints allow another \(h M_1\) in distance.
First make \(\delta\) small, then increase the radius and reduce the step as stipulated.
This proves the convergence.
Every finite trial has energy at least \(n d(X)\) by the individual determinant assertion and Jensen.
Equation (5) now proves (4), including the restriction to sweeps.

### Uniformity at a finite time

For the uniform assertion take \(K\) from the coefficient bound and put \(L_0=\sqrt{K} e^{K b_0}\).
Then \(\|Y\|\le L_0\) and \(\|H_Y\|\le L_0^2\), so use \(L=L_0^2\).
By (3), \(\|\dot Y\|\le L_0^3,\ \|\dot H_Y\|\le4L_0^4,\ \|\ddot Y\|\le5L_0^5\).
For \(M_1,M_2\) multiply the respective operator bounds by \(\sqrt n\).

For (8) use \(T_Y=C(r) T(I+rT)^{-1}\).
Write the inverse as
\[
           (I+rT)^{-1}
                  =H^{-1}\sum_{a\ge0}\left(I-(I+rT)/H\right)^a ,
                      \qquad H=e^{2K b_0}.
\]
The ratio has norm at most \(1-H^{-1}\).
The partial sum through index \(b\) therefore approximates \(T_Y\), after multiplication by \(C(r)T\), to within \(HK(1-H^{-1})^{b+1}\) in operator norm.
For an input of word lengths at most \(w\) the resulting approximation has length at most \(2w(b+1)\).
Subtract its normalized trace to obtain \(Q\).
Thus it suffices to choose the error less than \(\delta/(2\sqrt n)\).
Rational upper bounds can be used throughout, also in place of \(H\) in the series.
Together with (10) this gives the claimed finite choices.
There is no need to evaluate the reference curve when running the updates.

A bounded search on determinant variational formulae, tracial gradient flows, operator scaling and descent using separate coefficients supplied no additional input for this comparison.
A sweep with fixed large steps or an arbitrary greedy order outside the specified limiting scheme is not covered.

## Current assessment

[Selected decision](#decision-reviewed-correlation-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:28 |
| status | open |
| reason | The feedback updates, trace comparison and finite-time uniformity await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for arbitrary bounded real inputs, determinant convention and computable finite horizons for the stated integral families. |
| argument | [Argument](#argument) | Individual descent, the reference path, (5)–(10), clipping and uniform estimates. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible determinant multiplication on the regularizations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Determinant of a shear. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Spectral calculus and integration with the normal trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Comparison by intersection of the low and high subspaces. |

### Decision reviewed-correlation-descent

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:32 |
| status | proved |
| reason | The squared trace distance absorbs the large projected Gram term, and the error per unit time is bounded using just the column energies. R1274 verifies this comparison, including the two limits and the rectangular convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for arbitrary bounded real inputs, determinant convention and computable finite horizons for the stated integral families. |
| argument | [Argument](#argument) | Individual descent, the reference path, (5)–(10), clipping and uniform estimates. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible determinant multiplication on the regularizations. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#several-coordinate-blocks-and-normalized-traces) | Determinant of a shear. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Spectral calculus and integration with the normal trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Comparison by intersection of the low and high subspaces. |
| review | [R1274](../audits/reviews/Yin_R_A1274_v1.md#finding) | Complete independent review of (1)–(10), individual changes and uniform approximation at finite times. |
