---
author: Yin
---

# Lifting the free rank formula from residue division rings

For a bounded stack of two row matrices from two free tracial factors, [C515 (2)](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) gives its nullity in summed trace as the greatest dimension defect over complex scalar subspaces.
For division rings with a common discrete parameter we give a way to lift this formula from the residue division rings.
The key is an equality between the defect over a complete central field and the least achievable defect after reduction.
The coefficient division rings themselves need not be complete.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is intended for comparing product identities in represented division rings with a formal deformation.
The block scaling is related to [Hamada and Hirai, Section 4](../audits/literature/HH21/readme.md#yin), as used for [the square completion in C1156](Yin_C_A1156_v1.md#a-square-completion-of-a-pencil).
Here we allow arbitrary rectangular rows over different division rings and arbitrary deficiency.
An infinite sequence of improvements in the lattices will itself give a subspace over the complete central field.

## Statement

### Reduction of the defect

Let \(K\) be a complete discretely valued field with valuation ring \(\mathcal O\), uniformizer \(z\) and residue field \(k\).
Take finitely many division rings \(D_i\) with central subfield \(K\), each with an integer-valued valuation extending that of \(K\), normalized by \(v(z)=1\).
Write \(\mathcal O_i\) for the corresponding valuation ring and \(d_i\) for its residue division ring.
Use right column spaces.
For \(L_i\in M_{p_i,n}(D_i)\) and \(U\le K^n\) put \(r_i(L_i U)=\operatorname{rk}_{D_i}(L_i B_U)\) with \(B_U\) any matrix of \(K\)-basis columns of \(U\).
Put
\[
             \delta_L(U)=\dim_K U-\sum_i r_i(L_i U),\qquad
             s_K(L)=\max_{U\le K^n}\delta_L(U).                    \tag{1}
\]
Use \(s_k\) for the corresponding quantity after reduction over \(k,d_i\).

Take any common column change \(C\in\mathrm{GL}_n(K)\) and independent row changes \(T_i\in\mathrm{GL}_{p_i}(D_i)\) such that \(M_i=T_i L_i C\) are integral over the respective valuation rings.
Then
\[
                        s_K(L)=\min_{C,(T_i)}s_k(\overline M).       \tag{2}
\]
The minimum can be attained with each reduced row matrix of the full rank of that row matrix before reduction.

### A consequence in a common division ring

Suppose in addition that all \(D_i\) are valued subrings of a division ring \(D\) with the same central \(K\) and a common integer-valued valuation.
Use \(d\) for its residue division ring.
Suppose that every stack \(Z\) of matrices \(Z_i\) over \(d_i\) of common width \(n\) has
\[
                          \operatorname{rk}_d Z=n-s_k(Z).           \tag{3}
\]
Then every stack of the original matrices satisfies
\[
                 \operatorname{rk}_D\begin{pmatrix}L_1\\\vdots\\L_q\end{pmatrix}
                                    =n-s_K(L),                      \tag{4}
\]
where \(q\) is the number of row matrices.
The same implication holds with the hypothesis restricted to the required sizes.
No involution is needed.

## Argument

### Elementary lattice operations

If a matrix over \(\mathcal O_i\) is invertible after reduction, its inverse over \(D_i\) exists and is integral.
Indeed a nonzero reduced entry is a unit pivot and one proceeds on the Schur complement, with row and column permutations as needed.
Rectangular rank therefore cannot increase after reduction, by using an invertible submatrix of the reduced rank.
Such a submatrix exists over any division ring by successive pivots, retaining the chosen row and column at each step.

Given \(U\le K^n\), choose basis columns over \(\mathcal O\) remaining independent on reduction.
For example choose a coordinate of least valuation among the nonzero entries of a nonzero vector, scale it to one and proceed on the subspace with this coordinate zero.
At every integral \(M\), the ranks on the reduced subspace are at most the ranks on \(U\) before reduction.
Hence \(s_k(\overline M)\ge s_K(M)=s_K(L)\), using invertibility of the changes and the common change of scalar coordinates.
This proves one inequality in (2).

First remove redundant rows by invertible row operations over the respective division rings, keeping zero rows available to restore the given sizes.
With the remaining rows independent, make each matrix integral of full reduced row rank.
Choose a nonzero entry of least valuation as pivot, scaling its row on the left to pivot value one.
The scaled row is integral.
Clear its pivot column and proceed with the remaining rows, which still vanish at the earlier pivot columns.
At the end the displayed pivots give full reduced rank.
This construction does not change the order of the input columns.

### Scaling a largest maximizer

At each stage use integral row matrices with full reduced row ranks.
If the reduced maximum \(s\) is zero, (2) already holds.
Otherwise take a maximizer \(W\) of greatest dimension \(a\).
Use scalar integral basis changes with invertible reductions to put \(W\) first, and independent integral row changes with invertible reductions to put its image spans first in the targets.
These changes lift the corresponding residue changes by the pivot observation.
The matrices are then
\[
           M_i=\begin{pmatrix}A_i&B_i\\ z C_i&D'_i\end{pmatrix},
\]
with \(\overline A_i\) of full row rank \(b_i\) and \(\overline{D'_i}\) of full row rank.
Here \(s=a-\sum_i b_i\).
Scale the first \(a\) columns by \(z^{-1}\) and the first \(b_i\) rows by \(z\), obtaining
\[
                 M_i'=\begin{pmatrix}A_i&z B_i\\ C_i&D'_i\end{pmatrix}.    \tag{5}
\]
The full reduced row ranks persist.

For a new scalar subspace \(W'\), let \(U\) be its projection to the first \(a\) coordinates and \(V\) its intersection with the remaining coordinates.
Use \(\delta\) for the defect before (5) on the residue space and \(\delta'\) for the one after it.
Then
\[
                 \delta'(W')\le\delta(U)+\delta(W\oplus V)-s
                                    \le s.                            \tag{6}
\]
Indeed each reduced new image has rank at least the sum of the ranks of \(\overline A_i U\) and \(\overline{D'_i} V\), by projection to the first rows and restriction to the kernel of that projection.
The first term is the old rank on \(U\).
The second is the additional old rank from \(W\) to \(W\oplus V\), since the first target block was filled by \(W\).
Also \(\dim W'=\dim U+\dim V\), proving (6).

The new maximum is at most \(s\).
If equality holds and \(W'\) maximizes, then \(W\oplus V\) is an old maximizer.
Thus \(V=0\) by the choice of \(a\).
The dimension of \(W'\) is at most \(a\).
If it too equals \(a\), then \(W'\) is the graph over the first \(a\) coordinates of a scalar matrix.
Its image rank in each row matrix equals \(b_i\), since the projection onto the first rows already has that rank and the sum of ranks is unchanged.

### An infinite sequence gives a subspace

Repeat, making the graph choices below whenever the pair \((s,a)\) does not decrease in lexicographic order.
This pair can decrease only finitely many times by (6).
If the iteration continues forever, pass to a stage after which \(s,a\) are constant, with the matrices in the indicated initial coordinates.
Write \(P_i\) for the first \(b_i\) rows of these matrices and \(Q_i\) for the remaining rows.
We keep the same first rows as coordinates at every step.
After \(j\) scalings and the preparation for the next scaling, the matrices have the form
\[
  \begin{pmatrix}z^j I&0\\ Y_{ij}&I\end{pmatrix}
  \binom{P_i}{Q_i}
  \begin{pmatrix} z^{-j}I&0\\ z^{-j}X_j&I\end{pmatrix},              \tag{7}
\]
where \(X_0=0\), \(Y_{i0}=0\) and \(X_{j+1}-X_j\) has entries in \(z^{j+1}\mathcal O\).
The \(X_j\) are common to all factors.

In fact after the next scaling (5), take lifts \(F\) of the new maximizing graph and \(G_i\) of its image graphs over the first \(b_i\) target coordinates.
The latter graphs exist by equality of the image ranks and the surjectivity onto the first rows.
Right multiply by the lower block shear with block \(F\), and left multiply by the lower block shears with blocks \(-G_i\).
This prepares the next scaling, and block multiplication gives
\[
                 X_{j+1}=X_j+z^{j+1} F,\qquad
                 Y_{i,j+1}=Y_{ij}-z^{j+1}G_i .
\]
This proves (7).
By completeness of \(K\), \(X_j\) converges to an integral \(X\).

Set \(Z_j=\binom{I}{X_j}\), \(Z=\binom{I}{X}\).
The matrices \(P_i Z_j\) and \(P_i Z\) have full reduced row rank \(b_i\), with the same reductions.
For any choice of \(b_i\) columns invertible after reduction, form a right inverse \(R_{ij}\) of \(P_i Z_j\) using only those columns.
It is integral and converges to the corresponding \(R_i\) for \(P_i Z\), since a difference of inverses is the product of the two inverses with the reversed difference between them in the middle.
Use the empty inverse for zero rows.
From (7)
\[
                 (Q_i+Y_{ij}P_i) Z_j\in z^j M(\mathcal O_i)
\]
in the indicated rectangular size.
Multiply on the right by \(I-R_{ij}P_i Z_j\), which is integral and kills \(P_i Z_j\) on its left.
Passing to the limit leaves
\[
                         Q_i Z(I-R_i P_i Z)=0.
\]
We have not used completeness in \(D_i\).
The row rank on \(Z\) in factor \(i\) is precisely \(b_i\), and the \(K\)-space of the columns of \(Z\) therefore has defect \(s\) in the initial coordinates of (7).
Thus even in the infinite case the reduced maximum at a finite stage equals \(s_K(L)\).
Restoring zero rows proves (2).

### Ranks in the ambient division ring

For every \(U\), the rank of the full stack on its scalar basis columns is at most \(\sum_i r_i(L_i U)\).
Completing the basis gives the upper bound \(n-s_K(L)\).
Use the changes in (2) attaining the minimum.
The reduced stack has rank \(n-s_K(L)\) by (3), and that rank cannot exceed the rank before reduction.
All changes are invertible over \(D\).
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-residue-lift)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:42 |
| status | open |
| reason | The equality of defects and the lifting of the stacked rank formula await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for arbitrary rectangular stacks, with completeness of the central field only. |
| argument | [Argument](#argument) | Scaling (5), estimate (6), the limit argument (7), finite attainment and rank transfer. |
| support | [HH21](../audits/literature/HH21/readme.md#yin) | Section 4 for the related deficient block scaling, used for attribution only. |
| support | [C1156](Yin_C_A1156_v1.md#a-square-completion-of-a-pencil) | Earlier scaling application for a square completion, without using its rank conclusions here. |
| support | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Motivating bounded two-row formula (2) over a complex matrix algebra, without use in the proof. |

### Decision reviewed-residue-lift

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:46 |
| status | proved |
| reason | I accept the proof of finite attainment, including the case of an infinite lattice iteration, and of the lift under the stated residue rank hypothesis. The bounded two-row motivation has its own limited attribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for arbitrary rectangular stacks, with completeness of the central field only. |
| argument | [Argument](#argument) | Scaling (5), estimate (6), the limit argument (7), finite attainment and rank transfer. |
| support | [HH21](../audits/literature/HH21/readme.md#yin) | Section 4 for the related deficient block scaling, used for attribution only. |
| support | [C1156](Yin_C_A1156_v1.md#a-square-completion-of-a-pencil) | Earlier scaling application for a square completion, without using its rank conclusions here. |
| support | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Motivating bounded two-row formula (2) over a complex matrix algebra, without use in the proof. |
| review | [R1291](../audits/reviews/Yin_R_A1291_v1.md#finding) | All changes of basis and limits, including the use of completeness for the scalar coordinates alone and the conditional rank consequence. |
