---
author: Yin
---

# The logarithmic cost of changing the two kernel spaces

At a Brown atom accounted for entirely by the kernel, one projection product measures the discrepancy between the omitted-zero logarithm and the potential off that atom.
For a change of representation with linear growth this gives an identity on every rectangular matrix, with one term for the matrix and one for its adjoint in the original algebra.
An upper triangular twist admits a separate formula for each of the two kernel spaces.

## Statement

### A fully accounted atom

Work in a finite von Neumann algebra with a faithful normal finite trace \(\mathrm t\).
Use the logarithmic ring of affiliated matrices with \(\mathrm t\log^+|X|<\infty\), summing on matrix diagonals.
Let \(\mathcal P(X)\) denote the trace logarithm of \(|X|\) with zero omitted.
In particular \(\mathcal P(0)=0\), and \(-\infty\) is allowed.
Use \(s_r(X),s_l(X)\) for the input and output supports.
The Brown measure of a square matrix uses the same summed trace.

Suppose \(S\) is square in the logarithmic ring, \(z\in\mathbb C\), \(j\ge1\) and
\[
             L=(S-zI)^j,\qquad
             \mu_S^{\rm Brown}(\{z\})=\mathrm t(\pi_{\ker L}).
\]
With \(E=s_r(L),\ F=s_l(L)\) one has
\[
        \mathcal P(L)+\mathcal P(E F)
               = j\int_{w\ne z}\log|w-z|\,d\mu_S^{\rm Brown}(w).
                                                                    \tag{1}
\]
The product \(E F\) has input support \(F\) and output support \(E\).
Its logarithm is nonpositive and is zero precisely for \(E=F\).
If the integral is finite, both terms are finite.

### Changes of representation

