---
author: Yin
---
# Independent review of the two kernel corrections in C2613 v1

## Finding

At 2026-12-30T21:28 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2613_v1.md#statement) and [argument](../../claims/Yin_C_A2613_v1.md#argument) of C2613 v1.
The reviewer had no role in the proof development and received the fixed mathematics, its specified inputs, the original contract and the applicable rules without prior review findings or development discussion.
I find both (1) and (2) proved for every stated pair of partitions, with the same weights across embeddings in (2).
The lower bound concerns the sum over embeddings under \(D(H)\).
It gives no separate sign at an individual embedding and does not settle the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for groups without that hypothesis.

### The two restricted metrics

The [matrix operations in C837](../../claims/Yin_C_A0837_v1.md#the-algebraic-operations) give the kernel, intersection and layer projections in the actual regular closure.
In particular the range calculation by relative inverses in [its proof](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) works over the scalar subfield \(\overline{\mathbb Q}\).
Padding and clearing denominators give determinant class over \(\mathbb Q H\).
In [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), first use the implication from condition 1 to 4 over \(\mathbb Q\), restrict to the algebraic numbers and then use 1 to 2 over \(\overline{\mathbb Q}\).
Thus the omitted logarithms of all layer maps are finite.
They are nonpositive by contractivity, and \(\ker(\pi_j|_{E_j})=0\) since any vector in this kernel belongs to both \(K_{j-1}\) and its orthogonal complement.

On \(K\) the rescaled column in (3) has entries \(s^{b_j-b_i}\pi_i|_{E_j}\) for \(i\le j\) and zero below the diagonal.
Its norm limit is injective, so clipping \(\log\) below before taking the limit bounds the upper limit of its full logarithm by \(v(K)\).
Projection to \(\bigoplus_j\overline{\pi_j E_j}\) keeps the diagonal and upper triangular form.
After polar identification with the \(E_j\), [HS07, Proposition 2.24](../literature/HS07/Yin_U002.md#invariant-corners) gives the sum of the diagonal logarithms with inherited traces.
One can discard zero layers, and no diagonal range needs to be closed.
The projected Gram operator is smaller, so its finite full logarithm supplies the opposite bound after division by two.
Undoing the precomposition subtracts \(\sum_j b_j\dim_H E_j\log s\) by [C1566](../../claims/Yin_C_A1566_v1.md#two-volume-terms).

Right multiplication by \(s^S\) preserves the range since \(s^S\) is invertible, and taking adjoints interchanges the two support calculations.
The [complement identity of C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) therefore gives (4) with inverse weights on both kernels.
For block weights \(R_i,S_j\) the slope is
\[
 a=\operatorname{Tr} R+\operatorname{Tr} S
    -\sum_i R_i\dim_H E_i^{\rm out}-\sum_j S_j\dim_H E_j^{\rm in}.
\]
Each prefix dimension is the prefix size minus the rank of the corresponding row or column restriction of \(\sigma A\).
For the rows this uses equality of the rank of the restricted matrix and its adjoint taken after embedding.
Hence [C469, part 1](../../claims/Yin_C_A0469_v1.md#statement) makes the differences of prefix dimensions independent of \(\sigma\), even at fractional rank.
This proves (2) without matching the two flags.

### Section bounds and comparison of slopes

In the normal extension \(L\) all coefficients of \(B\) and every finite section are integral over \(\mathbb Z\) on each group label.
The bound \(B(1)\ge I_n\) and C469 give full rank at 1 for every transform, and C469 also fixes the nullity at each section length.
By [C2611 (1)](../../claims/Yin_C_A2611_v1.md#statement) with no variables and the unit ideal the section sum is nonnegative.
If \(M\ge1\) bounds the coefficient norm sums, each summand is at most \(nl\log M\), hence at least \(-(|\Gamma|-1)nl\log M\).
Thus [C1514 (1)](../../claims/Yin_C_A1514_v1.md#statement) applies with trace mass \(n\), degree \(N\) and finite lower bound for each normalized limsup.
The common slope uses the unnormalized section nullities.
The finite sum of the limsups dominates the limsup of the sums, giving (5).

Put \(p=\max R+\max S\).
Undoing the weights costs at most \(s^{-p}\) on each positive singular quantile by Gram comparison on the left and the adjoint comparison on the right.
The regularization error on this mass is bounded by the integral of \(\log(1+s^{N-2p}/x^2)\), dominated by \(\log 2+2\log^-x\) on \(x>0\).
The majorant is integrable by C516, and \(N>2p\) gives pointwise convergence to zero.
The kernel has unchanged mass \(n-r\), which contributes exactly \(N(n-r)\log s\).
This proves (6), including \(A=0\) when the positive mass is empty.

By [C2611 (3)](../../claims/Yin_C_A2611_v1.md#embeddings-of-a-product-with-its-adjoint), the upper blocks give \((\gamma A^\sharp)(t)A_\gamma(t)\) because \(c(c\gamma c)=\gamma c\).
The lower blocks give \(t^N I_n\) after taking the adjoint of the second column.
Each column has absolute value bounded below by \(s^{N/2}I_n\), and the phases of the weights leave the Gram logarithm unchanged.
The product of the second polar isometry's adjoint with the first is contractive.
[HS07 multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) gives (7) for the full logarithm even if this contraction has zero determinant.

At the identity the positive ray value is exactly \(g_{\rm id}(s)\).
The [C1513 companion formula](../../claims/Yin_C_A1513_v1.md#companion-formula) applies at \(w=1\) since \(B(1)\) is boundedly invertible.
The triangle inequality bounds the ray kernel above by its [circle mean](../../claims/Yin_C_A1514_v1.md#the-mass-and-the-reduced-logarithm) plus \(\log 2\).
With companion mass \(Nn\), (7) now gives \(0\le g_{\rm id}(s)-f_{\rm id}(s)\le Nn\log 2\).
Consequently \(\alpha=2a+N(n-r)\) at the identity, and both slopes are independent of the embedding.
Subtracting this slope times \(\log s\) in (7) gives \(b_\gamma\le c_\gamma+c_{c\gamma c}\).
Conjugation permutes \(\Gamma\), and each original embedding occurs \([L:F]\) times by the [extension count in C2611](../../claims/Yin_C_A2611_v1.md#clearing-the-powers).
Summation proves (1).

I found no missing source support for these uses.
I checked the cited project results at their invoked interfaces and the recorded HS07 statements, including the trace conventions.
This review uses those inputs at that scope and does not independently reprove their full dependency chains or audit the original HS07 proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2613_v1.md#statement) | All hypotheses, layer properties, both ordered partitions, the sum over embeddings and the common slope expansion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2613_v1.md#argument) | Whole proof of (1) and (2), including (3) through (7), the limits and the stated direct dependency uses. |
