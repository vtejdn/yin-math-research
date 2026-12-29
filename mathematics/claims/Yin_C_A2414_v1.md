---
author: Yin
---

# A sharp bound for the determinants of positive operators and their pairwise differences

For a two-coordinate subspace, compressing integer forms gives three positive operators and their three differences.
The bound below lets all six tests contribute to the entropy estimate of [C692](Yin_C_A0692_v1.md#statement).
It also works for more operators with prescribed weights on the pairs.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Use the **full** determinant
\[
                        \Delta(T)=\exp\tau\log |T|,
\]
with value zero when the logarithmic integral is \(-\infty\), including a nonzero kernel.
Use \(N\ge2\) vertices with \(r_i>0,\ \sum_i r_i=1\).
Give the unordered pairs weights \(v_{ij}=v_{ji}\ge0\), with \(v_{ii}=0\) and
\[
              \sum_j v_{ij}=2r_i,\qquad
              C=\prod_{i<j}\left(\frac{v_{ij}}{r_i r_j}\right)^{v_{ij}} .
\]
Omit zero weights, so the weights in the product sum to one.
For bounded positive semidefinite \(A_i\in\mathcal M\), put \(A=\sum_i r_i A_i\).
For every real \(k>0\),
\[
 \boxed{\quad
     \prod_i \Delta(A_i)^{k r_i}
     \prod_{i<j}\Delta(A_i-A_j)^{v_{ij}}
       \ \le\
     \left(\frac{k^k C}{(k+1)^{k+1}}\right)^{1/2}
                      \Delta(A)^{k+1} .\quad}                       \tag{1}
\]
For uniform weights on the vertices and on all pairs the constant is best possible for every \(N,k\), with equality in finite matrices.

In particular, for three positive semidefinite operators set
\[
 d=\min\{\Delta(A_i),\Delta(A_i-A_j): i=1,2,3,\ j\ne i\}.
\]
For all real \(b_i\ge0\),
\[
       \boxed{\quad \Delta\left(\sum_i b_i A_i\right)
                    \ \ge\ 2d\sqrt{b_1b_2+b_2b_3+b_3b_1} .\quad}    \tag{2}
\]
The factor two is sharp, even with \(b_1=b_2=b_3=1\).

## Argument

### Varying all the operators together

First use positive invertible \(A_i\) and require all the differences at positive weights to have positive determinant.
We use [multiplicativity of the determinant](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), including when a difference has no bounded inverse.
Write \(L(T)=\log\Delta(T)\).
Take the supremum \(F(k)\), in this fixed algebra, of
\[
     k\sum_i r_i L(A_i)+\sum_{i<j}v_{ij}L(A_i-A_j)-(k+1)L(A).       \tag{3}
\]
A common congruence by \(A^{-1/2}\) leaves (3) unchanged.
Thus we can require \(A=I\), when \(0<A_i\le r_i^{-1} I\).
This gives a finite upper bound, and distinct strictly positive scalars give a finite lower bound.
The function \(F\) is convex as the supremum of affine functions.

Use a maximizing sequence with \(A=I\), suppressing its index.
Pass to a subsequence so that the probability measures \(\mu=\sum_i r_i \mu_{A_i}\), using the spectral laws for \(\tau\), converge weakly on the common bounded interval to \(\nu\).
We claim
\[
       \int x\,d\nu=1,\qquad \int x^2\,d\nu=\frac{k+2}{k+1},
              \qquad \int x^{-1}\,d\nu\le\frac{k+1}{k}.              \tag{4}
\]
The first assertion follows from normalization.
For the second replace each \(A_i\) by \(A_i(I+tA_i)^{-1}\) for small real \(t\) of either sign.
The new difference on \(i,j\) equals
\[
              (I+tA_i)^{-1}(A_i-A_j)(I+tA_j)^{-1}.
\]
The change in (3) therefore equals
\[
     t\left((k+1)\sum_i r_i\tau A_i^2-(k+2)\right)+O(t^2)
\]
uniformly on the sequence.
Indeed the new mean is \(I-t\sum_i r_i A_i^2+O(t^2)\), and the logarithms from the vertex terms and the differences contribute \(-(k+2)\sum_i r_i L(I+t A_i)\).
The limiting linear term must vanish, since neither variation can exceed the supremum.

For the last assertion of (4), add \(tI\) to every operator for \(t>0\).
The differences stay fixed, so
\[
              k\int\log(1+t/x)\,d\mu(x)
                         \le(k+1)\log(1+t)+o(1).
\]
Lower semicontinuity gives this estimate for \(\nu\) without the error.
Divide by \(t\) and let \(t\downarrow0\) by monotone convergence.
To control the negative logarithm along the sequence, use arbitrarily small \(t>0\) in the same inequality.
The integral of \(\log(x+t)\) converges at fixed \(t\), and the upper bound on the limiting error tends to zero.
Thus \(\int\log x\,d\mu\to\int\log x\,d\nu\).
At every differentiability point of \(F\) this limit is \(F'(k)\), by testing (3) at \(k\) plus or minus a fixed small increment and then letting the increment tend to zero.

### The comparison of derivatives

Let \(a=1-1/\sqrt{k+1}\) and \(b=1+1/\sqrt{k+1}\).
The law putting half its mass at each of \(a,b\) satisfies (4) with equality throughout.
Let \(p\) be the polynomial of degree at most three matching the values and derivatives of \(x\log x\) at \(a,b\).
The interpolation conditions are independent by the double roots test.
For \(x>0\),
\[
                             x\log x\ge p(x).
\]
Indeed away from the nodes subtract a multiple of \((y-a)^2(y-b)^2\) from \(y\log y-p(y)\) to give a further zero at \(x\).
Four applications of Rolle's theorem show that the multiple is positive since the fourth derivative of \(y\log y\) is \(2/y^3\).
In particular \(p(0)\le0\) by continuity.
Integrating \(p(x)/x\) now uses precisely (4), with the correct sign on the inverse moment.
We obtain
\[
            F'(k)\ge\tfrac12\log(ab)=\tfrac12\log\frac{k}{k+1}
\]
where the derivative exists.
Consequently
\[
                  F(k)-\tfrac12\log\frac{k^k C}{(k+1)^{k+1}}        \tag{5}
\]
is nondecreasing by local absolute continuity of a finite convex function.

### The boundary at large exponents

In the normalization \(A=I\) put
\[
       u=\sum_i r_i\tau(A_i-I-\log A_i)=-\sum_i r_i L(A_i)>0,
       \qquad V=\sum_{i<j}v_{ij}L(A_i-A_j).
\]
Vanishing \(u\) would make every \(A_i=I\).
We prove, uniformly as \(u\downarrow0\),
\[
                         V\le\tfrac12\log(2 C u)+o(1).              \tag{6}
\]
Put \(\epsilon=u^{1/4}\) and let \(P\) be the intersection of the spectral projections for \(|A_i-I|\le\epsilon\).
Write \(s=\tau P\).
On the common spectral interval \(x-1-\log x\ge c(x-1)^2\) with \(c>0\).
The sum bound on the trace of the excluded projections gives \(1-s=O(u^{1/2})\).
Also
\[
 \sum_{i<j}r_i r_j\tau\big(P(A_i-A_j)^2\big)
     =\sum_i r_i\tau\big(P(A_i-I)^2\big)
     \le (2+O(\epsilon))u.
\]
The identity expands the squares using the common mean.
The estimate follows by the scalar comparison on \([1-\epsilon,1+\epsilon]\) and the inclusion of \(P\) in each spectral projection.

For \(T=A_i-A_j\), scalar Jensen applied to the spectral measure of \(T^2\) in the state \(\tau(P\,\cdot\,)/s\) gives
\[
              2 L(T)\le s\log\frac{\tau(P T^2)}s+O(1-s),
\]
using the uniform norm bound on the complementary part.
Sum with weights \(v_{ij}\), extract \(s\log C\), then use concavity of \(\log\) with these weights on \(r_i r_j\tau(P T^2)/(s v_{ij})\).
The result is
\[
                 2V\le s\log\left(C(2+O(\epsilon))u/s\right)+O(1-s).
\]
Here \((1-s)|\log u|\to0\), proving (6).

As \(k\to\infty\), choose trials within \(1/k\) of the supremum.
They have \(u\to0\) because \(V\) is bounded above and \(F(k)\ge-\tfrac12\log k-O(1)\).
For this lower bound use distinct scalar \(A_i=1+c_i/\sqrt k\) with \(\sum_i r_i c_i=0\) at large \(k\).
By (6) and maximization over \(u>0\),
\[
             F(k)\le -ku+\tfrac12\log(2Cu)+o(1)
                  \le \tfrac12(\log(C/k)-1)+o(1).
\]
This gives a nonpositive upper limit for (5).
Monotonicity proves (1).
Zero determinants on the left make (1) automatic.
Otherwise adding a common positive scalar and letting it decrease to zero proves the full assertion by spectral integration.

### Three vertices

We may suppose \(d>0\).
Normalize \(\sum b_i=1\), writing \(r_i=b_i\), and set \(q=\sum_{i<j}r_i r_j,\ p=r_1r_2r_3\).
First suppose all \(r_i\) are positive and at most \(1/2\).
Use \(v_{ij}=1-2r_l\) for the remaining index \(l\).
These give the required weighted degrees.
With \(k=C\), (1) gives
\[
              \Delta(A)\ \ge\ d \sqrt{1+1/C}.
\]
It suffices to check \(Cz\le1\) for \(z=4q-1>0\).
The weighted arithmetic mean bounds the geometric mean by
\[
             C\le\sum_{l=1}^3 r_l(1-2r_l)^2/p=12-z/p.
\]
We need \((12z-1)p\le z^2\), immediate for \(12z\le1\).
Otherwise maximize \(p\) with \(q\) and the sum fixed among all nonnegative triples.
At an interior extremum where the coordinates are not all equal the constraint gradients are independent and the multiplier equations for \(\log p\) give \(1/r_i=\alpha+\beta r_i\).
Thus two coordinates coincide.
A boundary with a zero coordinate cannot improve \(p\).
For a triple \(x,x,1-2x\), including the equal case, direct expansion gives
\[
                    z^2-(12z-1)p=(1-2x)(3x-1)^2(4x-1)^2\ge0.
\]
This proves (2) in this range, including a zero vertex weight by a common regularization of the \(A_i\) and continuity in the weights for the resulting invertible mean.

For general weights return to arbitrary scale.
If \(b_1\ge b_2+b_3>0\), start at \(b_1=b_2+b_3\).
Increasing \(b_1\) by \(t\ge0\) increases the left side of (2) by at least \(td\), whereas the derivative of the right side is at most \(d\).
Indeed \(\Delta(X+Y)\ge\Delta(X)+\Delta(Y)\) on positive operators.
For invertible \(X,Y\) apply Jensen for the convex function \(u\mapsto\log(1+e^u)\) to \(\log(X^{-1/2}Y X^{-1/2})\) and use multiplicativity.
General \(X,Y\) follow by regularization.
Permuting indices or taking at most one nonzero weight finishes (2).

### Equality

For \(r_i=1/N,\ v_{ij}=2/(N(N-1))\) we have \(C=2N/(N-1)\).
Take \(N\) pairwise anticommuting selfadjoint matrix involutions of normalized trace zero.
For example on \(N\) tensor coordinates of size two use the diagonal sign matrix \(\operatorname{diag}(1,-1)\) on all coordinates before \(j\), the coordinate flip on \(j\) and identities after it, for \(j=1,\ldots,N\).
Write \(S(v)\) for their linear combination with coefficients \(v\in\mathbb R^N\), so \(S(v)^2=\|v\|^2 I\).
Take the unit vectors \(u_i\) proportional to \(e_i-N^{-1}\sum_j e_j\) with positive proportionality.
They sum to zero and \(\|u_i-u_j\|^2=C\) for \(i\ne j\).
Then
\[
 A_i=I+(k+1)^{-1/2}S(u_i),\quad A=I,\quad
 \Delta(A_i)=\sqrt{k/(k+1)},\quad
 \Delta(A_i-A_j)=\sqrt{C/(k+1)}.
\]
These give equality in (1), and for \(N=k=3\) they also give equality in (2) with equal weights.

## Current assessment

[Selected decision](#decision-reviewed-weighted-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:44 |
| status | open |
| reason | Independent verification is pending for the variational bound, its boundary term, the three-operator consequence and the sharp constants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted product bound for all positive operators, the three-operator minimum and equality cases. |
| argument | [Argument](#argument) | Maximizing sequences, inverse moments, interpolation, asymptotics, the weight comparison and the attaining matrices. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity of the full determinant for bounded operators under a tracial state. |
| support | [C692](Yin_C_A0692_v1.md#statement) | Motivation from integer forms in the two-coordinate height test. |

### Decision reviewed-weighted-differences

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:50 |
| status | proved |
| reason | I accept both inequalities and the sharpness statements. I checked the established two-summand superadditivity step in [Gaál and Nayak, Theorem 3.1, (3.1)](../literature/pdf/GN18--arxiv-v2.pdf#page=4), with their separable convention on p. 2. This citation identifies the result. The scalar convexity proof here applies directly without a separability hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted product bound for all positive operators, the three-operator minimum and equality cases. |
| argument | [Argument](#argument) | Maximizing sequences, inverse moments, interpolation, asymptotics, the weight comparison and the attaining matrices. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity of the full determinant for bounded operators under a tracial state. |
| support | [C692](Yin_C_A0692_v1.md#statement) | Motivation from integer forms in the two-coordinate height test. |
| review | [R2385](../audits/reviews/Yin_R_A2385_v1.md#finding) | Independent verification of (1), (2), their scope and equality examples. The source attribution for superadditivity is recorded separately in this decision. |
