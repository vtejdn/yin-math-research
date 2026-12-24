---
author: Yin
---
# A lower bound on powers locates every Brown atom

One can control the logarithm away from a polynomial zero set using only a lower bound along a subsequence of powers.
The trace limits for the positive logarithm in [C1505](Yin_C_A1505_v1.md#statement) then give both the mass at the zeros and the logarithmic integral on their complement.
This works for one affiliated operator without assuming a determinant bound on a surrounding ring of matrices.

I obtained the result on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the small polynomial argument of [C347](Yin_C_A0347_v1.md#transcendental-points-and-small-polynomial-values).

## Statement

Let \(M\) be a von Neumann algebra with a faithful normal finite trace \(\tau\).
Use the logarithmic ring \(L=\{X\in L^0(M):\tau\log^+|X|<\infty\}\), putting \(\log^+0=0\).
Use \(\mathcal P\) for the logarithmic integral omitting the kernel, \(\ell\) for the full logarithm, \(\nu\) for the trace of the kernel projection and \(\mu_X\) for Brown measure of total mass \(\tau(1)\).
A corner inherits the trace and the zero corner has zero cost and measure.
Powers, kernels and images use the affiliated algebra, identifying images with their range projections by polar decomposition.

For \(B\in L\), suppose
\[
                     c=\limsup_{k\to\infty} k^{-1}\mathcal P(B^k)>-\infty.
\]
Then
\[
             \lim_k\nu(B^k)=\mu_B(\{0\}),\qquad
             \int_{z\ne0}\log|z|\,d\mu_B(z)\ge c.                    \tag{1}
\]

Now fix \(X\in L\) and suppose
\[
      \limsup_{k\to\infty} k^{-1}\mathcal P(p(X)^k)\ge0
                   \quad\text{for every nonzero }p\in\mathbb Z[i][z].       \tag{2}
\]
In particular a common finite lower bound on all scalar polynomial evaluations suffices.
All atoms of \(\mu_X\) are algebraic, and for every \(\lambda\in\mathbb C\)
\[
                 \mu_X(\{\lambda\})=\lim_k \nu((X-\lambda I)^k).      \tag{3}
\]
For nonzero \(p,g\in\mathbb Z[i][z]\) write \(Z(pg)\) for the finite zero set and put
\[
             J=\bigcap_{m\ge1}\operatorname{im}(pg)(X)^m .
\]
This projection is invariant under \(X\), with
\[
          \mu_{X|_J}=\mu_X|_{\mathbb C\setminus Z(pg)},\qquad
          \ell_J(p(X)|_J)=\int_{pg\ne0}\log|p|\,d\mu_X\ge0.           \tag{4}
\]
The same integral remains nonnegative after removing all atoms of \(\mu_X\).
Neither stabilization of powers nor a lower bound on nonzero kernel dimensions is required.

## Argument

### Truncating the singular values of a power

Write \(H(T)=\tau\log^+|T|\), \(r_k=\tau(1)-\nu(B^k)\) and \(r=\lim r_k\).
By the [Brown formula for invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002), each kernel of \(B^k\) contributes its whole trace at zero.
Indeed the restriction is nilpotent and the successive kernel flag gives zero diagonal blocks.
Consequently \(r\ge\mu_B(\mathbb C\setminus\{0\})\).
For \(0<a<1\) direct comparison on positive singular values gives
\[
              \frac{\mathcal P(B^k)}k
                  \le \frac{H((B/a)^k)}k + r_k\log a .
\]
By C1505 (5), rescaled for the finite trace, this yields
\[
 c \le \int_{z\ne0}\log\max(a,|z|)\,d\mu_B(z)
           +\big(r-\mu_B(\mathbb C\setminus\{0\})\big)\log a .
\]
We used scaling of Brown measure, which follows from its logarithmic potential.
The integral is bounded above by \(\int\log^+|z|\,d\mu_B<\infty\).
Let \(a\downarrow0\).
The finite lower bound forces the coefficient of \(\log a\) to vanish.
Decreasing convergence of the remaining term proves (1).

### Atoms and primary spaces

For any nonzero polynomial \(f\), Brown measure of \(f(X)\) is the pushforward of \(\mu_X\).
Indeed factor \(f(z)-w\) for each \(w\) and apply [logarithmic multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and uniqueness of the logarithmic potential.
The pushforward has integrable positive logarithm by polynomial growth, and constants are immediate.
For Gaussian integer \(f\), (1) and (2) therefore give
\[
     \mu_X(Z(f))=\lim_k \nu(f(X)^k),\qquad
                   \int_{f\ne0}\log|f|\,d\mu_X\ge0.                  \tag{5}
\]
The right hand side of the mass equality is the sum over the distinct roots \(\lambda\) of the limits in (3).
Indeed relatively prime scalar powers split the kernel by the polynomial Bézout identity.
These finite direct sums have additive trace dimensions by polar decomposition of the summation map between the external sum and its image, as in [C1548](Yin_C_A1548_v1.md#eliminating-a-column-and-a-row).
A fixed positive multiplicity of a root only takes a subsequence of the same increasing dimensions.
Each separate limit is at most the corresponding point mass by invariant corners.
Equality of the sums gives equality at every algebraic point by taking a polynomial vanishing there.

Suppose a transcendental \(\lambda\) had mass \(w>0\).
For a fixed \(n\ge2\) and arbitrarily large integers \(D\), the construction in C347 gives a nonzero integer polynomial \(f\) of degree at most \(n\), height at most \(D\), with
\[
             0<|f(\lambda)|\le C_{n,\lambda}D^{1-(n+1)/2}.
\]
Indeed partition a square containing the values of the \((D+1)^{n+1}\) polynomials with coefficients from zero to \(D\) into fewer subsquares of this order of side length and take a difference.
Everywhere else use
\[
                 \log^+|f(z)|\le \log((n+1)D)+n\log^+|z|.
\]
Choosing \(n\) with \(w((n+1)/2-1)>\tau(1)\) makes the integral in (5) negative for sufficiently large \(D\), a contradiction.
This proves the assertion on atoms, and the general kernel upper bound gives (3) at the remaining points.

### The decreasing images

Let \(f=pg\).
Every image \(J_m=\operatorname{im} f(X)^m\) is invariant under \(X\) by commutation, as is their intersection.
The induced \(X\) on the quotient by \(J_m\) is annihilated by \(f^m\) and hence has Brown measure on \(Z(f)\) by the pushforward formula.
By (5), \(J\) has trace \(\mu_X(\mathbb C\setminus Z(f))\).
The Brown measure of the quotient by \(J\) dominates those of all quotients by \(J_m\), by the invariant flags.
Their masses tend to the trace of the quotient by \(J\), so its entire measure lies on \(Z(f)\).
Additivity gives the asserted measure of \(X|_J\).

For every integer \(l\ge1\), apply (5) to \(p^l g\).
The integration set is unchanged, and the positive parts for \(p\) and \(g\) are integrable.
At \(l=1\) finiteness of both negative parts on that set follows.
Dividing by \(l\) and taking \(l\to\infty\) gives the inequality in (4), with its equality by the Brown formula in the corner.
Finally exhaust all algebraic numbers by increasing finite zero sets of integer polynomials \(g\).
The integrand is absolutely integrable away from \(Z(p)\) by (5), so dominated convergence proves the assertion on the nonatomic part.

## Current assessment

[Selected decision](#decision-reviewed-power-masses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:33 |
| status | open |
| reason | The power limit argument, removal of roots and intersection of images await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Brown mass and logarithm from a lower bound along powers, with algebraicity and nonnegative integrals off zero sets under scalar polynomial tests. |
| argument | [Argument](#argument) | Use the positive logarithm limit at every scale, separate the primary masses and identify the Brown measure on the intersection of polynomial images. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Limit of the positive logarithms of powers for an element of the logarithmic ring. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown formula, uniqueness, positive logarithm and invariant corner decompositions. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Dimension for direct sums on the affiliated module. |
| support | [C347](Yin_C_A0347_v1.md#transcendental-points-and-small-polynomial-values) | Elementary pigeonhole argument at a transcendental point, repeated here. |

### Decision reviewed-power-masses

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:41 |
| status | proved |
| reason | I accept the proof after checking the sign of the excess rank term at small scales, the primary splitting, the transcendental test and the decreasing images against R1525. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Brown mass and logarithm from a lower bound along powers, with algebraicity and nonnegative integrals off zero sets under scalar polynomial tests. |
| argument | [Argument](#argument) | Use the positive logarithm limit at every scale, separate the primary masses and identify the Brown measure on the intersection of polynomial images. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Limit of the positive logarithms of powers for an element of the logarithmic ring. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown formula, uniqueness, positive logarithm and invariant corner decompositions. |
| dependency | [C1548](Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Dimension for direct sums on the affiliated module. |
| support | [C347](Yin_C_A0347_v1.md#transcendental-points-and-small-polynomial-values) | Elementary pigeonhole argument at a transcendental point, repeated here. |
| review | [R1525](../audits/reviews/Yin_R_A1525_v1.md#finding) | Independent inspection of the full statement and proof, including arbitrary affiliated powers and the nonatomic conclusion. |
