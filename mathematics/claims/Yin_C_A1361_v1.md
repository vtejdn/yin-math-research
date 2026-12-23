---
author: Yin
---
# Extreme levels of a weight on the differences of a minimizing set

Consider a scalar zero divisor of least support in a torsion-free amenable group.
Suppose a sign character exchanges its range projection and the complementary projection.
We study the finite sets on which the exterior block of the projection has the least rank in [C1357](Yin_C_A1357_v1.md#the-half-rank-sign-case).
Suppose that rank is smaller than the rank on the original support and the difference table admits a compatible weight varying within a parity.
The weight separates two large sets of extreme points.
Both sets inherit the full multiplicity bound on their odd differences.
We also show that every nonzero vector in the range supported on the minimizing set must use at least two points between these extremes.

This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC for [the amenable zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract).

## Statement

Let \(G\) be a torsion-free amenable discrete group.
Let \(x\) have least support size among the nonzero elements of \(\mathbb C[G]\) with nonzero right annihilator in \(\mathbb C[G]\), normalized so its coefficient at the identity \(1\) is one.
Put
\[
 S:=\operatorname{supp}x,\qquad m:=|S|,\qquad H:=\langle S\rangle,
 \qquad R:=\mathbb C[H],\qquad A:=\overline{xR}\subseteq\ell^2(H).
\]
Assume that a sign character \(\chi:H\rightarrow\{1,-1\}\) satisfies \((x^\chi)^*x=0\), where the twist multiplies the coefficient of each \(s\) by \(\chi(s)\).
Write \(\pi\) for the orthogonal projection onto \(A\).
For a finite \(E\subset H\) let \(P_E\) be the coordinate projection and put
\[
 A[E]:=A\cap\mathbb C[E],\qquad
 \lambda(E):=\operatorname{rank}((1-P_E)\pi P_E).
\]
Here \(\mathbb C[E]\) denotes the vectors supported on \(E\), and the rank is the ordinary complex rank.
Choose \(F\) minimizing \(\lambda(E)\) among sets with \(A[E]\ne0\), then of least size among the minimizers.
Write
\[
 W:=A[F],\qquad d:=\dim_{\mathbb C} W,\qquad N:=|F|,
 \qquad \ell:=\lambda(F),\qquad F_\pm:=\{s\in F:\chi(s)=\pm1\}.
\]
For the estimates below suppose that \(\ell<m-2\), equivalently \(d\ge2\).

### Restrictions without weights

For \(a:=|F_+|\) and \(b:=|F_-|\) one has
\[
                         (a-d)(b-d)\ge d(d+1).                    \tag{1}
\]
For every subgroup \(L\le H\) admitting a left-invariant total order, \(F\) meets at least \(2d\) left \(L\)-cosets, and at least \(2d+1\) if their union is proper in \(H\).
If \(F^{-1}F\cap L\ne\{1\}\), at least \(2d\) distinct left \(L\)-cosets each contain at least two elements of \(F\).

### A weight and the exterior rank

Suppose there is a function \(\omega:F\rightarrow\mathbb R\), nonconstant on at least one of \(F_+,F_-\), such that
\[
 \omega(t)-\chi(s^{-1}t)\omega(s)
              \quad\text{depends only on } s^{-1}t
              \quad(s,t\in F).                                    \tag{2}
\]
This condition holds in particular if \(\ker\chi\) maps onto \(\mathbb Z\).
The two parities have the same positive width, where width is the largest weight minus the smallest.
Let \(P_1,Q_1\) denote the sets of maximizers in \(F_+,F_-\), respectively, and \(P_0,Q_0\) the corresponding sets of minimizers.
Put
\[
                   M:=F\setminus(P_1\cup Q_1\cup P_0\cup Q_0).
\]
For \(i=0,1\), writing \(a_i:=|P_i|\) and \(b_i:=|Q_i|\), we have
\[
  \min(a_i,b_i)\ge d+1,\qquad
  (a_i-d)(b_i-d)\ge d(d+1),\qquad a_i+b_i\ge4d+1.                  \tag{3}
\]
Restriction of \(W\) to each of the four individual sets \(P_i,Q_i\) is injective.
Every nonzero member of \(W\) has at least two nonzero coordinates in \(M\).
In particular
\[
 \begin{split}
       |M|&\ge d+1,\qquad N\ge9d+3,\qquad \ell\ge7d+3,\\
       \ell&\ge\left\lceil\frac{7m-4}{8}\right\rceil,\qquad m\ge20.
 \end{split}                                                       \tag{4}
\]
Consequently if \(\ker\chi\) maps onto \(\mathbb Z\) and \(m\le19\), the minimum is \(m-2\).

## Argument

### Inputs from the minimizing set

We use left convolution, the canonical group trace \(\tau\) at \(1\) and the affiliated algebra \(L^0(\mathcal N(H))\) for inverses of injective convolutions with dense range.
By [C1092](Yin_C_A1092_v1.md#consequences-of-least-support), \(\tau(\pi)=1/2\), \(\pi^\chi=1-\pi\), and \(u:=2\pi-1\) is an odd selfadjoint unitary.
Thus the sign twist exchanges \(A\) and \(A^\perp\) and preserves supports, giving the same minimization as in [C1357](Yin_C_A1357_v1.md#statement).
In particular \(\lambda(S)=m-2\).
If \(\ell=m-2\), least size gives \(N\le m\), and every nonzero finite vector in \(A\) has at least \(m\) terms, so \(d=1\).
Conversely \(d=1\) gives \(\ell=N-2\ge m-2\).

For the remaining case [C1357 (1), (3) and (7)](Yin_C_A1357_v1.md#statement) give
\[
 \begin{split}
  &N=\ell+2d\le2m-6,\qquad d\ge m-1-\ell,\\
  &|\{(s,t)\in F^2:s^{-1}t=g\}|\ge 2d
                          \quad(1\ne g\in F^{-1}F).
 \end{split}                                                       \tag{5}
\]
For nonempty \(I\subseteq F\) write \(r_I\) for the rank of restriction of \(W\) to \(I\).
The two restriction ranks in [C1357 (9)](Yin_C_A1357_v1.md#finite-vectors-and-restrictions) agree by the sign twist, so \(2r_I>|I|\) for \(|I|<2d\).
In particular no coordinate of \(W\) vanishes identically.
Fix \(v\in W\) with support \(F\) by avoiding finitely many proper hyperplanes.
Every nonzero member of \(R\) on fewer than \(m\) points is invertible in the affiliated algebra by [the finite kernel criterion and least support](Yin_C_A1357_v1.md#finite-vectors-and-restrictions).

### Odd differences between two subsets

Let \(P,Q\) be nonempty subsets of opposite parities in \(F\) such that every representation in \(F\) of each member of
\[
                         D:=P^{-1}Q\cup Q^{-1}P
\]
comes from \(P\times Q\) or \(Q\times P\).
This holds for the full parity sets.
Interchange \(P,Q\) if necessary to put \(a:=|P|\le b:=|Q|\).
Counting by (5) gives
\[
                       ab\ge d|D|\ge d|P^{-1}Q|.                  \tag{6}
\]
We use the Kemperman and Hamidoune–Lladó–Serra estimates in [Böröczky, Pálfy and Serra, arXiv:1009.6140v1, p. 2, (4) and (5)](../literature/pdf/BPS12--arxiv-v1.pdf#page=2).
I checked the statements and accept them at this scope without auditing their original proofs.
See also [the coset orientations in C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity).

Since \(H\) is torsion-free, the first estimate gives \(|P^{-1}Q|\ge a+b-1\).
Also \(|P^{-1}Q|\ge b\), so (6) gives \(a\ge d\) and \((a-d)(b-d)\ge d(d-1)>0\).
Thus \(a\ge d+1\) and \(b\ge4\), since \(a=b=3\) would give \(9\ge5d\).
If \(P\) lies in no right coset of a cyclic subgroup, \(P^{-1}\) lies in no left coset of such a subgroup.
The second estimate with second factor \(Q\) gives
\[
                           |P^{-1}Q|\ge a+b+1.                    \tag{7}
\]

Suppose \(P\subset C p\) with \(C\) cyclic.
If \(Q\) meets \(r\ge2\) distinct right \(C\)-cosets, their contributions to \(P^{-1}Q\) lie in disjoint left translates by \(p^{-1}\) of those cosets.
Applying the first estimate to each part gives \(|P^{-1}Q|\ge r(a-1)+b\ge a+b+1\).

It remains to exclude \(Q\subset C q\).
Simultaneous left translation by \(p^{-1}\) preserves the differences and their multiplicities.
After conjugating \(C\) accordingly, we can write \(P\subset\langle c\rangle,\ Q\subset\langle c\rangle t\), where \(c\) has infinite order.
Write \(g_n:=c^n t\).
Among the exponents with \(g_n\in P^{-1}Q\), the smallest and largest are distinct and each has a unique representation from \(P\times Q\), by taking opposite ends of two finite sets of integers.
Their inverses must also belong to \(P^{-1}Q\), since (5) counts both orientations.

Whenever \(g_n^{-1}=g_{n'}\) for these exponents, \(n\ne n'\) since the difference is odd and \(H\) is torsion-free.
As \(g_n^2=c^{n-n'}\), the element \(t=c^{-n}g_n\) commutes with the nontrivial power \(c^{n-n'}\).
For a second pair \(g_k^{-1}=g_{k'}\) we have
\[
             t^{-1} c^{k-n} t=g_n^{-1} g_k
                             =g_{n'}g_{k'}^{-1}=c^{n'-k'}.
\]
Raising to the power \(n-n'\) and using the commutation gives \(k-n=n'-k'\).
Thus inversion on these exponents is a reflection.
The two extreme exponents have their images in the same interval, so the reflection exchanges the extremes.
Each extreme difference has only two representations in both orientations combined, contrary to \(2d\ge4\).

This proves (7) in every possible case.
Together with (6) it gives \((a-d)(b-d)\ge d(d+1)\), proving (1) for the full parity sets.
It also gives \(a+b\ge 2d+2\sqrt{d(d+1)}>4d\).

### Left cosets of an orderable subgroup

Fix a left-invariant total order \(<\) on \(L\).
Order each coset \(hL\) by transporting this order by left multiplication by \(h\).
Left invariance makes it independent of the representative.
Let \(\mathcal E\subset H/L\) be the cosets met by \(F\), let \(r:=|\mathcal E|\), and take the largest element of \(F\) in each of these cosets to form \(I\).

If \(F^{-1}F\cap L\ne\{1\}\), its greatest element \(g\) is larger than \(1\) since the intersection is closed under inverses.
Whenever \(f,fg\in F\), the point \(fg\) must belong to \(I\), since a larger point in that coset would give a larger difference from \(f\).
By (5) there are at least \(2d\) such endpoints, all in distinct cosets.
This proves the assertion about cosets containing at least two elements.

For the total number of cosets, choose a subspace \(W_0\subset W\) of dimension \(r_I\) on which restriction to \(I\) is injective.
The translates \(W_0 h\), \(h\in L\), form an algebraic direct sum.
Indeed in a nonempty finite sum \(\sum_h w_h h\) with \(0\ne w_h\in W_0\), choose the index \(h\) with least inverse \(h^{-1}\) in the order \(<\).
Take \(f\in I\) with \((w_h)_f\ne0\).
If \(f h=f' h'\) for some \(f'\in F\) and another index \(h'\), then \(f'\) is smaller than \(f\) in their common coset.
Hence \((h')^{-1}=h^{-1}f^{-1}f'<h^{-1}\), which is impossible.
The coefficient at \(f h\) survives.

Use the coset coordinates of [C1098](Yin_C_A1098_v1.md#strict-compression-estimates) and view a basis of \(W_0\) as the columns of an \(r\)-by-\(r_I\) matrix over \(\mathbb C[L]\).
The direct sum just proved gives injectivity on finitely supported columns.
Since \(L\) is amenable, [the finite kernel criterion for matrices in C1092](Yin_C_A1092_v1.md#densities-of-finite-solutions-and-outputs) gives injectivity on \(\ell^2(L)^{r_I}\).
The range projection has summed \(L\)-trace \(r_I\) by polar decomposition.
Its image lies in \(A\) and is supported over \(\mathcal E\), so the compression \(\pi_{\mathcal E}\) acts on it as the identity.
Thus
\[
           r_I\le\operatorname{tr}_L(\pi_{\mathcal E}^2)
                   \le\operatorname{tr}_L(\pi_{\mathcal E})=r/2 .
\]
The second inequality is strict for a proper union by [the positive boundary term in C1357](Yin_C_A1357_v1.md#dense-ranges-after-a-deletion), since the projection support generates \(H\).
For \(r<2d\) this contradicts \(2r_I>r\).
For \(r=2d\) one has \(r_I=d\) by restricting first to \(2d-1\) points of \(I\), so the union must be all of \(H\).

### Extreme levels

For \(w\in W\) write \(p(w),q(w)\) for its even and odd parts.
As [in C1357](Yin_C_A1357_v1.md#simultaneous-parity-denominators), \(u p(w)=q(w)\) and \(u q(w)=p(w)\).
These equalities hold as convolutions since both sides commute with right translations and agree at the identity vector.
Hence for every \(y,w\in W\),
\[
 \begin{split}
   p(y)^*p(w)&=q(y)^*q(w),\\
   p(y)^*q(w)&=q(y)^*p(w).
 \end{split}                                                       \tag{8}
\]
As in [the weighted equations of C1098](Yin_C_A1098_v1.md#the-weighted-equations), we can separate terms of the first identity by the difference of the weights and terms of the second by their sum.
Indeed (2) makes these values constant on the representations of each group element in the respective identities.

Use \(y=w=v\) with support \(F\).
If one parity has strictly larger width, the first identity at that positive width says that the adjoint of the lowest part of that parity times its highest part is zero.
The two parts are nonzero and disjoint, so at least one has support size less than \(m\) by \(N<2m\).
Its affiliated inverse excludes such a product.
The widths therefore coincide and are positive.
Subtract the minimum in each parity and divide both weights by the common width.
These changes preserve (2), since the odd sums all change by the same shift before rescaling.
The extremes now occur at \(0\) and \(1\).

For every member of \(P_1^{-1}Q_1\cup Q_1^{-1}P_1\), every representation in \(F\) has opposite parities and sum of weights two.
Thus the pairs all belong to \(P_1\times Q_1\) or its reverse.
The same reasoning applies to \(P_0,Q_0\) at sum zero.
The odd difference argument gives (3).
Each extreme set has size less than \(m\) since even the opposite end alone contains at least \(4d+1\) points and \(N=\ell+2d\).

Write \(p_i(w),q_i(w)\) for the corresponding restrictions to level \(i\).
The first identity in (8) at weight difference one gives
\[
                    p_0(v)^* p_1(w)=q_0(v)^* q_1(w).
\]
Since \(p_0(v)^*\) and \(q_0(v)^*\) have affiliated inverses, \(p_1(w)\) vanishes exactly when \(q_1(w)\) does.
Vanishing on both top sets leaves fewer than \(m\) points for \(w\), so forces \(w=0\).
Weight difference minus one proves the same assertion at the bottom.

### Two or more intermediate coordinates

Take \(0\ne w\in W\) and abbreviate \(p:=p(w),\ q:=q(w)\), and \(p_i:=p_i(w),\ q_i:=q_i(w)\).
All four end terms are now nonzero and have affiliated inverses.

Suppose first that \(w\) vanishes on \(M\).
The second identity in (8) at weight sum two and the first at weight difference minus one give
\[
                      p_1^* q_1=q_1^* p_1,\qquad
                      p_1^* p_0=q_1^* q_0 .
\]
With \(V:=q_1p_1^{-1}\) in \(L^0(\mathcal N(H))\) this gives \(V=V^*\) and \(p_0=Vq_0\).
The two-level factorization of [C1098](Yin_C_A1098_v1.md#the-weighted-equations) becomes
\[
                            w=(1+V)(p_1+q_0).
\]
Here \(p_1+q_0\ne0\) has at most \(N-|P_0|-|Q_1|\le \ell-2<m\) terms by (3), so has an affiliated inverse.
Cancelling in \((1-u)w=0\) yields \((1-u)(1+V)=0\).
The sign twist negates both \(u,V\), so \((1+u)(1-V)=0\) as well.
Subtraction gives \(V=u\).
Hence \(p_1+q_1=(1+u)p_1\) is a nonzero vector in \(A\) on at most \(N-|P_0|-|Q_0|<m\) points, a contradiction.

Suppose instead that \(w\) has just one nonzero coordinate in \(M\).
Interchange \(p,q\) if necessary, so
\[
            p=p_0+z+p_1,\qquad q=q_0+q_1,
\]
where \(z\) is a nonzero scalar times a group element at weight \(\alpha\in(0,1)\).
Both (8) for \(y=w\) and \(up=q\) persist under this interchange.
In \(p^*p=q^*q\) the only contributions at positive weight differences strictly below one are \(p_0^*z\) at \(\alpha\) and \(z^*p_1\) at \(1-\alpha\).
Neither vanishes, so \(\alpha=1/2\) and
\[
                 p_0^*z+z^*p_1=0,\qquad
                 pz^{-1}=1+p_0z^{-1}-(p_0z^{-1})^* .
\]
The last element has real part one and is invertible in \(C_r^*(H)\) by continuous functional calculus for its skew-adjoint part.
Consequently \(u=qp^{-1}\) and \(\pi=(1+u)/2\) belong to \(C_r^*(H)\).
This contradicts \(\tau(\pi)=1/2\) by [the integral trace statement used in C1098](Yin_C_A1098_v1.md#recovering-a-projection-on-cyclic-cosets), applicable since \(H\) is countable, torsion-free and amenable.

This proves that every nonzero \(w\) has at least two nonzero coordinates in \(M\).
In particular \(M\ne\varnothing\) and restriction to \(M\) with any single site deleted is injective on \(W\).
Thus \(|M|\ge d+1\).
Adding (3) at both ends gives \(N\ge9d+3\), hence \(\ell=N-2d\ge7d+3\).
Using \(d\ge m-1-\ell\) gives \(8\ell\ge7m-4\), and combining \(\ell\ge7d+3\ge17\) with \(\ell\le m-3\) gives \(m\ge20\).

### Weights from the index-two subgroup

Put \(K:=\ker\chi\), let \(\varphi:K\rightarrow\mathbb Z\) be surjective and choose \(t\in H\setminus K\).
By [C1092](Yin_C_A1092_v1.md#consequences-of-least-support), \(H\) has finite abelianization.
Thus [the height calculation in C1098](Yin_C_A1098_v1.md#heights-and-the-distribution-of-the-unitary) gives a function \(\omega\) defined by \(\omega(k):=\varphi(k)\) and \(\omega(tk):=\varphi(k)\) on \(H\) with
\[
                   \omega(gh)=\chi(h)\omega(g)+\omega(h).
\]
In particular its restriction to \(F\) satisfies (2).
If it had constant values \(c_+,c_-\) on the two parities of \(F\), then
\[
           \omega(f f'^{-1})=\chi(f')(\omega(f)-\omega(f'))
                    \qquad(f,f'\in F)
\]
would be zero on even differences and \(c_--c_+\) on odd ones.
The same two values according to parity would hold on every product of differences by the displayed composition law.
But \(FF^{-1}\) generates \(H\) by [C1357 (4)](Yin_C_A1357_v1.md#deleting-coordinates), so \(\varphi\) would vanish on \(K\).
This contradiction verifies the required nonconstancy, including when \(F\) omits the identity.

## Scope for the zero-divisor question

Equation (2) is a finite linear test on the minimizing set.
A weight on \(S\) alone need not supply one on \(F\) by this argument.
The existence of a weight under the subgroup hypothesis does not require extending an arbitrary solution of (2) to \(H\).
When \(m\ge20\), even (4) leaves open whether the minimum can be smaller than \(m-2\).
Equality itself would still allow the original sign pair.

## Current assessment

[Selected decision](#decision-reviewed-extreme-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:10 |
| status | open |
| reason | The odd difference estimate, the ordered coset bounds and the obstruction at a single intermediate coordinate await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both unweighted restrictions, the four extreme sets, the intermediate coordinates, the rank bound and the sufficient hypothesis for a weight. |
| argument | [Argument](#argument) | Odd differences and cyclic cosets, ordered columns, mixed identities, the intermediate coordinate arguments and the height on the generating differences. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Extra weight hypothesis and the surviving minima. |
| dependency | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Minimization, multiplicities, restriction ranks, small supports, the projection boundary and generation by the left differences. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The half-rank sign decomposition, finite abelianization and the finite kernel criterion over the amenable subgroup. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Coset compression, the integral trace on projections, the two-level argument and the height from the index-two subgroup. |
| dependency | [BPS12, p. 2](../literature/pdf/BPS12--arxiv-v1.pdf#page=2) | Estimates (4) and (5) for finite subsets of a torsion-free group, with the cyclic exception in (5) handled separately. |
| support | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Comparison of the orientations in the two product estimates. |

### Decision reviewed-extreme-levels

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:39 |
| status | proved |
| reason | I accept the overlap and mixed identities and the count of intermediate coordinates. The stronger lower bound requires variation within one parity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both unweighted restrictions, the four extreme sets, the intermediate coordinates, the rank bound and the sufficient hypothesis for a weight. |
| argument | [Argument](#argument) | Odd differences and cyclic cosets, ordered columns, mixed identities, the intermediate coordinate arguments and the height on the generating differences. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Extra weight hypothesis and the surviving minima. |
| dependency | [C1357](Yin_C_A1357_v1.md#decision-reviewed-exterior-ranks) | Minimization, multiplicities, restriction ranks, small supports, the projection boundary and generation by the left differences. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The half-rank sign decomposition, finite abelianization and the finite kernel criterion over the amenable subgroup. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Coset compression, the integral trace on projections, the two-level argument and the height from the index-two subgroup. |
| dependency | [BPS12, p. 2](../literature/pdf/BPS12--arxiv-v1.pdf#page=2) | Estimates (4) and (5) for finite subsets of a torsion-free group, with the cyclic exception in (5) handled separately. |
| support | [C103 v2](Yin_C_A0103_v2.md#torsion-free-product-sets-and-coset-regularity) | Comparison of the orientations in the two product estimates. |
| review | [R1317](../audits/reviews/Yin_R_A1317_v1.md#finding) | The unweighted restrictions, extreme levels, weight criterion and conditional lower bound. |
