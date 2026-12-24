---
author: Yin
---
# Rank loss and all logarithmic truncations for a product of two free matrices

At fixed input width the largest rank loss from applying a matrix to the image of a free matrix is attained using ordinary complex columns.
The same tests determine the worst increase in the truncated negative logarithm, up to an additive constant depending only on the sizes.
One can allow arbitrary singularities in the right factor, including a kernel and an infinite negative logarithmic integral.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It applies the [subspace estimate of C1609](Yin_C_A1609_v1.md#replacing-a-subspace) to a regularization compatible with products of contractions.

## Statement

Let \(\mathcal A_1,\mathcal A_2\) be free unital von Neumann subalgebras of a finite von Neumann algebra with faithful normal tracial state.
Let \(A\in M_{r,N}(\mathcal A_1)\), \(Y\in M_{N,h}(\mathcal A_2)\) with \(1\le h\le N\), using the summed matrix trace \(\mathrm t\).
Write \(\nu\) for kernel trace, \(\operatorname{rk}\) for closed image trace and
\[
  J_u(B)=\int_{(0,\infty)}\min\{u,\log^- t\}\,d\mu_{|B|}(t),\qquad
  K_u(B)=u\nu(B)+J_u(B) \qquad(0\le u<\infty).
\]
Use \(J_\infty\) for the increasing limit, and \(\mathcal P\) for the logarithmic integral with zero omitted.
For the following maxima \(V\) ranges over ordinary complex \(N\)-by-\(h\) matrices with \(V^*V=I\).

Then
\[
          \boxed{\quad
      \max_Y\big(\operatorname{rk}Y-\operatorname{rk}(A Y)\big)
                      =\max_V\nu(A V).\quad}                        \tag{1}
\]
For \(\|A\|\le1\) and every finite \(u\),
\[
    \max_V K_u(A V)
       \ \le\ \sup_Y\big(K_u(A Y)-K_u(Y)\big)
       \ \le\ \max_V K_u(A V)+\tfrac h2\log(2N/h).                  \tag{2}
\]
Neither comparison requires a norm bound on \(Y\).

In particular if each \(A V\) is injective, then \(Y\) and \(A Y\) have the same kernel and for \(\|A\|\le1\)
\[
            J_u(Y)\le J_u(A Y)
                      \le J_u(Y)+\max_V J_u(A V)+\tfrac h2\log(2N/h)
                             \qquad(0\le u<\infty).
\]
The statement at infinity holds with a supremum.
Without the contraction assumption, if
\[
                   m=\inf_V\mathcal P(A V)>-\infty
\]
and each \(A V\) is injective, then \(A\ne0\) and
\[
 \boxed{\quad
 \mathcal P(Y)+m-\tfrac h2\log(N/h)-(h-\operatorname{rk}Y)\log\|A\|
       \ \le\ \mathcal P(A Y)\
       \le\ \mathcal P(Y)+\operatorname{rk}(Y)\log\|A\|.\quad}       \tag{3}
\]
In particular determinant class passes in both directions.

## Argument

### A product inequality at a fixed scale

For a contraction \(B\) let
\[
       D_u(B)=-\tfrac12\mathrm t\log(a I+(1-a)B^*B),\qquad a=e^{-2u}.
\]
We have
\[
          0\le K_u(B)-D_u(B)
                         \le\tfrac12\mathrm t(I)\log 2              \tag{4}
\]
since \(\max(a,x^2)\le a+(1-a)x^2\le2\max(a,x^2)\) on \([0,1]\).
At each fixed singular value, including zero, the difference tends to zero as \(u\to\infty\).
It therefore tends to zero for each fixed matrix.

If \(B\) has \(h\) columns and \(L\) is a positive \(h\)-square contraction, then
\[
                       D_u(BL)\le D_u(B)+D_u(L).                    \tag{5}
\]
In fact let \(F=aI+(1-a)L^2\) and \(M=L F^{-1/2}\), also a contraction.
Then
\[
 F^{-1/2}\big(aI+(1-a)L B^*B L\big)F^{-1/2}
      =I-M Z M,\qquad Z=(1-a)(I-B^*B).
\]
The trace logarithm on the right equals that of \(I-Z^{1/2}M^2 Z^{1/2}\) by polar decomposition, and is at least that of \(I-Z\) by order.
[Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) gives (5).

### Restriction to a free image

Assume first \(A\) is a contraction.
Write \(Y=W|Y|\) with \(W\) an \(N\)-by-\(h\) isometry over \(\mathcal A_2\).
Indeed pad by zero columns to a square matrix, extend its polar partial isometry to a unitary in the finite von Neumann algebra as in [C1065](Yin_C_A1065_v1.md#finite-projections-and-central-cuts), and keep the first \(h\) columns.
Replacing \(|Y|\) by \(L=\min(1,|Y|)\) preserves \(K_u(Y)\) and can only increase \(K_u(AY)\).
In fact \((AW)L^2(AW)^*\le(AY)(AY)^*\), so the singular counts above every positive threshold can only decrease by spectral subspace intersection.
Both operators \(AWL,AY\) have \(h\) input coordinates, which also fixes how to include zero.

Apply [C1609 (4)](Yin_C_A1609_v1.md#replacing-a-subspace) to \(aI+(1-a)A^*A\) and the projection \(WW^*\) of trace \(h\).
Identifying corners by isometries gives
\[
       D_u(AW)\le\max_V D_u(A V)+\tfrac h2\log(N/h).
\]
Together with (4) and (5) this proves
\[
 \begin{split}
       K_u(AY)&\le D_u(AWL)+\tfrac h2\log 2\\
         &\le K_u(Y)+\max_V K_u(AV)+\tfrac h2\log(2N/h).
 \end{split}
\]
For finite \(u\) the ordinary tests are continuous on a compact set by continuous functional calculus.
Taking \(Y=V\) gives the lower bound in (2).

### The two limits

For \(u>0\) the functions \(K_u(A V)/u\) decrease to \(\nu(A V)\) by spectral integration.
Their maxima on the compact isometry space converge to the maximum of their limits.
Indeed select maximizers along positive integer \(u\) and pass to a convergent subsequence.
Every earlier function bounds the subsequential limit from above at the limiting isometry, and the pointwise lower bound is immediate.
Dividing (2) by \(u\) and applying it to each fixed \(Y\) gives the upper bound in (1).
The maximizing ordinary isometry realizes equality.
A positive scalar rescaling of \(A\) leaves (1) unchanged, proving it without a norm hypothesis.

If all ordinary restrictions are injective, inclusion of the kernels and (1) give equality of the kernels for every \(Y\).
For a contraction \(A\) the comparison \((AY)^* A Y\le Y^*Y\) gives \(J_u(Y)\le J_u(AY)\).
Removing the equal kernel contributions in (2) proves the other bound, including \(u=\infty\) by monotone convergence.

For (3), first take \(\|A\|=1\) and \(\|Y\|\le1\).
When \(J_\infty(Y)\) is infinite the lower comparison just proved forces \(J_\infty(AY)\) infinite as well.
Otherwise use the stronger bound from (5) without (4) on the product,
\[
          D_u(AY)\le D_u(Y)+\sup_V J_\infty(AV)+\tfrac h2\log(N/h).
\]
Subtract \(u\nu(Y)=u\nu(AY)\) and let \(u\to\infty\), using the vanishing errors after (4).
For contractions \(\mathcal P=-J_\infty\).
This proves (3) in this normalization.
Rescaling \(Y\) costs the same on both sides by equality of ranks.
Replacing \(A/\|A\|\) by \(A\) changes the ordinary logarithms by \(h\log\|A\|\) and the product logarithm by \(\operatorname{rk}(Y)\log\|A\|\), giving the indicated constants.

## Current assessment

[Selected decision](#decision-reviewed-product-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:29 |
| status | open |
| reason | The two limits, rank optimum and constants for singular right factors await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Ordinary complex isometries detect the maximal rank loss and the logarithmic cost up to a size constant for arbitrary free products of two matrices. |
| argument | [Argument](#argument) | Product inequality with the same scalar regularization, free projection compression and a compactness argument at the rank limit. |
| dependency | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Comparison for a projection of integral trace free over the matrix coordinates. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Extension of a polar partial isometry in a finite von Neumann algebra to a unitary, as recalled in the argument. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | The congruence on bounded positive invertible elements. |

### Decision reviewed-product-loss

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:32 |
| status | proved |
| reason | I accept the maximum and the finite-scale comparison. The product regularization has vanishing error at each fixed matrix. Compactness at fixed scales suffices for the limiting rank, and deleting the equal kernels gives the two logarithmic bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Ordinary complex isometries detect the maximal rank loss and the logarithmic cost up to a size constant for arbitrary free products of two matrices. |
| argument | [Argument](#argument) | Product inequality with the same scalar regularization, free projection compression and a compactness argument at the rank limit. |
| dependency | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Comparison for a projection of integral trace free over the matrix coordinates. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Extension of a polar partial isometry in a finite von Neumann algebra to a unitary, as recalled in the argument. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | The congruence on bounded positive invertible elements. |
| review | [R1572](../audits/reviews/Yin_R_A1572_v1.md#finding) | Independent review of the polar extension, rank limit, regularized cost and unbounded negative logarithm cases. |
