---
author: Yin
---

# Two off-diagonal equations on the same endpoint window and several open coefficients on one centralizer

## Statement

In a proposed complete traceless system, the two affine off-diagonal identities bound the two diagonal coefficient vectors on a common finite window by their distances to two finite-dimensional subspaces.
For any real weight on that window, the norm of the weighted product of the two subspace projections bounds the cross term as in (1).
For the complement of a path label's centralizer, a weighted sum of these constraints gives the finite test (4) for any finite orthonormal family of central coefficients.
The equal-reference-lift correction in the signed return cancels in that comparison.
Examples below give orthogonal small singular subspaces on one window and a strict exclusion using three open coefficients on a nonabelian intersection.

## A finite upper bound from the two opposing rows

Use adapted coordinate anchors \(e_i\) on the two sides of the [constant identities](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors).
They can be different coordinate columns in the two ambient spaces.
In the original group write \(P_n=(I-AA^*/L)^n,\ Q_n=(I-B^*B/L)^n\), with one scale \(L\) greater than the squared coefficient norm sums specified in the [mixed heat test](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover).
Write \(d_i=e_i^*P_{2n}e_i\), \(b=e_1^*P_{2n}e_2\), and \(y_j=e_j^*Q_n\).
For \(i\ne j\) put
\[
 \delta_{ij}=\sqrt{L/(2n+1)}(\|U_{ij}\|_{\rm HS}+\|V_{ij}\|_{\rm HS})
\]
using any constant solutions of \(e_i e_j^*=A U_{ij}+V_{ij}B\).
Then \(\|d_i y_j\|_2\le\delta_{ij}\), with the sum of squared entry norms used for a row.
Indeed \(P_n e_i e_j^*Q_n=P_n A U_{ij}Q_n+P_n V_{ij}B Q_n\) has this bound by the two heat estimates \(\|P_n A\|,\|B Q_n\|\le\sqrt{L/(2n+1)}\).
Left multiplication by the contraction \(e_i^*P_n\) gives the assertion with the complete opposing row \(y_j\).

Choose one finite set \(W\subset G\) of original endpoints for both diagonals and let \(x_i=1_W\widehat d_i\), \(t_i=\|1_{G\setminus W}\widehat d_i\|_2\), where the indicator multiplies Fourier coefficients.
In the following numerical matrices the inner product is conjugate linear in its first entry.
Let \(M_i\) send a scalar vector supported in \(W\) to the coefficient rows of its right product by \(y_{3-i}\), using every product endpoint and every output coordinate.
Since right multiplication by \(y_j\) has norm at most one, \(\|M_i x_i\|_2\le\delta_{i,3-i}+t_i\).
For a threshold \(\sigma_i>0\) let \(F_i\) be the spectral projection of \(M_i^*M_i\) for \([0,\sigma_i^2]\) and put
\[
  s_i=\min\{\|x_i\|_2,(\delta_{i,3-i}+t_i)/\sigma_i\}.
\]
The complementary spectral estimate gives \(\|(I-F_i)x_i\|_2\le s_i\).
For any real multiplier \(R\) on the original endpoints with \(\|R\|_\infty\le1\), denote its restriction to \(W\) by \(R_W\).
Then
\[
 \left|\langle\widehat d_1,R\widehat d_2\rangle\right|
 \le U(R):=
   \|F_1 R_W F_2\|\,\|x_1\|_2\|x_2\|_2
   +s_1\|x_2\|_2+s_2\|x_1\|_2+t_1t_2.                      \tag{1}
\]
In fact split the window pairing into the pairing of the two projected vectors, the pairing of \((I-F_1)x_1\) with \(R_W x_2\), and the pairing of \(F_1x_1\) with \(R_W(I-F_2)x_2\).
Cauchy--Schwarz on the common complementary window gives the last term.
Taking \(W\) to contain both entire finite supports makes both tail terms \(t_i\) zero.
The middle operator norm uses both off-diagonal equations on precisely the same coordinates.

