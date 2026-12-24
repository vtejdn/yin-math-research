---
author: Yin
---

# Common trigonometric approximation of sparse logarithms on two subgroups

Two torus subgroups with matching short character relations carry a coupling that keeps the logarithms of the same sparse polynomial close in mean.
The mean error is of order at most the reciprocal of the relation length times two logarithms.
The exponent does not deteriorate with the number of terms.
This also gives one trigonometric polynomial approximating the logarithm on both subgroups, including when a root has high multiplicity.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the uniform sublevel estimate of C1790](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
The approximation uses the original characters.

## Statement

Write \(\mathbb T=\mathbb R/\mathbb Z\), \(e(y)=\exp(2\pi i y)\).
Take closed subgroups \(G_1,G_2\) of \(\mathbb T^r\) with Haar probability, each having torsion-free character group.
Suppose that for every \(m\in\mathbb Z^r\) with \(\|m\|_1\le N\), \(N\ge2\), the character \(e(m\cdot y)\) is identically one on both groups or on neither.
Take
\[
           f(y)=c_0+\sum_{j=1}^r c_j e(y_j),\qquad F=\log|f|.
\]
Combine equal characters on the groups.
Assume the maximum modulus of the resulting coefficients is one.
The grouping is common by the tests of length two.
Write \(L=\log(2N)\).

There is a coupling of the two Haar laws, independent of \(f\), for which
\[
                  \mathbb E|F(y_1)-F(y_2)|\le C_r L^2/N.             \tag{1}
\]
There is one real trigonometric polynomial \(P\) supported on \(\|m\|_1\le N\) with
\[
   \max_{j=1,2}\|P\|_{L^\infty(G_j)}\le C_r L,\qquad
   \max_{j=1,2}\|F-P\|_{L^p(G_j)}^p\le C_{r,p} L^{p+1}/N
                               \quad(1\le p<\infty).                  \tag{2}
\]
One may take the two groups equal.
A term with an arbitrary character as its label may be made constant by multiplying \(f\) by the inverse character and using differences as the other labels.

## Argument

Keep just one coordinate per combined class, choosing the constant if available and setting the other coefficients to zero.
Thus the retained formula on the ambient torus has all coefficients bounded by one, and \(|f|\le r+1\).
Assume \(r\ge1\), the constant case being immediate.
By [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) on either group,
\[
                     \Pr(F<-t)\le C_r e^{-t/r}\qquad(t\ge0).          \tag{3}
\]
Indeed the law is the character law of a finite list in a torsion-free abelian group, as seen by integrating all characters.
We can restrict to sufficiently large \(N\) depending on \(r\), since for bounded \(N\) the independent coupling and \(P=0\) suffice by (3).

### Logarithmic changes under a short translation

Use the maximum coordinate distance to zero, denoted by \(|v|_{\mathbb T}\).
For \(G\) either subgroup and \(v\in G\) of distance \(\delta\le1/100\),
\[
                  \mathbb E_{y\in G}|F(y+v)-F(y)|
                          \le C_r\delta\log(2/\delta),                \tag{4}
\]
with value zero at \(\delta=0\).
Take the coordinate lifts of \(v\) in \([-\delta,\delta]\).
As a function of real \(t\), the square \(|f(y+tv)|^2\) has at most \(C_r\) intervals of monotonicity on \([0,1/(10\delta)]\).

For detail, the derivative is a sum of at most \((r+1)^2\) real sine and cosine pairs with distinct positive angular frequencies at most \(4\pi\delta\).
A single nonzero pair has at most one zero on the interval.
For a sum \(u\) of several nonzero pairs, remove one frequency \(\omega\) by \(u''+\omega^2u\).
This leaves a nonzero sum with one fewer frequency by linear independence of distinct exponentials, also seen by differentiating at zero and using the Vandermonde determinant.
Take \(w(t)=\cos(\omega(t-t_0))\) with \(t_0\) the interval midpoint, so \(w>0\).
Since
\[
                  (w^2(u/w)')'=w(u''+\omega^2u),
\]
Rolle's theorem shows the number of distinct zeros drops by at most two.
Induction gives the assertion, allowing also the identically zero derivative.

On these intervals \(F_A=\max(F,-A)\) along the path has total variation at most \(C_r(A+1)\), defining \(F_A=-A\) at zeros.
Sum the absolute changes over successive integer steps in the interval.
After averaging over \(G\), all the steps have the same mean by translation invariance.
Their number is at least \(1/(20\delta)\).
Thus the mean change of the truncated function is at most \(C_r\delta(A+1)\).
Taking \(A=2r\log(2/\delta)\) and using (3) at both ends proves (4).

### A coupling by short characters

Fix \(A_0=20(r+1)\), choose \(q=\lceil C_r' L\rceil\) and \(m=\lfloor N/(2rq)\rfloor\) and use the kernel
\[
               K(v)=\prod_{j=1}^r
                 \left|\frac1m\sum_{l=0}^{m-1}e(l v_j)\right|^{2q}.
\]
It has nonnegative Fourier coefficients, value one at zero and support of \(\ell^1\) length at most \(N/2\).
Integration over either group gives the same number \(Z\ge (2N+1)^{-r}\).
Indeed the constant Fourier coefficient dominates each coefficient since \(K\ge0\), and the coefficients sum to one.
The geometric sum bound shows that for \(|v|_{\mathbb T}\ge1/m\) we have \(K(v)\le 2^{-2q}\).
Choose \(C_r'\) large enough for \(K(v)/Z\le N^{-2A_0-4}\) there.
Write \(\delta=1/m=O_r(L/N)\).

For either ordered choice \(G,G'\) of the two groups, allowing repetitions, use the law
\[
                    Z^{-1}K(y'-y)\,dy\,dy'\qquad(y\in G,\ y'\in G').
\]
Here and below the differentials denote Haar probabilities.
For fixed \(y\in G\) the integral of the kernel over \(G'\) is \(Z\), since the characters surviving that integration are also trivial on \(G\).
The kernel is even, giving the other marginal as well.
Moreover if \(D\) is any trigonometric polynomial of length at most four, then
\[
        \mathbb E(D(y'-y)\mid y)
                     =Z^{-1}\int_G K(v)D(v)\,dv.                    \tag{5}
\]
Indeed \(KD\) has length at most \(N\) for large \(N\), so the same reasoning applies.
We may choose \(D\) separately for each \(y\).

### Controlling the change by a fixed finite set of translations

For \(y\in G\) put \(D_y(v)=|f(y+v)|^2-|f(y)|^2\).
On \(G\cap\{|v|_{\mathbb T}\le\delta\}\) there are points \(v_1,\ldots,v_b\), \(b\le C_r\), independent of \(y\), such that
\[
                 \sup |D_y|\le C_r \max_i |D_y(v_i)| .               \tag{6}
\]
In fact all these functions belong to the same finite-dimensional space generated by the characters of length at most two restricted to this compact set.
For a basis of the restricted space choose as many points as its dimension maximizing the absolute determinant of the evaluation matrix.
The maximum is nonzero because evaluations span the dual.
Each evaluation is a linear combination of these with coefficients bounded by one, by row replacement in that determinant.

Using (5) with \(D=D_y^2\), the remote bound on \(K/Z\) and (6) gives
\[
  \mathbb E(|D_y(y'-y)|\mid y)
          \le C_r\left(\max_i |D_y(v_i)|+N^{-A_0-2}\right).          \tag{7}
\]
Only the second moment in the original group is needed here, by Cauchy–Schwarz.
Write \(B_y=\max_i|F(y+v_i)-F(y)|\), finite almost everywhere.
Then \(\max_i |D_y(v_i)|/|f(y)|^2\le e^{2 B_y}-1\).
Conditional concavity of the logarithm and (7) imply
\[
 \begin{split}
   2\mathbb E\big((F(y')-F(y))_+\mid y\big)
     &\le \log\left(1+\frac{\mathbb E(|D_y(y'-y)|\mid y)}{|f(y)|^2}\right)\\
     &\le C_r B_y+\log(1+C_r N^{-A_0-2} e^{-2F(y)}).
 \end{split}
\]
For the last inequality use \(1+C(e^x-1)\le e^{Cx}\) for \(C\ge1,\ x\ge0\).
The first term has mean \(O_r(L^2/N)\) by (4).
The second has mean \(O_r(N^{-2})\) by splitting at \(F(y)=-(A_0/2)\log N\) and integrating the lower tail (3).
Interchanging the two marginals proves (1).

### One approximation on both groups

For \(A=A_0\log N\), take
\[
                         P(y)=Z^{-1}\int_{G_1} K(y'-y) F_A(y')\,dy' .
\]
This polynomial has the required support and supremum bound on both groups by the marginal calculation.
With \(y\) on either group, (1) for the corresponding pair and contraction of differences by truncation give
\(\mathbb E|P(y)-F_A(y)|\le C_r L^2/N\).
The absolute difference is at most \(C_r L\), giving the desired \(p\)-th moment estimate by multiplication.
Equation (3) bounds the truncation cost in \(p\)-th moment by \(C_{r,p}e^{-A/r}\).
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-log-coupling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:29 |
| status | open |
| reason | The uniformity over subgroups, short translations and conditional estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A logarithmic coupling and a common approximation on two torus subgroups with matching short relations. |
| argument | [Argument](#argument) | Short translations have bounded mean logarithmic cost. A kernel transfers their second moment tests and a finite set of translations controls the positive logarithmic difference. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) at fixed term count. |

### Decision reviewed-log-coupling

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:34 |
| status | proved |
| reason | I accept both estimates because the moment tests transfer in both directions and the fixed finite translations control the logarithmic error uniformly, including after characters coincide. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A logarithmic coupling and a common approximation on two torus subgroups with matching short relations. |
| argument | [Argument](#argument) | Short translations have bounded mean logarithmic cost. A kernel transfers their second moment tests and a finite set of translations controls the positive logarithmic difference. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) at fixed term count. |
| review | [R1760](../audits/reviews/Yin_R_A1760_v1.md#finding) | Independent inspection of both estimates, the short translation and kernel arguments and the invoked sublevel estimate. |
