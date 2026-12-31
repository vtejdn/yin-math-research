---
author: Yin
---

# Subgroup expectations of all integral kernel projections

For A0006 v2 on S49, D281 suggests exploiting a scalar Schur complement which nearly agrees on a small subspace with an operator on a subgroup.
One can remove the choice of approximation function by using the subgroup expectation of the projection of the Schur graph.
C1079, C1081 and C2204 give conditional projection obstructions with torsion.
C2210 uses finite intervals in a central cyclic direction with a bound on the height.
We seek an estimate for every subgroup with no height parameter.

Let \(A\) be rectangular over \(\mathbb ZG\), \(P\) its kernel projection and \(J\) an integral output with \(k\) rows on the same input space.
Use a subgroup \(H\le G\) and
\[
                        B=E_H(J P J^*).
\]
Amalgamate \(l\) copies of \(G\) over \(H\), using \(A_i,J_i,P_i\) in each.
Put
\[
    S_l=\sum_i J_i P_i J_i^*,\qquad
    T_l=\begin{bmatrix}\operatorname{diag}(A_i)\\ J_1\ \cdots\ J_l\end{bmatrix}.
\]
The support rank of \(S_l\) is \(l\nu(A)-\nu(T_l)\) by restricting the bottom row to the kernel of the top block.
The positive singular mass of \(\sqrt{S_l}\) through \(u\) is at most that of \(T_l\), by restriction to the same subspace and the variational principle of C448.

If \(G\) is torsion-free then each amalgam is torsion-free.
Any noninteger rank among the \(T_l\) or \(A\) gives individual divergence in the class by C1114.
With integer ranks, among \(S_0,\ldots,S_{k+1}\) there must be a plateau.
Inside the amalgam with \(k+1\) copies this forces the support of \(S_k\) to be the support of \(B\).
Indeed the first unchanged step gives equality of the support projections upon omission of any one of the involved copies, by permutation symmetry.
Their common support lies over \(H\) by intersection of the subamalgams, using reduced words and Fourier coefficients.
The least \(H\)-projection above the image of one \(J_iP_i\) is \(s(B)\), so equality follows, and all later copies are also dominated.

Now \(E_H(S_k/k)=B\) with the same support.
This gives a comparison of small values on that support, for instance by compressing to a low spectral projection of \(B\) and using the first moment there.
The logarithmic cost of \(B\) is at most \(k\log k+2 L_-(T_k)\) by the concavity of trace log and the singular comparison, or with a general absolute factor by the first moment argument.
Conversely use the graph of \(z A\) on \(G\times\mathbb Z\) with \(z\) the new central generator.
The expectation of its orthogonal projection over \(G\) is the diagonal matrix with blocks \((1+A^*A)^{-1}\) and \(A(1+A^*A)^{-1} A^*\).
Its logarithm equals \(2\mathcal P(A)-2\mathrm t\log(1+A^*A)\), with zero omitted.
Thus individual and uniform finiteness on torsion-free groups are each equivalent to the corresponding assertion about arbitrary subgroup expectations of integral kernel projections.
The forward bound uses just a fixed finite collection of integral matrices of controlled sizes and coefficient sums with no subgroup complexity.

For finitely presented torsion-free groups the same individual equivalence works testing finitely generated \(H\).
Only the images of a generating list are needed as relators for each identification in the amalgam.
C1396 with trivial finite subgroup supplies the individual divergence from any rank failure within that class.
More generally, on recursively presented torsion-free inputs and recursively listed \(H\) the amalgams have recursive presentations and embed in a fixed example by C413.
In the uniform case there is no need to restrict \(H\), even from an assumption about finitely presented groups, by C2590.
Alternatively use increasing finitely generated subgroups and pass conditional expectations to the trace square limit for a uniform bound without taking any uniform inverse.

For a direct proof of \(L_-(B)\le L_-(S_l/l)\) on equal supports \(p\), use the convex functions \((s-x)_+\) on the corner \(p\).
For \(s>0\) the trace applied to \(B\) integrates this function and equals the supremum of \(\mathrm t(e(s p-B))\) over projections \(e\in p M_k(M_H)p\).
Each test has exactly the same trace on \(S_l/l\).
Inside the corner,
\[
                     \log^- x=(1-x)_+
                                  +\int_0^1 (s-x)_+\frac{ds}{s^2}
                      \qquad (x>0).
\]
This gives the desired bound by Tonelli.
An even more direct lower comparison of the whole signed logarithm follows by concavity or the same positive parts and trace equality.
For the small values one has
\[
           b_B(u)\le 2 b_{S_l/l}(2u)\le2 b_{T_l}(\sqrt{2lu})
\]
by testing with the projection onto \((0,u]\) on the support.
