---
author: Yin
---

# Comparing the two costs of a graph at every regularization scale

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) a delegated researcher for Yin on 30 December 2026 UTC tested the optimizer of [C2144](Yin_C_A2144_v1.md#the-original-matrix-and-the-graph) at a prescribed weight.
The distant coefficient test below rules out a uniform bound even for a fixed integral template on the integers with a gap.
I then compared the cost of the second block directly with the trace of that block of the original graph projection.
At a weight following the regularization there is a uniform bound on the **integral of the absolute error**, using just finite propagation for the estimate on the graph.

## Statement

### A weight depending on the scale

Use left convolution, regular trace \(\tau\) summed on matrix diagonals and a word length on a finitely generated group.
Take \(A\in M_k(\mathbb CG)\), with support of radius at most \(L\) about the identity, and \(D\ge\max(1,\|A\|)\).
For \(s\ge0\) put
\[
  \epsilon=e^{-s},\quad B_s=[A,\epsilon I_k],\quad
  Q_s=AA^*+\epsilon^2 I_k,\qquad
  P_s=B_s^* Q_s^{-1} B_s,\quad p_s=\tau(\epsilon^2 Q_s^{-1}).
\]
Write \(|U|_t^2=\sum_g e^{2t|g|}\|U_g\|_{\rm HS}^2\).
There are absolute constants \(a_0>0,\ C<\infty\) such that, if \(0<a\le a_0\) and a measurable choice \(t_s\ge0\) satisfies \(t_s L D\le a e^{-s}\), then
\[
                 \int_0^\infty \big(|P_s|_{t_s}^2-k\big)\,ds
                                  \le C a k .                        \tag{1}
\]
The integrand is nonnegative.
There is no hypothesis on ranks or determinant class in (1).

Now take an injective \(A\) and a word-hyperbolic group.
For a positive admissible weight \(t\) of C2144 use any of its normalized optimizers \(X_s B_s\) and put
\[
              h_s(t)=\epsilon^2 |X_s|_t^2,\qquad
              |X_s A|_t^2+h_s(t)=k.
\]
At every such weight
\[
        |h_s(t)-p_s|\le |P_s|_t^2-k.                                 \tag{2}
\]
The right side here is allowed to be infinite.
Thus under (1), with positive admissible \(t_s\),
\[
            \int_0^\infty |h_s(t_s)-p_s|\,ds\le Cak                  \tag{3}
\]
for every measurable selection of the costs.
In particular one can take a constant weight on each \([j,j+1)\), for instance the smaller of an admissible upper cutoff and \(a e^{-j-1}/(D\max(1,L))\).
At a fixed weight the measurable cost follows from monotonicity of \(|X_s|_t^2\) in C2144 before (14).

Since \(\int_0^\infty p_s\,ds=\tfrac12\tau\log(I+AA^*)-\mathcal P(A)\), (3) recovers determinant class by a **single** integral, and a uniform lower bound by a uniform bound on those integrals at bounded order and coefficient sum.
Here \(\mathcal P\) integrates the logarithm on the positive singular spectrum.
The formula follows by integrating the scalar regularizations at each positive spectral value and using injectivity and Tonelli.
The weight may vary with the group and the support radius.
The finite integral at each fixed positive weight from C2144 does not provide the bound with this varying weight.

### A distant coefficient

For an integral square with a two-sided inverse in \(M_k(\mathbb CG)\), use \(L\) equal to the maximum support length, \(D=\|A\|_{\ell^1}\) the sum of the absolute coefficients and \(M\) the largest number of distinct group elements in one column.
At any fixed positive admissible weight
\[
  \frac{tL}{4M D^2}-ks-\frac{9k}{2}
  \ \le\ \mathcal P(A)+\int_s^\infty h_u(t)\,du
  \ \le\ ktL+\frac{k}{2}\log(1+D^2/k).                              \tag{4}
\]
Hence on such families with \(k,D,\|A^{-1}\|\) bounded, the integrals starting at zero are uniformly bounded precisely when \(tL\) is bounded.
Indeed \(-k\log\|A^{-1}\|\le\mathcal P(A)\le k\log D\).
The inverse support can vary without a prescribed radius.
There is a fixed template over the integers for which the integral of the weighted cost beyond a growing depth tends to infinity for a sequence \(t\downarrow0\), while the true tail tends to zero, even allowing independent group translations of the rows and columns.

## Argument

### Testing both rows

Fix \(s,t\) in (2), and write \(Q=Q_s,\ W=Q^{-1/2}B_s,\ H=Q^{1/2}X_s^*X_sQ^{1/2}\).
The operator \(W\) has \(WW^*=I\), and \(H\) is boundedly invertible by C2144.
Write \(B_j,W_j\) for the two block columns of \(B_s,W\) respectively, \(D_j=W_j W_j^*\), and \(P_j=W_j^* W\) for the two block rows of \(P_s\).
Then \(D_1+D_2=I,\ \tau(D_2)=p_s,\ |P_j|_0^2=\tau(D_j)\).

Assume \(|P_s|_t<\infty\).
Take \(Y=B_j^*Q^{-1}\) in [C2144 (13)](Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows).
Here \(Y B_s=P_j\) and the last block of this product is \(\epsilon Y\), so the required weighted norm is finite.
Since \(Y^*Y=Q^{-1/2}D_jQ^{-1/2}\), cyclicity gives
\[
             \tau(D_jH^{-1})\le |P_j|_t^2 .
\]
On the other hand
\[
 |X_s B_j|_t^2\ \ge\ |X_s B_j|_0^2
       =\tau(D_j H)\ \ge\ 2\tau D_j-|P_j|_t^2
       =\tau D_j-\big(|P_j|_t^2-|P_j|_0^2\big).
\]
The last inequality traces \(H+H^{-1}\ge 2I\) against \(D_j\).
The weighted quantities on the left sum to \(k\), as do the traces \(\tau D_j\).
The two lower bounds give (2), even with the two separate errors on the respective sides.
This is the only optimizer input to (3).

### Finite propagation of approximations to the projection

Use the seminorm
\[
              [U]_t^2=|U|_t^2-|U|_0^2 .
\]
It is the coefficient Hilbert norm with weights \(e^{2t|g|}-1\) on the squares.
If \(L=0\) all the projections are supported at the identity, giving (1).
Assume \(L>0\).

For a parameter \(u\ge0\) write \(\eta=e^{-u},\ \delta=\eta/D\).
For \(T=AA^*\) or \(A^*A\) consider the diagonal functions \(F_u(T)=\eta^2(T+\eta^2 I)^{-1}\) and
\[
        F'_u(T)=-2\eta^2 T(T+\eta^2 I)^{-2},\qquad
        J_u=\eta(AA^*+\eta^2 I)^{-1}A .
\]
For \(U=F_u(T), F'_u(T), J_u\) one has, with an absolute constant,
\[
           [U]_t^2\le C(t L/\delta)|U|_0^2
                      \qquad(0\le tL\le a_0\delta).                 \tag{5}
\]
To see this take a positive integer \(j\) and the polynomial \(T_j\) given by \(T_j(\cos\theta)=\cos(j\theta)\).
The cosine recurrence gives \(T_j(\cosh x)=\cosh(jx)\) as well.
Form
\[
  R_j(x)=\frac{T_j(1+2\delta^2-2x/D^2)}{T_j(1+2\delta^2)},\qquad
  f_j(x)=(1-R_j(x))/x .
\]
Since \(R_j(0)=1\), \(f_j\) has degree at most \(j-1\).
On \([\eta^2,\eta^2+D^2]\), \(|R_j|\le 2 e^{-j\delta}\) by
\(\operatorname{arcosh}(1+2\delta^2)=2\operatorname{arsinh}\delta\ge\delta\) for \(0<\delta\le1\).
Using \(f_j\) in place of each inverse gives an approximation supported within \(4jL\).
The unweighted norm of the error is at most \(8e^{-j\delta}|U|_0\).
Indeed the error is left multiplication of \(U\) by the residual polynomial evaluated at \(T+\eta^2 I\), with residual \(R_j\) for one inverse and \(2R_j-R_j^2\) for the square.
Use \(T=AA^*\) in this calculation for \(J_u\).
This also bounds the unweighted tail past \(4jL\), with the trivial estimate for \(j=0\).
Integrating tails against \(2t e^{2tr}\,dr\) therefore bounds \([U]_t^2\) by
\[
     C |U|_0^2 \int_0^\infty 2t e^{2tr-\delta r/(2L)}\,dr
                  \le C' (tL/\delta)|U|_0^2
\]
for \(a_0=1/16\), proving (5).
The estimate is unchanged for the adjoint by symmetry of word length.

### Summing the changes of the diagonal

The diagonal entries in block form of \(P_s\) are \(I-F_s(A^*A)\) and \(F_s(AA^*)\), and the other blocks are \(J_s,J_s^*\).
For \(T=AA^*\) the trace of \(F_u(T)(I-F_u(T))\) equals \(|J_u|_0^2\).
It is the same for \(T=A^*A\), by the polar decomposition and vanishing at zero.
It follows by differentiating \(F_u\) that
\[
       \int_0^\infty |J_u|_0^2\,du\le k/2,\qquad
       |F'_u(T)|_0^2\le 4|J_u|_0^2 .
\]
Thus (5) with \(t=t_s,\ u=s\) pays for both off-diagonal blocks in (1).

For the diagonal use \(F_s=F_0+\int_0^s F'_u\,du\).
Throughout this interval \(t_s L D e^u\le a e^{u-s}\).
Using (5) first on \(F_0\) and then on each derivative gives
\[
   [F_s(T)]_{t_s}\le C\sqrt a
       \left(e^{-s/2}\sqrt{k}+
                 \int_0^s e^{-(s-u)/2}|F'_u(T)|_0\,du\right).
\]
One can apply the triangle inequality on finite sets of coefficients and then increase those sets.
By Cauchy–Schwarz with the same exponential kernel, whose integral is two, the integral of the squared right side is at most \(C'a k\).
The seminorm ignores the constant identity.
This proves (1), and hence (3).

### Bounds at a prescribed weight

Return to (4) and keep the weight fixed.
Put \(C_s=X_s^*X_s\), \(V_s=\tau\log C_s\).
By [C2144 (13)–(14)](Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows), \(C_s\) is boundedly invertible,
\(V_u-V_s=2\int_s^u h_v(t)\,dv\) for \(u\ge s\), and
\[
 \tau\log(Y^*Y)+k-|YB_s|_t^2
       \le V_s\le -\tau\log(AA^*+e^{-2s}I_k)
\]
for a finite convolution test \(Y\) with boundedly invertible Gram matrix.
The choice \(Y=A^{-1}\) gives the lower bound \(-2\mathcal P(A)-e^{-2s}|A^{-1}|_t^2\).
The upper bound has limit \(-2\mathcal P(A)\) since \(AA^*\) is boundedly invertible and unitarily equivalent to \(A^*A\).
Consequently \(V_\infty=\lim_{u\rightarrow\infty}V_u=-2\mathcal P(A)\) and the middle term of (4) is exactly \(-V_s/2\).
Taking \(Y=(k/(k+D^2 e^{2tL}))^{1/2}I_k\) gives \(|YB_s|_t^2\le k\) and the upper bound in (4).

For the other direction choose a column \(j\) with a coefficient at distance \(L\) and put \(r=L/(4M)\).
Join the group elements of the column at distance at most \(2r\) from each other.
Let \(F\) be the column restricted to the connected component of the chosen element.
Every element of that component has length at least \(L-2r(M-1)\) since a simple path uses at most \(M-1\) edges.
Also \(1\le |F|_0=\|F\delta_e\|\le\|F\|\le D\) by integrality and the triangle inequality.
Write \(X=X_s\) and truncate its coefficients through radius \(r\) to obtain \(X_0'\).
The supports of \(X_0'F\) and \(X_0'(A_{\bullet j}-F)\) are disjoint, since multiplication on the left by an element of length at most \(r\) moves a point by at most \(r\).
The first support lies at lengths at least \(L-2r(M-1)-r\ge r\).
Projecting the \(j\)-th column of \(X A\) onto that support and then restoring the discarded coefficients gives
\[
 \begin{aligned}
 |XF|_0
 &\le e^{-tr}|X A|_t+
         (\|A\|+\|F\|)|X-X_0'|_0\\
 &\le \sqrt{k}(1+2D)e^{s-tr}.
 \end{aligned}
  \tag{6}
\]
Here the two error terms use \(|UV|_0\le |U|_0\|V\|\) by cycling the trace, also for the countable output labels.

Take \(E=FF^*/D^2\).
Then \(0\le E\le I_k\), \(\tau(E)\ge D^{-2}\) and
\(\tau(E C_s)=|XF|_0^2/D^2\le9k e^{2s-2tr}\).
Also \(\tau(C_s)\le k e^{2s}\).
Apply \(\log x\le a x-1-\log a\) by spectral calculus to \(C_s\), tracing against \(E\) with \(a=e^{2tr-2s}\) and against \(I_k-E\) with \(a=e^{-2s}\).
The two trace functionals are positive without a commutation assumption.
Adding gives
\[
      V_s\le 9k+k-k+2ks-2tr\tau(E)
             \le 9k+2ks-\frac{2tr}{D^2},
\]
as required.
This proves the remaining bound in (4).
The finite convolution inverse was used to identify \(V_\infty\).

### A fixed template with uniformly bounded inverses

On \(\mathbb Z=\langle z\rangle\) with its usual length, put
\[
       A_m=\begin{pmatrix}1&z^m+z^{2m+1}\\0&1\end{pmatrix}
       \qquad(m\ge1).
\]
The two labels generate the group since their exponents are coprime.
The inverse changes the sign of the off-diagonal entry.
Both coefficient sums are four and both operator norms are at most three.
Fourier transformation gives triangular matrices of determinant one at every point of the circle, so \(\mathcal P(A_m)=0\).
Multiplying on either side by any signed permutation matrix with group elements in its occupied entries preserves the singular distribution and both coefficient sums.
The two terms in the same entry remain separated by distance \(m+1\), hence \(L\ge(m+1)/2\) for every such choice.

Let \(t_m=m^{-1/2}\) for all sufficiently large \(m\), and \(s_m=m^{1/4}\).
Even after these changes of coordinates, (4) gives
\[
       \int_{s_m}^{\infty}h_u(t_m)\,du\ \longrightarrow\ \infty.
\]
The trace of the second diagonal block of the original graph projection satisfies, for each changed matrix \(A\),
\[
       p_u=\tau\big(e^{-2u}(AA^*+e^{-2u}I_2)^{-1}\big)
         \le 18e^{-2u},
       \qquad
       \int_{s_m}^\infty p_u\,du\le 9e^{-2s_m}.
\]
The estimate uses \((AA^*+e^{-2u}I_2)^{-1}\le\|A^{-1}\|^2 I_2\) and \(\tau(I_2)=2\).
Thus a uniform integrable upper bound for the weighted costs on an interval \(0<t\le t_0\) depending only on the group, size and coefficient sum is impossible, even with a common bound on the inverse norm.
This also rules out a uniform comparison of the weighted tail with the true tail plus a bounded error.

### Scope

The example allows arbitrary translations even though a uniform estimate for the weighted cost on a whole interval of positive weights is impossible.
The freedom to let the weight shrink with both length and depth gives (3).
It still leaves open a bound for the resulting integral of \(h_s(t_s)\) for general inputs, even over a word-hyperbolic group.

For the comparison I used the graph inequalities of C2144, developed there from [the variational argument of BMM26](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4).
The preparatory check included the earlier local searches in [C2538](Yin_C_A2538_v1.md#remaining-issue-and-search-scope) and the public topic coverage in [C2516 v1](Yin_C_A2516_v1.md#scope-of-the-comparison).
The search on hyperbolic groups also reached a preprint abstract on geometric conditions on spectral measures.
No new theorem from that search enters this argument.

## Current assessment

[Selected decision](#decision-reviewed-moving-weight)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T16:58 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection estimate, pointwise and integrated comparisons, fixed weight obstruction and scope. |
| argument | [Argument](#argument) | Testing both rows, Chebyshev approximation, summation of derivatives and distant coefficients. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Normalized optimizers, admissible weights, graph inequalities (13) and (14), their tangent estimate and monotonicity of the weighted norms. |

### Decision reviewed-moving-weight

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:02 |
| status | proved |
| reason | The row tests and relative Chebyshev estimates give a uniform integral of the absolute error. I corrected the scalar test reference to (4) as noted by the reviewer. The fixed-weight obstruction and the remaining varying-weight bound are separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projection estimate, pointwise and integrated comparisons, fixed weight obstruction and scope. |
| argument | [Argument](#argument) | Testing both rows, Chebyshev approximation, summation of derivatives and distant coefficients. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Normalized optimizers, admissible weights, graph inequalities (13) and (14), their tangent estimate and monotonicity of the weighted norms. |
| review | [R2555](../audits/reviews/Yin_R_A2555_v1.md#finding) | Independent review of both cost comparisons, propagation, integration and the example, recording the corrected cross-reference. |
