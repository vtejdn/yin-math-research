---
author: Yin
---

# The determinant left after compressing an inverse on two sides

<a id="statement"></a>
## A formula using minors with prescribed columns

Let
\[
      M=\begin{pmatrix}H& D\\ B&P\end{pmatrix},\quad
      K=BH^{-1}D,\qquad L=P-K
\]
with \(H,P\) square of orders \(k,N\), respectively, and \(M,H\) invertible.
Allow \(k=0\) with zero correction.
Take fixed subspaces \(V,W\subset\mathbb C^N\) of dimensions \(a,d\), respectively, with
\[
                 PV+\operatorname{ran}K\subseteq W,\qquad d<N .
\]
In particular \(a\le d\) since \(LV\subseteq W\).
Use the same letters for fixed matrices of orthonormal basis columns when writing coordinates and complete \(V\) by \(V_0\).
Define
\[
 \begin{split}
    C&=\pi_{V^\perp}L^{-1}|_{W^\perp},\qquad
    X=V^\perp\ominus L^*(W\ominus LV),\\
    \Delta_I&=\det\begin{pmatrix}
        H & D V & D (V_0)_I\\
        W^* B & W^*P V & W^*P(V_0)_I
    \end{pmatrix},\qquad I\subseteq[ N-a ],\quad |I|=d-a .
 \end{split}
\]
Then \(C\) maps \(W^\perp\) bijectively onto \(X\), its inverse is \(T=\pi_{W^\perp}P|_X\), and with absolute determinants in orthonormal bases,
\[
               |\det M|= \left(\sum_I|\Delta_I|^2\right)^{1/2}
                                                        |\det T| .     \tag{1}
\]
Suppose the entries of \(M\) are polynomials of bounded degree in fixed generators of a fixed finite extension of \(\mathbb C(z)\), with both invertibilities over the field and the containments holding almost everywhere.
The basis matrices are independent of \(z\).
For some real \(b_0\) independent of level and sheet, on each compact regular set \(E\) as in [the area estimate](Yin_C_F0423_v1.md#statement),
\[
    \int_E \left|\log|\det M|-\log|\det T|-b_0\right|\,dA
      \le C_E\left(1+k+d+\log\binom{N-a}{d-a}\right) .                 \tag{2}
\]
The estimate holds for any measurable sheet choice, with no coefficient height bound.

Use increasing singular values \(s_i\), decreasing singular values \(s_i^\downarrow\), and write
\[
     \ell_i=\log^-s_i(L),\qquad c_i=\log^+s_i^\downarrow(C)
                                          =\log^-s_i(T).
\]
In particular \(0\le c_i\le\ell_i\) for \(i\le N-d\).
Take \(0\le p\le h,\ 1\le h\le N-d,\ 2h\le N\).
Suppose for \(p<j\le h\) we are given numbers \(u_j\ge0\) with the following property.
Either \(\ell_j\le u_j\) or there is a \((j-p)\)-plane on which every unit \(y\) satisfies
\[
                 \|L y\|,\quad\operatorname{dist}(y,V)
                                                  \le e^{-\ell_j+u_j}.
\]
Then at this level
\[
             \sum_{i=1}^h c_i
       \le \sum_{i=1}^p\ell_i+\sum_{j=p+1}^h u_j
                 +(h-p)\ell_{h+1}+ 3h\log(4+4\|P\|).                 \tag{3}
\]
For the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), the projections in \(C\) allow the omitted directions to be different on the two sides.
The estimate bounds the sum and does not claim that \(c_{p+1}\) is small.

<a id="volume"></a>
## The complementary determinant

Put \(J=W\ominus LV\).
For \(w\in W^\perp\), write \(L^{-1}w=v+x\) with \(v\in V\), \(x\in V^\perp\).
Then \(Lx=w-Lv\) is orthogonal to \(J\), so \(x\in X\), and \(\pi_{W^\perp}P x=w\).
Since \(L^*J\subseteq V^\perp\) has dimension \(d-a\), this proves the inverse assertion by dimension.

With row spaces \(LV,J,W^\perp\) and column spaces \(V,L^*J,X\), the first column block of \(L\) is supported in the first row block and the middle row block is supported in the middle column block.
The last diagonal block equals \(T\).
Thus writing volume for the product of singular values on the indicated domain,
\[
             |\det L|=\operatorname{vol}(L|_V)
                         \operatorname{vol}(L^*|_J)|\det T|.
\]
Indeed the adjoint of the middle diagonal block is \(L^*|_J\) into its image.
In \(\Delta_I\), elimination gives \(\det H\) times the determinant with columns \(W^*L[V,(V_0)_I]\).
Change the row basis of \(W\) to \(LV,J\).
After taking absolute values the latter determinant factors into \(\operatorname{vol}(L|_V)\) and the absolute minor on \(I\) of \(\pi_J L V_0\) in \(J\)-coordinates.
The sum of squares of these last minors is \(\operatorname{vol}(L^*|_J)^2\) by Cauchy–Binet.
This proves (1), with empty volumes and determinants one.

