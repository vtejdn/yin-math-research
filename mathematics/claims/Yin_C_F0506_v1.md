---
author: Yin
---

# Exponential area bounds for logarithms of algebraic norms across exceptional levels

<a id="statement"></a>
## One normalization on the entire base

Use a fixed finite extension of \(\mathbb C(z)\) and a fixed finite list of generators for polynomial expressions as in [the algebraic area estimate](Yin_C_F0423_v1.md#statement).
Let \(F\ne0\) be a polynomial expression of degree at most \(l\) in these elements with coefficients in an arbitrary finite-dimensional complex normed space.
There is a real \(a_F\) common to all sheets and disks such that for some \(\gamma>0\) depending only on the fixed data, and every bounded disk \(D\),
\[
     \int_D\exp\left(\frac{\gamma}{l+1}
         \max_{\omega\mid z}\left|\log\|F(\omega)\|-a_F\right|\right)\,dA(z)
                                                         \le C_D .     \tag{1}
\]
Here \(\omega\mid z\) ranges over all sheets above \(z\).
Finitely many points where the expressions or logarithms are undefined have no effect.
The disk may meet branch values and poles.
The bound is uniform in the space, norm, degree and coefficients.

For square matrices \(M\) of order \(m\le C n\) over the extension with nonzero determinant, suppose the entries are polynomial expressions of degree bounded by a fixed constant.
Take constant matrices \(U,V\) of compatible sizes and write
\[
     C_0=U M^{-1} V,\qquad J_h(C_0)=
               \sum_{i=1}^h \log^+ s_i^\downarrow(C_0)
\]
in decreasing order, with zero singular values appended as needed and \(\log^+0=0\).
For any integer \(h\ge0\) each of
\[
    \frac1n\left(\log|\det M|+J_h(C_0)\right),\quad
                 \frac1n J_h(C_0),\quad \frac1n\log|\det M|              \tag{2}
\]
differs from a real constant by a function satisfying (1) with \(l+1\) replaced by one and a possibly smaller fixed exponent.
There is no restriction on the sizes or norms of the constant multipliers.
This applies in particular to the [two projections of the ordinary inverse](Yin_C_F0505_v1.md#statement), extending the operators through the eliminated sites by zero.
It permits [local potential comparisons](../tasks/Yin_T_F0012_v4.md#axis-c-modes) even with no information on the absolute heights of the determinants.

<a id="product"></a>
## Using every conjugate of a single scalar component

Choose a power basis \(1,u,\ldots,u^{s-1}\) and the [common polynomial denominator](Yin_C_F0423_v1.md#basis) \(Q\) for multiplication by the generators.
Then
\[
                         Q^l F=\sum_{i=0}^{s-1} p_i(z)u^i
\]
where each \(p_i\) is a vector polynomial of degree \(O(l+1)\).
Let \(e^{a_F}\) be the largest norm among all their coefficients.
After division by this positive number denote the new expression by \(F_1\).
Choose a functional of dual norm one so that for \(f\), its value on \(F_1\), the largest absolute coefficient in the same representation is one.
Here and below extend a norming functional on a complex line with domination by the given norm, by [Hor89, Theorem 2.3.4, p. 29](../literature/pdf/Hor89.pdf#page=37).

Fix a polynomial \(S\ne0\) clearing all the multiplication matrices of \(1,u,\ldots,u^{s-1}\).
For every functional of dual norm one, writing \(g\) for its value on \(F_1\), the multiplication matrix of \(S Q^l g\) has polynomial entries of degrees \(O(l+1)\) and norm at most \(e^{C_D(l+1)}\) on \(D\).
Indeed it is a sum of those fixed cleared matrices times the scalar coefficient polynomials, whose coefficients have modulus at most one.
Its eigenvalues at regular points are the [sheet evaluations](Yin_C_F0423_v1.md#curve).
Thus \(|S Q^l|\|F_1\|\le e^{C_D(l+1)}\) on every sheet there, by taking a norming functional at the point.

Let \(P\) be the determinant of this multiplication matrix for \(f\).
It is a nonzero polynomial of degree \(O(l+1)\).
On any sheet above the disk,
\[
              |S Q^l|\|F_1\|\ \ge\ |S Q^l f|
                            \ \ge\ e^{-C'_D(l+1)}|P|.                 \tag{3}
\]
Moreover \(|P(z_0)|\ge e^{-C(l+1)}\) at some point \(z_0\) of one fixed closed regular disk of positive radius avoiding the zeros of \(S Q\).
Indeed the cited scalar area estimate with its coefficient normalization gives an integral of \(|\log|f||\) of order \(O(l+1)\) on that disk summed over all sheets.
Choose a point with this bound on the sum, and use the product formula at that point.

Writing \(P(z)/P(z_0)\) as a product over roots \(\zeta\), every factor has modulus bounded below on \(D\) by \(c_D\min(1,|z-\zeta|)\), by the triangle inequality.
By (3) and the upper bound, \(\max_{\omega\mid z}|\log\|F_1(\omega)\||\) is at most
\[
       C''_D(l+1)+\sum_{\zeta}\log^-|z-\zeta|,
\]
where the list includes the roots of \(P,S,Q^l\) with multiplicity and has length at most \(C_*(l+1)\) with \(C_*\) independent of the disk.
Use convexity of the exponential on the average of these terms, padding by zeros to \(\lceil C_*(l+1)\rceil\) terms with \(C_*\ge1\).
For \(\gamma(C_*+1)\le1\) the integrals needed are bounded by those of \(1+|z-\zeta|^{-1}\), uniformly bounded on \(D\).
This proves (1).

<a id="inverse"></a>
## Alternating powers of an inverse

Take the direct sum with maximum norm of the operator spaces for
\[
                 F=\left((\det M)\textstyle\bigwedge^j C_0
                                    \right)_{0\le j\le\min(h,m)}
\]
with order zero entry \(\det M\), omitting orders above either dimension of \(C_0\).
Every entry is a polynomial expression of degree \(O(n)\).
Indeed exterior multiplication by the fixed operators uses constant coefficients, and each order \(j\) minor of \(M^{-1}\) times \(\det M\) equals the complementary minor of \(M\) with transposed index sets and a sign.
This is Jacobi's identity as stated in [Ayy15, Theorem 3.8, p. 8, arXiv v2](https://arxiv.org/pdf/1311.5965v2#page=8) for \(j<m\), using \(p=J^c,\ q=I^c\) there for inverse rows \(I\) and columns \(J\).
The full determinant case is immediate and we give the calculation for the other orders here.
To see the latter identity, permute the selected rows and columns of \(M^{-1}\) to the beginning, permuting \(M\) inversely.
If the complementary block is invertible the leading inverse block is the inverse Schur complement, proving the identity by determinants.
Continuity on invertible complex matrices gives it for every evaluation.
By the rectangular singular decomposition [Mec19, Theorem 2.1, p. 7](../literature/pdf/Mec19.pdf#page=7), the log norm of \(F\) is \(\log|\det M|+J_h(C_0)\).
This gives the first and third bounds in (2) by (1), the latter taking \(h=0\).
Subtraction and Cauchy–Schwarz give the second, reducing the exponent by a factor of two.

<a id="limit"></a>
## Consequences for a comparison in area

Use the centered exponential bounds of (2), with one fixed positive exponent and disk constants uniform along the sequence.
For (1) this means using the logarithm divided by \(l+1\).
A sequence of real functions with these bounds that converges in measure on every bounded disk to an almost everywhere finite function converges in every finite \(L^p_{\rm loc}\), \(1\le p<\infty\).
Here convergence in measure refers to the functions themselves, on some measurable sheet choice, or on all sheets with maximum absolute error.
Indeed on one disk convergence gives boundedness in measure, so the centering constants are bounded.
The exponentials then bound all moments uniformly on each disk and truncation gives the assertion, including integrability of the limit by Fatou along a subsequence.
For a sum of a fixed number of such functions with fixed coefficients the same centered bounds hold by Hölder's inequality.
If only the positive parts converge to zero in measure, the constants are bounded above by the same argument, and the positive parts converge to zero in all those norms.

## Current assessment

[Selected decision](#decision-norm-reviewed)

## Assessment history

### Decision norm-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:02 |
| status | open |
| reason | A single coefficient gives a polynomial product over all sheets that controls small values uniformly, even next to the deleted points. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exponential estimates](#statement) | Uniform disk bounds (1)–(2). |
| argument | [Polynomial product](#product) | Proof of (1) with constants independent of norm and dimension. |
| support | [Inverse minors](#inverse) | Proof of (2) by complementary minors. |
| support | [Passage to moments](#limit) | Finite local powers from convergence in measure, including a one-sided version. |
| dependency | [The algebraic area estimate](Yin_C_F0423_v1.md#statement) | Scalar area estimate on one regular disk. |
| support | [Two projections of the ordinary inverse](Yin_C_F0505_v1.md#statement) | Example of compression via fixed coordinate and subspace maps. |
| support | [Local potential comparisons](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential convergence target. |
| dependency | [Common polynomial denominator](Yin_C_F0423_v1.md#basis) | Normalization by power basis coefficients. |
| dependency | [Sheet evaluations](Yin_C_F0423_v1.md#curve) | Field norm as a product of evaluations. |
| dependency | [Hor89](../literature/pdf/Hor89.pdf#page=37) | Theorem 2.3.4, extension on the complex line, accepted from the checked statement. |
| dependency | [Mec19](../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for a complex rectangular operator in orthonormal bases, accepted from the checked statement. |

### Decision norm-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:09 |
| status | proved |
| reason | Multiplication matrices and one norming functional bound all sheets by a common polynomial estimate. Independent inspection checked the degree, exponent, source statements and use of the fixed exponent for convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exponential estimates](#statement) | Uniform disk bounds (1)–(2). |
| argument | [Polynomial product](#product) | Proof of (1) with constants independent of norm and dimension. |
| support | [Inverse minors](#inverse) | Proof of (2) by complementary minors. |
| support | [Passage to moments](#limit) | Finite local powers from convergence in measure, including a one-sided version. |
| dependency | [The algebraic area estimate](Yin_C_F0423_v1.md#statement) | Scalar area estimate on one regular disk. |
| support | [Two projections of the ordinary inverse](Yin_C_F0505_v1.md#statement) | Example of compression via fixed coordinate and subspace maps. |
| support | [Local potential comparisons](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential convergence target. |
| dependency | [Common polynomial denominator](Yin_C_F0423_v1.md#basis) | Normalization by power basis coefficients. |
| dependency | [Sheet evaluations](Yin_C_F0423_v1.md#curve) | Field norm as a product of evaluations. |
| dependency | [Hor89](../literature/pdf/Hor89.pdf#page=37) | Theorem 2.3.4, extension on the complex line, accepted from the checked statement. |
| dependency | [Mec19](../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for a complex rectangular operator in orthonormal bases, accepted from the checked statement. |
| review | [Independent review](../audits/reviews/Yin_R_F0510_v1.md#finding) | All three sections and the single-disk argument for bounding the scalar offsets. |
