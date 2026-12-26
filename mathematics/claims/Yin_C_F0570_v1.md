---
author: Yin
---

# First derivatives from Boolean values with arbitrary quadratic coefficients

<a id="statement"></a>
## Directions chosen before the linear forms

Let \(h,l,k\ge0,\ d\ge1\) be fixed integers and \(m\ge1\).
Set \(E=\mathbb C^h\) and fix a vector of square-free homogeneous quadratics
\[
                        B(y)=\sum_{1\le i<j\le m}B_{ij}y_i y_j,
                  \qquad B_{ji}=B_{ij}\in E .
\]
There are an integer \(M=M(h,l,k,d)\) and a list \(\Lambda=\Lambda(B)\) of at most \((d-1)h\) linear forms on \(\mathbb C^m\) with the following property.
The list can be chosen Borel in \(B\), before specifying **any** of the other data below.

Remove any set \(J\) of at most \(k\) coordinates.
Take any linear map \(T:\mathbb C^m\to\mathbb C^l\).
One can remove at most \(M\) further coordinates so that for every polynomial \(P(b,t)\) of weighted degree at most \(d\) with weights two on \(b\in E\) and one on \(t\in\mathbb C^l\),
\[
 \left|D_t P(0,0)[T y]\right|
              \le C_{h,l,k,d,m}\|y\|\!
                     \max_{\substack{x\in\{0,1\}^m\\ x_J=0}}
                                      |P(B(x),T x)|                    \tag{1}
\]
whenever \(y\) vanishes on all removed coordinates and \(\Lambda y=0\).
Here \(D_t\) differentiates in the second argument.
The further coordinates may depend on \(B,T,J\) and are common to every \(P\).
The estimate is linear in the original bound without any restriction on the coefficients, including those of \(T\).
In particular some entries of \(T\) can be selected using both members of an ordered comparison, even though the directions excluded by \(\Lambda\) were specified from just one member.

