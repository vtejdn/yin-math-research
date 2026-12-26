---
author: Yin
---

# Projected Moore–Penrose inverses and a column estimate from one cofactor

<a id="statement"></a>
## Fixed probes on a family of finite samples

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) it is useful to compare projected solutions on different samples without using inverses of principal deletions.
We prove the following two facts.

* The [square system](#pencil) realizes (2) exactly with fixed input and output maps across a family with three specified dimensions.
  Its determinant is a level-independent nonzero multiple of the characteristic determinant, and a letter change acts on just the indicated physical channels.
* For **any** two invertible matrices differing by a change at a second site as below, [the derivative test](#derivative) gives (4) and [the paired identity](#paired) with boundedly many deletions and common constraints.
  It only assumes the specified responses on the surviving directions.
  We include the [selection of a primary cube](#selection) controlling both normalized maxima.

The first fact permits arbitrary rank deficiencies of the denominator.
The second is a deterministic implication, with no assertion here that every set of data has the specified responding directions.

<a id="argument"></a>
<a id="pencil"></a>
## A square system for the oblique projections

Use [the middle system](Yin_C_F0621_v1.md#border) at each size for a fixed realization with orders \(m,q\), \(p=m+q\), and \(n\) sites.
Here \(K=\ker Q,\ L=\ker Q^*\) in the two-sided border construction.
Take any set \(O_1\) of sites for the test and write \(\mathcal E=(\mathbb C^{O_1})^p\), embedded in the full \(p\) channels.
Let \(I\) denote that embedding and \(I^*\) restriction.
Parameters common to a family of samples are the set \(O_1\) and three integers
\[
  k=\dim K=\dim L,\quad
  d_X=\dim I^*\mathcal D\ker Q_b^*,\qquad d_Y=\dim I^*\mathcal D\ker Q_b ,
\]
where \(K=\ker Q,\ L=\ker Q^*\), \(Q_b\) denotes \(p q\) copies of \(Q\), and \((\mathcal D w)_a=\sum_{l=1}^q(w_{al})_l\).
Write \(X_1,Y_1\) for the corresponding image spaces in \(\mathcal E\) and \(d=p q k\).
This permits changes of all kernel spaces and uses only \(n^{O(1)}\) joint labels.
On \(k=o(n)\) we have \(d=o(n)\).
Use \(E=UV^*\) from the cited middle system with independent Gaussian columns and the transverse choices below, each fixed across the family.
All Gaussian entries here are independent centered circular complex variables of second absolute moment \(1/n\), independent of the family being tested.
All almost sure rank assertions permit any finite number of samples and all the choices of sites and dimensions using fresh or shared matrices of the indicated laws, subject to independence within each system.
Choose independent Gaussian matrices \(G_X:\mathbb C^{d_X}\to\mathcal E,\ G_Y:\mathbb C^{d_Y}\to\mathcal E\), each with independent circular complex entries of second absolute moment \(1/n\).
Let \(P_X,P_Y\) denote the projections onto \(X_1^\perp,Y_1^\perp\) in \(\mathcal E\) along the ranges of \(G_X,G_Y\) respectively.
The indicated decompositions are direct almost surely, even for any finite list of samples independent of the Gaussians.
For the original sample, the norms of the projections are at most \(n^{C_B}\) with failure \(O(n^{-B})\) for each fixed \(B\).
Indeed the projection of \(G_X\) onto \(X_1\) in orthonormal coordinates is a \(d_X\)-square Gaussian of the same variance.
For each column, condition on the others and measure distance to their span.
The probability that the distance is below \(r\) is at most \(nr^2\) by integrating one complex Gaussian coordinate.
An input unit vector has a component of modulus at least \(1/\sqrt{d_X}\), so the least stretch is bounded below by the least column distance divided by \(\sqrt{d_X}\).
Use a union bound, the Frobenius second moment for the original Gaussian matrix and the formula for the projection.
The same reasoning applies to \(G_Y\), and dimension zero requires no estimate.

Take four independent further Gaussian column matrices \(S_w,S_\xi,T_w,T_\xi\) in the \(Q_b\) space of respective widths
\[
                         d,\quad d-d_Y,\quad d-d_X,\quad d .
\]
For \(f\in\mathcal E\) consider the following square system with unknowns \(x=(r,c,u),w,\xi,a,b,b'\).
Here \(J_c\) is the inclusion of the middle group, and \(G_z\) denotes the middle inverse independent of the border.
\[
 \begin{split}
        H_E x +J_c I G_Y a &= J_c I f,\\
        Q_b^* w+S_w b &=0,\\
        Q_b^*\xi +\mathcal D^* I G_Y a+S_\xi b'
                                      &=\mathcal D^* I f,\\
        G_X^* I^*(c+\mathcal D w)&=0,\qquad
                   T_w^* w=0,\qquad T_\xi^*\xi=0 .                   \tag{1}
 \end{split}
\]
The three extra variable groups have total width \(d_Y+d+(d-d_Y)=2d\).
The three additional equation groups have total width \(d_X+(d-d_X)+d=2d\).
Denote the matrix by \(\mathscr L_z\), its right side by \(J_f f\), and read the output by \(J_g^*(x,w,\xi,a,b,b')=I^*(c+\mathcal D w)\).
In particular \(J_f,J_g\) are common across the family.

The projection of \(S_w\) onto \(\ker Q_b\) is onto, forcing \(b=0\) in (1).
The projection of \(S_\xi\) there is complementary to the range of \(\pi_{\ker Q_b}\mathcal D^* I\), which has rank \(d_Y\).
Thus \(b'=0\), and \(\pi_{\ker Q_b}\mathcal D^* I(f-G_Y a)=0\), equivalently \(f-G_Y a=P_Y f\).
The remaining freedom in \(\xi\) is removed by \(T_\xi^*\).
For \(z\) off the finite spectrum, \(H_E x=J_c I P_Y f\) has a unique solution with \(c=G_z I P_Y f\).
On \(\ker Q_b^*\), the gauge \(T_w^*\) is an isomorphism on the kernel of \(I^*\mathcal D\) in that space.
Therefore \(I^*\mathcal D\) maps \(\ker Q_b^*\cap\ker T_w^*\) bijectively onto \(X_1\).
The constraint with \(G_X^*\) determines the unique \(w\) giving \(I^*(c+\mathcal D w)=P_X^*I^*c\).
All transversality assertions hold with probability one by projecting the fresh Gaussian columns onto fixed finite-dimensional spaces, conditionally on the samples.
It follows that the square system is invertible there, with
\[
           J_g^* \mathscr L_z^{-1} J_f=P_X^* I^*G_z I P_Y =:\mathcal B_z.
                                                                         \tag{2}
\]
The three groups involving \(\xi,a,b'\) and \(T_\xi\) form a square system independent of \(z\), solved first.
The square system for \(w,b\) and its last two constraints is solved after the middle equation and is also independent of \(z\).
By ordering the equations in this way, the determinant of \(\mathscr L_z\) is a nonzero constant times \(\det(R-z)\) by the border calculation.
The constant may vary with the sample.

For the adjoint equations, use the source \(J_g g\).
The \(w,\xi\) groups have exchanged roles, with \(Q_b\) in place of \(Q_b^*\), and with \(S_w,T_\xi\) exchanged and \(S_\xi,T_w\) exchanged.
Thus the middle system uses \(H_E^*\) with source \(J_c I P_X g\).
More explicitly the physical right columns \(x,w,\xi\) and left columns \(x',\zeta,\widetilde w\) solve
\[
 \begin{split}
       H_0 x &=J_c I P_Y f,\quad Q_b^*w=0,\quad Q_b^*\xi=\mathcal D^* I P_Y f,\\
       H_0^* x'&=J_c I P_X g,\quad Q_b\zeta=\mathcal D^* I P_X g,\quad Q_b\widetilde w=0 .
 \end{split}
\]
In fact the border acts by zero on the solution for a middle source by the [kernel calculation](Yin_C_F0621_v1.md#border), and the same follows by exchanging the two kernels for the adjoint.
The middle components are \(G_z I P_Y f,\ G_z^* I P_X g\).
The norms of \(I^*(c+\mathcal D w)\) and \(I^*(c'+\mathcal D\widetilde w)\) are bounded by \(\|\mathcal B_z\|\|f\|\) and \(\|\mathcal B_z\|\|g\|\), respectively, by (2).

The coefficient of an interior letter change is exactly that of
\(\mathcal H=H_0\oplus Q_b^*\oplus Q_b^*\), of channel order \(D_0=p+2q+2p q^2\), extended by zero on all additional coordinates.
All the supplementary matrices are fixed when the labels are the same.
Every minor of \(\mathcal B_z\) multiplied by \(\det\mathscr L_z\) is polynomial in \(z\) of degree \(O(n)\) by the [complementary minor identity](Yin_C_F0506_v1.md#inverse) and Cauchy–Binet.
This applies also to individual entries of either full solution matrix, using ordinary transposes for holomorphic left solutions.

<a id="derivative"></a>
## Using the full inverse at the initial corner

Let \(L_s,L_t\) be any two invertible matrices of the order of (1) at a level \(z\), with inverses \(Z_s,Z_t\).
The calculation also applies to unrelated invertible matrices of any common order.
Use channel inclusions \(I_h,I_i\) at a primary site \(h\) and a second site \(i\), of fixed width \(D_0\), and the corresponding extractions \(\pi_h,\pi_i\).
Assume
\[
       L_t-L_s=I_i u+v_0\pi_i,\qquad
       L_a(y)=L_a+I_h\alpha(y)+\beta(y)\pi_h,\quad a=s,t ,
\]
where \(\alpha,\beta\) are linear in \(b\) scalar variables without constant terms.
Write \(\Delta(y)=I_h\alpha(y)+\beta(y)\pi_h\).
Use one column \(f\) and one row \(g\) of compatible dimensions, for instance a column of \(J_f\) and a row of \(J_g^*\).
Write
\[
     F(y)=\frac{\det L_s(y)}{\det L_s},\qquad
     P(y)=\frac{g\operatorname{adj} L_s(y) f}{\det L_s}.
\]
Suppose \(\max_\square |F|\le M_0,\ \max_\square |P|\le M_1\) on the Boolean cube, so \(M_0\ge1\) and \(M_1\ge |g Z_s f|\).

There is a list of boundedly many linear conditions \(\Gamma_t y=0\), specified by the primary changes, the two probes and \(Z_t\) alone, before the location and weights of the second change are used.
After deleting a bounded number of coordinates, every direction in that kernel satisfying
\[
        \alpha(y) Z_t I_i=a_0 b_0^{\mathsf T},\qquad
        \alpha(y) Z_t v_0=0,\qquad
             \pi_i Z_t\beta(y)=0,\qquad u Z_t\beta(y)=0               \tag{3}
\]
satisfies
\[
       |g Z_s I_h a_0|\ |b_0^{\mathsf T}u Z_s f|
                       \le C_b\|y\|\,(M_1+|g Z_s f|M_0).              \tag{4}
\]
All bounds on the list length and deletion count depend only on \(D_0\).
The constant can depend on \(b,D_0\).
There is no bound required on the two inverse norms.
No inverse after a principal deletion is used.
The second and fourth equations in (3) depend on the weights of the second change.
For a fixed finite menu of probes the common conditions and coordinate deletions can be combined at a cost proportional to the menu size.

To see this form
\[
       V(y)=\begin{pmatrix}\alpha(y)\\\pi_h\\g\end{pmatrix},
       \qquad U(y)=(I_h,\beta(y),f),\qquad
       H_a(y)=V(y)Z_a U(y).
\]
For \(D_\lambda=\operatorname{diag}(I_{D_0},I_{D_0},\lambda)\),
\[
 \det(I+D_\lambda H_s(y))
      =\frac{\det(L_s+\Delta(y)+\lambda f g)}{\det L_s}
      =F(y)+\lambda P(y)
\]
by the [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) and expansion in the rank-one increment.
Use the coefficient of \(\lambda^0\) and of \(\lambda^1\) as two polynomials in the entries of \(H_s\).
Each has ordinary degree at most \(2D_0+1\).

Write \(H_s=H_t+(H_s-H_t)\).
Use the square-free expansion of \(H_t\) on the corners, keeping its entire linear coefficient list among the constraints and writing \(B_t(y)\) for its square-free quadratic part, supported in the block \(\alpha Z_t\beta\).
Use the ordinary polynomial
\[
     H_s-H_t=V(y) Z_t(I_i u+v_0\pi_i) Z_s U(y)
\]
for the constant and quadratic terms.
For the linear terms coming from \(\alpha\) use this order, and for those coming from \(\beta\) use the other order \(V(y) Z_s(I_i u+v_0\pi_i) Z_t U(y)\).
These terms are polynomials in boundedly many linear forms of \(y\), even in the block with two varying arguments.
The number of entries needed in each factor is bounded in terms of \(D_0\).
No diagonal of the quadratic difference is placed among the linear forms.

Apply [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) with \(B_t\), all the specified linear forms and weighted degree \(2(2D_0+1)\).
Use common further deletions for the two polynomials.
Join the prescribed excluded forms of that result to the common linear list from \(H_t\) to obtain \(\Gamma_t\).
For \(y\) in the surviving kernel the differentiated entries now agree with the actual linear terms of \(H_s\).
Indeed the true linear entries of \(H_t\) vanish there, and in the block with both arguments varying there is no true linear term and the extra square-free reduction term has also been set to zero.
The constant entries have not changed.

Consequently \(|DF(0)[y]|\le C_b M_0\|y\|\) and \(|DP(0)[y]|\le C_b M_1\|y\|\).
Near zero we can differentiate \(P(y)=F(y)g L_s(y)^{-1}f\).
It follows that
\[
           |g Z_s\Delta(y) Z_s f|
                       \le C_b\|y\|\,(M_1+|g Z_s f|M_0).
\]
Since \(\alpha Z_t f=g Z_t\beta=0\) on the common kernel, (3) and both orders of the resolvent identity give
\[
       \alpha Z_s f=a_0 b_0^{\mathsf T}u Z_s f,\qquad
                          g Z_s\beta=0 .
\]
This proves (4).

<a id="paired"></a>
## If both orientations move

The derivative proof gives a further pair of estimates on the very same surviving directions.
Suppose
\[
             \alpha Z_t I_i=U,\qquad \pi_i Z_t\beta=V,\qquad
                   \alpha Z_t v_0=0,\qquad u Z_t\beta=0
\]
for arbitrary \(D_0\)-square matrices \(U,V\).
Then
\[
  \begin{split}
   |\operatorname{Tr}(U u Z_s I_h+\pi_h Z_s v_0 V)|
                     &\le C_b M_0\|y\|,\\
   |g Z_s I_h U u Z_s f+g Z_s v_0 V\pi_h Z_s f|
                     &\le C_b\|y\|\,(M_1+|g Z_s f|M_0).             \tag{5}
  \end{split}
\]
Indeed \(DF(0)[y]=\operatorname{Tr}(\alpha Z_s I_h+\pi_h Z_s\beta)\).
The common constraints kill \(\alpha Z_t I_h,\pi_h Z_t\beta,\alpha Z_t f,g Z_t\beta\).
The two orders of the resolvent identity give the displayed trace and the second contraction from the preceding estimate for \(g Z_s\Delta Z_s f\).
This also permits sums of rank-one targets, without changing the deletion or degree bounds.

<a id="selection"></a>
## Controlling both ratios on a smaller cube

Here is a simultaneous comparison useful with (4).
Suppose we start with \(b'=b L\) primary axes and want \(b\) axes, for fixed \(b,D_0\).
At a fixed level take the family \(L(y)=L(0)+\Delta(y)\) as above, invertible at all corners.
Use arbitrary finite lists of rows \(g\) and columns \(f\) fixed across the corners.
After grouping the axes and choosing the new base, the retained \(b\)-cube satisfies
\[
        M_0=1,\qquad
        M_1\le C_{b,D_0}
             \max_{g,f}|g L_{\rm base}^{-1}f|                       \tag{6}
\]
as valid upper bounds for every pair, with the normalization relative to \(L_{\rm base}\).
The transformation uses disjoint groups of axes and two distinct strings in each group.
The length \(L\) here can be chosen in terms of \(b,D_0\) only.

Indeed every entry \(g\operatorname{adj}L(y) f\) is a polynomial of degree at most \(2D_0\) in the primary variables.
It is a coefficient of the determinant with a fixed rank-one addition, and the column expansion cannot select more than \(2D_0\) columns from \(\Delta(y)\), of rank at most \(2D_0\) for each \(y\).
Choose an entry and corner of maximum modulus over the lists and corners, calling the maximum \(M\).
The case \(M=0\) needs only a determinant maximizer on any grouped cube.
Otherwise take \(b'\ge2D_0\).
Using orthonormal sign monomials on the Boolean cube, the supremum squared for this entry is at most \(D'\) times its mean square, with \(D'=\sum_{i=0}^{2D_0}\binom{b'}i\).
A fraction at least \(1/(2D')\) of corners therefore have modulus at least \(M/\sqrt{2D'}\).
As in [the grouping argument](Yin_C_F0571_v1.md#primary), the [box inequality](Yin_C_F0442_v1.md#box) gives probability at least \((1/(2D'))^{2^b}\) of such a cube from two independent uniform strings per group of \(L\) coordinates.
The probability of any repeated string within a group is at most \(b 2^{-L}\), smaller for some sufficiently large fixed \(L\).
Select the new base to maximize determinant modulus on this cube.
This gives \(M_0=1\), and dividing the maximum \(M\) by this determinant modulus gives the second bound with \(C_{b,D_0}=\sqrt{2D'}\).
Changing the bases and strings preserves linearity of the two increments about the new origin.
In particular for a selected \(g\) with \(|g Z_s I_h a_0|\ge c\max_{g',f'}|g' Z_s f'|>0\), (4) and (6) give \(|b_0^{\mathsf T}u Z_s f|\le C_b' \|y\|/c\) for the corresponding prescribed response and each tested \(f\).
This last implication uses only the one specified level and the first orientation of (3).

## Current assessment

[Selected decision](#decision-probes-reviewed)

## Assessment history

### Decision probes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:05 |
| status | open |
| reason | The fixed probes, derivative estimate and cube selection are submitted for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probes and responses](#statement) | All stated deterministic and Gaussian assertions, including the two estimates and the grouped cube. |
| argument | [Square system](#argument) | Whole proof, starting with common additional matrices across samples. |
| support | [Derivative](#derivative) | Linear conditions before the second site, deletions and coefficient estimate. |
| support | [Paired directions](#paired) | Trace and one cofactor for coupled targets. |
| support | [Maxima](#selection) | Simultaneous determinant and cofactor bounds after grouping. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [kernel calculation](Yin_C_F0621_v1.md#border) | Middle inverse and its equation on each rank stratum. |
| dependency | [complementary minor identity](Yin_C_F0506_v1.md#inverse) | Polynomial degree after multiplying by the characteristic factor. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | Rectangular identity for the low-rank increments. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | First derivatives after bounded deletions and common linear restrictions. |
| dependency | [the grouping argument](Yin_C_F0571_v1.md#primary) | Degree argument at simultaneous maxima. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Probability of a grouped Boolean subcube. |

### Decision probes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:14 |
| status | proved |
| reason | The independent review verifies the two projection systems and their exact middle block, the two ordered difference identities and the common cube bounds. The derivative estimate is conditional on the indicated prescribed values and does not guarantee their existence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probes and responses](#statement) | All stated deterministic and Gaussian assertions, including the two estimates and the grouped cube. |
| argument | [Square system](#argument) | Whole proof, starting with common additional matrices across samples. |
| support | [Derivative](#derivative) | Linear conditions before the second site, deletions and coefficient estimate. |
| support | [Paired directions](#paired) | Trace and one cofactor for coupled targets. |
| support | [Maxima](#selection) | Simultaneous determinant and cofactor bounds after grouping. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [kernel calculation](Yin_C_F0621_v1.md#border) | Middle inverse and its equation on each rank stratum. |
| dependency | [complementary minor identity](Yin_C_F0506_v1.md#inverse) | Polynomial degree after multiplying by the characteristic factor. |
| dependency | [rectangular determinant identity](Yin_C_F0591_v2.md#ratio) | Rectangular identity for the low-rank increments. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | First derivatives after bounded deletions and common linear restrictions. |
| dependency | [the grouping argument](Yin_C_F0571_v1.md#primary) | Degree argument at simultaneous maxima. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Probability of a grouped Boolean subcube. |
| review | [Independent review](../audits/reviews/Yin_R_F0628_v1.md#finding) | Independent review of the fixed projection probes, determinant and cofactor estimates and grouping of the two heights. |
