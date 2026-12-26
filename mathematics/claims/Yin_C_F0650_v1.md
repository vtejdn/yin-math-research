---
author: Yin
---

# Higher common derivatives by taking minors in one insertion

<a id="statement"></a>
## Arbitrary multiplicities for the separated joint tests

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider
\[
            M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                \qquad R=D_{\rm out}-C Q^\dagger B .
\]
Use the [array, flag, separation and marking hypotheses](Yin_C_F0647_v1.md#statement), including (L-off), (D-trunc), arbitrary couplings over sizes and an injective \(Q(s)\) at the free standard semicirculars.
Thus the nonconstant strict types of the flag over the finite extension satisfy pairwise separation, including each type with itself.
Each is active on a marked letter absent from \(Q\), with rank condition (1) there or [the weaker action condition (6)](Yin_C_F0647_v1.md#support) for each mark.
Allow a deterministic subsequence for separation.

For **all** multiplicities \(m_a\), almost surely
\[
       \mu_{R(W)}\ \Longrightarrow\
                  \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)} .   \tag{1}
\]
The eigenvalue weight is the reciprocal of the full output size, and the free channel trace is normalized.
The result includes nonsplit extensions, unbounded affiliated inverses and singular finite denominators.
There is no extra hypothesis on the column metrics or the directions of their large singular vectors.

