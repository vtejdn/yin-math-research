---
author: Yin
---

# Removing both leaf responses by a mixed derivative at a rank-one letter

<a id="statement"></a>
## A test on the original member with only two scalar constraints at a second center

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the [derivative test with fixed probes](Yin_C_F0624_v1.md#derivative).
At a rank-one letter one can avoid prescribing either of the two responses involving the changed leaves on the comparison member.
The price is a family of observations on the original member.
A mixed derivative supplies the needed coefficients of these observations.
No principal submatrix or kernel intersection is required to be invertible.

Here is a finite-dimensional statement with ordinary complex-linear rows.
Let \(L_s,L_t\) be invertible matrices of the same order, \(Z_a=L_a^{-1}\), \(f\) a column and \(g\) a row.
Use fixed columns \(E_h,E_i\) and rows \(R_h,R_i\).
Take a row \(u\) and column \(v\) with
\[
           L_t-L_s=E_i u+v R_i .
\]
Use \(p,b\) primary variables \(x\in\mathbb C^p,y\in\mathbb C^b\) on disjoint lists of axes and increments
\[
   D_x= E_h\alpha_x+\beta_x R_h,\qquad
   D_y= E_h\alpha_y+\beta_y R_h
\]
where each \(\alpha\) is row-valued and each \(\beta\) column-valued, linear in the indicated variables.
Write
\[
 \begin{split}
     F(x,y)&=\det(L_s+D_x+D_y)/\det L_s,\\
     P(x,y)&=g\operatorname{adj}(L_s+D_x+D_y)f/\det L_s,\\
     \gamma&=g Z_s E_h,\qquad \delta=R_h Z_s f,\qquad
                m= M_1+|g Z_s f|M_0 .
 \end{split}
\]
Suppose \(|F|\le M_0,\ |P|\le M_1\) on all Boolean corners, including the origin.

Use the following four common homogeneous conditions on \(x\), all from \(s\) alone,
\[
           \alpha_x Z_s f=g Z_s\beta_x=
                   \alpha_x Z_s E_h=R_h Z_s\beta_x=0.                  \tag{1}
\]
For \(\xi=(\xi_0,x)\) impose also
\[
     \delta R_i Z_s\beta_x=\xi_0 R_i Z_s f,\qquad
     \gamma\alpha_x Z_s E_i=\xi_0 g Z_s E_i .                          \tag{2}
\]
Use \(K_i\subseteq\mathbb C^{1+p}\) for the kernel of (1)–(2).
Only \(E_i,R_i\) vary there with the second center.
In particular \(K_i\) is independent of \(u,v,L_t\) once \(s\) and the primary data are given.
No lower bound on \(\gamma,\delta\) is assumed in the identities.

There are at most \(2p+C\) homogeneous scalar conditions on \(y\) from \(L_t\), the primary data and the probes alone, fixed before using \(E_i,R_i,u,v\).
There are at most \(C\) further deletions of \(y\) axes, which may depend on all the data.
Here \(C\) is an absolute constant.
For every remaining \(y\) satisfying those conditions, put
\[
                       a=\alpha_y Z_t E_i,\qquad c=R_i Z_t\beta_y .
\]
Then for all \(\xi\in K_i\),
\[
 \begin{split}
 \big| &\gamma a\, u Z_s(\xi_0 f-\delta\beta_x)
        + \delta c\,(\xi_0 g-\gamma\alpha_x) Z_s v\big|\\
       &\hspace{35mm}\le C_{p,b} \|y\|\|\xi\|\,m .                     \tag{3}
 \end{split}
\]
In particular a prescription \((a,c)=(1,0)\) leaves just the first observation, with no bound on \(\alpha_y Z_t v\) or \(u Z_t\beta_y\).
The opposite prescription leaves just the second.
The estimate also applies when the two responses cannot be selected separately.
We give a [test for the directions in this kernel](#directions) and [the precise occurrence in the projection system](#physical) below.

<a id="argument"></a>
## Two different derivative estimates

Use directional subscripts \(x,y\) for ordinary derivatives at zero and set
\[
                        B(x,y)=g(L_s+D_x+D_y)^{-1}f
\]
near zero.
We have \(P=FB\) there.
Both \(F\) and \(P\) have **total** degree at most two.
Indeed \(D_x+D_y\) has all its columns in the span of \(E_h,\beta_x+\beta_y\) at each pair of arguments.
In the determinant with a further term \(\lambda f g\), every group of terms using at least three columns from \(D_x+D_y\) vanishes by this rank bound.
The coefficients of \(1,\lambda\) give the two polynomials after normalization.
Since the \(x\) and \(y\) axes are disjoint, the mixed coefficients are unchanged on reducing squares to first powers at Boolean corners.
Equivalently each is an alternating sum of four corner values.
Consequently
\[
         |F_{xy}|\le4\sqrt{pb}\,M_0\|x\|\|y\|,\qquad
         |P_{xy}|\le4\sqrt{pb}\,M_1\|x\|\|y\| .
\]
Under (1), \(F_x=\operatorname{Tr}(Z_s D_x)=0\) and \(B_x=-g Z_s D_x Z_s f=0\).
Thus the product rule gives
\[
           |B_{xy}|\le 4\sqrt{pb}\,\|x\|\|y\|\,m .                     \tag{4}
\]

The first derivative in \(y\) alone needs a separate estimate.
Use the calculation in [the full-inverse proof](Yin_C_F0624_v1.md#derivative) up to its two first derivative bounds.
Here are the details to specify exactly which constraints occur.
With
\[
  V(y)=\begin{pmatrix}\alpha_y\\R_h\\g\end{pmatrix},\qquad
  U(y)=(E_h,\beta_y,f),\qquad H_j=V(y)Z_jU(y)\quad(j=s,t),
\]
the coefficients of \(1,\lambda\) in
\[
                  \det(I+\operatorname{diag}(1,1,\lambda) H_s)
\]
are \(F(0,y)\) and \(P(0,y)\) by the rectangular determinant identity.
Write \(H_s\) on the corners as the sum of the square-free expansion of \(H_t\) and the ordinary polynomial
\[
                  V(y)Z_t(E_i u+v R_i)Z_s U(y).
\]
The latter involves only an absolute number of linear forms by writing the two products of a column and row.
Do not reduce its squares.
Impose as common conditions that all linear coefficients of the square-free expansion of \(H_t\) applied to \(y\) vanish.
In particular
\[
           \alpha_y Z_t f=g Z_t\beta_y=
               \alpha_y Z_t E_h= R_h Z_t\beta_y=0 .
\]
The extra linear contribution from the diagonal of \(\alpha_y Z_t\beta_y\) vanishes too.

Apply [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) with the square-free quadratic part of \(H_t\) and the fixed number of linear forms just specified or used in the ordinary difference.
The weighted degree is at most six.
Add the excluded forms from the quadratic data to the common conditions and take its further deletions.
The derivative in the linear forms agrees with the ordinary first derivative on these directions, since the only discrepancy in the matrix derivative is the imposed diagonal contribution.
The constant terms are the actual ones at zero.
We get
\[
               |F_y|\le C_b\|y\|M_0,\qquad
               |P_y|\le C_b\|y\|M_1,\qquad
               |B_y|\le C_b\|y\|m.                                   \tag{5}
\]
Finally impose
\[
               \alpha_y Z_t\beta_x=\alpha_x Z_t\beta_y=0
                                      \quad\text{for all }x .          \tag{6}
\]
These last \(2p\) conditions concern only \(t\) and the primary data.
There is no need to change the estimates or the deletion count.

<a id="mixed"></a>
## The cancellation of the two unspecified responses

Put \(a'=\alpha_y Z_t v,\ c'=u Z_t\beta_y\).
The sign convention on \(L_t-L_s\) gives the two identities
\[
          Z_s-Z_t=Z_t(E_i u+v R_i)Z_s=Z_s(E_i u+v R_i)Z_t .
\]
Use the first for a varying row and the second for a varying column.
Since the \(t\)-terms with \(f,g\) vanish,
\[
 \begin{split}
        -B_y&=\gamma\alpha_y Z_s f+\delta g Z_s\beta_y\\
            &=\gamma (a u Z_s f+a' R_i Z_s f)
                       +\delta(c g Z_s v+c' g Z_s E_i).               \tag{7}
 \end{split}
\]
On (1) the mixed derivative is
\[
 \begin{split}
    B_{xy}
      &=g Z_s D_y Z_s D_x Z_s f +g Z_s D_x Z_s D_y Z_s f\\
      &=\gamma\delta(\alpha_y Z_s\beta_x+\alpha_x Z_s\beta_y)\\
      &=\gamma\delta(a u Z_s\beta_x+a' R_i Z_s\beta_x+
                       c\alpha_x Z_s v+c'\alpha_x Z_s E_i).            \tag{8}
 \end{split}
\]
Indeed \(D_x Z_s f=\delta\beta_x,\ g Z_s D_x=\gamma\alpha_x\).
The remaining terms with \(R_h Z_s\beta_x,\alpha_x Z_s E_h\) vanish, proving the second equality.
For the third use (6) and the two orders above.
Subtract (8) from \(\xi_0\) times (7).
By (2) both terms involving \(a',c'\) cancel.
Taking (4) and (5) gives (3).
In particular no bound on a product of an error and one of these two unspecified responses is needed.

<a id="directions"></a>
## The first coordinate of the direction space

Write
\[
                  U_i x=R_i Z_s\beta_x,\qquad
                  V_i x=\alpha_x Z_s E_i .
\]
Fix a set of centers and a positive tolerance \(\eta n\).
Suppose \(\gamma,\delta\ne0\) and on this set
\[
          |R_i Z_s f|\le H|\delta|,\qquad
                         |g Z_s E_i|\le H|\gamma| .                   \tag{9}
\]
Assume that for every additional common linear form \(r\) on \(\mathbb C^p\), at all but at most \(\eta n\) of those centers the map \((U_i,V_i)\) on (1) and \(rx=0\) admits a right inverse of norm at most \(K\).
The exceptional centers may depend on \(r\).
Then for every row \(\ell\) on the coefficient space with \(\ell e_0=1\),
\[
            \sup_{\xi\in K_i,\ \|\xi\|\le1}|\ell \xi|
                  \ \ge (1+2K^2 H^2)^{-1/2}                            \tag{10}
\]
at all but at most \(\eta n\) such centers, with \(e_0\) the first coordinate vector.
Indeed write \(\ell=(1,r)\) and solve with \(rx=0\) for the two values \(R_i Z_s f/\delta,\ g Z_s E_i/\gamma\).
Then \((1,x)\in K_i\) has norm at most \((1+2K^2 H^2)^{1/2}\), and its image by \(\ell\) is one.
This argument needs no bound on the other entries of \(\ell\).

If \(L_s\) is affine in a spectral parameter and has order \(O(n)\) and the probe and increment data are constant, the defining matrix of \(K_i\) can be taken polynomial of degree \(O(n)\) away from the finite spectrum whenever the determinant polynomial is nonzero.
Simply multiply (1) by \(\det L_s\) and (2) by its square.
In particular no polynomial dependence of the excluded \(y\)-forms, the deleted axes, or the prescribed \(y\) on the level is required.

<a id="physical"></a>
## A marked letter absent from the denominator

Use the [square projection system](Yin_C_F0624_v1.md#pencil) with physical coefficients \(\mathcal H_j\).
Suppose the marked letter has zero coefficient in the denominator \(Q\) and its coefficient in the numerator \(M_z\) has rank one.
It follows directly from the three blocks and the extra copies in that system that \(\mathcal H_j=d e^{\mathsf T}\), where the two nonzero constant vectors \(d,e\) are supported on the middle output and input channels respectively.
Write \(I_i,\pi_i\) for the corresponding physical inclusion and extraction.
Take \(E_i=I_i d,\ R_i=e^{\mathsf T}\pi_i\), and similarly at \(h\).
In a change on the star at \(h\), a leaf with oriented increment \(d_{hl}\) contributes \(d_{hl} R_l\) to \(\alpha\) and \(\overline{d_{hl}} E_l\) to \(\beta\).
Use the same convention for \(u,v\) in the second change, using \(i\) in place of \(h\).
The variables on Boolean axes are complexified after forming these increments.
This gives exactly the two rank-two changes of the statement.
The dimension labels and added slots stay fixed on variations confined to this letter when the site set and all additional matrices are fixed.

Assume the hypotheses of [the simultaneous prescription](Yin_C_F0631_v1.md#statement) for these systems.
Use [its Gaussian version](Yin_C_F0631_v1.md#gaussian) with disjoint nonempty changes on available leaves, bounded support and the indicated polynomial lower stretch for each list.
For each fixed member, except at an arbitrarily small fixed fraction of sites, that prescription gives the two scalar responses on the same list of axes for every fixed number of common conditions within its width bound.
Explicitly, take the drive matrices with one column \(d,e\) respectively.
On the input side of the right equations the lift of any middle vector occurs, since the single-column drive is nonzero and supported in the middle.
Composition with \(e^{\mathsf T}\) gives all scalar values by a fixed bounded lifting on regular compacts.
For the transpose use the input lift on that side and \(d^{\mathsf T}\).
Thus for the \(x\) axes one can use \(p\ge2D_0+5\) for (1) and the additional form in (10), where \(D_0\) denotes the physical channel order.
For the \(y\) axes take \(b\ge 2D_0+2p+2C\), increasing the constant \(C\) in the statement if necessary.
This permits \((a,c)=(1,0)\) even after every specified deletion of at most \(C\) of those axes, by a finite union with smaller exceptional fractions.
The right inverse costs in both cases are at most \(\exp(C'(\log n)^3)\) eventually almost surely on the permitted regular compact sets.
For (10) the exception count is for each additional form, with no union over such forms.
The \(x\) prescription uses \(s\) and the \(y\) prescription uses \(t\), each with its own exceptions.
No assertion here places a specified exceptional site outside those exceptions on either member.

In particular on the indicated good sites (3) with \(a=1,c=0\) controls the following linear functional of an actual second change,
\[
      \gamma \sum_j d_{ij} R_j Z_s(\xi_0 f-\delta\beta_x)
                   \qquad(\xi\in K_i).
\]
Here \(d_{ij}\) includes the sign of the individual change.
The kernel, its first coordinate and the observed family need no knowledge of the leaf list in this sum.
Turning these separate bounds into a spectral conclusion still requires the site ratios in (9), a selection of common members and the recovery of the first coordinate in the observation family.

## Current assessment

[Selected decision](#decision-mixed-reviewed)

## Assessment history

### Decision mixed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:38 |
| status | open |
| reason | The cancellation by an additional group of primary variables awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed derivative](#statement) | Bound (3) for all directions in the fixed kernel, direction estimate (10) and the application on a single member. |
| argument | [Derivative bounds](#argument) | First and mixed derivatives, common conditions and both orders of the resolvent identity. |
| support | [Two unspecified responses](#mixed) | Their exact elimination by (1)–(2) without a size bound. |
| support | [First coordinate](#directions) | Normalization on an arbitrary additional row and level dependence. |
| support | [Physical application](#physical) | Scalar responses from a marked letter of rank one absent in the denominator. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Aim of an unconditioned comparison on singular array sizes. |
| dependency | [the full-inverse proof](Yin_C_F0624_v1.md#derivative) | Full-inverse normalization, derivative calculation and determinant identity. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Unreduced quadratic difference with common excluded forms and bounded deletions. |
| dependency | [square projection system](Yin_C_F0624_v1.md#pencil) | Fixed slots, physical coefficient and letter changes. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Two orientations on common primary coefficients under signed separation. |
| dependency | [its Gaussian version](Yin_C_F0631_v1.md#gaussian) | Gaussian masks and fixed physical forces. |

### Decision mixed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:49 |
| status | proved |
| reason | The mixed coefficient survives Boolean reduction because both determinant polynomials have total degree two. The two matching equations at the initial member eliminate the unspecified leaf responses exactly. The review confirmed the cancellations, normalization of the kernel directions and the separate uses of the prescriptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed derivative](#statement) | Bound (3) for all directions in the fixed kernel, direction estimate (10) and the application on a single member. |
| argument | [Derivative bounds](#argument) | First and mixed derivatives, common conditions and both orders of the resolvent identity. |
| support | [Two unspecified responses](#mixed) | Their exact elimination by (1)–(2) without a size bound. |
| support | [First coordinate](#directions) | Normalization on an arbitrary additional row and level dependence. |
| support | [Physical application](#physical) | Scalar responses from a marked letter of rank one absent in the denominator. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Aim of an unconditioned comparison on singular array sizes. |
| dependency | [the full-inverse proof](Yin_C_F0624_v1.md#derivative) | Full-inverse normalization, derivative calculation and determinant identity. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Unreduced quadratic difference with common excluded forms and bounded deletions. |
| dependency | [square projection system](Yin_C_F0624_v1.md#pencil) | Fixed slots, physical coefficient and letter changes. |
| dependency | [the simultaneous prescription](Yin_C_F0631_v1.md#statement) | Two orientations on common primary coefficients under signed separation. |
| dependency | [its Gaussian version](Yin_C_F0631_v1.md#gaussian) | Gaussian masks and fixed physical forces. |
| review | [Independent review](../audits/reviews/Yin_R_F0638_v1.md#finding) | Independent review of the mixed derivative for a marked coefficient of rank one and the estimate on the first coordinate. |
