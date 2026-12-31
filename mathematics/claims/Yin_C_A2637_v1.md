---
author: Yin
---

# Which primitive integer coefficients contribute to large circle maxima?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), consider the actual integral columns in [C2629 (9)](../claims/Yin_C_A2629_v1.md#integral-columns-for-the-scalar-kernels).
Even after division by their full integer content, the small coefficients are negligible.
The large ratios in that test can be detected near angle zero using only large coefficients with many others of comparable size and phase on the same orbit.
A strategy delegate for Yin developed this test, and the main agent checked the primitive content calculation and included a finite choice of angles.

## Statement

Use the notation and hypotheses of [C2629](../claims/Yin_C_A2629_v1.md#statement), in particular an injective integral square input on any discrete group with the summed trace, \(N=\|A\|_{\ell^1}\), \(h=n(L+1)\), and \(d=2^{8h}L^{2h}\).
Write
\[
 a_j=\|z_j\|_2/d,\qquad u_j=U_g(z_j)/d,\qquad r_j=u_j/a_j,\qquad
 c_j=\gcd\{|z_j(i,x)|:z_j(i,x)\ne0\}.
\]
Take the representatives with \(w\)-exponent zero.
For each \(r_j\ge128\) there is an angle
\[
             0\le\theta_j\le\min(\pi,96\pi^2/r_j)
\]
with the following property.
Put \(q_j=\lfloor r_j/128\rfloor\) and take the primitive integer column \(b_j=z_j/c_j\).
Delete the entries of magnitude at most \(2^h\) in \(b_j\).
Partition the circle into \(q_j\) consecutive equal half-open arcs, starting at angle zero.
For each remaining entry \(b=b_j(i,xg^l)\), classify it by the output coordinate, orbit, dyadic interval \([2^a,2^{a+1})\) containing \(|b|\), and the arc containing \(\operatorname{sgn}(b)e^{il\theta_j}\).
Delete also every class of size less than \(q_j\).
Form \(v_j\) by evaluating the retained vector Fourier series at \(\theta_j\), taking its Euclidean length and multiplying by \(c_j/d\).
Then
\[
    u_j/16\le v_j\le 2u_j,\qquad
    S_n\le 3072+16\sum_{r_j\ge128}a_j v_j,\qquad
    \sum_{r_j\ge128}a_j v_j\le 2 S_n.                       \tag{1}
\]
The angles may be chosen separately for each \(j\) from the grid of \(8192h^2\) equally spaced angles starting at zero.
One can use the largest retained length over the indicated grid points in the angle range, with the same estimates.
The upper bound is valid for each choice there.
The estimate uses the weighted sum throughout, in view of the [failure for squared maxima](../claims/Yin_C_A2629_v1.md#why-the-squares-of-the-maxima-do-not-suffice).

Thus uniform bounds for the restricted sum in (1) are equivalent to the tests for both questions of A0006 v2 under the injective reduction in C2629, with exactly the same scope in groups and complexity.
The assertion is a restriction on the coefficients to be used in the test and supplies no bound on that sum.

## Argument

### Size after removing the content

Put \(p=2h-1\).
Let \(\ell_j\) denote the coefficient of \(t^{p-1}\) in \(R_j\).
It is nonzero.
Indeed the absolute leading coefficient of \(Q_j\) in \(t/L\) before rounding is
\[
 \frac{2^{2h-1}}{n^2 L^2 T_h(1+2/h^2)}
                  \left(\frac{nL}{h}\right)^{2h}\ge \frac1{8h^2}.
\]
This follows from the Chebyshev recurrence and \(T_h(1+2/h^2)\le\cosh(2)<4\), since \(\cosh(2/h)\ge1+2/h^2\).
The rounding error is at most \(2^{-8h}\), and the coefficient bound in C2629 gives \(|\ell_j|\le d(9^h+1)L^{1-p}\).

To bound \(c_j\), use the matrix \(C\) of signs in [C2601](../claims/Yin_C_A2601_v1.md#statement) and let \(d_a\) be the identity coefficient of \((A_0^* A_0)_{aa}\).
For the step from column \(t\) to row \(r\) of \(M\), the coefficient at \(s_{r1}^{-1} w s_{t2}\) is
\[
                  E_{rt}=-\sum_a C_{ar} C_{at} d_a .
\]
Indeed the exponent of \(v\) must vanish between the two free letters, and \(2-w-w^{-1}\) supplies the indicated sign.
For \(t_0=1\) and arbitrary \(t_1,\ldots,t_p\), take the product of those words for the steps \(t_{i-1}\) to \(t_i\), with the last step leftmost.
Every pair of adjacent free letters between successive \(w\)'s has different second indices.
The normal form therefore has \(2p\) free letters and \(p\) intervening nonidentity syllables from \(H\).
In a product of \(p\) terms no free cancellation or missing \(H\) syllable can give this form.
Reading it recovers every step, and lower powers cannot contribute.
Thus the corresponding coefficient in row \(t_p\) of the bottom block of \(z_j\) equals \(n\ell_j\prod_i E_{t_i t_{i-1}}\).

Fix a padded index \(\alpha\), so \(d_\alpha=1\).
Orthogonality of the sign rows gives
\[
             \sum_r C_{\alpha r}C_{\alpha t} E_{rt}=-K
\]
for every \(t\).
Multiply each path coefficient by the product of these signs and sum successively over \(t_p,\ldots,t_1\).
This gives \(c_j\mid n\ell_j(-K)^p\), so
\[
                c_j/d\le nL(9^h+1)(K/L)^p.                      \tag{2}
\]
The column has at most \(2\sum_{i=0}^p L^i\le4L^p\) occupied entries by integrality and \(\|M\|_{\ell^1}\le L\).
The discarded small primitive entries, in the normalization \(z_j/d\), have Euclidean norm at most
\[
  2L^{p/2}2^h c_j/d
      \le4nL\,18^h(K/\sqrt L)^p\le 72h\,18^{-h}
\]
because \(K/\sqrt L=1/(6(N+K))\le1/18\).
Each orbit uses at most \(4h+1\) frequencies.
At any angle their discarded Fourier vector has norm at most \(72h\sqrt{4h+1}\,18^{-h}<1/(512h)\) since \(h\ge16\).
By the Gram comparison in C2629, \(a_j\ge1/(2\sqrt{1+n^2L^2})\ge1/(4h)\), and \(u_j\ge a_j\) by averaging.
The loss is therefore at most \(u_j/128\).

### Where a large ratio occurs

Evaluate \(m,b,u\) of [C2629 (4)–(7)](../claims/Yin_C_A2629_v1.md#one-orbit-in-the-receiving-space) at \(x=j/n,\ y=1/n\).
Let \(F(\theta)\) be the symbol of \(J^*W_{x,y}J\).
Its mean is \(b\).
For the vector Fourier series of \(z_j/d\), its squared length at every angle lies between \(yF(\theta)/4\) and \(9yF(\theta)/4\).
This follows by compressing the polynomial Gram comparison and using continuity of both symbols.
Thus \(r_j\le 3\sqrt{3/2}\,|m|/b\le4R\), where \(R=|m|/b\).

Suppose \(r_j\ge128\).
Since \(R\ge32\) and \(\Re m\le b\), we have \(-\Re m\ge\sqrt3|m|/2\).
Write \(\delta=-\Re u,\ \epsilon=\Im u\).
The formulas for \(u\), \(|(-x+iy)m|\le4\) and \(y|m|^2\le b\) give
\[
 \frac{\sqrt3}{9K|m|}\le\delta\le\frac6{9K|m|},\qquad
 0<\epsilon\le \frac{3}{9K|m|R}<\delta .
\]
Also \(\delta<4\) by C2629.
The identity padding and the [complex compression](../claims/Yin_C_A2628_v2.md#complex-shifts-and-arbitrary-spectral-weights) imply
\[
 F(\theta)\ge\frac1{18K}
              \frac{\epsilon}{(2-2\cos\theta-\delta)^2+\epsilon^2}.
\]
For uniform angle the variable \(t=2-2\cos\theta\) has density \(1/(\pi\sqrt{t(4-t)})\) by substitution.
Integrating on \([\delta-\epsilon,\delta]\) yields \(b\ge 1/(72\pi K\sqrt\delta)\).
Consequently \(R\le48\pi/\sqrt\delta\).
At \(\theta_j\in[0,\pi]\) satisfying \(2-2\cos\theta_j=\delta\) we get \(\theta_j\le(\pi/2)\sqrt\delta\le96\pi^2/r_j\).
Here \(F(\theta_j)\ge |m|^2/(6b)\) while \(\max F\le3|m|^2/(2b)\) by C2629 (5).
Thus the original normalized vector at this angle has length at least \(u_j/9\).
Round the angle down to the grid in the statement, retaining the notation \(\theta_j\) for the new value.
By the frequency bound in C2629, the derivative of the normalized vector series has norm at most \((4h^2+2h)u_j\).
Hence the rounding changes the vector by at most \(6h^2(2\pi/(8192h^2))u_j<u_j/200\).

### Keeping repeated phases and sizes together

Among the second set of deletions, each dyadic interval on one orbit in one output contains at most \(q_j^2\) entries.
For a list with this property and Euclidean norm \(E>0\), its absolute sum is at most \(4q_j E\).
The entries above \(E/q_j\) cost at most \(q_j E\) by summing their squares divided by \(E/q_j\).
For the others, the sum of the possible maxima of the successive dyadic intervals starting at the cutoff is at most \(3E/q_j\) by a geometric series.
Multiplying by the occupancy bound proves the assertion.
Summing the squared bounds over the mutually orthogonal orbit and output coordinates, the second deletion changes the normalized Fourier vector by at most \(4q_j a_j\le u_j/32\).
Both deletion estimates apply at every angle, so the upper estimate follows by the triangle inequality and the definition of the original maximum.
At the rounded angle this proves the pointwise bounds in (1), since \(1/9-1/200-1/128-1/32>1/16\).
The remaining indices cost at most \(128\sum_j a_j^2\le3072\) by C2629 (2).

## Current assessment

[Selected decision](#decision-reviewed-primitive-orbit-peaks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restriction of the circle maxima of C2629 to large primitive entries in repeated size and phase classes, close to angle zero on a finite grid. |
| argument | [Argument](#argument) | A content divisor read from longest free words, compression at a complex shift, the angular bound by averaging, rounding and the two deletion estimates. |
| dependency | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Definitions, polynomial and Gram estimates, (2), (4)–(7), the grid derivative and scope of the reduction. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | The sign matrix and free letters defining the integral labels. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | The complex compression on the indicated orbit and the scalar transform inequalities. |

### Decision reviewed-primitive-orbit-peaks

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:27 |
| status | proved |
| reason | The leading free words bound the integer content, and the compressed resolvent finds a large value near angle zero. The isolated review confirmed the grid, both discarded parts and the weighted sum with the original ratios. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restriction of the circle maxima of C2629 to large primitive entries in repeated size and phase classes, close to angle zero on a finite grid. |
| argument | [Argument](#argument) | A content divisor read from longest free words, compression at a complex shift, the angular bound by averaging, rounding and the two deletion estimates. |
| dependency | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Definitions, polynomial and Gram estimates, (2), (4)–(7), the grid derivative and scope of the reduction. |
| dependency | [C2601](Yin_C_A2601_v1.md#decision-reviewed-scalar-root) | The sign matrix and free letters defining the integral labels. |
| dependency | [C2628 v2](Yin_C_A2628_v2.md#decision-reviewed-exceptional-orbit) | The complex compression on the indicated orbit and the scalar transform inequalities. |
| review | [R2619](../audits/reviews/Yin_R_A2619_v1.md#finding) | Entire statement and proof, polynomial coefficients, rounding, integer content, angle and size classes and the transferred test. |
