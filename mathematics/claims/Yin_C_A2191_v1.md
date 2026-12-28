---
author: Yin
---

# A uniform length bound for polynomial spectral branches

I developed this project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The integer minors in [C2187](Yin_C_A2187_v1.md#polynomial-observations) suggest keeping track of leading coefficients that give integral matrices.
Their exponential rate compensates for the leading coefficient of a polynomial acting on the spectrum.
Adjoining one short interval at the common critical point then gives strict growth at every step.
This tests the rational alternative of [C2190](Yin_C_A2190_v1.md#statement) when the selected root is a polynomial.

For the standard extremal estimates below see [Saff, Saf10, arXiv v1](../literature/pdf/Saf10--arxiv-v1.pdf#page=11), printed pp. 175–176, (1.18), Lemma 1.14 and Theorem 1.18(a).
On any compact subset of the complex plane the Chebyshev constant equals the transfinite diameter, and a monic polynomial of degree \(h\) has maximum modulus at least the \(h\)-th power of that constant.
The polynomial image inequality (6) is the corresponding comparison by composition of extremal polynomials.
This identifies the classical facts proved directly here, with no external proof premise.

## Statement

### Conditional moments with one polynomial branch

Fix \(M\ge1\), \(q\) a positive integer and \(D\ge2\).
In a discrete group \(G\) take positive matrices \(X_0,\ldots,X_n\) over \(\mathbb QG\) of any one size \(k\), with \(qX_i\) integral and infinite spectra \(S_i\subset[0,M]\).
All evaluations and spectra use left convolution.
Write \(E_H\) for restriction of group coefficients to a subgroup \(H\), also the conditional expectation on the group von Neumann algebra.

For \(1\le i\le n\) set \(X=X_i,\ Y=X_{i-1}\).
Suppose there is a real polynomial \(f=f_i\) of degree \(d_i\) with
\[
             2\le d_i\le D,\qquad f(0)=f'(0)=0,\qquad f(S_i)\subset S_{i-1}.
                                                                        \tag{1}
\]
Require a subgroup \(H\) containing the support of \(X\) and matrices \(A_j\) over \(\mathbb QG\), finitely many \(j\ge0\), such that for every polynomial \(p\)
\[
                 \sum_j E_H\big(p(Y) A_j\big)=g(X)\,p(f(X))             \tag{2}
\]
for a fixed nonzero polynomial \(g\), allowed to vary with the step.
One matrix suffices by summing.
There is no bound on these matrices, their denominators or the degrees of \(g\).

Then \(n\) is bounded in terms of \(M,q,D\) alone.
In fact there exists \(\delta>0\) depending only on those three bounds such that
\[
                    (1+\delta)^{\prod_{i=1}^n d_i}\le q(M+2).            \tag{3}
\]
Instead of (2) it suffices to have a finite conditional law at this step with an atom \(f\in\mathbb Q[x]\) as in (1).
Precisely, suppose
\[
            E_H(Y^h)=r_h(X),\qquad
             r_h(x)=\int z^h\,d\mu_x(z)\qquad (h\ge0,\ x\in S_i)
\]
where the \(r_h\) are real rational without poles on \(S_i\), the \(\mu_x\) are probabilities supported on at most a fixed finite number of points for this step, and \(\mu_x(\{f(x)\})>0\) for all but finitely many \(x\in S_i\).
The proof below also explains the coefficient condition for a root uniquely distinguished by its probability.

### Application to signed Gram strings

No infinite string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) can contain arbitrarily long runs of [C2190](Yin_C_A2190_v1.md#a-single-gram-comparison) with \(m>2\) in which the rational root selected there is a polynomial of bounded degree.
The bound on such runs depends only on the data of C2074 and the degree bound.
The numbers of atoms and degrees of the conditional moments need no bounds.
This concerns runs in infinite strings, where the spectra accumulate at zero.
It does not exclude arbitrary rational roots with poles or mixtures with steps having no polynomial branch.

## Argument

### Leading coefficients in the group ring

For a compact infinite \(S\subset\mathbb R\), use its transfinite diameter
\[
    c(S)=\lim_{l\to\infty} V_l(S)^{2/(l(l-1))},\quad
    V_l(S)=\max_{x_1,\ldots,x_l\in S}
                       \prod_{i<j}|x_i-x_j| .
\]
The limit exists since deleting one point in all ways gives
\(V_l(S)^{l-2}\le V_{l-1}(S)^l\) for \(l\ge3\).
We give the required estimates directly.

For \(X=X_i\) let \(a_h\) be the least positive leading coefficient of a degree \(h\) polynomial \(p\) for which \(p(X)\) is integral.
One may start with real coefficients.
Indeed the matrices \(1,X,\ldots,X^h\) are linearly independent since \(S_i\) is infinite.
A nonzero minor of their coefficient columns has rational entries and gives rational coefficients with bounded denominators by inversion on integral outputs.
There is at least one choice since \(a_h\le q^h\) by using \((qx)^h\).
Products give \(a_{l+h}\le a_l a_h\), so
\[
               u(X)=\lim_{h\to\infty}a_h^{1/h}
                            =\inf_{h\ge1}a_h^{1/h}\le q .
\]
For the limit, divide large indices into blocks of any fixed length and a bounded remainder.

For polynomials \(p_j\) attaining these minima for \(0\le j<l\), the Gram determinant of \(p_j(X)\) for the group trace with **summed** matrix trace is at least one.
Indeed their finitely many coefficients form independent integer vectors for this inner product.
Changing from monomials is triangular.
Writing \(\mu\) for the regular probability law of \(X\) with matrix trace divided by \(k\), we have
\[
  1\le
   \frac{k^l}{l!}\left(\prod_{j<l}a_j\right)^2
    \int\prod_{s<t}|x_s-x_t|^2\,d\mu^{\otimes l}
   \ \le\ \frac{k^l}{l!}\left(\prod_{j<l}a_j\right)^2 V_l(S_i)^2 .
\]
Expanding both Vandermonde determinants and permuting the variables gives the middle expression for the Gram determinant.
Taking powers \(1/(l(l-1))\) and passing to the limit gives
\[
                            u(X)c(S_i)\ge1 .                          \tag{4}
\]
Here the weighted geometric mean of \(a_j^{1/j}\) has the same limit as the sequence, including if it tends to zero.
Thus \(u(X)\ge1/M\) and \(c(S_i)\ge1/q\).

Let \(A\ne0\) be the leading coefficient of \(f\) in (1), and \(d=d_i\).
Clear a common integer denominator \(L\) of the matrices in (2).
For every \(p(Y)\) integral, \(Lg(X)p(f(X))\) is integral.
Using a minimizing polynomial of degree \(h\) for \(Y\) and changing signs if necessary gives
\[
       a_{dh+\deg g}(X)\le L|\operatorname{lc}(g)|\,|A|^h a_h(Y),
       \qquad                  u(X)^d\le |A|\,u(Y).                 \tag{5}
\]
Indeed \(g\) has rational coefficients since (2) with \(p=1\) gives a rational matrix and the powers are independent.
The scale \(L\) disappears when taking the limit.

### A strict increase on adjoining an interval

We need two elementary facts about \(c\).
First, for compact infinite sets \(K,J\) with \(f(K)\subset J\),
\[
                              |A| c(K)^d\le c(J).                    \tag{6}
\]
Use \(dl\) points of \(K\) maximizing the Vandermonde and change from the ordinary monomials to
\[
                 x^r f(x)^s,\qquad 0\le r<d,\quad 0\le s<l .
\]
The determinant gains the absolute factor \(|A|^{d l(l-1)/2}\).
Expand it in the \(d\) row blocks indexed by \(r\).
Each block on its assigned \(l\) points has determinant of modulus at most \(R^{rl}V_l(J)\) with \(R=\max(1,\max_K|x|)\), and there are at most \(d^{dl}\) assignments.
Taking powers \(2/(dl^2)\) and passing to the limit gives (6).

Second, for every fixed \(0<r\le1\) there is a uniform \(\delta>0\) such that
\[
             c(S\cup[-r,r])\ge(1+\delta)c(S)
             \quad (S\subset[0,M],\ c(S)\ge1/q) .                   \tag{7}
\]
To see this take maximizing points \(x_1<\cdots<x_l\) of \(S\).
Replacing \(x_1\) optimally among points of \(S\) gives
\[
      \prod_{j=2}^l(x_j-x_1)
       =\max_{x\in S}\left|\prod_{j=2}^l(x_j-x)\right|
                         \ge c(S)^{l-1}
\]
by the monic estimate proved at the end of this subsection.
For \(y\in[-r,-r/2]\) each \(x_j-y\) for \(j>1\) is at least \((1+r/(2M))(x_j-x_1)\).
Therefore the product of distances from \(y\) to all \(l\) points is at least
\[
                   (r/2)(1+r/(2M))^{l-1} c(S)^{l-1}.
\]
Adjoin \(v=\lfloor\epsilon l\rfloor\) equally spaced points in this negative interval for a small fixed \(\epsilon>0\).
Their own Vandermonde is at least \((r/(4e))^{v(v-1)/2}\) for \(v\ge2\).
Indeed the product of distances from the \(j\)-th of these points, numbered from zero, to the others is
\((r/(2(v-1)))^{v-1} j!(v-1-j)!\), and \(\binom{v-1}{j}\le2^{v-1}\), \((v-1)!\ge((v-1)/e)^{v-1}\).
Combine the three products and pass to the limit to obtain
\[
       \log\frac{c(S\cup[-r,r])}{c(S)}
         \ge \frac{2\epsilon\log(1+r/(2M))+
                     \epsilon^2\log(r/(4eM))}{(1+\epsilon)^2}.
\]
This is strictly positive uniformly for a sufficiently small fixed \(\epsilon\).

For the sharp constant used above, any monic polynomial \(p\) of positive degree \(h\) has \(\max_S|p|\ge c(S)^h\).
One can either use (6) with \(p^j\) in place of \(f\), bounding the diameter of its image by \(2\max_S |p|^j\) and taking \(j\)-th roots, or expand the Vandermonde in powers of \(p\).

### Iterating the estimates

All coefficients of \(f_i\) are bounded in terms of \(M,q,D\).
Indeed \(\max_{S_i}|f_i|\le M\).
The leading term of any polynomial of degree \(h\) with maximum modulus \(B\) on \(S_i\) has coefficient at most \(B q^h\) in absolute value by the monic estimate and (4).
Subtract that term and repeat, increasing the bound on the maximum to \(B(1+(qM)^h)\) at each subtraction.
Since all terms of \(f_i\) have degrees at least two, we can fix \(0<r\le1\) depending only on \(M,q,D\) so that every \(f_i\) maps \([-r,r]\) into itself.

Set \(K_i=S_i\cup[-r,r]\).
Then \(f_i(K_i)\subset K_{i-1}\).
By (5) and (6),
\[
             \big(u(X_i)c(K_i)\big)^{d_i}\le u(X_{i-1})c(K_{i-1}).
\]
Every base on the left is at least \(1+\delta\) by (4) and (7).
The final upper bound follows from \(u(X_0)\le q,\ c(K_0)\le M+2\).
This gives (3) for \(n\ge1\), and we can decrease \(\delta\) to include \(n=0\).

### Reading a branch from finite conditional laws

Each \(r_h\) can be taken over \(\mathbb Q\).
Indeed for a coprime real witness \(P_0/Q\), the identity
\[
                        E_H(Y^h)Q(X)=P_0(X)
\]
is a linear system with rational entries at the given degrees.
There is a rational solution with nonzero denominator by rational row reduction.
It represents the same rational function since the spectrum is infinite.
After cancellation that function still has no pole on the spectrum.

Let \(s\) be the largest size of a generically occurring support, or equivalently the largest \(j\) for which the determinant of \((r_{p+l})_{0\le p,l<j}\) is nonzero as a rational function.
Indeed such a matrix at \(x\) is the Gram matrix of the first \(j\) monomials and is positive definite exactly when at least \(j\) points occur.
A nonzero rational determinant has only finitely many zeros and the orders are bounded.
For all but finitely many \(x\in S_i\) there are exactly \(s\) points.
The Hankel prescription of [C2190](Yin_C_A2190_v1.md#a-single-gram-comparison) gives their monic polynomial \(P(x,z)\in\mathbb Q(x)[z]\) at those points.
It vanishes identically at \(z=f(x)\) since this holds at infinitely many \(x\).

Choose a nonzero polynomial multiplier in \(\mathbb Q[x]\) clearing the coefficients of \(P(x,z)/(z-f(x))\) and denote the resulting polynomial by
\[
                            B(x,z)=\sum_j b_j(x)z^j .
\]
Then at every generic \(x\) outside finitely many further zeros of the multiplier, this polynomial vanishes at the other atoms and is nonzero at \(f(x)\).
Consequently
\[
             \sum_j b_j(x) r_{h+j}(x)
                   = f(x)^h \sum_j b_j(x) r_j(x) \qquad(h\ge0)
\]
as rational functions, and the last sum is nonzero as a rational function.
Clear its denominator by a nonzero \(l(x)\in\mathbb Q[x]\) to get \(g(x)=l(x)\sum_j b_j(x)r_j(x)\) polynomial.
These identities hold on the entire spectrum after multiplication by \(l\), since the individual \(r_h\) have no poles there.
Use \(A_j=Y^j b_j(X)l(X)\) in (2), by the right module property of \(E_H\).
This needs neither equal probabilities nor a lower bound for them.

Finally at a step of C2190 with \(m>2\), the selected root, if polynomial, automatically belongs to \(\mathbb Q[x]\).
In the notation there \(P,2N-P_z\) have coefficients in \(\mathbb Q(x)\) by the same rational row reduction.
They have a unique common root over the algebraic closure, counted without multiplicity.
Indeed they share the selected root and a common factor of degree at least two would at generic points give at least two distinct roots of weight one half by simplicity, impossible by positivity of the other masses.
Their monic greatest common divisor over \(\mathbb Q(x)\) is therefore linear.
The selected polynomial is rational over \(\mathbb Q\) and hence has rational coefficients.
It has order two at zero and takes every spectral point to the preceding spectrum by C2190.
For \(X_j=I-T_j^2\) in C2074, take the common denominator equal to the square of the one there and the common norm bound from the coefficient bound.
All spectra in an infinite string accumulate at zero as in [C2190](Yin_C_A2190_v1.md#the-repeated-test), proving the application.

## Current assessment

[Selected decision](#decision-reviewed-branch-length)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:00 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound for chains, extraction from a polynomial atom with arbitrary positive mass and signed Gram application. |
| argument | [Argument](#argument) | Leading coefficient rate, integer volume, Vandermonde estimates, adjoining a fixed interval, iteration and rational moment calculation. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Hankel reconstruction, residue test, distinguished branch, spectral accumulation and transfer in the signed setting. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Data, denominators and coefficient bounds for the application. |
| support | [C2187](Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | Integer minor method motivating the leading coefficient estimate. |

### Decision reviewed-branch-length

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:03 |
| status | proved |
| reason | The coefficient minima cancel the leading scale of the branch. The interval increases the transfinite diameter uniformly and gives (3) without a matrix size bound. I accept the reviewed proof. I checked the classical attribution in Saf10 separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound for chains, extraction from a polynomial atom with arbitrary positive mass and signed Gram application. |
| argument | [Argument](#argument) | Leading coefficient rate, integer volume, Vandermonde estimates, adjoining a fixed interval, iteration and rational moment calculation. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Hankel reconstruction, residue test, distinguished branch, spectral accumulation and transfer in the signed setting. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Data, denominators and coefficient bounds for the application. |
| support | [C2187](Yin_C_A2187_v1.md#decision-reviewed-spectral-rectangles) | Integer minor method motivating the leading coefficient estimate. |
| support | [Saf10, arXiv v1](../literature/pdf/Saf10--arxiv-v1.pdf#page=11) | Classical Chebyshev and transfinite diameter comparison, (1.18), Lemma 1.14 and Theorem 1.18(a), pp. 175–176. Attribution for locally proved estimates. |
| review | [R2156](../audits/reviews/Yin_R_A2156_v1.md#finding) | All estimates, finite conditional law extraction and the application to signed Gram strings, excluding the separate bibliographic check. |
