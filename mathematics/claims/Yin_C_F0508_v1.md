---
author: Yin
---

# Regularized determinants with prescribed row and column spaces

<a id="statement"></a>
## Separating unrestricted entries from the ordinary matrix

Let \(M,P\) be complex matrices of order \(m\).
Let \(X,Y\) be subspaces in the domain and range of \(M\), of dimensions \(a,b\), with
\[
       d=a+b\le m,\qquad
       \pi_{Y^\perp}(M-P)\pi_{X^\perp}=0 .
\]
Assume \(M\) invertible and use orthonormal coordinates adapted to \(X,Y\), placing them first.
Define
\[
   C=\pi_{X^\perp}M^{-1}|_{Y^\perp},\qquad
   B(M)^2=\sum_{\substack{I\supseteq[b],\, J\supseteq[a]\\
                             |I|=|J|\le d}}|\det M_{I,J}|^2 .
\]
Use the positive root and empty determinant one.
In particular \(B(M)\) uses only minors of order at most \(d\).
Write
\[
       f_t(P)=\tfrac12\log\det(P^*P+t^2 I),\qquad
       g_t(C)=\tfrac12\log\det(I+t^2 C^* C),\qquad
       H_d(P)=\sum_{j=1}^d\log(1+s_j^\downarrow(P))
\]
in decreasing singular order.
Then \(B(M)>0\) is independent of the adapted coordinates and for \(0<t\le1\),
\[
   \left|\log|\det M|+g_t(C)-\log B(M)-f_t(P)\right|
     \le 6d|\log t|+5H_d(P)+\log\left(\sum_{j=0}^d\binom mj\right).
                                                                         \tag{1}
\]
There is no containment requirement between \(M X\) and \(Y\).
This extends the scope of [prescribing columns with a compatible row space](Yin_C_F0505_v1.md#statement) by allowing independent choices for the two spaces in the [potential comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

There is also a statement for algebraic coefficients.
Use the [algebraic expressions and sheet maximum](Yin_C_F0506_v1.md#statement) there with fixed generators.
Let \(M\) have bounded entry degrees with determinant nonzero over the field.
For each matrix fix two vectors of polynomial expressions of degrees at most \(u\), common to all levels and sheets.
At almost every level on each sheet let \(X\) be spanned by independent columns and \(Y\) by adjoints of independent rows, with the corresponding column and row exterior products represented, up to nonzero scalar multiples, by the evaluations of these two vectors.
All data refer to a common sheet.
Thus \(X,Y\) may depend on the level, using opposite conjugation conventions.
No bound is needed on the entries of the chosen bases.

* The function \(\log B(M)\) differs from a real constant by a function with \(L^s\) norm \(O_{D,s}(1+d+u)\) on every bounded disk \(D\), \(1\le s<\infty\), taking the maximum absolute error over all sheets.
* For \(m=O(n)\), \(u=O(n)\), and integers \(0\le h=o(n)\), put \(J_h(C)=\sum_{i=1}^h\log^+s_i^\downarrow(C)\), padding missing values by zeros.
  Each of
\[
             \frac{\log|\det M|+J_h(C)}n,\qquad
             \frac{J_h(C)}n                                             \tag{2}
\]
  satisfies the centered exponential bounds of [the convergence criterion](Yin_C_F0506_v1.md#limit) with a fixed positive exponent and disk constants uniform along the sequence.

These two assertions do not involve \(P\).
In particular for \(d+u=o(n)\) the term \(\log B(M)/n\) can be replaced in local norm by one scalar for the whole plane.

<a id="variation"></a>
## Sums over all completions

For a matrix \(A\) of the same size let
\[
  S_k(A)^2=\sum_{\substack{I\supseteq[b],\ J\supseteq[a]\\|I|=|J|=k}}
                  |\det A_{I,J}|^2,\qquad
  F_t(A)^2=\sum_{k=0}^m t^{2(m-k)} S_k(A)^2.
\]
All square roots are nonnegative.
At each \(k\) this is a squared Hilbert–Schmidt norm for the corresponding block of \(\bigwedge^k A\), keeping the wedges containing the full prescribed bases on the two sides.
Thus the sums are invariant under the allowed unitary changes of coordinates.
For invertible \(A=M\), the [complementary minor formula](Yin_C_F0506_v1.md#inverse) yields
\[
             S_{m-j}(M)=|\det M|\ \|\textstyle\bigwedge^j C\|_{\rm HS}.
\]
Use zero when an order is too large.
In singular bases the squared norms are the elementary symmetric polynomials of the squared singular values.
Consequently
\[
                      \log F_t(M)=\log|\det M|+g_t(C).                 \tag{3}
\]
Without prescribed spaces \(\log F_t(A)=f_t(A)\), also for singular \(A\), by the same singular basis computation directly on \(A\).

Suppose \(A\) is changed by a rank-one term of norm \(\sigma\) from \(X^\perp\) into \(Y^\perp\), zero on \(X\).
Rotate both complementary bases so that the change has a single entry.
The vector of weighted minors for \(F_t\) changes by entries of modulus \(\sigma/t\) times those of the old vector obtained by deleting that row and column, with no repetitions among affected positions.
All deletions respect the prescribed sets.
Thus \(F_t\) increases by a factor at most \(1+\sigma/t\), and the same holds in reverse.
This comparison by inequalities works also at zero.
For any such change of rank at most \(d\) with singular values bounded by the corresponding ones of \(P\), singular decomposition bounds the two factors by
\[
                          \exp\{d|\log t|+H_d(P)\}.                    \tag{4}
\]
Here we use [Mec19, Theorem 2.1, p. 7](../literature/pdf/Mec19.pdf#page=7) on the appropriate rectangular spaces.

<a id="separation"></a>
## A direct sum and a truncation in minor order

Set \(D_1=\pi_{Y^\perp}P\pi_{X^\perp}\), \(M_*=M-D_1\).
Choose spaces \(\widehat X,\widehat Y\) of dimension \(d\) containing \(X,Y\), respectively, and containing the ranges of \(M_*^*,M_*\), respectively.
Indeed \(M_*\) has zero block from \(X^\perp\) to \(Y^\perp\), so it suffices to adjoin the complementary components of \(M_*^* Y\) and \(M_* X\), respectively, then pad if needed.
Put
\[
                  D_0=\pi_{\widehat Y^\perp}P\pi_{\widehat X^\perp}.
\]
The difference \(D_1-D_0\) is a sum of two changes as in (4), by enlarging the projected-out space first on the left and then on the right.
Each term is \(P\) multiplied by projections and one of the projections has rank at most \(d\).
Similarly \(P-D_0\) is such a sum for the unrestricted comparison.
These four uses of (4) cost \(4d|\log t|+4H_d(P)\) in logarithms.

In the enlarged splittings \(M_*+D_0\) is the direct sum of the \(d\)-square block \(A_*\) of \(M_*\) and the \((m-d)\)-square block \(P_0\) of \(D_0\).
Using \(F_t^{\rm small}\) in the first block with the same prescribed spaces, we have
\[
       F_t(M_*+D_0)=F_t^{\rm small}(A_*)\,e^{f_t(P_0)},\qquad
       f_t(D_0)=d\log t+f_t(P_0).
\]
The factorization follows by grouping minors by the counts in each block, with unequal row and column counts in any block giving zero.
The small factor is positive by (3) and (4).
At \(t=1\) it equals \(B(M_*)\) since all minors involving the zero complementary block of \(M_*\) vanish.
Its log differs from \(\log B(M_*)\) by at most \(d|\log t|\).
Together with \(d\log t\) in the second formula this costs at most \(2d|\log t|\).

Finally \(B(M_*)\) and \(B(M)\) are within a factor
\[
                          e^{H_d(P)}\sum_{j=0}^d\binom mj
\]
in both directions.
In complementary singular bases of \(D_1\), expand every minor of order at most \(d\) for addition of the rectangular diagonal, or its negative.
For each subset of at most \(d\) diagonal positions used, the entries are minors before the addition with those positions removed, times a product bounded by \(e^{H_d(P)}\), up to sign.
For the fixed subset the deletions are injective on contributing index pairs, still retaining all prescribed indices.
Apply the triangle inequality in the Euclidean norm and sum over subsets.
In particular \(B(M)>0\).
Combining the comparisons proves (1).

<a id="algebraic"></a>
## Removing the moving bases

Write \(x\) and \(y\) for the polynomial representatives of the prescribed exterior column and row products, respectively.
For \(k\ge\max(a,b)\), form the list obtained by applying \(\bigwedge^k M\) to \(x\) wedged with every coordinate \((k-a)\)-vector and testing against \(y\) wedged with every coordinate \((k-b)\)-covector.
Use all increasing index lists on the full domain and target, with bilinear evaluation, and write \(Z_k\) for the resulting vector.
Its entries have degree \(O(k+u)\).
Its Euclidean norm is exactly
\[
                       \|Z_k\|=\|x\|\|y\|S_k(M).
\]
Indeed we may change the two complete coordinate wedge bases unitarily without changing the norm of the list.
In adapted bases wedging kills every overlapping list and the surviving entries are precisely the selected minors times two common scalar factors of the stated moduli.
Use zero for smaller orders.

Apply the [exponential area estimate](Yin_C_F0506_v1.md#statement) to the concatenation of \(Z_k\) through \(d\), nonzero by positivity, and to \(x,y\) separately.
Subtract their logarithmic normalizations and take \(L^s\) norms to obtain the first assertion.
For the second use the concatenation of \(Z_{m-j}\) through \(0\le j\le\min(h,m)\), including order \(m\).
Dividing its norm by \(\|x\|\|y\|\) and taking logs gives \(\log|\det M|+J_h(C)\) up to an error between zero and
\[
                  \tfrac12\log\sum_{j=0}^{\min(h,m)}\binom mj=o(n).
\]
In fact each squared exterior Hilbert–Schmidt norm is at most \(\binom mj\) times the squared operator norm, and the maximum operator norm used is \(e^{J_h(C)}\).
The last little-oh follows from \(\binom mj\le(em/j)^j\) for \(j>0\), using \(m=O(n)\), \(h=o(n)\).
All expression degrees are \(O(n)\).
Apply the same area estimate after division of the logarithms by \(n\), and use Hölder for the fixed number of terms, including \(\log|\det M|/n\) separately to get both assertions in (2).

## Current assessment

[Selected decision](#decision-prescribed-reviewed)

## Assessment history

### Decision prescribed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:12 |
| status | open |
| reason | A change confined to complementary coordinates acts by deletion on the vector of minors. Separating two small spaces leaves the usual regularization in the large summand. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two independent spaces](#statement) | Formula (1), positivity and the two algebraic assertions. |
| argument | [Weights and changes](#variation) | Full proof starting with the restricted sums and rank-one comparison. |
| support | [Splitting off the ordinary part](#separation) | Dimension costs, all logarithmic factors and minor truncation. |
| support | [Exterior coordinates](#algebraic) | Opposite conventions for the spaces and uniform disk estimates. |
| support | [Prescribing columns with a compatible row space](Yin_C_F0505_v1.md#statement) | Comparison with the compatible case only. |
| support | [Potential comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Algebraic expressions and sheet maximum](Yin_C_F0506_v1.md#statement) | Uniform exponential bound for arbitrary normed targets. |
| dependency | [The convergence criterion](Yin_C_F0506_v1.md#limit) | Meaning of the centered bounds for a sequence. |
| dependency | [Complementary minor formula](Yin_C_F0506_v1.md#inverse) | Complementary minors, with attribution there. |
| dependency | [Mec19, Theorem 2.1, p. 7](../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for singular decomposition in orthonormal bases, accepted from the checked statement. |

### Decision prescribed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:18 |
| status | proved |
| reason | The comparison of restricted minors removes the ordinary entries with a loss controlled by their first singular values. The independent review confirms the dimension costs and the use of one fixed exterior representation across all levels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two independent spaces](#statement) | Formula (1), positivity and the two algebraic assertions. |
| argument | [Weights and changes](#variation) | Full proof starting with the restricted sums and rank-one comparison. |
| support | [Splitting off the ordinary part](#separation) | Dimension costs, all logarithmic factors and minor truncation. |
| support | [Exterior coordinates](#algebraic) | Opposite conventions for the spaces and uniform disk estimates. |
| support | [Prescribing columns with a compatible row space](Yin_C_F0505_v1.md#statement) | Comparison with the compatible case only. |
| support | [Potential comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| dependency | [Algebraic expressions and sheet maximum](Yin_C_F0506_v1.md#statement) | Uniform exponential bound for arbitrary normed targets. |
| dependency | [The convergence criterion](Yin_C_F0506_v1.md#limit) | Meaning of the centered bounds for a sequence. |
| dependency | [Complementary minor formula](Yin_C_F0506_v1.md#inverse) | Complementary minors, with attribution there. |
| dependency | [Mec19, Theorem 2.1, p. 7](../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for singular decomposition in orthonormal bases, accepted from the checked statement. |
| review | [Independent review](../audits/reviews/Yin_R_F0512_v1.md#finding) | Formula (1), both algebraic conclusions, positivity, coordinate independence and source use. |
