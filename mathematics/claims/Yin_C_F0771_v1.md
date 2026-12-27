---
author: Yin
---

# Matrix restrictions modulo arbitrary diagonal terms

<a id="statement"></a>
<a id="off-diagonal"></a>
## A matrix estimate after arbitrary diagonal perturbations

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [test of full random columns](Yin_C_F0764_v1.md#statement) uses a common left contraction to obtain many singular values in a fixed-dimensional matrix space.
When the value at a single final letter is kept free on the tested input columns, an additional diagonal matrix can be arbitrarily large.
Here is a version that controls the part transverse to **all** diagonal perturbations, even after further deletion of a small fixed fraction of output dimensions.
We allow arbitrary prescribed matrices in this deterministic result.
A development agent for Yin obtained the matrix estimates below on 2026-12-27.
The [additional right contraction](#right) is available even for continuous dependence of the matrix list on that contraction.
We also give [two sufficient conditions](#separation) for a positive fraction of singular values above a fixed threshold.

For \(b\ge1\) let \(D_1,\ldots,D_b\) be complex \(n\)-square matrices and put \(D(c)=\sum_{j=1}^b c_j D_j\).
Take \(0<\lambda<1\), \(0<\eta<1/b\).
There is a positive semidefinite contraction \(K\) and a list of unit columns \(u_i\), \(1\le i\le n\), such that
\[
    \operatorname{Tr}(I-K^2)\le(\lambda+b\eta)n,\qquad
    K e_i=\|K e_i\|u_i,\qquad
                       \sum_i u_i u_i^*\le \lambda^{-1}I.            \tag{68}
\]
Define
\[
       B(c)e_i=(I-u_i u_i^*) K D(c)e_i,\qquad
                |B|_2=\|B\|_{\rm HS}/\sqrt n .
\]
Then
\[
                 \|B(c)\|\le\eta^{-1/2}|B(c)|_2.                     \tag{69}
\]
In particular there is no restriction on the dimension of the space of allowed diagonals in the bound
\[
  \inf_{d\in\mathbb C^n}
        \left|\pi_{E^\perp}K(D(c)+\operatorname{diag}d)\right|_2^2
                  \ \ge\ \tfrac12 |B(c)|_2^2 ,
             \qquad \dim E\le \eta\lambda n/20 .                    \tag{70}
\]
More precisely the left side in (70) can be replaced by the smaller quantity
\[
                    \frac1n\sum_i
                      \operatorname{dist}(B(c)e_i,E+\mathbb C u_i)^2 .
                                                                    \tag{71}
\]
The choices are independent of \(c,E,d\).
The bounds hold also when a column \(K e_i\) is zero, with the corresponding \(u_i\) specified by the construction.

<a id="argument"></a>
<a id="ridge"></a>
## A regularization on the matrix coefficients and the site coordinates

Use the [matrix normalization](Yin_C_F0763_v1.md#statement) with a term for the coordinate projections and with variable diagonal completions.
At \(\tau>0\) take positive definite Hermitian matrices \(X\) of order \(n\), \(G\) of order \(b\), and columns \(D_j e_i-c_{ij} e_i\) assembled in \(n\)-by-\(b\) matrices \(A_i\).
Minimize
\[
 \begin{split}
    \operatorname{Tr}X-\log\det X+\lambda\sum_i\log X_{ii}
           -\eta n\log\det G+\tau\operatorname{Tr}G
             +\sum_i\operatorname{Tr}(G A_i^* X A_i)
 \end{split}                                                        \tag{72}
\]
over these matrices and complex \(c_{ij}\).
At fixed \(X,G\) the unique minimizers in the last variables are the weighted projections
\[
                       c_{ij}=\frac{e_i^* X D_j e_i}{X_{ii}} .
\]
Indeed each projected residual is \(X\)-orthogonal to \(e_i\), so any further change adds a positive definite quadratic form on that row of coefficients.
The reduced objective is continuous.
By Hadamard's inequality its part in \(X\) before the last sum is at least \(\operatorname{Tr}X-(1-\lambda)\log\det X\).
The part in \(G\) before the sum is coercive for \(\tau>0\), and the sum is nonnegative.
Thus the minimum exists at each fixed size.

Put \(K=X^{1/2}\), \(u_i=K e_i/\|K e_i\|\), \(C_i=K A_i G^{1/2}\) at the minimum.
Differentiating (72) in \(X,G\) holding the minimizing scalars fixed gives
\[
 \begin{split}
           K^2+\lambda\sum_i u_i u_i^*+\sum_i C_i C_i^*&= I,\\
                          \sum_i C_i^* C_i+\tau G &= \eta n I.
 \end{split}                                                        \tag{73}
\]
Here one multiplies the respective differentials on the two sides by \(X^{1/2}\) or \(G^{1/2}\).
The first identity and the traces give (68).
Also \(B(c)e_i=K A_i c\).
Using the first identity on the coefficient \(G^{-1/2}c\) gives \(\|B(c)\|\le\|G^{-1/2}c\|\), since the horizontal concatenation of the \(C_i\)'s has norm at most one.
The second identity yields
\[
                \eta n\|G^{-1/2}c\|^2
                             =\|B(c)\|_{\rm HS}^2+\tau\|c\|^2 .
\]
Take a convergent subsequence of \(K\) and all the \(u_i\)'s as \(\tau\) tends to zero at this fixed \(n\).
This proves (68)–(69) by continuity of \(B(c)\) in those variables, with no bound needed on the scalar completions themselves.
For measurable choices one can use just the compact constraints (68)–(69) in the [finite polynomial convention](Yin_C_F0583_v1.md#convention).

For (71) abbreviate \(B=B(c)\) and let \(P=\pi_E\).
At most \(2\dim E/\lambda\) indices have \(\|P u_i\|^2>1/2\) by (68).
Discard their total squared mass at cost at most \(2\dim E\,\|B\|^2/\lambda\).
On each remaining index first project \(B e_i\) off \(E\).
The squared loss is \(\|P B e_i\|^2\).
Projection off the remaining direction \((I-P)u_i\) costs at most \(2\|P B e_i\|^2\) further, since \(u_i^*B e_i=0\) and the remaining unit length before normalization is at least \(1/\sqrt2\).
Summing and using \(\|P B\|_{\rm HS}^2\le\dim E\,\|B\|^2\) gives a total squared loss bounded by
\[
                (3+2/\lambda)\dim E\,\|B\|^2
                       \le (3+2/\lambda)\dim E\,|B|_2^2/\eta .
\]
This proves the assertion, including the factor \(1/2\) in (70).
In fact there are also at least \(c_{\eta,\lambda} n\) singular values of \(\pi_{E^\perp} K(D(c)+\operatorname{diag}d)\) above \(c_{\eta,\lambda}|B|_2\) if \(|B|_2>0\) and \(\dim E\le\eta\lambda n/40\).
Otherwise append the ranges of the few large singular values to \(E\) and contradict (70).
Right multiplication by a diagonal unitary preserves all these estimates with the same per-column proof.

<a id="separation"></a>
## Two sufficient conditions for a singular value lower bound

Let \(T\) have columns
\[
           T e_i=\gamma_i B(c)e_i+t_i u_i,\qquad |\gamma_i|=1 .       \tag{74}
\]
The two lists of scalars can be arbitrary.
This includes \(T=K(D(c)\operatorname{diag}\gamma+\operatorname{diag}d)\) with
\[
                    t_i=\gamma_i u_i^* K D(c)e_i+d_i\|K e_i\|.
\]
For \(0<\rho_0\le 1\) either of the following conditions implies that \(T\) has at least \(c_* n\) singular values at least \(c_*>0\), with \(c_*\) depending only on \(\rho_0,\lambda,\eta\).
\[
 \begin{split}
          &|B(c)|_2\ge \rho_0,\\
          &|B(c)|_2\le 1/\rho_0,\qquad
                          \#\{i: |t_i|\ge\rho_0\}\ge\rho_0 n .
 \end{split}                                                         \tag{75}
\]
Indeed in the first case project off any fixed sufficiently small fraction of dimensions.
Columnwise the remaining squared norm summed on all columns is at least \(n |B(c)|_2^2/2\) by (71), since the projected distance test is unchanged by the unit factors and the multiple of \(u_i\).
In the second case let \(P\) be any orthogonal projection of rank at most \(\delta n\).
At most \(\delta n/(\lambda t_0^2)\) of the \(u_i\)'s have \(\|P u_i\|>t_0\), by (68).
For each remaining index counted on the second line of (75),
\[
            |u_i^*(I-P)T e_i|
              \ge \rho_0(1-t_0^2)-t_0/(\rho_0\sqrt\eta)
              \ge \rho_0/2 ,
\]
using orthogonality and (69), by first choosing \(t_0>0\) small.
Then take \(\delta\) so small that at least \(\rho_0 n/2\) such indices remain.
This lower bounds \(\|(I-P)T\|_{\rm HS}^2\) by \(\rho_0^3 n/8\).
In either case take the discarded projection on the large left singular directions.
If fewer than \(c_* n\) singular values reached \(c_*\), the remaining sum of squares would be at most \(c_*^2 n\), a contradiction for \(c_*\) small enough.
This argument gives the count before any use of a probability estimate.

<a id="right"></a>
## Compatibility of the diagonal completion with left multipliers

The following argument adds a right contraction to (68)–(71).
The coordinating agent for Yin supplied the right contraction formula and the proposal to use a fixed point with shifts on 2026-12-27.
We give the joint fixed point with the additional free diagonal completions of (72).

At each fixed \(n\), permit arbitrary complex matrices \(D_j(Q)\) continuous in a Hermitian contraction \(0\le Q\le I\).
In this section \(Q\) denotes the new contraction.
For statements without feedback take constant \(D_j\).
Use \(D(c)=\sum_j c_j D_j(Q)\) and the notation of (68).
There are choices satisfying (68)–(71) at the resulting \(Q\), with
\[
        \operatorname{Tr}(I-Q^2)
                      \le 2(b+1)(\lambda+b\eta)n .                   \tag{76}
\]
At every site with \(Q_{ii}\ge1/2\), for all \(c\),
\[
   \left|u_i^* K D(c)e_i-\|K e_i\|\,
                  \frac{(D(c)Q)_{ii}}{Q_{ii}}\right|
                                   \le 2\sqrt{2/\eta}\,|B(c)|_2.    \tag{77}
\]
In particular for \(D(c)=\sum_j\operatorname{diag}(f_j)D_j^0\) in the prescribed family the quotient on the left is
\[
             \sum_j f_j(i)\frac{(D_j^0 Q)_{ii}}{Q_{ii}} .
\]
This identity is compatible with every tested left multiplier, even if the weighted orthogonal diagonal completion in (72) would differ for the individual products.
The discarded indices where \(Q_{ii}<1/2\) or \(\|K e_i\|<1/2\) number at most a fixed multiple of \((b+1)(\lambda+b\eta)n\) by trace.

<a id="fixed-point"></a>
### A joint choice without a continuity hypothesis on minimizers

At \(\tau>0\) seek the stationary identities (73) with the weighted residuals \(A_i\) of (72) using \(D_j(Q)\).
Write \(A_j'\) for the \(n\)-square matrix with columns \(D_j(Q)e_i-c_{ij} e_i\), so the columns of \(A_i\) in (72) are the \(A_j'e_i\).
Define
\[
             \widetilde A_j=\sum_k (G^{1/2})_{kj} A_k' .
\]
Fix \(0<\delta<(1-\lambda)/2\).
On the compact convex product \(\delta I\le X\le I,\ 0\le Q\le I\), compute the scalars \(c_{ij}\) by (72) and then
\[
    G=\eta n\left(\tau I+\sum_i A_i^* X A_i\right)^{-1},
      \qquad
    W=I+\lambda\,\operatorname{diag}_i(1/X_{ii})+\sum_i A_i G A_i^* .
\]
Use the continuous map
\[
   (X,Q)\ \longmapsto\
     \left(\delta I+(1-\delta) W^{-1},\
           \left(I+\sum_j \widetilde A_j^*(I-X)\widetilde A_j
              \right)^{-1/2}\right) .                               \tag{78}
\]
Both images lie in the stated sets since \(W\ge I\) and \(I-X\ge0\).
The map has a fixed point by the finite dimensional Brouwer theorem.
For completeness, embed the compact convex product in a simplex in its real affine span and extend the map by first taking nearest points in the product.
The nearest point exists by compactness, is unique by strict convexity of squared distance and is continuous by uniqueness and compactness.
For the extended map \(f\), at the vertices \(v\) of successive barycentric subdivisions label each vertex by an index \(j\) with \(v_j>f(v)_j\) in barycentric coordinates, unless the vertex itself is fixed.
Every such label belongs to its face.
There is an odd number of simplices with every label in each subdivision.
Indeed in dimension \(d\) count incidences with facets carrying the first \(d\) labels.
Interior facets count twice, and the boundary count is odd by induction on the original facet opposite the last label, starting with a point.
A simplex with all labels contributes one, a simplex carrying precisely the first \(d\) labels contributes two, and the others contribute zero.
The mesh tends to zero since the distance between the barycenters of nested faces is at most \(d/(d+1)\) times the previous diameter, by averaging their vertices.
Taking a common subsequential limit of all the vertices of a fully labeled simplex gives \(v_j\ge f(v)_j\) for every \(j\), hence equality by summation.
The fixed point belongs to the product by the image condition.

At its fixed point
\[
               1-\delta=(XW)_{ii}-\delta W_{ii}\le (XW)_{ii}.
\]
The contribution of \(A_i G A_i^*\) in this last diagonal entry is zero, since \(e_i^*X A_i=0\).
For \(l\ne i\), \(A_l^*e_i\) uses only the original matrix entries because the diagonal completion is at \(l\).
Moreover \(\|X^{1/2}A_l\|\) is bounded by the norm of the matrix with columns \(X^{1/2}D_j(Q)e_l\), by orthogonal projection.
Those quantities are bounded uniformly at fixed \(n\) by continuity on the compact set of \(Q\)'s.
Since \(\|G\|\le\eta n/\tau\) this gives
\[
          1-\delta\le X_{ii}+\lambda+C_{n,\tau}\sqrt{X_{ii}} .
\]
Thus all the \(X_{ii}\)'s stay bounded below by a positive constant independent of \(\delta\) at this size and \(\tau\).
Passing to a subsequence as \(\delta\downarrow0\) gives \(X=W^{-1}>0\) and both exact identities (73), with the second fixed point equation of (78) unchanged.
This procedure does not choose a continuous family of minimizers of (72).

<a id="trace"></a>
### The right bound and its trace cost

Use the latter fixed point with \(K=\sqrt X\).
The horizontal concatenation of the \(K\widetilde A_j\)'s has norm at most one by the first line of (73).
Put \(S=I-K^2\).
For any \(c\) the upper bound on this concatenation and the second equation of (78) give
\[
 \begin{split}
       \left\|\sum_j c_j A_j' Q\right\|
            &\le \sqrt2\,\|G^{-1/2}c\|,\\
      \eta n\|G^{-1/2}c\|^2
            &=\|B(c)\|_{\rm HS}^2+\tau\|c\|^2 .
 \end{split}                                                       \tag{79}
\]
In the first inequality split the squared norm on each input between \(K\) and \(S^{1/2}\).
The first part is bounded by the horizontal norm with coefficient \(G^{-1/2}c\).
The second uses \(\sum_j Q\widetilde A_j^* S\widetilde A_j Q\le I\) and Cauchy–Schwarz in the coefficient index.

Write \(S_1\) for the restriction of \(S\) to \(K^2<1/2\), extended by zero, and \(S_2=S-S_1\).
The contribution \(\sum_j\widetilde A_j^* S_1\widetilde A_j\) has rank at most \(2b\operatorname{Tr}S\).
For the second contribution use
\[
  \sum_j \operatorname{Tr}(\widetilde A_j^* S_2\widetilde A_j)
       \le 2\operatorname{Tr}\left(
                     S_2\sum_j K\widetilde A_j\widetilde A_j^*K\right)
       \le 2\operatorname{Tr}S .
\]
Indeed \(S_2\le2K S_2 K\) by the choice of its spectral support.
The difference between the two inverse matrices with and without the first contribution has rank at most its rank, is positive in the order of the larger minus the smaller inverse, and has norm at most one.
The trace deficit of the inverse with only the second contribution is at most that contribution's trace.
This proves (76).

At each \(Q_{ii}>0\), use
\[
    \left(\sum_j c_j A_j' Q\right)_{ii}
                  =(D(c)Q)_{ii}-\left(\sum_j c_j c_{ij}\right)Q_{ii},
       \qquad
    u_i^*K D(c)e_i=\|K e_i\|\sum_j c_j c_{ij}.
\]
Multiply the first equality by \(\|K e_i\|\) before taking limits.
Use (79) and pass to simultaneous limits of \(K,Q,u_i\) as \(\tau\downarrow0\).
The matrices \(D_j(Q)\) converge by continuity.
The inequalities just obtained have no unbounded scalar completions left.
This proves (77), as well as (68)–(71) by the same reasoning as before.
For a finite real polynomial specification of the data and the continuous dependence, the measurable choice from the final conditions can again be made by the [finite rank convention](Yin_C_F0583_v1.md#convention).

For instance suppose that in (74) one knows a spread bound for
\[
       d_i+\gamma_i(D(c)Q)_{ii}/Q_{ii}
\]
on a prescribed set of indices with \(Q_{ii},\|K e_i\|\ge1/2\).
Then (77) gives the second case of (75) wherever that spread threshold is sufficiently large compared with \(|B(c)|_2\).
If \(|B(c)|_2\) itself is bounded below, the first case applies without reference to the diagonal.
This specifies a way to use the estimate when the restored observable includes the indicated diagonal shift.

## Current assessment

[Selected decision](#decision-all-diagonals-reviewed)

## Assessment history

### Decision all-diagonals-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:54 |
| status | open |
| reason | The proposed estimate normalizes the column directions of a contraction, removes the scalar component of each column and also permits a continuous dependence on the right contraction. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform matrix restrictions](#statement) | Common operators, lower bounds modulo all diagonals, singular counts in (75) and the feedback assertion (76)–(77). |
| argument | [Simultaneous normalization](#argument) | Weighted column projections, trace loss, vanishing columns and lower estimates on further subspaces. |
| argument | [Singular values](#separation) | Uniform lower count from a projected norm or many large scalar coordinates. |
| argument | [Right contraction](#right) | Diagonal reading compatible with all prescribed left multipliers. |
| argument | [Continuous dependence](#fixed-point) | Compact map, existence proof and positivity before removal of the regularization. |
| argument | [Trace and limits](#trace) | Bounds on the right, vanishing ridge parameter and measurability for polynomial specifications. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular samples. |
| support | [test of full random columns](Yin_C_F0764_v1.md#statement) | Comparison of the desired matrix hypotheses only. |
| dependency | [matrix normalization](Yin_C_F0763_v1.md#statement) | Preceding determinant argument for common matrices. |
| dependency | [finite rank convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |

### Decision all-diagonals-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:05 |
| status | proved |
| reason | The independent review verifies the simultaneous restrictions, singular counts and fixed point including the limit on the diagonal threshold. The attribution check uses the local BL00 theorem and the existing verification of the parity lemma, with the full proof given here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform matrix restrictions](#statement) | Common operators, lower bounds modulo all diagonals, singular counts in (75) and the feedback assertion (76)–(77). |
| argument | [Simultaneous normalization](#argument) | Weighted column projections, trace loss, vanishing columns and lower estimates on further subspaces. |
| argument | [Singular values](#separation) | Uniform lower count from a projected norm or many large scalar coordinates. |
| argument | [Right contraction](#right) | Diagonal reading compatible with all prescribed left multipliers. |
| argument | [Continuous dependence](#fixed-point) | Compact map, existence proof and positivity before removal of the regularization. |
| argument | [Trace and limits](#trace) | Bounds on the right, vanishing ridge parameter and measurability for polynomial specifications. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from singular samples. |
| support | [test of full random columns](Yin_C_F0764_v1.md#statement) | Comparison of the desired matrix hypotheses only. |
| dependency | [matrix normalization](Yin_C_F0763_v1.md#statement) | Preceding determinant argument for common matrices. |
| support | [BL00, UCF copy](../literature/pdf/BL00--ucf.pdf#page=205) | Borwein and Lewis, Theorem 8.1.3, p. 205, states Brouwer's theorem for a nonempty compact convex set. The product in (78) is such a set in the real space of Hermitian pairs. The proof here is included locally. |
| support | [Sperner parity attribution](../audits/reviews/Yin_R_A1374_v1.md#source-scope) | The checked attribution there identifies [Wil16, Wilkins, MA3486, Part II, Lemma 7.1, pp. 92–93](https://www.maths.tcd.ie/~dwilkins/Courses/MA3486/MA3486_Hil2016_CourseNotes/MA3486_Hil2016_PartII.pdf#page=22) for the same face labeling and odd count. The parity induction here starts from dimension zero. |
| dependency | [finite rank convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| review | [Independent review](../audits/reviews/Yin_R_F0775_v1.md#finding) | Independent review of matrix restrictions modulo arbitrary diagonal terms and the joint continuous choice. |