We will prove a deterministic implication for [polynomials of matrix evaluations](Yin_C_F0648_v1.md#polynomials).
Their relative first derivative estimates, including [both choices of restricted endpoint](Yin_C_F0648_v1.md#dual), imply corresponding bounds for every fixed order of common insertion with the endpoint convention below.
The argument uses only finitely many first derivative estimates for each desired test.
It also gives [a criterion for any initial matrix](#trace) with sufficiently small nullity.
No bounds on the entries of this matrix or its condition number are required.

<a id="derivatives"></a>
## The finite-dimensional implication

Let
\[
       \mathscr V=\bigoplus_a\mathbb C^{m_a}\otimes\mathscr F_a,
                       \qquad X\in\operatorname{End}(\mathscr V)
\]
for a fixed finite list of types with fixed positive multiplicities and arbitrary finite-dimensional complex Euclidean spaces \(\mathscr F_a\).
Fix subspaces \(U_a\subseteq\mathscr F_a\).
An insertion \(V=V_a(u,w)\) is zero on the other types and equals \(I_{m_a}\otimes u w^*\) on type \(a\).
Both vectors have norm at most one.
We call the endpoints restricted when \(u,w\in U_a\).
A list of \(j\ge1\) insertions is allowed if each has both endpoints restricted except for at most one insertion, which must still have at least one endpoint restricted.

For variables \(\xi\) consisting of fixed lists of unit-ball rows and columns on individual \(\mathscr F_a\)'s use polynomials
\[
                       p_X(\xi)=p\big((g_l^*X_{b_l\alpha,c_k\delta}f_k)
                                                 _{l,\alpha,k,\delta}\big),
          \qquad \|p\|_X=\max_\xi |p_X(\xi)| .                         \tag{2}
\]
Use the row entries as complex variables, so \(g_l^*\) denotes a freely varying row.
The probes range over the whole initial balls, irrespective of the \(U_a\).
Coefficients of a polynomial are held fixed in all differentiations.
Write
\[
       \partial_{V_1}\cdots\partial_{V_j}p_X(\xi)
          =\left.\partial_{t_1}\cdots\partial_{t_j}
                p_{X(I-\sum_i t_i V_i X)^{-1}}(\xi)\right|_{t=0}.     \tag{3}
\]
These operators commute and act by the product rule.
Indeed if \(X[A]=X(I-A X)^{-1}\), direct multiplication gives \(X[A][B']=X[A+B']\) near zero.
In particular \(\partial_V X=XVX\) without any assumption of invertibility of \(X\).

Fix a polynomial form (2) and an order \(j\).
There is a finite list of polynomial forms \(q\) as in (2), specified from the given form and the types, with the following property.
Suppose \(H\ge1\) and for each listed form
\[
          \max_\xi|\partial_V q_X(\xi)|\le H\|q\|_X                     \tag{4}
\]
for every allowed single insertion.
Then
\[
           \max_\xi|\partial_{V_1}\cdots\partial_{V_j}p_X(\xi)|
                        \le C H^{C}\|p\|_X                            \tag{5}
\]
for every allowed list.
The list sizes, numbers of variables, polynomial degrees and \(C\) can be bounded using only the respective original bounds, the types, multiplicities and \(j\).
Here the variable count treats each physical row and column as one variable.
Each coefficient used in the new list is a polynomial in the given coefficients with fixed complex constants.
In particular the list can be specified before \(X\), the subspaces or the insertion directions are known.
The assertion includes zero norms in (4) and (5).

<a id="argument"></a>
## Simultaneous values of a finite list of polynomials

For at most \(k\) scalar polynomials of degree at most \(D\) on a product of at most \(b\) complex Euclidean balls, there is one point at which each polynomial has modulus at least \(c(k,D,b)>0\) times its supremum norm.
There is no restriction on the dimensions of the balls.
Omit zero polynomials, choose a maximizing point for each remaining one and restrict each ball to the span of the corresponding components of these points.
This leaves the maxima unchanged in dimensions at most \(k\).
After normalization, for fixed dimensions, the tuples of norm-one polynomials form a compact set in the corresponding finite-dimensional spaces of restrictions.
For each tuple the maximum over the balls of the minimum of the moduli is positive, since the product of the polynomials is nonzero.
This maximum is continuous in the tuple.
Its minimum on the compact set is therefore positive.
Take the minimum over the finitely many dimensions and list lengths, with the empty case harmless.

<a id="rank"></a>
## One insertion has bounded rank in its two variables

We prove (5) by induction on the order, simultaneously as an implication for any starting form.
The case \(j=1\) uses the one-element list containing \(p\).
Suppose the assertion holds through order \(j\), with \(j\ge1\).
In an allowed list of \(j+1\) insertions choose one with **both** endpoints restricted.
Use commutation to put it first, say of type \(a\).
Write the other \(j\) insertions as \(V_i\), \(1\le i\le j\).
They form an allowed list.
For the moment leave the first two variables \(u,w^*\) entirely free and write
\[
          L_\xi(u,w)=\partial_{V_a(u,w)}p_X(\xi).                    \tag{6}
\]
Each term arising by differentiation of (2) is a polynomial coefficient in the evaluations in (2) times
\[
      \sum_{\beta=1}^{m_a}
             (g_l^*X_{b_l\alpha,a\beta}u)
             (w^*X_{a\beta,c_k\delta}f_k).
\]
Thus (6) is a polynomial of the same kind, with one more physical row and column.
For fixed \(\xi\) it is a bilinear form of rank at most \(R\), for a constant \(R\) given by \(m_a\) times the number of scalar matrix evaluations in (2).
That bound does not require the directions of any large entries to be known.

Add \(R+1\) free column variables \(u_i\) and row variables \(w_i^*\) on the same type.
For \(1\le i\le R+1\) include the forms
\[
       d_i=\det\big[L_\xi(u_k,w_l)\big]_{1\le k,l\le i},\qquad d_0=1,   \tag{7}
\]
where the same \(\xi\) is used throughout each matrix.
Use (5) through order \(j\) on \(p\) and each \(d_i\), taking the union of their finite lists of first-order tests.
Use every type \(a\) in making the list.
The bounds therefore also apply to determinants with exchanged or replaced rows or columns by putting the desired values in their free physical variables.
This completes the specification of the first-order list.
In the rest of the proof \(A\lesssim B'\) for nonnegative quantities means \(A\le C H^C B'\) with precisely the permitted dependence in (5).
Only boundedly many sums and products of such losses occur.

<a id="pivots"></a>
## Elimination up to the required derivative order

Let \(r\le R\) be the maximum rank in (6) over the initial choices of \(\xi\).
Thus \(\|d_i\|_X>0\) for \(1\le i\le r\), and \(\|d_{r+1}\|_X=0\).
Fix the desired values \(u,w\) in the two restricted balls and all \(V_i\).
Use the simultaneous polynomial observation on \(d_1,\ldots,d_r\) and on the target
\[
                        \partial_{V_1}\cdots\partial_{V_j}L_\xi(u,w).
\]
For the latter use only \(\xi\) as variables.
Its degree in those variables is bounded independently of all the directions and dimensions by (2)–(3).
Thus there is a choice of \(\xi,u_i,w_i\) with
\[
             |d_i|\ge c\|d_i\|_X\quad(1\le i\le r)                    \tag{8}
\]
at which it suffices to bound the target.
These choices may depend on all the data.
They enter only the evaluation of the previously specified forms.

We take derivatives by replacing \(X\) with \(X[\sum_{i=1}^j t_i V_i]\).
For a subset \(J\subseteq\{1,\ldots,j\}\) denote the corresponding mixed derivative at zero by \(\partial_J\), with the empty subset meaning evaluation.
All identities through these derivatives can also be taken in the ring
\[
                    \mathbb C[t_1,\ldots,t_j]/(t_1^2,\ldots,t_j^2).
\]
The coefficient of \(\prod_{i\in J}t_i\) there is \(\partial_J\).
The \(d_i\) with \(i\le r\) are units in this ring by (8).
Every bordered minor of order \(r+1\) vanishes in this ring by the induction hypothesis for \(d_{r+1}\) and its zero norm, since every nonempty sublist of the other directions is allowed.
This includes the minor using the first \(r\) rows and columns and the last pair \(u,w\).
In particular no assumption on constancy of the rank under perturbation is needed.
If \(r=0\) this already gives the desired bound.

For \(1\le i\le r\) write \(d_i[u]\) for (7) with the last row variable replaced by \(u\) and \(d_i[w]\) for the corresponding last column replacement by \(w^*\).
Put
\[
              \lambda_i=d_i/d_{i-1},\qquad
              A_i(u)=d_i[u]/d_i,\qquad B_i(w)=d_i[w]/d_i .
\]
Then in this ring
\[
                  L_\xi(u,w)=\sum_{i=1}^r
                               \lambda_i A_i(u)B_i(w).               \tag{9}
\]
Indeed eliminate the previous \(i-1\) rows and columns in the enlarged matrix of (7) with \(u,w^*\) appended.
The pivot is \(\lambda_i\).
The two cross entries used to eliminate it in the bottom right corner are \(d_i[u]/d_{i-1}\) and \(d_i[w]/d_{i-1}\) by the bordered determinant formula.
Their product divided by the pivot gives the indicated summand.
The final residual is the vanishing bordered minor divided by \(d_r\).

By the inductive bounds on the minors and (8) we have for every subset \(J\)
\[
 \begin{split}
      |\partial_J\lambda_i|&\lesssim|\lambda_i(0)|,\\
      |\partial_J A_i(u)|+|\partial_J B_i(w)|&\lesssim1.              \tag{10}
 \end{split}
\]
These estimates use the unprojected norms of the minors.
For example \(d_i/d_i(0)\) has constant term one and every coefficient is \(\lesssim1\).
Its inverse has the same bounds by the geometric series truncated after \(j\) terms.
Both replaced determinants divided by the same \(d_i(0)\) satisfy these coefficient bounds too.
The same reasoning applies to \(\lambda_i(0)/\lambda_i\).

<a id="restriction"></a>
## Absorbing the pivot in one restricted factor

Call a subset \(J\) suitable if \(|J|\le j-1\) and every \(V_l\), \(l\in J\), has both endpoints restricted.
For each such subset we claim
\[
      |\lambda_i(0)|\big(|\partial_J A_i(u)|
                  +|\partial_J B_i(w)|\big)\lesssim\|p\|_X.          \tag{11}
\]
For the first factor expand \(d_i[u]\) on its last row, giving
\[
           \lambda_i A_i(u)=\sum_{l=1}^i c_l L_\xi(u,w_l).
\]
Each \(c_l\) is a signed minor of order \(i-1\) divided by \(d_{i-1}\).
Every \(\partial_{J'}c_l\) is \(\lesssim1\) by the same determinant estimates and (8), also for \(i=1\).
For \(J'\subseteq J\), the derivative \(\partial_{J'} L_\xi(u,w_l)\) uses \(1+|J'|\le j\) insertions into \(p\).
The insertion with endpoints \(u,w_l\) has its first endpoint restricted and the rest have both endpoints restricted.
The induction hypothesis on \(p\) now bounds this derivative by \(C H^C\|p\|_X\), although \(w_l\) was freely chosen.
Apply the product rule and multiply by \(\lambda_i(0)/\lambda_i\) to obtain the first bound of (11).
For the second use the last column expansion and \(L_\xi(u_l,w)\) with the other endpoint restricted.

In each product term after applying all \(j\) derivatives to (9), their indices split into three disjoint sets acting on \(\lambda_i,A_i,B_i\).
At least one of the last two sets is suitable.
Indeed if either contains all \(j\) indices the other is empty.
Otherwise both have size at most \(j-1\) and at most one can contain an insertion with an unrestricted endpoint.
Use (11) on the suitable set and (10) on the remaining factors.
The factor \(|\lambda_i(0)|\) cancels.
Summing gives the desired bound by \(C H^C\|p\|_X\), and the simultaneous choice giving (8) transfers it to the full supremum of the target.
This completes the induction.

The allowance of one unrestricted endpoint is needed twice.
It permits the cofactor expansion in (11), and it will allow a nonvanishing determinant test below even if all the nearly maximizing probes lie outside the retained subspace.

<a id="trace"></a>
## Power traces for the same perturbation on all copies

Suppose now that
\[
                        \dim\ker X<\min_a\dim\mathscr F_a .            \tag{12}
\]
Take a fixed rank bound \(b\ge1\) and a common perturbation
\[
                  V=\bigoplus_a I_{m_a}\otimes F_a,\quad
          \|F_a\|\le1,\quad \operatorname{rank}F_a\le b,\quad
                  F_a=\pi_{U_a}F_a\pi_{U_a} ,
\]
where \(\pi_{U_a}\) is the orthogonal projection.
There is a finite list for (4) depending only on \(b\), the types and multiplicities such that
\[
                \max_V|\det(I+VX)|\le C H^C.                         \tag{13}
\]
In particular the list is independent of the retained subspaces.

For type \(a\) let \(T_a(X)=\sum_{\delta=1}^{m_a}X_{a\delta,a\delta}\) be its partial trace without normalization.
Apply (5) to the following [determinant test](Yin_C_F0646_v1.md#first) on that type through order \(b\sum_c m_c\), using
\[
                p_X(g,x)=\det\big[g_i^* X(e_j\otimes x)\big]
                                                  _{i,j=1}^{m_a}.
\]
Here \(x\) is on \(\mathscr F_a\), and the \(g_i^*\) are full rows on \(\mathscr V\) with separate unit-ball components on each physical copy.
This gives a form (2) by summing the row components against the corresponding output components.
Its norm is positive.
Otherwise for every coordinate vector \(x\) the displayed input space would have a nontrivial intersection with \(\ker X\), since a matrix of independent columns admits a nonzero row minor.
Vectors in those intersections chosen for different coordinate vectors are independent, contrary to (12).

For every \(x\in\mathscr F_a\) and \(w\in U_a\) in the unit balls, multiplication on the right in the determinant gives the identity
\[
               \partial_{V_a(x,w)}p_X(g,x)=
                               p_X(g,x)\, w^*T_a(X)x .                \tag{14}
\]
Indeed at first order the small matrix is multiplied by \(I_{m_a}+t[w^*X_{a\delta,a\gamma}x]_{\delta,\gamma}\).
This argument also proves (14) with \(X\) replaced by \(X[tV]\) for every sufficiently small \(t\), with the same \(x,w\).
The insertion in (14) is allowed even for an unrestricted \(x\).

Put \(N=b\sum_c m_c\).
For \(0\le k<N\) we claim
\[
                    \max_{x,w}|w^*(\partial_V^k T_a(X))x|
                                  \lesssim1,                         \tag{15}
\]
using the balls just specified.
Each occurrence of \(V\) in (3) can be expanded as a sum of at most \(b\) rank-one physical insertions per type by singular decomposition, with both endpoints restricted.
The mixed derivatives are multilinear, so this costs a bounded factor at the indicated orders.
Taking \(k\) derivatives in \(t\) of (14) at \(X[tV]\), (5) bounds the left side in modulus by \(C H^C\|p\|_X\).
On the right all terms with fewer than \(k\) derivatives on \(T_a\) have that bound by (5) and induction in (15).
At \(k=0\) there are no such terms.
Thus the product of \(p_X(g,x)\) with the expression in (15) is bounded by \(C H^C\|p\|_X\) on the balls.
For each fixed \(w\) use the simultaneous polynomial observation on these two factors, with variables \(g,x\).
Since \(\|p\|_X>0\), this proves (15).

For \(1\le l\le N\) use the unnormalized trace and the series for \(X[tV]\) to obtain
\[
          \operatorname{Tr}((VX)^l)=
              \frac{1}{(l-1)!}\sum_a
                       \operatorname{Tr}(F_a\,\partial_V^{l-1}T_a(X)).
\]
The right side is bounded by \(C H^C\) by (15) on the singular vectors of \(F_a\).
The coefficients \(e_l\) of \(\det(I+tVX)\) satisfy \(e_0=1\) and
\[
       l e_l=\sum_{i=1}^l(-1)^{i-1}e_{l-i}\operatorname{Tr}((VX)^i)
\]
by logarithmic differentiation at zero.
All coefficients through \(N\) are therefore bounded by \(C H^C\), and the remaining coefficients vanish since \(\operatorname{rank}V\le N\).
This proves (13).
No estimates on individual ordered words in the expansion of a trace power have been used.

<a id="arrays"></a>
## The initial inverse on the array

Use \(X=\mathcal B\) of [the initial projections and equation (3)](Yin_C_F0647_v1.md#probes) at a regular nonsingular level of the bordered system.
Its nullity is \(o(n)\) by the rank statement there and every \(\dim\mathscr F_a\) has order \(n\), giving (12) eventually almost surely.
If there are no nonconstant types the common determinant maximum is one and no tests are required.

Choose \(b\) as in [the fixed common rank comparison](Yin_C_F0639_v1.md#statement).
For the finite polynomial list in (13) use [the relative estimate (35)](Yin_C_F0648_v1.md#polynomials) and [the reversal (36)](Yin_C_F0648_v1.md#dual).
All the forms have fixed complex coefficients independent of the arrays.
They involve a fixed number of free physical probe groups, without a trace over physical coordinates.
Thus (4) holds with
\[
                           H=\exp(210 n/(\log n)^6)
\]
for the retained physical subspaces, almost surely outside area tending to zero on bounded disks simultaneously on all regular sheets.
Take the sum of the exceptional spaces with those for the initial exclusions, the reserved interval and the fixed common rank comparison.
Their total dimension is still \(o(n)\), independently of the level.
For \(U_a\) use the corresponding remaining space repeated in the \(p_a\) channels and restricted to the ordinary sites.
All estimates (4) persist because their right sides are still taken on the whole initial balls.
In particular no order of differentiation or choice of a minor requires new exceptional spaces after evaluating the higher derivatives.

Write \(Z\) for the compression of \(X\) to \(\bigoplus_a\mathbb C^{m_a}\otimes U_a\).
It agrees with the compressed completed inverse by (3) of the initial calculation.
For the above \(V\) the range of \(VX\) is in this direct sum, so \(\det(I+VX)\) is precisely the determinant for the restricted \(V\) and \(Z\), by triangularity on the complementary space.
The logarithm of the maximum at this fixed rank is nonnegative by the zero perturbation and is \(O(n/(\log n)^6)\) on the retained sets by (13).
Its normalization by \(n\) therefore tends to zero in area.
The [centered local bounds](Yin_C_F0506_v1.md#limit) bound its unit disk means by tightness and give local uniform integrability once those means are bounded.
We obtain local \(L^1\) convergence to zero, as in [the column criterion](Yin_C_F0647_v1.md#frames).
Now [the common determinant comparison](Yin_C_F0628_v1.md#statement) and the fixed cutoff give (1) on the auxiliary extension and hence on the original samples.
This use of the derivative bounds is entirely at the initial inverse.
The required derivative order is fixed because the common rank cutoff is independent of \(n\).

## Current assessment

[Selected decision](#decision-higher-reviewed)

## Assessment history

### Decision higher-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:06 |
| status | open |
| reason | A proposed induction on derivatives uses a bounded rank in two free variables and a minor expansion with one restricted endpoint. Applying it to determinants would give convergence with arbitrary repetitions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence with repetitions](#statement) | All multiplicities, with the original array hypotheses and separated marked types. |
| support | [Derivative implication](#derivatives) | Finite predetermined first derivative tests imply (5) at any fixed order under the stated restriction on the endpoints. |
| argument | [Simultaneous values and induction](#argument) | Whole proof, including simultaneous near maxima, minor elimination, the trace and the array application. |
| support | [One insertion](#rank) | Fixed rank and specification of all polynomial tests before evaluating the data. |
| support | [Elimination](#pivots) | Rank loss and differentiated minor identities in the quotient ring. |
| support | [Restricted factors](#restriction) | Estimate (11) for a subset of the derivatives with fully restricted endpoints. |
| support | [Power traces](#trace) | Fixed common determinant bound (13) conditional only on (4) and (12) in the given matrix setting. |
| support | [Arrays](#arrays) | Application to the initial inverse with a level-independent common compression. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence regularized convergence for an injective free denominator. |
| dependency | [array, flag, separation and marking hypotheses](Yin_C_F0647_v1.md#statement) | Flag, marked-letter rank test, pairwise phase separation and the initial laws. |
| dependency | [the weaker action condition (6)](Yin_C_F0647_v1.md#support) | Permitted weaker action hypothesis on the marks. |
| dependency | [the relative estimate (35)](Yin_C_F0648_v1.md#polynomials) | First derivatives of a fixed polynomial on the initial physical probe balls. |
| dependency | [the reversal (36)](Yin_C_F0648_v1.md#dual) | First derivatives with either prescribed endpoint restricted. |
| dependency | [determinant test](Yin_C_F0646_v1.md#first) | Determinant detecting the partial trace through a simultaneous input direction. |
| dependency | [the initial projections and equation (3)](Yin_C_F0647_v1.md#probes) | The rank at regular levels, the oblique inverse and its final compression. |
| dependency | [the fixed common rank comparison](Yin_C_F0639_v1.md#statement) | Reduction to a common rank independent of size, stable under further compression. |
| dependency | [centered local bounds](Yin_C_F0506_v1.md#limit) | Centered bounds and local uniform integrability of the comparison after normalization. |
| dependency | [the column criterion](Yin_C_F0647_v1.md#frames) | Passage from the almost sure area estimate to the original laws. |
| dependency | [the common determinant comparison](Yin_C_F0628_v1.md#statement) | Weak convergence from the joint maximum in the completed inverse. |

### Decision higher-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:19 |
| status | proved |
| reason | The independent review verifies the finite lists of minors, including the zero norm cases in the derivative ring. The one exceptional endpoint permits the cofactor expansion and the determinant test. The resulting trace powers control the entire fixed rank maximum without a frame hypothesis, proving the convergence asserted here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Convergence with repetitions](#statement) | All multiplicities, with the original array hypotheses and separated marked types. |
| support | [Derivative implication](#derivatives) | Finite predetermined first derivative tests imply (5) at any fixed order under the stated restriction on the endpoints. |
| argument | [Simultaneous values and induction](#argument) | Whole proof, including simultaneous near maxima, minor elimination, the trace and the array application. |
| support | [One insertion](#rank) | Fixed rank and specification of all polynomial tests before evaluating the data. |
| support | [Elimination](#pivots) | Rank loss and differentiated minor identities in the quotient ring. |
| support | [Restricted factors](#restriction) | Estimate (11) for a subset of the derivatives with fully restricted endpoints. |
| support | [Power traces](#trace) | Fixed common determinant bound (13) conditional only on (4) and (12) in the given matrix setting. |
| support | [Arrays](#arrays) | Application to the initial inverse with a level-independent common compression. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence regularized convergence for an injective free denominator. |
| dependency | [array, flag, separation and marking hypotheses](Yin_C_F0647_v1.md#statement) | Flag, marked-letter rank test, pairwise phase separation and the initial laws. |
| dependency | [the weaker action condition (6)](Yin_C_F0647_v1.md#support) | Permitted weaker action hypothesis on the marks. |
| dependency | [the relative estimate (35)](Yin_C_F0648_v1.md#polynomials) | First derivatives of a fixed polynomial on the initial physical probe balls. |
| dependency | [the reversal (36)](Yin_C_F0648_v1.md#dual) | First derivatives with either prescribed endpoint restricted. |
| dependency | [determinant test](Yin_C_F0646_v1.md#first) | Determinant detecting the partial trace through a simultaneous input direction. |
| dependency | [the initial projections and equation (3)](Yin_C_F0647_v1.md#probes) | The rank at regular levels, the oblique inverse and its final compression. |
| dependency | [the fixed common rank comparison](Yin_C_F0639_v1.md#statement) | Reduction to a common rank independent of size, stable under further compression. |
| dependency | [centered local bounds](Yin_C_F0506_v1.md#limit) | Centered bounds and local uniform integrability of the comparison after normalization. |
| dependency | [the column criterion](Yin_C_F0647_v1.md#frames) | Passage from the almost sure area estimate to the original laws. |
| dependency | [the common determinant comparison](Yin_C_F0628_v1.md#statement) | Weak convergence from the joint maximum in the completed inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0654_v1.md#finding) | Independent review of the induction through higher common derivatives and convergence for arbitrary fixed multiplicities under the separated marking hypotheses. |
