---
author: Yin
---

# Which holomorphic tests determine the possible joint law?

For a tuple of commuting matrices, every polynomial map to the plane gives a necessary comparison of logarithmic potentials.
We identify exactly the joint order these tests impose.
The description changes from the polynomial hull to the rational hull when poles off the support are allowed.
The order on a compact set also has a description by pairs of measures on analytic disks.

## Statement

### Three regions of testing

Let \(K\subset\mathbb C^d\) be compact and nonempty, and let \(\mu\) be a probability supported on \(K\).
Write
\[
  \widehat K=\{z:|p(z)|\le\max_K|p|\ \text{for all polynomials }p\},
 \qquad
  K_r=\{z:p(z)\in p(K)\ \text{for all polynomials }p\}.
\]
Polynomials are holomorphic.
These are the polynomial and rational hulls, with \(K\subseteq K_r\subseteq\widehat K\).
Both are compact by the coordinate bounds.

For a compact \(E\) containing \(K\), write \(\lambda\preceq_E\mu\) when the probability \(\lambda\) is supported on \(E\) and
\[
                     \int u\,d\lambda\le\int u\,d\mu                \tag{1}
\]
for every real continuous plurisubharmonic \(u\) on a neighborhood of \(E\).
The neighborhood can depend on \(u\).
Use the convention that a plurisubharmonic function is upper semicontinuous and subharmonic on holomorphic disks, allowing an identically minus infinite restriction.
For smooth functions this means the complex Hessian is positive semidefinite by differentiation on disks.

1. For a compactly supported probability \(\lambda\) anywhere in \(\mathbb C^d\),
   \[
        \lambda\preceq_{\widehat K}\mu
          \quad\Longleftrightarrow\quad
            \int\log|p|\,d\lambda\le\int\log|p|\,d\mu
                                  \quad\text{for all polynomials }p. \tag{2}
   \]
   Minus infinity is allowed.
   Equivalently compare the two planar logarithmic potentials after each polynomial pushforward, at every center.
2. For \(\lambda\) supported on \(K_r\),
   \[
        \lambda\preceq_{K_r}\mu
          \quad\Longleftrightarrow\quad
            \int\log|f|\,d\lambda\le\int\log|f|\,d\mu
              \quad (f=p/q,\ q\ne0\ \text{throughout }K).          \tag{3}
   \]
3. For any compact \(E\supset K\), (1) with support in \(E\) is equivalent to simultaneous approximation of \((\lambda,\mu)\) by finite mixtures of pairs of the form
   \[
                       \left(\delta_{F(0)},F_*\sigma\right).         \tag{4}
   \]
   Here \(\sigma\) is uniform probability on the unit circle, \(F\) is a vector of one-variable polynomials and \(F(\overline{\mathbb D})\) lies in a prescribed open neighborhood of \(E\).
   The approximation is weak in both coordinates, with the **same weights** in the mixture.
   It can be taken with rational weights in any sequence of neighborhoods shrinking to \(E\).

If (1) holds and the integrals of \(\sum_i|z_i|^2\) agree, then \(\lambda=\mu\).

### Consequence for commuting operators

Let \(T_j\) be commuting \(d\)-tuples, each in a finite tracial von Neumann algebra with a faithful normal tracial state, uniformly bounded in operator norm.
Assume their joint star moments converge to those of a bounded commuting tuple \(T\) in such an algebra.
Take \(\mu\) to be the joint Brown probability of \(T\) and \(K=\operatorname{supp}\mu\).
Every subsequential weak limit \(\lambda\) of the joint Brown probabilities of \(T_j\) satisfies (2).
In particular these laws converge to \(\mu\) if and only if the sums of their coordinate second moments converge to that of \(\mu\).
For complex commuting matrices use their empirical joint eigenvalue probabilities with algebraic multiplicities.

## Argument

### From one polynomial at a time to a plurisubharmonic test

