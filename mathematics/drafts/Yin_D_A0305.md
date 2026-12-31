---
author: Yin
---

# DoS — Can two lamp visits use infinitely many commutations to cancel across lengths?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), I tested the zero identity in [C2731 (2)](../claims/Yin_C_A2731_v1.md#three-consequences-which-also-suffice).
Consider a walk with arbitrary signed loops in a fixed position group and exactly two lamp visits, in either order.
Even after summing all lengths, only finitely many relative positions can require a commutation to make the answer zero.
The argument uses no rank hypothesis on the position group.

## The marked groups

Fix an infinite finitely generated recursively presented torsion-free group \(H\) with a finite marking.
For \(S\subseteq H\) put
\[
  G_S=\langle H,x,y\mid [x,s y s^{-1}]=1\quad(s\in S)\rangle.
\]
Write \(x_g=gxg^{-1}\) and \(y_g=gyg^{-1}\).
Equivalently this is the semidirect product by \(H\) of the group on \(x_g,y_g\) with relations \([x_g,y_{gs}]=1\) for \(g\in H,\ s\in S\).
Indeed the left action on both indices respects the relations, and sending the indexed generators to the displayed conjugates inverts the map taking \(x,y\) to \(x_e,y_e\).

The group \(G_S\) is the amalgam of \(J=H*\langle y\rangle\) with \(K_S\times\langle x\rangle\) over \(K_S=\langle y_s:s\in S\rangle\le J\), where both new cyclic groups are infinite.
It is torsion-free by the [amalgam normal form used in C377 v3](../claims/Yin_C_A0377_v3.md#normal-form-source).
Indeed a shortest reduced conjugate of length at least two has different end factors, so every positive power stays reduced.
This argument applies first to \(J\) and then to the amalgam.
For finite \(S\) the presentation is recursive, so each such marking occurs in the same \(U\) of [C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
For finite \(S_i\) increasing to \(H\), these markings converge to \(G_H\), since a word equality in the latter uses finitely many relations and every \(G_{S_i}\) maps onto \(G_H\).
Each missing commutation really fails, by killing all indexed generators except the nonadjacent pair in the normal subgroup, leaving a free pair.

## The integral automaton

Use the same integral word matrices in the indicated marking at every index and in the limit.
Use left convolution with group probability trace summed over the matrix diagonal.
Take \(f=d-c(qI-A)^{-1}b\) scalar with \(d\in\mathbb ZH\).
Let \(A\) be a finite direct sum of blocks
\[
    \begin{pmatrix}
       B_0 & C_0 u D_1 & 0\\
       0 & B_1 & C_1 v D_2\\
       0 & 0 & B_2
    \end{pmatrix},
    \qquad (u,v)=(x,y)\text{ or }(y,x).
\]
Here the other matrices are over \(\mathbb ZH\), with each \(C_j\) a column and each \(D_j\) a row.
In each block \(c=(c_0,0,0)\), \(b=\begin{pmatrix}0\\0\\b_2\end{pmatrix}\), also over \(\mathbb ZH\).
Require the fixed integer \(q\) to satisfy \(\|A\|\le q-\delta\) throughout for some \(\delta>0\).

With \(L_j=(qI-B_j)^{-1}\) one contribution to \(d-f\) is
\[
         P u Q v R,\qquad P=c_0L_0 C_0,\quad Q=D_1 L_1 C_1,\quad R=D_2 L_2 b_2 .
\]
This follows by solving from the last block upwards.
The three scalar factors belong to \(\mathcal N(H)\) and are independent of \(S\), since each \(B_j\) is a compression and restriction of left convolution to the right cosets of \(H\) gives copies of its regular representation.
All three Neumann series converge in norm.

## Which commutations matter?

Denote the Fourier coefficients of each factor by its letter with a group argument.
Use primes for terms in the reverse order.
For \(g,s,k\in H\) the two contributions at the outputs \(x_g y_{gs}\,gsk\) and \(y_{gs} x_g\,gsk\) respectively are
\[
 \begin{aligned}
   F_s(g,k)&=\sum_a P_a(g)Q_a(s)R_a(k),\\
   E_s(g,k)&=\sum_b P'_b(gs)Q'_b(s^{-1})R'_b(sk).
 \end{aligned}
\]
Indeed the successive shifts are \(g,s,k\) in the first order and \(gs,s^{-1},sk\) in the reverse order.
The final position and the abelianization of the indexed generator group recover \(g,s,k\), separating distinct triples and the term \(d\).
Within a triple the two outputs coincide precisely for \(s\in S\).
These coefficient formulas follow first for polynomial truncations, then by norm convergence since for each output only the displayed finite list of triples of shifts contributes.
No absolute summability over the group is needed.

Suppose \(f=0\) in \(G_H\).
Then \(d=0\) and \(F_s(\cdot,k)+E_s(\cdot,k)=0\) for every \(s,k\).
Let \(V,W\subset\ell^2(H)\) be the spans of the Fourier vectors of all \(P_a\) and all \(P'_b\), respectively.
For fixed \(s,k\) the first summand lies in \(V\) and the second in \(\rho_s W\), where \((\rho_s w)(g)=w(gs)\).
Consequently both vanish unless
\[
                     s\in D=\{s:V\cap\rho_s W\ne0\}.
\]
This set is finite by the right translate separation in [C2051 (5)](../claims/Yin_C_A2051_v1.md#separating-translates-on-a-finite-union-of-cosets), checked in [R2018](../audits/reviews/Yin_R_A2018_v1.md#separation-on-cosets).
Indeed each cross inner product between the two orthonormal bases, with the second translated, tends to zero off finite sets by finite Fourier approximation.
Thus the norm of the cross Gram matrix is eventually less than one, whereas a common unit vector forces norm one.

It follows that \(f=0\) in every \(G_S\) with \(D\subseteq S\).
In particular no exhaustion in this model violates C2731 (2).
The cancellation was tested only at the given \(q\), allowing arbitrary mixing of lengths inside the two sums.
The decisive restriction is that for fixed \(s,k\) the two first shifts are functions \(g\mapsto g\) and \(g\mapsto gs\) of the common translation variable.
This argument gives no such separation for paths with unboundedly many visits or for changing relations within \(H\).
