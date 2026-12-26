---
author: Yin
---

# Gaussian bilinear tests for the first two inverse directions without symmetry of the inverse

<a id="statement"></a>
## Two probability scales

We give a matrix estimate for the [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
If the original pencil has a signed transpose, the projected inverse may lose it when the two kernel constraints are incompatible.
The [two-probe proof](Yin_C_F0638_v1.md#statement) uses compatibility.
Here the matrix \(A\) need not have any symmetry.

Use complex square matrices \(A\) of order \(d\le c n\), with fixed \(c>0\), and set
\[
  C=(A+A^{\mathsf T})/2,\qquad B=(A-A^{\mathsf T})/2,\qquad
             N=\max(1,\|A\|),\qquad D=\max(1,\|B\|).
\]
Fix a sign \(\tau=\pm1\), an integer \(r\ge1\) and a positive constant \(c_0\).
Use \(g_1=n/(\log n)^6,\ H=e^{c_0 g_1},\ L=\lceil(\log n)^{22}\rceil\).
All Gaussian vectors below have independent centered circular entries of second absolute moment \(1/n\).
Let \(A\) and an orthogonal projection \(\Pi_0\) be given before independent Gaussian vectors \(g,f_0,h_0\), then \(r+1\) independent Gaussian vectors \(p_j\), then \(L\) independent Gaussian vectors \(q_j\), all fresh at their draws.
Before the last \(L\) vectors specify a family \(\mathscr P\) of at most \(\exp(c_1 n\log n)\) orthogonal projections with fixed \(c_1>0\).
Its members may depend on all preceding data.

Define \(v=A^{\mathsf T}g\) and
\[
       T(f,h)=(h^{\mathsf T}v)Af+\tau(h^{\mathsf T}Af)v .
\]
When \(\tau=-1\) define the extra linear test
\[
   U(q)=T(q,g)-
         \big((g^{\mathsf T} A^{\mathsf T}q)Ag-
                                 (g^{\mathsf T}Ag) A^{\mathsf T}q\big).
\]
For \(j\ge0\) use \(s_{j+1}\) in decreasing singular order padded by zeros.
Except with probability \(O(n^{-12})\) the following implication is simultaneous over all orthogonal projections \(\Pi\) onto subspaces of the range of \(\Pi_0\).
They may be chosen after all draws.
Assume
\[
 \begin{split}
   s_{r+1}(\Pi_0 A)&\le \exp(3n/(\log n)^4),\\
   \|\Pi T(f,h)\|&\le H N\quad
           (f\in\{f_0,g,p_1,\ldots,p_{r+1}\},\
                              h\in\{g,f_0,h_0\}).                      \tag{1}
 \end{split}
\]
For \(\tau=-1\) also assume that for at least \(L/2\) indices there exists \(P_j\in\mathscr P\) satisfying
\[
       \Pi P_j=\Pi,\qquad
       \|P_j U(q_j)\|\le H D,\qquad \|P_j Bg\|\le H .                  \tag{2}
\]
In fact (2) is needed only for \(N>1,\ \|C\|\ge e^{-g_1}N\).
No bound on the number of possible \(\Pi\) is imposed.

Write \(Z=\Pi A\Pi^{\mathsf T}\).
For some fixed \(c_2\), for \(\tau=1\) we have
\[
                     \log^+\|Z\|\le c_2 n/(\log n)^4 .
\]
For \(\tau=-1\) we have
\[
       \log^+\max\left(1,s_2(Z),\|Z-Z^{\mathsf T}\|,
           \max_{\|a\|=\|b\|=1}
                |\det([a,b]^{\mathsf T}Z[a,b])|\right)
                                      \le c_2 n/(\log n)^4 .           \tag{3}
\]
In particular this bounds the logarithm of [the rank-two skew determinant maximum](Yin_C_F0544_v1.md#statement) up to an additive constant.
The failure bounds are uniform at each given size and matrix.
They apply at individual levels before integration and make no assertion about the probability of the hypotheses (1)–(2).

<a id="argument"></a>
<a id="many"></a>
## Many probes at a scale which can be arbitrarily small

We first give the estimate used for (2).
It treats one fixed matrix with no unknown coefficient on each probe.
This removes the need to leave even a fixed positive number of singular directions.
Write \(R\) for any given matrix of the indicated size and \(a>0\) for any scale, both specified before the \(q_j\)'s.
Except with probability \(O(n^{-20})\), whenever
\[
        \Pi P_j=\Pi,\qquad \|P_j R q_j\|\le a
\]
for a set of at least \(L/2\) indices with choices from \(\mathscr P\), we have
\[
                          \|\Pi R\|\le e^{10g_1}a .                    \tag{4}
\]

Here is a direct proof inspired by [the filtered comparison](Yin_C_F0632_v1.md#transfer).
Work on the event that the Gaussian vectors have norms at most \(n\), whose complement has probability smaller than any fixed negative power, by the Gaussian tail bound.
Put \(h=\lceil(\log n)^9\rceil\).
For a fixed \(P\in\mathscr P\) with \(s_h(PR)>e^{g_1}a\), a passing probe must have each of its first \(h\) right singular coordinates bounded in modulus by \(e^{-g_1}\).
This has probability at most \((n e^{-2g_1})^h\).
A union over the family and \(L\) choices costs \(O(n^{-20})\), since \(g_1h\ge n(\log n)^3\).
Thus the first passing choice \(P\) gives
\[
                       P R=R_0+R_1,\quad
          \operatorname{rank} R_0<h,\quad \|R_1\|\le a e^{g_1}.
\]
Fix such a truncation in advance for each eligible \(P\).
For every passing \(j\), \(\|\Pi R_0 q_j\|\le a e^{2g_1}\) since \(\Pi P=\Pi\) and \(\Pi P_j=\Pi\).

Use the right singular subspace \(V\) of \(R_0\) for positive singular values.
For every subset of at least \(L/2\) probes require, simultaneously for every unit vector \(x\in V\), some \(j\) in the subset with \(|x^*q_j|>e^{-g_1}\).
This works with failure \(O(n^{-20})\), simultaneously over all eligible \(P\).
Indeed an \(e^{-g_1}/(2n)\) net on the sphere of \(V\) has at most \((1+4n e^{g_1})^{2h}\) points.
For each fixed point and subset all those moduli are at most \(2 e^{-g_1}\) with probability at most \((4n e^{-2g_1})^{L/2}\).
Take the union over the net, at most \(2^L\) subsets and the entire family, using \(g_1L/(n\log n)\to\infty\) and \(h=o(L)\).
If \(\Pi R_0\ne0\), its leading right singular vector is in \(V\), so \(\|\Pi R_0\|\le a e^{3g_1}\).
The same inequality holds trivially if it is zero.
Adding back the error gives (4).
In particular no union over lists of \(L\) projections is used.

<a id="first"></a>
## Tests with one bilinear form

The case \(N=1\) is immediate.
Work with \(N>1\) on the polynomial norm event above.
Except with probability \(O(n^{-14})\) we may assume
\[
  |f_0^{\mathsf T}v|\ge n^{-24}N,\qquad
  |h_0^{\mathsf T}Bg|\ge n^{-24}\|B\|,\qquad
  |u|\ge n^{-24}\|C\|,\qquad u=g^{\mathsf T}Ag .                         \tag{5}
\]
For each bilinear form first take the coordinate of the initial vector in a leading right singular direction of the applied matrix.
It exceeds \(n^{-12}\) in modulus except with probability at most \(n^{-23}\).
Then use the one-coordinate estimate for the fresh independent vector.
For \(C\ne0\) choose a unit vector \(x\) with \(|x^{\mathsf T} C x|\ge\|C\|/2\), possible by polarizing the symmetric bilinear form on pairs of unit vectors.
In an orthonormal basis starting with \(x\), freeze all but the first coordinate of \(g\).
The remaining quadratic has the indicated leading coefficient.
To have modulus below \(n^{-24}\|C\|\), that coordinate must be within \(\sqrt 2 n^{-12}\) of one of its two roots.
This suffices also for coincident roots.
Zero matrices in the second and third tests impose no condition.

For the \(p_j\)'s use [the Gaussian projection estimate (9)](Yin_C_F0633_v1.md#sketch).
Explicitly, for either of two matrices \(J\) fixed before these probes with \(s_{r+2}(\Pi_0 J)\le e^{3n/(\log n)^4}\), except with probability \(O(n^{-14})\) we have
\[
         \|\Pi J\|\le n^{13}\max_j\|\Pi Jp_j\|
                                      +e^{4n/(\log n)^4}              \tag{6}
\]
for every \(\Pi\) as in the statement, for all sufficiently large \(n\).
Indeed project the matrix of probes onto the first \(\min(d,r+1)\) right singular vectors of \(\Pi_0 J\) and use as many probes as the number of these directions.
The [column distance bound](Yin_C_F0624_v1.md#pencil) gives an inverse norm at most \(n^{12}\) with the stated failure.
Match any unit input on those directions and bound the remaining input by \(1+O_r(n^{13})\), since the individual probe norms are at most \(n\).
Use \(\Pi\Pi_0=\Pi\).
We apply (6) to \(A\) and one rank-one modification of \(A\), for which the singular value hypothesis follows by the variational principle from (1).
The matching uses independent draws only for the initial right directions.

In the rest of the proof \(X\lesssim Y\) means \(X\le e^{C' g_1}Y\) with a fixed constant that can increase in finitely many steps.
The larger error \(e^{4n/(\log n)^4}\) in (6) is kept separately.
Suppose first \(\|C\|<e^{-g_1}N\).
Take \(f=f_0\) and \(h=f_0,g\) in (1).
Writing \(u'=f_0^{\mathsf T} v\), these tests bound the norms of
\[
       u'\Pi A f_0+\tau(f_0^{\mathsf T}A f_0)\Pi v,\qquad
       u\Pi A f_0+\tau u'\Pi v
\]
by \(H N\).
Each diagonal pairing is bounded by \(n^2 e^{-g_1}N\).
By (5) these terms can be absorbed, giving \(\|\Pi v\|+\|\Pi A f_0\|\lesssim1\).
In (1) with \(h=f_0,\ f=p_j\), this implies \(\|\Pi A p_j\|\lesssim1\).
Equation (6) gives both conclusions, since the plane determinants are bounded by \(4\|Z\|^2\).

Now \(\|C\|\ge e^{-g_1}N\), so \(|u|\gtrsim N\).
Write \(w=Ag,\ \alpha=\|\Pi v\|\).
Taking \(f=g,\ h=g\) in (1) gives
\[
                 \|\Pi(w+\tau v)\|\lesssim1 .
\]
Next use \(f=g,\ h=h_0\).
Subtract \((h_0^{\mathsf T}v)\Pi(w+\tau v)\) from the tested vector.
This leaves \(\tau(h_0^{\mathsf T}(w-v))\Pi v\).
Since \(w-v=2Bg\), (5) and the trivial bound \(\alpha\le nN\) yield
\[
                            \alpha D\lesssim N.                        \tag{7}
\]
Finally \(f=p_j,\ h=g\) in (1) gives
\(\|\Pi(A+\tau vv^{\mathsf T}/u)p_j\|\lesssim1\).
Hence
\[
          \|\Pi(A+\tau vv^{\mathsf T}/u)\|
                              \le e^{5n/(\log n)^4}                    \tag{8}
\]
by (6).
When \(\tau=1\), \(\alpha\lesssim D\) since the sum of the two projected vectors is bounded and their difference has norm at most \(2nD\).
Thus \(\alpha^2\lesssim N\), and multiplying (8) on the right by \(\Pi^{\mathsf T}\) proves the symmetric-sign assertion.

<a id="plane"></a>
## The second direction in the alternating test

Take \(\tau=-1\) in the remaining case.
The rank-one term in (8) is symmetric.
Thus \(s_2(Z)\) and \(\|Z-Z^{\mathsf T}\|\) have the required estimates, but a plane determinant could involve the unbounded leading direction.
Put
\[
                        R=C-\frac{(Cg)(Cg)^{\mathsf T}}u .
\]
Expanding \(U\) gives the identity
\[
                 U(q)=2u Rq+2(g^{\mathsf T}B q)Bg .
\]
Indeed \(v=Cg-Bg\) and \(w=Cg+Bg\), with \(g^{\mathsf T}B g=0\).
For a passing probe (2) bounds the second term after \(P_j\) by \(2n^2 H D\).
Thus \(\|P_j R q_j\|\le a=(1+2n^2) HD/|u|\).
The matrix \(R\) and this positive scale are fixed before the \(q_j\)'s.
Apply (4) to get
\[
                         \|\Pi R\|\lesssim D/N .                      \tag{9}
\]
This bound may have to be exponentially small.

Now \(\|\Pi Cg\|\lesssim1+\alpha\) by the first of the tests at \(f=g\) and \(Cg=(v+w)/2\).
Consequently \(\Pi C\Pi^{\mathsf T}\) has a rank-one term of norm \(\lesssim (1+\alpha)^2/N\) and a remainder of norm \(\lesssim D/N\).
The product of these bounds is \(\lesssim 1\) by (7), \(D\le N\) and \(\alpha\le nN\).
The squared remainder bound is also \(\lesssim1\).
In a plane specified by the two unit columns, expand the determinant by columns and use vanishing of the term with two rank-one columns.
This proves the plane bound for the symmetric part, with at most a fixed numerical cost for the norms of the two-column maps.
On a two by two matrix the determinant is the sum of the determinants of its symmetric and skew parts, by direct expansion.
The latter part here is bounded in norm by the bound on \(Z-Z^{\mathsf T}\) from (8), allowing the same fixed numerical cost.
This proves (3) and completes the probability estimate.

## Current assessment

[Selected decision](#decision-gaussian-reviewed)

## Assessment history

### Decision gaussian-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:33 |
| status | open |
| reason | This test allows failure of a signed identity for the inverse itself. Independent inspection of the small-scale transfer and the two-plane estimate is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian tests](#statement) | Both signs in (1), the conditional use of (2), and uniform conclusions for the final orthogonal projection. |
| argument | [Simultaneous estimate](#argument) | Whole proof including the unrestricted scale, singular projection and determinant comparison. |
| support | [One bilinear form](#first) | Initial scalar tests, independent projection and the large symmetric part. |
| support | [Second direction](#plane) | Subtraction and the factor which can be small compared with the norm scale. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Quantitative tests for the singularly evaluated output. |
| support | [two-probe proof](Yin_C_F0638_v1.md#statement) | Motivation from compatible constrained forms. |
| dependency | [the rank-two skew determinant maximum](Yin_C_F0544_v1.md#statement) | Interpretation of the two-plane bound. |
| support | [the filtered comparison](Yin_C_F0632_v1.md#transfer) | Earlier transfer through projected singular directions, with a direct proof here. |
| dependency | [the Gaussian projection estimate (9)](Yin_C_F0633_v1.md#sketch) | Passing from fixed probes to a subsequent arbitrary orthogonal projection. |
| dependency | [column distance bound](Yin_C_F0624_v1.md#pencil) | Gaussian inverse estimate with the stated normalization. |

### Decision gaussian-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:45 |
| status | proved |
| reason | The simultaneous probes control a rank-one correction and the remaining symmetric term even at a scale below one. The independent review confirms contraction, signs, the small-scale transfer and the plane determinant for the stated orthogonal projections. Orthogonality in the decision is now explicit also in the sentence introducing (1). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian tests](#statement) | Both signs in (1), the conditional use of (2), and uniform conclusions for the final orthogonal projection. |
| argument | [Simultaneous estimate](#argument) | Whole proof including the unrestricted scale, singular projection and determinant comparison. |
| support | [One bilinear form](#first) | Initial scalar tests, independent projection and the large symmetric part. |
| support | [Second direction](#plane) | Subtraction and the factor which can be small compared with the norm scale. |
| support | [Moore–Penrose problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Quantitative tests for the singularly evaluated output. |
| support | [two-probe proof](Yin_C_F0638_v1.md#statement) | Motivation from compatible constrained forms. |
| dependency | [the rank-two skew determinant maximum](Yin_C_F0544_v1.md#statement) | Interpretation of the two-plane bound. |
| support | [the filtered comparison](Yin_C_F0632_v1.md#transfer) | Earlier transfer through projected singular directions, with a direct proof here. |
| dependency | [the Gaussian projection estimate (9)](Yin_C_F0633_v1.md#sketch) | Passing from fixed probes to a subsequent arbitrary orthogonal projection. |
| dependency | [column distance bound](Yin_C_F0624_v1.md#pencil) | Gaussian inverse estimate with the stated normalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0644_v1.md#finding) | Independent review of the adaptive orthogonal projection tests for the two leading directions. |
