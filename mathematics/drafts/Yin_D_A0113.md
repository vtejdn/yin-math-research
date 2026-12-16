---
author: Yin
---

# An exact matrix formula for compression by a free unitary

On 15 December 2026 UTC the main researcher for Yin proposed testing a height on a projection by compressing a free group letter and evaluated the one-dimensional case.
The delegated researcher derived the matrix formula below, including the regularization, and checked its use with a change of scalar coordinates.
The calculation concerns [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [S22](../strategies/Yin_S_A0022.md#heights-on-the-normal-subgroup).
It uses [C515, (4)](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).

Use the reviewed [free sum formula](../claims/Yin_C_A0691_v1.md#statement), [height estimates](../claims/Yin_C_A0692_v1.md#statement) and [free product criterion](../claims/Yin_C_A0693_v1.md#statement) for the corresponding assertions.
This working comparison retains the regularized proof for two different projections and its common notation with the height calculations.
The two-projection argument needs separate verification before use.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal finite trace \(\operatorname{tr}\) and unital finite-dimensional subalgebra \(\mathcal B\).
Let \(E:\mathcal M\to\mathcal B\) be the trace-preserving expectation.
Use \(\ell=\operatorname{tr}\log\) on positive invertible elements, and
\(\ell_P(G)=\operatorname{tr}_P\log(PGP|_P)\) on a projection \(P\), always with the original trace restricted to the corner.
Write \(n=\operatorname{tr}(I)\) and use \(\mathcal P\) for the logarithmic determinant with zero omitted.
A zero corner contributes zero.

Suppose \(P,P'\) are projections free over \(\mathcal B\), with the same \(\mathcal B\)-valued distribution.
Put \(T=I-P+P'\).
Then \(T\) is injective, of determinant class, and
\[
       \frac12\mathcal P(T)=a(P),\qquad
       a(P)=\sup_{G\in\mathcal B,\ G>0}
                       \left\{\ell_P(G)-\tfrac12\ell(I+G^2)\right\}. \tag{1}
\]
The supremum is over positive invertible \(G\).
In particular \(-n\log2/2\le a(P)\le0\).
When \(\mathcal B=M_n(\mathbb C)\) with its unnormalized trace and the distributions come from real group matrices, the supremum can be taken over real symmetric matrices.
More generally it suffices that complex conjugation on the scalar base extends to a conjugate-linear involutive \(*\)-automorphism fixing \(P\) and preserving the real trace on selfadjoint operators.

If \(P'=uPu^*\) for a unitary \(u\) under the stated assumptions, then
\[
                              \mathcal P(PuP)=a(P).                  \tag{2}
\]
Here the compression is injective on its initial corner \(P\).
For a scalar base \(\mathbb C I\), putting \(p=\operatorname{tr}(P)/n\) gives
\[
                     a(P)=\tfrac n2
                             \big(p\log p+(1-p)\log(1-p)\big)         \tag{3}
\]
with \(0\log0=0\).

## The regularized comparison

Use the positive real subordination equations of [C515](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
For \(s>0\), \(A_1=I-P,\ A_2=P'\), they give positive invertible \(H_1,H_2,C\) in the base with
\[
       C=H_1+H_2-sI,\qquad
       E((A_i+H_i)^{-1})=C^{-1},\qquad
       \ell(T+sI)=\ell(A_1+H_1)+\ell(A_2+H_2)-\ell(C).               \tag{4}
\]
The hypotheses on freeness hold for these two positive operators since the first is obtained from \(P\) in its own algebra.
We first check uniqueness among positive invertible solutions of the matrix equations in (4).

### Uniqueness in the positive cone

For \(A\ge0\) in \(\mathcal M\) and \(H>0\) in \(\mathcal B\), define
\[
           Q_A(H)=E((A+H)^{-1})^{-1}-H .
\]
Then
\[
             Q_A(H)=\min_{E(Y)=I}
                    E\big(Y^*AY+(Y-I)^*H(Y-I)\big),                 \tag{5}
\]
where \(Y\) ranges over \(\mathcal M\) and the minimum is in the positive operator order.
Indeed take \(Y_0=(A+H)^{-1}E((A+H)^{-1})^{-1}\).
It has \(E(Y_0)=I\) and \((A+H)Y_0\in\mathcal B\).
On substituting \(Y=Y_0+Z\) with \(E(Z)=0\), the cross terms vanish by bimodularity and the only increase is \(E(Z^*(A+H)Z)\).
At \(Y_0\) the expression equals \(Q_A(H)\).

Consequently \(Q_A\) is increasing and \(Q_A(\lambda H)\le\lambda Q_A(H)\) for \(\lambda\ge1\).
The equations in (4) are equivalent to \(H_{3-i}=sI+Q_{A_i}(H_i)\).
For two positive solutions \(H_i,K_i\), take the smallest \(\lambda\ge1\) such that \(H_i\le\lambda K_i\) for both indices.
If \(\lambda>1\), the equations give \(H_i\le\lambda K_i-(\lambda-1)sI\) for both indices, allowing a strictly smaller common factor.
Thus \(\lambda=1\).
Reversing the solutions gives equality.
The corresponding \(C\) is then fixed.

### A maximizer at positive regularization

Set
\[
  r=\sqrt{\frac{s}{s+2}}\in(0,1),\qquad
  D_r(G)=(I-rG)^2+(G-rI)^2 .
\]
On the compact interval \(rI\le G\le r^{-1}I\) in the finite-dimensional base, maximize
\[
                        \ell_P(G)-\tfrac12\ell(D_r(G)).               \tag{6}
\]
The two squares in the denominator never vanish simultaneously on the spectrum.
Write
\[
                       J=E\big[P(PGP|_P)^{-1}P\big].
\]
The inverse inside the expectation acts on the corner, then is extended by zero.
We have \(0\le J\le G^{-1}\), since conjugating the extended inverse by \(G^{1/2}\) gives the projection onto \(G^{1/2}P\) in range notation.
The derivative of (6) at \(G\) in direction \(L=L^*\) is
\[
        \operatorname{tr}\Big(\big[J-
             ((1+r^2)G-2rI)D_r(G)^{-1}\big]L\Big).
\]
This follows from the [trace derivative rule used in C515](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) and cyclicity, since \(D_r(G)\) commutes with \(G\).
On an eigenspace at \(r\), the scalar ratio subtracted is negative.
At \(r^{-1}\) it is \(1/(r^{-1}-r)>r\), while the compression of \(J\) there is at most \(rI\).
Thus the inward derivative on either nonzero endpoint projection is strictly positive.
Every maximizer is interior and satisfies
\[
                     J=((1+r^2)G-2rI)D_r(G)^{-1}.                    \tag{7}
\]
In the real version maximize over real symmetric matrices.
The expectation commutes with the given conjugation, by the defining trace pairings.
Thus \(J\) is real symmetric and these directions suffice for the same conclusion.

### Recovering the two matrices

Put \(A=I-rG,\ B=G-rI,\ D=D_r(G)\) and
\[
             H_1=rG A^{-1},\qquad H_2=r B^{-1},\qquad
             C=\frac{r}{1-r^2}D A^{-1} B^{-1}.
\]
All these base matrices are positive invertible and commute.
Expansion using \(s=2r^2/(1-r^2)\) gives \(C=H_1+H_2-sI\).
Although \(P\) need not commute with the base matrices, we have
\[
 \begin{split}
 E((I-P+H_1)^{-1})&=A+r^{-1}A J A,\\
 E((P'+H_2)^{-1})&=r^{-1}(B-B J B).
 \end{split}                                                         \tag{8}
\]
Indeed \(I-P+H_1=A^{-1}-P\) and \(P-PAP=rPGP\) on the corner.
Multiplying verifies the inverse \(A+r^{-1}AP(PGP|_P)^{-1}PA\).
For the second identity use \(H_2^{-1}=B/r\) and
\(P'+P'H_2^{-1}P'=P'GP'/r\) on the corner.
Direct multiplication gives the inverse
\(r^{-1}(B-BP'(P'GP'|_{P'})^{-1}P'B)\).
The two projections have the same expectation for the compressed inverse appearing here by their common distribution and polynomial approximation of the inverse on the positive spectral interval in the corner.
This proves (8).

Substitute (7).
With \(N=(1+r^2)G-2rI\), the equalities
\[
              rD+A N=(1-r^2)B,\qquad D-B N=(1-r^2)A
\]
show that both lines in (8) equal \(C^{-1}\).
Thus these matrices are the ones in (4) by (5).

For the logarithms use the same corner eliminations.
Factoring off \(A^{-1}\) by congruence in \(A^{-1}-P\) leaves \(I-A^{1/2}PA^{1/2}\).
Its logarithm is \(\ell_P(I-A)\) by the matching nonzero singular distributions for \(P A^{1/2}\) and its adjoint.
The second term in (4) uses the analogous positive update.
We obtain
\[
 \begin{split}
    \ell(I-P+H_1)&=-\ell(A)+\operatorname{tr}(P)\log r+\ell_P(G),\\
    \ell(P'+H_2)&=-\ell(B)+(n-\operatorname{tr}(P))\log r+\ell_P(G).
 \end{split}
\]
Here the base trace logarithms may also be computed by the same trace on the ambient algebra.
Subtracting \(\ell(C)\) gives
\[
 \ell(T+sI)=n\log(1-r^2)+
             \max_{rI\le G\le r^{-1}I}
                 \{2\ell_P(G)-\ell(D_r(G))\}.                       \tag{9}
\]

### The limit and the compression

For every positive \(G\),
\[
       (1-r)^2(I+G^2)\ \le\ D_r(G)\ \le\ (1+r)^2(I+G^2)
\]
by \(2G\le I+G^2\).
The change of the logarithm in (9) on replacing \(D_r(G)\) by \(I+G^2\) is therefore uniformly \(o(1)\) as \(r\downarrow0\).
The increasing intervals in (9) exhaust the positive invertible cone.
The candidate \(G=I\) gives the finite lower bound in (1), and the left side in (9) has a common upper bound by boundedness of \(T\).
Thus its limit is finite.
By spectral integration this precludes a kernel of positive trace and proves (1), including determinant class.
Since \(\operatorname{tr}T=n\), the upper bound \(a(P)\le0\) follows from \(\log x\le x-1\).
Formula (3) follows by maximizing \(p\log g-\tfrac12\log(1+g^2)\) at \(g^2=p/(1-p)\), or using the corresponding limit at the endpoints.

When \(P'=uPu^*\), put \(L=(I-P)+uP\).
Then \(LL^*=T\).
The operator \(L\) is an isomorphism on affiliated columns, since it has full rank in a finite algebra.
Relative to the orthogonal sum \(I-P,P\), it is upper triangular with diagonal \(I-P,PuP\).
The bottom block therefore has full rank on \(P\).
Its inverse occurs as the bottom diagonal block of \(L^{-1}\), so it has integrable positive logarithm there by the [corner calculation in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Indeed the inverse of \(L\) has integrable positive logarithm by (1), and taking a corner preserves membership in that ring.
Thus triangular additivity as in [C675](../claims/Yin_C_A0675_v1.md#maps-between-subspaces) gives
\(\mathcal P(PuP)=\mathcal P(L)=\tfrac12\mathcal P(T)\).

## Two properties of the variational formula

The definition of \(a(P)\) by the supremum makes sense for any projection with a finite-dimensional base, without a second free copy.
We use two facts for such projections.
We give details since passage from the regularized equations to a maximization at zero requires control of the boundary.

### Uniform restriction and small mixtures

Put \(f_P(G)=\ell_P(G)-\tfrac12\ell(I+G^2)\).
The Schur complement identity for the two corners of \(G\) gives
\[
                        f_P(G)=f_{I-P}(G^{-1}).
\]
Replacing eigenvalues below \(\delta\) by \(\delta\) cannot lower \(\ell_P(G)\) and increases the logarithmic penalty by at most \(n\log(1+\delta^2)/2\).
Use the complement identity to treat eigenvalues above \(\delta^{-1}\).
For \(0<\delta<1\) this gives
\[
       0\le a(P)-\max_{\delta I\le G\le\delta^{-1}I}f_P(G)
                                    \le n\log(1+\delta^2).            \tag{10}
\]
Finiteness also follows directly, since \(G\le\max(I,G)\) by spectral calculus, and for this latter matrix the logarithm on the compression is at most its full trace logarithm by a Schur complement at least the identity on the other block.
The scalar inequality \(\log\max(1,x)\le\tfrac12\log(1+x^2)\) gives \(a(P)\le0\).

A mixture of two projections means their direct sum with a convex combination of the two traces, using the same scalar base embedded diagonally.
At a fixed \(G\) the function \(f\) is affine under this operation.
On the restricted interval in (10), \(|\ell_P(G)|\le n|\log\delta|\).
If the second summand has weight \(\varepsilon\), the difference from \(a(P)\) is therefore at most
\[
                  2n\varepsilon|\log\delta|+2n\log(1+\delta^2).
                                                                         \tag{11}
\]
In particular it tends to zero uniformly in both projections, by first fixing a small \(\delta\) and then taking \(\varepsilon\) small.

### A critical point at zero regularization is a maximizer

If a positive invertible \(G\) in the base satisfies
\[
               E[P(PGP|_P)^{-1}P]=G(I+G^2)^{-1},                    \tag{12}
\]
then \(f_P(G)=a(P)\).
For \(r>0\) sufficiently small we can retain this same \(G\) as a critical point of (6) after a small mixture of the distribution of \(P\).
Indeed the required value of \(G^{1/2}JG^{1/2}\) in (7) is
\[
               M_r=G\big((1+r^2)G-2rI\big)D_r(G)^{-1}.
\]
It converges in norm to \(M_0=G^2(I+G^2)^{-1}\), strictly between zero and the identity.
Take \(\eta_r\downarrow0\) in the sense of a positive parameter tending to zero, with \(\|M_r-M_0\|/\eta_r\to0\), for example \(\eta_r=\sqrt r\) since \(G\) is fixed.
Then
\(M_0+(M_r-M_0)/\eta_r\) is a positive contraction commuting with \(G\).
It is a convex combination of projections commuting with \(G\), by taking the spectral level sets in the finite-dimensional base.
For any of those projections \(Q\), the value of \(G^{1/2}Q(QGQ|_Q)^{-1}QG^{1/2}\) equals \(Q\).
Thus the mixture with weight \(1-\eta_r\) on \(P\) and the remaining weight on those projections gives exactly (7).

For every distribution the maximizer in (6) is interior and any interior solution of (7) agrees with it.
Indeed both give solutions of the positive equations by (8), using \(A_1=I-P\) and \(A_2=P\) in the same algebra for this uniqueness comparison.
The proof of (5) requires no freeness.
The first matrix \(H_1=rG(I-rG)^{-1}\) determines \(G\) uniquely.
Consequently \(G\) maximizes (6) for the perturbed distribution.
Compare its value with any fixed positive invertible trial and let \(r\downarrow0\).
The mixture values at both fixed arguments converge to the unperturbed ones.
This proves (12) is sufficient for the maximum.

## A comparison for two different projections

Use the scalar matrix base \(M_n(\mathbb C)\) in matrix algebras over two group factors of a free product.
Let \(P_i\) be projections in those two factor algebras and suppose
\[
      d(P_1)+d(P_2)=n,\qquad P_1\wedge P_2=0,
                      \qquad d(P)=\operatorname{tr}P .
\]
Write \(T=(I-P_1)+(I-P_2)\).
For a positive definite base matrix \(B\), denote by \(P[B]\) the projection onto \(B^{1/2}\operatorname{im}P\), and set
\[
       a_P(B)=\ell_P(B)+a(P[B]).
\]
Then
\[
            \mathcal P(T)\ \ge\
                  \inf_{B>0}\{a_{P_1}(B)+a_{P_2}(B)-\log\det B\}.    \tag{13}
\]
In the real group case one may use real positive definite \(B\).
The infimum may be \(-\infty\).
In particular no separate choices of the two scalar metrics on the right are needed.
Their common metric still varies, and taking only \(B=I\) in this lower bound is not justified.

### Strict inequalities for proper scalar subspaces

First suppose that
\[
       \delta(W)=d(P_1\wedge W)+d(P_2\wedge W)-d(W)<0
                           \quad(0<W<I,\ W\text{ a base projection})
\]
and, in the distribution of each \(P_i\), both \(0\) and \(I\) occur as direct summands of positive trace weight.
These conditions will be arranged by a perturbation.

Use the subordination matrices of (4), now with \(A_i=I-P_i\).
Denote their dependence on \(s\) by \(C_s,H_{i,s}\).
The family \(C_s/\|C_s\|\) is bounded away from singularity for \(0<s\le1\).
Here is the detail.
For positive definite \(D\) put
\[
                L(D)=\ell_{P_1}(D)+\ell_{P_2}(D)-\log\det D .
\]
This is unchanged by multiplying \(D\) by a positive scalar because the two traces sum to \(n\).
The [tangent and Schur estimates after (4) in C515](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) give
\(\ell(T+sI)\ge L(C_s)-n\), since the two complementary projections have omitted-zero logarithm zero.
The left side is bounded above.
For a positive semidefinite base direction \(D_0\) of norm one with minimum eigenvalue zero, the [directional computation of C515, (8)](../claims/Yin_C_A0515_v1.md#the-lower-bound-when-all-defects-are-nonpositive) shows that \(L(e^{-tD_0})\) is convex in \(t\), vanishes at zero and has strictly positive limiting derivative.
In fact that limit is the sum of \(-\delta(W_j)\) times the successive positive eigenvalue gaps, with \(W_j\) the corresponding upper spectral projections of \(D_0\).
They are all nonzero and proper.
For each direction choose a positive time at which the value is positive.
By continuity it stays bounded below by a positive constant on a neighborhood at that time.
Convexity then gives a positive linear lower bound for all larger times on this neighborhood.
Finitely many such neighborhoods cover the direction set, so the divergence is uniform.
Every norm-one positive matrix other than the identity has the form \(e^{-tD_0}\) here with \(t\) the negative logarithm of its minimum eigenvalue.
This proves the assertion, including dimension one where only the identity occurs after normalization.

We next show \(\|C_s\|\to0\) as \(s\downarrow0\).
For a fixed lower bound \(\eta>0\) on the weights of the two indicated summands, we have
\[
 \begin{split}
   C_s^{-1}&=E((I-P_i+H_{i,s})^{-1})\ \ge\ \eta H_{i,s}^{-1},\\
   \operatorname{Tr}(H_{i,s}C_s^{-1})
       &\ge d(P_i)+\eta\operatorname{Tr}\big(H_{i,s}(I+H_{i,s})^{-1}\big).
 \end{split}
\]
The first uses the summand \(P_i=I\).
For the second, the inverse dominates the extended inverse of the compression of \(H_{i,s}\) to \(P_i\), by the same projection calculation as above.
After pairing with \(H_{i,s}\) this gives \(d(P_i)\), with the displayed additional term on \(P_i=0\).
Summing over \(i\) gives an upper bound \(s\operatorname{Tr}C_s^{-1}\) on the two additional terms.
This tends to zero by the assumed zero kernel of \(T\), since \(C_s^{-1}=E((T+sI)^{-1})\).
Thus both \(H_{i,s}\) tend to zero and so does \(C_s\) by (4).

Take \(t_s=\|C_s\|\).
Then \(\eta C_s\le H_{i,s}\le C_s\), and \(s/t_s\to0\) since \(s\operatorname{Tr}C_s^{-1}\to0\).
Along a sequence decreasing to zero let
\[
          H_{i,s}/t_s\to H_i>0,\qquad C_s/t_s\to C=H_1+H_2>0,
\]
using finite-dimensional compactness and the conditioning just proved.
The equations and logarithms in (4) give
\[
 \begin{split}
    E[P_i(P_iH_iP_i|_{P_i})^{-1}P_i]&=C^{-1},\\
    \mathcal P(T)&=\ell_{P_1}(H_1)+\ell_{P_2}(H_2)-\log\det C.         \tag{14}
 \end{split}
\]
Indeed in \(I-P_i+H_{i,s}\) pivot first on \(I-P_i\), where the diagonal tends to the identity.
The off-diagonal entries are \(O(t_s)\), so the Schur complement on \(P_i\) divided by \(t_s\) tends in norm to the positive compression of \(H_i\).
The inverse multiplied by \(t_s\) tends in norm to the extended inverse of that compression by the same elimination.
In the logarithm each corner \(P_i\) contributes \(d(P_i)\log t_s\) in addition to the limiting logarithm.
Those terms sum to \(n\log t_s\) and cancel the scalar determinant term.
This proves (14) and finiteness of the logarithm.

### One positive metric for both projections

Put
\[
  B=H_1^{1/2}(H_1^{-1/2}H_2H_1^{-1/2})^{1/2}H_1^{1/2},\qquad
  G_i=B^{-1/2}H_iB^{-1/2}.
\]
Then \(BH_1^{-1}B=H_2\), so \(G_2=G_1^{-1}\).
For \(Q_i=P_i[B]\), change coordinates on the range using \(B^{1/2}\).
This gives
\[
 \begin{split}
       \ell_{P_i}(H_i)&=\ell_{P_i}(B)+\ell_{Q_i}(G_i),\\
       E[Q_i(Q_iG_iQ_i|_{Q_i})^{-1}Q_i]
                &=B^{1/2} C^{-1} B^{1/2}=(G_i+G_i^{-1})^{-1}.
 \end{split}
\]
The first identity is the Gram determinant product rule for the isomorphism \(B^{1/2}:P_i\to Q_i\), using range notation.
For the second, conjugate the inverse on \(P_i\) in (14) by \(B^{1/2}\).
This gives the extended inverse on \(Q_i\), as is checked by multiplying its compression with the form induced by \(G_i\), and expectation is bimodular.
The second identity is exactly the critical equation in (12).
Finally
\[
       \log\det C=\log\det B+
              \tfrac12\sum_i\log\det(I+G_i^2)
\]
by \(G_2=G_1^{-1}\).
Thus for this particular \(B\),
\[
                 \mathcal P(T)=a_{P_1}(B)+a_{P_2}(B)-\log\det B .
\]
This proves (13) under the two extra assumptions.

### Removing both extra assumptions

Choose finitely many real scalar rank-one projections whose common commutant in the base consists of scalars.
For example use the coordinate lines and the lines spanned by sums of two distinct coordinate vectors.
A commuting matrix is first diagonal and then has all entries on its diagonal equal.
Take a probability list \(R\) of those projections and their complements in pairs with equal weights, also including zero and the identity with equal positive weights.
Use positive rational weights summing to one.
The mean is \(I/2\).
For every proper nonzero base projection \(W\),
\[
                  2\,\mathbb E_R d(R\wedge W)<d(W).
\]
Indeed the intersections with the ranges of a projection and its complement are orthogonal inside \(W\).
They exhaust \(W\) exactly when \(W\) commutes with the projection.
At least one pair gives strict inequality.
This applies to complex base projections too.

For rational \(\varepsilon\in(0,1)\) replace each \(P_i\) by the mixture \(P_i^\varepsilon\) with weight \(1-\varepsilon\) on \(P_i\) and weight \(\varepsilon\) on this same list.
These two projections can still be taken in separate group factors.
Adjoin a finite cyclic direct factor to each original group and use its character projections, all of equal normalized trace, to form the prescribed direct sums with rational weights.
Choose the same allocation on conjugate character pairs in the real case.
For instance one can use twice a common denominator for the cyclic order, assign both real characters to the same block of positive weight and partition the remaining conjugate pairs.
Take the free product of the two enlarged groups.
The scalar matrix algebras are free over the matrix base by expansion of alternating centered products.

The total dimension remains \(n\).
For the original pair \(\delta(W)\le0\) because the intersections with \(W\) have zero meet.
The mixture therefore has strictly negative defect on all proper nonzero base projections.
It has zero common kernel by [C515, (2)](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
All extra assumptions now hold.

For every \(B>0\), \(\mathbb E_R\ell_R(B)\ge\tfrac12\log\det B\).
For each complementary pair the sum of the two compressed logarithms dominates the full logarithm by the Schur complement inequality.
Moreover \(P_i^\varepsilon[B]\) is the corresponding mixture of \(P_i[B]\) and the projections \(R[B]\), since the metric change is the same on each summand.
By (11) and the uniform bounds on \(a\),
\[
 \sum_i a_{P_i^\varepsilon}(B)-\log\det B
       \ge (1-\varepsilon)
              \left(\sum_i a_{P_i}(B)-\log\det B\right)-o(1).
\]
The error tends to zero uniformly in \(B\).
If the infimum in (13) is finite, take infima in this estimate and apply the proved strict case.
If it is \(-\infty\) the assertion is automatic.

As \(\varepsilon\downarrow0\), the scalar spectral measures of the sums of complementary projections converge weakly on \([0,2]\) to that for \(T\).
Indeed all mixed moments follow from the individual matrix-valued moments by expanding products into centered and expectation parts and inducting on the word length, using freeness.
The individual moments converge by the direct sum construction.
Polynomial approximation gives weak convergence.
The upper semicontinuity of the omitted-zero logarithm in [C641, (a)](../claims/Yin_C_A0641_v1.md#singular-limits) proves (13).
In the real case all subordination matrices in (4) are real by the defining expectations and the equality \(H_{3-i}-sI=E(A_i(T+sI)^{-1})C_s\) from C515.
The selected positive metrics in the argument are then real as well.

## Height consequences

Suppose now that \(G\) is a discrete group satisfying \(D(G*\mathbb Z)\), and let \(h\) be the restriction of any height on \(G*\mathbb Z\) given by [C676, condition 2](../claims/Yin_C_A0676_v1.md#statement).
For any subspace with projection \(P\) over the actual rational regular closure for \(G\), use the same letter for the subspace.
Then
\[
                            2h(P)\ge -a(P).                           \tag{15}
\]
Indeed let \(u\) be the adjoined free letter acting identically on the scalar matrix coordinates.
The subgroups \(G\) and \(uGu^*\) generate their free product by reduced words.
Thus the two matrix algebras are free over the matrix base with entrywise trace by expanding alternating centered products in entries.
The projections \(P\) and \(uPu^*\) have the same base-valued distribution since \(u\) commutes with the base.
Apply the integral map
\[
                       P\oplus P^\perp\longrightarrow H^n,\qquad
                                    (x,y)\mapsto u x+y
\]
where \(H=\ell^2(G*\mathbb Z)\) and the projections are understood on the larger group.
Under the orthogonal identification of the source with the full space this is the operator \(L\) in the proof of (2).
It has zero kernel, full closed image and logarithm \(a(P)\).
The height inequality for this map proves (15).

For a scalar projection of trace \(t\), (3) gives
\[
             h(P)\ge H(t)/4,\qquad
             H(t)=-t\log t-(1-t)\log(1-t),\qquad 0\log0=0.            \tag{16}
\]
Here a scalar projection means a projection in one group coordinate, which may be noncentral.
We will use this convention only for (16).
For larger matrices we call ordinary real or complex matrices acting on the coordinate indices base matrices.

### A bound from all diagonal traces

In any number of coordinates write \(p_j=\tau(P_{jj})\), where \(\tau\) is the group trace.
Then
\[
                           2h(P)\ge\tfrac12\sum_j H(p_j).             \tag{17}
\]
Use any ordering of the \(n\) coordinates.
Let \(S\) denote the previously tested coordinates and set
\(W_S=P\cap\ker\pi_S\), with \(\pi_S\) projection onto the coordinates of \(S\).
For a new coordinate \(j\) put \(r_j=d(\pi_j W_S)\), with \(d\) denoting trace dimension.
The integral map \(\pi_j|_{W_S}\) has kernel \(W_{S\cup\{j\}}\).
The trace of its output Gram matrix is at most \(p_j\), since \(W_S\subseteq P\).
By concavity on the positive spectrum and (16),
\[
             2h(P)\ge\sum_j\big(\tfrac12 H(r_j)+r_j\log(r_j/p_j)\big).
\]
Indeed use the height inequality at each projection, double it, then telescope the kernel heights.
A zero rank contributes zero even if \(p_j=0\).
For \(P^\perp\) in the reversed order the corresponding numbers are \(1-r_j\), since
\[
                 d(\pi_{S^c}P^\perp)=|S^c|-d(P)+d(\pi_S P).
\]
This follows from the dimension formula on the complementary coordinates.
Subtract consecutive such expressions.
Averaging the two inequalities and using \(h(P)=h(P^\perp)\) gives
\[
              2h(P)\ge-\tfrac12\sum_j
                            \big(r_j\log p_j+(1-r_j)\log(1-p_j)\big).
                                                                         \tag{18}
\]
At \(p_j=0,1\) the rank increment equals \(p_j\) and the contribution is zero.

The vector \((p_j)_j\) belongs to the convex hull of these rank vectors as the order varies.
For every subset \(S\), the trace \(\sum_{j\in S}p_j\) is at most \(d(\pi_S P)\) by the positive contraction bound on the compressed projection.
The totals over all coordinates agree.
For arbitrary real coefficients put them in decreasing order.
In that order the prefix sums of the \(r_j\)'s equal the successive values of \(d(\pi_S P)\), while the prefix sums of the \(p_j\)'s are at most those values.
Thus the weighted sum for this rank vector is at least the one for the trace vector by summation by parts.
This implies membership by finite-dimensional separation, or by testing the difference from a closest point of the compact convex hull.
Averaging (18) accordingly proves (17).
In particular \(4h(P)\ge H(d(P))\) when \(d(P)\le1\), by concavity applied to the \(p_j\)'s with this fixed total.

### Congruences and the metric in (13)

For a real positive definite base matrix \(B\), keep the notation \(P[B]\) and \(a_P(B)\) above.
Every integral unimodular \(D\) gives
\[
                    2h(P)+a_P(D^*D)\ge0.                            \tag{19}
\]
Apply the height inequality in both directions to \(P\to DP\), using the integral inverse.
This gives \(2h(DP)=2h(P)+\ell_P(D^*D)\).
The polar factor of \(D\) is an orthogonal base matrix, so \(a(DP)=a(P[D^*D])\) by changing variables in (1).
Now apply (15) to \(DP\).
No invariance of \(h\) under arbitrary real orthogonal matrices is used.

The following more flexible bound uses a full rational flag.
Choose a basis \(b_1,\ldots,b_n\) of the integer lattice \(\mathbb Z^n\) and write \(V_j\) for the amplified span of the first \(j\) basis vectors, with \(V_0=0\).
Set
\[
    r_j=d(P\cap V_j)-d(P\cap V_{j-1}),\qquad
    c_j(B)=\frac{\det[(b_l^* B b_m)_{l,m\le j}]}
                  {\det[(b_l^* B b_m)_{l,m<j}]} .
\]
The empty determinant is one.
Then
\[
                       2h(P)+a_P(B)\ \ge\ \sum_j r_j\log c_j(B).    \tag{20}
\]
To prove this choose the ordinary orthonormal basis \(e_j\) obtained by Gram–Schmidt on \(B^{1/2}b_j\) in the given order.
For arbitrary \(g_j>0\) take the base matrix \(G\) diagonal in this basis with entries \(g_j\).
The identity
\[
              \ell_P(B)+\ell_{P[B]}(G)
                              =\ell_P(B^{1/2}G B^{1/2})
\]
is the Gram product identity used after (14).
Under the metric \(D=B^{1/2}G B^{1/2}\), the squared distances of \(b_j\) from \(V_{j-1}\) are \(g_j c_j(B)\).
Indeed after applying \(B^{1/2}\), the first \(j-1\) coordinates span \(e_1,\ldots,e_{j-1}\), and scaling by \(G^{1/2}\) leaves that subspace fixed.

On \(P\cap V_j\), project to the coefficient of \(b_j\) in the integral basis, using the \(j\)-th row of the inverse basis matrix.
This is integral and has kernel \(P\cap V_{j-1}\).
From the \(D\)-metric to the one-coordinate metric \(g_j c_j(B)\) it is contractive, by the distance just computed.
Apply the [weighted form of the height inequality](../claims/Yin_C_A0730_v1.md#changing-the-inner-product) with this source and target.
Telescoping from \(j=n\) down to one and using (16) gives
\[
          2h(P)+\ell_P(D)
            \ge \sum_j\big(\tfrac12 H(r_j)+r_j\log(g_j c_j(B))\big).
\]
Subtract \(\tfrac12\sum_j\log(1+g_j^2)\).
Take the supremum in the independent \(g_j\)'s using (3).
The entropy terms cancel exactly, proving (20).

### Sufficient conditions for a pair of rows

Let \(X_i\) be integral rectangular rows over the two groups \(G_i\), with \(n\) common input coordinates.
Assume \(D(G_i*\mathbb Z)\) separately and put \(P_i=\ker X_i\).
Suppose \(d(P_1)+d(P_2)=n\) and \(P_1\wedge P_2=0\) on their free product.
Then (13) gives
\[
 \mathcal P(X_1^*X_1+X_2^*X_2)
        \ \ge\ \inf_{B>0}
           \left\{\sum_i \big(2h_i(P_i)+a_{P_i}(B)\big)
                                      -\log\det B\right\}.            \tag{21}
\]
The two heights can be chosen independently as restrictions from the indicated free extensions.
Indeed the column with components \(I-P_i\) has trivial kernel and its image fills the direct sum of the two complementary ranges, by the dimension hypothesis.
Following it by the direct sum of the restrictions of \(X_i\) gives the stacked matrix.
Thus the doubled logarithm of the stacked matrix is
\(\mathcal P((I-P_1)+(I-P_2))+2\sum_i\mathcal P(X_i)\)
by determinant multiplicativity on the supports.
For the extended-value case one can obtain the lower bound first when the right side is finite, since (13) then forces determinant class and the product rule applies as in [C675](../claims/Yin_C_A0675_v1.md#maps-between-subspaces).
If the right side is \(-\infty\), (21) is automatic.
The full-domain height inequalities give \(\mathcal P(X_i)\ge h_i(P_i)\), as required.

For every fixed \(B\) and every common integer basis, the expression inside braces in (21) is bounded below by
\[
                         \sum_j(r_{1j}+r_{2j}-1)\log c_j(B).         \tag{22}
\]
Here \(r_{ij}\) are the flag increments in (20).
In particular the bound is nonnegative if the successive pivots \(c_j(B)\) are nondecreasing.
Indeed the prefix sums of \(r_{1j}+r_{2j}-1\) are nonpositive by the disjointness of the two intersections inside every \(V_j\), and the final sum is zero.
Use summation by parts.
If one common complete rational flag has
\[
                   d(P_1\cap V_j)+d(P_2\cap V_j)=j
                                    \quad(1\le j\le n),
\]
choose an integer basis adapted to it by successively extending bases of the nested primitive lattices.
Then (22) vanishes for every \(B\) in this same basis, so (21) proves nonnegativity in this case.
The argument includes \(n=1\) under the stated dimension equality.

The choice of a nondecreasing basis for an arbitrary real positive definite matrix cannot be assumed.
For instance
\[
                    B=\frac{2}{\sqrt3}
                           \begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}
\]
has determinant one and takes value at least \(2/\sqrt3>1\) on each nonzero integer vector, since \(x^2+xy+y^2\) is a positive integer there.
Thus its first pivot exceeds one and the second is smaller than one in every unimodular basis.
This is an obstacle to using the sign of (22) alone, not an example of a negative logarithm.

## A shorter comparison for arbitrary positive summands

The following argument was obtained after the projection calculation.
It gives (13) directly, and also a formula with no dimension restriction and no perturbation of distributions.
It only uses the positive equations (4) and the minimum (5) from the earlier argument.

For \(Z\ge0\) in the ambient finite algebra set
\[
  f_Z(G)=\ell(Z+G)-\tfrac12\ell(I+G^2),\qquad
  m(Z)=\sup_{G\in\mathcal B,\ G>0} f_Z(G),
\]
and for \(A\ge0,\ B>0\) with \(B\) in the base define
\[
 \begin{split}
 \Psi_A(B)
   &=\sup_{G\in\mathcal B,\ G>0}
          \left\{\ell(A+B^{1/2}G B^{1/2})-\tfrac12\ell(I+G^2)\right\}\\
   &=\ell(B)+m(B^{-1/2} A B^{-1/2}).
 \end{split}                                                          \tag{23}
\]
The suprema are finite, since comparison with \(\|Z\|I\) gives the upper bound \(n\log(1+\|Z\|^2)/2\) by the scalar inequality for \((\|Z\|+x)/\sqrt{1+x^2}\).
Taking \(G\) a scalar tending to infinity shows \(m(Z)\ge0\).
The functions are increasing in the positive summand.

### The unique maximizer for invertible \(Z\)

Suppose \(cI\le Z\le dI\) with \(c>0\).
There is a unique maximizing \(G>0\), characterized by
\[
        E((Z+G)^{-1})=(G+G^{-1})^{-1},
                 \qquad\text{equivalently}\qquad Q_Z(G)=G^{-1}.      \tag{24}
\]
Indeed maximize on any compact interval \(\delta I\le G\le LI\) with \(0<\delta<1/d,\ L>1/c\).
The derivative in direction \(V=V^*\) is the trace pairing with
\(E((Z+G)^{-1})-G(I+G^2)^{-1}\).
On the bottom endpoint eigenspace the first term is at least \((d+\delta)^{-1}\), strictly larger than \(\delta/(1+\delta^2)\).
On the top endpoint it is at most \((c+L)^{-1}\), strictly smaller than \(L/(1+L^2)\).
Thus every maximizer is interior and satisfies (24).

For \(\lambda\ge1\) formula (5) gives
\[
                       Q_Z(\lambda K)
                 \le\lambda Q_Z(K)-(\lambda-1)cI .
\]
In fact evaluate at the minimizing \(Y\) for \(K\) and use
\(E(Y^* ZY)\ge c E(Y^*Y)\ge cI\) since \(E(Y)=I\).
For two solutions \(G,K\), take the smallest \(\lambda\ge1\) with
\(G\le\lambda K\) and \(K\le\lambda G\).
Then
\[
             G^{-1}=Q_Z(G)\le Q_Z(\lambda K)
                       \le\lambda K^{-1}-(\lambda-1)cI
\]
and the reverse comparison holds on exchanging \(G,K\).
For \(\lambda>1\) the two factors on the inverse comparisons could be strictly reduced by boundedness of the inverses.
Inverting would improve the original common factor.
Thus \(\lambda=1\), proving uniqueness.
All the compact intervals used above must therefore have the same maximum, and they exhaust the cone.
In the real case the maximizer is real by uniqueness.

### The common metric for a free sum

For arbitrary bounded positive \(A_1,A_2\) free over \(\mathcal B\), let \(T=A_1+A_2\).
Use \(s>0\) and the matrices of (4).
Set
\[
      t=s/2,\qquad A_i'=A_i+tI,\qquad L_i=H_i-tI,\qquad
      B=L_1^{1/2}(L_1^{-1/2}L_2L_1^{-1/2})^{1/2}L_1^{1/2}.
\]
The order \(H_i\ge sI\) from C515 gives \(L_i\ge tI\).
Thus \(B>0\), and \(G_i=B^{-1/2}L_i B^{-1/2}\) satisfy \(G_2=G_1^{-1}\).
Also \(L_1+L_2=C\).
It follows from (4) that
\[
 \begin{split}
 E\big((B^{-1/2}A_i'B^{-1/2}+G_i)^{-1}\big)
       &=B^{1/2} C^{-1} B^{1/2}\\
       &=(G_i+G_i^{-1})^{-1}.
 \end{split}
\]
Thus \(G_i\) is the maximizer in (23) for \(A_i'\) by (24).
Since
\(\ell(C)=\ell(B)+\tfrac12\sum_i\ell(I+G_i^2)\), equation (4) gives
\[
              \ell(T+sI)=\Psi_{A_1'}(B)+\Psi_{A_2'}(B)-\ell(B).
                                                                         \tag{25}
\]
In particular
\[
        \ell(T+sI)\ge
          \inf_{D>0}\{\Psi_{A_1'}(D)+\Psi_{A_2'}(D)-\ell(D)\}.         \tag{26}
\]
Here the infimum is over the base, and in the real case the matrices can all be taken real.
If \(T\) is injective, monotonicity in \(A_i'\) allows one to replace them by \(A_i\) on the right, and then let \(s\) decrease to zero on the left.
If \(T\) has kernel one must keep the correction \(\operatorname{tr}(\pi_{\ker T})\log s\) on the left and account for it on the right.
Equation (25) is an identity at the stated metric, without a claim that the infimum in (26) is attained there.

In particular, for \(A=I-P\), pivoting \(A+B^{1/2}G B^{1/2}\) on \(P\) gives
\[
     \ell(A+B^{1/2}G B^{1/2})
          \ge \ell_P(B^{1/2}G B^{1/2})
          =\ell_P(B)+\ell_{P[B]}(G).
\]
The first bound holds since the remaining Schur complement dominates the identity on the other corner.
Consequently \(\Psi_{I-P}(B)\ge a_P(B)\).
This proves (13) for injective sums directly from (26), without the trace dimension equality.
The more detailed proof above also identifies a particular metric giving the mixed angle exactly in the strict case.

### Recovering the self-compression formula

For positive invertible \(Z,G\) one has
\[
                        f_Z(G)=\ell(Z)+f_{Z^{-1}}(G^{-1}).            \tag{27}
\]
Indeed \(\ell(Z+G)=\ell(Z)+\ell(G)+\ell(Z^{-1}+G^{-1})\) by determinant multiplicativity applied to \(Z^{-1}(Z+G)G^{-1}\).
The corresponding logarithmic penalty changes by \(\ell(G)\).
By (27) the unique maximizers for \(Z,Z^{-1}\) are inverse to one another.
Also, exactly as in (10), clipping the eigenvalues of \(G\) to \([\delta,\delta^{-1}]\) lowers \(f_Z\) by at most \(n\log(1+\delta^2)\), uniformly in \(Z\).
Use monotonicity in \(G\) of the first logarithm to raise small eigenvalues and (27) to treat large ones.

For \(A_1=I-P,\ A_2=P'\) as in (1), put \(\gamma=\sqrt{t(1+t)}\) with \(t=s/2\).
Then \(Z_i=A_i'/\gamma\) have the distributions of a positive invertible element and its inverse.
Specifically \(Z_2\) has the distribution of \(Z_1^{-1}\).
Let \(G_i\) be their maximizers, so \(G_2=G_1^{-1}\).
Taking \(H_i=tI+\gamma G_i\) and \(C=\gamma(G_1+G_2)\) gives the positive equations in (4) by (24).
By their uniqueness these are the subordination matrices, and the metric in (25) is \(\gamma I\).
Therefore
\[
              \ell(T+sI)=n\log\gamma+2m(Z_1)-\ell(Z_1).               \tag{28}
\]
On every fixed interval \(\delta I\le G\le\delta^{-1}I\), elimination on \(I-P\) gives
\[
          \ell(Z_1+G)=
           (n-d(P))\log\big((1+t)/\gamma\big)+\ell_P(G)+o(1).
\]
Indeed the inverse on \(I-P\) has norm \(O(\gamma)\) and the Schur complement on \(P\) tends uniformly to \(PGP|_P\), bounded below there by \(\delta\) in the limit.
The two uniform clipping bounds now give
\[
      m(Z_1)-(n-d(P))\log\big((1+t)/\gamma\big)\longrightarrow a(P),
\]
by first fixing \(\delta\), taking \(s\downarrow0\), and then taking \(\delta\downarrow0\).
Using \(\ell(Z_1)=(n-d(P))\log((1+t)/\gamma)+d(P)\log(t/\gamma)\), the remaining scalar terms in (28) sum to \(n\log(1+t)\) because \(\gamma^2=t(1+t)\).
This gives a second proof of (1).

### A restriction to rational input spaces

Let \(A=X^*X\) for an integral group matrix with \(n\) inputs.
For a rational scalar subspace \(V\) take as columns of \(D\) an integer basis of \(V\cap\mathbb Z^n\), and put \(B_V=D^*BD\).
Then
\[
             \Psi_A(B)-\log\det B
            \ \ge\ \Psi_{(XD)^*(XD)}(B_V)-\log\det B_V.             \tag{29}
\]
In fact \(J=B^{1/2}D B_V^{-1/2}\) is an isometry and the compression by \(J\) of \(Z=B^{-1/2}A B^{-1/2}\) is the corresponding normalized smaller Gram matrix.
In \(m(Z)\) use a trial which on \(\operatorname{im}J\) is any positive matrix in these coordinates and on its complement is \(LI\).
As \(L\to\infty\), the logarithm on the latter block cancels the corresponding penalty up to \(o(1)\), and its inverse tends to zero in the Schur complement.
Taking the supremum of the remaining trials proves (29).
More generally for any integral \(Y\) with kernel \(Q\),
\[
                 \Psi_{Y^*Y}(B)\ge2\mathcal P(Y)+a_Q(B)              \tag{30}
\]
by the same Schur complement lower bound as for \(I-P\), retaining the Gram logarithm on the initial support.
Together with (20), \(2\mathcal P(Y)\ge2h(Q)\), and (29), this gives a lower bound using any rational flag up to any chosen prefix.
The metric \(B\) in (25) still depends on \(s\).

### Further consequences of the diagonal estimate

Under \(D(G*\mathbb Z)\), for every integral rectangular \(X\) over \(G\), (17) gives
\[
          4\mathcal P(X)\ge
            \sum_j H\big(\tau((P_{\ker X})_{jj})\big)+
            \sum_l H\big(\tau((P_{\operatorname{im}X})_{ll})\big).
\]
This follows by applying (17) to both spaces and using the full-domain inequality of C676.
Also \(2h(W)\ge H(\{d(W)\})/2\), with braces denoting the fractional part, by minimizing the sum of the concave terms at fixed total as in [the finite projection estimate](Yin_D_A0112.md#a-bound-from-the-diagonal-of-a-rational-projection).
Consequently the [one shared coordinate assertion](Yin_D_A0112.md#one-shared-coordinate-with-no-loss) holds with \(D(G_1*\mathbb Z)\) replacing finiteness of \(G_1\) and only \(D(G_2)\) on the other factor.
Indeed in its proof the two heights on the first factor have complementary fractional dimensions \(u_1,1-u_1\) when \(0<u_1<1\).
Each doubled height contributes at least \(H(u_1)/2\), giving the same total \(H(u_1)\) required in (16) there.
At the endpoints the required lower bound is zero.
All other steps of that proof use only the individual determinant bounds and the free-sum identities.

## A single free letter for a general positive summand

Suppose \(Z\ge0\), and \(u\) is a unitary commuting with the base such that \(Z\) and \(uZu^*\) are free over the base.
Then
\[
            2m(Z)=\ell(I+Z^{1/2}uZu^* Z^{1/2}).                     \tag{31}
\]
In this identity \(Z\) need not be of determinant class.

First let \(cI\le Z\le dI\) with \(c>0\).
Consider the free pair \(A_1=Z,\ A_2=uZ^{-1}u^*\).
The equations and logarithm in (4) hold at \(s=0\) for this pair.
Indeed the two matrices \(H_i\) for \(s>0\) satisfy
\(sI+\min(c,1/d)I\le H_i\le sI+\max(d,1/c)I\)
by (5) with \(E(Y)=I\) and by the trial \(Y=I\).
Take a convergent subsequence as \(s\downarrow0\).
The positive bounds allow passage to the limit in both the equations and the logarithms.
The solution at zero is unique by the comparison after (5), using the strict inequality for \(Q\) proved after (24) with lower bound \(\min(c,1/d)\).

By (24) and (27), if \(G\) maximizes \(f_Z\), then \(G^{-1}\) maximizes \(f_{uZ^{-1}u^*}\).
Here we use the commutation of \(u\) with the base.
Thus \(H_1=G,\ H_2=G^{-1},\ C=G+G^{-1}\) give this unique solution.
As in (25),
\[
 \begin{split}
 \ell(Z+uZ^{-1}u^*)&=m(Z)+m(Z^{-1})=2m(Z)-\ell(Z),\\
 \ell(Z+uZ^{-1}u^*)+\ell(Z)
     &=\ell(I+Z^{1/2}uZu^* Z^{1/2}).
 \end{split}
\]
For the last identity factor off \(uZ^{-1}u^*\) by congruence and use the equal nonzero spectral distributions of the Gram operators of \(Z^{1/2}uZ^{1/2}u^*\).
This proves (31) for invertible \(Z\).
For \(Z\ge0\) apply it to \(Z+\varepsilon I\).
The uniform clipping estimate following (27) extends to \(Z\ge0\) by first passing to this limit for a fixed \(G\) and its clipped value.
On a fixed clipped interval the defining functions converge uniformly, since the argument of the first logarithm is bounded below by \(\delta I\).
Thus the suprema converge as well, by letting \(\delta\) decrease to zero after \(\varepsilon\) does.
The right side of (31) converges in norm before taking the trace.

In the group case take \(u\) to be the new letter of \(G*\mathbb Z\).
For an arbitrary bounded rectangular \(X\) over the group von Neumann algebra of \(G\), with \(n\) inputs, let \(R\) denote the projection onto the closure of \(\operatorname{im} X^*\).
For \(D>0\) in the scalar matrix base we get
\[
 \begin{split}
  \Psi_{X^*X}(D^{-1})+\log\det D
    &=\tfrac12\ell\big(I+|X D u X^*|^2\big),\\
  \operatorname{rank}(X D u X^*)&=d(R),\\
  \mathcal P(X D u X^*)&=2\mathcal P(X)+a_R(D)
                                         \quad(X\text{ of determinant class}).
 \end{split}                                                          \tag{32}
\]
The rank here is the trace dimension of the closed image.
For the first line put \(Y=X D^{1/2}\), so \(Z=Y^*Y\) in (23) and \(X D u X^*=Y u Y^*\).
Using the polar decomposition of \(Y\) in (31) gives the result, with the extra zero singular values contributing \(\log 1=0\).
The initial support of \(Y\) is \(R[D]\), so (2) gives the rank and the logarithm \(a(R[D])\) of the middle compression.
The restrictions of \(Y,Y^*\) between their supports have the same logarithm.
In fact \(Y^*=D^{1/2} X^*\), with the last map \(D^{1/2}:R\to R[D]\) contributing \(\ell_R(D)/2\).
This gives the last two lines by the dimension formula and multiplicativity on the supports.
No group determinant bound is needed for (31) or (32).

By the Schur complement and the complement symmetry following (9),
\[
                      a_R(D)=\log\det D+a_{I-R}(D^{-1}).             \tag{33}
\]
Indeed \(R[D]\) and \((I-R)[D^{-1}]\) are orthogonal complements.
Thus (30) after subtraction of \(\log\det B\) is precisely the lower estimate in (32) obtained by integrating \(\tfrac12\log(1+x^2)\ge\log x\) over positive singular values, with \(D=B^{-1}\).
Also for all \(t>0\),
\[
    \Psi_{X^*X}((tD)^{-1})+\log\det(tD)
              \ \ge\ \max\{0,\ d(R)\log t+2\mathcal P(X)+a_R(D)\}.   \tag{34}
\]
The difference from the second entry of the maximum tends to zero as \(t\to\infty\) for \(X\) of determinant class.
On the positive singular values of \(X D u X^*\) the difference is the integral of
\(\tfrac12\log(1+(tx)^{-2})\), decreasing to zero with an integrable majorant for \(t\ge1\) by the last line of (32).
In particular, for integral \(X\) and integral positive definite \(D\), the second entry is at least \(d(R)\log t\) under \(D(G*\mathbb Z)\), directly by applying the determinant bound to \(X D u X^*\).
The same holds if \(D\) dominates a positive definite integral matrix, by monotonicity of \(\Psi_{X^*X}(D^{-1})+\log\det D=m(D^{1/2}X^*X D^{1/2})\).
To see this monotonicity despite the two square roots, use the trial formulation in the next paragraph.

Indeed put \(G=D^{1/2}K D^{1/2}\) with \(K>0\) in the base to get
\[
 m(D^{1/2} X^*X D^{1/2})=
    \sup_{K>0}
       \left\{\ell(X^*X+K)-\ell(K)
          -\tfrac12\ell\big(I+(K^{1/2}D K^{1/2})^{-2}\big)\right\}. \tag{35}
\]
Here \(G\) and \(K^{1/2}D K^{1/2}\) have the same eigenvalues, with multiplicities.
For fixed \(K\) the last penalty decreases as \(D\) increases by the scalar monotonicity on ordered eigenvalues.
This proves the assertion and, after letting \(t\to\infty\) in (34), monotonicity of \(a_R(D)\) for such \(R\).
It also gives monotonicity for every group projection, by taking \(X=R\).

## The comparison is an infimum identity

For \(A_1,A_2\ge0\) free over the finite-dimensional base one has
\[
  \lim_{s\downarrow0}\ell(A_1+A_2+sI)
     =\inf_{B>0}\{\Psi_{A_1}(B)+\Psi_{A_2}(B)-\ell(B)\},              \tag{36}
\]
where the left side equals \(-\infty\) in the presence of a nonzero kernel.
If both summands are positive invertible the infimum is attained at a unique positive invertible \(B\).
In particular (25) realizes the infimum in (26).

For a proof take first \(A_i\ge cI\) with \(c>0\).
The expression being minimized dominates \(\ell(B+c^2 B^{-1})\).
Indeed \(\Psi_{A_i}(B)\ge\Psi_{cI}(B)=\tfrac12\ell(B^2+c^2 I)\), with maximizer \(G_i=B/c\) in (23) by (24).
The lower bound diverges if any eigenvalue of \(B\) tends to zero or infinity, since each nonzero minimal projection of the finite-dimensional base has trace bounded below by a common positive number.
The functions being optimized are continuous and the maximizing \(G_i\)'s depend continuously on \(B>0\).
This follows from uniqueness and the compact intervals used in the proof of (24), which work locally uniformly in \(B\).
Consequently there is an interior minimum.

For the derivative, put \(H=B^{1/2}G B^{1/2}\).
The trial function for \(\Psi_A\) is
\[
        \ell(A+H)-\tfrac12\ell(I+(B^{-1/2}H B^{-1/2})^2).            \tag{37}
\]
For \(L=L^*\) in the base vary \(B\) to \(B(t)=B^{1/2} e^{tL} B^{1/2}\) with \(H\) fixed.
The normalized argument of the penalty is unitarily conjugate to \(e^{-tL/2}G e^{-tL/2}\), by the polar decomposition of \(B(t)^{-1/2} B^{1/2}\).
The derivative of the trial at zero is thus the trace pairing with
\[
                          M(G)=G^2(I+G^2)^{-1}.                     \tag{38}
\]
This is also the derivative of \(\Psi_A\) at its maximizing argument.
Indeed the increment of the maximum lies between the increments at the old and new optimizers with each trial \(H\) held fixed.
The derivatives are continuous in those trials and the optimizers converge.

At an interior minimum we obtain \(M(G_1)+M(G_2)=I\) by using all \(L\).
The inverse function on positive strict contractions is \(M\mapsto (M(I-M)^{-1})^{1/2}\).
Thus \(G_2=G_1^{-1}\).
Putting \(H_i=B^{1/2}G_i B^{1/2}\) and \(C=H_1+H_2\) now gives the equations in (4) at zero by (24).
As in the proof of (31) those positive equations have a unique solution, which also satisfies the logarithmic identity, since both \(A_i\) are bounded below by \(cI\).
The relation \(B H_1^{-1} B=H_2\) determines \(B\) uniquely by a positive square root.
Using the determinant of \(C\) as in (25) gives (36) in the invertible case.

For general positive summands replace both \(A_i\) by \(A_i+sI/2\).
At each fixed \(B\) the functions decrease to the indicated values by the uniform clipping argument in (31).
The two infima over \(s>0\) and \(B>0\) commute, including when their common value is \(-\infty\).
This proves (36).
The real version follows by uniqueness at positive regularization and passage to the same limit.

### A mixed compression inequality

Suppose \(P,Q\) are projections of equal trace over one group and use the new letter \(u\) as before.
Let \(S\) be a unitary in the scalar matrix base.
If \(P S u Q\) is injective on \(Q\), then
\[
                  2\mathcal P(P S u Q)\le a(P)+a(Q).                \tag{39}
\]
Indeed use (36) for \(I-P\) and \(S u Q u^* S^*\) with the trial \(B=tI\).
These two operators are free over the base, and the second projection has the distribution over the base of \(S Q S^*\).
For every projection \(R\), as \(t\downarrow0\),
\[
                 \Psi_{I-R}(tI)=d(R)\log t+a(R)+o(1).
\]
To see this use (23) and eliminate the large block \(t^{-1}(I-R)\) in \(t^{-1}(I-R)+G\).
On any clipped interval the other block tends uniformly after elimination to \(RGR|_R\).
The uniform estimates of (10) and (27) give the formula as in (28).
Now \(a(I-S Q S^*)=a(Q)\) by the complement identity and unitary change of variable.
The logarithms of \(t\) cancel in (36) since the traces agree.
The positive sum is the output Gram operator of addition from \(I-P\) and \(S u Q\) with the latter parametrized by \(Q\).
Its logarithm is \(2\mathcal P(P S u Q)\) by triangular elimination as in (2), using injectivity and equal dimensions.
If this last determinant is not of determinant class the upper bound is automatic, so one can apply the product rule assuming finiteness.
This proves (39).

## Stable scalar metrics

Call a real symmetric positive definite \(n\)-by-\(n\) matrix \(B\) stable here if every nonzero primitive sublattice of \(\mathbb Z^n\) has covolume at least one in its induced inner product, including the full lattice.
Equivalently \(\det(D^*BD)\ge1\) for the matrix of any linearly independent list of integer columns, since enlarging to the saturated lattice divides covolume by the finite index.
We will first take \(\det B=1\).

Suppose the height \(h\) is restricted from \(G*\mathbb Z\) as in (15).
For a projection \(P\) in the rational regular closure over \(G\) write
\[
                         F_P(B)=2h(P)+a_P(B).
\]
We prove
\[
              F_P(B)\ge0 \qquad(n\le 2,\ B\text{ stable}).            \tag{40}
\]
The case \(n=1\) follows from (15).
The proof in dimension two uses both (39) and a necessary condition on any projection that could make the inequality fail in the interior.

### A necessary balance condition

We give the interior argument in every dimension \(n\ge2\).
Assume \(F_P\) is bounded below on stable determinant-one metrics and is nonnegative wherever some nonzero proper primitive sublattice has covolume one.
If \(F_P\) is negative somewhere on this set of metrics, then there exists a sequence \(B_j\) of stable determinant-one metrics with
\[
                  E(P[B_j])\longrightarrow \rho I,\qquad
                  \rho=d(P)/n.                                      \tag{41}
\]
Consequently \(d(P\cap V)\le \rho d(V)\) for every real scalar subspace \(V\), without a rationality restriction.

To prove this choose \(0<\varepsilon<1/2\) and let \(P_\varepsilon\) denote the mixture with weight \(1-\varepsilon\) on \(P\) and weight \(\varepsilon/2\) on each of \(0,I\), as in (11).
Set
\[
              F_\varepsilon(B)=2h(P)+
                      a_{P_\varepsilon}(B)/(1-\varepsilon).
\]
Since \(\log\det B=0\), the term involving \(\ell_P(B)\) is unchanged.
The mixture commutes with the change of range by \(B^{1/2}\).
Thus \(F_\varepsilon\to F_P\) uniformly on this whole set of metrics by (11) and boundedness of \(a\).

For every \(B>0\), the optimizer in
\[
  a_{P_\varepsilon}(B)=
       \sup_{G>0}\big\{\ell_{P_\varepsilon}(B^{1/2}G B^{1/2})
                                      -\tfrac12\ell(I+G^2)\big\}
\]
is attained and unique.
For existence, after the coordinate change the contributions from \(0\) and \(I\) to \(a(P_\varepsilon[B])\) are respectively
\(-\tfrac12\ell(I+G^2)\) and \(-\tfrac12\ell(I+G^{-2})\), before weighting.
Together they tend to \(-\infty\) when any eigenvalue of \(G\) goes to zero or infinity.
The contribution from \(P[B]\) is nonpositive as shown in the proof of (10).
Thus a maximum is attained in the interior.
For uniqueness, put \(Q=P_\varepsilon[B]\) and define
\[
                     J(K)=E[Q(QKQ|_Q)^{-1}Q].
\]
The optimizer satisfies \(J(G)=G(I+G^2)^{-1}\), by (12) and the derivative.
Equivalently it solves \(G^{-1}=J(G)^{-1}-G\).
To justify uniqueness we spell out the appropriate strict comparison below.

For \(K>0\), \(J(K)\) is invertible by the summand \(Q=I\).
For \(U(K)=J(K)^{-1}-K\) we have
\[
           U(K)=\min_{QY=Y,\ E(Y)=I} E((Y-I)^*K(Y-I)).
\]
Indeed \(Y_0=Q(QKQ|_Q)^{-1}Q J(K)^{-1}\) satisfies the constraints and \(Q K Y_0=Q J(K)^{-1}\).
The cross terms of a variation vanish as in (5), using also \(QY=Y\).
The value at \(Y_0\) is the displayed left side.
Thus \(U\) is homogeneous of degree one, and for \(L\ge0\),
\[
                       U(K+L)\ge U(K)+(\varepsilon/2)L .
\]
This follows from the contribution of the summand \(Q=0\), on which every admissible \(Y\) is zero.

For two positive solutions \(G,K\) of the critical equation, take the least \(\lambda\ge1\) such that \(G\le\lambda K\) and \(K\le\lambda G\).
If \(\lambda>1\), after interchanging the two solutions if necessary there is a nonzero \(v\) with \(K v=\lambda G v\).
Then \(w=K v\) satisfies \(G^{-1}w=\lambda K^{-1}w\).
But
\[
             \lambda K^{-1}-G^{-1}
                  =U(\lambda K)-U(G)\ge(\varepsilon/2)(\lambda K-G).
\]
Thus \(G w=\lambda K w\).
Pairing with \(v\) and using \(Gv=\lambda^{-1}K v\) gives \(\lambda\|w\|^2=\lambda^{-1}\|w\|^2\), a contradiction.
This proves uniqueness.
In particular the optimizer is real and continuous in the real metric, by conjugation symmetry and the compactness proved above.
As in (37)–(38) the derivative of \(F_\varepsilon\) along \(B^{1/2} e^{tL} B^{1/2}\), for real symmetric traceless \(L\), is \(\operatorname{Tr}(M(G)L)/(1-\varepsilon)\), since the trial with \(H=B^{1/2}G B^{1/2}\) held fixed has the same penalty as in (37).

Assume \(F_P\) is negative at a fixed stable determinant-one metric.
For all small \(\varepsilon\), minimize
\[
                       F_\varepsilon(B)+\varepsilon\log\operatorname{Tr}B
\]
on the stable determinant-one metrics.
There is a minimum, by the assumed uniform lower bound for \(F_P\), uniform comparison and compactness of the trace sublevels with determinant one.
The value there is bounded above by a fixed strictly negative number, using the given metric.
It is an interior point relative to determinant one, since on the locus of a proper primitive sublattice of covolume one the objective is at least \(-o(1)\).
Here the strict inequalities for the sublattices give an open set.
Indeed on a small compact neighborhood of any given positive metric the lower bounds for the Gram determinants dominate uniform positive multiples of the squared Euclidean norms of the exterior products of the integer bases, rank by rank.
Only finitely many such nonzero integral exterior products have bounded norm, and each determines the rational subspace and hence its primitive lattice.

At the minimum the derivative of \(\log\operatorname{Tr}B\) in the stated variation has absolute value at most \(\|L\|\).
Consequently
\(\left|\operatorname{Tr}(M(G)L)\right|\le\varepsilon\|L\|\)
for every real symmetric traceless \(L\).
The critical equation gives
\[
           M(G)=E[G^{1/2}Q(QGQ|_Q)^{-1}QG^{1/2}]
               =E(Q[G]).
\]
In particular its trace is \((1-\varepsilon)d(P)+\varepsilon n/2\).
Testing the difference of projections onto a largest and a smallest eigenvector shows that \(M(G)\to\rho I\) as \(\varepsilon\downarrow0\).
If \(\rho\in\{0,1\}\) then \(P=0\) or \(I\) and the original supposition of negativity is impossible.
Otherwise \(G\to\sqrt{\rho/(1-\rho)}I\).
It follows that \(Q[G]-Q\) tends to zero in norm uniformly in these projections by the formula for the extended inverse in the last display.
Since \(E(Q)=(1-\varepsilon)E(P[B])+\varepsilon I/2\), this proves (41) along the minimizing metrics.
For the last assertion of the balance condition, the subspace \(B^{1/2}(P\cap V)\) lies in both \(P[B]\) and the base subspace \(B^{1/2}V\).
Its dimension is at most \(\operatorname{Tr}(E(P[B])\pi_{B^{1/2}V})\).
Taking the limit in this bound proves the assertion.

### Two scalar coordinates

Let \(n=2,\ \det B=1\) and \(B\) be stable.
On the boundary a primitive vector of squared length one extends to an integer basis with both pivots one, so (20) gives \(F_P(B)\ge0\).
On the whole stable locus \(F_P\) is bounded below.
Indeed take a shortest nonzero integer vector \(b_1\) in this metric, necessarily primitive, and extend to an integer basis \(b_1,b_2\).
By adjusting \(b_2\) by an integer multiple of \(b_1\), its coefficient along \(b_1\) in orthogonal projection can be made of absolute value at most \(1/2\).
If \(c=\|b_1\|_B^2\), this gives \(c\le\|b_2\|_B^2\le c/4+1/c\), hence \(1\le c\le2/\sqrt3\).
Thus (20) gives the uniform lower bound \(-\log(2/\sqrt3)\).

Suppose negativity occurs and apply (41).
In particular no real scalar line \(V\) has \(d(P\cap V)>d(P)/2\).
Write
\[
                      J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
The compression \(P J u P\) is injective on \(P\).
Indeed apply [C515, (2)](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) to \(P\) and \(I-JuPu^*J^*\).
The kernel of their sum is \(P^\perp\cap JuP\) in range notation, and the maximum defect in that calculation is attained by a real base projection, the support of the expectation of the kernel projection.
It is real since the two operators are fixed by entrywise conjugation in the group basis.
The defect vanishes on zero and the full space.
On a real scalar line \(W\) put \(V=J^*W=W^\perp\).
The defect there is
\[
      d(P^\perp\cap W)+d(P\cap V)-1
                         =2d(P\cap V)-d(P)\le0
\]
by the dimension formula.
This proves the injectivity assertion.
Applying the height inequality to \((x,y)\mapsto Ju x+y\) on \(P\oplus P^\perp\) now gives \(2h(P)\ge-\mathcal P(P J u P)\) as in (15).

For every real symmetric \(B>0\) of determinant one we have \(B^{1/2} J B^{1/2}=J\) by multiplication of two-by-two matrices.
Consequently the restriction \(B^{1/2}:P\to P[B]\) on both sides of the compression gives
\[
          \mathcal P(P J u P)
                 =\ell_P(B)+\mathcal P(P[B] J u P[B])
                 \le\ell_P(B)+a(P[B])=a_P(B).
\]
The equality uses the congruence by that restriction and its adjoint, and the inequality uses (39) since injectivity is preserved.
This contradicts negativity and proves (40) when the determinant is one.

Finally, if \(B\) is stable with determinant greater than one, let \(c\) be its squared shortest integer length.
If \(c\le\det B\), the two pivots \(c,\det B/c\) in a basis starting with a shortest vector are at least one, so (20) proves (40).
If \(c>\det B\), then \(B/(\det B)^{1/2}\) is stable of determinant one.
Monotonicity following (35) proves the assertion for \(B\).
This completes the proof of (40).

## The bound in every number of coordinates

On 15 December 2026 UTC the main researcher for Yin suggested replacing the alternating matrix in dimension two by interchange of two coordinate indices after adjoining a copy index with the dual metric.
This yields (40) in all dimensions.
In particular no determinant bound on direct powers of either group will be assumed.
We retain the lower-dimensional argument above to distinguish the roles of the angular identity, the balance condition and the choice of integral test.

### A subspace and its quotient

Here and below the notation for a projection also denotes its range.
Let \(U\) be an integral unimodular basis matrix, and replace \(P,B\) by \(U^{-1}P,U^*BU\), interpreting the first as the orthogonal projection onto that image.
This leaves \(F_P(B)\) unchanged.
Indeed the identity preceding (20) concerning heights gives
\[
  2h(U^{-1}P)+\ell_{U^{-1}P}(U^*BU)=2h(P)+\ell_P(B)
\]
by multiplicativity.
The isometry between the two spaces after the metric changes is induced by the scalar orthogonal matrix \(B^{1/2} U(U^*BU)^{-1/2}\), so the terms \(a\) agree.

Choose the first \(k\) members of an integer basis spanning a prescribed rational scalar subspace and work in these basis coordinates.
Write \(B_0\) for the leading block of \(B\) and \(B_1\) for the Schur complement on the remaining coordinates.
Use \(\pi\) for projection onto the last coordinates and put \(P_0=P\cap\ker\pi,\ P_1=\pi P\), as subspaces of the two coordinate blocks.
Closed images are understood.
We claim
\[
                         F_P(B)\ge F_{P_0}(B_0)+F_{P_1}(B_1).       \tag{42}
\]
Factor \(B=L^*L\) with \(L\) block upper triangular, having diagonal \(B_0^{1/2},B_1^{1/2}\), by the Schur complement.
In the formula
\[
    a_P(B)=\sup_{G>0}
       \left\{\ell_P(L^*GL)-\tfrac12\log\det(I+G^2)\right\}
\]
the orthogonal polar factor of \(L\) has merely changed variables.
Use \(G=\operatorname{diag}(G_0,G_1)\) with independent positive definite trials.
Then \(\pi\) is contractive from the metric \(L^*GL\) to \(B_1^{1/2}G_1 B_1^{1/2}\), and the source metric restricts on the first block to \(B_0^{1/2}G_0 B_0^{1/2}\).
Apply the [weighted height inequality](../claims/Yin_C_A0730_v1.md#changing-the-inner-product) to this map on \(P\).
The doubled logarithm of the transformed map is nonpositive by contractivity on the positive spectrum.
The two penalties split exactly.
Taking the two suprema gives (42).

### The interchange of two coordinate indices

Assume \(n\ge1\) and that the balance conclusion
\[
                     d(P\cap V)\le\rho d(V),\qquad \rho=d(P)/n
\]
holds on all real scalar subspaces as a consequence of the sequence (41).
Then, for every real positive definite \(B\),
\[
                         F_P(B)\ge\rho\log\det B.                    \tag{43}
\]
Indeed on \(n^2\) coordinates let
\[
             W=P\otimes I_n,\qquad
             D=B\otimes B^{-1},\qquad
             J(e_i\otimes e_j)=e_j\otimes e_i
\]
where the tensor denotes an enlargement by ordinary scalar indices.
All entries of \(W\) remain over the original group.
The integral permutation \(J\) is a selfadjoint involution and \(D^{1/2} J D^{1/2}=J\).
Also
\[
             h(W)=n h(P),\qquad
             W[D]=P[B]\otimes I_n,\qquad
             \ell_W(D)=n\ell_P(B)-d(P)\log\det B .
\]
For the last equality one may diagonalize \(B^{-1}\) on the copy index and add the resulting scalar shifts in the logarithms.

We verify that \(W J u W\) is injective on \(W\).
Put \(D_j=B_j\otimes B_j^{-1}\) for the sequence in (41).
Then \(E(W[D_j])\to\rho I_{n^2}\), and \(E(W^\perp[D_j^{-1}])\to(1-\rho)I_{n^2}\) since the two transformed projections are complementary.
Applying the trace comparison at the end of the balance proof to both sequences shows that every scalar subspace \(V\) of these coordinates satisfies
\[
       d(W\cap V)\le\rho d(V),\qquad
       d(W^\perp\cap V)\le(1-\rho)d(V).
\]
The trace comparison also works for complex scalar \(V\).
In particular
\(d(W^\perp\cap V)+d(W\cap J^*V)\le d(V)\).
Apply [C515, (2)](../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) to the positive free pair \(W,\ I-JuWu^*J^*\) over the enlarged matrix base.
The defects just computed show that their sum is injective, which means \(W^\perp\cap JuW=0\).
Here \(u\) is still one new free letter, used identically on every scalar coordinate.

As in the two-dimensional proof the height inequality gives
\[
                  2n h(P)=2h(W)\ge-\mathcal P(W J u W).
\]
Applying (39) to the compression after the metric change yields
\[
 \begin{split}
        \mathcal P(W J u W)
              &=\ell_W(D)+\mathcal P(W[D] J u W[D])\\
              &\le n\ell_P(B)-d(P)\log\det B+a(W[D])\\
              &=n a_P(B)-d(P)\log\det B.
 \end{split}
\]
Indeed the same congruence as before uses \(D^{1/2} J D^{1/2}=J\).
For \(a(W[D])=n a(P[B])\), apply (2) to \(W[D]uW[D]\), a direct sum of \(n\) identical compressions after a coordinate permutation.
This proves (43).

### Stable metrics of determinant one

We now prove \(F_P(B)\ge0\) for every stable \(B\) with \(\det B=1\) by induction on \(n\), starting with (15) for \(n=1\).
First \(F_P\) is bounded below on this locus.
Construct a basis by taking a shortest nonzero integer vector and continuing in the quotient with the quotient metric, until all coordinates have been chosen.
At each step a shortest vector is primitive, so the resulting vectors lift to an integer basis.
The pivots in (20) satisfy \(c_1\ge1\) and \(c_{j+1}\ge3c_j/4\).
In fact in the quotient by the first \(j-1\) vectors, add an integer multiple of vector \(j\) to the lift of vector \(j+1\) to make its projection coefficient along vector \(j\) of absolute value at most \(1/2\).
The squared norm of the resulting nonzero vector is at most \(c_j/4+c_{j+1}\), hence is at least \(c_j\) by minimality.
Now (20) gives the finite uniform lower bound
\(\sum_{j=1}^n(j-1)\log(3/4)\), since \(0\le r_j\le1\).

If some nonzero proper primitive sublattice has covolume one, choose the integer basis for (42) starting with a basis of that sublattice.
Both \(B_0,B_1\) are stable of determinant one.
For the quotient, lift each list of independent integer columns and adjoin the basis of the first block.
The Gram determinant of the resulting list equals that of the quotient list by the Schur complement and \(\det B_0=1\).
The induction hypothesis and (42) give nonnegativity on the prescribed boundary.
If a negative value were possible elsewhere, the necessary balance condition would give (41), hence (43), a contradiction.
This proves the assertion in all dimensions.

### The rational flag of a real metric

For any positive definite real \(B\) choose a nonzero primitive sublattice minimizing
\[
                \lambda=\frac{1}{k}\log\det(D^*BD)
\]
over all ranks \(k\ge1\), where \(D\) consists of the columns of a lattice basis.
The minimum exists by finiteness of the integral exterior products of bounded norm as in the balance argument.
In case of equality choose a minimizing lattice of largest possible rank.
After multiplying its metric by \(e^{-\lambda}\), the metric is stable of determinant one.
All nonzero primitive sublattices of the quotient lattice with its quotient metric have strictly larger analogous slopes.
Indeed lifting their bases and adjoining the chosen primitive basis gives an integral basis of the full inverse image of the new sublattice, which is primitive.
Its logarithmic Gram determinant is the sum of the two logarithmic determinants by the Schur complement.
Any quotient slope at most \(\lambda\) would contradict either minimality or the choice of rank.
Continuing on the quotient produces a rational flag and increasing slopes
\[
     0=V_0\subset V_1\subset\cdots\subset V_m=\mathbb R^n,\qquad
                        \lambda_1<\cdots<\lambda_m.
\]
Write \(k_j=\dim V_j-\dim V_{j-1}\), so \(\sum_j k_j\lambda_j=\log\det B\).
All scalar subspaces are amplified on the group Hilbert space when intersected with a group subspace.
With \(r_j=d(P\cap V_j)-d(P\cap V_{j-1})\) we obtain
\[
                       F_P(B)\ge \sum_j r_j\lambda_j.                \tag{44}
\]
In fact choose an integer basis adapted to the flag, by lifting successive primitive bases.
Use (42) successively and the stable determinant-one result on each block after scaling.
The scaling rule \(a_Q(e^\lambda C)=a_Q(C)+d(Q)\lambda\) follows from the definition.
At step \(j\) the relevant dimension is \(r_j\).
For clarity, under the projection off \(V_{j-1}\) the closed image of \(P\cap V_j\) equals the intersection of the closed image of \(P\) with the corresponding next block.
One inclusion holds by construction.
The two dimensions agree by subtracting the dimension of the image in the quotient by \(V_j\) from that in the quotient by \(V_{j-1}\), since continuous maps have the same closed image on a dense subset.
This proves (44).
When \(B\) is stable, the slopes are nonnegative, so (40) holds without any dimension or determinant restriction.

## The determinant bound for a free product

We show
\[
           D(G_1*\mathbb Z),\ D(G_2*\mathbb Z)
                        \quad\Longrightarrow\quad D(G_1*G_2).       \tag{45}
\]
The two assumptions are separate.
In particular no height over the free product in the conclusion is used to prove the implication.
The same proof gives a bound for the regularized determinant of stacked integral rows and gives closure under free products of the class of groups \(G\) satisfying \(D(G*\mathbb Z)\).

### The contribution of a regularized row

For one group \(G\) with \(D(G*\mathbb Z)\), take a rectangular integral matrix \(X\) with \(n\) inputs and write \(P=\ker X\).
Let \(B>0\) be a real scalar metric, with the flag and numbers \(k_j,\lambda_j,r_j\) in (44).
For \(0<s\le1\) set \(A=X^*X\).
With \(x_+=\max(x,0)\), we claim
\[
 \Psi_{A+sI}(B)-\log\det B
       \ \ge\ \sum_j (k_j-r_j)(-\lambda_j)_+
                    +\sum_j r_j(\log s-\lambda_j)_+.                 \tag{46}
\]
For \(s=0\) the same bound holds with the last sum omitted, by the continuity at fixed \(B\) proved using (27).

Let \(V\) be the end of the prefix with \(\lambda_j<0\), and \(V'\) the end of the subprefix with \(\lambda_j<\log s\).
Use the zero space for an empty prefix.
Let \(D\) be the matrix of the first \(\dim V\) columns in the integer basis adapted to the flag, and \(D_0\) its first \(\dim V'\) columns.
Put \(B_V=D^*B D\).
The compression argument of (29), valid for every positive summand, gives
\[
       \Psi_{A+sI}(B)-\log\det B
        \ \ge\
       \Psi_{(XD)^*(XD)+sD^*D}(B_V)-\log\det B_V .                    \tag{47}
\]
If \(V=0\), nonnegativity in (23) gives the result.
Otherwise write \(Q=\ker(XD)\), \(Q_0=Q\cap\ker\pi\), \(Q_1=\pi Q\), with \(\pi\) projecting off the first \(\dim V'\) coordinates in the smaller space.
Denote by \(B_1\) the quotient metric on the remaining coordinates.
Use the factorization \(B_V=L^*L\) of (42), with these two blocks, and choose \(G=\operatorname{diag}(G_0,G_1)>0\).
Put \(C=sD^*D+L^*GL\).
Pivoting on \(Q\) gives
\[
    \ell((XD)^*(XD)+C)\ \ge\ 2\mathcal P(XD)+\ell_Q(C)
                          \ \ge\ 2h(Q)+\ell_Q(C).                    \tag{48}
\]
The first Schur complement dominates the restriction of \((XD)^*(XD)\) to its positive support, since the Schur complement of \(C\) is positive.
The second inequality uses the full-domain height inequality and nonnegativity.

From metric \(C\) to \(B_1^{1/2}G_1 B_1^{1/2}\) the projection \(\pi\) is contractive, because the latter quadratic form on \(\pi x\) is precisely the contribution of the last block of \(Lx\) to the form of \(L^*GL\).
The first block restriction of \(C\) dominates \(sD_0^*D_0\).
The weighted height inequality on \(Q\) therefore gives
\[
    2h(Q)+\ell_Q(C)\ge
       2h(Q_0)+\ell_{Q_0}(sD_0^*D_0)+
       2h(Q_1)+\ell_{Q_1}(B_1^{1/2}G_1 B_1^{1/2}).
\]
The first two terms on the right have sum at least \(d(Q_0)\log s\).
Indeed \(D_0\) is integral and injective, so by C676,
\(2h(Q_0)+\ell_{Q_0}(D_0^*D_0)\ge2h(D_0 Q_0)\ge0\).
Subtract the penalty \(\tfrac12\log\det(I+G^2)\) in (23).
Let \(G_0\) decrease to zero and take the supremum in \(G_1\).
Thus the first term on the right of (47) is at least
\[
              d(Q_0)\log s+F_{Q_1}(B_1)
       \ \ge\ \sum_{\lambda_j<\log s}r_j\log s
               +\sum_{\log s\le\lambda_j<0}r_j\lambda_j
\]
by (44) on the successive middle blocks.
Here \(D\) identifies the kernel and flag intersections with \(P\cap V_j\), and the quotient dimension calculation of (44) gives the stated increments.
The proof of (44) only requires the chosen blocks to have stable rescalings, which they inherit in \(B_1\).
Finally \(\log\det B_V=\sum_{\lambda_j<0} k_j\lambda_j\).
This gives (46), including when either of the two smaller blocks is absent.

### Two integral rows and the common kernel

Take integral rectangular \(X_i\) over \(G_i\) with the same \(n\) inputs.
Use their images on \(G_1*G_2\), let \(A_i=X_i^*X_i,\ T=A_1+A_2\) and put \(\nu=d(\ker T)\).
Use the same real scalar flag for each of the two estimates at a given \(B\), with \(P_i=\ker X_i\) and increments \(r_{ij}\).
The dimensions of the individual intersections are unchanged by extension from the factor to the free product, by the trace-preserving inclusion.
We claim that for \(0<s\le1\),
\[
                               \ell(T+sI)\ge\nu\log s.               \tag{49}
\]

Apply (36) to \(A_1+sI,\ A_2\) in the real case.
Their sum is positive invertible and the two group algebras are free over the matrix base with entrywise trace by the free product word calculation.
Use (46) with \(s\) on the first row and zero on the second.
For each metric \(B\) the expression in (36) is bounded below by
\[
       \sum_j k_j(\lambda_j)_+
          -\sum_j(r_{1j}+r_{2j}-k_j)(-\lambda_j)_+
          +\sum_j r_{1j}(\log s-\lambda_j)_+.                        \tag{50}
\]
For \(t\ge0\), let \(V(t)\) end the prefix with \(\lambda_j<-t\).
The sum of \(r_{1j}+r_{2j}-k_j\) on this prefix equals
\[
  \delta(V(t))=d(P_1\cap V(t))+d(P_2\cap V(t))-\dim V(t)\le\nu
\]
by the dimension formula inside \(V(t)\), since the common intersection lies in \(\ker T\).
It is also at most \(d(P_1\cap V(t))\).
Integrate these finite step functions.
The second and third terms of (50) together equal
\[
      -\int_0^{-\log s}\delta(V(t))\,dt
       +\int_{-\log s}^{\infty}
                \big(d(P_1\cap V(t))-\delta(V(t))\big)\,dt
                       \ \ge\ \nu\log s .
\]
The first term of (50) is nonnegative, so taking the infimum gives (49).
This assigns the entire regularization to one factor.
No constant proportional to the nullity is lost.

Subtract \(\nu\log s\) and decrease \(s\) to zero.
Spectral integration on the positive spectrum gives \(\mathcal P(T)\ge0\).
Equivalently the integral matrix formed by stacking \(X_1,X_2\) has nonnegative omitted-zero logarithm, since its Gram matrix is \(T\).

### From stacked rows to arbitrary matrices

We use the [bounded-nullity chain in C481](../claims/Yin_C_A0481_v1.md#the-kernel-term-and-the-pencil-test), specifying the linearization here because the two rows must be over different factors.
Let \(A\) be any integral square matrix of size \(k\) over \(G_1*G_2\).
Put \(C=A^*A\) and \(\nu=d(\ker C)\).
Write \(C=\sum_w C_w w\) with integer \(k\)-by-\(k\) coefficient matrices and \(w\) reduced factor words.
Take the original \(k\)-vector \(z_1\) and auxiliary \(k\)-vectors \(z_w\) for the nonempty suffixes of those words.
For each such suffix \(w=g v\) impose the auxiliary row
\[
                               z_w-g z_v .
\]
The whole row is integral over the factor of \(g\).
The final row is \(\sum_w C_w z_w\), integral over either factor.
In order of increasing suffix length the auxiliary pivot \(D\) is unit triangular, with bounded integral inverse and ordinary logarithmic determinant zero.
Thus in auxiliary and original columns the displayed rows have the block form
\[
                       \begin{pmatrix}D&Q\\ U&V\end{pmatrix},
               \qquad V-UD^{-1}Q=C
\]
by direct substitution.
One may insert a separate identity row and column when the pivot is empty.

For an integer \(m\ge1\) use \(m\) diagonal copies of this matrix, with identity blocks on the first superdiagonal from original inputs to final output rows.
Call the resulting matrix \(M_m\).
Each entire row is still integral over one factor, so sorting the rows and using (49) gives \(\mathcal P(M_m)\ge0\).
The two elimination shears with off-diagonal entries repeated copies of \(-UD^{-1},-D^{-1}Q\) reduce \(M_m\) up to permutations to the direct sum of the \(m\) pivots and
\[
      I_m\otimes C+S_m\otimes I_k,\qquad
                   (S_m)_{ab}=\mathbf1_{b=a+1}.
\]
Their norms and inverse norms are bounded independently of \(m\), and their ordinary determinants are one.
On \(\ker C\) the last display has nullity \(\nu\) and only ones among the nonzero singular values.
On the orthogonal complement it is injective by back substitution, and the triangular determinant formula gives logarithm \(m\mathcal P(C)\), with the extended value allowed.
The [change of metric formula](../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) used in C481 bounds each change of the omitted-zero logarithm by \(\nu\) times the logarithm of the larger of the norm and inverse norm of the shear.
Indeed both the complementary initial and final projections have trace \(\nu\) and the ordinary shear logarithms vanish.
Thus a constant \(c\) independent of \(m\) gives
\[
                    0\le\mathcal P(M_m)
                       \le 2m\mathcal P(A)+c\nu .
\]
Letting \(m\) increase proves \(D(G_1*G_2)\).

Finally \(D(G*\mathbb Z)\) implies \(D(G*F_l)\) for every finite free rank \(l\) when \(G\ne1\).
For \(l\ge1\), in \(G*\langle u\rangle\) the kernel of the map to \(\mathbb Z/l\mathbb Z\) trivial on \(G\) and sending \(u\) to \(1\) is the free product of \(\langle u^l\rangle\) and the \(l\) conjugates \(u^j G u^{-j}\), \(0\le j<l\), by the reduced word form.
In particular one can keep \(G\) and a free subgroup on \(l\) generators in the product of the other factors.
For an explicit choice when \(l>1\), fix \(g\in G\setminus\{1\}\) and use the conjugates of \(u^l\) by the \(l\) distinct elements \(1,u^j g u^{-j}\) for \(1\le j<l\).
A reduced product of nonzero powers with consecutive distinct conjugators has nontrivial intervening words in the other factors, proving the assertion.
Subgroup restriction preserves the determinant bound.
Consequently one may adjoin another free letter to a nontrivial factor in (45) and obtain \(D((G_1*G_2)*\mathbb Z)\), with a trivial factor giving the conclusion immediately by the original hypotheses.
Iteration and passage to the finite subfamilies supporting a given matrix prove closure of the class under arbitrary free products.