Each \(\Delta_I\) has degree \(O(k+d)\) in the fixed generators and at least one is nonzero over the field by (1).
The log of their Euclidean norm differs from the log maximum by at most \(\frac12\log\binom{N-a}{d-a}\).
The cited area estimate proves (2).

<a id="packing"></a>
## Combining two volumes in one exterior power

The comparison \(c_i\le\ell_i\) follows by contraction on the left and restriction on the right.
Use [the graph of the adjoint correction](Yin_C_F0448_v1.md#proof) and write
\[
      G=\binom{I}{K^*},\quad R=G(I+KK^*)^{-1},\quad A=R L,\qquad
                                 \mathcal G=\operatorname{ran}G .
\]
Regard \(A\) as a bijection onto \(\mathcal G\).
With \(m=1+\|P\|\), one has
\[
   \|R\|,\|RK\|\le 1,\qquad \|A\|\le m,\qquad
    \log^+s_i^\downarrow(A^{-1})\le\ell_i+\log(1+m)
\]
by singular decomposition and the inverse formula
\(A^{-1}=[L^{-1},L^{-1}P-I]|_{\mathcal G}\).
Set \(\alpha_i=\log^-s_i(A|_V)\), extended by zeros past \(a\).
For \(p<j\le h\),
\[
                    \alpha_{j-p}\ge\ell_j-u_j-\log(2+2m).
\]
Indeed if \(\delta=e^{-\ell_j+u_j}\ge1/2\), the bound holds by nonnegativity.
Otherwise orthogonal projection to \(V\) preserves the dimension of the given plane, with minimum stretch at least \(1/2\).
On projected unit vectors \(A\) has norm at most \(2(1+m)\delta\) by the two tests.
Apply the variational principle.

Take the orthonormal inputs for \((A|_V)^{-1}\) realizing its leading \(h-p\) singular values above one, taking fewer if necessary.
In \(\mathcal G\) append the inputs \((w,0)\) from orthonormal right singular vectors of \(C\) for the first \(h\) singular values above one, again taking fewer if necessary.
These are in \(\mathcal G\) since \(K^*w=0\).
They are orthogonal to \(AV\) since \(G^*R=I\), \(G w=(w,0)\) and \(LV\subseteq W\).
Under \(A^{-1}\) the first inputs map into \(V\).
Projecting the remaining images orthogonally off \(V\) gives \(Cw\).
The volume after applying \(A^{-1}\) is therefore at least the product of the two selected volumes, since projecting off all of \(V\) contracts at least as much as projecting off just the first images.
Taking the exterior norm upper bound gives
\[
       \sum_{i=1}^{h-p}\alpha_i+\sum_{i=1}^{h}c_i
              \le\sum_{i=1}^{2h-p}\ell_i+(2h-p)\log(1+m).
\]
Subtracting the lower bounds on the \(\alpha_i\) proves (3).

## Current assessment

[Selected decision](#decision-complement-reviewed)

## Assessment history

### Decision complement-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:59 |
| status | open |
| reason | The prescribed minors compute the product of the two omitted volumes and a joint exterior power bounds what remains. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complementary determinant and loss](#statement) | Identities (1)–(2) and bound (3). |
| argument | [Prescribed columns](#volume) | Complementary inverse, exact volume, algebraic degree and area. |
| support | [Joint volume](#packing) | Projection of near-kernel planes and orthogonal inputs for the graph inverse. |
| dependency | [The area estimate](Yin_C_F0423_v1.md#statement) | Uniform area estimate for the log maximum. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Target for the comparison. |
| dependency | [The graph of the adjoint correction](Yin_C_F0448_v1.md#proof) | Graph normalization and its inverse. |

### Decision complement-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:03 |
| status | proved |
| reason | The orthogonal splittings give the prescribed minors exactly, and the graph inverse takes the two orthogonal lists into spaces with the requisite projected volumes. The independent review verified the formulas and the range of the sum bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complementary determinant and loss](#statement) | Identities (1)–(2) and bound (3). |
| argument | [Prescribed columns](#volume) | Complementary inverse, exact volume, algebraic degree and area. |
| support | [Joint volume](#packing) | Projection of near-kernel planes and orthogonal inputs for the graph inverse. |
| dependency | [The area estimate](Yin_C_F0423_v1.md#statement) | Uniform area estimate for the log maximum. |
| support | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Target for the comparison. |
| dependency | [The graph of the adjoint correction](Yin_C_F0448_v1.md#proof) | Graph normalization and its inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0509_v1.md#finding) | All determinant, area and singular value assertions conditional on the indicated spaces and plane tests. |
