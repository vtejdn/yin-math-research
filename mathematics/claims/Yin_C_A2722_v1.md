---
author: Yin
---

# Continuous parts of polynomial kernels and a common estimate at a rank drop

For A0006 v2 on S49, comparison of neighboring kernel projections can fail at a parameter where the dimension jumps.
We select a part of the kernel at every point by evaluating finite polynomial solutions.
It is continuous in the trace Hilbert norm.
For integral data with integer ranks on the base, one integral matrix controls the comparison with this selected projection at a prescribed integer parameter, simultaneously in every direction of approach.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state, using the summed trace \(\mathrm t\) on matrices.
Write \(\operatorname{rk}\) for the trace of the closed range projection, \(\pi_{\ker}\) for the kernel projection and
\[
                b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|).
\]
Use the trace Hilbert norm \(\|\cdot\|_2\) and operator norm \(\|\cdot\|\).
Take \(L(z)\) an \(l\)-by-\(k\) polynomial matrix of degree at most \(h\) over \(\mathcal M\), with positive dimensions and integer \(h\ge0\), in one central complex parameter.
Allow the zero matrix.

### A projection on the whole plane

There is a unique trace Hilbert norm continuous projection \(P^\circ(z)\), \(z\in\mathbb C\), equal to \(\pi_{\ker L(z)}\) outside a countable set.
For every \(z\), it projects onto the closed span of the values there of all polynomial solutions
\[
                   L(w)x(w)=0
\]
with coefficients of \(x\) in \(L^2(\mathcal M)^k\).
Its trace is \(\nu=\min_z\mathrm t(\pi_{\ker L(z)})\).
It is a subprojection of the kernel at every point, and equals it whenever the nullity is minimal.
On the circle it represents the kernel projection of the multiplication operator by \(L\).

For each \(n\ge1\) let \(F_n\) be the kernel projection of the ordinary coefficient system from multiplying by \(L\) on columns of degree less than \(n\), keeping all \(n+h\) output coefficients.
Write
\[
        B_n(z)=[I_k,z I_k,\ldots,z^{n-1}I_k]F_n,\quad
          d_n=\mathrm t(F_n),\quad e_n=d_n-d_{n-1},\quad d_0=0 .
\]
Then at every complex parameter the rank of \(B_n(z)\) equals \(e_n\), and
\[
                    e_n\uparrow\nu,\qquad
                    \sum_{n\ge1}(\nu-e_n)\le h(k-\nu).                 \tag{1}
\]
The ranges after closure increase to the stated span after taking closure of the union.

### One integral test at the chosen point

Now let \(J\) be a discrete group with integer ranks for all matrices over \(\mathbb ZJ\) and take \(L\) over that ring, in the left regular representation with \(\mathcal M=M_J\).
For a fixed integer \(w\) there is a finite rectangular matrix \(T\) over \(\mathbb ZJ\) such that for each \(0<\delta\le1\) there is a projection \(E_\delta\) in \(M_k(\mathcal M)\) satisfying
\[
 \begin{split}
    \mathrm t(I-E_\delta)&\le b_T(\delta),\\
    \|(P^\circ(z)-P^\circ(w))E_\delta\|
                &\le C\,|z-w|/\delta\qquad (|z-w|\le1).               \tag{2}
 \end{split}
\]
Here \(C\ge1\) and bounds on the dimensions and total absolute coefficient sum of \(T\) are computable from \(k,l,h,|w|\) and a bound on the total absolute coefficient sum of \(L\).
The test can be constructed on a word matrix before evaluation.
In particular
\[
    \mathrm t\mathbf1_{(C|z-w|/\delta,\infty)}
               (|P^\circ(z)-P^\circ(w)|)\le b_T(\delta).
\]
There is no assumption of maximal rank at \(w\).

## Argument

### Evaluating solutions of a fixed length

