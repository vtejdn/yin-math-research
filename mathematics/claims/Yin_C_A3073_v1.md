---
author: Yin
---

# Testing one region by adjoining a second coset

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC how approximation of C3066 could affect an integral matrix.
An element of a second coset lets one keep the original pivot.
For the scalar of C3066 a single region on the first circle suffices.
The argument also applies to an approximate equation on a noncommutative subgroup.

## Statement

### Two errors measured in the original group

Let \(G,K\) be torsion-free discrete groups sharing a subgroup \(H\) of index two in \(K\).
Take \(s\in K\setminus H\), \(u=s^2\) and \(\sigma=\operatorname{Ad}s\) on \(H\).
Use \(M_G=\mathcal N(G)\) with left convolution, regular probability trace \(\tau\) summed over matrix diagonals as \(\mathrm t\), and affiliated algebra \(U_G\), and similarly for the other groups.
Write \(\|X\|_2^2=\mathrm t(X^*X)\), allowing infinity.
Use
\[
 b_X(d)=\mathrm t\mathbf1_{(0,d]}(|X|),\qquad
 L_-(X)=\int_0^\infty b_X(e^{-t})\,dt
\]
and the logarithmic integral \(\mathcal P\) omitting zero.

Take \(0\ne h\in\mathbb ZH\) and an integral matrix over \(G\)
\[
                 W=\begin{pmatrix}a&c\\b&B\end{pmatrix},
               \qquad R=a-cB^{-1}b
\]
with \(a\) scalar and \(B\) invertible in affiliated matrices.
The pivot may be empty.
For \(t\ge0\) let \(\eta(t)\) be the supremum of \(\tau(P)\) for projections \(P\in M_H\) and \(V\in U_H\), \(V=VP\), with
\[
    \|RP-u\sigma^{-1}(h)V\|_2^2+
    \|R\sigma(V)-\sigma(hP)\|_2^2\le e^{-2t}\tau(P).                     \tag{1}
\]
The choices may vary with \(t\).
There is no requirement that \(R\) lie outside \(U_H\) or its fixed algebra.