Take the assumptions of [C928](Yin_C_A0928_v1.md#a-filtered-algebra) with exponent \(r\).
For a self-adjoint \(H\) over the filtered algebra and \(j\ge r\), use \(S=\Phi(H)\), \(z=0\) above.
Then the right hand side of (1) is \(j\mathcal P(H)\).
For \(r=1\) take any rectangular \(B\) and let \(X=\Phi(B),\,Y=\Phi(B^*)\).
Then
\[
 \begin{split}
       \mathcal P(X)+\mathcal P(Y)
            &+\mathcal P(s_r(Y)s_l(X))+\mathcal P(s_r(X)s_l(Y))
                                      =2\mathcal P(B).              \tag{2}
 \end{split}
\]
In particular \(\mathcal P(X)+\mathcal P(Y)\ge2\mathcal P(B)\).
If \(\mathcal P(B)\) is finite then both images have finite omitted-zero logarithms, and equality in this last inequality is equivalent to \(s_r(Y)=s_l(X)\) and \(s_r(X)=s_l(Y)\).

### Upper triangular inputs

For rectangular matrices \(C,D,W\) in the logarithmic ring with compatible shapes write
\[
        A=\begin{pmatrix} C&W\\0&D\end{pmatrix},\qquad
        P=I-s_r(D),\qquad Q=I-s_l(C).
\]
Then \(\operatorname{rk} A=\operatorname{rk} C+\operatorname{rk} D\) exactly when \(Q W P=0\).
Under that condition,
\[
            \mathcal P(A)
              = \mathcal P([C,\ W P])
                     +\mathcal P\left(\binom{Q W}{D}\right)
              \ \ge\ \mathcal P(C)+\mathcal P(D).                    \tag{3}
\]
If both diagonal logarithms are finite, the excess over their sum is
\[
     \frac12\mathrm t\log(I+R R^*)+
     \frac12\mathrm t\log(I+T^*T),\qquad
                   R=C^\dagger W P,\qquad T=Q W D^\dagger .        \tag{4}
\]
It vanishes exactly when \(W P=QW=0\).
There is no term involving the block \(s_l(C) W s_r(D)\).

For any discrete group \(G\), take two unitary representations \(u,v\) in a von Neumann algebra \(N\) with faithful normal tracial state, and
\[
       b:G\to L^2(N),\qquad b(gh)=u_g b(h)+b(g)v_h .
\]
Twist a group-ring matrix \(B\) by
\[
        g\longmapsto
           \lambda_G(g)\otimes
              \begin{pmatrix} u_g& b(g)\\0&v_g\end{pmatrix}.         \tag{5}
\]
After ordering the two coordinate families this gives the displayed \(A\).
With the second matrix coordinate summed, \(\operatorname{rk}A=2\operatorname{rk}_G B\), and (3) gives \(\mathcal P(A)\ge2\mathcal P_G(B)\).
At finite \(\mathcal P_G(B)\), (4) gives the exact difference.
In particular there is equality for a square \(B\) of full regular rank.

## Argument

### Removing the Brown atom

Use the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), and [the invariant-corner formula](../audits/literature/HS07/Yin_U002.md#invariant-corners) of Haagerup and Schultz, multiplying normalized logarithms and Brown probabilities by the trace of the relevant unit.
By [their translation and power formulas](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals), the Brown measure of \(L\) is the image of the given measure by \(w\mapsto(w-z)^j\).
The kernel of \(L\) is invariant.
Writing \(E=I-\pi_{\ker L}\), the two diagonal compressions are zero on the kernel and \(E L E\) on the complement.
Therefore the Brown measure of \(E L E\) in the corner, with its original trace, is exactly the image of the given measure away from \(z\).
The mass at zero remaining there is zero by hypothesis.
Hence \(E L E\) has zero kernel in the corner, since a kernel of positive dimension would again supply a Brown atom by invariance.
The assertion is immediate for an empty corner.

Write \(L=V|L|\).
In the \(E\) corner we have \(E L E=(E V)|L|\), where \(|L|\) is an affiliated unit on \(E\).
The product has full rank there, so \(E V\) has full rank too.
Its squared output modulus is \(E F E\), which is also the squared output modulus of \(E F\).
Thus the latter has full output support \(E\) and initial support \(F\) by equality of the two support traces and \(E F=E F F\).
By multiplicativity in the corner, with both full logarithms there allowed to be \(-\infty\),
\[
                  \mathrm t_E\log|E L E|
                         =\mathcal P(E F)+\mathcal P(L).
\]
Here \(\mathrm t_E\) is the inherited trace.
The potential at zero in this corner gives (1).
The norm bound on \(E F\) gives the sign.
Vanishing of the logarithm requires \(F E F=F\) by faithfulness, hence \(F\le E\) and then equality by their traces.

For the self-adjoint source, [C928 (2)](Yin_C_A0928_v1.md#a-filtered-algebra) supplies exactly the hypothesis at zero for every \(j\ge r\), in the same trace after rescaling from probability.
In the linear case apply (1) to the change of representation of
\(\begin{pmatrix}0&B\\B^*&0\end{pmatrix}\)
at \(j=1\).
The new input support is \(\operatorname{diag}(s_r(Y),s_r(X))\) and the output support is \(\operatorname{diag}(s_l(X),s_l(Y))\).
The original absolute value has the two nonzero singular lists of \(B\) and \(B^*\), with their respective kernels omitted.
This proves (2) and the equality condition.

### An exact split across the two supports

Project the algebraic image of \(A\) on affiliated columns onto its bottom component.
This gives the range of \(D\).
When that component is zero the top ranges over the sum of the range of \(C\) and that of \(W P\).
Projecting the latter sum off the range of \(C\) gives the extra dimension \(\operatorname{rk}(Q W P)\).
This proves the rank assertion by [the dimension rule on affiliated columns](Yin_C_A0837_v1.md#systems-on-affiliated-columns).

When \(Q W P=0\), use the orthogonal input groups consisting of the first input together with the range of \(P\), and then \(s_r(D)\).
Use the output groups \(s_l(C)\), and then the sum of \(Q\) and the original bottom space.
In this order the diagonal maps are
\[
           U_1=[C,\ W|_P],\qquad
           U_2=\binom{Q W}{D}\Big|_{s_r(D)}
\]
and the only other block is above the diagonal, namely \(s_l(C)W s_r(D)\).
The first map is onto its whole output on affiliated columns and the second is injective on its whole input.
This follows respectively from \(\operatorname{im} C=s_l(C)U^{m_C}\) with \(m_C\) the number of rows of \(C\) and \(U\) the affiliated algebra, and injectivity of \(D\) on its initial support.
Thus \(A\) has just the kernel of \(U_1\) and has image the full first output plus the image of \(U_2\).
Drop that kernel and the unused output.
The two diagonal maps now have full rank between the two respective pairs of supports.
Identify each pair by its polar partial isometry as in [C893](Yin_C_A0893_v1.md#necessity-and-two-elementary-facts).
The resulting square triangular product in the sum of the two input corners has the same singular law there.
The affiliated version of the invariant-corner identity gives (3) without its inequality, using the original trace on each corner.
Zero-size supports contribute zero.
The dropped zero columns in the two displayed diagonal maps make no difference to the corresponding terms of (3).

If either diagonal logarithm is \(-\infty\), the inequality in (3) is automatic.
Otherwise the relative inverses of \(C,D\) belong to the logarithmic ring.
For instance on the input support the positive logarithm integral of \(|C|^{-1}\) is the negative logarithm integral of \(|C|\) there, and the polar isometry returns the relative inverse.
Hence \(R,T\) in (4) are also in that ring and both terms in (4) are finite.
Since \(C R=W P\) and \(T D=Q W\), the first diagonal map has squared output modulus \(C(I+R R^*)C^*\) and the second has squared input modulus \(D^*(I+T^*T)D\).
Use multiplicativity after identifying the two supports of each diagonal factor.
The identity summands on discarded supports have zero logarithm, since \(R=s_r(C)R\), \(T=T s_l(D)\).
This proves (4), the inequality and the equality condition by positivity and faithfulness.

### The two unitary diagonal actions

The matrices in (5) form a representation by the cocycle identity, with inverses given on the inverse group elements.
For any finite generating list of a subgroup, let \(c\) bound the \(L^2\) norms of the finitely many step values, including inverse letters.
Then \(\|b(g)\|_2\le c|g|\) by the word rule and preservation of the norm under the two unitary actions.
Thus the internal representation in (5) satisfies [C928 (4)](Yin_C_A0928_v1.md#twisting-a-regular-representation) with the full projections and \(r=1\).
The diagonal representations \(g\mapsto\lambda_G(g)\otimes u_g\) and \(g\mapsto\lambda_G(g)\otimes v_g\) each have the regular tracial star law.
Each word is a group element, and its nonidentity regular trace is zero.
The laws of the bounded matrix squared moduli therefore agree by moments and compact support.
This gives the regular ranks and omitted logarithms of \(C,D\) separately.
The full representation has the original rank with normalized internal two-by-two trace, hence twice that rank with the trace convention in (3).
All entries are square integrable so the logarithmic hypotheses hold.
The asserted formulas now follow.
For a full square matrix both \(P,Q\) vanish, giving equality directly from (3) even if the logarithm is \(-\infty\).

## Current assessment

[Selected decision](#decision-reviewed-projection-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:54 |
| status | open |
| reason | Measure how the two support projections change the omitted logarithm after a representation that need not preserve adjoints. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All atoms saturated by a power kernel, the filtered representation bounds, the two diagonal and supported graph formulas, and arbitrary square-integrable two-sided cocycles in a regular twist. |
| argument | [Argument](#argument) | Removing the zero compression by Brown mass, projection determinant on the support, the two rectangular corner pairs, finite and divergent logarithms, and normalized versus summed group traces. |
| dependency | [C928](Yin_C_A0928_v1.md#statement) | Brown law, generalized ranks and the linear hypothesis for the matrix twist. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and rank identities on affiliated columns. |
| dependency | [C893](Yin_C_A0893_v1.md#necessity-and-two-elementary-facts) | Identification of paired supports by polar partial isometries, used with the affiliated determinant. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, finite logarithms for the relative inverse and multiplicativity in corners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithmic potential, invariant corners, and [translation and power identities](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals). |

### Decision reviewed-projection-logarithms

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:59 |
| status | proved |
| reason | The compression has zero kernel after the whole Brown atom has been accounted for. The supported polar factors give the projection correction and the two triangular costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All atoms saturated by a power kernel, the filtered representation bounds, the two diagonal and supported graph formulas, and arbitrary square-integrable two-sided cocycles in a regular twist. |
| argument | [Argument](#argument) | Removing the zero compression by Brown mass, projection determinant on the support, the two rectangular corner pairs, finite and divergent logarithms, and normalized versus summed group traces. |
| dependency | [C928](Yin_C_A0928_v1.md#statement) | Brown law, generalized ranks and the linear hypothesis for the matrix twist. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and rank identities on affiliated columns. |
| dependency | [C893](Yin_C_A0893_v1.md#necessity-and-two-elementary-facts) | Identification of paired supports by polar partial isometries, used with the affiliated determinant. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, finite logarithms for the relative inverse and multiplicativity in corners. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithmic potential, invariant corners, and [translation and power identities](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals). |
| review | [R887](../audits/reviews/Yin_R_A0887_v1.md#finding) | Whole claim, with direct review of the needed portions of C928 before its adoption, including order of supports, empty corners, possible negative infinity and group trace conventions. |