For a subgroup \(J\le G\) containing the two required complementary support projections in \(\mathcal N(J)\), put \(C=J\cap C_G(h)\) and \(S=J\setminus C\).
The [four-way intersection](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) and \(J=G\) are two admissible choices.
Set \(\eta=\operatorname{Re}\langle\widehat d_1,1_J\widehat d_2\rangle\).
Let \(H\to G\) be the marked reference obtained by imposing the maximal root of one known relation as in the [relative bound](Yin_C_A0361_v1.md#statement), and let \(\pi\) denote this map.
Write \(l_i(v)\) for the coefficients of the same diagonal polynomial in \(H\).
The signed sum over different reference lifts is
\[
 N_S=-\operatorname{Re}\sum_{\pi(v)=\pi(w)\in S,\ v\ne w}
                    \overline{l_1(v)}\,l_2(w)
     =-\operatorname{Re}\langle\widehat d_1,1_S\widehat d_2\rangle+B_S,
 \quad B_S=\operatorname{Re}\sum_{\pi(v)\in S}\overline{l_1(v)}l_2(v).
\]
For every \(0\le\lambda\le1\), (1) gives
\[
 N_S\le U(1_S-\lambda 1_J)-\lambda\eta+B_S.                    \tag{2}
\]
All the endpoint lists in these formulas are finite at the chosen \(n\).
For \(R=-1_C\), which occurs at \(\lambda=1\), comparison with the positive centralizer lower bound below eliminates \(\eta\) and \(B_S\) exactly.
In particular this test needs no rate of projection convergence on the original group.

## Several open coefficients against the same negative sum

Let \(D_1,D_2,T\) be the diagonal and upper off-diagonal entries of the limiting anchor projection, and write \(E_C\) for subgroup expectation.
For either the limiting compression or a finite positive heat compression, write its entries as \(a_1,a_2,u\).
Let \(f_1,\ldots,f_m\) be orthonormal in the scalar group \(L^2\) norm and bounded and central in \(\mathcal N(C)\).
Then
\[
  \sum_{j=1}^m|\tau(f_j^*u h^{-1})|^2
     \ \le\ \tau(E_C(a_1)E_C(a_2)).                               \tag{3}
\]
For finite calculations one may take central group elements or normalized sums over finite conjugacy classes in \(C\).
To prove (3), conjugate the two-by-two compression by \(\operatorname{diag}(1,h)\) and condition onto \(C\).
Its positive diagonal entries are \(A_C=E_C(a_1), B_C=E_C(a_2)\), and its upper corner equals \(A_C^{1/2}V B_C^{1/2}=E_C(u h^{-1})\) for a contraction \(V\), as in the [single coefficient bound](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer).
For each central \(f\) in the span of the test list, trace duality and Hölder give
\[
 |\tau(f^*u h^{-1})|
 \le\|f^* B_C^{1/2} A_C^{1/2}\|_1
 \le\|f\|_2\,\tau(A_C B_C)^{1/2}.
\]
Dualizing on this finite-dimensional span proves (3).
In particular, taking distinct \(z_j\in Z(C)\) sums the squared coefficients at all the original open endpoints \(z_j h\).

Write \(p_n=\sum_j|\tau(f_j^* b h^{-1})|^2\).
Applying (3) to the finite heat compression gives \(N_S\ge p_n-\eta+B_S\).
Thus the two formal equations at exponent \(2n\) require
\[
          p_n\le U(1_S-\lambda 1_J)+(1-\lambda)\eta.               \tag{4}
\]
At \(\lambda=1\) the right side is \(U(1_C)\).
This version uses the two small singular subspaces and only the centralizing endpoints in their overlap.
No estimate on the absolute size of the discarded equal-lift term enters (4).

For a complete system the [complementary supports](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) imply that the limiting \(J\) trace is zero.
Consequently (3) bounds the limiting negative sum on \(S\) below by the sum of the squared open coefficients.
Suppose column errors for \(P_{2n}\) at the two anchors are bounded by \(r_1,r_2\) as in the [finite projection test](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns).
Bessel on the orthonormal group vectors \(f_j h\) bounds the Euclidean norm of the entire open coefficient error by \(\min(r_1,r_2)\), independently of \(m\).
Replacing the two diagonals costs at most \(r_1+r_2\).
In particular another necessary finite test is
\[
  \left(\sqrt{p_n}-\min(r_1,r_2)\right)_+^2
       \le U(1_S-\lambda 1_J)-\lambda\eta+r_1+r_2 .               \tag{5}
\]
One may replace the upper bound \(U(1_S-\lambda 1_J)-\lambda\eta\) by the directly evaluated \(-\operatorname{Re}\langle\widehat d_1,1_S\widehat d_2\rangle\).
The tests do not assert that the finite upper bound is always smaller than the required lower bound.

## A strict improvement from using both small singular subspaces

For a finite window calculation let \(c t c^{-1}=t^{-1}\) with \(t,c\) infinite order, and take the column \(v=(1-t,c(1+t))^{\mathsf T}\).
It satisfies \(v^*v=4\).
Use \(B=v^*\) and \(L>16\), so \(Q_n=Q+\alpha^n(I-Q)\) for \(Q=I-vv^*/4\) and \(\alpha=1-4/L\).
The two diagonals of \(Q_{2n}\) have constant term \(a=(1+\alpha^{2n})/2\) and coefficients of opposite signs of modulus \(b_0=(1-\alpha^{2n})/4\) at \(t^{\pm1}\).
The two full-row convolution Grams \(M_i^*M_i\) are the compressions of right multiplication by these two diagonals, in the opposite index order.
On the window \(W=\{1,t^3,t^4,t^{-3},t^{-4}\}\), both consist of one scalar \(a\) at the identity and two two-square blocks with diagonals \(a\) and off-diagonals \(b_0\) or \(-b_0\).
Choose \(a-b_0<\sigma_i^2<a\) in both tests and \(R=1_{W\setminus\{1\}}\).
One low singular subspace is generated by differences on the adjacent pairs, and the other by their sums.
Hence \(\|F_1R_W\|=\|R_WF_2\|=1\), whereas \(\|F_1 R_W F_2\|=0\).
This strict improvement concerns the multiplier norm in (1) on the stated window.
The error and tail terms in (1) also apply to any proposed left data.

## A negative sum exceeding each separate requirement but smaller than their sum

Let \(G=(F(a,b,t)\rtimes\langle c\rangle)\times\langle z\rangle\), where \(c,z\) have infinite order and the action of \(c\) fixes \(a,b\) and inverts \(t\).
This group is torsion-free, as seen by projection onto \(\langle c,z\rangle\) with free kernel.
Let \(u=(1-z/2,\ c(1+t)(z-1/2))^{\mathsf T}\).
Over \(G\) take \(A\) with columns \(u,u+ua,u+ub,u+uab\) and \(B=A^*\).
Mark the group elements in their expanded supports and their inverses, adjoining \(a,b,t,c,z,ab\) if absent.
Use one marking position for each distinct nonidentity element, and in forming the two formal affine matrices use the position representing each actual monomial in an entry.
Impose only the primitive relator identifying the position for \(ab\) with the product of the positions for \(a,b\).
The reference group \(H\) is free on the remaining positions.
Inverse positions are independent generators there whenever the chosen relation does not identify them.

The first two anchor rows and the first two anchor columns are the whole ambient anchor spaces.
At the original group, the loop-label groups at anchor one of both graphs are \(I=F(a,b,t)\times\langle z\rangle\).
Indeed all first-row labels belong to \(I\) and all second-row labels belong to \(cI\).
Parallel terms at the first anchor give \(z,a,b\) and the first column supplies the loop of label \(c^{-1}(ct)=t\) by visiting the second anchor and returning through the identity label.
The adjoint pencil gives identical paths on the other graph.
The common open coset is \(Ic^{-1}\), since the first column has the term 1 above and \(c\) below.
Thus \(J=I\), as \(c\) normalizes \(I\).

Both reference regular kernels used in the heat tests vanish.
In fact take the first and third columns of \(A_H\).
All four entries of this two-square submatrix are nonzero in the free-group division closure, and the position for \(ctzb\) occurs only in its bottom right entry with nonzero coefficient.
If the rank were one, that entry would equal the product of the bottom left entry, the inverse of the top left entry and the top right entry in that order.
The character taking the free generator for \(ctzb\) to \(-1\) and all others to \(1\) induces a trace-preserving automorphism of the regular algebra multiplying each word by its character.
It extends to affiliated inverses, fixes the proposed Schur product and changes the bottom right entry by a nonzero group-ring monomial.
This contradiction gives regular row rank two.
The transposed two-square submatrix of \(B_H\) satisfies the same pivot argument with the independent position for \((ctzb)^{-1}\), so \(B_H\) has regular column rank two.
The division-ring input here is just integrality for the free reference group as used in the [marked cover test](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound).

Over \(G\), the two kernel projections are \(P=Q=I-u(u^*u)^{-1}u^*\).
The scalar \(u^*u=|1-z/2|^2(3+t+t^{-1})\) is at least \(1/4\).
The first column \(u\) gives \(AA^*\ge uu^*\ge(I-P)/4\), and \(B^*B=AA^*\).
Put \(k=(3+t+t^{-1})^{-1}\) and \(\phi=(z-1/2)/(1-z/2)\).
This \(\phi\) is unitary.
Direct multiplication gives
\[
             D_1=1-k,\qquad D_2=k,\qquad
             T=-\phi^*(1+t^{-1})k c^{-1}.
\]
The regular trace on each of \(\langle t\rangle,\langle z\rangle\) is Haar.
The coefficients of \(k\) are \(k_j=q^{|j|}/\sqrt5\) at \(t^j\), where \(q=(\sqrt5-3)/2\), as one verifies by convolution with \(3+t+t^{-1}\).
The limiting traced Gram on each graph has diagonal \((1-1/\sqrt5,1/\sqrt5)\) and zero off-diagonals.
Consequently both relative heat matrices dominate \(I_2/5\) at every sufficiently large common order after subtracting the reference contributions.

Every nonzero Fourier coefficient of \(T\) is at some \(h'=t^j z^\ell c^{-1}\), and every such \(h'\) inverts \(t\).
The only element of \(\langle t\rangle\) that centralizes \(h'\) is the identity.
On either graph the total negative signed contribution on \(J\setminus C_G(h')\) is therefore
\[
     V=\sum_{j\ne0}|k_j|^2=\frac{3}{5\sqrt5}-\frac15
       =\frac{2}{\sqrt5}\, D,\qquad
       D=\left(\frac{1-1/\sqrt5}{2}\right)^2 .
\]
Here \(\|k\|_2^2=3/(5\sqrt5)\) follows by summing the geometric series.
For each diagonal polynomial, the reference norm tends to zero and the original coefficients converge in group \(L^2\).
It follows by Cauchy--Schwarz that the sum over distinct reference lifts on this same set tends to \(V\).
The largest modulus of a coefficient of \((1+t^{-1})k\) is \(\sqrt D\), attained at \(1,t^{-1}\), by the formula for \(k_j+k_{j+1}\).
The coefficients of \(\phi\) at \(1,z,z^2\) are \(-1/2,3/4,3/8\), and the succeeding ones are halved at each step.
Thus every individually tested common open label requires at most \(9D/16<V\).
For \(h=c^{-1}\) put \(C=J\cap C_G(h)\).
Since \(z\) lies in the center of \(C\), the three orthonormal tests \(1,z^{-1},z^{-2}\) in (3) sample \(h,z^{-1}h,z^{-2}h\).
Their squared open coefficients sum to \(61D/64>V\).
The signs and the strict gap persist in the finite exclusion (5) with the directly evaluated negative sum.
Indeed \(\|P_{2n}-P\|,\|Q_{2n}-Q\|\le(1-1/(4L))^{2n}\), a common bound tending to zero, and the three finite open coefficients and the folded diagonals converge.
At every sufficiently large common order the three-label test therefore excludes these data while the two positive return matrices pass and the original negative mass strictly exceeds every separate open-coefficient requirement.
The uniform upper bound for the separate finite open coefficients follows from group \(L^2\) convergence.
In fact every possible finite open label is \(h'=wz^\ell c^{-1}\) in the coset \(Ic^{-1}\), with \(w\in F(a,b,t)\).
For \(m\ne0\) it conjugates \(t^m\) to \(w t^{-m}w^{-1}\), whose \(t\)-coordinate in the free abelianization is \(-m\).
Thus the limiting diagonal mass off its centralizer equals \(V\) on the whole coset, even when its limiting open coefficient vanishes.
The error on every one of these sets is bounded uniformly by the sum of the two original column errors and, for the equal-lift correction, by the product of the two reference diagonal norms.
This is an example of finite marked pencils tested by the necessary conditions.
In particular the scalar supports of the two positive diagonals are both full, whereas the complete commutator system requires complementary half supports.

## Assessment history

### Decision a-common-window-and-several-central-open-coefficients

| Field | Value |
| --- | --- |
| date | 2026-11-28T15:24 |
| status | proved |
| reason | The two singular subspaces bound a signed sum on one window. Several open coefficients can require more negative mass than every single coefficient separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two singular subspaces bound a signed sum on one window. Several open coefficients can require more negative mass than every single coefficient separately. |
| argument | [A finite upper bound from the two opposing rows](#a-finite-upper-bound-from-the-two-opposing-rows) | Finite singular projections, window tails and the exact equal-lift term. |
| argument | [Several open coefficients against the same negative sum](#several-open-coefficients-against-the-same-negative-sum) | Bessel's inequality on central coefficients and both finite comparisons. |
| argument | [A strict improvement from using both small singular subspaces](#a-strict-improvement-from-using-both-small-singular-subspaces) | A window with orthogonal small subspaces on the selected coordinates. |
| argument | [A negative sum exceeding each separate requirement but smaller than their sum](#a-negative-sum-exceeding-each-separate-requirement-but-smaller-than-their-sum) | One nonabelian example with a strict comparison uniform on the entire open coset. |
| dependency | [Lifting the three witnessed tensors](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | The two finite affine multiplier equations. |
| dependency | [A finite signed return beyond the cover](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | Uniform heat bounds on a fixed affine identity and a common scale. |
| dependency | [A trace bound on the centralizer](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) | Conditional positivity and the complementary anchors on the four-way intersection. |
| dependency | [Statement](Yin_C_A0361_v1.md#statement) | Removing the maximal root of a known relation in the marked reference group. |
| dependency | [The diagonal difference pairs opposite paths](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | Shared support projections and the two open coefficients. |
| dependency | [A finite exclusion from bounds on the two projection columns](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns) | Finite approximation errors at the two original anchors. |
| dependency | [Two dual columns and the finite matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) | Reference suppression, the two positive cutoffs and dual Gram normalization. |
| review | [A common window and several central open coefficients](../audits/reviews/Yin_R_A0248_v1.md#a-common-window-and-several-central-open-coefficients) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-a-common-window-and-several-central-open-coefficients)
