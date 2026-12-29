---
author: Yin
---

# Separating coset parts on small subspaces at a quadratic cost in dimension

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The subgroup restriction in [C2308](Yin_C_A2308_v1.md#subgroup-restriction) uses an invariant random independent set.
For cosets with pairwise finite stabilizer intersections the procedure here keeps asymptotically all the mass in the one-sided test, even when the coset graph has infinite degree.
The main estimate works for arbitrary systems with one block over the subgroup.
It measures cancellation on the **images** of the small subspace, so very small singular values of individual blocks cause no extra loss.

## Statement

### Two columns

Use left convolution of a discrete group \(G\), the subgroup von Neumann algebras \(M_L=\mathcal N(L)\), and trace \(\mathrm t\) summed over matrix coordinates.
All matrices have fixed finite sizes.
Write
\[
           n_V(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(|V|)
\]
including kernels and using natural logarithms.
For a subgroup \(L\le G\) take bounded matrices
\[
 X=\sum_{i=1}^m g_i X_i,\qquad
 X_i\in M_{b,k}(M_L),\qquad Y\in M_{a,k}(M_L),
\]
with \(m\ge1\) and pairwise distinct left cosets \(g_iL\).
Assume
\[
        L_i=g_i Lg_i^{-1},\qquad
        |L_i\cap L_j|<\infty\quad (i\ne j).                          \tag{1}
\]
Compare the two block columns
\[
             W=\binom X Y,\qquad W_0=(X_1,\ldots,X_m,Y)^{\mathsf T},
\]
where the transpose notation means stacking without transposing the blocks.
With constants \(C\ge1\), \(c_0\ge0\), for every \(0\le s\le t\),
\[
 \begin{split}
      n_{W_0}(t+\tfrac12\log m)&\le n_W(t),\\
      n_W(t)&\le n_{W_0}(t-s-c_0)+ C n_Y(s)^2.                      \tag{2}
 \end{split}
\]
Here \(C\) can depend just on the finite intersection sizes and \(m\), and \(c_0\) just on \(m\) and an upper bound on the block norms \(\|X_i\|\).
In particular, if \(\int_0^\infty n_Y(s)^2\,ds<\infty\), injectivity is automatic and
\[
                   \mathrm t\log|W|>-\infty
          \quad\Longleftrightarrow\quad
                   \mathrm t\log|W_0|>-\infty .
\]
This covers \(n_Y(s)=O(1/s)\) at infinity.

There is also a comparison in operator order.
Suppose \(Y\) is injective and for every pair in (1) there is a [coloring as in C2156 (1)](Yin_C_A2156_v1.md#statement) for \(L_i,L_j\) in \(G\).
That is, color the right cosets of their intersection red or blue so that every right coset of \(L_i\) contains boundedly many red ones and every right coset of \(L_j\) boundedly many blue ones.
The bounds and colors can depend on the pair.
Then for some finite \(D>0\),
\[
                 W^*W\le m W_0^* W_0,\qquad
                 W_0^* W_0=E_L(W^*W)\le D W^*W ,                    \tag{3}
\]
where \(E_L\) is restriction of Fourier coefficients.
The constant \(D\) here can depend on \(Y\).

### The one-sided test

Take \(U,T\in M_k(\mathbb C G)\) satisfying the hypotheses through [C2215 (1)](Yin_C_A2215_v1.md#two-signs-and-coset-restrictions).
Thus we have selfadjoint contractions of the same symmetric law, \(1-U\) injective, and for \(\tau=\mathrm t/k\),
\[
 \begin{gathered}
   A=1-T^2,\quad p(t)=\mathbf1_{[1-e^{-t},1]}(U),\quad F(t)=\tau p(t),\\
            F(t)\ge c/t,\qquad \tau(Ap(t))\le C'(1+t)^d e^{-2t}       \tag{4}
 \end{gathered}
\]
at large \(t\), with \(c,C'>0,\ d\ge0\).
Let \(H=\langle\operatorname{supp}U\rangle\), \(K\) any subgroup containing \(\operatorname{supp}T^2\), and \(J=H\cap K\).
Use **any** \(J\le L\le H\) for which (1) holds on the occupied left \(L\)-cosets of \(1-U\).
For instance it suffices that \(L\cap gLg^{-1}\) be finite for every \(g\in H\setminus L\).

Stack the following rows of blocks in a column \(Z\) over \(L\), taking one representative of each occupied coset and using the identity when possible.
\[
    g^{-1}(1-U)_{gL},\qquad h^{-1} A_{hJ}\quad(h\in K).              \tag{5}
\]
A subscript here selects only the terms on that coset.
The column and \(1-E_L U\) are injective.
With \(r=t F(t)^{1/8}=o(t)\) one has, for all large \(t\),
\[
       k^{-1}n_{1-E_L U}(t-3r)\ \ge\ k^{-1}n_Z(t-3r)
                    \ \ge\ F(t)-O(F(t)^{3/2}).                       \tag{6}
\]
In particular **both** logarithms diverge.
For rational coefficients we obtain positive injective integral examples of width \(k\) on \(L\) by clearing denominators in \(1-E_L U\) and \(Z^*Z\).
Any single block in (5) with finite negative logarithm and no kernel rules out such a pair.
This includes any scalar singleton and, for \(k=1\), any nonzero part supported on a translate of a locally indicable subgroup by [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms).

If in addition \(A\le C''(1-U)^2\) and the coloring hypothesis for (3) holds on the indicated cosets, then
\[
                      E_L((1-U)^2)\le D'(1-U)^2                      \tag{7}
\]
for a finite constant \(D'\).
Thus the least subgroup of this form in [C2075](Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) lies in \(L\).

## Argument

### Controlling the images before adding them

We use the dimension of a projection given by \(\mathrm t\).
A bounded map on a subspace of projection dimension \(z\) has closed image span of dimension at most \(z\), by polar decomposition.
If a matrix has norm at most \(\eta\) on that subspace, the mass of its singular values through \(\eta\) is at least \(z\).
Indeed the subspace meets the strict upper spectral subspace only at zero, and dimensions of two projections sum to the dimensions of their meet and join.
These comparisons work for all the rectangular blocks with the summed traces.

Let \(q=\mathbf1_{[0,e^{-s}]}(|Y|)\) over \(L\), \(u=\mathrm t(q)\), and \(R_i\) the projection on the closed image span of \(g_i X_i q\).
This projection lies over \(L_i\) and has trace at most \(u\).
Let \(R=\operatorname{diag}(R_i)\) and let \(S\) add the \(m\) components of the direct sum of output spaces.
The off-diagonal blocks of
\[
                       B=R S^*S R-R
\]
are \(R_i R_j\), and its diagonal vanishes.

For a positive projection \(P\) over a subgroup and a finite subgroup \(N\) therein,
\[
                           \|E_N P\|\le |N|\mathrm t(P).
\]
In fact every Fourier coefficient matrix of \(P\) has norm at most \(\mathrm t(P)\), by Cauchy–Schwarz for the positive form on two group coordinates and the bound of its identity coefficient by its matrix trace.
For \(N=L_i\cap L_j\) we therefore have
\[
  \mathrm t(R_j R_i R_j)
   =\mathrm t(R_j E_N(R_i) R_j)\le |N| u^2,                           \tag{8}
\]
since \(E_{L_j}R_i=E_N R_i\).
Thus the projection \(P\) in \(R\) on \(|B|>1/2\) has dimension at most
\(4\mathrm t(B^2)\le 4u^2\sum_{i\ne j}|L_i\cap L_j|\).
On \(R-P\) we have \(\|S v\|^2\ge\|v\|^2/2\).

Let \(p=\mathbf1_{[0,e^{-t}]}(|W|)\).
In \(p\) impose the additional equation
\[
                      P(g_i X_i q v)_{i=1}^m=0 .
\]
It costs dimension at most \(\mathrm t(P)\), by polar decomposition of the map on \(p\).
On the remaining subspace we have, for \(\|v\|=1\),
\[
 \|(1-q)v\|\le e^s\|Yv\|\le e^{s-t},\qquad
 \sum_i\|X_i qv\|^2\le 2\|Xqv\|^2\le 2(e^{-t}+\|X\|e^{s-t})^2 .
\]
Adding the \(X_i(1-q)v\) and \(Yv\) shows \(\|W_0v\|\le e^{c_0+s-t}\) with \(c_0\) as stated.
This proves the upper estimate on \(n_W\).
Direct expansion gives \(E_L(W^*W)=W_0^*W_0\), and Cauchy–Schwarz gives \(W^*W\le m W_0^*W_0\).
This gives the other inequality in (2).
For the logarithms take \(s=t/2\), integrate and use boundedness for the positive parts.
The integrability of \(n_Y^2\) implies zero kernel for \(Y\), hence for both columns.

### Order comparison

In the coloring case [C2156 (5)–(6)](Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound) applied to \(R_i R_j\) bounds its norm by
\[
 \sqrt{d_{ij}}\left(\|R_i E_N(R_j) R_i\|^{1/2}
                      +\|R_j E_N(R_i) R_j\|^{1/2}\right)
              \le 2\sqrt{d_{ij}|N|u},
\]
using a coloring bound \(d_{ij}\).
Since \(Y\) is injective we can fix \(s\) so large that \(\|B\|\le1/2\).
There is now no exceptional projection.
For every vector \(v\),
\[
 \Big(\sum_i\|X_i v\|^2\Big)^{1/2}
 \le\sqrt2\|Xv\|+
        \left(\sqrt2\|X\|+\Big(\sum_i\|X_i\|^2\Big)^{1/2}\right)e^s\|Yv\|.
\]
This proves (3).

### The mass over the subgroup

Set \(X=1-U\), \(Y=(E_H A)^{1/2}\), over \(H\) and \(J\) respectively.
The positive operator \(A\) is injective by symmetry, equality of laws and the hypothesis on \(U\).
A kernel projection of \(E_H A\) has trace pairing zero with \(A\), so vanishes.
The same reasoning proves injectivity for \(1-E_L U\).
Summing translates recovers \(1-U\) from (5), giving injectivity of \(Z\).

The pieces of \(A\) in (5) give \(E_J(A^2)\) in the Gram matrix since the retained products are precisely those from a common left coset.
Hence
\[
                Z^*Z=E_L((1-U)^2)+E_J(A^2)\le W_0^*W_0,              \tag{9}
\]
by \(0\le A\le1\) and \(E_H A=E_J A\).
The block \(X_i\) for the identity coset gives the first inequality of (6), by the same dimension principle.
It suffices to estimate \(n_{W_0}\) from below.

For the projection \(q\) at level \(s\) in the first part,
\[
           \tau(Aq)=\tau(Y^2 q)\le e^{-2s}\tau(q).
\]
Testing \(q\) against the projection for \(A>2e^{-2s}\) therefore gives
\[
          n_Y(s)\le 2\mathrm t\mathbf1_{[0,2e^{-2s}]}(A)
                         \le 4k F(2s-\log 2)                         \tag{10}
\]
for large \(s\), since \(A\ge1-|T|\).
Also for large \(v\), test \(p(v)\) against the projection for \(A>e^{-3v/2}\).
By (4),
\[
          F(v)\le 2F(3v/2)+O((1+v)^d e^{-v/2})\le (3/2)^2 F(3v/2).
\]
The lower bound in (4) absorbs the error.
Iteration until the scale first reaches \(t\) gives \(F(s)\le (3t/(2s))^2 F(t)\) for \(t\ge s\) large.
Take \(s=r=t F(t)^{1/8}\), which is at least \(c^{1/8}t^{7/8}\) and is \(o(t)\) by injectivity.
Then (10) gives \(n_Y(r)^2=O(F(t)^{3/2})\).

Finally \(p(t)\) lies over \(H\), so
\[
       \mathrm t(W^*W p(t))
        =\mathrm t(((1-U)^2+A)p(t))=O((1+t)^d e^{-2t}).
\]
Consequently \(n_W(t-r)\ge kF(t)-O((1+t)^d e^{-2r})\) by testing on the strict upper projection.
Apply (2) at \(t-r\) with \(s=r\) and use (9), \(r\ge c_0\) eventually, and (4) to obtain (6).
In particular both normalized masses at \(t/2\) are bounded below by \(c/(2t)\) for all large \(t\).
Integration proves divergence, preserved by squaring and clearing denominators.
For any individual block \(V\) in (5), \(V^*V\le Z^*Z\) gives the indicated exclusion by the same mass comparison.
The scalar assertion uses the integrable inverse in C513 after a unitary translation.

Under the extra order hypothesis we have \(E_H A\le C''(1-U)^2\) by positivity of the expectation.
Hence \(W^*W\le(1+C'')(1-U)^2\).
Apply (3) and \(E_L((1-U)^2)\le W_0^*W_0\) to obtain (7) and the stated containment by C2075.

## Current assessment

[Selected decision](#decision-reviewed-small-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:54 |
| status | open |
| reason | Independent verification is pending for the small-subspace estimate, the order comparison and the application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column comparison, optional order bound, mass at the intersection and consequences for the one-sided test. |
| argument | [Argument](#argument) | Overlaps of output projections, exceptional dimension, coset coloring, endpoint scales and restriction. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Equations (5) and (6) for the operator norm in the coloring case only. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | The endpoint hypotheses (4) for either test of C2173. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse of any nonzero scalar part over a locally indicable subgroup. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Least subgroup of a finite positive form in the consequence of (7). |

### Decision reviewed-small-images

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:59 |
| status | proved |
| reason | Only a quadratic dimension is discarded from the output projections. Independent verification confirms the two comparisons and the near-full mass at the intersection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-column comparison, optional order bound, mass at the intersection and consequences for the one-sided test. |
| argument | [Argument](#argument) | Overlaps of output projections, exceptional dimension, coset coloring, endpoint scales and restriction. |
| dependency | [C2156](Yin_C_A2156_v1.md#decision-reviewed-coset-comparison) | Equations (5) and (6) for the operator norm in the coloring case only. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | The endpoint hypotheses (4) for either test of C2173. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse of any nonzero scalar part over a locally indicable subgroup. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Least subgroup of a finite positive form in the consequence of (7). |
| review | [R2278](../audits/reviews/Yin_R_A2278_v1.md#finding) | Independent whole review of the rectangular estimates, optional coloring, spectral scales and four fixed inputs. |
