---
author: Yin
---

# Integral equations with almost orthogonal rows and an unchanged kernel

One can keep exactly the same group, number of rows and columns, and kernel projection of any surjective integral system while the rescaled row Gram matrix approaches the identity.
The scale can be a power of two.
Any prescribed sublinear number of correct binary digits in relative precision can be achieved with few occupied positions compared with that scale.

I obtained the construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
It applies in particular to the [surjective systems in C1697](Yin_C_A1697_v1.md#statement).

## Statement

Let \(\sigma(h)\) take positive integer values for \(h=1,2,\ldots\), with \(\sigma(h)=o(h)\) and \(\sigma(h)\to\infty\).
Fix a positive rational \(\delta\).
For an integral group ring matrix \(L\) with \(m\ge1\) rows and \(m+p\) columns, call the following the row bounds at \(h\), where \(q=2^h\).
\[
 \begin{split}
        (1-2^{-\sigma(h)})q^2 I&\ \le LL^*\le q^2 I,\\
        \#\{(i,j,g): L_{ij,g}\ne0\}&\ \le q^\delta .
 \end{split}                                                       \tag{1}
\]
Here \(L_{ij,g}\) denotes a group coefficient and we use the regular representation.
In particular \(\|L\|_{\ell^1}\le q^{1+\delta}\) and \(q\le 2\|L\|_{\ell^1}\).

Let \(K\) be any integral matrix of these dimensions over a discrete group satisfying
\[
             KK^*\ge\lambda I,\qquad \|K\|_{\ell^1}\le r
\]
for a rational \(\lambda>0\) and an integer \(r\ge1\).
At arbitrarily large common \(h\), depending only on \(r,\lambda,\sigma,\delta\), one integral polynomial in \(K,K^*\) gives \(L\) satisfying (1) with
\[
     L=CK,\qquad C\text{ positive boundedly invertible},\qquad
                   \pi_{\ker L}=\pi_{\ker K}.                       \tag{2}
\]
There are no new group generators.
When \(\sigma\) is computable, one such \(h\) above any given lower bound and the polynomial are computable without the group or a modulus for \(o(h)\).

Use \(p=1\) and write \(D=(\pi_{\ker L})_{m+1,m+1}\).
For each pair \(\sigma,\delta\) as above the following equivalences hold.

* Complex strong Atiyah on all torsion-free groups is equivalent to \(D=0\) or \(\nu(D)=0\) for every \(L\) satisfying (1) over that class.
  For A0004 use just the fixed universal finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
* Individual determinant class on torsion-free groups in [A0006](../tasks/Yin_T_A0006_v2.md#contract) is equivalent to \(\tau\log D>-\infty\) whenever \(D\) is injective for such a system on a torsion-free group, with \(\tau\) the group trace.

These individual assertions use no bound uniform in \(h\).
The construction in (2) needs an output gap as an input to its uniform estimate.

## Argument

### A common dyadic polynomial

The upper row bound gives \(|L_{ij,g}|\le q\) by evaluation on a basis vector, proving the coefficient sum bound.
The lower row bound and \(\|L\|\le\|L\|_{\ell^1}\) give the converse size bound.

Choose an integer \(d\ge1\) so large that
\[
           2^d>r,\qquad 0<a=\lambda 2^{-2d}<1,\qquad
                   1+r^2\le 2^{\delta d}.
\]
Put \(Z=2^{-d}K,\ B=I-ZZ^*\), so \(0\le B\le(1-a)I\).
For \(N\ge1\) take
\[
 \begin{split}
       h&=d+(2d+2)N,\\
       P_N(t)&=\sum_{j=0}^N \binom{2j}{j}4^{-j}t^j,\qquad
       L=2^h P_N(B) Z .
 \end{split}                                                       \tag{3}
\]
Every coefficient in the expanded polynomial in \(K,K^*\) is integral by the choice of \(h\).
The left factor \(2^{h-d}P_N(B)\) is positive boundedly invertible, giving (2).
For the occupied positions, expand \(P_N(I-ZZ^*)Z\) in the \(N+1\) powers \((ZZ^*)^jZ\).
There are at most \(r^{2j+1}\) occupied triples in each power times \(Z\), by counting tuples of nonzero entries with their group labels.
Thus the total is bounded by
\[
             r\sum_{j=0}^N r^{2j}\le r(1+r^2)^N
                          \le 2^{\delta d(N+1)}\le q^\delta .
\]

The binomial series has positive decreasing coefficients since the ratio at consecutive indices is \((2j+1)/(2j+2)\).
For \(0\le t\le1-a\) the omitted tail is bounded by \(t^{N+1}(1-t)^{-1/2}\).
Consequently
\[
           1-2(1-a)^{N+1}\le(1-t)P_N(t)^2\le1 .
\]
This middle function of \(B\) equals \(2^{-2h}LL^*\).
For all sufficiently large \(N\) one has \(2(1-a)^{N+1}\le2^{-\sigma(h)}\), since \(h\) is affine in \(N\) and \(\sigma(h)=o(h)\).
The test is a rational comparison for computable \(\sigma\), so direct search proves the effective assertion, including any finite lower bound on \(h\).

### The single coordinate

Write \(L=[T\ \ E]\) where \(T\) is square.
By [C1699 (1)](Yin_C_A1699_v1.md#statement) the nullities of \(T\) and \(D\) coincide.
Integer ranks therefore imply the stated alternatives, since \(D\) is a positive scalar contraction.
For the determinant assertion, if \(D\) is injective then so is \(T\).
The upper bound in C1699 (1) gives
\[
    -\tfrac12\tau\log D
         \le \int_0^1 N_T(qs)\,\frac{ds}{s}
         =m\log q-\mathcal P(T),
\]
using \(\|T\|\le q\), integration of the scalar tails and the omitted-zero convention of A0006.
Thus individual finiteness suffices.

Conversely every test matrix in [C1697 (1)](Yin_C_A1697_v1.md#statement) is surjective, so it admits a positive rational lower bound on the output Gram matrix.
Apply (2) to this test without changing \(D\) or the group.
The equivalences in C1697 now give all the reverse implications.

## Current assessment

[Selected decision](#decision-reviewed-dyadic-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:31 |
| status | open |
| reason | The precision, support count, effective choice of polynomial and equivalences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact preservation of a surjective integral system's kernel with sparse coefficients and any sublinear number of relative precision bits at a dyadic scale, and individual tests on one coordinate. |
| argument | [Argument](#argument) | Truncate the inverse square root series after a common dyadic scaling, count coefficient occurrences and compare the square submatrix with a kernel coordinate. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Necessity and sufficiency of testing the single coordinate on the prescribed surjective systems. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-initial) | Distribution comparison (1) with one additional column. |

### Decision reviewed-dyadic-rows

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:34 |
| status | proved |
| reason | I accept the proof after checking integer coefficients at the dyadic scale, the uniform support estimate, the binomial tail and both directions of the individual tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact preservation of a surjective integral system's kernel with sparse coefficients and any sublinear number of relative precision bits at a dyadic scale, and individual tests on one coordinate. |
| argument | [Argument](#argument) | Truncate the inverse square root series after a common dyadic scaling, count coefficient occurrences and compare the square submatrix with a kernel coordinate. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Necessity and sufficiency of testing the single coordinate on the prescribed surjective systems. |
| dependency | [C1699](Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Distribution comparison (1) with one additional column. |
| review | [R1660](../audits/reviews/Yin_R_A1660_v1.md#finding) | The full construction, admissible size choices, one-coordinate tests for both rank classes and individual finiteness. |
