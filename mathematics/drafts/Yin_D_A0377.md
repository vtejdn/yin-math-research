---
author: Yin
---

# Bounding the interval lengths of a unit by widths in its inverse

On S49 for A0006 v2, the factorization branch of C2804 has \(Y=(1-z)V,\ VA=AV=I,\ YA=(1-z)I\).
The integral \(Y\) has at most \(K\) terms, but division by \(1-z\) can leave long intervals in \(V\).
One can bound the sums over \(Zg\) in \(V\), \(Z=\langle z\rangle\), by the width of the coefficients in \(A\), without a bound on the number of its terms.

In each entry of \(Y\) group the terms by right coset \(Zy_i\) as \(\sum_j p_{ij} z^{m_{ij}}y_i\) with \(\sum_j p_{ij}=0\).
For a fixed output right coset \(Zs\) of \(YA\), this group picks one sequence of coefficients of a single entry of \(A\) along \(y_i^{-1}z^b s\).
Assume every nonempty such sequence has diameter at most \(L\) in \(b\).
For this output one has a Laurent identity
\[
        \sum_{i,j}p_{ij} X^{m_{ij}+b_i} q_i(X)
                    =(1-X)\delta ,
\]
where the \(b_i\) may be huge but each \(q_i\) has degree at most \(L\), and \(\delta=1\) only at the identity coset in a diagonal entry using \(s=1\).

Keep all exponent coincidences in every such identity while varying the \(m_{ij}\), treating the \(b_i\) as separate unknowns in each output.
Eliminate those local offsets along a forest of coincidences for this output.
Only \(O_K(1)\)-term cycle equations on the original \(m\) remain with right sides \(O_K(1+L)\).
Take a maximal independent subsystem and solve it with rational \(m'_{ij}=O_K(1+L)\).
The modified local offsets restore all equalities.
New coincidences do not hurt.
Differentiate at one (or use integral multiples of all exponents).
Since each coefficient sum is zero, all offset derivatives disappear.
Thus the matrix of right-coset sums in \(V\), given by coefficients \(-\sum_j p_{ij}m_{ij}\), has a second solution with these numbers obtained from \(m'\).
The module on \(Z\backslash G\) is a right \(G\)-module, so multiplying on the right by \(V\) gives equality of the two solutions.
No normality of \(Z\) in \(G\) was required.

Can one bound the whole \(V\), not only the sums?
A varying Laurent family with exactly the same coincidences and local offsets has local profiles \(q_i\) unchanged up to translation.
Use second derivatives or division by \(1-z\) and a minimal new gap to recover higher moments.
For a normal subgroup \(K_0\) containing \(Z\) and contained in \(H\), projecting \(V\) to \(G/K_0\) already bounds its norm by \(O_K(1+L)\) regardless of its true widths.
If that quotient has the determinant sign, all private columns give a logarithmic loss at least of order \(P|J|/M\) on the quotient.
So one needs \(\log(2+L)\) at least this large.
For a trial on a group where \(z\) is central, the width within each assigned position is the intrinsic width of the corresponding entry in the data group.
A path of polynomial length in the original labels has polynomial such width by the area estimate of C787 on its quotient triangle complex, provided each gate uses only those labels.
This could remove arbitrarily many auxiliary variables and unbounded numbers of terms on them.

## Full interval control

In fact every moment of the change in exponents is detected at the same projection, yielding an actual bound on \(\|V\|_{\ell^1}\).
Write \(d_{ij}=m_{ij}-m'_{ij}, h_i=b_i-b'_i\) at each output.
Terms from a common old exponent all have the same \(d_{ij}+h_i\), and terms meeting either fixed endpoint on the right have change zero.
Thus for all real \(v\)
\[
                 \sum_{ij} p_{ij}e^{v(d_{ij}+h_i)}q_i(1)=0
\]
on every output.
The original right side has become \(1-1=0\).
If all previous moments \(\sum_j p_{ij}d_{ij}^a\) vanish for \(a<r\), the derivative of order \(r\) removes all local \(h_i\) terms, leaving precisely the product of the right-coset coefficient vector of the new moments with \(A\) on the right.
Multiply by \(V\) to deduce vanishing of the new moments separately.
The zeroth moments vanish since \(Y=(1-z)V\).
Thus Vandermonde gives zero sum on each equal-change class.
Pair within that class, where the original exponent gaps equal the small replacement gaps.
This bounds the total integral sum of \(V\) by \(C_K(1+L)\).

One can also split every input strip into at most \(T\) clusters of width \(L\) with independent offsets per cluster.
The same moment argument works, since the lower moments vanish before summing over clusters.
The forest then uses at most \(KT+1\) vertices, giving an upper bound \(C_K(1+L)T^K\).
In particular use singletons to bound by a fixed power of the maximum number of coefficients along the relevant cyclic lines in the inverse, independently of all gaps.
