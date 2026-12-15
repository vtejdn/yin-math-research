---
author: Yin
---

# Signed bordered minors and singular elimination

<a id="statement"></a>
## A test using at most twice the exceptional size plus one

Let \(M\) be any complex matrix of size \(m=k+d\) with \(0\le k<d\).
Mark \(k\) coordinates on both sides and order them first, using a common order for the other \(d\) coordinates.
Write
\[
               M=\begin{pmatrix}H&R\\ S&P\end{pmatrix},
       \qquad M_F=\begin{pmatrix}H&R\\ FS&FP\end{pmatrix},
       \qquad \|F\|,\|F^{-1}\|\le L,\quad L\ge1 .
\]
Let \(p_{IJ}\) be the minor of \(M_F\) on all marked rows and columns followed respectively by the increasing lists \(I,J\) of \(r\) other coordinates.
Use \(\det\varnothing=1\) and set
\[
    D_F=\max_{r\le k,I,J}|p_{IJ}|,\qquad
    B_F=\max_{r\le k+1,I,J}
                      |p_{IJ}+(-1)^{d+r}p_{JI}|.                         \tag{1}
\]
Keep the same \(F\) in both summands.

Then \(D_F=0\) exactly when a nonzero left or right null vector of \(M\) is supported on the marked coordinates.
This also forces \(B_F=0\).
In every other case consider
\[
 \mathcal G_F=\{(x,y):\exists z\in\mathbb C^k,\quad
        Hz+Rx=0,\quad y=F(Sz+Px)\}\subset\mathbb C^d\oplus\mathbb C^d .
\]
It has dimension \(d\) and vertical dimension \(h=\dim\ker H\), the dimension of its subspace with \(x=0\).
In this case \(B_F=0\) exactly when \(\mathcal G_F\) is isotropic for
\[
             ((x,y),(u,v))\longmapsto x^{\mathsf T}v+y^{\mathsf T}u
\]
and \(d+h\) is odd.
In particular \(B_F=0\) always implies \(\det M=0\).

Use increasing singular values \(s_i\), decreasing ones \(s_i^\downarrow\) and the sums
\[
           H_k^+(A)=\sum_{i=1}^k\log^+s_i^\downarrow(A),
      \qquad J^+(A)=\sum_{i=1}^{\dim A}\log^+s_i(A),
      \qquad c_{d,k}=\max_{0\le r\le k}\binom dr .
\]
Here \(\dim A\) denotes the size of a square matrix and \(\log^+0=0\).
Put \(V=\max(1,L\|P\|)\), \(p(d,V)=64d^3(dV)^3\).
With no invertibility assumption on \(M,H\),
\[
 |\det M|\le c_{d,k} L^k e^{J^+(M)}
      \min\{D_F,\,L p(d,V) B_F\}
             \prod_{i=2k+2}^{m}\min(1,s_i(M)).                           \tag{2}
\]
The \(D_F\) bound separately allows the product to start at \(2k+1\).

