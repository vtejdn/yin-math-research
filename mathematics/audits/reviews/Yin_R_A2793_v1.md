---
author: Yin
---

# Independent review of the interval bound for a finite inverse

## Finding

At 2026-12-31T20:07 UTC an isolated agent who had no part in developing the proof independently checked the full [statement](../../claims/Yin_C_A2805_v1.md#statement) and [argument](../../claims/Yin_C_A2805_v1.md#argument).
The agent received the fixed mathematical text and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope comparison, with no development discussion, assessment or earlier review.
The proof establishes (3) and (4) under the stated covering hypothesis.
The argument uses elementary finite calculations throughout, and I found no unresolved source dependency.
This review covers the Claim alone and makes no determination of the determinant bounds in the contract.

On each right coset the coefficients of a column of the chosen row of \(Y\) are consecutive differences of a finitely supported sequence, giving (1).
For a fixed output \((b,Zs)\), the preimages of \(z^t s\) under multiplication on the left by \(z^{m_{ij}}y_i\) are the respective labels \(y_i^{-1}z^{t-m_{ij}}s\).
Infinite order makes the integer labels unique.
Assigning each occupied label once and using the least exponent in each nonempty piece gives (5) from \(VA=I\), including the two fixed exponents \(0,1\) when the output contains the diagonal identity.

For two terms at vertices \(P,Q\), write the replacement exponents as \(x+\beta'_P+v\) and \(y+\beta'_Q+w\), where \(x,y\) are the respective \(m'\) entries.
A right term uses the zero vertex, a zero entry and its fixed exponent as the final summand.
An original coincidence imposes
\[
 \beta'_P-\beta'_Q=y-x+w-v.
\]
Thus only the \(d\) unpinned term exponents are shared between outputs.
In each component the tree equations determine the offsets up to translation, fixed at the zero vertex if present.
The remaining equations are exactly the sums around the cycles formed by adding individual edges to the forest, including loops and parallel edges.
Each uses at most \(KT+1\) edges, so a coefficient has magnitude at most \(2(KT+1)\) and the constant at most \((KT+1)(1+L)\).
The original exponents ensure consistency across the finitely many outputs.
Independent rows therefore suffice, and choosing a nonsingular minor of rank \(r\) allows the remaining \(m'\) entries to be set to zero.
Its determinant is a nonzero integer, and each numerator product uses only one entry of the right side.
This gives \(r![2(KT+1)]^r(1+L)\), with the zero solution available at rank zero.

At a common original exponent all changes agree, and a right term forces that change to be zero.
Consequently both right terms have weight one and cancel in (6), even if some previously distinct exponents coincide after replacement.
For moment order \(n\), each term containing \(h_{il}^t\) with \(t>0\) carries the factor \(\mu_{i,n-t}\) after summing over \(j\).
Starting at (1), induction thus removes every local offset before the outputs are combined.
Among \(g\) in the support of \(A_{b_i b}\), the equality \(Zy_i g=Zs\) selects exactly the labels in (2).
Hence for the row \(M_n\) of moments in the right permutation module over \(\mathbb Q\), the remaining sum is exactly the coefficient of \(M_nA\) at \((b,Zs)\).
All omitted outputs have zero coefficient as well.
The identity \(M_n=(M_nA)V\) follows from \(AV=I\), and distinct input positions now give zero for each moment separately.
No quotient group or common offsets for different outputs are needed.

For \(N\) distinct changes the first \(N\) moments, beginning with order zero, separate the class sums because the Vandermonde determinant is a product of nonzero differences.
Within each class the original gap is bounded by twice the maximum replacement magnitude.
Since \(r\le d\le K\) and \(KT+1\le(K+1)T\), the stated \(2K![2(K+1)]^K\) suffices for the integer term bound \(K\).
For \(u<v\), the identity \(z^u-z^v=(1-z)\sum_{t=u}^{v-1}z^t\) gives length \(v-u\) also for negative exponents.
The signed pairs across all rows number \(\|Y\|_{\ell^1}/2\), and finite support precludes any nonzero sequence constant on an infinite \(Z\)-orbit.
The intervals therefore recover \(V\) uniquely, giving (4) by the triangle inequality and \(T^d\le T^{d_*}\).
The choices \(L=0\) and \(T=1\) give the two stated specializations, with the factor \(1+L\) retained at diameter zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2805_v1.md#statement) | All hypotheses, the row partition, the total norm bound, uniformity and both specializations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2805_v1.md#argument) | Entire proof from the coset identities through the simultaneous exponent equations, moment induction, right module action and interval reconstruction. |
