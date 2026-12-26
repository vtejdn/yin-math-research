---
author: Yin
---

# Linear spectral mass for diagonal products at complementary traces

At the threshold where the dimensions in [C935](Yin_C_A0935_v1.md#a-torsion-free-group) add up to one, injectivity can be strengthened to a uniform logarithmic estimate.
For scalar projections the small spectral mass is at most a constant times the threshold, all the way up to an absolute multiple of the smaller trace.
The power is sharp even on the infinite cyclic group.

I obtained the estimates for Yin on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S72](../strategies/Yin_S_A0072.md#route).
They apply to the full complementary projection supplied by a relative inverse.
They also hold for arbitrary projections, so a separate argument is needed to exploit that a projection is the whole kernel of a finite system.

## Statement

Let \(G\) be a discrete torsion-free group, \(M=\mathcal N(G)\) in the left regular representation, \(\tau\) its group trace and \(\mathrm t=\operatorname{Tr}_n\otimes\tau\) with \(\operatorname{Tr}_n(I)=n\).
For \(P,Q\in M_n(M)\) positive contractions define
\[
  V\delta_x=\sum_{i=1}^n(e_i\otimes\delta_x)\otimes(e_i\otimes\delta_x),
  \qquad K=V^*(P\otimes\overline Q)V\in M,
\]
where the bar conjugates matrix entries in the indicated basis.
Write \(P_g,Q_g\) for the matrix Fourier coefficients.
The coefficient of \(K\) at \(g\) is \(\operatorname{Tr}_n(P_g Q_g^*)\).
In particular when \(P\) is a projection and \(Q=I-P\),
\[
                  K=\sum_{g\ne e}\|P_g\|_{\rm HS}^2(1-g).            \tag{1}
\]
The series converge absolutely by Cauchy–Schwarz.
Write \(t=\mathrm t(P)\), \(a=\operatorname{dist}(t,\mathbb Z)\), \(s=t+\mathrm t(Q)-n\), and assume \(s\ge0\).

For every nonzero projection \(R\in M\) of trace \(b\),
\[
 \frac{\tau(KR)}b
 \ \ge\ \frac{s}{2}+c
 \begin{cases}
     \min(a,b),&\min(t,n-t)\le 1/2,\\
     ab,&\text{in general},
 \end{cases}                                                       \tag{2}
\]
for an absolute \(c>0\).
The constants are independent of \(n\), and the estimates with \(P,Q\) interchanged hold too, with conjugation of the testing projection.
In all cases with \(a>0\),
\[
      \tau\mathbf1_{[0,h]}(K)\le C h/a,\qquad
      \tau\log K\ge\log a-C .                                       \tag{3}
\]
Here zero counts as \(-\infty\) in the logarithm.
When \(\min(t,n-t)\le1/2\), in particular when \(n=1\), we have the stronger estimate
\[
               \tau\mathbf1_{[0,h]}(K)\le C h\quad(0<h<ca).          \tag{4}
\]
For \(n=1\) these conclusions apply also to the ordinary entrywise product \(P\odot Q\), by replacing \(Q\) by its conjugate.

## Argument

### A displacement measured by one projection

Use the state \(\varphi(X)=\tau(RX)/b\) on \(M\), and put
\[
 d(g)=\sqrt{1-|\varphi(g)|^2},\qquad
 E=\mathrm t(P-P^2)+\sum_g\|P_g\|_{\rm HS}^2 d(g)^2 .
\]
This is a nonnegative energy.
The square of the Hilbert–Schmidt distance between the projections onto the lines of \(R/\sqrt b\) and \(gR/\sqrt b\) in \(L^2(M)\) is \(2d(g)^2\).
Unitary translation therefore gives \(d(gh)\le d(g)+d(h)\) and \(d(g^{-1})=d(g)\).
By Parseval,
\[
              \sum_g|\varphi(g)|^2=1/b,\qquad
              |\{g:d(g)\le 1/2\}|\le 2/b .                         \tag{5}
\]
Every nonidentity element has \(d(g)>0\) since all its powers are distinct.
Replacing \(P\) by \(I-P\) does not change \(E\).

The coefficient pairing of \(P\) with \(I-Q\) gives
\[
 \begin{split}
 \varphi(K)&=t-\operatorname{Re}\sum_g
             \varphi(g)\operatorname{Tr}_n(P_g (I-Q)_g^*)\\
 &\ge t-\tfrac12\sum_g\big(|\varphi(g)|^2\|P_g\|_{\rm HS}^2+
                                              \|(I-Q)_g\|_{\rm HS}^2\big)
 \ \ge\ (E+s)/2.                                                    \tag{6}
 \end{split}
\]
Indeed the first sum of squares is \(t-E\) and the other is at most \(n-\mathrm t(Q)\).
It suffices to estimate \(E\).

### The first noncyclic ball

Put \(S(u)=\{g:d(g)\le u\}\).
Let \(\rho\) be the smallest \(u\le1/16\) with \(\langle S(u)\rangle\) noncyclic, taking \(1/16\) if there is none.
This is well defined and positive by (5).
Then \(H=\langle g:d(g)<\rho\rangle\) is trivial or infinite cyclic.

If \(0<u\le1/16\) and \(S(u)\) generates a noncyclic subgroup, then
\[
                            |S(u)|\le C u^2/b.                     \tag{7}
\]
Indeed the Cayley graph on that subgroup with the symmetric set \(S(u)\) has ball size \(\beta(j)=|S(u)^j|\).
It cannot have at most linear growth.
A nonidentity generator generates a cyclic subgroup of infinite index by [C1368](Yin_C_A1368_v1.md#virtually-cyclic-vertices).
Taking \(j+1\) distinct cosets with representatives of length at most \(j\) and appending powers from 0 to \(j\) gives \(\beta(2j)\ge(j+1)^2\), as in [C1889](Yin_C_A1889_v1.md#counting-independent-returns).
Thus [Tessera and Tointon, Theorem 1.12(i)](../audits/literature/TT20/readme.md#growth-at-one-scale) at \(d=1\) gives \(\beta(j)\ge c_0 j^2\beta(1)\) for every \(j\ge1\).
I use the accepted statement on this connected locally finite vertex-transitive graph without an audit of its proof.
For \(j=\lfloor1/(2u)\rfloor\) the ball lies in \(S(1/2)\), proving (7).
In particular \(\rho^2\ge c_1 b\), also in the default case since \(b\le1\).

There are at least \(c_2/\rho\) distinct cosets \(xH\) with \(d(x)\le1/4\).
When \(\rho=1/16\) use the identity alone.
Otherwise \(H\) has infinite index in the subgroup generated by \(S(\rho)\), again by torsion-freeness and the virtually cyclic assertion.
The graph of left multiplication on these cosets is connected and infinite.
Its ball of radius \(\lfloor1/(4\rho)\rfloor\) gives the assertion.

### Restricting the two inputs to the cyclic subgroup

We show
\[
                         E\ge c_3\min(a\rho^2,b).                   \tag{8}
\]
Let \(F\) be the trace-preserving expectation of \(P\) onto the matrices over \(\mathcal N(H)\).
It keeps exactly the Fourier coefficients in \(H\) by [the subgroup formula in C935](Yin_C_A0935_v1.md#coordinate-blocks).
It is a positive contraction of trace \(t\), and
\[
 \sigma=\mathrm t(F-F^2)
      =\mathrm t(P-P^2)+\sum_{g\notin H}\|P_g\|_{\rm HS}^2
      \le E/\rho^2 .                                                 \tag{9}
\]
If \(H\) is trivial, rounding the eigenvalues of \(F\) to zero or one gives \(a\le2\sigma\), which proves (8).

For infinite cyclic \(H\) use Fourier transform to the circle with normalized Haar measure \(|\cdot|\).
The restriction of \(\varphi\) is a probability \(\mu\) with density \(\mathbb E_H(R)/b\).
For every measurable set \(A\) of \(\mu\)-mass at least \(3/4\) we claim
\[
                            |A|\ge c_4 b/\rho.                      \tag{10}
\]
In fact, write \(e_A\) for its indicator in \(\mathcal N(H)\).
For each representative \(x\) above choose a unit scalar \(z\) with
\(\varphi((x-z)(x-z)^*)=2(1-|\varphi(x)|)\le2d(x)^2\).
Then
\[
          |\varphi(xe_A)|\ge\mu(A)-\sqrt2\,d(x)\ge1/4
\]
by state Cauchy–Schwarz.
The vectors \(xe_A\) are orthogonal in \(L^2(M)\) by their disjoint cosets and have squared norm \(|A|\).
Bessel's inequality against \(R\) gives (10).

Write \(F(y)\) for the matrix function on the circle, now written additively, and put
\[
             D(z)=\int\|F(y+z)-F(y)\|_{\rm HS}^2\,dy .
\]
By Parseval for each translate and then integration,
\[
        \iint D(z-w)\,d\mu(z)d\mu(w)
             =2\sum_{g\in H}\|P_g\|_{\rm HS}^2(1-|\varphi(g)|^2)
             \le 2E .
\]
Choose \(w\) with inner average at most \(2E\).
The compact set \(B=\{z:D(z)\le8E\}\) thus satisfies \(\mu(w+B)\ge3/4\), including at \(E=0\).
Compactness follows by continuity of translations in \(L^2\).
Consequently \(|B|\ge c_4 b/\rho\).

For compact positive-measure sets on the circle the measure of their sum is at least the sum of their measures capped at one.
This follows directly from [C935 (3)](Yin_C_A0935_v1.md#a-torsion-free-group) on the infinite cyclic group, since the convolution of functions supported in the two sets is supported in their compact sum.
For \(j=\lfloor 1/\rho\rfloor\) put \(L=jB\), the sum of \(j\) copies.
The translation triangle inequality and iteration give
\[
                |L|\ge c_5\min(1,b/\rho^2),\qquad
                D(z)\le 8E/\rho^2\quad(z\in L).                     \tag{11}
\]

### Rounding and summing translations

Round \(F(y)\) at \(1/2\) by spectral calculus, and write \(f(y)\) for the integer rank of the resulting projection.
Then \(\int|f-\operatorname{Tr}_n F|\le2\sigma\).
For positive contractions \(A,B'\) of the same size,
\[
 |\operatorname{Tr}_n(A-B')|
 \le\operatorname{Tr}_n(A-A^2+B'-(B')^2)+\|A-B'\|_{\rm HS}^2 ,
\]
since the right side is the sum of the nonnegative traces of \(A(I-B')\) and \(B'(I-A)\), whose difference is the trace on the left before taking absolute values.
Thus
\[
       \|f(\cdot+z)-f\|_1\le 6\sigma+D(z)\le 14E/\rho^2
                         \qquad(z\in L).                            \tag{12}
\]
Put \(m\) equal to an integer median of \(f\) and \(A_0=\int|f-m|\), so \(a\le2\sigma+A_0\).
If \(A_0=0\) this suffices.

If \(A_0\ge1/4\), the average of \(\|f(\cdot+z)-f\|_1\) over the circle is at least \(A_0\), by the minimizing property of the median.
The sum of \(\lceil1/|L|\rceil\) copies of \(L\) is the whole circle by compactness and the measure bound for sums.
Using (12) along the summands gives \(E/\rho^2\ge c_6|L|\).

If \(0<A_0<1/4\), the set where \(f\ne m\) has measure at most \(A_0\) by integrality.
The set \(J=\lceil 2A_0/|L|\rceil L\) has measure at least \(2A_0\).
For each \(y\) at least half the shifts in \(J\) give \(f(y+z)=m\), in relative Haar measure.
The average translation difference over \(J\) is therefore at least \(A_0/2\).
Applying (12) along this sum gives \(E/\rho^2\ge c_7\min(A_0,|L|)\).
In both cases (9) and (11) give (8).

### The smaller trace and the spectral bounds

Equations (6), (8) and \(\rho^2\ge c_1 b\) prove the general bound in (2).
For the stronger one assume by complementation in \(E\) that \(t=a\le1/2\), with \(a>0\).
Each coefficient satisfies \(\|P_g\|_{\rm HS}\le a\).
Indeed testing it against any scalar unitary matrix gives a pairing of \(P\) with a unitary in \(M_n(M)\), bounded by \(\mathrm t(P)\).
Taking a polar unitary gives the bound even in trace norm.

Put \(u=\gamma\min(1,\sqrt{b/a})\) with an absolute \(0<\gamma<1/16\).
If \(\rho\ge u\), then (8) gives \(E\ge c_8\min(a,b)\).
Otherwise \(S(u)\) generates a noncyclic subgroup and
\[
              \sum_{g\in S(u)}\|P_g\|_{\rm HS}^2
                   \le C a^2 u^2/b \le C\gamma^2 a
\]
by (7).
Choose \(\gamma\) so the last bound is at most \(a/2\).
The missing mass is the sum of \(\mathrm t(P-P^2)\) and the squared norms outside \(S(u)\).
Hence \(E\ge a u^2/2\), proving (2).
Interchanging \(P,Q\) conjugates \(K\), as claimed.

Test (2) on \(R=\mathbf1_{[0,h]}(K)\) if it is nonzero.
The left side is at most \(h\), giving the two mass bounds.
Integrating \(\tau\mathbf1_{[0,ae^{-v}]}(K)\) on \(v>0\) bounds \(\tau\log^-(K/a)\) by an absolute constant, proving (3).

On the infinite cyclic group let \(P\) be the Fourier projection on an interval of length \(0<a\le1/2\), and take \(Q=I-P\).
Then (1) has symbol \(a-|I\cap(I+y)|=\min(a,\operatorname{dist}(y,0))\), writing \(I\) for that interval and distance modulo one.
Thus the mass in (4) is \(2h\) for \(0<h<a\), and jumps to one at \(a<1/2\).
This gives the sharp power and the need for a scale depending on \(a\).

## Current assessment

[Selected decision](#decision-reviewed-diagonal-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:49 |
| status | open |
| reason | The bounds and the uniformity of the constants await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive contractions, complementary or greater traces, all the uniform estimates and the scalar case. |
| argument | [Argument](#argument) | Projective displacement, volume, cyclic restriction, rounding, improvement at small trace and the sharpness example. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Subgroup expectation and the sum of compact sets on the circle from (3). |
| dependency | [C1368](Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | The torsion-free virtually cyclic case in counting cosets. |
| dependency | [C1889](Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) | Quadratic lower growth from a cyclic subgroup of infinite index. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(i) at degree one in arXiv v3, with the factor for the first ball. |
| support | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | The weighted scalar Laplacian arising at complementary dimensions. |

### Decision reviewed-diagonal-products

| Field | Value |
| --- | --- |
| date | 2026-12-26T02:53 |
| status | proved |
| reason | I accept the estimates after R1857 verified the uniform growth factor, restriction to a cyclic subgroup, rounding argument and the small-trace improvement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive contractions, complementary or greater traces, all the uniform estimates and the scalar case. |
| argument | [Argument](#argument) | Projective displacement, volume, cyclic restriction, rounding, improvement at small trace and the sharpness example. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Subgroup expectation and the sum of compact sets on the circle from (3). |
| dependency | [C1368](Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | The torsion-free virtually cyclic case in counting cosets. |
| dependency | [C1889](Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) | Quadratic lower growth from a cyclic subgroup of infinite index. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(i) at degree one in arXiv v3, with the factor for the first ball. |
| support | [C936](Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | The weighted scalar Laplacian arising at complementary dimensions. |
| review | [R1857](../audits/reviews/Yin_R_A1857_v1.md#finding) | Independent review of the statement, proof, sharpness and direct dependencies, with the growth theorem accepted at statement level. |
