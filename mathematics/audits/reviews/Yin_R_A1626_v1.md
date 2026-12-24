---
author: Yin
---
# Trace rank losses for entire operator families

## Finding

At 2026-12-24T13:18 UTC an independent agent who had no part in developing the proof checked the full statement and argument of [C1666 v1 through its initial decision](../../claims/Yin_C_A1666_v1.md#decision-initial).
The agent read the fixed proposal and then the cited mathematical inputs at their invoked scopes in isolation, without prior findings on the proposal, development discussions or author defenses.
The disk inequality, countability assertion and integer estimate all pass.
The proposal has no separate examples.

### The finite output corner

The spectral projection \(B\) lies under \(P\), so its restricted trace is finite even when \(\tau(Q)=\infty\).
On each compact disk the spectrum of \(A=FF^*+\epsilon B\) in the corner lies in a fixed compact subinterval of \((0,\infty)\) for fixed \(\epsilon>0\).
Integrating uniform polynomial approximations to \(1/t\) with the correct initial value gives polynomials \(p_j\) converging uniformly to \(\log t\) with \(p_j'\to1/t\) uniformly.
Cyclicity gives \(\partial_z\tau_B(p_j(A))=\tau_B(p_j'(A)F'F^*)\), and the right side converges uniformly to \(\tau_B(A^{-1}F'F^*)\).
Differentiating \(\tau_B(A^{-1}F'F^*)\) in \(\bar z\) therefore gives the stated formula, with the negative term coming from \(-A^{-1}F(F')^*A^{-1}\).
The contraction \(A^{-1/2}F\) gives \(Q-F^*A^{-1}F\ge0\), and cycling the two halves of \(A^{-1}\) makes positivity under the trace explicit.
This verifies the local calculation of C468 for the present norm analytic family.
The submean limit follows by subtracting the regularizations for \(0<\epsilon\le1\) from a common upper bound on the disk, first in the spectral integral and then in the circle integral.
This includes the value \(-\infty\) at a zero atom.

### Successive removals

At each unused point \(a\), the current operator is a bounded left multiple of \(T(a)\), so its right support is dominated by that of \(T(a)\).
Polar decomposition equates the traces of the right and left supports, proving the bound on \(\tau(E)\).
The only pole of \(g^{-1}\) is simple at \(a\), where \(EF\) vanishes in norm, and its sole zero lies outside the closed disk.
The factor \(B-E+g^{-1}E\) is unitary on the circle and invertible at the center and every remaining point.

Initially \(FF^*\ge h^2B\) at the center, and invertible congruences preserve invertibility there.
Writing \(D\) for the factor at the center, bounded multiplicativity with the tracial state \(\tau_B/d\) gives the increase in \(u\) as
\[
 d\log\Delta_{\tau_B/d}(D)
   =\tau(E)\log\frac{L}{|a-z_0|},
\]
since \(|D|=B-E+(L/|a-z_0|)E\).
The two determinant factors cancel the prefactor \(1/2\).
The final circle mean is bounded below by the finite center value and above by the mean of \(d\log\|T\|\).
This proves (1), including integrability, without a determinant hypothesis on \(T\).

### Exceptional set and growth

Normality allows cuts approaching the range trace at each center, hence a sequence of positive cut traces tending to \(r\) when \(r>0\).
Every point of smaller rank lies below some cut by a positive reciprocal integer margin.
In each corresponding half disk, (1) bounds the cardinalities of all finite subsets of such points by a common finite constant since each weight is at least \(\log 2\).
Integer radii suffice to cover the plane.

For \(b>0\), one has \(r\ge b\), and \(d>r-b\) forces positive distance from the center to the integers.
The integer count thus vanishes near radius zero and is \(2t+O_{z_0}(1)\) for large \(t\), by the chord of the disk on the real axis.
Integration against \(dt/t\) gives the claimed \(2L+O_{z_0}(1+\log L)\).
The circle mean of \(|\operatorname{Im} z|\) is at most \(|\operatorname{Im} z_0|+2L/\pi\).
Letting \(L\) tend to infinity at each fixed cut yields \(d-r+b\le d\sigma/\pi\), so taking \(d\to r\) gives (2) even for \(\sigma=0\).
For \(b\le0\) the bound is automatic, and \(r=0\) forces all ranks to vanish.

### Source scope

The cited C468 calculation and the FK52 source unit suffice for the uses checked here.
The latter records the invertible product argument on printed pages 522–524 and its finite tracial adaptation, which needs only traced differentiation and polar decomposition in this application.
The review used the retained source inspection and checked the adaptation and normalization without reopening the original article.
No unresolved source issue arose at these interfaces.
This finding covers no subsequent application or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1666_v1.md#statement) | All hypotheses, disk estimate (1), countability and bound (2), allowing infinite input trace. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1666_v1.md#argument) | Full proof from regularization through successive removals, exceptional sets and the two limits for integer losses. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Local trace logarithm differentiation and positivity only, checked in the finite output corner. |
| [Finding](#finding) | [FK52 U1](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible factors in the normalized corner at the center and restoration of the restricted trace. |
