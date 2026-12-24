---
author: Yin
---
# Counting losses of trace rank in an entire operator family

For an entire family with finite trace on the output space, the trace rank attains its maximum except at countably many points.
At integers a lower bound on each rank loss forces a corresponding lower bound on the exponential type, with the maximum rank as multiplier.
The input can have infinite trace.

I developed this estimate for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It replaces a determinant of a maximal minor in the [integer frequency calculation](Yin_C_A1665_v1.md#counting-the-zeros) by a log determinant on a spectral subspace cut at the center of the disk.

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal semifinite trace \(\tau\), and let \(P,Q\) be projections with \(\tau(P)<\infty\).
Take an entire map \(T:\mathbb C\to P\mathcal M Q\) in operator norm.
Write \(r(z)\) for the trace of the range projection of \(T(z)\), and \(r=\sup_z r(z)\).
Then \(r(z)=r\) outside a countable set.

More precisely take any \(z_0\in\mathbb C\), \(h>0\), and
\[
             B=\mathbf1_{[h^2,\infty)}(T(z_0)T(z_0)^*),\qquad
             d=\tau(B)>0.
\]
For \(L>0\) and any finite set \(\Lambda\) of points \(a\ne z_0\) in the open disk of radius \(L\) about \(z_0\),
\[
 \sum_{a\in\Lambda}(d-r(a))_+\log\frac{L}{|a-z_0|}
       \le \frac{d}{2\pi}\int_0^{2\pi}
                  \log\|T(z_0+Le^{it})\|\,dt -d\log h.              \tag{1}
\]
If \(\|T(z)\|\le C e^{\sigma|\operatorname{Im} z|}\) with \(\sigma\ge0\), and \(r(n)\le r-b\) at all integers \(n\), then
\[
                                b\le r\sigma/\pi.                  \tag{2}
\]
No determinant-class assumption at a point of maximum rank is needed.

## Argument

### Submean estimate on a finite corner

For an analytic \(F\) with values in \(B\mathcal M Q\) on a neighborhood of a closed disk use
\[
                u_\epsilon=\tfrac12\tau_B\log(F F^*+\epsilon B)
                                     \qquad(\epsilon>0)
\]
with the restricted trace.
As in the [local comparison of C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison), this is subharmonic.
Indeed writing \(A=F F^*+\epsilon B\), the two complex derivatives give
\[
  2\partial_{\bar z}\partial_z u_\epsilon
    =\tau_B\!\left(A^{-1} F'
            (Q-F^*A^{-1}F)(F')^*\right)\ge0 .
\]
The first derivative uses \(\tau_B(A^{-1}F'F^*)\) for the derivative of twice the function.
This follows by cyclicity for polynomials and uniform approximation of the scalar derivative followed by integration on compact positive spectral intervals.
Then use the derivative of inversion.
The middle factor is positive since \(A^{-1/2}F\) is a contraction.
The circle means of a smooth function with nonnegative Laplacian are nondecreasing about each center by integrating the Laplacian over the disks.
Sending \(\epsilon\downarrow0\) in the submean inequality gives the same inequality for
\[
                  u(F)=\tfrac12\tau_B\log(F F^*)
\]
with zero counted and \(-\infty\) allowed, by monotone convergence with a common upper bound.

### Removing prescribed losses inside the disk

Start with \(F(z)=B T(z)\).
At \(z_0\) the product \(F F^*\) is bounded below by \(h^2 B\), so \(u(F(z_0))\ge d\log h\).
Take the points of \(\Lambda\) one at a time.
At each point \(a\) let \(E\le B\) be the orthogonal complement inside \(B\) of the current range closure of \(F(a)\).
All earlier modifications are invertible at \(a\).
Thus the current range projection has trace at most \(r(a)\) by polar decomposition, and \(\tau(E)\ge(d-r(a))_+\).
Set
\[
     g(z)=\frac{L(z-a)}{L^2-\overline{(a-z_0)}(z-z_0)}
\]
and replace \(F\) by \((B-E+g^{-1}E)F\).
The singularity is removable since \(E F(a)=0\), and the factor on the circle is unitary in \(B\).
At the center the factor is invertible and adds
\[
                            \tau(E)\log(L/|a-z_0|)
\]
to \(u\) by [bounded multiplicativity in the corner](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applied on both sides of \(F F^*\), with the trace returned to its original scale.
Applying the submean estimate after all modifications yields (1), since \(u(F)\le d\log\|T\|\) on the circle for the final family.
In particular the circle integral there is finite from below.

### Exceptional points and integer losses

If \(r>0\), take a sequence of centers and cutoffs for which \(d\to r\), using normality of the trace.
For each fixed pair, each \(\eta>0\) and each fixed \(L>0\), there are only finitely many points in the closed disk of half the radius with \(r(a)\le d-\eta\).
Indeed each contributes at least \(\eta\log2\) in (1).
The center itself cannot be such a point.
Taking a countable union over integer radii, reciprocal integer margins and the chosen pairs proves the countability assertion.
If \(r=0\) this is immediate.

Suppose now \(b>0\) under the hypotheses of (2).
For each fixed center and cut with \(d>r-b\), use all integers in the disk in (1).
The center cannot be an integer.
The sum of their logarithmic weights equals \(2L+O_{z_0}(1+\log L)\) as \(L\to\infty\), by integrating the count inside radius \(t\), equal to \(2t+O_{z_0}(1)\) for \(t\ge1\), against \(dt/t\).
The right side is at most \(2d\sigma L/\pi+O(1)\) by the growth bound.
Dividing by \(2L\) gives \(d-r+b\le d\sigma/\pi\).
Let \(d\to r\) to prove (2).

## Current assessment

[Selected decision](#decision-reviewed-entire-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:16 |
| status | open |
| reason | The submean argument, successive removals, countability and asymptotic constants await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite disk bound on sums of trace rank losses, countable exceptional set and exponential type obstruction from uniformly deficient integer evaluations. |
| argument | [Argument](#argument) | Use a spectral cut at the center, derive a submean inequality in the output corner, cancel zeros on their missing ranges and integrate the counting function of the integers. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local regularized logarithmic comparison, with the finite output version derived here. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity at the center in a finite trace corner. |

### Decision reviewed-entire-rank

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:19 |
| status | proved |
| reason | I accept the proof after independent inspection of the regularized submean inequality, the successive removal of rank defects and the integer counting constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite disk bound on sums of trace rank losses, countable exceptional set and exponential type obstruction from uniformly deficient integer evaluations. |
| argument | [Argument](#argument) | Use a spectral cut at the center, derive a submean inequality in the output corner, cancel zeros on their missing ranges and integrate the counting function of the integers. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local regularized logarithmic comparison, with the finite output version derived here. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity at the center in a finite trace corner. |
| review | [R1626](../audits/reviews/Yin_R_A1626_v1.md#finding) | Independent inspection of the full statement and proof, including infinite trace input and the lack of an original logarithm assumption. |