The proof extends the [pairing interpolation](Yin_C_F0565_v1.md#argument) beyond determinants of order two.
The last section uses the result to test the first cofactors of determinants of **any** order on the [central cube](Yin_C_F0564_v1.md#statement) for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Recovering all contractions that have low rank away from the diagonal

We need one fixed auxiliary interpolation.
For integers \(s,L\ge0\), let \(e(w)\) for \(w\in E^*\) be the infimum of
\[
                   \max_{i\ne j,\ i,j\notin J'}|w(B_{ij})-A_{ij}|
\]
over \(|J'|\le s\) and all complex \(m\)-square matrices \(A\) of rank at most \(L\).
An empty maximum is zero.
The infimum uses only the distinct pairs.
This function is homogeneous in modulus and continuous in \(w,B\), since for each deletion it is the distance of the indicated list to a fixed set.
There are a set \(I\) of at most \(hs+2hL\) coordinates and a symmetric array \(H_{ij}=H_{ji}\in E\), now including the diagonal, with
\[
 \left|w(B_{ij}-H_{ij})\right|\le C_m' e(w)
                   \qquad(i\ne j,\ i,j\notin I,\ w\in E^*) .            \tag{2}
\]
Here and below constants subscripted by \(m\) may also depend on all fixed dimensions and degrees.
The quadratic \(H(y)=\tfrac12\sum H_{ij}y_i y_j\) is a quadratic polynomial in at most \(2hL\) scalar linear forms.
All choices can be Borel.
For \(h=0\) the assertion is empty.

For an integer \(N\ge1\) take \(h\) functionals \(w_a\) from \(\{\|w\|<N,\ e(w)<1\}\) with absolute determinant at least half the supremum there.
The supremum is positive and finite by openness at zero and boundedness.
One can use complex rational points and a countable search, since the supremum on the open set is unchanged.
Every \(w\) in the set has coefficients of modulus at most two on this basis by replacement.
For each \(w_a\) choose a deletion and a matrix \(A^{(a)}\) with error below one, using a factorization into matrices of sizes \(m\) by \(L\) and \(L\) by \(m\).
Rational factors suffice, including the empty product giving zero at \(L=0\).

Remove the union of the deletions.
For the remaining indices concatenate the row factors for all \(a\), choose a basis of maximum volume of those row vectors, and remove its index set \(P_0\).
On what remains similarly choose the column basis with index set \(Q_0\), disjoint from \(P_0\), and remove it.
Use the actual spans at each step, with empty lists allowed.
The coordinate coefficients \(\lambda_{ip},\mu_{jq}\) of each remaining row and column in these bases have moduli at most one by the same replacement argument.
Set them to zero on all removed indices.
Use
\[
        H'_{ij}=\sum_{p\in P_0,\ q\in Q_0}\lambda_{ip}\mu_{jq}B_{pq},
                        \qquad H_{ij}=(H'_{ij}+H'_{ji})/2 .
\]
With \(B_{pq}\) replaced by \(A^{(a)}_{pq}\), the first sum gives \(A^{(a)}_{ij}\) exactly on the remaining indices.
No entry of \(B\) on the diagonal was used.
For distinct remaining indices the resulting error against \(w_a\) is therefore at most \(1+|P_0||Q_0|\) after symmetrization.
This gives a common bound for every \(w\) in the open set.
The scalar forms are those with coefficient columns \(\lambda_{\cdot p},\mu_{\cdot q}\).

Let \(N\) tend to infinity along an accumulating subsequence of the finite index data and these bounded coefficients, with the discrete data constant.
Use the limiting coefficients in the formula for \(H\).
For every \(w\) with \(e(w)<1\) the preceding bound holds eventually before the limit and therefore in the limit.
Scaling gives (2), including \(e(w)=0\).
All finite basis and index choices above can use fixed tie rules.
For a Borel limit select the first discrete choice occurring infinitely often, then recursively the first closed dyadic subbox in a fixed bounded real box containing infinitely many of those coefficient lists.
Each test is Borel by countable unions and intersections.
The nested boxes shrink to a single limit.
This proves the interpolation assertion.

<a id="homogeneous"></a>
## Completing the highest degree

For \(d\ge2\) take (2) with \(s=k+d\) and \(L=l+dh\).
Put
\[
           R_{ij}=B_{ij}-H_{ij}\quad(i\ne j,\ i,j\notin I),\qquad
           \widehat B(y)=B(y)+\tfrac12\sum_i H_{ii}y_i^2 .
\]
On \(y_I=0\) we have
\[
                \widehat B(y)=H(y)+R(y),\qquad
                R(y)=\sum_{i<j,\ i,j\notin I}R_{ij}y_i y_j .
\]
Call a coefficient square-free if its monomial has no repeated variable.
Let \(Q\) be weighted homogeneous of degree \(D\le d\), and suppose all square-free coefficients of
\[
                               Q(B(y),Ty)
\]
on \(y_J=0\) have moduli at most \(\zeta\).
For a direction \(Z\in E\) write \(\partial_Z\) for the constant directional derivative in the first argument of \(Q\).
When \(D\ge2\), for each \(A\subseteq [m]\setminus J\) of size \(D-2\) define
\[
             w_A(Z)=\operatorname{coeff}_{y_A}(\partial_Z Q)(B(y),Ty),\qquad
                         y_A=\prod_{a\in A}y_a .
\]
For \(i,j\) distinct outside \(J\cup A\), the coefficient at \(y_A y_i y_j\) is the sum of \(w_A(B_{ij})\) and a bilinear form in
\[
                (T e_i,(B_{ia})_{a\in A}),\qquad
                (T e_j,(B_{ja})_{a\in A}) .
\]
Indeed the occurrences using \(i,j\) in one quadratic factor give the directional derivative with their full multiplicity.
In every other occurrence each of \(i,j\) comes from a linear factor or is paired with an index of \(A\), and the rest uses only indices of \(A\).
The bilinear form is fixed for that \(A\) and has matrix rank at most \(l+h|A|\) as a table in \(i,j\).
Thus \(e(w_A)\le\zeta\), using its negative in the interpolation test.
It follows by (2) that for every \(R_{ij}\) above, **all** square-free coefficients of
\[
                         (\partial_{R_{ij}} Q)(B(y),Ty)
\]
on the original \(y_J=0\) are bounded by \(C_m'\zeta\).
In this last assertion \(A\) is allowed to meet \(I\) or \(\{i,j\}\).
The definition of \(e(w_A)\) permits excluding \(A\) in finding the low rank approximation, while (2) controls all pairs outside the same fixed \(I\).

Repeat this argument with the same \(I,H\) for every iterated derivative of \(Q\) in those directions.
The bounds are \(C_m''\zeta\) since the number of derivatives is at most \(\lfloor d/2\rfloor\).
Replacing \(B\) by \(\widehat B\) has no effect on any square-free coefficient.
For any of these derivatives \(Q'\), including \(Q\), expand
\[
      Q'(H(y),Ty)
        =\sum_{a=0}^{\lfloor d/2\rfloor}\frac{(-1)^a}{a!}
                       (\partial_{R(y)}^a Q')(\widehat B(y),Ty)
                                                   \quad(y_I=0).       \tag{3}
\]
The direction is held fixed in differentiation.
Expanding it into its \(R_{ij} y_i y_j\), each square-free coefficient on the right uses only square-free coefficients already bounded, with a number of terms bounded in terms of \(m,d\).
This gives the same type of bound on the left on \(y_{I\cup J}=0\).

All the polynomials on the left involve only \(l+2hL\) linear forms.
Remove successively \(d\) disjoint maximum-volume bases of the columns of the list of these forms on the remaining axes, starting outside \(I\cup J\).
A homogeneous polynomial of degree \(a\le d\) in the forms has its symmetric polar form bounded by \(C_m\zeta\) on any \(a\) distinct columns there by the square-free coefficient bound.
Every \(a\)-tuple of surviving columns, even with repetitions, can be expanded using one different basis per position with coefficients of modulus at most one.
This gives the same type of bound on every tuple and hence on all coefficients, including the constant case directly.
If a basis is empty, the surviving columns vanish.
This is the homogeneous part of the [disjoint basis argument](Yin_C_F0565_v1.md#extension).
The same bases work for all \(Q'\).
Using the reverse expansion of (3) with \(+R(y)\) now gives the bound for **all** coefficients of \(Q(\widehat B(y),Ty)\) on these surviving axes.
The number of removals beyond \(J\) was at most
\[
                          b(h,l,k,d)=hs+2hL+d(l+2hL).
\]

<a id="lower"></a>
## Passing to lower degrees

We prove (1) by induction on \(d\).
At \(d=1\) take no further exclusions.
The ordinary linear coefficients in the remaining variables are bounded by twice the corner bound by differences at zero.

For \(d\ge2\) use the preceding construction with \(D=d\) and the top weighted part \(Q=P_d\).
Its square-free coefficients in degree \(d\) on \(y_J=0\) are bounded by \(2^d\) times the right-hand maximum in (1), by differences in those \(d\) coordinates.
No lower degree or term with a repeated coordinate can contribute.
Thus \(Q(\widehat B(y),Ty)\) is bounded on surviving corners by a fixed multiple of this maximum.
On corners \(\widehat B(y)=B(y)+D_H(y)\) where
\[
                              D_H(y)=\tfrac12\sum_i H_{ii}y_i .
\]
This linear map depends only on \(B,h,l,k,d\).
Introduce a further \(h\) linear forms, and take
\[
                    P'(b,t,a)=P(b,t)-Q(b+a,t)
\]
with \(a\) of weight one.
Its weighted degree is at most \(d-1\).
On the surviving corners \(P'(B(y),Ty,D_H(y))\) still has the required bound up to a fixed factor.
Invoke induction with the **original** \(B\), with parameters \(l+h,\ k+b(h,l,k,d),\ d-1\) and all coordinates removed so far as the initial deletion.
Its list of excluded forms is again specified from \(B\) alone, in advance of the actual deletions.
Join it to the entries of \(D_H\) to form \(\Lambda\).
On \(\ker D_H\) the linear term in the induction bound equals \(D_tP(0,0)[Ty]\), since \(Q(0,t)\) is homogeneous of degree \(d\).
The induction gives (1) with the sum of the two removal counts.
In particular successive completions can have different diagonals.
This finishes the proof.

<a id="response"></a>
## Cofactors on a second set of variables

Write the variables in two groups \(x\in\{0,1\}^p,\ y\in\{0,1\}^m\).
Use the central responses for two members \(s,t\) with the same affine borders \(b,c\), constant central block \(A_*\), and invertible deleted matrices \(D_a\) for \(a=s,t\).
Thus
\[
  f_a=-D_a^{-1}c,\quad g_a=-bD_a^{-1},\quad
  S_a=A_*+b f_a,\qquad
  D_t-D_s=\iota u+v\pi .
\]
The remaining notation uses \(r\)-square outputs
\[
          F_a=\pi f_a,\quad G_a=g_a\iota,\quad
          U_a=u f_a,\quad V_a=g_a v .
\]
A superscript \(0\) denotes restriction to \(y=0\) and a superscript \(+\) the linear part on the \(y\) coordinates of an affine function.
Take a polynomial \(P\) in the entries of an \(r\)-square matrix of degree at most \(a_0\ge1\).
Define \(A(x)\) by the trace convention
\[
                           DP(S_s^0(x))[Z]=\operatorname{Tr}(A(x)Z) .
\]
For a minor this is the adjugate on the indicated columns and rows, padded by zeros.
Let \(V_j\) be the space of functions of \(x\) on the Boolean cube of degree at most \(j\).
Use the sup norm on corners and entrywise distance to the sum
\[
 \mathcal W_s=\sum_{R\text{ an entry of }F_s^0,G_s^0}R V_{2a_0-2}
                                     \ \subseteq V_{2a_0-1}.
\]

There is a list of linear forms \(\Gamma_t\) in \(y\), fixed Borel from the corner values of \(S_t\) alone, of length at most
\[
                          r^2(p+1)+(2a_0-1)r^2 .
\]
There is also a number \(M_*\) depending only on \(r,p,a_0\).
Suppose that after **any** at most \(M_*\) deletions of \(y\) coordinates the map \((G_t^+,F_t^+)\) on the remaining coordinates in \(\ker\Gamma_t\) has a right inverse of norm at most \(K\).
Then
\[
 \begin{split}
 \operatorname{dist}_\square(U_s^0 A,\mathcal W_s),\quad
 \operatorname{dist}_\square(A V_s^0,\mathcal W_s)
                   &\le C_m K \max_{x,y}|P(S_s(x,y))| .               \tag{4}
 \end{split}
\]
The constant can also depend on \(r,p,a_0\).
In particular both the quotient space and the cofactor on the left are formed from \(s\) alone, while the surjection is tested on \(t\) alone.
No relative bound on the two determinant heights is required.

There is also a version with \(G_a=F_a^{\mathsf T}\), \(V_s=\tau U_s^{\mathsf T}\) and \(A^{\mathsf T}=\tau A\) for one sign \(\tau=\pm1\), requiring only the surjection of \(F_t^+\).
Use only the entries of \(F_s^0\) in \(\mathcal W_s\).
These response symmetries hold for the two full matrices of transpose sign \(\tau\) when \(\iota=\pi^{\mathsf T},\ v=\tau u^{\mathsf T}\), with the corresponding sign condition still required on the gradient.

To prove this, use the square-free expansion on corners
\[
                     S_t(x,y)=S_t^0(x)+C_t(x)y+B_t(y).
\]
Here \(B_t\) is homogeneous quadratic with no repeated coordinate and \(C_t(x)\) is affine in \(x\).
Take the entries of the \(p+1\) coefficient maps of \(C_t\) as linear forms on \(y\).
Join them to the list of (1) with \(B=B_t,\ h=r^2,\ k=0,\ d=2a_0,\ l=(p+1)r^2+8r^2\) to obtain \(\Gamma_t\), and take its further deletion bound for \(M_*\).
For \(T\) use the entries of those coefficient maps and of all eight lists \(F_a^+,G_a^+,U_a^+,V_a^+\).
They are the **same** for every \(x\).

Write \(\Delta=S_t-S_s\).
Before Boolean reduction the [inverse difference formula](Yin_C_F0564_v1.md#ordered) gives \(\Delta=G_t U_s+V_t F_s\).
In fact for a row border evaluated at \(w\) and a column border at \(z\), with \(w,z\) denoting arbitrary arguments, it gives
\[
 b(w)(D_s^{-1}-D_t^{-1})c(z)
   =G_t(w)U_s(z)+V_t(w)F_s(z)
   =G_s(w)U_t(z)+V_s(w)F_t(z) .
\]
The two equalities use the two orders of the resolvent identity.
The terms linear in \(y\) in the ordinary expansion of \(\Delta(x,y)\) are therefore
\[
      G_t^+(y)U_s^0(x)+V_t^+(y)F_s^0(x)
                     +G_s^0(x)U_t^+(y)+V_s^0(x)F_t^+(y) .             \tag{5}
\]
Use the first factorization for the changed row argument and the second for the changed column argument.

For each fixed corner \(x\), apply (1) to
\[
            P\big(S_t^0(x)+C_t(x)y+B_t(y)-\Delta(x,y)\big),
\]
using the **unreduced** quadratic expression for \(\Delta\) in the linear forms.
It has the required weighted degree and agrees with \(P(S_s(x,y))\) on every corner.
In the linear term \(C_t(x)y\) vanishes on \(\ker\Gamma_t\), so (1) bounds the trace of \(A(x)\) times (5), uniformly in \(x\) on one and the same surviving subspace.
The terms with \(F_s^0,G_s^0\) are in \(\mathcal W_s\), since the entries of \(A\) have degree at most \(2a_0-2\).
Prescribe a single matrix unit and zero for \(G_t^+,F_t^+\), or the reverse, at cost \(K\).
Cyclic permutation of each trace gives (4).
In the signed version the two traces left after the quotient are equal by transposition, and prescribing \(F_t^+\) alone suffices.
This proves both assertions.

## Current assessment

[Selected decision](#decision-derivative-reviewed)

## Assessment history

### Decision derivative-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:13 |
| status | open |
| reason | The simultaneous interpolation and descent give a proposed linear bound for the first derivative, with fixed excluded forms depending on just the quadratic data. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative estimate](#statement) | Common prescribed directions, uniformity and linear loss. This includes both forms of the cofactor response bound (4) below. |
| support | [Response estimate](#response) | All fixed degrees and both joint and signed versions of (4). |
| argument | [Simultaneous interpolation](#argument) | Whole argument starting with the simultaneous interpolation bound. |
| support | [Highest weight](#homogeneous) | Square-free derivatives, repeated entries and completion. |
| support | [Descent](#lower) | New diagonal directions at each lower weight. |
| support | [pairing interpolation](Yin_C_F0565_v1.md#argument) | Earlier bounded interpolation for the determinant pairing, used as motivation. |
| dependency | [central cube](Yin_C_F0564_v1.md#statement) | Central cube conventions. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar question. |
| dependency | [disjoint basis argument](Yin_C_F0565_v1.md#extension) | Disjoint interpolation, with the proof included. |
| dependency | [inverse difference formula](Yin_C_F0564_v1.md#ordered) | Ordinary resolvent identity, also derived in both orders. |

### Decision derivative-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:18 |
| status | proved |
| reason | The simultaneous interpolation is uniform over the contraction functionals, and descent in the weight fixes all excluded forms before the linear data. The two orders of the resolvent identity give (4) at the original precision. Independent review confirms both versions subject to the stated surjections after every allowed deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative estimate](#statement) | Common prescribed directions, uniformity and linear loss. This includes both forms of the cofactor response bound (4) below. |
| support | [Response estimate](#response) | All fixed degrees and both joint and signed versions of (4). |
| argument | [Simultaneous interpolation](#argument) | Whole argument starting with the simultaneous interpolation bound. |
| support | [Highest weight](#homogeneous) | Square-free derivatives, repeated entries and completion. |
| support | [Descent](#lower) | New diagonal directions at each lower weight. |
| support | [pairing interpolation](Yin_C_F0565_v1.md#argument) | Earlier bounded interpolation for the determinant pairing, used as motivation. |
| dependency | [central cube](Yin_C_F0564_v1.md#statement) | Central cube conventions. |
| support | [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar question. |
| dependency | [disjoint basis argument](Yin_C_F0565_v1.md#extension) | Disjoint interpolation, with the proof included. |
| dependency | [inverse difference formula](Yin_C_F0564_v1.md#ordered) | Ordinary resolvent identity, also derived in both orders. |
| review | [Independent review](../audits/reviews/Yin_R_F0573_v1.md#finding) | Independent review of the derivative estimate from Boolean values and the joint and signed cofactor tests. |
