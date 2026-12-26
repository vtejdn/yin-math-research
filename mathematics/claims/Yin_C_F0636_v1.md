---
author: Yin
---

# Mixed derivatives in any channel rank with polynomial choices of the common equations

<a id="statement"></a>
## Observing at one center with two groups of primary axes

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) we extend the [rank-one cancellation](Yin_C_F0634_v1.md#statement).
For larger ranks even the mixed derivative of a cofactor need not appear directly in its Boolean expansion.
The [Boolean derivative estimate](Yin_C_F0570_v1.md#statement) permits some exceptional axes which can depend on the direction being tested.
Here one can replace all exceptional conditions on the first group of axes by a bounded number of common linear equations.
They can be chosen from finitely many matrices of polynomial expressions in the original data.

Use two invertible matrices \(L_s,L_t\) of the same order, \(Z_j=L_j^{-1}\), a fixed column \(f\) and a fixed row \(g\).
Fix a channel width \(r\ge1\).
Use \(E_h,E_i\) with \(r\) columns and \(R_h,R_i\) with \(r\) rows.
Let
\[
  L_t-L_s=E_i u+v R_i,\qquad
  D_x=E_h\alpha_x+\beta_x R_h,\qquad
  D_y=E_h\alpha_y+\beta_y R_h ,
\]
where, as in the rank-one calculation, each of \(\alpha_x,\beta_x\) is complex-linear in \(x\in\mathbb C^p\), and each of \(\alpha_y,\beta_y\) is complex-linear in the disjoint variables \(y\in\mathbb C^b\).
Here \(u,\alpha\) have \(r\) rows and \(v,\beta\) have \(r\) columns.
Use
\[
   F=\det(L_s+D_x+D_y)/\det L_s,\qquad
   P=g\operatorname{adj}(L_s+D_x+D_y)f/\det L_s,\qquad
             \gamma=gZ_s E_h,\quad\delta=R_h Z_s f .
\]
Take positive bounds \(M_0,M_1\) for the respective moduli of \(F,P\) on the Boolean cube, and put \(m=M_1+|g Z_s f|M_0\).
The matrices need only be invertible at the original two members.

There are common homogeneous conditions \(\Gamma_s x=0\) on at most \(C_r\) rows determined by \(L_s\), the probes, the primary data on both groups and the two positive bounds, independently of the second site and member.
They include
\[
         \alpha_x Z_s f=0,\qquad g Z_s\beta_x=0,\qquad
             \alpha_x Z_s E_h=0,\qquad R_h Z_s\beta_x=0 .              \tag{1}
\]
In particular their number is independent of \(p,b\).
There are at most \(C_{r,p}\) homogeneous conditions on \(y\) from \(L_t\), the probes and the primary data, before using \(E_i,R_i,u,v\).
After at most \(C_{r,p}\) further deletions of \(y\) axes, which may depend on all data, each remaining \(y\) satisfying those conditions gives the following estimate.
Use
\[
  a=\alpha_y Z_t E_i,\quad c=R_i Z_t\beta_y,\quad
  K_i=\left\{(\xi_0,x):
  \begin{array}{l}
    \Gamma_s x=0,\\
    (R_i Z_s\beta_x)\delta=\xi_0 R_i Z_s f,\\
     \gamma(\alpha_x Z_s E_i)=\xi_0 g Z_s E_i
  \end{array}\right\} .
\]
For every \(\xi=(\xi_0,x)\in K_i\),
\[
 \left|\gamma a\, u Z_s(\xi_0 f-\beta_x\delta)
         +(\xi_0 g-\gamma\alpha_x) Z_s v c\,\delta\right|
                     \le C_{r,p,b}\|y\|\|\xi\|\,m.                     \tag{2}
\]
This covers arbitrary sizes of the two unspecified responses \(\alpha_y Z_t v,\ u Z_t\beta_y\).

For affine \(L_s\) of order \(O(n)\) with determinant not identically zero in the spectral variable, and fixed primary data, probes and positive bounds on a disk, one can take \(\Gamma_s\) pointwise from a list of size bounded in terms of \(r,p,b\) alone.
Every entry in the list is a polynomial of degree \(O(n)\) in that variable.
The same is true of the defining rows of \(K_i\) for each fixed \(E_i,R_i\), away from zeros of the original determinant.
The choice of \(\Gamma_s\) can be common to all \(i,t,u,v\) at each such point.
In particular the list works with different points selecting different matrices, as required for the [prescribed-coordinate setup](Yin_C_F0635_v1.md#statement).
This last reference explains the required format only.
We give the [direction estimate](#directions) for a marked coefficient of rank \(r\) absent from the denominator.

<a id="argument"></a>
## Bounding the first derivative at every corner of the first cube

For an \(x\) argument \(X\) and a \(y\) argument \(Y\), write
\[
  V(X,Y)=
       \begin{pmatrix}\alpha_X+\alpha_Y\\ R_h\\g\end{pmatrix},\qquad
  U(X,Y)=(E_h,\beta_X+\beta_Y,f),\qquad H_j=V Z_j U .
\]
The two functions \(F,P\) are the constant and linear coefficients in \(\lambda\) of
\(\det(I+\operatorname{diag}(I_r,I_r,\lambda)H_s)\) by [the rectangular determinant calculation](Yin_C_F0624_v1.md#derivative).
Thus each is a polynomial in that fixed square of degree at most \(2r+1\).

When applied to a scalar function, \(D_x,D_y\) will denote directional derivatives.
Write \(D_y Q(X,0)\) for differentiation of either polynomial \(Q=F,P\) at \((X,0)\) along \((0,y)\), and \(D_xD_yQ\) for the corresponding mixed derivative at the origin.
With \(X\) fixed at any corner of its cube, use on the \(Y\) corners the expansion of \(H_t\) in square-free monomials plus the ordinary polynomial
\[
                  V(X,Y)Z_t(E_i u+v R_i)Z_s U(X,Y).
\]
The square-free homogeneous quadratic part of \(H_t\) is independent of \(X\).
The remaining linear part in \(Y\) of that square-free expansion is affine in \(X\), including the contributions from reducing the diagonal of \(\alpha_Y Z_t\beta_Y\).
Impose the entries of all \(p+1\) coefficient maps of this linear part as homogeneous equations on \(y\).
In particular use
\[
         \alpha_y Z_t f=g Z_t\beta_y=0,\qquad
         \alpha_y Z_t\beta_x=\alpha_x Z_t\beta_y=0
                                      \quad\text{for all }x .          \tag{3}
\]
For the last two equations impose the two summands of the relevant coefficients separately.
The diagonal contribution and genuine linear terms at \(X=0\) can be killed separately as well.

The ordinary polynomial in the difference needs only boundedly many linear forms of \(Y\), independently of \(X\).
Indeed factor it into the two matrices \(V Z_t(E_i,v)\) and \(\binom{u}{R_i}Z_s U\) of inner dimension \(2r\).
Do not reduce the diagonal of this difference.
Apply the Boolean derivative estimate with the above square-free quadratics, these linear forms and the coefficient maps of the linear part, padding with zero forms if needed.
All dimensions are bounded in terms of \(r,p\), and the weighted degree is at most \(2(2r+1)\).
Use its common excluded forms and further deletions.
The constant matrices at \(Y=0\) are unchanged and the discrepancy in the matrix derivative is the imposed diagonal reduction term.
Thus the resulting directions \(y\) satisfy (3) and
\[
     \max_X |D_yF(X,0)|\le C_{r,p,b}\|y\|M_0,\qquad
     \max_X |D_yP(X,0)|\le C_{r,p,b}\|y\|M_1,                          \tag{4}
\]
with maxima over Boolean corners.
The common conditions here were all specified using \(t\), the probes and primary data alone.
Only the further deletions can depend on the second change.
The Borel choices of the Boolean estimate apply.

<a id="weights"></a>
## A second derivative with a bounded number of common conditions

For \(Q=F,P\) write \(M_Q=M_0,M_1\) respectively.
Form the matrix \(J\) of the following map on **all** \(y\),
\[
            y\ \longmapsto\
     \left(y,\left(\frac{D_yQ(X,0)}{M_Q}\right)_{Q,X}\right),
\]
where \(X\) runs through the first cube.
For each \(Q\) let \(T_Q\) be the matrix with
\[
                       x^{\mathsf T}T_Q y=D_xD_yQ/M_Q .
\]
These definitions use only the \(s\) data.
We will construct \(\Gamma_s\) such that
\[
             |x^{\mathsf T}T_Q y|\le C_{r,p,b}\|x\|\|Jy\|
           \qquad(\Gamma_s x=0,\ y\in\mathbb C^b).                    \tag{5}
\]
The term \(\|Jy\|\) permits using (4) once, with linear loss and no inverse norm.

To prove (5) fix any one \(y\).
Compute \(D_y Q(X,0)\) by differentiating the polynomial in \(H_s\).
It is a polynomial in the entries of \(H_s(X,0)\) and \(D_y H_s(X,0)\).
The latter entries are affine in \(X\), so use their linear parts as linear forms on the first axes.
In the former matrix take its square-free quadratic part in \(X\), which is independent of \(y\), and use the square-free first coefficients as further linear forms.
Their number is bounded solely in terms of \(r\), as is the weighted degree.
Use the Boolean derivative estimate again.
Require the diagonal terms from reduction of \(\alpha_X Z_s\beta_X\) to vanish on the tested \(x\), ensuring that the resulting derivative is the true mixed derivative.
We obtain a subspace \(G\subseteq\mathbb C^p\) of codimension at most \(k_r\), fixed before \(y\) is chosen, and for each \(y\) a set \(I_y\) of at most \(k_r\) axes such that
\[
             |x^{\mathsf T}T_Q y|\le C_{r,p}\|x\|\|Jy\|
          \qquad (x\in G,\ x|_{I_y}=0).                               \tag{6}
\]
One can combine the two deletion sets, increasing \(k_r\).
No regularity of \(G\) in the spectral variable has been used.

We show that there exists a **single** set \(I\) of this size for which (6) holds with a larger constant for every \(y\).
Let \(N\) count the possible sets and equip \(\mathbb C^b\) with norm \(\|Jy\|\).
If the assertion fails for a constant \(C'\), for each set choose a unit \(x\) in its indicated subspace and one \(Q\) giving a functional on \(y\) of norm above \(C'\).
For a standard circular Gaussian \(y\) in this Hilbert structure, each selected functional has variance above \((C')^2\).
The probability of modulus at most \(2\sqrt b C_{r,p}\) for any selected functional is at most \(4N b C_{r,p}^2/(C')^2\).
Take \(C'\) sufficiently large that this is below \(1/2\).
Also \(\|Jy\|\le2\sqrt b\) with probability at least \(3/4\) by the second moment.
Some \(y\) contradicts (6).
Thus the single subspace \(G'=\{x\in G:x|_I=0\}\) of codimension \(k\le2k_r\) works.

<a id="choices"></a>
## Polynomial equations from the original member

The following replacement removes any need to continue the subspace \(G'\) analytically.
Take a \(b\)-row square submatrix \(R\) of \(J\) of maximum determinant modulus.
It is invertible by the first block of \(J\), and every entry of \(J R^{-1}\) has modulus at most one by row replacement.
For \(W=(T_F R^{-1},T_P R^{-1})\), the common estimate on \(G'\) says that
\[
                        \|x^{\mathsf T} W\|\le C_{r,p,b}\|x\|
                                                  \quad(x\in G').
\]
Thus \(s_{k+1}^\downarrow(W)\le C_{r,p,b}\) by the variational principle on \(\overline{G'}\), with zero padding.
There are at most \(k\) actual columns of \(W\) whose span approximates all its columns within \(C'_{r,p,b}\).
Indeed truncate a singular value decomposition to rank at most \(k\), with spectral error bounded by the preceding constant.
Take a column basis of maximum volume of the truncation.
Every truncated column has coefficients of modulus at most one in this basis, including the zero-rank case by the empty list.
Use the same indices and coefficients on \(W\), costing at most \(1+k\) times the error.
Consequently requiring \(x^{\mathsf T}\) to vanish on the selected actual columns of \(W\) gives \(\|x^{\mathsf T}W\|\le C''_{r,p,b}\|x\|\).
Since \(\|Ry\|\le\|Jy\|\), this proves (5) with those equations.
Adjoin (1) to obtain the desired \(\Gamma_s\).

Use every possible \(R\) and every list of at most \(2k_r\) columns for the finite choices in the statement.
Clear the denominator \(\det R\) by using \(T_Q\operatorname{adj}R\) in each block.
For affine \(L_s\) of order \(O(n)\), the two normalized functions, their derivatives here and the inverse of \(L_s\) have polynomial numerators and common denominator \(\det L_s\) of degree \(O(n)\).
This follows from column expansion also for the derivatives, with the normalization fixed throughout differentiation.
The fixed positive bounds introduce only constants in the spectral variable.
Thus clearing the remaining powers of \(\det L_s\) in the list and the last two equations of \(K_i\) gives the polynomial degrees claimed.
At the point of selection \(\det R\) and \(\det L_s\) are nonzero.
All choices can be made Borel, for instance by choosing from the finite lists the first invertible pivot and set of columns satisfying (5) with the fixed enlarged constant.
This last test is a norm bound on a kernel with the domain metric \(J^*J\), hence Borel by rank strata.

<a id="cancellation"></a>
## Subtraction with the matrix factors in order

Near zero put \(B(X,Y)=g(L_s+D_X+D_Y)^{-1}f\).
At zero, \(D_xF=D_xB=0\) by (1).
Since \(P=FB\), (4) and (5) imply for \(y\) satisfying the conditions and deletions at \(t\),
\[
         |D_yB|\le C_{r,p,b}\|y\|m,\qquad
         |D_xD_yB|\le C_{r,p,b}\|x\|\|y\|m\quad(\Gamma_s x=0).
\]
Indeed \(D_xD_yP=D_xD_yF\cdot g Z_s f+D_xD_yB\) at zero, and (4) gives \(\|Jy\|\le C_{r,p,b}\|y\|\) on the directions in question.

Put \(a'=\alpha_y Z_t v,\ c'=u Z_t\beta_y\).
As in [the scalar mixed derivative](Yin_C_F0634_v1.md#mixed), the two inverse difference identities give
\[
 \begin{split}
  -D_yB
    &=\gamma\big(a u Z_s f+a' R_i Z_s f\big)
           +\big(g Z_s v c+g Z_s E_i c'\big)\delta,\\
   D_xD_yB
    &=\gamma(\alpha_y Z_s\beta_x+\alpha_x Z_s\beta_y)\delta\\
    &=\gamma\big(a u Z_s\beta_x+a' R_i Z_s\beta_x+
                 \alpha_x Z_s v c+\alpha_x Z_s E_i c'\big)\delta .
 \end{split}
\]
For the middle equality use \(D_x Z_s f=\beta_x\delta,\ g Z_s D_x=\gamma\alpha_x\) with \(D_x\) in these two products denoting the increment matrix.
The remaining terms with \(R_h Z_s\beta_x,\alpha_x Z_s E_h\) are zero by (1).
For the other two equalities use (3), writing
\[
               Z_s-Z_t=Z_t(E_i u+v R_i)Z_s
                       =Z_s(E_i u+v R_i)Z_t
\]
with the first order after \(\alpha_y\) and the second before \(\beta_y\).
Subtract the mixed derivative from \(-\xi_0 D_yB\).
Membership in \(K_i\) cancels both terms with \(a',c'\), proving (2).
No transpose or commutation of their factors is used.

<a id="directions"></a>
## Matrix responses for a marked letter absent from the denominator

Suppose \(\gamma,\delta\ne0\) and for the centers under consideration
\[
           \|R_i Z_s f\|\le H\|\delta\|,\qquad
                         \|g Z_s E_i\|\le H\|\gamma\|.
\]
For every extra common row \(l\) on the first group of axes, suppose that on \(\Gamma_s x=0,\ lx=0\) the map
\[
                     x\longmapsto
           (R_i Z_s\beta_x,\alpha_x Z_s E_i)
\]
has a right inverse on both full matrix spaces of cost \(K\) in Hilbert–Schmidt norms at all but \(\eta n\) of those centers.
Then for every \(\ell=(1,l)\), at all but \(\eta n\) of the centers,
\[
                 \sup_{\xi\in K_i,\ \|\xi\|\le1}|\ell\xi|
                              \ge (1+2K^2 H^2)^{-1/2}.                 \tag{7}
\]
Indeed prescribe
\[
       (R_i Z_s f)\delta^*/\|\delta\|^2,\qquad
                   \gamma^*(g Z_s E_i)/\|\gamma\|^2 .
\]
They have norm at most \(H\), and \((1,x)\in K_i\) gives \(\ell(1,x)=1\).
The exceptions can vary with \(l\).

In the [square projection system](Yin_C_F0624_v1.md#pencil) assume the letter has coefficient zero in \(Q\) and rank \(r\) on the numerator.
Its physical coefficient then factors as \(DE\), with \(D\) of full column rank \(r\), \(E\) of full row rank \(r\), both supported on the middle channels.
Take \(E_i=I_iD,\ R_i=E\pi_i\) using the physical inclusions and extractions, and similarly at \(h\).
The marked increments have \(\alpha\) equal to the sum of the \(R_j\) with the oriented edge differences as weights, and \(\beta\) the sum of the \(E_j\) with conjugate weights, extended linearly in the variables.
The same applies to \(u,v\) at the second site.

Under [the simultaneous prescription hypotheses](Yin_C_F0631_v1.md#statement) use drives \(D,E^{\mathsf T}\), and [the indicated Gaussian slots and available sites](Yin_C_F0631_v1.md#gaussian).
For disjoint nonempty changes on available leaves with the stated scalar least stretch, the two full \(r\)-square outputs above are available on the common axes.
Indeed the drives have full column rank in the middle channels, so the lifted targets permit arbitrary middle columns by the [one-orientation target calculation](Yin_C_F0626_v1.md#statement) on each side.
The output maps \(E,D^{\mathsf T}\) recover any prescribed \(r\)-vectors with bounded lifting cost, independently in the two orientations.
Thus with physical order \(D_0\) choose \(p\ge2rD_0+C_r+1\) for the first group and then \(b\ge2rD_0+2C_{r,p}\) for the second.
The explicit precision there permits \(K=\exp(C(\log n)^3)\) eventually almost surely on the permitted compact sets.
The same cost suffices at the comparison member for any matrix unit as \(a\) with \(c=0\), after every permitted set of deletions, using a finite union for the deletions.
All these conclusions are for all but an arbitrarily small fixed fraction of sites for each indicated list and common constraint at that member.
They require the separate signed separation hypothesis and do not identify the exceptional sets across members.
The deterministic estimate (2) itself needs none of these probability assumptions.

## Current assessment

[Selected decision](#decision-higher-reviewed)

## Assessment history

### Decision higher-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:49 |
| status | open |
| reason | The mixed comparison with uniform linear constraints from a finite list of polynomial equations awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed derivatives](#statement) | Comparison (2) in all fixed channel widths with bounded common equations, finite polynomial choices, (7) and the marked-letter specialization. |
| argument | [Two derivative bounds](#argument) | Whole proof, including simultaneous deleted coordinates, analytic choices and exact matrix cancellation. |
| support | [Polynomial choices](#choices) | Removing the dependence on arbitrary subspaces of common constraints. |
| support | [Application](#directions) | Which directions can be prescribed at one regular member. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of singular rational evaluations. |
| support | [rank-one cancellation](Yin_C_F0634_v1.md#statement) | The scalar result being extended. |
| dependency | [Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Both derivative estimates with the forms fixed before other arguments. |
| support | [prescribed-coordinate setup](Yin_C_F0635_v1.md#statement) | The needed format of the concluding observation only. |
| dependency | [the rectangular determinant calculation](Yin_C_F0624_v1.md#derivative) | Determinant and cofactor as polynomials of one small square. |
| dependency | [the scalar mixed derivative](Yin_C_F0634_v1.md#mixed) | The prior two orders of the resolvent identity for rank one. |
| dependency | [square projection system](Yin_C_F0624_v1.md#pencil) | Physical coefficients with common projection slots. |
| dependency | [the simultaneous prescription hypotheses](Yin_C_F0631_v1.md#statement) | Two simultaneous lifted matrix prescriptions under separation. |
| dependency | [the indicated Gaussian slots and available sites](Yin_C_F0631_v1.md#gaussian) | Gaussian columns, omission mechanism and available drives. |
| dependency | [one-orientation target calculation](Yin_C_F0626_v1.md#statement) | One full-column-rank drive and its entire middle actions. |

### Decision higher-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T16:55 |
| status | proved |
| reason | The two derivative estimates lead to a finite polynomial list by selecting common rows and then actual columns of a bounded-rank approximation. The isolated review verified this and the matrix contraction under the factorwise complex-linearity convention of C634, made explicit in the statement. Its counterexample rules out interpreting linearity solely for the sums of increments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed derivatives](#statement) | Comparison (2) in all fixed channel widths with bounded common equations, finite polynomial choices, (7) and the marked-letter specialization. |
| argument | [Two derivative bounds](#argument) | Whole proof, including simultaneous deleted coordinates, analytic choices and exact matrix cancellation. |
| support | [Polynomial choices](#choices) | Removing the dependence on arbitrary subspaces of common constraints. |
| support | [Application](#directions) | Which directions can be prescribed at one regular member. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of singular rational evaluations. |
| support | [rank-one cancellation](Yin_C_F0634_v1.md#statement) | The scalar result being extended. |
| dependency | [Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Both derivative estimates with the forms fixed before other arguments. |
| support | [prescribed-coordinate setup](Yin_C_F0635_v1.md#statement) | The needed format of the concluding observation only. |
| dependency | [the rectangular determinant calculation](Yin_C_F0624_v1.md#derivative) | Determinant and cofactor as polynomials of one small square. |
| dependency | [the scalar mixed derivative](Yin_C_F0634_v1.md#mixed) | The prior two orders of the resolvent identity for rank one. |
| dependency | [square projection system](Yin_C_F0624_v1.md#pencil) | Physical coefficients with common projection slots. |
| dependency | [the simultaneous prescription hypotheses](Yin_C_F0631_v1.md#statement) | Two simultaneous lifted matrix prescriptions under separation. |
| dependency | [the indicated Gaussian slots and available sites](Yin_C_F0631_v1.md#gaussian) | Gaussian columns, omission mechanism and available drives. |
| dependency | [one-orientation target calculation](Yin_C_F0626_v1.md#statement) | One full-column-rank drive and its entire middle actions. |
| review | [Independent review](../audits/reviews/Yin_R_F0640_v1.md#finding) | Independent review of the mixed derivative at arbitrary rank with factorwise complex linearity and finite polynomial choices. |