We use the interval estimate of [C136](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) in the central variable, including bounded coefficients over the finite algebra.
Here is the calculation for these coefficients.
By [C1666](Yin_C_A1666_v1.md#statement) the rank of \(L\) is its supremum except at a countable set.
The norm entire map there can be taken between the input and output corners of the matrix algebra of order \(k+l\), so its range corner has finite trace.
Hence the minimum nullity exists and equals the average nullity on the circle.
The latter is the kernel trace for multiplication on the product algebra, by fiberwise bounded spectral calculus, for instance by taking the decreasing limit of \((I+nL^*L)^{-1}\).

For fixed \(z\), restriction of evaluation to the range of \(F_n\) has kernel exactly
\[
                    (w-z)\operatorname{ran} F_{n-1}
\]
in polynomial notation, with the right side zero for \(n=1\).
Indeed division by \(w-z\) of a vector polynomial vanishing at \(z\) gives a vector polynomial with one fewer coefficient.
Its product by \(L(w)\) is zero since multiplication by \(w-z\) is injective on vector polynomials.
Conversely every such product is in the kernel of evaluation.
Multiplication by this scalar polynomial on the finite lists of coefficients is injective with closed range, as is also seen by a numerical left inverse.
Polar decomposition now gives \(\operatorname{rk} B_n(z)=e_n\).
Its closed range is contained in the actual kernel and grows with \(n\).
Thus \(e_n\) increases and is at most \(\nu\).

On \(n\) input heights the range of multiplication by \(L\) lies in the product range after closure, and uses only \(n+h\) output heights.
Its dimension over \(\mathcal M\) is at most \((n+h)(k-\nu)\).
Indeed its projection is dominated by the product range projection and supported in those heights.
Each height diagonal of the latter projection has sum trace \(k-\nu\) by Fourier integration.
Subtracting the range dimension from \(nk\) yields
\[
                      n\nu-d_n\le h(k-\nu).
\]
This is (1) by summing the differences, and proves that the projection onto the closed union has trace \(\nu\) at every \(z\).

### Continuity

For fixed \(n\), the range projection \(P_n(z)\) of \(B_n(z)\) is continuous in the trace Hilbert norm.
Indeed fix \(z_0\) and take the spectral projection \(E=\mathbf1_{(\epsilon,\infty)}(|B_n(z_0)^*|)\).
The inverse between supports restricted to this projection gives a right lift of \(E\) of norm at most \(1/\epsilon\).
Since \((I-P_n(z))B_n(z)=0\), it follows that
\[
             \|(I-P_n(z))E\|\le\|B_n(z)-B_n(z_0)\|/\epsilon.
\]
Use the equal traces of \(P_n(z)\) and \(P_n(z_0)\) to obtain
\[
 \begin{split}
 \|P_n(z)-P_n(z_0)\|_2^2
  &=2\|(I-P_n(z))P_n(z_0)\|_2^2\\
  &\le 2k\|B_n(z)-B_n(z_0)\|^2/\epsilon^2+2b_{B_n(z_0)}(\epsilon).
 \end{split}
\]
Here the two input projections \(E\) and \(P_n(z_0)-E\) are orthogonal, and the positive laws on the two sides of a matrix agree by polar decomposition.
First let \(z\to z_0\), then \(\epsilon\downarrow0\).
The projections \(P_n\) converge uniformly in this norm to the projection \(P^\circ\) onto the closed union since the squared difference is \(\nu-e_n\) at every point.
The inclusion in the actual kernel and equality of traces at minimal nullity give the asserted agreement.
A continuous representative with the stated agreement is unique by density of the complement of any countable set.

### Two finite families of columns

For the group assertion every \(d_n\) is an integer.
Consequently \(e_n\) and its limit \(\nu\) are integers.
Taking
\[
                      a=kh+1,\qquad B(z)=B_a(z)
\]
gives \(e_a=\nu\) by (1), since otherwise at least one unit of deficit would occur \(a\) times.
Thus \(P^\circ(z)\) is the range projection of \(B(z)\) for every \(z\).

Write \(B(z)=\sum_j B_j z^j\) and form the polynomial
\[
                         D(z)=\sum_j B_j^* z^j .
\]
It has \(k\) inputs and degree at most \(a-1\).
Its coefficients are bounded and lie in the star-regular closure of \(\mathbb QJ\) in the affiliated algebra, since \(F_a=I-X^\dagger X\) for the integral coefficient matrix \(X\) of the finite system, using the relative inverse.
All its finite coefficient systems therefore have integer ranks by [C1093 (1)](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix), which expresses their nullities as differences of nullities of integral matrices.
Use the same construction at length \(b=k(a-1)+1\) for \(D\), calling the evaluation matrix \(C(z)\).
Since \(D(\bar z)=B(z)^*\) has constant rank \(\nu\), the range projection of \(C(\bar z)\) equals \(I-P^\circ(z)\) at every \(z\).
The construction uses no choices of bases for the ranges and the two polynomial families have bounded coefficients in the regular closure.

### Simultaneous comparison

At the prescribed integer parameter put \(Y=[B(w),C(w)]\).
Its range is dense because the two closed ranges are complementary.
Take \(E_\delta=\mathbf1_{(\delta,\infty)}(|Y^*|)\).
Then \(\mathrm t(I-E_\delta)=b_Y(\delta)\) and \(E_\delta=Y Z_\delta\) for a bounded matrix of norm at most \(1/\delta\), by polar decomposition.
There is an integral matrix \(T\) over \(J\) with \(b_Y(\delta)\le b_T(\delta)\) for every \(\delta>0\), by the same [integral system construction](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) applied to \(Y\).
Here the integer parameter ensures that no new scalar outside the rational ring is needed.

Multiplying \(P^\circ(z)-P^\circ(w)\) by the first block of \(Y\) gives
\[
                      (I-P^\circ(z))(B(z)-B(w)).
\]
Multiplying by the second gives
\(P^\circ(z)(C(w)-C(\bar z))\).
Thus the norm of the product with \(Y\) is at most \(C|z-w|\) for \(|z-w|\le1\).
Indeed the coefficient matrix at each degree in either evaluation family is a coordinate row of an orthogonal projection, of norm at most one.
One may take \(C=1+\sum_{j=1}^{a-1} j(|w|+1)^{j-1}+\sum_{j=1}^{b-1} j(|w|+1)^{j-1}\).
Multiplication by \(Z_\delta\) proves (2).
For the spectral consequence the projection strictly above the bound has zero meet with \(E_\delta\), so its trace is at most \(\mathrm t(I-E_\delta)\).

The two finite systems, their relative inverses and evaluation at \(w\) are fixed expressions once the dimensions, degree, parameter and signed lists of terms are given.
All labels can first be distinct formal letters.
The fixed integral construction of C1093 is effective, and taking the maximum over the finitely many signed patterns at the given bounds proves the asserted uniformity.

## Current assessment

[Selected decision](#decision-reviewed-continuous-part)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:10 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation of all finite polynomial solutions, the unique trace Hilbert continuous part of a polynomial kernel and a simultaneous estimate through one integral matrix at an integer point. |
| argument | [Argument](#argument) | Dimensions of evaluated intervals over a finite algebra, continuity by spectral cuts, two polynomial systems for complementary projections, and integral linearization. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Interval dimension estimate, here verified with bounded coefficients in a finite algebra. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Maximum rank away from a countable set for entire maps. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral linearization for rational regular expressions, both nullities and the positive small singular tail. |

### Decision reviewed-continuous-part

| Field | Value |
| --- | --- |
| date | 2026-12-31T10:15 |
| status | proved |
| reason | Every evaluation of the polynomial solutions of a fixed length has the same rank increment. Under integer ranks two finite lengths give complementary column families, including at a jump of the actual kernel. The degree bound is explicitly an integer as in the coefficient counts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Evaluation of all finite polynomial solutions, the unique trace Hilbert continuous part of a polynomial kernel and a simultaneous estimate through one integral matrix at an integer point. |
| argument | [Argument](#argument) | Dimensions of evaluated intervals over a finite algebra, continuity by spectral cuts, two polynomial systems for complementary projections, and integral linearization. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Interval dimension estimate, here verified with bounded coefficients in a finite algebra. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Maximum rank away from a countable set for entire maps. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Integral linearization for rational regular expressions, both nullities and the positive small singular tail. |
| review | [R2707](../audits/reviews/Yin_R_A2707_v1.md#finding) | Independent verification of the full statement and argument, uniformity in the direction and cutoff, and the three direct inputs. |
