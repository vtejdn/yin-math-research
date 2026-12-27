---
author: Yin
---

# Correction equations on overlapping site spaces

<a id="statement"></a>
## Two bounds for corrections

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider a perturbation with a correction column at each site.
If the columns have disjoint supports, separate scalar equations can use separate correction parameters.
For overlapping supports we prove the following two estimates obtained by a development agent for Yin on 2026-12-27.

* The [common contraction (47)](#regularizer) makes the sum of the orthogonal projections bounded at a prescribed trace cost.
  The [consequences for small supports](#supports) include a bounded number of conflicting partners per site, a lower bound for sums on separated supports and many independent rows for disjoint triples.
* The [count (48)](#jacobian) bounds the number of independent polynomial evaluations left by exact correction equations.
  In particular one may retain bilinear equations in the interpolation count without taking large determinants to eliminate the row parameters.

These are finite dimensional conclusions.
No response estimate or assertion about the laws of the original entries is made here.

<a id="argument"></a>
<a id="regularizer"></a>
## A common contraction on row spaces

Let \(V_i\) be subspaces of complex rows of length \(n\), with \(\dim V_i\le s\), \(1\le i\le n\).
For each fixed \(L>2s\) there is a positive semidefinite contraction \(R\) on the site coefficients with
\[
        \operatorname{Tr}(I-R^2)\le 2sn/L,\qquad
        \sum_i \pi_{V_i R}\le L I .                                  \tag{47}
\]
Here \(\pi\) projects onto the adjoint columns of the indicated rows.
One may require the choices to be measurable in the given spaces.

First, whenever a nonzero subspace \(E\) of the current row space has
\[
                   \sum_i\dim(V_i\cap E)\ge L\dim E ,
\]
project each \(V_i\) into \(E^\perp\) and work on that complement.
The total dimension removed from the ambient space is at most \(sn/L\), by the decreases of the sum of the dimensions of the given spaces.
After termination write \(B_i\) for orthonormal row bases of the surviving spaces on the remaining ambient dimension \(d\).
For zero rows use determinant one in what follows.
Minimize over positive definite Hermitian \(d\)-square matrices
\[
          f(X)=\operatorname{Tr}X-L\log\det X+
                          \sum_i\log\det(B_i X B_i^*).
\]
The objective is coercive at each fixed size.
To see this take a sequence leaving all compact subsets of the positive cone.
Pass to a convergent subsequence of ordered orthonormal eigenbases, with the corresponding eigenvalues \(x_1\le\cdots\le x_d\).
For each \(B_i\) take the independent columns of its matrix on the limiting eigenbasis greedily from \(d\) down to one, with index set \(J_i\).
The selected maximal minor stays bounded below in modulus along the subsequence.
Cauchy–Binet gives \(\log\det(B_i X B_i^*)\ge \sum_{j\in J_i}\log x_j-O(1)\).
For \(E_k\) spanned by the first \(k\) limiting eigenvectors, identifying rows with their adjoints, we have
\[
           |J_i\cap[1,k]|=\dim(\operatorname{row}B_i\cap E_k).
\]
Indeed the number selected above \(k\) is the rank of the projection of that row space to the final \(d-k\) eigenvectors.
Thus the partial sums \(C_k=\sum_i |J_i\cap[1,k]|-Lk\) are strictly negative for all \(1\le k\le d\).
Summation by parts gives a lower bound
\[
             x_d+C_d\log x_d+
                \sum_{k<d}(-C_k)\log(x_{k+1}/x_k)-O(1).
\]
This tends to infinity if \(x_d\) tends to infinity, if \(x_d\) tends to zero, or if \(x_1\) tends to zero while \(x_d\) stays between positive constants.
These cases after subsequences prove the claim.

At a minimizer, differentiation in arbitrary Hermitian directions and multiplication on the left and right by \(X^{1/2}\) gives
\[
            X-LI+\sum_i X^{1/2}B_i^*(B_i X B_i^*)^{-1}B_i X^{1/2}=0 .
\]
Each last term is precisely the orthogonal projection onto the adjoints of the rows of \(B_i X^{1/2}\).
Take \(R=(X/L)^{1/2}\) there and zero on the previously removed space.
The identity proves the contraction and Bessel bounds.
Its trace gives at most \(sn/L\) additional trace loss.
This proves (47).
The conclusion alone, including the projections by rank strata, uses [finite real polynomial conditions](Yin_C_F0583_v1.md#convention).
One can select a contraction by these conditions on the given data, for example by taking the smallest admissible projected dimensions in lexicographic order, then successive coordinate minima.
For clarity, the set satisfying (47) is closed since on taking a limit the row ranges can only lose directions from a limit of the projected ranges.
The same is true with upper bounds on the projected dimensions, so those minima exist.

<a id="supports"></a>
## Consequences for small supports

Write \(P_i=\pi_{V_i R}\).
For \(0<\delta<1\) call distinct indices \(i,l\) conflicting if \(\|P_iP_l\|>\delta\).
Each site has at most \(s L/\delta^2\) conflicting partners since
\[
           \sum_l\|P_iP_l\|_{\rm HS}^2
             =\sum_l\operatorname{Tr}(P_iP_l)\le sL .
\]
On a set \(S\) of size at most \(a\) with no conflicts and \((a-1)\delta\le1/2\), for arbitrary rows \(u_i\in V_i R\),
\[
                \left\|\sum_{i\in S}u_i\right\|^2
                            \ge\frac12\sum_{i\in S}\|u_i\|^2 .
\]
Indeed each cross term uses \(|u_i u_l^*|\le\delta\|u_i\|\|u_l\|\).
Taking adjoints gives the same assertion about columns in the respective projection ranges.
Also \((R^2)_{ii}\ge1/2\) except at at most \(4sn/L\) sites by (47).

Suppose there are \(M\) disjoint triples of distinct sites, with no conflict inside each triple for \(\delta=1/8\).
For each triple form a nonzero row \(f_t\) by summing three rows, one from each \(V_iR\) on the triple.
A row in the sum may be zero.
Let \(U\) have rows \(f_t/\|f_t\|\).
Then \(\|U\|^2\le 2L\), since for each column \(x\), Cauchy–Schwarz and the preceding lower bound give
\[
         |f_t x|^2/\|f_t\|^2
                    \le 2\sum_{i\ {\rm in\ triple}\ t}\|P_i x\|^2 ,
\]
and (47) applies once over the triples.
In particular \(U\) has at least \(M/(4L)\) singular values at least \(1/\sqrt2\), by summing the squares to get \(M\).
Restricting its domain to a subspace of codimension \(k\) reduces this count by at most \(k\), by intersecting with the right singular space.

If \(m'\) such singular values remain, there is a choice of \(m'\) rows whose restriction to this domain has least row singular value at least \(1/\sqrt{2 M m'}\) for \(m'>0\).
Indeed take an isometry of \(m'\) left singular vectors for the restricted matrix.
Select a square row submatrix of the isometry of maximum determinant modulus.
All rows expand on it with coefficients of modulus at most one by replacement of one row.
The expansion matrix has norm at most \(\sqrt{M m'}\), so the selected submatrix has least singular value at least \(1/\sqrt{M m'}\).
Restricting on input to the matching right singular vectors proves the assertion, including the factor \(1/\sqrt2\).
A lower bound on the unnormalized row lengths thus gives a corresponding bound for the selected original rows by diagonal multiplication.

<a id="jacobian"></a>
## Counting polynomial evaluations under exact equations

Let the complex variables be in finitely many groups of sizes \(n_a\), and use total degree separately in each group.
Let \(F_1,\ldots,F_m\) be polynomials of group degrees at most \(d_a\).
At each point of a set \(\Omega\) suppose all \(F_i\) vanish and their differentials are independent.
For integers \(J\ge0\), \(D_a\ge0\), the rank of restriction to \(\Omega\) of polynomials of group degrees at most \(D_a\) is at most
\[
        \boxed{\quad
        \binom{m+J}{m}^{-1}
                       \prod_a\binom{n_a+D_a+J d_a}{n_a} .\quad}     \tag{48}
\]
Indeed let \(p_\alpha\) have linearly independent restrictions.
The ambient polynomials \(p_\alpha F^\gamma\) for all \(\alpha\) and \(|\gamma|\le J\) are linearly independent.
Otherwise take the least total \(\gamma\)-degree occurring in a nonzero relation.
At each point of \(\Omega\) the Taylor terms of that degree give a linear combination of distinct monomials of independent linear forms, with coefficients the corresponding linear combinations of the \(p_\alpha\) at that point.
Every coefficient must vanish at every point.
This contradicts independence on \(\Omega\).
Counting these polynomials and the ambient monomials proves (48).
No bound on the sizes of the inverse differentials is needed.
When conjugate variables of some groups are counted independently, impose the rank hypothesis on the independent complex variables.
The evaluated points can satisfy the conjugation constraints without imposing them as additional polynomial equations.

For the [table rank bound](Yin_C_F0696_v1.md#interpolation) use \(J=\lceil L_0 n\rceil\), with \(L_0\ge1\) the polynomial interpolation degree.
If the main group has \(N_0=O(n)\) variables, group degree \(O(L_0 n)\) and constraint degrees \(O(1)\), while \(m=O(n)\), the logarithmic contribution of its binomial factor and the denominator of (48) is at most
\[
                    (N_0-m)\log L_0+O(n)
\]
with the constant independent of \(L_0\).
This follows by the binomial upper bound and \(\binom{m+J}{m}\ge (J/m)^m\) for \(m>0\), using boundedness of \(t|\log t|\) on bounded intervals near zero.
An additional group with \(O(\lambda n)\) variables and degree \(O_{L_0}(n)\) after the multiplication, with these upper constants independent of \(\lambda\), costs at most \(n\) in logarithms by choosing \(\lambda\) sufficiently small after the degree.
A fixed number of remaining variables with polynomial degree in \(n\) costs \(O_{L_0}(\log n)\).
Thus one may retain all the old linear and bilinear equations in the interpolation without eliminating a matrix of linear size whose entries involve as many independent row parameters.

## Current assessment

[Selected decision](#decision-overlapping-sites-reviewed)

## Assessment history

### Decision overlapping-sites-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:20 |
| status | open |
| reason | The proposed argument regularizes the site spaces simultaneously and counts independent constraints by multiplying table entries by powers of the equations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounds for overlapping sites](#statement) | Trace cost, projection sum, support and row estimates and the independent equation count. |
| argument | [Simultaneous contraction](#argument) | Removing crowded subspaces, coercivity and the matrix derivative. |
| argument | [Small supports](#supports) | Conflicts, the joint lower bound, disjoint triples and row selection after homogeneous constraints. |
| argument | [Exact equations](#jacobian) | Rank of table evaluations, groups of variables and the logarithmic estimates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use in the singular evaluation problem. |
| dependency | [finite real polynomial conditions](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| support | [table rank bound](Yin_C_F0696_v1.md#interpolation) | Setting of the interpolation application only. |

### Decision overlapping-sites-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:26 |
| status | proved |
| reason | The independent review verifies the projection sum and trace bound including dimension drops, the support and disjoint triple estimates and the table rank bound for common equations with independent differentials. Their hypotheses still need checking in any application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bounds for overlapping sites](#statement) | Trace cost, projection sum, support and row estimates and the independent equation count. |
| argument | [Simultaneous contraction](#argument) | Removing crowded subspaces, coercivity and the matrix derivative. |
| argument | [Small supports](#supports) | Conflicts, the joint lower bound, disjoint triples and row selection after homogeneous constraints. |
| argument | [Exact equations](#jacobian) | Rank of table evaluations, groups of variables and the logarithmic estimates. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use in the singular evaluation problem. |
| dependency | [finite real polynomial conditions](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| support | [table rank bound](Yin_C_F0696_v1.md#interpolation) | Setting of the interpolation application only. |
| review | [Independent review](../audits/reviews/Yin_R_F0769_v1.md#finding) | Independent review of correction equations on overlapping site spaces and the polynomial evaluation count. |