Use the torsion-free amalgam \(\Lambda=G*_H K\) and form \(W'\) by replacing \(a\) with \(a-sh\).
This preserves the order and increases total absolute coefficient sum by \(\|h\|_{\ell^1}\).
One of the following holds.

* The nullity of \(W'\) lies strictly between zero and one.
  This implies individual divergence on a torsion-free group by C1114.
* The matrix \(W'\) is injective and
  \[
        \eta(t)\le 4 b_{W'}(2 e^{-t}),\qquad
        \int_0^\infty\eta(t)\,dt\le\log 2+4L_-(W').                      \tag{2}
  \]

In particular an infinite integral in (2) disproves individual finiteness for the torsion-free class.
Unbounded integrals at bounded order and coefficient cost, including \(h\) in the cost, disprove its uniform lower bound.

### A single region for C3066

Use \(K,H=L=\langle u,v\rangle\), \(D,E,b(\theta)\) as in C3066 (8)–(10), with \(b(\theta)\) here the nonnegative function in that construction.
Take \(h=1+u^{-1}\), so \(sh=s+s^{-1}\).
Use Haar probability \(\mu\) on \(\widehat H\), \(P_F=\mathbf1_F\), and the reflection \(\sigma(\theta,\phi)=(\theta,-\phi)\).
Let \(\alpha(t)\) be the supremum of \(\mu(F)\) over measurable reflection-invariant sets satisfying
\[
    \|(R-D)P_F\|_2^2+\int_F b(\theta)^2\,d\mu\le e^{-2t}\mu(F).           \tag{3}
\]
There is a constant \(C\ge1\) independent of \(W,G\) and of the width function \(U\) of C3066 for fixed \(M,E\) and the uniform choices there, such that
\[
                      \alpha(t+\log C)\le\eta(t).                       \tag{4}
\]
On \(F\subset E\times\mathbb T\) only the first term in (3) remains.
The whole argument works with \(F\) an arbitrary cylinder on the first coordinate in this region, including a different such cylinder at each accuracy.

Consequently, a sequence at bounded order and coefficient cost with \(T\to\infty\) and \(T\alpha(T)\to\infty\) would suffice for failure of uniformity.
There is no assertion of existence of such approximations.
This test uses the different target of C3066 and leaves the hypotheses on the six generators of C2712 unchanged.

## Argument

### Lifting an affiliated column

Normal form and cyclic reduction as in C377 v4 give injective inclusions with \(G\cap K=H\) and no nonidentity torsion in \(\Lambda\).
In particular \(G\) and \(sH\) are disjoint, giving the cost assertion.
Use the trace preserving subgroup inclusions on affiliated operators of C1093.
The scalar \(Z=R-sh\) is nonzero.
Indeed equality would make \(R\) bounded and supported in \(G\), impossible for \(sh\).
Affiliated elimination as in C2710 identifies the nullity of \(W'\) with that of \(Z\), strictly below one.
A positive nullity now contradicts complex strong Atiyah for torsion-free groups, giving the stated implication of C1114.

Suppose \(W'\) is injective and take a pair in (1), with \(\rho=\tau(P)>0\).
For \(Y=P+sV\) we have in \(U_\Lambda\)
\[
              ZY=RP-u\sigma^{-1}(h)V+
                        (R\sigma(V)-\sigma(hP))s.
\]
Indeed \(shs=u\sigma^{-1}(h)\).
The two summands belong to orthogonal trace Hilbert spaces supported in \(G\) and \(Gs\), since both coefficients have finite trace Hilbert norm.
Thus \(\|ZY\|_2^2\le e^{-2t}\rho\).

For \(N>0\) put \(P_N=P\mathbf1_{[0,N]}(|V|)\).
These are projections increasing to \(P\) since \(V=VP\).
The bounded \(Y_N=YP_N\) still satisfies \(\|ZY_N\|_2^2\le e^{-2t}\rho\).
In the two left cosets of \(H\) in \(K\) with representatives \(1,s\), its first column is
\((P_N,VP_N)^{\mathsf T}\).
Hence on the first copy of the range of \(P_N\) its norm on each vector is at least the input norm.
It follows that
\[
        \tau_K(\mathbf1_{[1,\infty)}(|Y_N|))\ge \tau(P_N)/2 .
\]
Indeed a smaller trace, doubled in the coset representation by C399 v4, would give a nonzero intersection with the subspace for \([0,1)\), by the dimension comparison of C448.
Every nonzero vector in that spectral subspace has strictly smaller output norm.

Let \(Q_N=\mathbf1_{[1,\infty)}(|Y_N^*|)\).
It has the same trace by polar decomposition and equals \(Y_N D_N\) for a contraction \(D_N\) obtained by inverting the singular values at least one and taking zero elsewhere.
Consequently \(\|Z Q_N\|_2^2\le e^{-2t}\rho\).
Remove from \(Q_N\) the spectral projection of \(|ZQ_N|\) strictly above \(2 e^{-t}\), of trace at most \(\rho/4\).
The remainder \(Q\) satisfies
\[
           \tau(Q)\ge\tfrac12\tau(P_N)-\rho/4,\qquad
           \|ZQ\|\le 2 e^{-t}.
\]
The graph column \((Q,-B^{-1}bQ)^{\mathsf T}\) has right support \(Q\) and output \((ZQ,0)^{\mathsf T}\) under \(W'\).
On the range of \(Q\) in its domain the first entry preserves the input norm.
The closed image therefore has dimension \(\tau(Q)\) and on it \(W'\) has norm at most \(2 e^{-t}\), exactly as in C2710.
Injectivity and spectral comparison give \(b_{W'}(2e^{-t})\ge\tau(Q)\).
Let \(N\) tend to infinity and take the supremum.
Integration gives (2) since \(0\le\eta\le1\) is nonincreasing.
The positive logarithmic integral of \(W'\) is at most its order times \(\log\max(1,\|W'\|_{\ell^1})\), proving the lower-bound implications.

### The reflection

For a set in (3) take \(P=P_F\) and \(V=h(D^\sigma)^{-1}P\).
All factors of \(V\) commute and \(\sigma\) fixes \(P,h\).
The two errors before taking norms in (1) become
\[
 \begin{split}
      &(R-D)P+(DD^\sigma-|1+u|^2)(D^\sigma)^{-1}P,\\
      &(R-D)P h D^{-1}.
 \end{split}
\]
Here \(uh^2=|1+u|^2\).
By C3066 (10) the absolute value of the determinant in the first error is at most \(C_1 b(\theta)\), and \(D^{-1}\) and its reflection are uniformly bounded there and on the rest of the torus.
The trace Hilbert norm of right multiplication is bounded by the operator norm of the multiplier.
Thus the square root of the left side in (1) is at most a fixed \(C\) times the square root of the left side in (3).
This proves (4).
Since \(b=0\) on \(E\), the stated specialization follows.
Finally \(\int_0^\infty\eta(t)\,dt\ge (T-\log C)\alpha(T)\) for \(T\ge\log C\) by monotonicity.

## Current assessment

[Selected decision](#decision-reviewed-second-coset)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of two projected errors by an index two extension and a single region sufficient for a test on the Klein bottle group. |
| argument | [Argument](#argument) | Amalgam, two orthogonal cosets, truncation of the second entry, a spectral cut and the explicit reflected column. |
| dependency | [C2710](Yin_C_A2710_v1.md#decision-reviewed-projection-accuracy) | Affiliated elimination, graph argument and comparison with the determinant lower bounds. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and torsion for a free product with amalgamation. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Subgroup inclusions for affiliated operators and dimension. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation and its trace multiplier. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension inequalities and the graph comparison. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence following failure of complex strong Atiyah. |
| dependency | [C3066](Yin_C_A3066_v1.md#decision-reviewed-klein-scalar) | The group and determinant estimate (8)–(10) with uniform bounds on the coefficient and its inverse. |
| support | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | The earlier two-region condition for a different coefficient. |

### Decision reviewed-second-coset

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:57 |
| status | proved |
| reason | The first coset keeps the input norm. Orthogonal errors in the two cosets then transfer to one integral matrix with its original pivot. On the reflected region the determinant estimate controls the second term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer of two projected errors by an index two extension and a single region sufficient for a test on the Klein bottle group. |
| argument | [Argument](#argument) | Amalgam, two orthogonal cosets, truncation of the second entry, a spectral cut and the explicit reflected column. |
| dependency | [C2710](Yin_C_A2710_v1.md#decision-reviewed-projection-accuracy) | Affiliated elimination, graph argument and comparison with the determinant lower bounds. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and torsion for a free product with amalgamation. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Subgroup inclusions for affiliated operators and dimension. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Coset representation and its trace multiplier. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension inequalities and the graph comparison. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence following failure of complex strong Atiyah. |
| dependency | [C3066](Yin_C_A3066_v1.md#decision-reviewed-klein-scalar) | The group and determinant estimate (8)–(10) with uniform bounds on the coefficient and its inverse. |
| support | [C2712](Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) | The earlier two-region condition for a different coefficient. |
| review | [R3068](../audits/reviews/Yin_R_A3068_v1.md#finding) | Independent check of the amalgam, spectral cuts, trace factor and single-region test at fixed weight and zero set. |
