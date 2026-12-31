---
author: Yin
---

# Root costs for a rational proportion of restrictions

This is work on A0006 v2 along S49 and S110.
For an injective positive contraction \(X\) over \(H\) of size \(k\), use \(m\) freely independent group copies \(X_i\).
At every site put a list of \(m\) vectors in \(\mathbb C^k\) subject to the same numerical linear constraints of rank \(bm\).
Take the orthogonal projection onto the constraints with constant diagonal \(b\in(0,1)\), possible over the rationals for dyadic \(b\) using Walsh rows.
The quantity to minimize is \(\sum_i\langle X_i v_i,v_i\rangle\) with \(v_1(e)\) prescribed.

The incidence tree of sites and right cosets loses a branch at every nonroot site.
Given one incoming value, the other values cost \(\beta=b/(1-b)\) times its squared norm for any common positive matrix weight on the coordinates.
At a coset one pays the quadratic form of \(X\) and a penalty \(T\) on every coefficient off the incoming point.
The resulting matrix is
\[
      U(T)=\left([(X+T)^{-1}]_e\right)^{-1}-T.
\]
Start with \(U_0=[X]_e\) for the last coset with no children and iterate \(U_{n+1}=U(\beta U_n)\).
The limit \(U_b\) is positive definite since a small scalar \(sI\) has \(\beta U(sI)\ge sI\) by injectivity.
Scaling a minimizer gives strict subhomogeneity of \(U\), hence uniqueness and continuity.
The cost at the root is \(U_b/(1-b)\).
For \(b=1/m\) use the sum constraint, with \(v_i\) the differences of successive slots of C2765.
This replaces normalization by the whole input with the first coefficient at one group point.

Put \(T_b=\beta U_b\).
The identity \([(X+T_b)^{-1}]_e=bT_b^{-1}\) makes \(T_b\) stationary in \(b\log\det T-\mathrm t\log(X+T)\).
The increasing continuous path has bounded variation on interior compact intervals.
The stationary value therefore has derivative in the integrated sense given by \(\log\det T_b\).
Its limit at one is zero.
If its limit at zero is finite, then integrability forces \(b\log\det T_b\to0\), while a finite \(-\mathrm t\log X\) bounds the stationary value above near zero.
This yields
\[
      -\mathrm t\log X=\int_0^1-\log\det U_b\,db
\]
since the integral of \(\log\beta\) vanishes.
The root matrices increase with \(b\) and are bounded by \(I\) after multiplication by \(1-b\).
Thus the dyadic points \(b=1/m\) suffice within factors of two even when the integral diverges.

For an integral square \(A\), use \(X=A^*A/c^2+\pi_{\ker A}\).
Each \(U_b\) arises from two integral columns, using the residual in C2765 to remove the kernel mass.
In the determinant use \(k\) columns with invertible matrix of values at the root, divide the determinant of their output Gram by the squared determinant of that matrix and multiply by \((1-b)^k\).
This gives a decreasing sequence of rational upper estimates for \(\det U_b\) from witnesses without spectral projections.
For the scalar case compare C1694 and C1695.
The new part is the unsymmetrized matrix path and exact finite integer restrictions.
