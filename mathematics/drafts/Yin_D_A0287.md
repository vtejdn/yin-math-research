---
author: Yin
---

# Elimination using finite parts of a coset action

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md) test the approximation of [C2712](../claims/Yin_C_A2712_v1.md#statement) with the block matrix \(W\) in that claim.
The coset condition there uses the abelian subgroup of lamps or an abelian enlargement.
Replace that subgroup by arbitrary \(B\le G\).
For \(r+1\) rows choose finite sets \(F_i\subset B\backslash G\) of right cosets, numbered from the scalar row \(0\).
For \(0\le j\le r\) take \(H_j=\bigcup_i F_i\operatorname{supp}(W_{ij})\).
Suppose \(d=\sum |F_i|-\sum_{j>0}|H_j|>0\).
Row multipliers with components supported there have left coefficients over \(M_B\).
The system for killing the last \(r\) output columns is a rectangular matrix over \(B\) acting on the right, with that input surplus.
Take adjoints to have left multiplication on columns.
Its kernel projection \(P\) has trace at least \(d\).
Projection \(J\) to \(F_0\) is injective on its range, because zero scalar coefficient forces \(vK=0\) and thus \(v=0\) in the affiliated algebra over \(G\).
Hence \(Q=s(JPJ^*)\) has trace at least \(d\).

Take columns of \(X=PJ^*(JPJ^*+\lambda I)^{-1}\) and return to rows by adjoints.
They have bounded entries at each \(\lambda>0\), and their scalar components \(u_l\) form a column \(U=(JX)^* f\) with \(f\) the column of coset representatives of \(F_0\).
Thus \(U^*U\le|F_0|I\) and \(\sum\|u_l\|_2^2\to\tau(Q)\) by orthogonality.
The first outputs \(h_l\) equal \(u_l R\) and are supported in \(H_0\).
The sums of the squared errors on the two sides can now be compared as in [C2712 (6) and (7)](../claims/Yin_C_A2712_v1.md#estimating-each-fourier-pair).
Only the orbits of \(L\) on \(B\backslash G\) hit by \(F_0\) need be free and have at most \(m\) points each in \(F_0\) and in \(H_0\).
Indeed the map from a left coset \(gL\) to its orbit in \(B\backslash G\) is bijective there.
The conclusion is \(\rho^\alpha\sqrt{d/|F_0|}\le C\epsilon\) even if \(|F_0|\) is unbounded.
A small number of bad points in \(F_0\) can be removed entirely.

In particular a homomorphism to a family with uniform Følner sets, injective on \(L\), precludes C2712 (1).
The kernel can be arbitrary.
This includes image groups of bounded derived length by iterating the elementary Følner construction in abelian extensions.
For \(G\) itself, take \(B=1\) and sets of large size but bounded occupancy per \(L\)-coset.
An obstruction then comes from a relative expansion requirement depending on terms and overlap, without any estimate for the inverse of the pivot.