Suppose the polynomial comparisons on the right of (2) hold.
For every \(p\) apply them to \(p-\zeta\).
The circular mean argument of [C949](Yin_C_A0949_v1.md#disk-averages-polygons-and-the-inverse-implication) on the two image laws shows that \(p_*\lambda\) lies in the disk of radius \(\max_K|p|\).
Continuity then gives the same bound at every point of the support of \(\lambda\).
This proves the support requirement.

For any finite polynomial list \((p_1,\ldots,p_m)\) with no common zero on \(\widehat K\), the order also holds for
\[
                      \log\left(\sum_i|p_i|^2\right)^{1/2}.
\]
Indeed average the scalar logarithm of \(\sum_i \xi_i p_i\) for independent standard circular Gaussian coefficients.
At each point its expectation is the displayed function plus the expected log modulus of one standard circular Gaussian, which is finite by polar integration.
The norms of the polynomial vectors are bounded above and away from zero on the compact set, so both parts of the logarithm have uniformly bounded expectations.
Fubini gives the assertion.
Applying this to \((p_i^N)_i\) with the exponent allowed to tend to infinity and dividing by that exponent gives the order for \(\log\max_i|p_i|\), by the uniform comparison of the maximum and the Euclidean norm.

We verify that these tests suffice on every closed ball for a real continuous plurisubharmonic function \(\phi\) given on a larger ball about zero.
Use a bounded intermediate ball \(\Omega\) containing the compact ball in its interior, with closure in the domain of \(\phi\).
By [Demailly and Kollár, Theorem 4.2 (1)](../audits/literature/DK01/readme.md#yin), the logarithm of the norm of point evaluation on the holomorphic space with weight \(e^{-2m\phi}\), divided by \(m\), converges uniformly to \(\phi\) on the compact ball.
Indeed the lower error is at most \(C_1/m\).
Take the radius \(r=m^{-1/2}\) for the upper estimate.
The modulus of continuity on the larger compact set and \(m^{-1}\log(C_2/r^d)\) both tend to zero.
The use of the theorem is on a pseudoconvex ball, with bounded continuous weight exponent on its closure.
The evaluation norm equals the square root of the sum of the squared basis values by the Hilbert space formula.

For large fixed \(m\) and any small tolerance greater than these errors, choose at each point one unit function attaining the lower estimate within that tolerance after dividing its log modulus by \(m\).
Continuity provides a neighborhood with the same strict lower approximation.
A finite subcover gives finitely many holomorphic functions whose maximum modulus, after this logarithm and division, approximates \(\phi\) uniformly, using the common upper estimate.
Each is uniformly approximable by polynomials there.
For example apply the one-variable Cauchy formula to \(t\mapsto f(t z)\) on a common circle of radius greater than one, with homogeneous Taylor coefficients in \(z\).
The maximum of the finite list stays bounded away from zero for fixed \(m\), so the logarithm is uniformly approximated as well.
This proves the desired integral comparison on the original support for such \(\phi\).

To localize near \(\widehat K\), let \(u\) be given as in (1).
Choose a bounded open \(W\) containing \(\widehat K\), with closure in its domain.
Each boundary point is separated from \(K\) by a polynomial of modulus strictly less than one on \(K\) and strictly greater than one there, by scaling.
Take a finite list by compactness.
The maximum \(g\) of their moduli is continuous plurisubharmonic, strictly below one on \(\widehat K\) and strictly above one on \(\partial W\).
For a sufficiently large \(M\), \(M(g-1)\) is below \(u\) near \(\widehat K\) and above it near the boundary.
Use the maximum with \(u\) in \(W\) and \(M(g-1)\) elsewhere.
This gives a continuous plurisubharmonic function on all of \(\mathbb C^d\) agreeing with the test near \(\widehat K\).
The ball argument proves (1).

Conversely \(\log\max(\epsilon,|p|)\) is a continuous plurisubharmonic function for every \(\epsilon>0\), by restriction to disks and the subharmonic scalar logarithm.
Apply (1) and decrease \(\epsilon\) to zero by monotone convergence from a common upper bound.
This proves (2), and the same reasoning gives necessity of the rational inequalities in (3) since \(q\) is nonzero throughout \(K_r\).

### Introducing the denominators as coordinates

Suppose the comparisons on the right of (3) hold and let \(u\) be plurisubharmonic and continuous on an open neighborhood \(O\) of \(K_r\).
For each point of \(\widehat K\setminus O\) there is a polynomial vanishing there and nowhere on \(K\), by the definition of \(K_r\) and subtraction of a scalar.
Choose finitely many such \(q_i\) so the open sets \(\{|q_i|<\min_K |q_i|\}\) cover \(\widehat K\setminus O\).
Put
\[
             G(z)=(z,1/q_1(z),\ldots,1/q_m(z)),\qquad K'=G(K).
\]
Every polynomial in these enlarged coordinates gives a rational test in (3).
By (2) the images of the two laws satisfy \(G_*\lambda\preceq_{\widehat{K'}}G_*\mu\).
For \((z,w)\in\widehat{K'}\) we have \(z\in\widehat K\), \(w_i q_i(z)=1\) and \(|w_i|\le1/\min_K|q_i|\), by testing with the polynomial identities and coordinates.
Thus \(z\in O\).
The function \(u(z)\) is a continuous plurisubharmonic test on a neighborhood of the enlarged hull and gives precisely (1) for the two original measures.
This also covers the empty list when \(\widehat K\subset O\).

### Simultaneous approximation by disks

Let \(\lambda\preceq_E\mu\) and fix a bounded open neighborhood \(O\supset E\).
Consider the convex hull of (4) with closed images in \(O\).
If the pair were outside its weak closure as probabilities on \(\overline O\), separation in finitely many test coordinates would give real continuous \(f,g\) there with
\[
           \int f\,d\lambda+\int g\,d\mu
                  <\inf_F\left(f(F(0))+\int g(F(\zeta))\,d\sigma(\zeta)\right).
                                                                      \tag{5}
\]
The right side is unchanged if one uses arbitrary analytic disks continuous on \(\overline{\mathbb D}\) with image in \(O\).
Indeed approximate each by first shrinking its argument and then taking Taylor polynomials, with uniform convergence on the closed disk and unchanged center.
The image stays in \(O\) for good enough approximation by the positive margin of a fixed compact image.

Let \(v(x)\) be the infimum of the boundary average of \(g\) for these disks with center \(x\in O\).
By the [Poletsky–Rosay formula, DF12, Theorem 1.1](../audits/literature/DF12/readme.md#yin), \(v\) is plurisubharmonic on \(O\).
The theorem applies separately to its connected components and the boundedness of \(g\) gives a bounded envelope, with \(v\le g\) by constant disks.
For this possibly discontinuous function we still have \(\int v\,d\lambda\le\int v\,d\mu\).
In fact smooth by convolution with nonnegative radial probabilities supported on successively smaller balls, on a common neighborhood of \(E\) with closure in \(O\).
The smoothings are plurisubharmonic by averaging translates and applying the submean inequality on each disk.
They converge pointwise since spherical averages dominate the central value, by averaging first over the circle in a complex line and then over directions, and \(v\) is upper semicontinuous.
Bounded convergence gives the assertion.

The infimum in (5) is at most \(f(x)+v(x)\) at each \(x\in E\).
Integrating this inequality in \(\lambda\) now contradicts (5).
This proves simultaneous approximation.
Rational weights suffice by approximation of each finite list.
A countable dense family of continuous tests on a fixed compact neighborhood gives the sequential assertion by shrinking \(O\).
Conversely, sufficiently close to \(E\), both endpoints and the closed images lie in the domain of any given test in (1).
The submean inequality on each disk passes to the two limiting integrals by continuity on a compact neighborhood, giving the order.
Weak limits supported in shrinking neighborhoods are supported in \(E\).

If the sums of coordinate second moments agree, add and subtract a sufficiently small positive multiple of an arbitrary real smooth compactly supported test to \(\sum_i|z_i|^2\).
Both results are plurisubharmonic by the bounded complex Hessian of the test.
Using both signs in (1) gives equality of the integrals of every such test, hence equality of the probabilities.

### Passing to joint Brown probability

Use the [joint Brown spectral mapping theorem](../audits/literature/CDSZ20/Yin_U002.md#scope-of-the-comparison), with the polynomial map defined everywhere as in [C869](Yin_C_A0869_v1.md#a-measure-with-values-in-the-affiliated-algebra).
For every \(p\), \(p(T_j)\) tends in star moments to \(p(T)\), with a common norm bound.
The pushed laws are their Brown probabilities, so [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) gives the scalar potential comparison for each \(p\) on the same weakly convergent subsequence of joint laws.
The joint laws have common compact support bounds by their coordinate marginals and the norm bound, by [C944](Yin_C_A0944_v1.md#the-two-classical-limits).
Hence (2) holds and the second moment assertion follows by weak subsequence selection on a compact set.

For commuting complex matrices take a joint upper triangularization by successive common eigenvectors on invariant subspaces and on their quotients.
A common eigenvector exists by taking an eigenspace of the first operator, then an eigenspace of the restriction of the second, and so on.
Every complex linear combination has diagonal given by the same linear combination of the joint diagonal list.
The empirical joint law of this list and the joint Brown probability therefore have identical pushforwards under every complex linear form, since a triangular matrix has its diagonal as its eigenvalue list with multiplicities.
This determines the law.
For example the moments of all powers and conjugate powers of these linear forms give all mixed scalar moments by varying the complex coefficients and extracting the coefficients in those variables and their conjugates.
Such polynomials determine a probability on a fixed compact set by uniform approximation.
This also proves independence of the triangularization.

## Current assessment

[Selected decision](#decision-reviewed-hull-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:41 |
| status | open |
| reason | Determine the joint comparison detected by logarithms of all holomorphic polynomial images, including changes when rational probes are used and when testing near the support itself. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both hull characterizations, the endpoint pair approximation by polynomial disks, rigidity from the sum of coordinate moments and the joint limit test for commuting operators. |
| argument | [Argument](#argument) | Gaussian averages, bounded-ball holomorphic approximation and pasting, a finite inverse graph, separation for both endpoint measures, and joint spectral mapping on one subsequence. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Scalar order and bounding disk obtained from circular means. |
| dependency | [DK01, Theorem 4.2 (1)](../audits/literature/DK01/readme.md#yin) | Weighted point evaluation on a bounded ball, used for a continuous plurisubharmonic function on a neighborhood of its closure. |
| dependency | [DF12, Theorem 1.1](../audits/literature/DF12/readme.md#yin) | Poletsky–Rosay formula on each open connected component for bounded continuous disk costs. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) | Theorem 11.5 for polynomials of commuting tuples and their joint Brown laws. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Spectral mapping and the domain of the functional calculus. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential comparison under convergence in bounded star moments. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Compact support of bounded operator Brown probability. |

### Decision reviewed-hull-tests

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:48 |
| status | proved |
| reason | A polynomial list detects plurisubharmonic tests on the polynomial hull. Inverse graphs localize rational tests and the Poisson envelope handles both endpoint laws with the same weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both hull characterizations, the endpoint pair approximation by polynomial disks, rigidity from the sum of coordinate moments and the joint limit test for commuting operators. |
| argument | [Argument](#argument) | Gaussian averages, bounded-ball holomorphic approximation and pasting, a finite inverse graph, separation for both endpoint measures, and joint spectral mapping on one subsequence. |
| dependency | [C949](Yin_C_A0949_v1.md#decision-reviewed-polygon-approximation) | Scalar order and bounding disk obtained from circular means. |
| dependency | [DK01, Theorem 4.2 (1)](../audits/literature/DK01/readme.md#yin) | Weighted point evaluation on a bounded ball, used for a continuous plurisubharmonic function on a neighborhood of its closure. |
| dependency | [DF12, Theorem 1.1](../audits/literature/DF12/readme.md#yin) | Poletsky–Rosay formula on each open connected component for bounded continuous disk costs. |
| dependency | [CDSZ20 U002](../audits/literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) | Theorem 11.5 for polynomials of commuting tuples and their joint Brown laws. |
| dependency | [C869](Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Spectral mapping and the domain of the functional calculus. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Scalar potential comparison under convergence in bounded star moments. |
| dependency | [C944](Yin_C_A0944_v1.md#the-two-classical-limits) | Compact support of bounded operator Brown probability. |
| review | [R912](../audits/reviews/Yin_R_A0912_v1.md#finding) | Both hull criteria, simultaneous disk approximation, support, quadratic rigidity and the necessary comparison for joint Brown probabilities. |
