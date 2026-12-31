---
author: Yin
---

# Independent review of the finite-order criterion for Gram determinants

## Finding

At 2026-12-31T02:07 UTC an isolated agent for Yin reviewed the complete statement and argument of C2652 v1, including the scalar tests, coefficient rings and application to A0006 v2.
The reviewer had no role in developing the proof and received the fixed mathematics, specified dependencies and contract without prior findings or development discussion.
The equivalence, the criterion for unrestricted Hermitian matrices and the logarithmic obstruction are supported.
The Gaussian coefficient conclusion concerns the groups passing tests 1 and 2, as indicated by the proof's reference to the coefficients obtained above.
It would help to say explicitly in the statement that all finite orders must divide two.
For instance, on a cyclic group of order three the Gaussian input \(1+g\) already changes the integral infinite-cyclic coefficient at degree three by \(-2/3\).

For the summed trace, a primitive edge cycle of length \(l\) gives exactly \(l\) linear words in every repetition, even if several distinct edges have identical images.
All cuts conjugate the label product, so at repetition \(r\) its contribution to the logarithm is \(-(wt^l)^r/r\) precisely when its order divides \(r\).
This gives (4), with finitely many relevant cycles at each degree.
I checked the scalar sign and torsion-free extension in [Kontsevich, §1, Step 1](../../literature/pdf/Kon11--arxiv-v1.pdf#page=2), the reciprocal sign and rotation count in [Kassel and Reutenauer, Proposition 2.2 and proof](../../literature/pdf/KR14--arxiv-v5.pdf#page=3), and their [matrix alphabet and trace calculation](../../literature/pdf/KR14--arxiv-v5.pdf#page=5).
The torsion-free specialization agrees with [L15, (18)](../../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction).
For torsion the proof counts the admissible repetitions directly, without assuming closure under primitive roots or using the aggregate moments in [L16, (20)–(21)](../../ledger/Yin_L_A0016_v1.md#even-cyclic-root-closure-and-positive-moments-do-not-suffice).

A fixed reversed cycle has, up to rotation, an arc followed by its inverse, with possible fixed edges at the ends.
Those edges have identity labels in the free presentation, so cancellation holds in the image even for a single fixed loop.
Thus order-two cycles pair without fixed classes.
For each pair \(a-b\) is coefficientwise divisible by two, \(1-ab\) has integral formal inverse and the Catalan substitution has positive \(t\)-order or vanishes.
The chosen square root therefore has integral coefficients.
Lifting the finitely many labels of any rectangular input commutes with forming its Gram matrix upon specialization.
Conjugation fixes all the Hermitian traces, so integral Gaussian coefficients lie in \(\mathbb Z[\mathbf u]\) even with separate real and imaginary variables for every term.

Conversely, for order \(h>2\) only the two constant-direction words give new returns through length \(h\).
The first discrepancy in the logarithm survives exponentiation unchanged, and \(-2/h\) is not an algebraic integer.
For order two the character average gives the stated square root and the change of variable preserves integrality.
The recursion modulo two gives \(C_{2^j-1}\) odd for all \(j\ge0\).
For \(k=2^j\), combining \(2C_{k-1}z^{2k}\) with \((2z)^{2k}\) by Bézout gives \(2z^{2k}\in R\).
Together with \(2z\in R\) this covers every required \(N\).
The embeddings in \(F_N\) are permuted by the Galois group of a normal closure, so rationality holds for any specified \(K\).
Integrality of \(F_N(2X)\) bounds the denominators by powers of two dividing \(2^{[K:\mathbb Q]}\).
The two cleared factors have nonzero product modulo two, and replacing \(X\) by \(X^2\) preserves the coefficient denominators.
Hence \(d_{2N}=d_N^2\), forcing \(d_1=1\) and yielding (2).
The directly Hermitian involution and the Eisenstein Gram input both give quadratic coefficient \(-1/2\), while (2) holds over the integers and Gaussian integers.

I used the unconditional scalar result of C1114 v1 at its stated scope.
Its finite-subgroup assertion applies to every cyclic subgroup of finite order, and the auxiliary \(C_2*C_2\) factors with \(d\ge1\) supply involutions surviving the embedding.
For the positive injective scalar \(B\), the omitted-zero convention in A0006 uses \(|B|=B\) and the group trace.
Integrating the tail in (3) gives an infinite negative logarithmic part since \(1-10^{-10}<1\), while boundedness controls the positive part.
The spectral equivalence and tail bound concern this same operator on the same finitely presented group.
This review checks the use of C1114 without reauditing its upstream construction and leaves the torsion-free questions of A0006 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2652_v1.md#statement) | All quantifiers, equivalences, coefficient consequences under the criterion and spectral application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2652_v1.md#argument) | Whole proof including (4), reflection, both directions of the arithmetic criterion and use of (3). |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional finite orders, scalar Gram operator, spectral type and lower tail. |
| [Finding](#finding) | [Auxiliary factors](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) | Existence of nonidentity involutions. |
| [Finding](#finding) | [Embedding](../../claims/Yin_C_A1114_v1.md#spectral-type-and-presentation) | Retention of the torsion and scalar example in the finitely presented group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted-zero logarithm and scope of the individual lower-bound application only. |
