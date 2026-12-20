---
author: Yin
---

# Generic rank and analytic multiplicity from truncated matrix curves

The [argument principle test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) calls for two distinct counts at a singularity.
Finite order solutions give a count in module dimension.
The circular mean of a trace logarithm gives a count in potential theory.
We compare them without assuming closed range, constant rank, or determinant class on the whole curve.

## Statement

### Nullities and the potential of a curve

Let \(A:U\to M_{m,n}(\mathcal M)\) be holomorphic in operator norm on a nonempty connected open subset \(U\) of \(\mathbb C\), with \(\mathcal M\) a finite von Neumann algebra with a faithful normal tracial state.
Use summed matrix traces \(\mathrm t\).
Write
\[
  \nu(B)=\mathrm t(1_{\{0\}}(B^*B)),\qquad
  F_\epsilon(B)=\tfrac12\mathrm t\log(B^*B+\epsilon^2 I),\qquad
  P(B)=\int_{(0,\infty)}\log v\,d\sigma_B(v)
\]
for the input singular measure \(\sigma_B\) of total mass the input width.
At \(a\in U\), use Taylor coefficients \(A_j\) in \(A(a+z)=\sum_{j\ge0} A_jz^j\), zero for \(j<0\), and set
\[
     T_k=(A_{i-j})_{0\le i,j<k},\quad b_k(a)=\nu(T_k),\quad
     d_k(a)=b_k(a)-b_{k-1}(a),\qquad b_0=0 .
\]
Thus \(T_k\) acts by multiplication modulo \(z^k\), as in [C832](Yin_C_A0832_v1.md#all-finite-orders).

**Definition.**
Put \(\beta=\inf_{z\in U}\nu(A(z))\).
The following quantities use the usual natural logarithm.
\[
 \begin{split}
 f(z)&=\lim_{\epsilon\downarrow0}
          \big(F_\epsilon(A(z))-\beta\log\epsilon\big),\\
 J(a)&=\sup_{k\ge1}\big(b_k(a)-k\beta\big).
 \end{split}                                                          \tag{1}
\]
The potential is \(P(A(z))\) at nullity \(\beta\) and \(-\infty\) at any larger nullity.
Thus this definition does not delete extra zero directions at exceptional points.

1. For **every** center \(a\), \(d_k(a)\downarrow\beta\).
   Every circle centered at \(a\) whose closed disk lies in \(U\) has nullity \(\beta\) almost everywhere in angle.
   The exceptional set in \(U\) is contained in the minus-infinity set of a subharmonic function finite somewhere.
   These conclusions require no finite logarithms.
   More precisely, for \(\overline{D(a,R)}\subset U,\ 0<|z|<R\) and every \(k\ge1\),
   \[
     F_{(|z|/R)^k}(A(a+z))
        \le \max_{|\zeta|=R} F_1(A(a+\zeta))
                       + b_k(a)\log(|z|/R).                         \tag{2}
   \]
2. The potential \(f\) is subharmonic or identically \(-\infty\).
   In the subharmonic case let \(\rho=(2\pi)^{-1}\Delta f\) be its Riesz measure.
   Then
   \[
       \rho(\{a\})
         =\lim_{r\downarrow0}
             \frac{1}{\log r}\int_0^{2\pi} f(a+r e^{i\theta})
                                      \,\frac{d\theta}{2\pi}
         \ \ge\ J(a)=\sum_{j\ge1}(d_j(a)-\beta).                    \tag{3}
   \]
3. A finite test for equality at \(a\) is
   \[
        d_{p+1}(a)=\beta,\qquad P(T_{p+1})>-\infty
                         \quad\text{for some }p\ge0.               \tag{4}
   \]
   Under (4) the potential is automatically subharmonic and
   \[
                       \rho(\{a\})=b_p(a)-p\beta=J(a).             \tag{5}
   \]
   In particular (4) holds if the ranks of all the \(T_j\) at this one center lie on a common discrete grid \(h\mathbb Z\), \(h>0\), and each has finite omitted logarithm.
   There is no condition on the coefficients at any other center in this sufficient test.

### Argument principle

For square \(A\), let \(V\) be a relatively compact planar region with a boundary consisting of finitely many disjoint piecewise smooth Jordan curves inside \(U\), with closure in \(U\).
If \(A\) is boundedly invertible on the positively oriented boundary, then \(\beta=0\) and
\[
               \rho(V)=\frac{1}{2\pi i}
                         \int_{\partial V}\mathrm t(A(z)^{-1}A'(z))\,dz.       \tag{6}
\]
For \(A(z)=zI-B\) this is the trace of the Riesz projection in \(V\).
Here \(b_k(a)=\nu((B-aI)^k)\) and \(J(a)\) is the dimension of the closed span of the generalized eigenvectors at \(a\) when the curve is taken on \(\mathbb C\).
In this case \(\rho\) is the Brown measure with mass \(n\), using the summed trace.

## Argument

### Subharmonic functions and circle means

We use the regularized calculation of [Haagerup and Schultz, Lemma 2.8](../literature/pdf/HS07--author.pdf#page=8) in its affine case as a starting point.
Their positive scalar shift is \(\epsilon^2\) here.
For completeness, write \(H=A^*A+\epsilon^2 I,\ K=AA^*+\epsilon^2 I\).
By holomorphy and [trace differentiation](Yin_C_A0832_v1.md#relative-logarithms),
\[
 \partial_z F_\epsilon=\tfrac12\mathrm t(H^{-1}A^*A'),\qquad
 \partial_{\bar z}\partial_z F_\epsilon
    =\tfrac{\epsilon^2}{2}\mathrm t(H^{-1}A'^*K^{-1}A')\ge0.          \tag{7}
\]
Indeed the derivative of the inverse gives the subtraction leading to \(I-AH^{-1}A^*=\epsilon^2K^{-1}\).
The last trace is that of a square in absolute value after cycling \(H^{-1/2}\).
These calculations use both matrix sizes and apply also to stacked columns.
The derivative of \(F_\epsilon\) with respect to \(\log\epsilon\) is \(\mathrm t(\epsilon^2 H^{-1})\ge\nu(A)\).
Consequently the adjusted functions in (1) decrease with decreasing \(\epsilon\).
Their pointwise limits and the limit \(F_\epsilon(B)/\log\epsilon\to\nu(B)\) follow by spectral integration as in [C844](Yin_C_A0844_v1.md#residues-and-normal-variations).

We specify the potential theory used below.
For a decreasing sequence of smooth subharmonic functions the limit is upper semicontinuous and satisfies the submean inequality by monotone convergence from a common local upper bound.
If the limit is finite at one point, it is locally integrable.
Indeed on any closed disk centered there the area averages are bounded below by the value at the center.
The resulting integrability propagates by overlapping disks, choosing further centers of finite value in the overlaps.
This also gives local \(L^1\) convergence.
The normalized Laplacians converge distributionally to a positive measure.
For clarity, positivity bounds the functional on tests in any compact set by the sup norm times its value at a smooth nonnegative cutoff equal to one there.
Extension to continuous tests and Riesz representation give the measure and convergence on continuous tests of compact support.

At a fixed center let \(M(r)\) denote the circular mean of the limit.
It is finite for every admissible positive radius since the smooth circular means are increasing in radius and bounded below by the mean on a smaller disk.
For \(0<r<R\) the formula is
\[
       M(R)-M(r)=
        \int_{|w-a|\le R}\log\frac{R}{\max(r,|w-a|)}\,d\rho(w).       \tag{8}
\]
For smooth functions differentiate the mean and use the divergence theorem to obtain \(M'(t)=\rho(D(a,t))/t\), then integrate in \(t\).
The kernel in (8) extended by zero is continuous with compact support, so passage to the limit follows.
This agrees with [HS07, Lemma 2.12](../literature/pdf/HS07--author.pdf#page=12).
Division by \(-\log r\) on the right and dominated convergence prove the first equality of (3).

### A column that measures every order

Translate the center to zero for the local arguments.
For any norm holomorphic matrix \(C(z)\) put \(p=\pi_{\ker C(0)}\), \(D(z)=I-p+z p\).
Then \(C=C_1D\) with \(C_1\) holomorphic through zero, by division of the columns on \(p\) by \(z\).
The truncated multiplier \(T_j(D)\) has kernel dimension \(\mathrm t(p)\) and closed image consisting of the inputs with constant coefficient in \(1-p\).
In this image a solution for \(T_j(C_1)\) must have constant coefficient zero, since \(C_1(0)\) agrees with \(C(0)\) on \(1-p\).
The remaining coefficients are precisely the solutions for \(T_{j-1}(C_1)\).
This gives
\[
             b_j(C)=\mathrm t(p)+b_{j-1}(C_1),
\]
using the bounded inverse of the shift on the orthogonal complement of its kernel.
Iteration identifies \(d_j(C)\) with the kernel dimension at zero after \(j-1\) divisions.
The new kernel projects injectively onto a subspace of \(p\) by the same restriction argument, so these differences decrease.

For fixed radius \(R\) and order \(k\) apply this calculation to
\[
                   C(z)=\begin{pmatrix}A(a+z)\\(z/R)^k I_n\end{pmatrix}.
\]
It is bounded below for \(z\ne0\), as are the successive divided matrices at each such \(z\).
The first \(k\) coefficients in the extra block vanish.
Thus the sum of the first \(k\) removed dimensions is exactly \(b_k(a)\).
Off zero, right multiplication of a bounded below matrix by \(I-p+z p\) adds \(\mathrm t(p)\log|z|\) to its full trace logarithm.
Indeed the unitary phase does not change it, and differentiating the trace logarithm of the Gram matrix along right multiplication by \(\exp(t p)\) gives \(2\mathrm t(p)\) before the factor \(1/2\), by cyclicity.
Consequently
\[
        F_{(|z|/R)^k}(A(a+z))-b_k(a)\log(|z|/R)
\]
is the full trace logarithm after \(k\) divisions plus the constant \(b_k(a)\log R\).
It extends subharmonically to zero by (7) and decreasing limits, using zero subtraction parameter for the divided matrix.
Apply the maximum principle on the disk to obtain (2).
It also follows directly by applying the maximum principle to the smooth regularizations of the divided matrix and using uniform convergence on its bounded-below boundary.

### The same count on a whole domain

Write \(\delta(a)=\lim b_k(a)/k=\lim d_k(a)\), which exists by the division calculation.
At fixed \(0<|z|<R\) divide (2) by \(k\log(|z|/R)<0\) and let \(k\to\infty\).
This gives \(\nu(A(a+z))\ge\delta(a)\), also true at the center by \(d_1(a)\ge\delta(a)\).

For the other direction let \(0<r<R\), \(A_r(w)=A(a+rw)\) and \(T_j(r)=T_j(A_r)\).
The cyclic window comparison gives
\[
  \int_0^{2\pi} F_\epsilon(A(a+r e^{i\theta}))\,\frac{d\theta}{2\pi}
       \ge F_\epsilon(T_j(r))-F_\epsilon(T_{j-1}(r)),               \tag{9}
\]
with zero contribution at length zero.
For polynomials use [C836, (2)](Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) with the identity action and the circle Haar variable.
Reversing row and column order changes the upper triangular convention there to the lower triangular one here.
The difference of the input-width corrections is \(n\log\epsilon\) on both sides.
For a holomorphic curve the Taylor polynomials converge uniformly on this smaller circle, the truncations eventually agree, and \(F_\epsilon\) is norm continuous for fixed positive scale.
This proves (9).

The ranks of \(T_j(r)\) are unchanged for \(r>0\) since the two sides are scaled by invertible diagonal powers of \(r\).
Divide (9) by \(\log\epsilon<0\), then let \(\epsilon\downarrow0\).
The quotients on the circle are uniformly bounded for \(\epsilon\le1/2\) by the uniform operator norm and input width.
Thus the mean nullity is at most \(d_j(a)\) for every \(j\).
There is equality almost everywhere with the lower bound \(\delta(a)\).
These equalities give almost everywhere equality for planar area on each disk.
The constants on overlapping disks must agree, hence one constant holds throughout the connected domain.
It is the infimum \(\beta\), attained on a set of full area.

Here is also the claimed exceptional-set bound.
Choose \(z_*\) of nullity \(\beta\), a compact exhaustion with \(z_*\) in each set, and constants \(C_j\ge0\) bounding \(F_1(A)\) above on the respective sets.
Take \(0<\epsilon_j<e^{-j}\) so small that
\[
       u_j(z)=(F_{\epsilon_j}(A(z))-\beta\log\epsilon_j-C_j)
                                    /|\log\epsilon_j|
\]
has absolute value at most \(2^{-j}\) at \(z_*\).
This uses only the nullity limit.
Each \(u_j\) is subharmonic and nonpositive on its exhaustion set.
On each relatively compact open subset the partial sums therefore eventually decrease, using an exhaustion by compact neighborhoods.
Their limit is subharmonic by the local argument above and connectedness, since it is finite at \(z_*\).
At any point with larger nullity the terms have strictly negative upper limit.
This proves the assertion.

If \(f\) is subharmonic, then \(f(a+z)\) is bounded above by the adjusted \(F_\epsilon\) with \(\epsilon=(|z|/R)^k\).
By (2) this gives \(M(r)\le C+(b_k(a)-k\beta)\log(r/R)\) with \(C\) the stated boundary maximum.
It proves (3) after division by the negative \(\log r\) near zero.
The terms \(d_j-\beta\) are nonnegative, so the supremum equals the sum.

### Weights of a finite truncation

For \(j\ge1\) set \(R_j=\operatorname{rk}T_j=jn-b_j(a)\), and let \(W_{\rm out},W_{\rm in}\) be diagonal with block weights \(0,1,\dots,j-1\) of the respective sizes.
Thus
\[
             B(t)=T_j(e^t)=e^{tW_{\rm out}}T_j e^{-tW_{\rm in}}.
\]
Write \(P_B\) for the projection onto the closure of the range of \(B\).
Then
\[
 \lim_{\epsilon\downarrow0}\frac{d}{dt}F_\epsilon(B(t))
       =\mathrm t(W_{\rm out}P_{B(t)})
          -\mathrm t(W_{\rm in}P_{B(t)^*}).                           \tag{10}
\]
Indeed the derivative before the limit replaces the two projections by
\(BB^*(BB^*+\epsilon^2 I)^{-1}\) and \(B^*B(B^*B+\epsilon^2 I)^{-1}\), by the trace derivative and cyclicity.
They are positive contractions.
Consequently (10) can be integrated over any fixed bounded interval by dominated convergence.
The nullity is constant along the path.
After subtracting its logarithmic term we see that finiteness of \(P(T_j(r))\) for any one \(r>0\) is equivalent to finiteness for all such \(r\).
When finite, differences of \(P\) are the integrals of (10).

Suppose \(P(T_j)>-\infty\).
We claim
\[
       \lim_{r\downarrow0}\frac{P(T_j(r))}{\log r}
             =h_j=(j-1)R_j-2\sum_{l=1}^{j-1}R_l,\qquad h_0=0.       \tag{11}
\]
To see this consider any closed right module \(V\) of output vectors with \(j\) blocks.
Let \(E_l\) be projection onto its first \(l\) coordinates in the ambient module and \(V_r=r^{W_{\rm out}}V\).
Then
\[
                   \mathrm t(E_l P_{V_r})
                    \longrightarrow\dim\overline{E_l V}.
\]
The right side is an upper bound since the compressed projection is a contraction with range support of that dimension.
On \(V\), take the spectral subspace of the absolute value of the restriction \(E_l\vert_V\) for values at least \(\eta>0\).
On its rescaled image the norm of the last \(j-l\) blocks is at most \(r/\eta\) times the norm of the first \(l\) blocks for \(0<r<1\).
Indeed the first part has norm at least \(r^{l-1}\eta\) on each rescaled image of a unit vector there, and the last part has norm at most \(r^l\).
The trace of \(E_l\) on this rescaled subspace is therefore at least its dimension divided by \(1+(r/\eta)^2\).
Let \(r\downarrow0\) and then \(\eta\downarrow0\).
The dimensions tend to the claimed range dimension by polar decomposition.

Apply this to \(V=\overline{\operatorname{im} T_j}\).
Its first \(l\) outputs have range dimension \(R_l\) by triangularity.
Since \(W_{\rm out}=\sum_{l=1}^{j-1}(I-E_l)\), the first term of (10) tends to \((j-1)R_j-\sum_{l<j} R_l\), where sums start at one.
For the second term reverse the input order.
The rescaling \(r^{-W_{\rm in}}\) is a scalar times the corresponding increasing powers in reversed order, and the last \(l\) rows of \(T_j^*\) have range dimension \(R_l\).
The original \(W_{\rm in}\) is the sum of projections onto last segments of lengths \(1,\dots,j-1\).
Thus the second term tends to \(\sum_{l<j}R_l\).
Averaging (10) in \(t\) from \(\log r\) to zero proves (11).

### The plateau test

Assume (4).
In (9) take \(j=p+1\), subtract \(\beta\log\epsilon\) from the left and subtract the respective nullity terms from the two truncations on the right.
The changes agree.
As \(\epsilon\downarrow0\), the first adjusted truncation has a finite limit by (10).
The second cannot tend to minus infinity since the left side is bounded above.
We conclude that \(P(T_p)\) is finite, with value zero for the empty matrix, and
\[
       \int_0^{2\pi} f(a+r e^{i\theta})\frac{d\theta}{2\pi}
          \ \ge\ P(T_{p+1}(r))-P(T_p(r)).
\]
In particular \(f\) is finite somewhere.
Use (11) and the negative denominator in (3) to obtain the upper bound
\[
             h_{p+1}-h_p
                =p(R_{p+1}-R_p)-R_p=b_p(a)-p\beta,
\]
taking \(R_0=0\).
This is also the lower bound (3), proving (5).
On a discrete grid the differences \(d_j=n-(R_j-R_{j-1})\) form a bounded decreasing sequence in a discrete translate, so are eventually constant.

### Contour formula

Near the boundary in the square case \(A\) is invertible.
There \(f\) is smooth and \(\partial_z f=\tfrac12\mathrm t(A^{-1}A')\), hence harmonicity follows from holomorphy of the inverse.
The normalized Laplacians in (7) converge to \(\rho\) and give no limiting mass to the boundary.
Their masses in \(V\) therefore converge by approximation with continuous cutoffs.
Applying Stokes to the smooth functions gives the integrals of \(\partial_z F_\epsilon\) divided by \(\pi i\) on the positively oriented boundary, including the negative orientation around holes.
Uniform boundedness of the inverses there gives (6) by passing to the limit.

For \(A=zI-B\) the resolvent integral divided by \(2\pi i\) is the Riesz projection.
Its idempotence follows by using nested contours in the resolvent collar and the resolvent identity, integrating the inner pole against the outer contour and the outside pole against the inner one.
Its trace equals the trace of the orthogonal projection onto its range by writing it in upper triangular blocks with diagonal identity and zero in that decomposition.
Invertibility for \(|z|>\|B\|\) gives \(\beta=0\) on the plane.
The Riesz measure convention is [the Brown measure of HS07, Theorem 2.7](../literature/pdf/HS07--author.pdf#page=8) for the normalized matrix trace, here multiplied by \(n\).
The truncated equations give \(x_{j-1}=(B-aI)x_j\) for \(1\le j<k\) and \((B-aI)x_0=0\).
The last entry parametrizes their solutions by \(\ker(B-aI)^k\) through a bounded map with bounded inverse on its image.
Normality on the increasing projections proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-analytic-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:26 |
| status | open |
| reason | Check the local and global rank recovery, the sign of each logarithmic comparison, the finite test and the contour normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rectangular holomorphic curves, the unconditional formula for generic rank, the excess bound, the finite plateau test and the square contour statements. |
| argument | [Argument](#argument) | Trace differentiation, the scaled column, cyclic increments, concentration on finite block segments and Stokes. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivatives and finite truncation convention. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Positive-scale increment inequality at the identity action. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Residue and omitted-logarithm convention including nonintegrable spectra. |
| support | [HS07](../literature/pdf/HS07--author.pdf#page=8) | Lemma 2.8 for an affine pencil, Theorem 2.7 for the Brown convention and [Lemma 2.12](../literature/pdf/HS07--author.pdf#page=12) for the circular mean formula. |

### Decision reviewed-analytic-count

| Field | Value |
| --- | --- |
| date | 2026-12-20T03:31 |
| status | proved |
| reason | The scaled auxiliary output and the cyclic lower increment force the same generic rank on every admissible circle. Given that rank, a finite logarithm at the stated plateau gives the exact Riesz atom by comparison of two rescaled truncations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rectangular holomorphic curves, the unconditional formula for generic rank, the excess bound, the finite plateau test and the square contour statements. |
| argument | [Argument](#argument) | Trace differentiation, the scaled column, cyclic increments, concentration on finite block segments and Stokes. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivatives and finite truncation convention. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Positive-scale increment inequality at the identity action. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Residue and omitted-logarithm convention including nonintegrable spectra. |
| support | [HS07](../literature/pdf/HS07--author.pdf#page=8) | Lemma 2.8 for an affine pencil, Theorem 2.7 for the Brown convention and [Lemma 2.12](../literature/pdf/HS07--author.pdf#page=12) for the circular mean formula. |
| review | [R807](../audits/reviews/Yin_R_A0807_v1.md#finding) | Independent inspection of (1)–(11) including exceptional sets, all matrix shapes, the finite test, contour specialization and the original source statements. |
