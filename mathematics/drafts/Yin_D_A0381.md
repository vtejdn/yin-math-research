---
author: Yin
---

# DoS — Can stable changes of basis split the arithmetic loss among copies of one small matrix?

For the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), consider transferring the whole matrix up to changes of basis and auxiliary summands.
This would transfer the logarithm without prescribing a single trial column, the values of any gates or a way of addressing them.
The test below obstructs even unrelated embeddings of the same output in an arbitrary overgroup.
It uses the inverse modulo a prime on just one table.
The argument is exploratory and has not been independently reviewed.

## What such a splitting would give

Use the actual matrix \(X\) on \(H\) of [C2801](../claims/Yin_C_A2801_v1.md#statement), including any of its allowed weights, or the original matrix of [C1108](../claims/Yin_C_A1108_v1.md#statement).
Write \(n\) for the number of outer inputs, \(P\) for the scale and \(z=\zeta\).
In both cases \(-\infty<\mathcal P_H(X)\le-c nP\) for a constant \(c>0\) at sufficiently large scales, with the starting scale allowed to depend on the weight bound.
In C1108 put \(a_b=(-1)^b\binom{N-1}{b}\) on \(0\le b<s\).
For a square integral matrix \(Y\) of order \(k\) over a discrete group \(J_0\), test an identity in a group \(G\)
\[
 L_1\left(\bigoplus_{i=1}^{u}\alpha_i(X)\ \oplus I\right)L_2
       =\bigoplus_{j=1}^{v}\beta_j(Y)\ \oplus B,                       \tag{1}
\]
where \(u,v\ge1\), the \(\alpha_i:H\to G\) and \(\beta_j:J_0\to G\) are embeddings, \(L_1,L_2\) are invertible over \(\mathbb QG\), and \(B\) is invertible over \(\mathbb QG\).
Allow empty auxiliary blocks.
The augmentation nullity \(h\) of \(Y\) over \(\mathbb Q\) satisfies
\[
                         v h=u n.                                     \tag{2}
\]
Indeed [C1108 (13)](../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) has invertible scalar pivot and a Schur complement with the factor \(1-z\), also for [the new weights](../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division).
All changes in (1) and the auxiliary blocks remain invertible at augmentation.

Use left convolution, group trace summed on matrix diagonals, \(\mathcal P\) the logarithmic integral on positive singular values omitting the kernel, and \(b_T(t)\) their mass in \((0,t]\).
All blocks are injective in the regular representation, by (1) and injectivity of \(X\).
Embeddings preserve the singular measures by right coset decomposition.
By [determinant multiplication](../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero),
\[
 v\mathcal P(Y)
   =u\mathcal P(X)+\mathcal P(L_1)+\mathcal P(L_2)-\mathcal P(B).
\]
In particular, for elementary shears, permutations and signed translations on the two sides and \(B=I\), we would have \(\mathcal P(Y)\le-cPh\) by (2).
The same conclusion with a smaller constant holds when the net extra term is at most \(c u n P/2\).
Thus bounded \(k\) and bounded **total** absolute coefficient sum over torsion-free groups would disprove the uniform bound, also for one template by enumerating the finitely many signed entry patterns and using fresh letters for the group labels.
One can put a sequence into one torsion-free group by taking the restricted direct product.
Each individual logarithm in this construction is finite.

There is a separate estimate on the mass for C2801.
Put \(\Omega=\max(1,\|L_1\|)\max(1,\|L_2\|)\) in regular operator norm and \(t=\Omega 2^{-P/4}\).
Pull the small input spaces from [C2801 (1)](../claims/Yin_C_A2801_v1.md#statement) back by \(L_2\).
Their total dimension is preserved by invertibility and polar decomposition, and the output norm on the resulting space is at most \(t\) times the input norm.
The [spectral dimension comparison](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) gives
\[
                    v b_Y(t)+b_B(t)\ge un .
\]
For \(B=I\) and \(\log\Omega=o(P)\) the resulting positive mass of \(Y\) is at least \(h\) at depth \((\log 2)P/4-o(P)\).
With unrestricted norms the determinant comparison alone does not locate this mass.

## A restriction on the changes of basis

Take any table prime \(p\mid Q\) with \(p\nmid a_0\).
Write \(\mathcal O=\mathbb Z_{(p)}\) for rationals with denominator prime to \(p\).
If \(L_1,L_2,L_1^{-1},L_2^{-1}\) in (1) all have coefficients in \(\mathcal O\), then
\[
                  k\ge h\ge c' P^{10^{-6}-20\cdot 10^{-9}} .          \tag{3}
\]
This needs no norm or support bounds, no torsion condition on \(G\) and no commensurator assumption on \(z\) in \(G\).
It also applies after replacing \(X\) by its signed circuit linearization using one variable per gate.
The equations defining those variables have a unit triangular pivot and eliminating them by integral shears gives \(X\) and identity blocks, up to permutations and signs.

Consequently integral elementary changes cannot give bounded order in (1).
For rational changes and bounded order, the least common denominator of the coefficients of the four matrices \(L_i^{\pm1}\) must contain **every** prime of \(Q\) not dividing \(a_0\).
Its logarithm is at least \(\log Q-\log |a_0|\ge(\log 2-o(1))P\), since \(Q\) uses \(\lfloor P/\log_2 P\rfloor\) primes above \(P\) and \(\log|a_0|=O(s)=o(P)\).

## An invariant of the inverse

In the left regular affiliated algebra of a group \(K\), let \(W(K)=\mathcal W_{\mathcal O}(K)\) be the sums of translated fractions on free abelian subgroups with numerator coefficients in \(\mathcal O\) and primitive integral Laurent denominators, as in [C2797 (1)–(2)](../claims/Yin_C_A2797_v1.md#coefficients-and-intersections).
Use the bimodule
\[
                 E(K)=W(K)/(pW(K)+\mathcal O K)
\]
over \(\mathbb F_p K\).
Both translations preserve \(W(K)\), by conjugating the abelian subgroup for a translation on the right.
We only multiply classes by group ring elements.

Fix a scalar \(\eta\in p\mathcal O\).
For an injective square \(T\) with \(\eta T^{-1}\) entrywise in \(W(K)\), take the left \(\mathbb F_p K\)-module \(M(T)\) generated by the rows of its class in \(E(K)\).
Let \(d(T)\) be the \(\mathbb F_p\)-dimension of its coinvariants, the quotient by the span of \(g r-r\) for \(g\in K\) and \(r\in M(T)\).
It is bounded by the number of nonzero generating rows.
Direct sums add the dimensions.
Left multiplication of the inverse by a matrix invertible over \(\mathcal O K\) preserves the generated module and right multiplication gives a module isomorphism.
A block with finite rational inverse contributes zero whenever the scaled inverse belongs to \(W(K)\), by \(W(K)\cap\mathbb CK=\mathcal O K\) in C2797.

This dimension is unchanged on passing to an overgroup \(G\).
First, membership in \(W(G)\) descends to \(W(K)\) on the affiliated algebra of \(K\), by C2797 (2).
For distinct left cosets \(x_i K\) the subspaces \(x_i E(K)\) form a direct sum in \(E(G)\).
Indeed a relation lifts to \(\sum_i x_i w_i=F+p w\), with \(w_i\in W(K)\), \(F\in\mathcal O G\) and \(w\in W(G)\).
Split \(F\) among those cosets and finitely many additional ones.
Apply C2797 (1) to a presentation of \(w\) and this list of subgroup cosets to express \(w\) as a sum of translates of elements of \(W(K)\) on the same list.
The resulting zero sum separates on the distinct cosets, since the transfer assertion of C2797 (1) has no intersections between their constituent lattice cosets.
Thus each \(w_i\) already vanishes in \(E(K)\).
The enlarged row module is consequently a direct sum of translates of the original one, indexed by \(G/K\).
Its coinvariants identify each translate with the original copy and impose just the \(K\)-relations there.
Explicitly the inverse to inclusion on coinvariants sends \(\sum_i x_i r_i\) to \(\sum_i [r_i]\), unchanged by left translation because changing representatives introduces only \(K\)-multipliers.
The [calculation with finite kernel vectors in C2532](../claims/Yin_C_A2532_v1.md#the-same-eigenspace-three-times) is a precedent for taking coinvariants after extension of the group.
We use no conclusion of that [open version](../claims/Yin_C_A2532_v1.md#decision-separate-witnesses).

## Detecting one table

Write \(g\) for the table containing \(p\), \(m=\max_{b<s}v_p(a_b)\), and choose \(\eta=D_0 p^{m+1}\) with the actual clearing factor \(D_0\).
In the notation of [C1108 (10)–(13)](../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), \(X\) consists of \(JT\) copies of \(D_0 K\) with their assigned labels and \(n=JT n_0\).
In each copy the pivot is \(B_*=\bigoplus_l Q_l I_{m_l}\) and the Schur complement is \((1-z)D/Q\), where \(D\) has entries \(a_b\xi_{\rho,b',j}\) on the diagonal and \(\rho\in[R]\) indexes the blocks.
Block inversion gives the corresponding part of \(\eta X^{-1}\) as
\[
 p^{m+1}\begin{pmatrix} B_*^{-1}&0\\0&0\end{pmatrix}
 + A(1-z)^{-1},\qquad
 A=pQ\binom{-B_*^{-1}V}{I}
                (p^mD^{-1})\begin{pmatrix}-U B_*^{-1}&I\end{pmatrix}.
\]
Here \(z\) is central in \(H\).
The finite term has coefficients in \(\mathcal O\).
Since \(pQ\) has valuation two, \(p^mD^{-1}\) is integral at \(p\) and only \(Q_g\) contains \(p\), all entries of \(A\) belong to \(\mathcal O H\).
Modulo \(p\) its only possible nonzero block is
\[
                   A_{gg}=\frac{pQ}{Q_g^2} V_g(p^mD^{-1}) U_g .       \tag{4}
\]
Thus \(\eta X^{-1}\) belongs to \(W(H)\) entrywise and \(d(X)\le JT m_g\).

To see positivity, use representatives \(r\) of elements of \(M(X)\) formed from these rows by left \(\mathcal O H\)-linear combinations.
Then \(r(1-z)\) is finite over \(\mathcal O H\).
Its augmentation reduced modulo \(p\) defines a linear map on the coinvariants.
In fact, if a difference of two representatives equals \(p w+F\) with \(w\) over \(W(H)\) and \(F\) over \(\mathcal O H\), then \(w(1-z)\) is finite and hence over \(\mathcal O H\) by C2797 (2).
The contribution of \(F(1-z)\) augments to zero and the other contribution is divisible by \(p\).
Left group translations do not change augmentation.
On the original rows the values of this map are exactly the rows of the augmented \(A\) reduced modulo \(p\).

We check a nonzero entry of (4) using the main inner positions, unaffected by any extra positions for removed lines.
Choose \(b<s\) attaining \(m\), any \(b'\in[s]^d\), and a sheet \(j\).
Take the column at \((b,b',j)\) and the row at \((t,b',j)\) in the inner arrays.
By [C1108 (8)](../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) and [the sheet permutations](../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), after augmentation and reduction the column of \(U_g\) has one entry \((Q_g/p)w_p\) at \((\rho,b,b',j+p\rho)\) for each \(\rho\in[R]\) and vanishes elsewhere.
The row of \(V_g\) takes the value \(c_t f(t-b)\) at each of these positions.
Indeed the common sheet permutation gives the same shift and the grid in the other \(d\) coordinates selects \(b'\).
The resulting entry is
\[
             \frac{pQ}{Q_g^2}\frac{Q_g}{p}w_p\,
                     R\,\frac{p^m}{a_b}\,c_t f(t-b)\pmod p.            \tag{5}
\]
The first three factors combine to \((Q/Q_g)w_p\), a unit by [C1108 (3)](../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights).
Also \(0<R<p\) and \(p^m/a_b\) is a unit by the choice of \(b\).
For equal weights or the original C1108 weights, take \(t=b\), since the latter binomial coefficients are units at \(p>N\).

For the other weights of C2801, \(c_0=a_0\) is nonzero modulo \(p\).
By [C2801 (3)](../claims/Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment), the nonzero entries of \((c_t)_{0\le t<N}\) modulo \(p\) number at least \(M+1\), where \(M=2r_0-1\) and \(N=M+s\).
Otherwise the equations of degrees zero through one less than the support size form an invertible Vandermonde system since \(N<p\).
Choose a nonzero entry with \(t\ge2s\), possible since \(M+1>2s\).
Both binomials in \(f(t-b)=(-1)^{s-1}\binom{t-b-1}{s-1}\binom{t-b+s-1}{s-1}\) are units since \(N+s<p\) eventually.
Thus (5) is nonzero in all cases.

Under (1) with the specified \(p\)-integral changes, the scaled inverse on the right belongs to \(W(G)\) because the one on the left does.
The invariance and descent just proved give
\[
                   0<u d(X)=v d(Y)\le u JT m_g .
\]
As \(d(Y)\) is a positive integer, \(v\le u JT m_g\).
Together with (2) this gives \(h\ge n_0/m_g\).
The [width estimates of C2801](../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division) and [C1108 (2)](../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) give \(m_g=m_0+O(SP^9)\) and \(m_g/n_0=O(P^{20\cdot10^{-9}-10^{-6}})\).
This proves (3).

## Consequence for the search

The [augmentation obstruction in C2551](../claims/Yin_C_A2551_v1.md#an-obstruction-on-the-original-negative-examples) alone allows \(v\) comparable to \(un\).
The second dimension is positive but much smaller, which excludes that multiplicity even for different embeddings.
This does not require the short markings of [C2795](../claims/Yin_C_A2795_v1.md#uniform-estimates), the private positions of [C2804](../claims/Yin_C_A2804_v1.md#columns-with-private-positions) or the orbit bounds of [C2807](../claims/Yin_C_A2807_v1.md#statement).
Set aside (1) with changes invertible over \(\mathbb ZG\) even if the intermediate matrices are unrestricted.
A rational construction would have to account for the indicated denominators while preserving the net logarithmic gain.
Clearing the factor \(1/Q\) in every outer Schur coordinate by scaling costs \(un\log Q\), which consumes the leading loss.
Denominators by themselves do not imply this cost for general changes of basis.
The test does not treat an upper triangular output with couplings between copies, dissimilar output blocks or an argument comparing only logarithms.
It leaves both torsion-free questions open.

## Covering every table prime

The main agent can remove the condition \(p\nmid a_0\) by using the right module generated by the columns in both cases.
Involution transfers the induction and intersection argument.
If some \(a_b\) is a unit at \(p\), use the same scale \(D_0 p^{m+1}\) as above.
The Vandermonde argument starts because that \(c_b=a_b\) is nonzero and works even when \(a_0\) is not a unit.
The class is supported in the \(g\)-table columns, and the same augmentation entry proves positivity.

If all \(a_b\) are divisible by \(p\), then \(m\ge1\) and every \(c_t\) is divisible by \(p\) by linearity in the weights.
All coefficients of \(V_g\) are divisible by \(p\), including the correction rows.
Take \(\eta=D_0 p^m\) instead.
Now \(-B_*^{-1}V\) is integral at \(p\).
In the residue formula replace \(pQ\) by \(Q\).
Only the \(g\)-table columns can be nonzero modulo \(p\).
In the lower left block the coefficient is \(-(Q/Q_g)(p^mD^{-1})U_g\) in these columns.
At a grid position with maximal valuation the augmented entry is a unit by the same calculation with \(U_g\) alone.
Thus strict positivity and the upper bound by the width of one table hold at every prime.
Consequently the four common denominators together must see the whole square-free product \(Q\) at bounded order.
