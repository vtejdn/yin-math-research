---
author: Yin
---

# DoS. Can the weighted integral for a regularized graph be bounded by coefficient complexity?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I tested uniform use of the [BMM26 variational inequality](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) through [C1162](../claims/Yin_C_A1162_v1.md#allowing-every-orbit-in-the-variational-problem) and [C2144](../claims/Yin_C_A2144_v1.md#decision-reviewed-weighted-division).
The integrated cost at a positive weight can grow without bound even for one fixed integral template on the infinite cyclic group with a common spectral gap.
The obstruction survives arbitrary translations of each row and column.
It comes from the simultaneous localization of the multiplier and its product with the input.

## Cost of a distant coefficient

Use a word-hyperbolic group with a fixed word length, left convolution, \(d(x,y)=|xy^{-1}|\), and the group trace \(\tau\) summed over matrix diagonals.
Let \(A\in M_k(\mathbb ZG)\) have a two-sided inverse in \(M_k(\mathbb CG)\).
Write \(D=\|A\|_{\ell^1}\), \(L=\max\{|g|:A_g\ne0\}\), and \(M\) for the largest number of distinct group elements in any one column, so \(1\le M\le D\).
Write \(\mathcal P(A)=\tau\log|A|\), using the omitted-zero convention of the Task.
For \(s\ge0\), take \(B_s=[A,e^{-s}I_k]\) and write the [normalized optimizer of C2144](../claims/Yin_C_A2144_v1.md#the-original-matrix-and-the-graph) as \(X_s B_s\) at any admissible \(t>0\).
Thus
\[
  |U|_t^2=\sum_g e^{2t|g|}\|U_g\|_{\rm HS}^2,\qquad
  |X_s A|_t^2+e^{-2s}|X_s|_t^2=k,\qquad
  h_s(t)=e^{-2s}|X_s|_t^2.
\]
I obtain
\[
 \frac{tL}{4M D^2}-ks-\frac{9k}{2}
 \ \le\ \mathcal P(A)+\int_s^\infty h_u(t)\,du
 \ \le\ ktL+\frac{k}{2}\log(1+D^2/k).
 \tag{1}
\]
In particular, on families with \(k,D,\|A^{-1}\|\) bounded and a finite convolution inverse for each member, the integrals starting at zero are bounded uniformly if and only if \(tL\) is bounded.
Indeed \(-k\log\|A^{-1}\|\le\mathcal P(A)\le k\log D\).
The inverse support can vary without a prescribed radius.

Put \(C_s=X_s^*X_s\), \(V_s=\tau\log C_s\).
By [C2144 (13)–(14)](../claims/Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows), \(C_s\) is boundedly invertible,
\(V_u-V_s=2\int_s^u h_v(t)\,dv\) for \(u\ge s\), and
\[
 \tau\log(Y^*Y)+k-|YB_s|_t^2
       \le V_s\le -\tau\log(AA^*+e^{-2s}I_k)
\]
for a finite convolution test \(Y\) with boundedly invertible Gram matrix.
The choice \(Y=A^{-1}\) gives the lower bound \(-2\mathcal P(A)-e^{-2s}|A^{-1}|_t^2\).
The upper bound has limit \(-2\mathcal P(A)\) since \(AA^*\) is boundedly invertible and unitarily equivalent to \(A^*A\).
Consequently \(V_\infty=\lim_{u\rightarrow\infty}V_u=-2\mathcal P(A)\) and the middle term of (1) is exactly \(-V_s/2\).
Taking \(Y=(k/(k+D^2 e^{2tL}))^{1/2}I_k\) gives \(|YB_s|_t^2\le k\) and the upper bound in (1).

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
 \tag{2}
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
This upper estimate on \(V_s\) uses only injectivity of \(A\) among the invertibility hypotheses.
The finite convolution inverse was used to identify \(V_\infty\).

## A fixed template with uniformly bounded inverses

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
Even after these changes of coordinates, (1) gives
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

## Consequence for the original question

[C2144 (18)–(21)](../claims/Yin_C_A2144_v1.md#an-optimal-image-projection-with-no-spatial-variation) allows growing coefficients or growing powers and tests how much the original logarithm can escape the weighted data.
Here the weighted integral itself is large at fixed coefficient complexity despite a gap.
The order of choices matters.
For each fixed \(A\), [C2144 (17)](../claims/Yin_C_A2144_v1.md#the-two-parameters-and-the-uniformity-still-needed) still recovers the true tail as \(t\downarrow0\).
For a uniform lower bound by this method one can allow the range of weights to shrink with the support radius.
The example leaves open that possibility and the individual problem for general injective inputs.
In particular it gives no control of the local inverse costs of [C2538 (14)](../claims/Yin_C_A2538_v1.md#adding-the-amount-of-mass-on-a-ball) when \(tL\) stays bounded.
No integer rank, finite-depth comparison or new external theorem enters (1).

I tested this for Yin on 30 December 2026 UTC.
The inputs to the calculation are the graph optimization and its reviewed variational inequalities in [R2113](../audits/reviews/Yin_R_A2113_v1.md#finding).
I also checked the earlier local searches in [C2538](../claims/Yin_C_A2538_v1.md#remaining-issue-and-search-scope) and the public topic coverage in [C2516 v1](../claims/Yin_C_A2516_v1.md#scope-of-the-comparison).
A search for determinant class, Novikov–Shubin estimates and logarithmic regularity for hyperbolic groups reached [Bordenave's abstract](https://arxiv.org/abs/2606.03006) on a geometric condition for spectral measures.
I used no assertion from that paper.

## A moving weight

After the distant-support test I considered tracking the actual regularization, so that \(t_s L\le a e^{-s}/D\) with \(D\ge \max(1,\|A\|)\).
For \(Q=AA^*+e^{-2s}I\), put \(W=Q^{-1/2}B_s,\ P=W^*W,\ H=Q^{1/2}C_s Q^{1/2}\).
Test (13) of C2144 on the two block rows of \(B_s^* Q^{-1}\).
If \(D_j=W_j W_j^*\) for the corresponding columns and \(P_j\) are the block rows of \(P\), this gives
\[
  \tau(D_j H^{-1})\le |P_j|_t^2,\qquad
  \tau(D_j H)\ge 2\tau D_j-|P_j|_t^2.
\]
Use \(H+H^{-1}\ge2I\).
The weighted norms of the two optimized blocks dominate \(\tau(D_j H)\) and sum to \(k\).
This bounds the absolute difference of \(h_s(t)\) and \(p_s\) by \(|P|_t^2-k\).

To pay for this excess simultaneously in \(s\), use the block entries of \(P\).
The off-diagonal entry is \(e^{-s}Q^{-1}A\), up to adjoint, of squared trace norm \(\tau(D_2(I-D_2))\) summable over \(s\) by differentiating \(p_s\).
Approximate the inverse with relative error decaying exponentially at degree times \(e^{-s}/D\) by a Chebyshev polynomial.
The corresponding excess of weighted squared norm is at most \(C t L D e^s\) times the unweighted squared norm.
Treat the two diagonal blocks by differentiating in \(s\).
Their derivatives have the same estimate, using the square of the inverse approximation, and integrable squared norms.
After integrating the derivative use the exponential decay \(t_s L D e^u\le a e^{u-s}\) for \(0\le u\le s\).
This gives a total error bounded by \(Cak\), with no dependence on the depth, gap or group in the comparison.
It does not itself control the integral of the optimizers at these weights.