When \(H\) is invertible, including the empty case, let \(A=P-SH^{-1}R\).
Then
\[
 \begin{split}
    (c_{d,k}L^k)^{-1}|\det H|\exp H_k^+(A)
                &\le D_F\le L^k|\det H|\exp H_k^+(A),\\
    B_F &=D_F\,\rho(FA,k),\qquad \rho(FA,k)\le 2dV ,                      \tag{3}
 \end{split}
\]
using the [signed ratio for both parities](Yin_C_F0422_v2.md#statement).
These bounds apply to the [small-minor proposal](../ledger/Yin_L_F0080_v6.md#local), also when there are no marked coordinates.

<a id="relation"></a>
## The coordinates when the principal block is singular

A supported null vector is exactly a dependence among the first \(k\) rows or among the first \(k\) columns.
Such a dependence kills every indicated minor.
Suppose from now on that both ranks are \(k\).
Parametrize the kernel of \([H,R]\) by the columns of \(\binom Z X\).
The map \((z,x)\mapsto(x,F(Sz+Px))\) is injective there by the column rank.
It gives the frame \(\binom X Y\) of \(\mathcal G_F\), with \(Y=F(SZ+PX)\).
Setting \(x=0\) gives the stated vertical dimension.

With \(E_J\) the coordinate row selector, take the determinant of
\[
       \begin{pmatrix}
              H&R\\
              0&E_{J^c}\\
              E_I FS&E_I FP
       \end{pmatrix}.
\]
Ordering ordinary columns by \(J^c,J\) makes the middle rows identity rows in their own positions.
Thus the determinant equals \(\operatorname{sgn}(J^c,J)p_{IJ}\).
Alternatively multiply on the right by the square matrix with first \(k\) columns a fixed right inverse of \([H,R]\), and remaining columns \(\binom Z X\).
It is invertible and the resulting determinant equals \(\det\binom{E_{J^c} X}{E_I Y}\).
Consequently \(p_{IJ}\) for all orders are the [signed frame coordinates](Yin_C_F0422_v1.md#chart) up to a single nonzero scalar.
There are \(d-h\) independent input rows since \(X\) has rank \(d-h\).
Extend these to a row basis with \(h\) output rows, producing a nonzero coordinate of order \(h\le k\).
This proves the assertion for \(D_F\).

The bilinear orthogonal complement of \(\mathcal G_F\) is the relation obtained with identity multiplier from
\[
               \begin{pmatrix}
                    H^{\mathsf T}&-S^{\mathsf T} F^{\mathsf T}\\
                    R^{\mathsf T}&-P^{\mathsf T} F^{\mathsf T}
               \end{pmatrix}.
\]
Indeed the linear functional on \((z,x)\) associated to \((u,v)\) must vanish on the kernel of \([H,R]\).
Equivalently for some \(t\) it satisfies
\[
        H^{\mathsf T}t=S^{\mathsf T} F^{\mathsf T}u,\qquad
        R^{\mathsf T}t=v+P^{\mathsf T} F^{\mathsf T}u .
\]
Both rank hypotheses persist, and the new minors are \(p'_{IJ}=(-1)^r p_{JI}\).
If \(B_F=0\), then \(p'_{IJ}=(-1)^{d+1}p_{IJ}\) through order \(k+1\).
Use the common nonzero pivot of order \(h\).
Normalize both frames to the identity in those rows.
Every remaining entry is determined by a ratio of one row replacement to the pivot, with the same fixed signs on both frames.
Every replacement uses at most \(h+1\le k+1\) output rows.
The frames therefore coincide and the relation is isotropic.

For any isotropic relation here, equality with its bilinear orthogonal complement follows by dimension.
Thus \(p'_{IJ}\) and \(p_{IJ}\) are proportional at all orders.
Let \(U\) be a basis matrix of the vertical outputs and take \(I\) of size \(h\) with \(E_I U\) invertible.
The possible inputs equal \(\ker U^{\mathsf T}\) by isotropy and dimension.
The rows \(x_{I^c},y_I\) determine a point of the relation.
Indeed if these rows vanish, then \(U^{\mathsf T}x=0\) gives \(x=0\), and then \(y\) is a vertical output vanishing on \(I\).
Hence \(p_{II}\ne0\) and the proportionality factor is \((-1)^h\).
This proves the parity criterion in both directions.
At order \(d\) the full minor equals \(\det F\det M\), and its transposed counterpart in the second relation has factor \((-1)^d\).
Opposite parities therefore force singularity.

<a id="size"></a>
## Quantitative comparison

Suppose first that \(H\) and \(M\) are invertible.
By the Schur formula \(p_{IJ}=\det H\,\det(FA)_{I,J}\).
At order \(r\) the matrix of these latter minors represents the exterior power of \(FA\).
Its norm is the product of the top \(r\) singular values by singular value decomposition.
Its largest entry in modulus lies between this norm divided by \(\binom dr\) and the norm itself.
Maximizing the norm over \(0\le r\le k\) gives \(\exp H_k^+(FA)\).
Multiplication by \(F\) changes this by a factor between \(L^{-k}\) and \(L^k\).
The rank correction in \(FA\) has rank at most \(k\) and \(\|FP\|\le V\).
Thus the [adjacent orders bound](Yin_C_F0422_v1.md#chart) gives the upper bound on \(\rho\) in (3).
This proves (3), where invertibility of \(M\) was unnecessary.

For the singular values that remain after omitting \(k\) largest ones,
\[
             s_i(A)\le s_{i+k}(P)\le s_{i+2k}(M)
                                             \quad(1\le i\le d-k).
\]
The first step is the rank bound for \(A-P\).
The second follows by compressing \(M\) to \(P\), which can only decrease singular values in decreasing order.
Consequently
\[
  \begin{split}
        J^+(A)-H_k^+(A)&\le J^+(M),\\
        \prod_{i=j}^d \min(1,s_i(A))
                &\le\prod_{i=2k+j}^{m}\min(1,s_i(M))\qquad(j=1,2).
  \end{split}
\]
Use the empty product one.
Since \(|\det M|=|\det H|\,|\det A|\), taking \(j=1\) gives the \(D_F\) assertion by (3).
For \(j=2\), bound the omitted factor by
\[
      \min(1,s_1(A))\le L\min(1,s_1(FA))\le L p(d,V)\rho(FA,k)
\]
by the two-parity estimate.
This proves (2).
All expressions in (2) are continuous in \(M\) for fixed \(F,L\).
Approximating by \(M+tI\) off a finite set of \(t\) removes both invertibility hypotheses.

## Current assessment

[Selected decision](#decision-border-reviewed)

## Assessment history

### Decision border-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:01 |
| status | open |
| reason | Coordinates of the orthogonal relation identify the parity, and the small-order signed ratio bounds the omitted singular factor. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bordered test](#statement) | Exact zero characterization, determinant upper bound and comparison at an invertible restriction. |
| argument | [Relations and frames](#relation) | Full proof starting with the two rectangular rank tests. |
| support | [Determinant comparison](#size) | Exterior norms, rank displacement, compression and continuity. |
| dependency | [Signed ratio for both parities](Yin_C_F0422_v2.md#statement) | Lower estimate for the signed ratio in the two parities with explicit polynomial cost. |
| dependency | [Small-minor proposal](../ledger/Yin_L_F0080_v6.md#local) | Motivation only. The test and bounds are proved here. |
| dependency | [Signed frame coordinates](Yin_C_F0422_v1.md#chart) | Row signs for frames and the adjacent minor estimate, whose proof uses only rank. |

### Decision border-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:05 |
| status | proved |
| reason | The orthogonal relation has signed transposed coordinates even at a singular principal restriction. Independent inspection verifies the pivot, parity, rank shifts and continuity argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bordered test](#statement) | Exact zero characterization, determinant upper bound and comparison at an invertible restriction. |
| argument | [Relations and frames](#relation) | Full proof starting with the two rectangular rank tests. |
| support | [Determinant comparison](#size) | Exterior norms, rank displacement, compression and continuity. |
| dependency | [Signed ratio for both parities](Yin_C_F0422_v2.md#statement) | Lower estimate for the signed ratio in the two parities with explicit polynomial cost. |
| dependency | [Small-minor proposal](../ledger/Yin_L_F0080_v6.md#local) | Motivation only. The test and bounds are proved here. |
| dependency | [Signed frame coordinates](Yin_C_F0422_v1.md#chart) | Row signs for frames and the adjacent minor estimate, whose proof uses only rank. |
| review | [Independent review](../audits/reviews/Yin_R_F0429_v1.md#finding) | Both zero tests and the quantitative inequalities for all allowed marked sets and multipliers. |
