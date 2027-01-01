---
author: Yin
---

# Independent review of adjoining adjoints by a bounded similarity

## Finding

At 2027-01-01T00:16 UTC, an isolated agent for Yin independently checked the entire statement and argument of [C2852 v1](../../claims/Yin_C_A2852_v1.md#statement) in the 1 January 2027 working revision.
The reviewer had no part in developing the proof and received the mathematical text and the specified inputs below without prior findings, development discussion or author defenses.
I find both assertions proved on those inputs, including maximality without any determinant hypothesis.
The same fixed \(b\) works for all finite matrices.

**Free pair and upper bound.**
The two vertices \(M,L^\infty([1,2])\) with one scalar edge meet the hypotheses of C839.
The centered symmetry \(J\) turns alternating centered products from \(M,JMJ\) into alternating centered products at those vertices.
This also gives freeness of the amplified algebras over the scalar matrices by expanding each entry.
The two tagged maps defining \(\phi\) agree on scalars and exchange adjoints, so their image is exactly the asserted star algebra.
Conjugating both by \(b^{1/2}\) gives the comparison pair with second similarity \(b\).

Each formal word split adds a unit pivot independently of the evaluation, and stacking adds \(m\) more to the rank in the summed trace.
Bounded invertible left factors compare the Gram forms on their common support in both directions, so spectral subspace comparison preserves finiteness of the logarithm there.
Polar decomposition gives the right factor assertion even for rectangular matrices.
In the column space of the stack, \(\mathrm t(K_i\wedge W)=\mathrm tW-\operatorname{rk}(L_iW)\).
Thus C515 (2) and (10) give precisely (1) at \(J\).
Each competing embedding preserves the restricted row rank, since the similarity acts on both blocks of that row and its column amplification commutes with \(W\).
Inside \(W\) the trace of the common kernel is at least the sum of the two restricted nullities minus \(\mathrm tW\).
Taking the maximum therefore bounds every competing rank from above by the free rank, including the rank at \(b\).

**Determinant class at \(J\).**
Taking adjoints transfers the hypothesis to \(R^*\) with the dimensions interchanged.
Multiplication by \(I-X\) only forms complex linear combinations of columns in each respective algebra.
Thus each compressed Gram matrix has finite omitted-zero logarithm, twice that of the restricted row.
The positive contraction \((I-X)(I-K_i)(I-X)\) dominates a positive multiple of that Gram matrix with identical kernel.
Its spectrum in \((0,1)\) with trace multiplicities agrees with that of \(XK_iX=(XK_i)(XK_i)^*\) by C515.
The endpoint masses make no logarithmic contribution, giving the required test for \(XK_i\).
All base projections are available, so the interval condition holds with the original projection itself.
This verifies the finite infimum criterion for C515 (3) and hence determinant class for the stack and \(S_J\).
Only the rows and their restrictions require the hypothesis over the possibly nonselfadjoint algebras.

**Reverse bound and logarithms.**
The two pivots of \(E_Y\) leave \(Z_1+Y_mZ_2Y_n^{-1}\), with \(I_m\) and \(Y_n\) boundedly invertible.
The selfadjoint matrix \(H_Y\) has size \(q=3(m+n)\) and nullity \(m+n-2\operatorname{rk}(S_Y)\), since the nonzero singular law of \(E_Y\) occurs twice.
The remaining dependence on \(Y\) is linear with scalar selfadjoint coefficient \(F\).
For C1808 (1) take \(A_0=F\otimes b\), \(A_1=F\otimes J\) and the same remaining selfadjoint summand over \(M\) in both cases.
Each pair is free over \(M_q(\mathbb C)\) with the required finite trace.

Strictly positive imaginary part excludes real roots of \(\det(Z-uF)\).
The leading coefficient cancels between probability laws, and a constant polynomial contributes zero.
Each root contributes at most \(c\) in the direction \(J\) minus \(b\), since the negative logarithmic part for the uniform law integrates to at most \(2\) and the potentials differ by \(o(1)\) at infinity.
The bound \(qc\) holds throughout the upper half-plane and therefore along the interpolation, with no restriction on the dependence of the interpolation points on the laws.
At \(i\varepsilon I\) this gives (2).
Division by the negative \(\log\varepsilon\) reverses the inequality.
On the bounded spectrum the normalized integrand lies between a fixed negative constant and \(1\) for \(0<\varepsilon\le1/2\), and tends to the indicator of zero.
Dominated convergence gives the reverse rank bound even if both omitted-zero logarithms diverge.
Equality of nullities permits exact subtraction of the zero atoms before taking the decreasing limit off zero using a common finite upper bound.
Under the determinant hypothesis this yields the asserted finiteness at \(b\), which survives undoing all pivots.
Empty matrices have zero rank and zero omitted-zero logarithm.

**Faithfulness and scope.**
For centered alternating tensors, the trace inner product vanishes at a first mismatch of tags or a remaining nonempty word.
At matching tags the centered part of the adjacent product has zero contribution by freeness in the ambient star algebras, leaving the scalar inner product and the shorter words.
The resulting tensor inner products are definite by faithfulness, even when the tagged algebras coincide as subsets of \(M\).
The free evaluation thus has positive rank on each nonzero element, which transfers to \(\phi\) by the rank equality.

The cited input passages suffice for the non-elementary steps at the stated scope.
The scalar comparison is proved directly, so the reference to C2214 is contextual.
I checked applicability of the supplied results without reauditing their proofs or underlying sources.
This finding concerns only C2852 and gives no decision on the group or uniform lower bounds in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2852 statement](../../claims/Yin_C_A2852_v1.md#statement) | Both assertions for arbitrary complex unital subalgebras, all rectangular matrices and the stated comparison class. |
| [Finding](#finding) | [C2852 argument](../../claims/Yin_C_A2852_v1.md#argument) | Whole proof including both rank inequalities, determinant class and algebraic injectivity. |
| [Finding](#finding) | [C515 argument](../../claims/Yin_C_A0515_v1.md#argument) | Given formulas (2), (3), (10), projection cuts and hypotheses for finiteness of the infimum. |
| [Finding](#finding) | [C1808 statement](../../claims/Yin_C_A1808_v1.md#statement) | Given interpolation identity (1) for the matrix base and one-sided comparison. |
| [Finding](#finding) | [C839 statement](../../claims/Yin_C_A0839_v1.md#statement) | Given part 1 for two vertices joined by one scalar edge. |
