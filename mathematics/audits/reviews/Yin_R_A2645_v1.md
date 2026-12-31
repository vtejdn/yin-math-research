---
author: Yin
---

# Independent review of the logarithmic comparison under approximate transport

## Finding

At 2026-12-31T03:41 UTC an isolated agent outside proof development reviewed the entire statement and argument of [C2663 v1](../../claims/Yin_C_A2663_v1.md#statement) for Yin.
The reviewer read the fixed mathematics and the original contract, then checked the cited trace calculation and the two comparison statements.
No prior findings, development discussion or author response entered this review.
The argument establishes (3), (4), the homomorphism consequence, (5) and the example with the stated quantifiers.

### The two errors

For each letter the forward and reverse retained blocks are adjoints with the same total squared \(L^2\) norm.
The full forward and reverse maps on \(q\) both have squared \(L^2\) norm \(b\), so subtracting that common retained mass proves (6) even for unequal block traces.
The support of the omitted forward map on its input has trace at most \(b\eta\), and polar decomposition gives the same rank bound in reverse.
Telescoping with the right suffix already in the corner gives (7), with zero error for the empty word.
Summing over the presented terms bounds the constants uniformly over both choices of extreme part and all heights.

For the full operator the difference from \(\widehat X\) is the sum of \(X(s)Q_1-X(B)\) and \((Q_2X(s)-X(B))(I-Q_1)\).
The adjoint estimate controls the second term.
In the finite spectral approximation the weights \(\mathrm t(p_jr_k)=\mathrm t(r_kp_jr_k)\) are nonnegative without commutation.
The dilation costs a factor of \(\sqrt 2\) in the tracial \(L^2\) norm, and \(\sup|f_T'|=e^T/2\).
Pairing its input block with \(Q_1\) contributes \(\sqrt{nb}\), giving the factor \(b\) in (8) even when \(q\) fails to reduce the original operator.
For (9), let \(E\) be the intersection of the first spectral space above \(u\) with the kernel of the difference of the two matrices.
Each nonzero \(\xi\in E\) has the same image under both matrices, of norm strictly greater than \(u\|\xi\|\).
Projection of \(E\) onto the second spectral space above \(u\) is therefore injective.
Polar decomposition therefore compares the traces of these projections without requiring a closed image.
The two input masses are \(nb\), so their constant terms at zero cancel.
Integrating the tail difference against \(f_T'\) up to the coefficient norm bound \(R\ge1\) costs at most the rank loss times \(T+\frac12\log(R^2+1)\).

### The circle and the obstruction

Each surviving block has the prescribed height difference, including the opposite sign for adjoints.
Subtracting the minimum exponent after the chosen orientation of the circle gives a polynomial with the claimed constant coefficient and preserves the boundary singular laws by left and right unitaries.
The empty presentation gives equality directly.
For \(L=e^T F\) the input logarithm equals
\[
 -Tnb+\tfrac12\mathrm t_{q,\mathrm{out}}\log(I+LL^*),
\]
since polar decomposition identifies the positive singular spectra and the logarithm of \(I\) vanishes on the remaining kernel.
In the [calculation of C468 v1](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) one can thus take the polynomial there to be \(L\) and its trace to be the finite output trace here.
The resolvent differentiation applies locally in norm since \(I+LL^*\ge I\) and the polynomial and its derivatives are locally bounded.
The mixed derivative is half the squared tracial \(L^2\) norm of \((I+LL^*)^{-1/2}L'(I+L^*L)^{-1/2}\).
The subharmonic mean inequality on the unit circle gives the lower bound in the corner, and applying (8) and (9) at both ends proves (3), also at \(T=0\).

For (4) each omitted move composed with the preceding \(A\) moves has rank at most \(b\eta\) and maps distinct starting blocks to orthogonal blocks or zero.
Its kernel in \(q\) splits across those starting blocks, as does the intersection \(p\) of all the kernels.
The intersection loses at most \(lb\eta\) in trace and gives equality of the two products on \(p\) by successive substitution.
Nonzero total height forces all diagonal blocks of \(p w(A)p\) to vanish.
Hence \(\|p-w(A)p\|_2^2\ge\tau(p)\), while the identity relation and (7) bound this quantity by \(l^2b\epsilon^2\).
Dividing by \(b>0\) works even along systems with \(b\) tending to zero.
Taking the limit separately for each fixed relation makes the signed height factor through the generated group.

### The cycle and the scope of the example

The swap preserves the indicated heights and the two exceptional cycle positions have total mass \(2b/d\), including when \(d=2\).
A scalar extreme word with coefficient of modulus at least one gives a nonnegative regularized logarithm.
The signed trinomials have the \(s\) term alone at height one.
The weighted spectral measure is positive by traciality and has mass \(b\).
Integrating its distribution counts zero with weight \(T\) and each \(x>0\) with weight \(\min(T,\log^+(1/x))\).
For \(x\le1\) the latter function, extended by \(T\) at zero, plus \(f_T(x)\) is at most \(\frac12\log 2\), and for \(1<x\le R\) it is at most \(\frac12\log(R^2+1)\).
This proves (5) and the uniform bound after omitting zero under the specified restrictions.

In the example the continuous phases preclude any positive power of either unitary being the identity and leave the coordinate transport exact.
The constant cycle vector has trace weight \(1/d\) and singular value \(0<|1-e^{i e^{-2T}x}|\le2e^{-2T}\le e^{-T}\) for \(T\ge1\).
This supplies \(T/d\) even after omitting zero.
The phase law varies with the chosen depth and gives no such example in regular group trace.
The result controls a weighted finite-depth integral under transport hypotheses and leaves the individual and uniform group determinant questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open at this scope.

### Source scope

The cited local differentiation in C468 supplies the only substantive proof input from another Claim.
Its probabilistic hypotheses and later estimates play no role here.
The statements of C2240 and C2661 support the comparisons with matched moments and with common internal actions, respectively.
Neither comparison theorem is needed in the proof.
I found no missing source for the reasoning used here and did not review the other results of those Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2663 v1 statement](../../claims/Yin_C_A2663_v1.md#statement) | All hypotheses, uniformity, both extreme parts, obstruction, consequences and example. |
| [Finding](#finding) | [C2663 v1 argument](../../claims/Yin_C_A2663_v1.md#argument) | Whole proof including adjoints, trace and rank estimates, circle comparison, relation kernels and cycle application. |
| [Finding](#finding) | [C468 v1 trace calculation](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Local trace differentiation for a bounded rectangular polynomial and its use after scaling. |
| [Finding](#finding) | [C2240 v1 shifts](../../claims/Yin_C_A2240_v1.md#shifts) | Moment and shift comparison only. |
| [Finding](#finding) | [C2661 v1 statement](../../claims/Yin_C_A2661_v1.md#statement) | Cycle, swap and common internal actions for comparison only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of trace, omitted zero and quantifiers with the original questions only. |
